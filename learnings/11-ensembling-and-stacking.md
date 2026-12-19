# 11 · Ensembling & stacking
Several different models vote; mistakes partly cancel. **Averaging** probabilities is the easy version. **Stacking** trains a small model on top of the others' OOF predictions. Works best when models are *different* (linear TF-IDF + transformer + features).
