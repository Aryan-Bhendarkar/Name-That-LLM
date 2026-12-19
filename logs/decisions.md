# Decision log
Newest at the TOP. Template: Context / Decision / Why / Alternatives / Revisit when.

### DEC-003 — Treat all competition facts as unverified until read from Kaggle (2026-12-19)
- Context: Setup session couldn't reach kaggle.com; only an aggregator summary was found.
- Decision: Mark facts "unverified" in CLAUDE.md and knowledge_base; do not hardcode column names, metric, or class list.
- Why: Wrong assumptions would silently corrupt the pipeline.
- Revisit when: user pastes the Overview/Data/Rules pages or we run EDA on Kaggle.

### DEC-002 — Folder layout (2026-12-19)
- Decision: `code/`, `kaggle_notebooks/`, `knowledge_base/`, `logs/`, `learnings/`, `data/`(ignored).
- Why: Separates reusable code from thin Kaggle notebooks, and facts from history from teaching notes.

### DEC-001 — Train and infer only on Kaggle GPUs (2026-12-19)
- Context: This container has no GPU and a limited network allowlist.
- Decision: Code is written here and run on Kaggle; results are copied back into logs by hand.
- Alternatives: Local/cloud GPU (not requested).
- Revisit when: Kaggle weekly GPU quota becomes a bottleneck.
