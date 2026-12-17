"""Week 1: a chat assistant that remembers the conversation."""
from .llm import LLM


class Assistant:
    def __init__(self, llm: LLM, system_prompt: str, max_turns: int = 10):
        self.llm = llm
        self.system_prompt = system_prompt
        self.max_turns = max_turns  # one turn = one question and its answer
        self.history: list[dict] = []

    def ask(self, question: str) -> str:
        """Exercise 1.4: answer a question, using the conversation so far.

        A model has no memory of its own: it only sees what you send. So:
          1. add the question to self.history as a user message
          2. send the system message plus self.history
          3. add the reply (reply.message) to self.history
          4. keep only the last self.max_turns turns in self.history
          5. return the reply's text
        """
        # TODO 1.4: replace the next line with your code.
        raise NotImplementedError("Exercise 1.4 is not finished yet")

    def reset(self) -> None:
        self.history = []
