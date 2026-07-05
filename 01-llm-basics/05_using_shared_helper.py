"""
05 · Using the shared helper
============================
Notice you've now written the same setup boilerplate four times: load_dotenv(),
create a client, dig the text out of response.choices[0]. Every later module
needs it too — so we packaged it into `shared/llm.py`:

    chat(messages)   -> returns the reply as a string
    stream(messages) -> yields the reply piece by piece

This file does the SAME things as files 02 and 03, but with the boilerplate
tucked away. From module 02 onward, this is the style we'll use so each example
can focus on its new idea.

Run it (from the repo root):
    python 01-llm-basics/05_using_shared_helper.py
"""

import sys
from pathlib import Path

# The tutorial isn't installed as a package, so add the repo root to the import
# path. Then `from shared.llm import ...` works no matter where you run this from.
repo_root = Path(__file__).resolve().parents[1]
sys.path.append(str(repo_root))

from shared.llm import chat, stream  # noqa: E402  (import after sys.path tweak)

# One-shot reply — compare with file 02:
full_reply = chat([{"role": "user", "content": "Say hello in three languages."}])
print(full_reply)

print("-" * 40)

# Streaming reply — compare with file 03:
for text_piece in stream([{"role": "user", "content": "Count from 1 to 5 slowly."}]):
    print(text_piece, end="", flush=True)
print()
