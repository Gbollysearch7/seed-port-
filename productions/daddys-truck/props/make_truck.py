import os,sys,json,time,urllib.request as u
from pathlib import Path
R=Path(__file__).parent;B="https://api.atlascloud.ai/api/v1";n="truck-sheet"
H={"Authorization":"Bearer "+os.environ["ATLAS_CLOUD_API_KEY"],"Content-Type":"application/json","User-Agent":"curl/8"}
def call(p,b=None): return json.load(u.urlopen(u.Request(B+p,json.dumps(b).encode() if b else None,H),timeout=90))
try: j=call("/model/generateImage",{"model":"bytedance/seedream-v5.5/text-to-image","prompt":(R/f"{n}.txt").read_text(),"size":"3840*2160","output_format":"png","background":"opaque"})
except u.HTTPError as e: sys.exit(f"submit {e.code} {e.read()[:300]}")
i=j.get("data",j)["id"];print("submitted",i,flush=True)
for _ in range(90):
    time.sleep(3)
    try: d=call(f"/model/prediction/{i}")
    except Exception: continue
    d=d.get("data",d)
    if d["status"]=="failed": sys.exit(d.get("error"))
    if d["status"] in("completed","succeeded"):
        (R/f"{n}.png").write_bytes(u.urlopen(u.Request(d["outputs"][0],headers={"User-Agent":"curl/8"}),timeout=120).read());print("done");break
else: sys.exit("timeout "+i)
