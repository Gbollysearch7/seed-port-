"""Singer character sheets: Seedream 5.5 edit on Atlas Cloud, face refs from OPEN-30. Usage: make_sheets.py [a] [b]"""
import os,sys,json,time,base64,urllib.request as u
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).parent;B="https://api.atlascloud.ai/api/v1"
H={"Authorization":"Bearer "+os.environ["ATLAS_CLOUD_API_KEY"],"Content-Type":"application/json","User-Agent":"curl/8"}
BASE="""Photorealistic character reference sheet of the man in the reference images. Keep his exact identity: same face shape, eyes, nose, lips, dark skin tone, short black hair greying at the temples and short salt-and-pepper beard. He is a Black man in his mid 40s with broad shoulders. Take only his face from the references: replace the clothes, remove the guitar, truck and field.

LAYOUT: one wide 16:9 image divided into exactly THREE equal vertical panels side by side, thin clean white gaps, the same man in the same outfit in all three.
LEFT PANEL: close-up portrait, top of head to collar, facing camera, relaxed closed mouth, eyes to camera.
MIDDLE PANEL: medium shot, head to mid-thigh, body turned slightly, one thumb hooked in his jeans pocket.
RIGHT PANEL: full body, standing straight, facing camera, the whole figure from hair to the soles of his boots visible with space above and below.

OUTFIT, a Canadian tuxedo with relaxed modern hip-hop superstar styling: {o}

PHOTOGRAPHY: real studio photograph, plain light warm-grey seamless backdrop, soft large key light from the left, gentle fill, true skin colour, visible pores, fine lines, individual beard hairs, real denim weave and stitching, natural hands with five fingers. 85mm lens look, sharp from head to toe. No retouched or plastic skin, no illustration look. No text, labels, logos, brand marks or watermark."""
O={"a":"""matching washed mid-blue denim. A boxy, slightly cropped trucker jacket worn open over a heavyweight plain white crew-neck T-shirt, relaxed straight-leg jeans in the exact same wash stacking softly over tan suede work boots, brown leather belt with a small plain silver buckle, one slim silver chain, a simple steel watch.""",
"b":"""matching deep raw-indigo denim with contrast copper stitching. A fitted western denim shirt with pearl snaps, top two snaps open over a black ribbed tank, under an oversized indigo denim jacket with a cream shearling collar, relaxed indigo jeans in the exact same shade over polished black leather western boots, black belt with an engraved silver western buckle, a thin gold chain, one gold signet ring."""}
def call(p,b=None): return json.load(u.urlopen(u.Request(B+p,json.dumps(b).encode() if b else None,H),timeout=120))
refs=["data:image/png;base64,"+base64.b64encode((R/"refs"/f).read_bytes()).decode() for f in("singer-face-a.png","singer-face-b.png")]
def run(k):
    p=BASE.format(o=O[k]);(R/f"singer-sheet-{k}.txt").write_text(p)
    try: j=call("/model/generateImage",{"model":"bytedance/seedream-v5.5/edit","prompt":p,"reference_images":refs,"size":"3840*2160","output_format":"png","background":"opaque"})
    except u.HTTPError as e: return k,f"submit {e.code} {e.read()[:300]}"
    i=j.get("data",j)["id"];print(k,"submitted",i,flush=True)
    for _ in range(100):
        time.sleep(3)
        try: d=call(f"/model/prediction/{i}")
        except Exception: continue
        d=d.get("data",d)
        if d["status"]=="failed": return k,d.get("error")
        if d["status"] in("completed","succeeded"):
            (R/f"singer-sheet-{k}.png").write_bytes(u.urlopen(u.Request(d["outputs"][0],headers={"User-Agent":"curl/8"}),timeout=120).read());return k,"done",d.get("price")
    return k,"timeout",i
with ThreadPoolExecutor(2) as x:
    for r in x.map(run,sys.argv[1:] or ["a","b"]): print(*r)
