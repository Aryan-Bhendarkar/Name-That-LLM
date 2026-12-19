# CLAUDE.md — Name That LLM (Kaggle)

Read this first. Then read `logs/decisions.md` (newest at top) and `logs/experiments.md`.

## The competition (UNVERIFIED — confirm on the Kaggle page, then edit this section)
- Kaggle competition `name-that-llm` (https://www.kaggle.com/competitions/name-that-llm).
- Task: given a short unlabeled text, predict WHICH LLM wrote it ("fingerprinting").
- Reportedly 18 candidate models from Anthropic, Google, Moonshot AI, OpenAI, Qwen, ZAI. Prize pool reportedly $50k.
- Source so far: a Digg aggregator post only (couldn't reach kaggle.com from the setup session).
- **Still unknown:** metric, file names/columns, submission format, deadline, daily submission cap, whether internet is allowed in scoring notebooks, whether it is a code competition, GPU/time limits, rules on external data/pretrained models.
  Fill these in `knowledge_base/competition.md` as soon as known and mark them verified.

## How we work
- **Code and knowledge live HERE (git repo). Training and inference run on Kaggle GPUs.** Nothing heavy runs in this container.
- Flow: write/edit code in `code/` -> sync into a Kaggle notebook (see `kaggle_notebooks/README.md`) -> run on Kaggle -> copy results (score, notes) back into `logs/experiments.md`.
- Kaggle notebooks should import code from `code/src/` (upload it as a Kaggle Dataset or paste via git clone if internet is on). Keep notebooks thin.
- Develop on branch `claude/festive-franklin-ftgtwd`. No PRs unless the user asks.

## Layout
- `code/src/` reusable python (data loading, features, models, metrics). `code/configs/` experiment configs (one yaml/json per experiment). `code/scripts/` entry points.
- `kaggle_notebooks/` notebook templates that run on Kaggle (EDA, train, infer).
- `knowledge_base/` facts: competition, data, target models, approaches, open questions, sources. Facts only, with "verified?" marks.
- `logs/experiments.md` one entry per experiment (hypothesis, setup, result, takeaway). `logs/decisions.md` one entry per decision (context, choice, why, alternatives).
- `learnings/` beginner-friendly notes on every concept we use. Index in `learnings/README.md`.
- `data/` gitignored.

## Rules for any session (maintenance is part of the job)
1. Before starting an experiment: add an entry to `logs/experiments.md` with ID `EXP-NNN`, status `planned`. After it runs: fill in results + takeaway.
2. Any non-obvious choice (model, CV scheme, metric handling, dropping data): add `DEC-NNN` to `logs/decisions.md`.
3. Any new concept introduced in code: add or extend a note in `learnings/` (simple words, analogy, tiny example) and link it from the index.
4. New fact learned about the competition/data: put it in `knowledge_base/` and say how it was verified.
5. Never fabricate scores. Unknown = "TBD". Record leaderboard (LB) AND local CV score, so we can see if they agree.
6. Explain things simply to the user; avoid jargon or define it.
7. Never commit data, model weights, or Kaggle credentials.

## Status (update at end of each session)
- Workspace scaffolded. No data seen yet. No experiments run. Next: verify competition details (DEC/KB), run `kaggle_notebooks/00_eda.ipynb` on Kaggle, then EXP-001 TF-IDF baseline.
