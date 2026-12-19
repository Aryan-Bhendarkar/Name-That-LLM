# 12 · Leakage & the leaderboard
- **Leakage:** information in training that wouldn't exist for real test data (e.g. duplicates across folds, an ID that reveals the label). Gives fake-good CV. Check for duplicate/near-duplicate texts and split them together (group k-fold).
- **Public vs private LB:** public score uses part of the test set; the final ranking uses the hidden rest. Chasing the public score = overfitting to it. Trust CV more.
