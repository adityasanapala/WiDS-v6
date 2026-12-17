# Week 1 exercises

Check your work: `python -m pytest tests/test_week1.py`

## Core (about 3 hours)

The full instructions are in each function's docstring.

| # | Function | You learn | Time |
|---|---|---|---|
| 1.1 | `build_system_prompt` in `prompts.py` | Clear, testable instructions | 20 min |
| 1.2 | `parse_json` in `prompts.py` | Defending your code against messy output | 45 min |
| 1.3 | `triage_question` in `prompts.py` | Few-shot prompting | 40 min |
| 1.4 | `Assistant.ask` in `assistant.py` | How a model "remembers" | 40 min |

## Try it (about 45 minutes)

```bash
python run.py chat
```

1. Tell it your name, talk about something else, then ask for your name.
2. Ask the research question you chose in the Essential Reading. Save the answer. This is your **baseline**.
3. Ask for three sources with links, and open each one. Note how many are real.

## Prompt experiment (about 45 minutes)

Change **one thing** in your system prompt, such as the audience, the word limit, or the rule about not knowing. Ask the same three questions before and after, and record the results:

| Question | Version A | Version B | Which is better, and why |
|---|---|---|---|

Changing one thing at a time is how you learn what helps. You will do this with real scores in Week 6.

## Stretch

- Add a `/reset` command and a `/level expert` command to the chat in `run.py`.
- Instead of dropping old turns, summarise them with one model call and keep the summary. What does it lose?

## Learning log

Write about one page:

- What did I expect AURORA to do, and what did it do? TODO
- What did I change, and did it help? TODO
- What do I still not understand? TODO

## Hand in

- [ ] All Week 1 tests pass
- [ ] Your baseline answer and your experiment table
- [ ] Learning log, week 1
