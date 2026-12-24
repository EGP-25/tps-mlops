import importlib.util
import sys
from pathlib import Path

venv = Path(__file__).resolve().parent / "projet-medicaments" / ".venv" / "Scripts" / "python.exe"
print("venv", venv.exists())
site = Path(__file__).resolve().parent / "projet-medicaments" / ".venv" / "Lib" / "site-packages"
names = [p.name for p in site.iterdir() if p.suffix == ".dist-info" or p.is_dir()]
interesting = [n for n in names if n.lower().startswith(("pandas", "sklearn", "scikit", "mlflow", "matplotlib", "yaml", "openpyxl", "numpy"))]
print("\n".join(sorted(interesting)[:80]))
