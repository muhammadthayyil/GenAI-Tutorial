"""
03 · Chain-of-thought (reasoning step by step)
==============================================
For multi-step problems, asking the model to "think step by step" before giving
its final answer usually improves accuracy. Each small step is easier than
leaping straight to the answer — and you get to SEE the reasoning, which makes
mistakes easy to spot.

This file compares a "just the answer" prompt with a step-by-step one.

Run it (from the repo root):
    python 02-prompt-engineering/03_chain_of_thought.py
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from shared.llm import chat  # noqa: E402

problem = (
    "A shop starts the day with 23 apples. It sells 8 in the morning, "
    "receives a delivery of 15, then sells 12 in the afternoon. "
    "How many apples remain?"
)

# --- Direct: demand only the final answer -------------------------------------
direct_answer = chat([
    {"role": "system", "content": "Reply with only the final number, nothing else."},
    {"role": "user", "content": problem},
])
print("=== Direct answer ===")
print(direct_answer)

# --- Chain-of-thought: reason first, THEN give the answer ----------------------
# We ask for the final answer on its own line so it's still easy to extract
# programmatically, even though the model writes out its reasoning first.
chain_of_thought_answer = chat([
    {"role": "user", "content": problem + "\n\nThink step by step, then write the final answer on a line starting with 'Answer:'."},
])
print("\n=== Chain-of-thought ===")
print(chain_of_thought_answer)

# Note: newer "reasoning models" do this kind of step-by-step thinking
# internally, so you may not need to ask explicitly. But the technique still
# helps with ordinary models and whenever you want the reasoning made visible.
