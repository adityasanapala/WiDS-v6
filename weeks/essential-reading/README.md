# Essential Reading

Finish this before the first session. Allow three to four hours, or more if Python is new to you.

## To do

- [ ] Read the four items in section 1
- [ ] Set up your computer (section 2)
- [ ] Complete the Python self-check (section 3)
- [ ] Choose your research question (section 4)

## 1. Read

| # | Read or watch | Time | Look for |
|---|---|---|---|
| 1 | [But what is a GPT?](https://www.3blue1brown.com/lessons/gpt) by 3Blue1Brown | 30 min | What a model does when it "writes" |
| 2 | [Prompt Engineering Guide](https://www.promptingguide.ai/): the Introduction section | 30 min | The parts of a good prompt |
| 3 | [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) by Anthropic: up to "Building blocks, workflows, and agents" | 15 min | The difference between a workflow and an agent |
| 4 | [Three Python features](#three-python-features-in-the-course-code), below | 10 min | Anything you haven't seen before |

Write one or two sentences for each question. Bring them to the first session.

1. Why can a language model give a confident answer that is wrong?
   - TODO: your answer
2. What is the difference between a chatbot and an agent?
   - TODO: your answer
3. What confused you most?
   - TODO: your answer

### Three Python features in the course code

**Type hints** say what a function expects. Python doesn't enforce them.

```python
def add(a: int, b: int) -> int:
    return a + b
```

**Dataclasses** write the `__init__` method for you.

```python
from dataclasses import dataclass

@dataclass
class Task:
    question: str
    done: bool = False

Task("How do bees see?")  # Task(question='How do bees see?', done=False)
```

**JSON** is text that looks like Python dictionaries and lists. `json.loads` turns text into data, and `json.dumps` does the reverse.

## 2. Set up

Follow the [setup guide](../../docs/setup.md) until this command prints a reply:

```bash
python run.py check
```

## 3. Check your Python

Open [python_check.py](python_check.py), complete the TODOs, and run it:

```bash
python weeks/essential-reading/python_check.py
```

- **Done in under 30 minutes:** you are ready.
- **Done, but slowly:** read sections 3 to 5 and 9 of the [Python tutorial](https://docs.python.org/3/tutorial/).
- **Stuck:** take [Kaggle's free Python course](https://www.kaggle.com/learn/python) (about five hours) before Week 1.

If Git is new to you, read [Get started with GitHub](https://docs.github.com/en/get-started).

## 4. Choose your research question

Choose a question you would really like answered, one that needs several sources. You will give it to AURORA every week and watch the answers improve.

- My question: TODO
- What I already know about it: TODO
