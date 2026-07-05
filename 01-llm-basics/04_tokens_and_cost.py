"""
04 · Tokens and cost
====================
LLMs don't read characters or words — they read TOKENS (chunks of text, roughly
4 characters / 0.75 words in English). Everything is measured and billed in
tokens, split into:

  - prompt tokens      : everything you send IN
  - completion tokens  : everything the model generates OUT

Two practical skills:
  1. Estimate tokens BEFORE a call (to stay within the context window & budget).
  2. Read the ACTUAL usage AFTER a call (returned on every response).

Run it (from the repo root):
    python 01-llm-basics/04_tokens_and_cost.py
"""

import tiktoken
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"
prompt_text = "Explain what a token is in two sentences."

# --- 1. Estimate tokens locally, BEFORE sending -------------------------------
# tiktoken is OpenAI's tokenizer. It counts tokens with no API call (and no cost).
tokenizer = tiktoken.encoding_for_model(MODEL)
estimated_prompt_tokens = len(tokenizer.encode(prompt_text))
print("Estimated prompt tokens:", estimated_prompt_tokens)

# --- 2. Make the call and read the ACTUAL usage -------------------------------
response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": prompt_text}],
)
token_usage = response.usage  # present on every non-streamed response
print("Reply:", response.choices[0].message.content)
print(
    f"Usage -> prompt: {token_usage.prompt_tokens}, "
    f"completion: {token_usage.completion_tokens}, total: {token_usage.total_tokens}"
)

# --- 3. Turn tokens into dollars ----------------------------------------------
# Prices are per 1,000,000 tokens and CHANGE over time — always check current
# pricing for your model. These numbers are illustrative only.
price_per_million_tokens = {"input": 0.15, "output": 0.60}  # example: gpt-4o-mini
estimated_cost = (
    token_usage.prompt_tokens / 1_000_000 * price_per_million_tokens["input"]
    + token_usage.completion_tokens / 1_000_000 * price_per_million_tokens["output"]
)
print(f"Estimated cost: ${estimated_cost:.6f}")

# Why this matters: a long conversation re-sends its whole history every turn,
# so token counts (and cost) grow with the conversation. Module 07,
# context-engineering, is all about managing this.
