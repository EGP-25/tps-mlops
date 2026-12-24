import json
import sys
from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parent / "projet-medicaments"
sys.path.insert(0, str(ROOT / "src"))
from variables import COLONNES, tableau_numerique

brut = pd.read_excel(ROOT / "data/brut/ref-des-medicaments-cnops-2014.xlsx")
X, y = tableau_numerique(brut)
modele = joblib.load(ROOT / "models/model.pkl")
pred = modele.predict(X)

generique = brut.index[(brut["PRINCEPS_GENERIQUE"] == "G") & (pred == 1)][0]
princeps = brut.index[(brut["PRINCEPS_GENERIQUE"] == "P") & (pred == 0)][0]
lignes = X.loc[[generique, princeps], COLONNES].astype("float64")
print("generique", brut.loc[generique, "NOM"], brut.loc[generique, "DCI1"], "vrai", brut.loc[generique, "PRINCEPS_GENERIQUE"])
print("princeps", brut.loc[princeps, "NOM"], brut.loc[princeps, "DCI1"], "vrai", brut.loc[princeps, "PRINCEPS_GENERIQUE"])
print("predictions", modele.predict(lignes).tolist())
payload = {
    "dataframe_split": {
        "columns": COLONNES,
        "data": lignes.round(6).values.tolist(),
    }
}
out = Path(__file__).resolve().parent / "compte-rendu" / "logs" / "requete_valide.json"
out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
print(out.read_text(encoding="utf-8"))
