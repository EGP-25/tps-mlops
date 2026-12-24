import importlib.util
import shutil
import sys

print("python", sys.version)
for name in ("pandas", "sklearn", "mlflow", "yaml", "matplotlib", "openpyxl"):
    print(name, "OK" if importlib.util.find_spec(name) else "MISSING")
print("pdflatex", shutil.which("pdflatex"))
print("xelatex", shutil.which("xelatex"))
