import sys
from pathlib import Path

import pandas as pd
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent / "projet-medicaments"
sys.path.insert(0, str(ROOT / "src"))
from variables import tableau_numerique

brut = pd.read_excel(ROOT / "data/brut/ref-des-medicaments-cnops-2014.xlsx")
X, y = tableau_numerique(brut)
idx = brut.index
train_i, test_i = train_test_split(idx, test_size=0.25, random_state=42)
mol_train = set(brut.loc[train_i, "DCI1"].astype(str))
mol_test = set(brut.loc[test_i, "DCI1"].astype(str))
communes = mol_train & mol_test
print("molecules train", len(mol_train), "test", len(mol_test), "des deux cotes", len(communes))
print("part du test dont la molecule est aussi dans le train", round(len(communes) / len(mol_test), 3))

simples = ["dosage", "ppv", "ph", "prix_br", "taux_remboursement", "log_ppv"]
x_tr, x_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42)
for label, cols in (("avec_groupe", list(X.columns)), ("sans_groupe", simples)):
    hgb = HistGradientBoostingClassifier(
        learning_rate=0.08, max_iter=200, max_depth=6, random_state=42
    )
    hgb.fit(x_tr[cols], y_tr)
    logit = Pipeline([
        ("echelle", StandardScaler()),
        ("modele", LogisticRegression(C=1.0, max_iter=1000, random_state=42)),
    ])
    logit.fit(x_tr[cols], y_tr)
    print(label, "hgb", round(f1_score(y_te, hgb.predict(x_te[cols]), pos_label=1), 4),
          "logit", round(f1_score(y_te, logit.predict(x_te[cols]), pos_label=1), 4))
