"""
01 · System prompts
===================
The system prompt is your main steering wheel. It sets the "rules of the game"
for the whole conversation — before the user says anything. Use it to control:

  - persona / role   ("You are a patient tutor.")
  - tone             (formal, playful, terse)
  - rules & limits   ("Never give medical advice.")
  - output format    ("Always answer as a JSON object.")

This file sends the SAME user question with three different system prompts so
you can see how much the system message alone changes the answer.

Run it (from the repo root):
    python 02-prompt-engineering/01_system_prompts.py
"""

import sys
from pathlib import Path

# Add the repo root to the import path so `shared` is importable (see 01-llm-basics).
sys.path.append(str(Path(__file__).resolve().parents[1]))

from shared.llm import chat  # noqa: E402

question = "Explain what recursion is."

# Only the system message changes between these three — the user question is
# identical. Watch how the tone and format shift.
system_prompts = {
    "Plain assistant": "You are a helpful assistant.",
    "For a child": "You explain ideas to a curious 8-year-old using simple words and everyday analogies.",
    "Strict format": "You always answer in exactly three short bullet points. No introduction, no conclusion.",
}

for label, system_prompt in system_prompts.items():
    answer = chat([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question},
    ])
    print(f"\n===== {label} =====")
    print(answer)
