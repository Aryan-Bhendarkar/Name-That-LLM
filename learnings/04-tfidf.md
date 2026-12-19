# 04 · TF-IDF (turning text into numbers)
Computers need numbers. **Bag of words:** count how often each word appears. **TF-IDF** improves it: words that are common everywhere ("the") get low weight; words rare overall but frequent in this text get high weight.
- **n-grams:** pairs/triples of words ("in conclusion"). **Char n-grams:** pieces of letters ("—", "```") — great for style (punctuation, formatting).
Used in: `code/src/baseline_tfidf.py`.
