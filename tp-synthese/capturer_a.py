import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
projet = root / "projet-medicaments"
logs = root / "compte-rendu" / "logs"
logs.mkdir(parents=True, exist_ok=True)

commandes = [
    [sys.executable, "-m", "pip", "show", "pandas", "scikit-learn", "mlflow"],
]
# versions via le python courant
code = (
    "import pandas,sklearn,platform,sys\n"
    "print('systeme', platform.platform())\n"
    "print('python', sys.version.split()[0])\n"
    "print('pandas', pandas.__version__)\n"
    "print('scikit-learn', sklearn.__version__)\n"
    "try:\n"
    " import mlflow\n"
    " print('mlflow', mlflow.__version__)\n"
    "except Exception as exc:\n"
    " print('mlflow ABSENT', exc)\n"
)
sortie = subprocess.check_output([sys.executable, "-c", code], text=True)
(logs / "versions.txt").write_text(sortie, encoding="utf-8")
print(sortie)
explore = subprocess.run(
    [sys.executable, "src/explorer.py"],
    cwd=projet,
    text=True,
    capture_output=True,
)
(logs / "exploration.txt").write_text(explore.stdout + explore.stderr, encoding="utf-8")
print(explore.stdout)
print("code", explore.returncode)
