import json
import urllib.request

def post(path, payload):
    req = urllib.request.Request(
        "http://127.0.0.1:5000" + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    return json.load(urllib.request.urlopen(req))

runs = post("/api/2.0/mlflow/runs/search", {"experiment_ids": ["1", "2"], "max_results": 40})
for r in runs.get("runs", []):
    info = r["info"]
    name = r["data"].get("tags", [])
    run_name = next((t["value"] for t in name if t["key"] == "mlflow.runName"), "")
    metrics = ",".join(m["key"] + "=" + str(m["value"]) for m in r["data"].get("metrics", []))
    print(info["experiment_id"], info["status"], run_name, info["run_id"], metrics)
