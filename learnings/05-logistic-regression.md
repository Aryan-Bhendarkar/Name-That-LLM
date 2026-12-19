# 05 · Logistic regression (the simple, strong baseline)
Gives each feature (word) a weight per class, adds them up, turns the sums into probabilities. Fast, hard to break, and you can read the weights to see which words point to which LLM.
- **C:** how much we trust the training data. Small C = cautious (less overfit); large C = bold.
