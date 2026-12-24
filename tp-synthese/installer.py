import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent / "projet-medicaments"
py = root / ".venv" / "Scripts" / "python.exe"
if not py.exists():
    subprocess.check_call([sys.executable, "-m", "venv", str(root / ".venv")])
for paquet in ("pandas", "openpyxl", "scikit-learn", "pyyaml", "matplotlib", "mlflow"):
    subprocess.check_call([
        str(py), "-m", "pip", "install", paquet,
        "--timeout", "180",
        "--trusted-host", "pypi.org",
        "--trusted-host", "files.pythonhosted.org",
    ])
