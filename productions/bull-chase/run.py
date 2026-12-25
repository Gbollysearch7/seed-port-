#!/usr/bin/env python3
"""Bull chase vlog, one HappyWan text-to-video take on Atlas Cloud. Usage: run.py <take>. Key: ATLAS_CLOUD_API_KEY. Resumes if job.json exists."""
import json, os, sys, time, requests
from pathlib import Path
HERE = Path(__file__).resolve().parent; out = HERE / sys.argv[1]; out.mkdir(exist_ok=True); jf = out / "job.json"
BASE, H = "https://api.atlascloud.ai/api/v1", {"Authorization": f"Bearer {os.environ['ATLAS_CLOUD_API_KEY']}"}
if not jf.exists():
    body = {"model": "alibaba/happywan/text-to-video", "prompt": (HERE / ("prompt-arena-35s.txt" if sys.argv[1].startswith("arena") else "prompt-spain-35s.txt" if sys.argv[1].startswith("spain") else "prompt-35s.txt")).read_text(), "resolution": "480p", "duration": 35, "aspect_ratio": "16:9", "generate_audio": True}
    r = requests.post(f"{BASE}/model/generateVideo", headers=H, json=body, timeout=120)
    if r.status_code >= 400: sys.exit(f"submit failed {r.status_code}: {r.text[:500]}")
    jf.write_text(json.dumps({"id": r.json()["data"]["id"], **body}, indent=1)); print("submitted", flush=True)
job, t0 = json.loads(jf.read_text()), time.time()
while time.time() - t0 < 3000:
    time.sleep(6)
    try: d = requests.get(f"{BASE}/model/prediction/{job['id']}", headers=H, timeout=60).json()["data"]
    except Exception: continue
    if d["status"] in ("completed", "succeeded"):
        (out / f"bull-chase-{sys.argv[1]}-35s-480p.mp4").write_bytes(requests.get(d["outputs"][0], timeout=300).content)
        job["price"] = d.get("price"); jf.write_text(json.dumps(job, indent=1)); print("DONE price", d.get("price")); break
    if d["status"] == "failed": sys.exit(f"failed: {d.get('error')}")
