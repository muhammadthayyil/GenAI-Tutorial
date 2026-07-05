"""
04 · Reusable prompt templates + best practices
===============================================
In real code you rarely hand-write each prompt. You build them from variables
with a reusable function — a "prompt template". This file shows a template that
bundles several best practices at once:

  - a clear persona + instruction in the system message
  - an explicit output format (a fixed number of bullets)
  - the input data wrapped in delimiters (triple quotes) so the model can't
    confuse the DATA with the INSTRUCTIONS

Run it (from the repo root):
    python 02-prompt-engineering/04_prompt_templates.py
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from shared.llm import chat  # noqa: E402


def build_summary_prompt(text: str, num_bullets: int, audience: str) -> list[dict]:
    """Return a messages list for summarizing `text` for a given audience.

    Parameterizing the prompt means one template serves many cases — no copy-paste.
    """
    system_prompt = (
        f"You summarize text for {audience}. "
        f"Reply as exactly {num_bullets} concise bullet points, and nothing else."
    )
    # Delimiters (the triple quotes) separate the DATA from the INSTRUCTION.
    user_prompt = f'Summarize the text between the triple quotes:\n\n"""\n{text}\n"""'
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]


article = (
    "The city council approved a new bike-lane network spanning 40 kilometers. "
    "Construction begins next spring and is expected to cut downtown car traffic "
    "by an estimated 15 percent while improving cyclist safety."
)

# One template, different parameters -> different prompts, zero code duplication.
print("=== For a busy executive (2 bullets) ===")
print(chat(build_summary_prompt(article, num_bullets=2, audience="a busy executive")))

print("\n=== For a 10-year-old (3 bullets) ===")
print(chat(build_summary_prompt(article, num_bullets=3, audience="a 10-year-old")))
