# GenAI Software: A Ground-Up Tutorial

A hands-on, build-in-order tour of the core concepts, frameworks, and tools you
need to build real Generative AI software — from your very first LLM API call
all the way to production-ready systems.

Each numbered folder is a **self-contained mini-project** focused on one topic.
You work through them **in order**: later folders assume you've understood the
earlier ones.

---

## Who this is for

Developers who can write Python and want a **practical, progressive** mental
model of the GenAI landscape — not just theory, and not a firehose of every
buzzword at once. If you've never called an LLM from code before, start at
folder `01`. If you're already comfortable, skim ahead.

**Prerequisites:** basic Python, a terminal, and an API key (see *Setup* below).

---

## A note on providers

> The **concepts** in this tutorial are **provider-agnostic** — embeddings,
> tool calling, RAG, agents, and MCP work the same way whether you use OpenAI,
> Anthropic, Google, or a local model.
>
> The **code** is written against **OpenAI** (the `openai` Python SDK) so every
> example is concrete and runnable. If you ever want to swap providers, the
> `shared/` helper is the *one* place you'd change — every module calls the LLM
> through it.

---

## How this repo is structured

```
GenAI-tutorial/
├── README.md            ← you are here (the index + how to use this repo)
├── .env.example         ← copy to .env and add your API key
├── requirements.txt     ← Python dependencies (grows as you progress)
├── shared/              ← code reused by many modules (see below)
│   ├── llm.py           ← the ONE place we talk to the LLM provider
│   └── README.md
│
├── 01-llm-basics/       ← each numbered folder is one topic…
│   ├── README.md        ← concepts + diagrams for this topic
│   ├── 01_*.py          ← code, split into small steps that build up
│   ├── 02_*.py
│   └── ...
├── 02-prompt-engineering/
├── 03-structured-output/
└── ...
```

**The `shared/` folder.** After the first module you'll notice the same
setup code (create a client, load the API key, send messages) repeats
everywhere. So we package it once in [`shared/llm.py`](shared/llm.py) and import
it from later modules. This keeps every example short and keeps the
provider-specific code in a single file. Module `01` deliberately uses the *raw*
SDK so you see what's underneath before we hide it.

**Inside each module folder:**
- A **`README.md`** that explains the concepts with diagrams, in step with the
  code files.
- **Numbered `.py` files** that build up one idea at a time. Small, related
  ideas are introduced together (e.g. system prompts + few-shot); large ideas
  (e.g. RAG, agents) are broken into several files, each adding one piece.

Run any file directly, e.g.:

```bash
python 01-llm-basics/01_first_call.py
```

---

## Setup

```bash
# 1. (Recommended) create and activate a virtual environment
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your API key
#    Copy the example file, then edit .env and paste your key.
cp .env.example .env          # Windows: copy .env.example .env
```

Your `.env` should contain:

```
OPENAI_API_KEY=sk-...your-key...
LLM_MODEL=gpt-4o-mini
```

> `requirements.txt` starts small and grows as later modules introduce new
> tools (vector databases, LangChain, etc.). Each module's README notes any new
> packages it needs.

---

## The learning path

The tutorial moves through **three phases**: get comfortable *integrating* LLMs,
then *build* more complex GenAI systems, then make your code *production-ready*.

```mermaid
flowchart LR
    A["Phase 1<br/>Integrate LLMs<br/>(get the feel)"] --> B["Phase 2<br/>Build complex<br/>GenAI systems"] --> C["Phase 3<br/>Make it<br/>production-ready"]
```

### Phase 1 — Integrate LLMs (get the feel)

| # | Folder | What you'll learn |
|---|--------|-------------------|
| 01 | `01-llm-basics` | API calls, messages & roles, streaming, tokens & cost |
| 02 | `02-prompt-engineering` | System prompts, few-shot examples, chain-of-thought |
| 03 | `03-structured-output` | Getting reliable JSON out; validating with Pydantic |
| 04 | `04-tool-calling` | Letting the model call your functions (the key primitive) |
| 05 | `05-embeddings-search` | Embeddings, similarity, and vector search |
| 06 | `06-rag` | Retrieval-Augmented Generation; document parsing & chunking |
| 07 | `07-context-engineering` | What to put in the context window, and why |

### Phase 2 — Build complex GenAI systems

| # | Folder | What you'll learn |
|---|--------|-------------------|
| 08 | `08-advanced-retrieval` | Hybrid search, re-ranking, agentic RAG, GraphRAG |
| 09 | `09-multimodal` | Vision input, audio/transcription, image generation |
| 10 | `10-langchain` | Chains and abstractions over the primitives you built |
| 11 | `11-langgraph` | Stateful, cyclic agent graphs; human-in-the-loop |
| 12 | `12-agents` | The agentic loop, multi-agent systems, workflows vs. agents |
| 13 | `13-mcp` | Model Context Protocol: build a server and a client |
| 14 | `14-a2a` | Agent-to-agent delegation and discovery |
| 15 | `15-local-models` | Running open-weight models locally; trade-offs |

### Phase 3 — Make it production-ready

| # | Folder | What you'll learn |
|---|--------|-------------------|
| 16 | `16-evaluation` | Eval datasets, LLM-as-judge, testing non-deterministic output |
| 17 | `17-observability` | Tracing and debugging chains & agents |
| 18 | `18-resilience` | Retries, backoff, rate limits, fallback models |
| 19 | `19-caching` | Prompt/context caching and semantic caching |
| 20 | `20-model-routing` | Matching model to task; cost optimization; batch APIs |
| 21 | `21-prompt-management` | Versioning prompts as code; A/B testing |
| 22 | `22-guardrails` | Input/output validation, PII, prompt-injection defense |
| 23 | `23-finetuning-vs-rag` | The decision tree; when fine-tuning is (rarely) right |

> Folders are added as the tutorial is built out. If a folder isn't here yet,
> it's on the way.

---

## Conventions used throughout

- **Build up, don't dump.** Files are numbered; each adds one idea to the last.
- **A shared example domain.** Where it helps, examples revolve around a
  *personal knowledge assistant*, so you can compare how each tool solves the
  same problem.
- **Primitives before frameworks.** Phase 1 uses the raw SDK by hand.
  LangChain/LangGraph don't appear until Phase 2 — by then they'll feel like
  convenient wrappers around things you already understand.

Happy building! Start with [`01-llm-basics`](01-llm-basics/README.md).
