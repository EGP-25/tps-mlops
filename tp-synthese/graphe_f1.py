import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

noms = [
    "HistGradientBoosting",
    "Boosting simple",
    "Arbre de decision",
    "k plus proches voisins",
    "Regression logistique",
]
f1 = [0.8218, 0.7924, 0.7900, 0.7429, 0.6462]
fig, ax = plt.subplots(figsize=(8, 4.2))
couleurs = ["#1b4f72", "#2874a6", "#1a5276", "#b9770e", "#922b21"]
ax.barh(noms[::-1], f1[::-1], color=couleurs[::-1])
ax.axvline(0.75, color="#922b21", linestyle="--", label="seuil 0,75")
ax.set_xlim(0, 1)
ax.set_xlabel("F1 de la classe generique (jeu de test)")
ax.legend(loc="lower right")
fig.tight_layout()
dest = Path(__file__).resolve().parent / "compte-rendu" / "figures" / "comparaison_f1.png"
fig.savefig(dest, dpi=140)
print(dest)
