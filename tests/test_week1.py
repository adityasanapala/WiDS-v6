import json

import pytest


def test_1_1_system_prompt(load):
    prompt = load("prompts").build_system_prompt(audience="a marine biologist", max_words=123)
    assert "AURORA" in prompt
    assert "a marine biologist" in prompt
    assert "123" in prompt
    assert "do not know" in prompt.lower()


@pytest.mark.parametrize("text, expected", [
    ('{"a": 1}', {"a": 1}),
    ('```json\n{"a": 1}\n```', {"a": 1}),
    ('Sure! Here it is: {"a": {"b": [1, 2]}} Hope that helps.', {"a": {"b": [1, 2]}}),
    ('["x", "y"]', ["x", "y"]),
])
def test_1_2_parse_json(load, text, expected):
    assert load("prompts").parse_json(text) == expected


@pytest.mark.parametrize("text", ["no data here", "", "{broken"])
def test_1_2_parse_json_rejects_bad_text(load, text):
    with pytest.raises(ValueError):
        load("prompts").parse_json(text)


def test_1_3_triage(load, fake):
    prompts = load("prompts")
    answer = {"topic": "astronomy", "difficulty": "medium", "needs_search": True}
    llm = fake([f"```json\n{json.dumps(answer)}\n```"])
    assert prompts.triage_question(llm, "How old is the Sun?") == answer
    sent = llm.seen[0]
    assert [m["role"] for m in sent] == ["system"] + ["user", "assistant"] * 2 + ["user"]
    assert json.loads(sent[2]["content"]) == prompts.TRIAGE_EXAMPLES[0][1]
    assert "How old is the Sun?" in sent[-1]["content"]


def test_1_4_assistant_remembers(load, fake):
    llm = fake(["Hello Asha", "Asha"])
    bot = load("assistant").Assistant(llm, "SYSTEM")
    assert bot.ask("I am Asha") == "Hello Asha"
    assert bot.ask("What is my name?") == "Asha"
    assert [m["content"] for m in llm.seen[1]] == [
        "SYSTEM", "I am Asha", "Hello Asha", "What is my name?"]


def test_1_4_assistant_drops_old_turns(load, fake):
    bot = load("assistant").Assistant(fake(["a1", "a2", "a3"]), "SYSTEM", max_turns=2)
    for question in ("q1", "q2", "q3"):
        bot.ask(question)
    assert [m["content"] for m in bot.history] == ["q2", "a2", "q3", "a3"]
