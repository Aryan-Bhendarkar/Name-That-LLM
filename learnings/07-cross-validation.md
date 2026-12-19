# 07 · Cross-validation (CV)
We can't peek at the test answers, so we make our own mini-exam. Split train into 5 parts; train on 4, test on the 1 left out; rotate 5 times. The average is our **CV score**.
- **Stratified:** each part keeps the same class mix.
- **Out-of-fold (OOF) predictions:** each text predicted by a model that never saw it. Needed for honest scores and for stacking.
- Goal: CV score and leaderboard (LB) move together. If not, something is leaking or test differs from train.
