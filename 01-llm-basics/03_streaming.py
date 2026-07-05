"""
03 · Streaming responses
========================
By default you wait for the ENTIRE answer before you see anything. With
stream=True the model sends its reply in small pieces as it's generated, so you
can print each piece the moment it arrives — the "typing" effect you see in
ChatGPT. This dramatically improves *perceived* speed.

Do I need `await` here?
-----------------------
No. We're using the SYNCHRONOUS client (`OpenAI`), which returns an ordinary
iterator — a plain `for` loop reads it, no async needed. You'd only use `await`
/ `async for` if you deliberately chose the ASYNC client (`AsyncOpenAI`), which
lets your program do other work while waiting. We keep things synchronous here
to stay simple; see the note at the bottom for the async equivalent.

Run it (from the repo root):
    python 01-llm-basics/03_streaming.py
"""

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

response_stream = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Write a 4-line poem about the sea."}],
    stream=True,  # <-- the only change from a normal call
)

# A streamed response is an iterator of "chunks". Each chunk carries a small
# piece of the reply in choices[0].delta.content (delta = "what's new").
for chunk in response_stream:
    text_piece = chunk.choices[0].delta.content
    if text_piece:  # the very last chunk can be empty
        print(text_piece, end="", flush=True)

print()  # final newline

# ---------------------------------------------------------------------------
# For reference, the ASYNC version (needs `import asyncio` and AsyncOpenAI):
#
#     async def main():
#         client = AsyncOpenAI()
#         response_stream = await client.chat.completions.create(..., stream=True)
#         async for chunk in response_stream:
#             text_piece = chunk.choices[0].delta.content
#             if text_piece:
#                 print(text_piece, end="", flush=True)
#
#     asyncio.run(main())
#
# Use it when a server needs to handle many requests at once. Not needed for a
# simple script like this.
# ---------------------------------------------------------------------------
