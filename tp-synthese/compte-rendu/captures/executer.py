import os
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
projet = root / "projet-medicaments"
py = projet / ".venv" / "Scripts" / "python.exe"
logs = root / "compte-rendu" / "logs" / "live"
logs.mkdir(parents=True, exist_ok=True)
env = os.environ.copy()
env["MLFLOW_TRACKING_URI"] = "http://127.0.0.1:5000"
env["MLFLOW_DISABLE_AGENT_HINT"] = "1"
env["PYTHONIOENCODING"] = "utf-8"
env["PYTHONUTF8"] = "1"
env["PATH"] = str(projet / ".venv" / "Scripts") + os.pathsep + env.get("PATH", "")


def set_algo(nom: str) -> None:
    subprocess.check_call([str(py), str(root / "compte-rendu" / "captures" / "set_algo.py"), nom])


def run(nom: str, args: list[str], ok_codes=(0,)) -> int:
    print("RUN", nom, flush=True)
    proc = subprocess.run(
        args, cwd=projet, env=env, text=True, capture_output=True, encoding="utf-8", errors="replace"
    )
    (logs / f"{nom}.txt").write_text(proc.stdout + "\n" + proc.stderr, encoding="utf-8")
    print("CODE", nom, proc.returncode, flush=True)
    if proc.returncode not in ok_codes:
        (logs / f"{nom}-ERREUR.txt").write_text(proc.stdout + "\n" + proc.stderr, encoding="utf-8")
        print("ECHEC", nom, flush=True)
        raise SystemExit(proc.returncode)
    return proc.returncode


set_algo("boosting_simple")
run("mlflow-run", [str(py), "-m", "mlflow", "run", ".", "--env-manager", "local"])
set_algo("hist_gradient_boosting")
run("registre", [str(py), "src/registre.py"])
print("TOUT-OK", flush=True)
