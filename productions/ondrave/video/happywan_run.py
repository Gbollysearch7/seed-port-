#!/usr/bin/env python3
"""ONDRAVE 45 s film: one HappyWan reference-to-video pass on Atlas Cloud.
Usage: happywan_run.py <take name> [resolution]. Resumes polling if <take>/job.json exists. Key: ATLAS_CLOUD_API_KEY."""
import json, os, sys, time, requests
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
BASE, H = "https://api.atlascloud.ai/api/v1", {"Authorization": f"Bearer {os.environ['ATLAS_CLOUD_API_KEY']}"}
take = sys.argv[1]; res = sys.argv[2] if len(sys.argv) > 2 else "480p"
out = HERE / take; out.mkdir(exist_ok=True)
FRAMES = ["z01","z02","z03","z04","z05","z06","z07","z08b","z09","z10","z11","z12","z13b","z14"]
REFS = [f"storyboard/{f}.jpg" for f in FRAMES] + [f"characters/{n}-sheet-v2.jpg" for n in ("imani","mateo","hana","kofi","ingrid")] + ["products/zip-detail-v1.jpg", "brand/end-card-16x9.png"]
PROMPT = "prompt-45s.txt"
if take.startswith("vlog"):  # film 2: friends get dressed, then padel
    PROMPT = "prompt-vlog-45s.txt"
    REFS = [f"vlog/{k}.jpg" for k in ("k01","k02","k03","k04","k05","k06","k07b","k08b","k09c","k10c","k11b","k12c","k13c")] + [f"characters/{n}.jpg" for n in ("model-valentina-sheet-v2","model-zola-sheet-v1","model-amara-sheet-v2","kofi-sheet-v2")] + ["brand/end-card-16x9.png"]
DUR = 45
if take.startswith("shoot"):  # film 3: changing room, then campaign shoot on the padel court; sheets and prompt only
    PROMPT, DUR = "prompt-shoot-35s.txt", 35
    REFS = [f"characters/model-{n}.jpg" for n in ("valentina-sheet-v2", "zola-sheet-v1", "amara-sheet-v2", "noor-sheet-v1", "freya-sheet-v1")] + ["brand/end-card-16x9.png"]
if take.startswith("patch"):  # film 3, seconds 16-20 again
    PROMPT, DUR = "prompt-shoot-patch.txt", 4
    REFS = [f"characters/model-{n}.jpg" for n in ("valentina-sheet-v2", "zola-sheet-v1", "amara-sheet-v2", "noor-sheet-v1", "freya-sheet-v1")] + ["video/shoot1/ref-room.jpg", "video/shoot1/ref-court.jpg"]
if take.startswith("doc"):  # film 4: Zola, documentary portrait
    PROMPT, DUR, REFS = "prompt-doc-35s.txt", 35, ["characters/model-zola-sheet-v1.jpg", "brand/end-card-16x9.png"]
prompt = (HERE / PROMPT).read_text()

def upload(rel):
    for _ in range(3):
        with open(ROOT / rel, "rb") as f: r = requests.post(f"{BASE}/model/uploadMedia", headers=H, files={"file": f}, timeout=120)
        if r.ok: d = r.json().get("data", r.json()); return d.get("download_url") or d.get("url")
        time.sleep(3)
    r.raise_for_status()

jf = out / "job.json"
if not jf.exists():
    with ThreadPoolExecutor(7) as ex: urls = list(ex.map(upload, REFS))
    body = {"model": "alibaba/happywan/reference-to-video", "prompt": prompt, "reference_images": urls, "resolution": res, "duration": DUR, "aspect_ratio": "16:9", "generate_audio": True}
    time.sleep(8)
    r = requests.post(f"{BASE}/model/generateVideo", headers=H, json=body, timeout=120)
    if r.status_code >= 400: sys.exit(f"submit failed {r.status_code}: {r.text[:500]}")
    jf.write_text(json.dumps({"id": r.json()["data"]["id"], "model": body["model"], "resolution": res, "duration": DUR, "refs": REFS, "prompt": prompt}, indent=1))
    print("submitted", r.json()["data"]["id"], flush=True)
job, t0 = json.loads(jf.read_text()), time.time()
while time.time() - t0 < 3000:
    time.sleep(6)
    try: d = requests.get(f"{BASE}/model/prediction/{job['id']}", headers=H, timeout=60).json()["data"]
    except Exception: continue
    if d["status"] in ("completed", "succeeded"):
        (out / f"{take}-{res}.mp4").write_bytes(requests.get(d["outputs"][0], timeout=300).content)
        job["price"] = d.get("price"); jf.write_text(json.dumps(job, indent=1)); print("DONE", int(time.time()-t0), "s price", d.get("price")); break
    if d["status"] == "failed": sys.exit(f"failed: {d.get('error')}")
