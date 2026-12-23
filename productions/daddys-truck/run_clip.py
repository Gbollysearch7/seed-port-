"""Usage: run_clip.py <name> <seconds> [song.mp3]. HappyWan at 480p on Atlas Cloud. With a song it is sent as reference audio for lip-sync. Submits once; if job.json exists, it only polls."""
import sys,os,json,time,base64,urllib.request as u
from pathlib import Path
B="https://api.atlascloud.ai/api/v1";n,sec=sys.argv[1],int(sys.argv[2])
R=Path(__file__).parent;out=R/"video"/n.upper().replace("OPEN","OPEN-");out.mkdir(parents=True,exist_ok=True)
H={"Authorization":"Bearer "+os.environ["ATLAS_CLOUD_API_KEY"],"Content-Type":"application/json","User-Agent":"curl/8"}
def call(p,b=None): return json.load(u.urlopen(u.Request(B+p,json.dumps(b).encode() if b else None,H),timeout=90))
jf=out/"job.json"
if not jf.exists():
    pay={"model":"alibaba/happywan/text-to-video","prompt":(R/"prompts"/f"{n}.txt").read_text(),"resolution":"480p","duration":sec,"aspect_ratio":"16:9","generate_audio":True,"watermark":False}
    saved=dict(pay)
    if len(sys.argv)>3:
        pay["model"]=saved["model"]="alibaba/happywan/reference-to-video";saved["reference_audios"]=[sys.argv[3]]
        pay["reference_audios"]=["data:audio/mpeg;base64,"+base64.b64encode(Path(sys.argv[3]).read_bytes()).decode()]
    try: j=call("/model/generateVideo",pay)
    except u.HTTPError as e: sys.exit(f"submit failed {e.code}: {e.read()[:500]}")
    j=j.get("data",j);jf.write_text(json.dumps({"id":j["id"],"payload":saved},indent=1));print("submitted",j["id"],flush=True)
i=json.loads(jf.read_text())["id"];t=time.time()
while time.time()-t<540:
    time.sleep(6)
    try: j=call(f"/model/prediction/{i}")
    except Exception as e: print("poll retry",type(e).__name__);continue
    j=j.get("data",j)
    if j["status"] in("completed","succeeded"):
        (out/"result.json").write_text(json.dumps(j,indent=1))
        (out/"raw-480p.mp4").write_bytes(u.urlopen(u.Request(j["outputs"][0],headers={"User-Agent":"curl/8"}),timeout=200).read())
        print("done",int(time.time()-t),"s price",j.get("price"));break
    if j["status"]=="failed": (out/"result.json").write_text(json.dumps(j,indent=1));sys.exit(f"failed: {j.get('error')}")
else: sys.exit("still running, rerun to keep polling")
