# Prompt Optimizer with RL Feedback Loop

A production-grade **meta-model** platform that analyzes, rewrites, and optimizes user prompts using
**reinforcement learning** and **human/automated feedback**. This repository contains an MVP that
meets key deliverables with clean, extensible code and docs.

## Quickstart

```bash
# 1) Create and activate a virtual environment (recommended)
python -m venv .venv && . .venv/bin/activate  # on Windows: .venv\Scripts\activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the unified API gateway (dev)
uvicorn src.api_gateway.main:app --reload

# 4) Try: optimize a prompt (in another terminal)
curl -X POST http://127.0.0.1:8000/optimize_prompt -H "Content-Type: application/json" -d @data/samples/sample_request.json
```

- API docs (once running): `http://127.0.0.1:8000/docs`
- The gateway composes: analysis → optimization → feedback logging → metrics.

## Project Structure

```
prompt-optimizer-rlhf/
├── src/
│   ├── api_gateway/          # Unified API (FastAPI)
│   ├── common/               # Shared schemas, config, utils, rewards
│   ├── prompt_analysis/      # NLP-based analysis + quality scoring
│   ├── rl_engine/            # RL optimization (PPO-like skeleton), policy, replay
│   ├── feedback/             # Human/auto feedback + RLHF (Bradley–Terry)
│   └── metrics/              # A/B testing + metrics tracking
├── data/samples/             # Tiny synthetic samples
├── docs/                     # Architecture, API spec, evaluation plan, etc.
├── tests/                    # Lightweight tests
├── requirements.txt
├── docker-compose.yml
├── Makefile
└── README.md
```

## What’s Implemented (MVP)

- **Prompt Analysis**: heuristic & ML-ready pipeline for quality indicators.
- **RL Engine (skeleton)**: policy interface + PPO-like loop (stub), safe fallbacks.
- **Feedback/Preference Learning**: Bradley–Terry pairwise ranking, active learning hooks.
- **Metrics & A/B Testing**: effect size, p-value, CI via bootstrap.
- **Unified Output Schema** consistent with the specification, returned by API.

## Run a Demo

```bash
uvicorn src.api_gateway.main:app --reload
# POST the sample request
curl -X POST http://127.0.0.1:8000/optimize_prompt -H "Content-Type: application/json" -d @data/samples/sample_request.json
```

Check the console logs for optimization steps and a simulated convergence time.

## Notes

- The RL and NLP pieces are **ready for real models**: connect HuggingFace/trl or custom models.
- All components are importable and testable without network access.
- See `docs/REQUIREMENTS_TRACEABILITY.md` to map PDF requirements → implementation.
