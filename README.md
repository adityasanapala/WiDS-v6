# Agentic AI with Project AURORA: Essential Reading and Week 1

Project AURORA is a personalized AI research system that you build step by step. This repository covers the start: the essential reading, and your first AI assistant.

You need no experience in AI or machine learning. You do need basic Python, and the essential reading includes a self-check.

## Contents

| Part | What you do |
|---|---|
| [Essential Reading](weeks/essential-reading/README.md) | Read, set up your computer, check your Python |
| [Week 1: Language models and prompt engineering](weeks/week-1-foundations/README.md) | Build a chat assistant that returns structured data |

## Quick start

```bash
git clone <address of this repository>
cd project-aurora-week-1
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # Windows: copy .env.example .env
```

Put your key in `.env` (see the [setup guide](docs/setup.md)), then run `python run.py check`.

## Your to-dos

- [ ] Essential Reading
- [ ] Exercise 1.1: `build_system_prompt` in `my_aurora/prompts.py`
- [ ] Exercise 1.2: `parse_json` in `my_aurora/prompts.py`
- [ ] Exercise 1.3: `triage_question` in `my_aurora/prompts.py`
- [ ] Exercise 1.4: `Assistant.ask` in `my_aurora/assistant.py`
- [ ] Prompt experiment and learning log (see the [exercises](weeks/week-1-foundations/exercises.md))

For each exercise, replace the `raise NotImplementedError(...)` line with your code, then run:

```bash
python -m pytest
```

All tests fail at first. That is expected: they pass one by one as you finish the exercises. They need no API key and cost nothing.

## Files

```
my_aurora/prompts.py      TO DO: exercises 1.1 to 1.3
my_aurora/assistant.py    TO DO: exercise 1.4
my_aurora/llm.py          Provided: talks to the model
my_aurora/config.py       Provided: settings
tests/                    Checks for each exercise
weeks/                    Reading, lesson and exercises
run.py                    Runs your assistant
```

## License

MIT. See [LICENSE](LICENSE).
