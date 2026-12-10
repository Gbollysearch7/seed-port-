#!/usr/bin/env python3
"""Royal Contest: a warriors' fight competition before a Yoruba king (old Oyo). Character, prop and location sheets on
Atlas Cloud Nano Banana 3. Assets only, never storyboard frames. Jobs with references wait until those exist (throne -> arena).
Usage: gen_assets.py [names...]. Skips existing outputs. Key: ATLAS_CLOUD_API_KEY (env or SEED PORTFOLIO/.env)."""
import os, sys, json, time, io, requests, concurrent.futures as cf
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ENV = ROOT.parents[1] / ".env"
KEY = os.environ.get("ATLAS_CLOUD_API_KEY") or next(l.split("=", 1)[1].strip() for l in ENV.read_text().splitlines()
                                                    if l.startswith("ATLAS_CLOUD_API_KEY="))
BASE, H = "https://api.atlascloud.ai/api/v1", {"Authorization": f"Bearer {KEY}"}
T2I, EDIT = "google/nano-banana-3/text-to-image", "google/nano-banana-3/edit"
SEEDREAM_T2I, SEEDREAM_EDIT = "bytedance/seedream-v5.5/text-to-image", "bytedance/seedream-v5.5/edit"
SEEDREAM_SIZE = {"16:9": "2816*1584", "21:9": "3136*1344"}
HERO_REF = ROOT.parent / "yoruba-warrior" / "yoruba-warrior-nanobanana-v1.png"

WORLD = ("SETTING: the royal city of Old Oyo, the Yoruba empire of West Africa (present-day Nigeria), around 1750, a legendary "
         "and historically grounded world. Authentic Yoruba material culture: hand-woven aso-oke and indigo adire cloth, coral "
         "and glass beads, cowrie shells, brass, wrought iron, carved wood, leather and red laterite earth. ")
REAL = ("Real photography, true-to-life colour, subtle film grain, natural imperfections, believable and lived-in, not a "
        "render, not a cartoon, not a costume-party look. No text, no captions, no labels, no numbers, no watermark. ")
CHAR = ("ONE photorealistic CHARACTER REFERENCE SHEET, horizontal 16:9, split into THREE equal vertical panels side by side "
        "with thin white gutters, all three showing the SAME person with an identical face, tribal marks, hair, skin and "
        "costume. Every panel uses the same plain warm light-grey seamless studio backdrop and the same soft even key light "
        "with gentle fill, true-to-life deep skin tones with rich shadow detail. PANEL 1 (left): front-facing head-and-shoulders "
        "close-up, looking straight into the lens, sharp detail on eyes, skin texture and facial marks. PANEL 2 (middle): "
        "three-quarter view head-and-shoulders close-up turned to the left, showing the head, headwear, ears, jewellery and "
        "marks from the side. PANEL 3 (right): FULL-LENGTH COSTUME panel, the whole body head to toe, standing facing camera, "
        "feet fully inside the frame, so every garment, bead, amulet, weapon and the footwear read clearly. 85mm lens for the "
        "close-ups, 50mm for the full length. Pore-level skin texture, natural asymmetry, living eyes with catch-lights. ")
PROP = ("ONE photorealistic PROP REFERENCE SHEET, horizontal 16:9, split into THREE equal vertical panels side by side with "
        "thin white gutters, all three showing the SAME object(s) with identical design, materials, wear and colours, on a "
        "warm light-grey seamless studio background with soft even light and gentle contact shadows. No people, no hands. ")
LOCS = ("ONE photorealistic LOCATION REFERENCE SHEET, horizontal 16:9, split into THREE equal vertical panels side by side "
        "with thin white gutters, all three showing the SAME place with identical architecture, materials and light. "
        "Completely empty of people and animals. ")

THRONE = ("THE ROYAL SEAT: a carved dark iroko-wood throne stool with a tall back, its seat and back fully covered in "
          "intricate glass beadwork in coral red, cobalt blue, white and gold forming interlocking patterns and a stylised "
          "beaded bird on the crest, a spotted leopard skin draped over the seat and a smaller one as a footrest, set on a low "
          "raised platform of polished red earth with three steps. Above it stands a huge royal state umbrella (parasol) of "
          "crimson velvet and gold-embroidered cloth with a deep fringe, on a tall carved pole. ")
ARENA = ("THE ROYAL ARENA: an open-air, roughly circular amphitheatre inside the palace walls of Old Oyo. In the centre a "
         "level fighting ring of packed pale-ochre sand about fifteen metres across, its edge marked by a ring of white chalk "
         "and a low border of laid palm fronds. Around it rise five tiers of broad stepped seating built of red laterite "
         "rammed earth, worn smooth, with short carved wooden posts at intervals and woven palm-mat shade awnings on "
         "slender poles over the upper tiers. On the north side, facing the ring, the royal dais: a deep shaded veranda of the "
         "palace with red earthen walls and a row of tall carved Yoruba veranda pillars (opo) showing figures of warriors on "
         "horseback and kneeling women, a steep thatched roof above, and in front of it the king's raised seat exactly as in "
         "image 1 with its crimson parasol. Clay pots of oil-lamp torches on iron stands circle the ring. Beyond the walls: "
         "palm trees, baobab and a hazy pale harmattan sky. Hot late-afternoon sun from the west, long shadows, warm dust "
         "in the air. ")

JOBS = {  # name: (folder, endpoint, [refs], prompt)
 # ---------------- characters ----------------
 "akinola-hero": ("characters", EDIT, [HERO_REF], CHAR + WORLD + "THE CHARACTER: Akinola, the hero, EXACTLY the man in "
   "image 1: same face, same deep dark-brown skin, shaved head, short dense black beard, the same faint fine vertical tribal "
   "marks on his cheeks, same powerful lean build, calm fierce eyes. A legendary young war captain of the Oyo cavalry, late "
   "thirties. COSTUME exactly as in image 1: the dark brown stitched leather sleeveless war tunic with a row of cowrie shells "
   "across the chest, layered red coral and brass bead necklaces, leather-bound amulets (tira) tied on both upper arms, iron "
   "cuffs on both wrists, the hand-woven aso-oke wrap in deep indigo with rust-red and gold stripes thrown over his left "
   "shoulder and wrapped to the shins, a leather belt with a sheathed knife, plain leather sandals. In panel 3 he holds the "
   "broad curved iron cutlass (ada) with the carved wooden hilt in his right hand and the round painted cowhide shield on his "
   "left arm. Expression: steady, quietly confident. " + REAL),
 "ogundiran-rival": ("characters", T2I, [], CHAR + WORLD + "THE CHARACTER: Ogundiran, the reigning champion and the hero's "
   "rival, a towering, heavy, immensely strong man in his mid-forties, broad thick neck and shoulders, a little belly over "
   "hard muscle. Very dark ebony skin with a matte, ash-dusted look, clean-shaven head, no beard, a heavy brow, small hard "
   "eyes, a contemptuous half-sneer, a thick old scar running from his left temple across the cheekbone. TRIBAL MARKS: abaja "
   "marks, three deep horizontal lines crossed by short vertical ones on each cheek. Bare chest crossed by two leather "
   "bandoliers hung with small horn charms, gourd amulets and cowries, a wide belt of black leather with iron studs, a "
   "knee-length wrap of coarse hand-woven aso-oke in black, white and blood-red stripes, a thick iron armlet on each bicep "
   "with bound charms, iron anklets, bare feet. Several old blade scars on his arms and chest. In panel 3 he grips a heavy "
   "carved ebony war club (kumo) studded with iron nails in his right hand, a long iron-bladed spear in his left. Expression: "
   "menacing, arrogant, unbeaten. " + REAL),
 "oba-king": ("characters", T2I, [], CHAR + WORLD + "THE CHARACTER: Oba Adeyemi, the Alaafin, the king of Oyo, a stately, "
   "heavy-set man in his early sixties, deep brown skin, a short grey beard, wise heavy-lidded eyes, slow regal stillness. "
   "CROWN: a tall conical Yoruba beaded crown (ade) entirely covered in tiny coral red, cobalt blue, white and gold glass "
   "beads in interlocking patterns, with small beaded birds around it and a larger beaded bird on the top, and a veil of "
   "long strands of small coral and white beads hanging from the rim to his upper lip, so his eyes are glimpsed between the "
   "strands. ROBES: an immense agbada of heavy hand-woven aso-oke in ivory white and gold with dense embroidered panels at "
   "the chest, worn over a matching buba and wide sokoto trousers, the sleeves folded back over his shoulders. JEWELLERY: "
   "many heavy ropes of large coral beads at the neck, coral wristlets, a brass ring on each hand. In his right hand a "
   "beaded horsetail fly whisk (irukere), in his left a tall beaded staff of office. Beaded slippers. Expression: "
   "unreadable, judging. " + REAL),
 "adeola-princess": ("characters", T2I, [], CHAR + WORLD + "THE CHARACTER: Princess Adeola, the king's daughter, about "
   "twenty-two, graceful and sharp-eyed, warm medium-brown skin, high cheekbones, full lips, three fine short vertical tribal "
   "marks on each cheek, delicate black kohl around the eyes. HEADWEAR: a tall, sculpted gele headwrap of stiff burgundy and "
   "gold aso-oke, a thin band of coral beads across the forehead. COSTUME: iro wrapper and buba blouse of burgundy aso-oke "
   "woven with thin gold threads, an ipele shawl of the same cloth over one shoulder, many strands of coral and gold beads at "
   "the neck and wrists, coral earrings, beaded leather sandals. She holds a small beaded hand fan. Expression: composed, "
   "curious, a hint of defiance. " + REAL),
 "ayan-drummer": ("characters", T2I, [], CHAR + WORLD + "THE CHARACTER: Baba Ayan, the royal talking-drum master and herald "
   "who announces the fighters, a lean wiry man in his late fifties, very dark skin, deep smile lines, a short white beard, "
   "bright lively eyes, a fila cap of indigo-and-white aso-oke folded to one side. COSTUME: a loose indigo adire dashiki with "
   "white resist-dyed patterns over knee-length sokoto trousers, a leather strap across his chest with cowries, brass bangles. "
   "In panel 3 he carries a gangan hourglass-shaped talking drum under his left arm, its leather tension cords and two goatskin "
   "heads clearly visible, held by its strap over the shoulder, and a curved wooden drumstick in his right hand. Expression: "
   "proud, theatrical, mid-call. " + REAL),
 "palace-guard": ("characters", T2I, [], CHAR + WORLD + "THE CHARACTER: an Oyo palace guard (one of many, a reusable extra), "
   "a tall, fit man about thirty, dark brown skin, short cropped hair, a stern neutral face, three short vertical tribal marks "
   "on each cheek. COSTUME: a red woollen fila cap, a sleeveless knee-length smock of rust-red and natural cotton striped "
   "aso-oke belted with a wide leather belt, a sheathed short sword on the hip, a leather amulet on the right arm, leather "
   "sandals. In panel 3 he holds a tall iron-bladed spear upright beside him and an oval cowhide shield. " + REAL),
 # ---------------- props ----------------
 "hero-arms": ("props", EDIT, [HERO_REF], PROP + WORLD + "THE PROPS: the hero's weapons, EXACTLY as carried by the man in "
   "image 1: the broad curved single-edged iron cutlass (ada), about 70 cm, hand-forged with hammer marks and a darker "
   "fuller line, carved dark wooden hilt with a flared pommel and a thin iron guard; and the round shield of stretched cowhide "
   "laced to a wooden rim, painted with bold indigo curving patterns. PANEL 1 (left): the cutlass lying flat, full length, "
   "blade and hilt sharp. PANEL 2 (middle): the shield front-on, showing the painted pattern and lacing. PANEL 3 (right): "
   "close-up of the hilt carving and the worn edge of the blade. " + REAL),
 "rival-arms": ("props", T2I, [], PROP + WORLD + "THE PROPS: the champion's weapons: a heavy carved ebony war club (kumo), "
   "about 75 cm, its bulbous head studded with rows of square iron nails, a leather wrist loop on the handle; a long spear "
   "with a leaf-shaped hand-forged iron blade bound to a dark wooden shaft with leather and brass wire; and a charm "
   "bandolier of black leather hung with small antelope-horn charms sealed with red wax, gourd amulets and cowries. PANEL 1 "
   "(left): the war club, full length. PANEL 2 (middle): the spear lying diagonally, full length, with a close inset feel on "
   "the blade. PANEL 3 (right): the charm bandolier laid out flat. " + REAL),
 "royal-throne": ("props", T2I, [], PROP + WORLD + THRONE + "PANEL 1 (left): the throne and parasol front-on, the whole "
   "parasol inside the frame. PANEL 2 (middle): three-quarter view of the throne stool alone, close enough to read the "
   "beadwork and leopard skin. PANEL 3 (right): close-up of the beaded crest bird and the carved wooden legs. " + REAL),
 "royal-drums": ("props", T2I, [], PROP + WORLD + "THE PROPS: the royal drums of the court: a gangan hourglass talking "
   "drum with leather tension cords, two goatskin heads and a shoulder strap; a large dundun iya-ilu lead talking drum; a "
   "set of three bata drums, conical double-headed, wrapped with leather straps and hung with small brass bells; two curved "
   "wooden drumsticks. Wood dark and polished by hands, skins pale and worn at the centre. PANEL 1 (left): the whole set "
   "arranged together. PANEL 2 (middle): the gangan talking drum alone, side view showing the cords. PANEL 3 (right): the "
   "bata drums close, with the bells and straps. " + REAL),
 "victory-prize": ("props", T2I, [], PROP + WORLD + "THE PROP: the champion's prize, presented by the king: on a round "
   "carved iroko-wood tray with a lid-like raised rim, a ceremonial royal sword (ida) with a straight iron blade sheathed in "
   "a scabbard fully covered in coral red, white and gold glass beadwork, a heavy rope necklace of large coral beads coiled "
   "beside it, and a folded length of ivory-and-gold aso-oke cloth. PANEL 1 (left): the whole tray from a three-quarter "
   "high angle. PANEL 2 (middle): the beaded sword drawn halfway from its sheath. PANEL 3 (right): close-up of the coral "
   "necklace on the folded cloth. " + REAL),
 # ---------------- locations ----------------
 "royal-arena": ("locations", EDIT, [ROOT / "props/royal-throne/royal-throne-sheet-v1.png"], LOCS + WORLD + ARENA +
   "PANEL 1 (left): wide establishing view from the top tier opposite the king, the whole ring, the tiers and the royal "
   "dais in the background. PANEL 2 (middle): from the centre of the sand ring at standing eye height, looking up at the "
   "royal dais, the throne and parasol and the carved veranda pillars. PANEL 3 (right): from beside the throne on the dais "
   "looking down across the ring to the tiered seating opposite. " + REAL),
 "royal-arena-wide": ("locations", EDIT, [ROOT / "props/royal-throne/royal-throne-sheet-v1.png"], WORLD + ARENA +
   "ONE single cinematic establishing frame, ultra-wide 21:9: a high crane view from behind the top tier, looking across the "
   "empty sand ring to the royal dais with the throne under its crimson parasol, the palace roofs and palm trees beyond, "
   "golden late-afternoon light, warm dust. Completely empty of people and animals, as if moments before the crowd "
   "arrives. " + REAL),
}
ASPECT = {"royal-arena-wide": "21:9"}

def upload(p):
    data = p.read_bytes()
    if len(data) > 6_500_000:
        from PIL import Image
        b = io.BytesIO(); Image.open(p).convert("RGB").save(b, "JPEG", quality=92); data = b.getvalue()
        name = p.stem + ".jpg"
    else: name = p.name
    r = requests.post(f"{BASE}/model/uploadMedia", headers=H, files={"file": (name, data)}, timeout=120); r.raise_for_status()
    d = r.json().get("data", r.json()); return d.get("download_url") or d.get("url")

def go(name):
    folder, model, refs, prompt = JOBS[name]
    out_dir = ROOT / folder / name; out_dir.mkdir(parents=True, exist_ok=True)
    suffix = "wide" if name.endswith("-wide") else "sheet"
    out = out_dir / f"{name}-{suffix}-v1.png"
    if out.exists(): return f"skip {name}"
    payload = {"model": model, "prompt": prompt, "aspect_ratio": ASPECT.get(name, "16:9"), "resolution": "2k",
               "thinking_level": "high"}
    if refs:
        payload["reference_images"] = [upload(r) for r in refs]; time.sleep(8)
    def run(pl):
        r = requests.post(f"{BASE}/model/generateImage", headers={**H, "Content-Type": "application/json"}, json=pl, timeout=120)
        if r.status_code >= 400: return {"status": "failed", "error": f"submit {r.status_code}: {r.text[:300]}"}
        jid = r.json().get("data", r.json())["id"]; t0 = time.time()
        while True:
            time.sleep(5)
            try: j = requests.get(f"{BASE}/model/prediction/{jid}", headers=H, timeout=60).json().get("data")
            except Exception: continue
            if j["status"] in ("completed", "failed"): return j
            if time.time() - t0 > 600: return {"status": "failed", "error": f"timeout {jid}"}
    BUSY = ("exhausted", "still being prepared", "retry")
    for attempt in range(3):  # Nano Banana 3 first
        j = run(payload)
        if j["status"] == "completed" or not any(b in str(j.get("error")) for b in BUSY): break
        print(f"  {name}: nano banana 3 busy -> retry {attempt+1}/3 in 30s", flush=True); time.sleep(30)
    if j["status"] != "completed":  # fallback: Seedream v5.5 on Atlas, same prompt and references
        model = SEEDREAM_EDIT if refs else SEEDREAM_T2I
        payload = {"model": model, "prompt": prompt, "size": SEEDREAM_SIZE.get(payload["aspect_ratio"], "2816*1584"),
                   "output_format": "png", **({"reference_images": payload["reference_images"]} if refs else {})}
        print(f"  {name}: falling back to {model}", flush=True)
        for attempt in range(4):
            j = run(payload)
            if j["status"] == "completed" or not any(b in str(j.get("error")) for b in BUSY): break
            time.sleep(30)
    if j["status"] != "completed": return f"FAIL {name}: {str(j.get('error'))[:300]}"
    t0 = time.time()
    out.write_bytes(requests.get(j["outputs"][0], timeout=300).content)
    meta = {"model": model, "refs": [str(r.relative_to(ROOT.parent)) for r in refs],
            "input": {k: v for k, v in payload.items() if k != "reference_images"},
            "result": {k: j.get(k) for k in ("id", "status", "price", "created_at")}}
    (out_dir / f"{name}-{suffix}-v1.json").write_text(json.dumps(meta, indent=1))
    return f"DONE {name} -> {out.relative_to(ROOT)}  {int(time.time()-t0)}s"

todo = sys.argv[1:] or list(JOBS)
while todo:  # run in waves: a job whose reference images don't exist yet waits for the next wave
    ready = [n for n in todo if all(Path(r).exists() for r in JOBS[n][2])]
    if not ready: sys.exit(f"blocked, missing references for: {todo}")
    with cf.ThreadPoolExecutor(3) as ex:
        for res in ex.map(go, ready): print(res, flush=True)
    todo = [n for n in todo if n not in ready]
