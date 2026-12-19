# 01 · The problem: guessing which AI wrote a text
**Simple idea:** Every person has a handwriting. Every LLM has a "writing habit" too: favourite words, how it uses lists, how long it talks, how it apologises. We look at a short text and guess whose habit it is.
**Name for it:** *authorship attribution* / *stylometry*. In ML terms it is **multi-class classification**: pick 1 of N labels (here N≈18, unverified).
**Why it's hard:** models are trained on similar data, so habits overlap, and short texts have little evidence.
**Used in:** the whole project.
