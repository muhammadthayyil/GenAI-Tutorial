# `shared/` — code reused across modules

This folder holds the small amount of code that many modules need, so we don't
copy-paste it everywhere.

## `llm.py`

A thin wrapper around the LLM provider. It exposes three helpers:

| Helper | Returns | Use it for |
|--------|---------|------------|
| `chat(messages)` | `str` | Get a complete reply as text |
| `stream(messages)` | generator of `str` | Print the reply as it's typed |
| `get_client()` | raw `OpenAI` client | When you need a feature the helpers don't wrap |

```python
from shared.llm import chat

reply = chat([{"role": "user", "content": "Hello!"}])
print(reply)
```

### Why a wrapper?

Two reasons:

1. **Less noise.** Examples in later modules focus on the *new* idea, not on
   client setup.
2. **One provider seam.** The concepts here are provider-agnostic. Keeping the
   provider-specific code in this single file means switching providers later is
   a one-file change, not a repo-wide find-and-replace.

### Importing it from a module

The tutorial isn't installed as a package, so when a module file needs `shared`,
it adds the repo root to Python's import path first:

```python
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))  # repo root

from shared.llm import chat
```

You'll see this two-line shim at the top of files that use `shared`. Module
`01-llm-basics` doesn't use it — it calls the raw SDK on purpose, so you can see
exactly what this wrapper is hiding.
