# Week 1, Day 1: My First LLM Call

A small Python script that sends a question to an LLM through the Groq API and prints the answer.

## What I learned

- An API lets my code send a request to a model and get a response.
- A message has a `role` (who is speaking) and `content` (what is said).
- The API key stays in a `.env` file, which is not pushed to GitHub.
- The answer is inside `response.choices[0].message.content`.

## Model used

`openai/gpt-oss-120b`, running on Groq

## How to run

1. Create a `.env` file in this folder:
   ```
   GROQ_API_KEY=your_key_here
   ```
2. Install the packages:
   ```powershell
   uv sync
   ```
3. Run the script:
   ```powershell
   uv run Hello_llm.py
   ```

## An error I fixed

`invalid value for role`: I had written `"role"` in quotes instead of using my variable, and added an extra space in `"user "`.