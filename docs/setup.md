# Setup

Allow about 30 minutes. If you get stuck, see [Problems](#problems) below.

## 1. Install Python and Git

- **Python 3.11 or newer** from [python.org](https://www.python.org/downloads/). On Windows, tick "Add Python to PATH" in the installer.
- **Git** from [git-scm.com](https://git-scm.com/downloads).
- An editor. [VS Code](https://code.visualstudio.com/) is a good choice.

Check them in a terminal:

```bash
python --version     # on macOS and Linux you may need python3
git --version
```

## 2. Get the project

Fork the repository on GitHub so that you have your own copy, then:

```bash
git clone <address of your fork>
cd project-aurora-week-1
python -m venv .venv
```

Activate the environment. Do this again whenever you open a new terminal.

| System | Command |
|---|---|
| macOS, Linux | `source .venv/bin/activate` |
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `.venv\Scripts\activate.bat` |

```bash
pip install -r requirements.txt
```

## 3. Choose a model

| Option | Cost | Good to know |
|---|---|---|
| **Gemini** (default) | Free plan, no payment card | Google may use what you send on the free plan to improve its products |
| **Ollama** | Free, on your own computer | Private, and has no daily limit. Needs a recent computer with about 16 GB of memory, and is slower |
| **Groq** | Free plan | Very fast, with a small daily limit |
| **OpenAI** | Paid | Set `AURORA_MODEL` yourself |

Free plans change often. Check the provider's own page for today's limits.

### Gemini

1. Sign in to [Google AI Studio](https://aistudio.google.com/apikey) and create an API key.
2. Copy `.env.example` to a new file called `.env`.
3. Paste the key after `GEMINI_API_KEY=`, without spaces or quotes.

### Ollama

1. Install [Ollama](https://ollama.com/download).
2. Run `ollama pull qwen3.5`. Choose a smaller version of the model if your computer struggles.
3. In `.env`, set `AURORA_PROVIDER=ollama`. If you chose another model, set `AURORA_MODEL` to its name.

## 4. Test it

```bash
python run.py check
python -m pytest
```

The first command should print `AURORA is online.` The second checks *your* code, so every test fails until you start the Week 1 exercises. That is expected.

## Keep your key safe

A key is like a password. Never paste it into code, a chat or a screenshot. `.env` is in `.gitignore`, so Git skips it. If a key does leak, delete it in AI Studio and create a new one.

## Problems

| What you see | What to do |
|---|---|
| `GEMINI_API_KEY is missing` | The file must be called exactly `.env`, in the project folder. Windows may have named it `.env.txt` |
| `AuthenticationError`, or `API key not valid` | Copy the key again, without spaces |
| `RateLimitError`, or 429 | You reached the plan's limit. Wait a minute. If it continues, you may have used up the day: try again tomorrow, or set `AURORA_MODEL=gemini-3.5-flash-lite` |
| `NotFoundError`, or "model not found" | Models get retired. Find a current name in the provider's documentation and set `AURORA_MODEL` |
| `ModuleNotFoundError` | Activate the environment, then run `pip install -r requirements.txt` again |
| PowerShell says that running scripts is disabled | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or use Command Prompt |
| `Exercise 1.1 is not finished yet` | Complete that exercise in `my_aurora/`, then try again |
