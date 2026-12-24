import json
import shutil
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
projet = root / "projet-medicaments"
logs = root / "compte-rendu" / "logs"
figures = root / "compte-rendu" / "figures"
logs.mkdir(parents=True, exist_ok=True)
figures.mkdir(parents=True, exist_ok=True)

journal = []
for etape in ("preparer", "entrainer", "evaluer"):
    resultat = subprocess.run(
        [sys.executable, f"src/{etape}.py"],
        cwd=projet,
        text=True,
        capture_output=True,
    )
    texte = resultat.stdout + resultat.stderr
    journal.append(f"$ python src/{etape}.py\n{texte}")
    if resultat.returncode != 0:
        (logs / "pipeline_accepte.txt").write_text("\n".join(journal), encoding="utf-8")
        raise SystemExit(resultat.returncode)

metriques = json.loads((projet / "reports" / "metrics.json").read_text(encoding="utf-8"))
journal.append("metrics.json\n" + json.dumps(metriques, indent=2))
(logs / "pipeline_accepte.txt").write_text("\n".join(journal), encoding="utf-8")
shutil.copyfile(projet / "reports" / "confusion.png", figures / "confusion.png")
print("\n".join(journal))
