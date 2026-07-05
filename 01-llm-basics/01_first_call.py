"""
01 · Your first LLM call
========================
The smallest possible program that talks to an LLM.

Run it (from the repo root):
    python 01-llm-basics/01_first_call.py
"""

from openai import OpenAI
from dotenv import load_dotenv

# Read OPENAI_API_KEY (and other vars) from the .env file at the repo root.
load_dotenv()

# The client reads your API key from the OPENAI_API_KEY environment variable.
client = OpenAI()

# A "chat completion" is a single request/response exchange with the model.
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "In one sentence, what is a large language model?"}
    ],
)

# The API can return several candidate replies ("choices"); we only asked for one.
print(response.choices[0].message.content)
