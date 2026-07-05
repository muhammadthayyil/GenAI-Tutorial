"""
02 · Few-shot prompting
=======================
"Zero-shot" = you just ask, giving no examples.
"Few-shot"  = you include a few example input -> output pairs in the prompt.

Showing examples is often the fastest way to get a consistent FORMAT and to
teach a specific label set, without writing long instructions. This is called
"in-context learning": the model learns the pattern from the examples you put in
the prompt, not from any retraining.

Run it (from the repo root):
    python 02-prompt-engineering/02_few_shot.py
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from shared.llm import chat  # noqa: E402

review_to_classify = "The delivery was late, but the food was great."

# --- Zero-shot: just ask, no examples -----------------------------------------
zero_shot_answer = chat([
    {"role": "user", "content": f"Classify the sentiment of this review: '{review_to_classify}'"}
])
print("=== Zero-shot (no examples) ===")
print(zero_shot_answer)  # often wordy, and the wording/format varies run to run

# --- Few-shot: show example input -> output pairs first ------------------------
# The example turns below are NOT a real past conversation — they're
# DEMONSTRATIONS. They teach the model both the allowed labels and the exact,
# terse output format we want.
few_shot_conversation = [
    {"role": "system", "content": "You label a review's sentiment as POSITIVE, NEGATIVE, or MIXED. Reply with ONLY the label."},
    {"role": "user", "content": "Review: 'Absolutely loved it, best purchase this year.'"},
    {"role": "assistant", "content": "POSITIVE"},
    {"role": "user", "content": "Review: 'It broke after two days. Total waste of money.'"},
    {"role": "assistant", "content": "NEGATIVE"},
    {"role": "user", "content": f"Review: '{review_to_classify}'"},  # the real one
]
few_shot_answer = chat(few_shot_conversation)
print("\n=== Few-shot (with examples) ===")
print(few_shot_answer)  # should be just: MIXED
