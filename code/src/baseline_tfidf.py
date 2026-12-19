"""EXP-001 baseline: TF-IDF (word + char n-grams) -> Logistic Regression, 5-fold CV.
Usage on Kaggle: python baseline_tfidf.py path/to/config.json
Column names come from the config (they are unverified assumptions)."""
import json, sys
import numpy as np, pandas as pd
from scipy.sparse import hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, log_loss
from sklearn.model_selection import StratifiedKFold


def main(cfg_path):
    cfg = json.load(open(cfg_path))
    df = pd.read_csv(cfg["train_path"])
    X, y = df[cfg["text_col"]].fillna(""), df[cfg["label_col"]].astype(str)
    classes = sorted(y.unique())
    oof = np.zeros((len(df), len(classes)))
    skf = StratifiedKFold(cfg["n_splits"], shuffle=True, random_state=cfg["seed"])
    for fold, (tr, va) in enumerate(skf.split(X, y)):
        w = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
        c = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), min_df=3, sublinear_tf=True)
        Xtr = hstack([w.fit_transform(X.iloc[tr]), c.fit_transform(X.iloc[tr])]).tocsr()
        Xva = hstack([w.transform(X.iloc[va]), c.transform(X.iloc[va])]).tocsr()
        m = LogisticRegression(max_iter=1000, C=4.0).fit(Xtr, y.iloc[tr])
        oof[va] = m.predict_proba(Xva)
        print(f"fold {fold}: acc={accuracy_score(y.iloc[va], m.classes_[oof[va].argmax(1)]):.4f}")
    pred = np.array(classes)[oof.argmax(1)]
    print("CV acc", accuracy_score(y, pred), "macroF1", f1_score(y, pred, average="macro"),
          "logloss", log_loss(y, oof, labels=classes))


if __name__ == "__main__":
    main(sys.argv[1])
