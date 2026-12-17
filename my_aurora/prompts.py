"""Week 1: prompts, and getting structured data back from a model."""
import json
import re

from .llm import LLM


def build_system_prompt(audience: str = "a curious beginner", max_words: int = 200) -> str:
    """Exercise 1.1: write AURORA's system prompt.

    It must:
      1. say who AURORA is (use the name AURORA) and that it helps with research
      2. mention the audience
      3. mention the word limit
      4. tell the model to say so when it does not know, instead of guessing
         (use the words "do not know")
    """
    # TODO 1.1: replace the next line with your code.
    raise NotImplementedError("Exercise 1.1 is not finished yet")


def parse_json(text: str):
    """Exercise 1.2: turn a model's reply into Python data.

    Models often wrap JSON in ```json fences or add a sentence around it.
    Handle all three cases:
      '{"a": 1}'
      '```json\\n{"a": 1}\\n```'
      'Sure! Here it is: {"a": 1} Hope that helps.'
    Raise ValueError if there is no valid JSON object or list in the text.

    Hint: json.JSONDecoder().raw_decode(s) reads JSON from the start of s and
    ignores whatever comes after it.
    """
    # TODO 1.2: replace the next line with your code.
    raise NotImplementedError("Exercise 1.2 is not finished yet")


# Worked examples teach the model the format better than a description does.
TRIAGE_EXAMPLES = [
    ("What is 15% of 240?",
     {"topic": "arithmetic", "difficulty": "easy", "needs_search": False}),
    ("What did papers published this year conclude about sleep and memory?",
     {"topic": "neuroscience", "difficulty": "hard", "needs_search": True}),
]


def triage_question(llm: LLM, question: str) -> dict:
    """Exercise 1.3: classify a question with few-shot prompting.

    Return a dict with the keys topic, difficulty and needs_search.
      1. start with a system message that describes the task and asks for JSON only
      2. add each TRIAGE_EXAMPLES pair as a user message, then an assistant
         message (use json.dumps for the assistant's part)
      3. add the real question as the last user message
      4. call llm.chat(messages) and pass reply.text to parse_json
    """
    # TODO 1.3: replace the next line with your code.
    raise NotImplementedError("Exercise 1.3 is not finished yet")
