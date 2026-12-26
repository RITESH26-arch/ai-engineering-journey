# Day 3: Tokens

This script sends three prompts of different kinds to a model on Groq and prints the answer, token usage and finish reason for each. It follows Episode 04, [Tokens Explained](https://www.youtube.com/watch?v=e7oU6ZCvRrw), by Padho with Pratyush.

## Setup

```bash
pip install groq python-dotenv
```

Create a `.env` file in the folder you run the script from, and add it to `.gitignore`:

```
GROQ_API_KEY=your_key_here
```

Then run the script with `python your_file.py`, using your file's name.

## What the script does

- Model: `openai/gpt-oss-120b`
- System message: asks for answers in 2-3 lines
- `max_tokens`: 300
- Prompts: a greeting, a question about the Asus Vivobook 15 (i5, 13th gen), and a question about the first LLM and who developed it

Each prompt is a separate request, so no chat history is carried over.

## Values printed

| Field | Meaning |
|---|---|
| `prompt_tokens` | Input tokens: system message, prompt and chat formatting |
| `completion_tokens` | Output tokens, including the model's hidden reasoning |
| `total_tokens` | Input plus output |
| `finish_reason` | `stop` if the model finished, `length` if it hit `max_tokens` |

## Notes

- `gpt-oss-120b` is a reasoning model, so `completion_tokens` can be much larger than the visible answer suggests.
- The system message asks for short answers. `max_tokens` is only a hard limit and can cut a reply off.
- Factual answers, such as laptop specs, should be checked against a reliable source.