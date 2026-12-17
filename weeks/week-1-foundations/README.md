# Week 1: Language models and prompt engineering

**This week you build** a chat assistant that follows your rules, remembers the conversation, and can return data that a program can use.

**Files:** `my_aurora/prompts.py`, `my_aurora/assistant.py` | **[Exercises](exercises.md)**

## Sessions

| Session A (90 min) | | Session B (90 min) | |
|---|---|---|---|
| 10 | See a demo of the finished AURORA, and share your reading answers | 10 | Share the best and worst prompt results |
| 30 | How a language model works | 20 | Few-shot prompting |
| 20 | Messages and roles | 25 | Getting JSON back (exercises 1.2 and 1.3) |
| 25 | Write a system prompt (exercise 1.1) | 25 | Conversation history (exercise 1.4) |
| 5 | Wrap up | 10 | Discussion questions |

## Lesson

### What a language model does

A large language model (LLM) reads text and predicts what comes next, one small piece at a time. Each piece is called a **token**, roughly three quarters of an English word. The model learned from huge amounts of text, so its predictions can explain, translate, summarise and write code.

Three consequences shape this whole course:

1. **It aims for likely text, not true text.** When it has no good information, it can still produce a fluent answer that is wrong. This is called a *hallucination*. A made-up paper title looks just like a real one.
2. **Its knowledge stops at a date.** It can't know what happened after training unless you tell it.
3. **It remembers nothing between requests.** Everything it should know must be in the text you send.

Tools (Week 2) and retrieval (Week 3) exist to fix the first two. You fix the third this week.

### Messages and roles

You send a list of messages. Each has a role:

```python
messages = [
    {"role": "system", "content": "You are AURORA, a careful research assistant."},
    {"role": "user", "content": "Why is the sky blue?"},
]
```

- **system**: standing rules that apply to the whole conversation
- **user**: what the person says
- **assistant**: what the model said earlier

A conversation is this list getting longer. The limit on how much text a model can read at once is its **context window**. Longer lists also cost more and run slower, which is why `Assistant` drops old turns.

### What makes a prompt work

| Do this | Weak | Better |
|---|---|---|
| Be specific | "Tell me about bees" | "Explain how honeybees find their hive, in under 150 words" |
| Name the reader | "Explain simply" | "The reader is 12 and likes football" |
| Say what to do when unsure | (nothing) | "If you do not know, say so" |
| Show the output you want | "Give me the data" | "Reply with JSON only, with the keys topic and difficulty" |

### Few-shot prompting

Describing a format is hard. Showing it is easy. In **few-shot prompting** you include a few worked examples as fake earlier turns: a user message, then the ideal assistant reply. The model continues the pattern. Pick examples that differ from each other, because the model copies their accidental features too.

### Getting data, not prose

In later weeks, *your code* reads the model's output: a plan, a score, a list of issues. So you ask for JSON. But a model may wrap it in a code fence or add "Sure, here you go!". `parse_json` deals with that. The general rule, which you will use all course long, is to **treat model output as untrusted input: check it before you use it.**

## Discussion

1. Ask AURORA for three papers about your question, with links. Are they real? Why might this go wrong?
2. Ask the same question twice. Are the answers identical? What does that mean for testing?
3. What is lost when `Assistant` drops old turns? How could you keep the important parts?

## Resources

**Start here**
- [But what is a GPT?](https://www.3blue1brown.com/lessons/gpt) by 3Blue1Brown. A visual explanation (27 min)
- [Prompt Engineering Guide](https://www.promptingguide.ai/). Read Introduction, Zero-shot and Few-shot
- [Gemini API: OpenAI compatibility](https://ai.google.dev/gemini-api/docs/openai). The request format that this course uses

**Go deeper**
- [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) by Andrej Karpathy (1 hour)
- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) (paper)
