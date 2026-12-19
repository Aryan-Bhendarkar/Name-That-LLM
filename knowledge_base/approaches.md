# Candidate approaches (ordered cheap -> expensive)
1. TF-IDF (word + char n-grams) + Logistic Regression / linear SVM. Fast baseline. See learnings/04, 05.
2. Hand-made style features (length, punctuation counts, markdown use) + gradient boosting. See learnings/08.
3. Fine-tune a small transformer encoder (e.g. DeBERTa-style) for classification on Kaggle GPU. See learnings/06, 09.
4. Fine-tune a small LLM with LoRA as a classifier. See learnings/10.
5. Ensemble / stack the above. See learnings/11.
Pitfalls: leakage, CV vs LB mismatch, overfitting to public LB. See learnings/07, 12.
