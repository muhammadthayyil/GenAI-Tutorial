# 01 · LLM Basics

> **Goal:** get comfortable making LLM calls from Python. By the end you'll
> understand what a request actually contains, how conversations work, how to
> stream replies, and how tokens turn into cost.

This is the foundation for everything else in the tutorial. Take your time here.

**Files in this module (run them in order):**

| File | Idea it introduces |
|------|--------------------|
| `01_first_call.py` | The smallest possible LLM call |
| `02_messages_and_roles.py` | System / user / assistant roles; multi-turn chat |
| `03_streaming.py` | Getting the reply piece by piece (and the `await` question) |
| `04_tokens_and_cost.py` | Tokens, usage, and estimating cost |
| `05_using_shared_helper.py` | Refactoring the boilerplate into `shared/llm.py` |

---

## Prerequisites

Before running anything in this module, make sure you have all of the following.
Each item says **what** it is and **why** you need it.

### Software to install

| What | Why you need it | How to check |
|------|-----------------|--------------|
| **Python 3.9 or newer** | Runs all the code. 3.9+ is required by the modern `openai` SDK and the type hints used here. | `python --version` |
| **pip** (comes with Python) | Installs the Python packages below. | `pip --version` |
| **A virtual environment** (recommended) | Keeps this project's packages isolated from the rest of your system, so versions don't clash. | see setup below |
| **The Python packages** `openai`, `python-dotenv`, `tiktoken` | `openai` = the SDK that calls the model; `python-dotenv` = loads your API key from a file; `tiktoken` = counts tokens locally (file 04). | `pip show openai` |

### Accounts & keys

| What | Why you need it |
|------|-----------------|
| **An OpenAI account** | To obtain an API key. Create one at platform.openai.com. |
| **Billing enabled on that account** | API calls cost money (tiny amounts with `gpt-4o-mini`, but not free). Without a payment method the API returns errors. |
| **An API key** (`sk-...`) | Authenticates every request as *you*. Create it under *API keys* in the OpenAI dashboard. Treat it like a password — never commit it to git. |
| **Internet connection** | The model runs on OpenAI's servers, not your machine. |

### Environment variables

The code reads two variables from a `.env` file at the **repo root** (loaded
automatically by `python-dotenv`). Copy `.env.example` to `.env` and fill it in:

| Variable | Example | Why it exists |
|----------|---------|---------------|
| `OPENAI_API_KEY` | `sk-...` | Your secret key. The `openai` SDK reads it automatically. **Required.** |
| `LLM_MODEL` | `gpt-4o-mini` | Which model to use by default. Kept in one place so you can switch models without editing code. `gpt-4o-mini` is cheap and fast — ideal for learning. |

> **Why a `.env` file instead of pasting the key in the code?** So your secret
> never ends up in a source file you might share or commit. `.env` is listed in
> `.gitignore`, so git ignores it.

### One-time setup

```bash
# from the repo root
python -m venv .venv                 # create an isolated environment
.venv\Scripts\Activate.ps1           # activate it — Windows PowerShell
# source .venv/bin/activate          # activate it — macOS/Linux

pip install -r requirements.txt      # install openai, python-dotenv, tiktoken

copy .env.example .env               # Windows  (macOS/Linux: cp .env.example .env)
# now open .env and paste your real API key
```

You're ready when `python 01-llm-basics/01_first_call.py` prints a sentence.

---

## 1. What actually happens in an LLM call

An LLM lives on the provider's servers. Your program sends a request with your
messages; the model generates a reply; you get it back. That's it.

![How a single LLM call flows from your script to the model and back](diagrams/llm-call-flow.svg)

The key mental model: **you send text, you get text back.** Everything fancy
later — tools, RAG, agents — is still, underneath, this same request/response.

See it in [`01_first_call.py`](01_first_call.py):

```python
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "..."}],
)
print(response.choices[0].message.content)
```

> **Why `choices[0]`?** The API *can* return several candidate replies. We asked
> for one (the default), so we read the first one.

---

## 2. Messages and roles: how a "conversation" works

Here's the single most important thing to internalize early:

> **The model is stateless. It remembers nothing between calls.**

A "conversation" is an illusion you create by **re-sending the whole history**
every time. Each message has a **role** — `system` (rules/persona), `user` (the
human), or `assistant` (the model's earlier replies, which *you* append back).

![A conversation is a growing list of role-tagged messages that you re-send each turn](diagrams/conversation-loop.svg)

Walk through [`02_messages_and_roles.py`](02_messages_and_roles.py) — it asks a
question, appends the answer to `conversation`, then asks a follow-up that only
makes sense if the model "remembers" the first turn:

```python
conversation.append({"role": "assistant", "content": assistant_reply})
conversation.append({"role": "user", "content": "And its population?"})
followup_response = client.chat.completions.create(model="gpt-4o-mini", messages=conversation)
```

> **Consequence:** because you re-send the whole history each turn, longer
> conversations mean bigger requests — more tokens, more cost, and eventually
> you hit the model's **context window** (its maximum input size). Managing this
> is a whole topic later: `07-context-engineering`.

---

## 3. Streaming: show the reply as it's written

Normally you wait for the full reply, then display it. With `stream=True`, the
model sends its answer in small **chunks** as it generates them, so you can print
each piece the instant it arrives. Total time is about the same, but it *feels*
far faster.

See [`03_streaming.py`](03_streaming.py):

```python
response_stream = client.chat.completions.create(..., stream=True)
for chunk in response_stream:
    text_piece = chunk.choices[0].delta.content   # delta = "what's new in this chunk"
    if text_piece:
        print(text_piece, end="", flush=True)
```

Note `delta` (the new piece) instead of `message` (the whole thing) — that's the
one structural difference when streaming.

### "Don't you need `await` for streaming?"

**No — not here.** This tutorial uses the **synchronous** client (`OpenAI`).
Even with `stream=True`, it returns an ordinary Python iterator, so a plain
`for` loop reads it. No `await`, no `async`.

You would only reach for `await` if you deliberately used the **asynchronous**
client (`AsyncOpenAI`), whose purpose is to let your program do *other* work
while waiting on the network — useful in a web server juggling many requests,
overkill for a learning script. The rule of thumb:

| Client | How you read a stream |
|--------|-----------------------|
| `OpenAI` (sync — what we use) | `for chunk in stream:` |
| `AsyncOpenAI` (async) | `async for chunk in stream:` inside an `async def`, run with `asyncio.run(...)` |

The async equivalent is written out as a comment at the bottom of
`03_streaming.py` so you can see the difference.

---

## 4. Tokens and cost

Models don't see words — they see **tokens** (common chunks of characters).
Everything is billed in tokens, in two buckets: **prompt tokens** (what you send
in) and **completion tokens** (what the model writes out).

![Prompt tokens flow in and completion tokens come out; cost is the sum of both priced separately](diagrams/tokens-and-cost.svg)

Two skills, both in [`04_tokens_and_cost.py`](04_tokens_and_cost.py):

1. **Estimate before sending** with `tiktoken` (no API call needed):
   ```python
   tokenizer = tiktoken.encoding_for_model("gpt-4o-mini")
   estimated_prompt_tokens = len(tokenizer.encode("some text"))
   ```
2. **Read actual usage after the call** from `response.usage`:
   ```python
   token_usage.prompt_tokens, token_usage.completion_tokens, token_usage.total_tokens
   ```

Then multiply by the per-token price to estimate cost. **Prices change** — the
numbers in the file are illustrative; always check current pricing.

---

## 5. Removing the boilerplate

By now you've written `load_dotenv()` → `OpenAI()` →
`response.choices[0].message.content` several times. Every later module needs the
same thing, so the tutorial packages it once in
[`shared/llm.py`](../shared/llm.py):

```python
from shared.llm import chat, stream

full_reply = chat([{"role": "user", "content": "Hi"}])   # -> str
for text_piece in stream([...]): ...                     # -> yields str pieces
```

![Before: each module repeats setup. After: modules call one shared helper that talks to the provider](diagrams/shared-helper.svg)

[`05_using_shared_helper.py`](05_using_shared_helper.py) reproduces files 02 and
03 using the helper. From the next module on, we use `shared.llm` so each example
stays focused on its new idea. (This module used the raw SDK on purpose, so you
now know exactly what the helper hides.)

---

## Run everything

```bash
# from the repo root, with your .env set up (see Prerequisites)
python 01-llm-basics/01_first_call.py
python 01-llm-basics/02_messages_and_roles.py
python 01-llm-basics/03_streaming.py
python 01-llm-basics/04_tokens_and_cost.py
python 01-llm-basics/05_using_shared_helper.py
```

## Recap

- An LLM call is a **stateless** request/response: **text in, text out**.
- A **conversation** is a list of role-tagged messages you **re-send** each turn.
- **Streaming** shows the reply as it's generated — same time, better feel — and
  needs no `await` with the synchronous client.
- Everything is measured in **tokens**, which drive **context limits and cost**.
- Repeated setup now lives in **`shared/llm.py`**.

## Try it yourself

1. In `02`, remove the system message — how do the answers change?
2. In `03`, ask for a long answer and watch it stream in.
3. In `04`, make the prompt much longer and see how the token counts (and cost)
   move.

**Next:** [`02-prompt-engineering`](../02-prompt-engineering/README.md) — how to
steer the model with system prompts, few-shot examples, and reasoning.
