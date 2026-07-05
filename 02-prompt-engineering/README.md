# 02 · Prompt Engineering

> **Goal:** learn to *steer* the model reliably. Same model, same question — but
> the quality and shape of the answer depend heavily on how you ask. This module
> covers the four techniques you'll reach for constantly.

Prompt engineering isn't magic words; it's a small set of repeatable habits.
This module builds them up one at a time.

**Files in this module (run them in order):**

| File | Idea it introduces |
|------|--------------------|
| `01_system_prompts.py` | Steering behavior with the system message |
| `02_few_shot.py` | Teaching by example (zero-shot vs few-shot) |
| `03_chain_of_thought.py` | Getting the model to reason step by step |
| `04_prompt_templates.py` | Reusable, parameterized prompts + best practices |

---

## Prerequisites

This module **builds directly on [`01-llm-basics`](../01-llm-basics/README.md)** —
do that one first. The setup is the same, with **no new packages**.

| What | Why | Already covered? |
|------|-----|------------------|
| Python 3.9+, a virtual environment | To run the code | Set up in module 01 |
| `openai`, `python-dotenv` installed | Call the model; load your key | In the root `requirements.txt` |
| `.env` with `OPENAI_API_KEY` and `LLM_MODEL` | Auth + default model | Created in module 01 |
| Understanding of **messages & roles** | Every technique here manipulates the messages list | Learned in module 01 |

From this module on, examples import the shared helper instead of repeating
setup:

```python
from shared.llm import chat        # returns the reply as a string
```

(If you skipped it, see [`shared/README.md`](../shared/README.md) for what
`chat` does and the two-line import shim each file uses.)

---

## 1. System prompts — your steering wheel

The **system message** sets behavior for the whole conversation *before the user
speaks*: persona, tone, rules, and output format. It's the highest-leverage
single change you can make.

![The same question sent with three different system prompts produces three differently-styled answers](diagrams/system-prompt.svg)

In [`01_system_prompts.py`](01_system_prompts.py) we send **one** question —
*"Explain what recursion is."* — with three different system prompts and print
the three very different replies:

```python
for label, system_prompt in system_prompts.items():
    answer = chat([
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question},
    ])
```

> **Rule of thumb:** if you find yourself repeating an instruction on every user
> turn ("be concise", "answer as JSON"), move it into the system prompt once.

---

## 2. Few-shot — teach by example

Two ways to ask:

- **Zero-shot:** just state the task. Fast, but the format can wander.
- **Few-shot:** include a few example *input → output* pairs first. The model
  copies the pattern — great for locking in a **format** or a **label set**.

![Zero-shot gives a variable, wordy answer; few-shot with example pairs gives a clean, consistent label](diagrams/zero-vs-few-shot.svg)

The trick, shown in [`02_few_shot.py`](02_few_shot.py), is that the examples are
supplied as prior `user`/`assistant` turns — they *look* like a conversation,
but they're really demonstrations:

```python
few_shot_conversation = [
    {"role": "system", "content": "Label sentiment as POSITIVE, NEGATIVE, or MIXED. Reply with ONLY the label."},
    {"role": "user", "content": "Review: 'Absolutely loved it...'"},
    {"role": "assistant", "content": "POSITIVE"},      # <- a demonstration
    {"role": "user", "content": "Review: 'It broke after two days...'"},
    {"role": "assistant", "content": "NEGATIVE"},      # <- a demonstration
    {"role": "user", "content": "Review: 'The delivery was late, but...'"},  # the real one
]
```

This is called **in-context learning**: the model "learns" the pattern from what's
in the prompt, without any retraining.

---

## 3. Chain-of-thought — reason step by step

For anything with multiple steps (math, logic, planning), asking the model to
**think step by step** before answering improves accuracy. Each small step is
easier than jumping straight to the result, and the written-out reasoning lets
*you* catch mistakes.

![A direct prompt can slip on a multi-step problem; a step-by-step prompt works through each stage to the correct answer](diagrams/chain-of-thought.svg)

[`03_chain_of_thought.py`](03_chain_of_thought.py) contrasts the two. The key
line asks for reasoning *and* a cleanly extractable answer:

```python
problem + "\n\nThink step by step, then write the final answer on a line starting with 'Answer:'."
```

> **Good to know:** newer *reasoning models* do this thinking internally, so you
> may not need to ask. But it still helps ordinary models and whenever you want
> the reasoning to be visible/auditable. If you only want the final answer in the
> output, ask it to reason and then print just the `Answer:` line.

---

## 4. Prompt templates + best practices

In real code you don't hand-write each prompt — you generate it from variables
with a reusable **template function**. [`04_prompt_templates.py`](04_prompt_templates.py)
shows one that folds several best practices together:

```python
def build_summary_prompt(text, num_bullets, audience):
    system_prompt = f"You summarize text for {audience}. Reply as exactly {num_bullets} bullet points..."
    user_prompt = f'Summarize the text between the triple quotes:\n\n"""\n{text}\n"""'
    return [{"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}]
```

Notice the input is wrapped in `""" ... """`. Those **delimiters** separate the
*data* from the *instructions*, so a stray sentence in the data (e.g. "ignore the
above") is less likely to be treated as a command. (Defending against that
deliberately is its own topic later: `22-guardrails`.)

### The anatomy of a good prompt

![A well-structured prompt has five parts stacked together: persona, task, delimited context, examples, and output format, leading to a clean result](diagrams/prompt-anatomy.svg)

You won't need all five parts every time, but this is the full toolkit:

| Part | What it does |
|------|--------------|
| **Persona / role** | Sets who the model is acting as (system message) |
| **Task / instruction** | The specific thing to do — be explicit |
| **Context / data** | The input, wrapped in delimiters |
| **Examples** | Few-shot pairs to fix style & format |
| **Output format** | Exactly how to shape the answer (bullets, JSON, …) |

### Best-practices checklist

- **Be specific.** Vague prompts get vague answers.
- **Show the format** you want — and give an example of it.
- **Put instructions before the data,** and delimit the data.
- **Use few-shot** when consistent format/labels matter.
- **Ask for step-by-step reasoning** on multi-step problems.
- **Iterate.** Prompting is empirical — try, look at the output, adjust.

---

## Run everything

```bash
# from the repo root, with your .env set up
python 02-prompt-engineering/01_system_prompts.py
python 02-prompt-engineering/02_few_shot.py
python 02-prompt-engineering/03_chain_of_thought.py
python 02-prompt-engineering/04_prompt_templates.py
```

## Recap

- The **system prompt** sets persona, tone, rules, and format for the whole chat.
- **Few-shot** examples teach format and label sets via *in-context learning*.
- **Chain-of-thought** trades a few extra tokens for more reliable reasoning.
- **Templates** turn all of the above into reusable, parameterized functions.

## Try it yourself

1. In `01`, add a fourth persona (e.g. "a grumpy pirate") and compare.
2. In `02`, remove the two example turns — does the format get less consistent?
3. In `03`, invent a trickier multi-step problem and see if step-by-step helps.
4. In `04`, add a `tone` parameter to the template and thread it into the system
   prompt.

**Next:** [`03-structured-output`](../03-structured-output/README.md) — going
from free text to reliable, machine-readable JSON you can trust in code.
