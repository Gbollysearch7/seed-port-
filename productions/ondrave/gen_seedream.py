#!/usr/bin/env python3
"""ONDRAVE stills on Atlas Cloud, ByteDance Seedream 5.5. Usage: gen_seedream.py <stage|job name> ...   (stages: cast, products, set, frames)
Skips images that already exist; delete one to re-roll it. Writes <image>.json with prompt and references beside each image.
Key: ATLAS_CLOUD_API_KEY from the environment."""
import base64, json, os, sys, time, requests
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from jobs_models import JOBS
ROOT = Path(__file__).resolve().parent
BASE, H = "https://api.atlascloud.ai/api/v1", {"Authorization": f"Bearer {os.environ['ATLAS_CLOUD_API_KEY']}"}

def go(name):
    j = JOBS[name]; out = ROOT / j["out"]
    if out.exists(): return f"skip {name}"
    out.parent.mkdir(parents=True, exist_ok=True)
    refs = j.get("refs", [])
    body = {"model": f"bytedance/seedream-v5.5/{'edit' if refs else 'text-to-image'}", "prompt": j["prompt"],
            "size": j.get("size", "2816*1584"), "output_format": "jpeg"}
    if refs:
        body["reference_images"] = [f"data:image/{'png' if r.endswith('png') else 'jpeg'};base64," + base64.b64encode((ROOT / r).read_bytes()).decode() for r in refs]
    r = requests.post(f"{BASE}/model/generateImage", headers=H, json=body, timeout=180)
    if r.status_code >= 400: return f"FAIL {name}: {r.status_code} {r.text[:300]}"
    pid, t0 = r.json()["data"]["id"], time.time()
    while time.time() - t0 < 420:
        time.sleep(4)
        try: d = requests.get(f"{BASE}/model/prediction/{pid}", headers=H, timeout=60).json()["data"]
        except Exception: continue
        if d["status"] in ("completed", "succeeded"): break
        if d["status"] == "failed": return f"FAIL {name}: {d.get('error')}"
    else: return f"TIMEOUT {name} id={pid}"
    out.write_bytes(requests.get(d["outputs"][0], timeout=180).content)
    out.with_suffix(".json").write_text(json.dumps({"model": body["model"], "size": body["size"], "refs": refs, "prompt": j["prompt"], "id": pid, "price": d.get("price")}, indent=1))
    return f"ok   {name} {int(time.time()-t0)}s price={d.get('price')}"

names = [n for n in JOBS if n in sys.argv[1:] or JOBS[n]["stage"] in sys.argv[1:]]
with ThreadPoolExecutor(15) as ex:
    for m in ex.map(go, names): print(m, flush=True)
