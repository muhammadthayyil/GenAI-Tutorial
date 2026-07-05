"""
shared/llm.py — a tiny, provider-agnostic wrapper around the LLM API.

Why this file exists
--------------------
Every module after `01-llm-basics` needs to call an LLM. Rather than repeat the
same setup boilerplate (create a client, load the key, dig the text out of the
response) in every example, we centralize it here.

The *concepts* in this tutorial are provider-agnostic, but the *code* targets
OpenAI. If you ever wanted to swap to a different provider, THIS is the one file
you'd change — every module imports `chat` / `stream` from here.

Public helpers
--------------
    chat(messages)   -> str            : send messages, get the reply as text
    stream(messages) -> Iterator[str]  : same, but yields text as it arrives
    get_client()     -> OpenAI         : the raw client, if you need full power
"""

from __future__ import annotations

import os
from typing import Iterator

from dotenv import load_dotenv
from openai import OpenAI

# Load OPENAI_API_KEY (and LLM_MODEL) from a .env file at the repo root, if present.
load_dotenv()

DEFAULT_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

# Create the client once and reuse it (a "singleton").
_client: OpenAI | None = None


def get_client() -> OpenAI:
    """Return a shared OpenAI client (reads OPENAI_API_KEY from the environment)."""
    global _client
    if _client is None:
        _client = OpenAI()
    return _client


def chat(messages: list[dict], model: str | None = None, **kwargs) -> str:
    """Send a list of messages and return the assistant's reply as a string.

    `messages` is a list like:
        [{"role": "user", "content": "Hello"}]
    Extra keyword args (temperature, max_tokens, ...) are passed straight through.
    """
    response = get_client().chat.completions.create(
        model=model or DEFAULT_MODEL,
        messages=messages,
        **kwargs,
    )
    return response.choices[0].message.content


def stream(messages: list[dict], model: str | None = None, **kwargs) -> Iterator[str]:
    """Like `chat`, but yield the reply piece by piece as the model produces it."""
    response = get_client().chat.completions.create(
        model=model or DEFAULT_MODEL,
        messages=messages,
        stream=True,
        **kwargs,
    )
    for chunk in response:
        text_piece = chunk.choices[0].delta.content
        if text_piece:
            yield text_piece
