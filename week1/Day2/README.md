# Day 2: System Role and Temperature

A small Python program that sends a question to an LLM through the Groq API, with a system message that makes the model act as a strict college principal.

## What I learned

- **System role:** sets the model's identity, behaviour and rules.
- **User role:** the question or request from the user.
- **Assistant role:** the model's reply.
- **Temperature:** controls how random the output is (0 to 2 on Groq, default 1).

| Temperature | Behaviour | Good for |
|---|---|---|
| 0 to 0.3 | Consistent | Facts, rules, code |
| 0.7 to 1 | Some variety | Chat, writing |
| Above 1.5 | Very random | Experiments |

Temperature changes variety, not accuracy. The model also has no memory between API calls, so any history must be sent again.

## How the program works

1. Loads `GROQ_API_KEY` from `.env` and stops if it is missing.
2. Creates a Groq client.
3. Builds a list with a system message and a user message.
4. Calls `openai/gpt-oss-120b` with `temperature=1`.
5. Prints the full response object, then only the reply text.

## Setup

You need [uv](https://docs.astral.sh/uv/) and a Groq API key.

```powershell
uv sync
```

Create a `.env` file in this folder:

```
GROQ_API_KEY=your_key_here
```

Never commit `.env` to Git.

## Run

```powershell
uv run python System_Temperature.py
```

## Experiments to try

- Change the system message and compare the replies.
- Remove the system message.
- Run the same prompt at temperature 0, 1 and 1.8.

## Problem I faced

`ModuleNotFoundError: No module named 'groq'` appeared because I had deactivated the virtual environment, so the global Python was running. `uv run` fixes this.