"""Run AURORA from the command line.

    python run.py check    test your setup with one model call
    python run.py chat     talk to your assistant (needs exercises 1.1 and 1.4)
"""
import argparse

from openai import APIError

from my_aurora.assistant import Assistant
from my_aurora.llm import LLM
from my_aurora.prompts import build_system_prompt


def check(llm):
    reply = llm.chat([{"role": "user", "content": "Reply with exactly: AURORA is online."}])
    print(f"Provider: {llm.settings.provider}\nModel:    {llm.settings.model}\nReply:    {reply.text}")


def chat(llm):
    bot = Assistant(llm, build_system_prompt())
    print("Ask anything. Press Enter on an empty line to stop.")
    while question := input("\nYou: ").strip():
        print("\nAURORA:", bot.ask(question))


def main():
    commands = {"check": check, "chat": chat}
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=commands)
    args = parser.parse_args()
    try:
        llm = LLM()
        commands[args.command](llm)
        print(f"\n({llm.calls} model calls, {llm.tokens} tokens)")
    except NotImplementedError as error:
        raise SystemExit(f"\n{error}. Complete it in my_aurora/, then try again.")
    except (RuntimeError, APIError) as error:
        raise SystemExit(f"\n{type(error).__name__}: {error}\nSee 'Problems' in docs/setup.md.")


if __name__ == "__main__":
    main()
