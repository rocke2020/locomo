# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

LoCoMo (Long-term Conversational Memory) is an evaluation benchmark for testing very long-term conversational memory of LLM agents, published at ACL 2024. It contains 10 annotated multi-session conversations spanning months, with QA and event summarization tasks.

## Environment Setup

```bash
conda create --name <env> --file requirements.txt   # Linux-64, Python 3.9, CUDA 11.7
source scripts/env.sh                                # Sets API keys + path vars
```

Required API keys (set in `scripts/env.sh`): `OPENAI_API_KEY`, `GOOGLE_API_KEY`, `ANTHROPIC_API_KEY`, `HF_TOKEN`.

## Common Commands

```bash
# Evaluate LLMs on QA task
bash scripts/evaluate_gpts.sh
bash scripts/evaluate_claude.sh
bash scripts/evaluate_gemini.sh
bash scripts/evaluate_hf_llm.sh

# Evaluate RAG-augmented models
bash scripts/evaluate_rag_gpts.sh

# Generate synthetic conversations
bash scripts/generate_conversations.sh

# Generate observations/summaries for RAG databases
bash scripts/generate_observations.sh
bash scripts/generate_session_summaries.sh

# Run a single evaluation directly
python3 task_eval/evaluate_qa.py \
    --data-file ./data/locomo10.json \
    --out-file ./outputs/locomo10_qa.json \
    --model gpt-4-turbo --batch-size 20
```

## Codes Architecture

- **`data/`** — Dataset files. `locomo10.json` is the primary benchmark (10 conversations). `msc_personas_all.json` has persona templates from the MSC dataset.
- **`task_eval/`** — Evaluation pipeline. `evaluate_qa.py` is the entry point. `evaluation.py` has scoring functions (F1, BERT score, ROUGE-L). Model-specific utils: `gpt_utils.py`, `claude_utils.py`, `gemini_utils.py`, `hf_llm_utils.py`. `rag_utils.py` handles retrieval (DPR/Contriever).
- **`generative_agents/`** — Conversation generation framework. Two LLM agents with personas converse over multiple sessions. Includes event generation, memory modules, and BLIP captioning.
- **`global_methods.py`** — Shared LLM API wrappers (OpenAI, Anthropic, Gemini) used across both generation and evaluation.
- **`prompt_examples/`** — In-context examples for generation prompts (persona, events, facts, captions, graphs).
- **`scripts/`** — Shell entry points that source `env.sh` then call Python evaluation/generation code.
- **`tests/`** — Data exploration scripts.
- **`docs/`** — Dataset structure documentation with detailed field descriptions and anomaly analysis.
- **`static/`** — Project website assets (paper PDF, CSS, images).

## Key Design Decisions

- All Python scripts use `sys.path.insert(0, ...)` to import from project root — no package installation needed.
- The OpenAI SDK used is v0.28 (pre-1.0 API: `openai.ChatCompletion.create`), not the modern client-based API.
- QA evaluation uses different scoring per category: multi-hop (cat 1) uses comma-split macro F1; temporal/open-domain/single-hop (cats 2-4) use token-level F1; adversarial (cat 5) checks for "no information available".
- RAG evaluation supports DPR and Contriever retrievers with configurable top-k.
- Image turns store metadata (`img_url`, `blip_caption`, `query`) but images are not distributed — only captions enter the evaluation context.
