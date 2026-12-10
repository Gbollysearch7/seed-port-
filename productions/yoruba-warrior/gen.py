#!/usr/bin/env python3
"""Legendary Yoruba warrior: same prompt on Seedream v5.5 and Nano Banana 3 (Atlas Cloud), portrait 2:3.
Usage: gen.py [seedream|nanobanana ...]. Skips existing outputs. Key: ATLAS_CLOUD_API_KEY (env or SEED PORTFOLIO/.env)."""
import os, sys, json, time, requests, concurrent.futures as cf
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ENV = ROOT.parents[1] / ".env"
KEY = os.environ.get("ATLAS_CLOUD_API_KEY") or next(l.split("=", 1)[1].strip() for l in ENV.read_text().splitlines()
                                                    if l.startswith("ATLAS_CLOUD_API_KEY="))
BASE, H = "https://api.atlascloud.ai/api/v1", {"Authorization": f"Bearer {KEY}"}

PROMPT = (
 "Cinematic photoreal portrait of a legendary Yoruba warrior general of the old Oyo Empire, West Africa, a man in his late "
 "thirties with deep dark-brown skin, powerful battle-hardened build, shaved head, short dense beard, three fine parallel "
 "vertical Yoruba tribal marks (pele) on each cheek, calm fierce eyes looking straight into the lens. He wears a hand-woven "
 "aso-oke wrap in deep indigo and rust with gold thread over one shoulder, a sleeveless dark leather war tunic studded with "
 "rows of cowrie shells, layered red coral and brass bead necklaces of a chief, leather-bound protective amulets (tira) tied on "
 "his upper arms, and an iron cuff on each wrist. In his right hand a broad curved iron cutlass (ada) with a carved wooden "
 "hilt rests against his shoulder; on his left arm a round shield of stretched cowhide with a painted indigo pattern. Behind "
 "him, out of focus, the red laterite earth and mud walls of an ancient Yoruba city at golden hour, warm dust in the air, "
 "faint silhouettes of his cavalry. Low camera angle, 85mm lens, shallow depth of field, warm low sun rim-lighting his "
 "shoulders with soft fill on the face, rich contrast. Pore-level skin texture, sweat sheen, scars on his forearms, natural "
 "asymmetry, living eyes with catch-lights. Regal, heroic, mythic. No text, no watermark.")

JOBS = {
 "seedream": {"model": "bytedance/seedream-v5.5/text-to-image", "size": "2336*3504",
              "output_format": "png"},
 "nanobanana": {"model": "google/nano-banana-3/text-to-image", "aspect_ratio": "2:3", "resolution": "2k",
                "thinking_level": "high"},
}

def go(name):
    out = ROOT / f"yoruba-warrior-{name}-v1.png"
    if out.exists(): return f"skip {name}"
    payload = {**JOBS[name], "prompt": PROMPT}
    r = requests.post(f"{BASE}/model/generateImage", headers={**H, "Content-Type": "application/json"}, json=payload, timeout=120)
    if r.status_code >= 400: return f"FAIL {name} submit {r.status_code}: {r.text[:300]}"
    jid = r.json().get("data", r.json())["id"]
    (ROOT / f"yoruba-warrior-{name}-v1.json").write_text(json.dumps({"id": jid, "input": payload}, indent=1))
    t0 = time.time()
    while True:
        time.sleep(5)
        j = requests.get(f"{BASE}/model/prediction/{jid}", headers=H, timeout=60).json().get("data")
        if j["status"] == "completed": break
        if j["status"] == "failed": return f"FAIL {name}: {j.get('error')}"
        if time.time() - t0 > 600: return f"TIMEOUT {name} id={jid}"
    out.write_bytes(requests.get(j["outputs"][0], timeout=300).content)
    meta = json.loads((ROOT / f"yoruba-warrior-{name}-v1.json").read_text()); meta["result"] = {**j, "outputs": [out.name]}
    (ROOT / f"yoruba-warrior-{name}-v1.json").write_text(json.dumps(meta, indent=1))
    return f"DONE {name} -> {out.name}  price={j.get('price')}  {int(time.time()-t0)}s"

with cf.ThreadPoolExecutor(2) as ex:
    for r in ex.map(go, sys.argv[1:] or list(JOBS)): print(r, flush=True)
