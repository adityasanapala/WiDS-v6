"""Talking to a language model. (Provided: read it, but you need not change it.)

LLM      sends messages to a real model.
FakeLLM  replays answers you wrote in advance. The tests use it, so they are
         free, fast, and give the same result every time.
"""
import threading
from dataclasses import dataclass, field

from .config import Settings, load_settings


@dataclass
class ToolCall:
    """The model asking us to run one tool."""
    id: str
    name: str
    arguments: str  # JSON text, exactly as the model wrote it


@dataclass
class Reply:
    text: str = ""
    tool_calls: list[ToolCall] = field(default_factory=list)
    message: dict = field(default_factory=dict)  # add this to the history as it is

    def __post_init__(self):
        if not self.message:
            self.message = {"role": "assistant", "content": self.text}
            if self.tool_calls:
                self.message["content"] = self.text or None
                self.message["tool_calls"] = [
                    {"id": c.id, "type": "function",
                     "function": {"name": c.name, "arguments": c.arguments}}
                    for c in self.tool_calls
                ]


class BudgetExceeded(RuntimeError):
    """Raised when one run makes more model calls than we allowed."""


class LLM:
    def __init__(self, settings: Settings | None = None, max_calls: int = 80):
        from openai import OpenAI

        self.settings = settings or load_settings()
        self.client = OpenAI(
            base_url=self.settings.base_url,
            api_key=self.settings.api_key,
            max_retries=5,  # waits and tries again when the provider says "slow down"
            timeout=120,
        )
        self.max_calls = max_calls
        self.calls = 0
        self.tokens = 0
        self._lock = threading.Lock()

    def chat(self, messages: list[dict], tools: list[dict] | None = None) -> Reply:
        with self._lock:
            if self.calls >= self.max_calls:
                raise BudgetExceeded(f"Stopped after {self.max_calls} model calls.")
            self.calls += 1

        request = {"model": self.settings.model, "messages": messages}
        if tools:
            request["tools"] = tools
        response = self.client.chat.completions.create(**request)
        if response.usage:
            with self._lock:
                self.tokens += response.usage.total_tokens or 0

        message = response.choices[0].message
        raw = message.model_dump(exclude_none=True)
        calls = [
            ToolCall(c["id"], c["function"]["name"], c["function"].get("arguments") or "{}")
            for c in raw.get("tool_calls", [])
        ]
        text = raw.get("content") or ""
        # Some models attach extra data to a tool call and expect it back on the
        # next request, so we keep the tool calls exactly as they arrived.
        history = {"role": "assistant", "content": text}
        if calls:
            history["content"] = text or None
            history["tool_calls"] = raw["tool_calls"]
        if "extra_content" in raw:
            history["extra_content"] = raw["extra_content"]
        return Reply(text, calls, history)


class FakeLLM:
    """Pretends to be a model.

    script: a list of answers to give in order, or a function that receives the
    messages and returns an answer. An answer is a string or a Reply.
    """

    def __init__(self, script):
        self.script = script
        self.seen: list[list[dict]] = []  # what was sent, so tests can check it
        self.tools_seen: list = []
        self.calls = 0
        self.tokens = 0

    def chat(self, messages, tools=None) -> Reply:
        self.seen.append([dict(m) for m in messages])
        self.tools_seen.append(tools)
        self.calls += 1
        if callable(self.script):
            answer = self.script(messages)
        else:
            if self.calls > len(self.script):
                raise AssertionError(
                    f"The code made {self.calls} model calls; the test expected {len(self.script)}."
                )
            answer = self.script[self.calls - 1]
        return answer if isinstance(answer, Reply) else Reply(text=answer)
