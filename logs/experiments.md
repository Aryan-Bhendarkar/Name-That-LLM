# Experiment log
Newest at the TOP. One entry per experiment. Copy the template. Never invent numbers.

## Template
### EXP-NNN — short title  (status: planned | running | done | abandoned)
- Date:
- Hypothesis: (what we think will happen and why)
- Setup: model/features/CV/seed/config file/Kaggle notebook version
- Results: local CV = ?, public LB = ?  (note the gap)
- Takeaway / next step:
- Learnings note(s):

---
### EXP-001 — TF-IDF + Logistic Regression baseline  (status: planned)
- Date: 2026-12-19 (planned)
- Hypothesis: word/char n-gram frequencies already carry strong "style" signals (each LLM favours certain words and formatting), so a cheap linear model sets a floor to beat.
- Setup: `code/src/baseline_tfidf.py`, 5-fold stratified CV. Needs real data columns first.
- Results: TBD
- Takeaway: TBD
- Learnings: learnings/04-tfidf.md, learnings/05-logistic-regression.md, learnings/07-cross-validation.md
