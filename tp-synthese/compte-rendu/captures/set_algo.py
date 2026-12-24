import re
import sys
from pathlib import Path

p = Path(__file__).resolve().parents[2] / "projet-medicaments" / "params.yaml"
nom = sys.argv[1]
texte = p.read_text(encoding="utf-8")
nouveau = re.sub(r"(?m)^(  algorithme: ).+$", r"\g<1>" + nom, texte, count=1)
p.write_text(nouveau, encoding="utf-8")
print(nom)
