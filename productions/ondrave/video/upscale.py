#!/usr/bin/env python3
"""Upscale a finished film with atlascloud/video-upscaler. Usage: upscale.py <input.mp4> <out dir> [1080p|2k]. Resumes if job.json exists."""
import json, os, sys, time, requests
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2]); res = sys.argv[3] if len(sys.argv) > 3 else "1080p"
out.mkdir(exist_ok=True); jf = out / "job.json"
BASE, H = "https://api.atlascloud.ai/api/v1", {"Authorization": f"Bearer {os.environ['ATLAS_CLOUD_API_KEY']}"}
if not jf.exists():
    with open(src, "rb") as f: r = requests.post(f"{BASE}/model/uploadMedia", headers=H, files={"file": (src.name, f, "video/mp4")}, timeout=180)
    r.raise_for_status(); d = r.json().get("data", r.json()); url = d.get("download_url") or d.get("url"); time.sleep(8)
    r = requests.post(f"{BASE}/model/generateVideo", headers=H, json={"model": "atlascloud/video-upscaler", "video": url, "target_resolution": res}, timeout=120)
    if r.status_code >= 400: sys.exit(f"submit failed {r.status_code}: {r.text[:500]}")
    jf.write_text(json.dumps({"id": r.json()["data"]["id"], "model": "atlascloud/video-upscaler", "source": src.name, "target": res}, indent=1)); print("submitted", flush=True)
job, t0 = json.loads(jf.read_text()), time.time()
while time.time() - t0 < 3000:
    time.sleep(6)
    try: d = requests.get(f"{BASE}/model/prediction/{job['id']}", headers=H, timeout=60).json()["data"]
    except Exception: continue
    if d["status"] in ("completed", "succeeded"):
        (out / f"{src.stem}-up-{res}.mp4").write_bytes(requests.get(d["outputs"][0], timeout=600).content)
        job["price"] = d.get("price"); jf.write_text(json.dumps(job, indent=1)); print("DONE price", d.get("price")); break
    if d["status"] == "failed": sys.exit(f"failed: {d.get('error')}")
