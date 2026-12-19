# 08 · Hand-made style features + gradient boosting
Count things a human would notice: length, number of bullets, em-dashes, emojis, newlines, code blocks, average sentence length. Feed to **gradient boosting** (many small decision trees, each fixing the previous one's mistakes; e.g. LightGBM). Cheap, and a nice complement to text models.
