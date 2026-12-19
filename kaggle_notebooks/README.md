# Kaggle notebooks
Notebooks here are templates. Run them on Kaggle (GPU for training).
## Getting our code onto Kaggle
Option A (simple): zip `code/src` and upload as a Kaggle Dataset named `ntl-code`; add it to the notebook; then `sys.path.append('/kaggle/input/ntl-code')`.
Option B: `git clone` the repo in the notebook (only if internet is enabled).
## After each run
Copy: notebook version, CV score, LB score, runtime into `logs/experiments.md`.
