# 03 · Metrics (how we are graded)
- **Accuracy:** % guessed right. Easy, but ignores confidence.
- **Macro F1:** average F1 per class, so rare classes matter equally.
- **Log loss:** punishes confident wrong answers heavily. Saying "99% A" when it's B hurts a lot. Lower is better.
The real metric is TBD (see knowledge_base/competition.md). Always optimise the competition's metric.
