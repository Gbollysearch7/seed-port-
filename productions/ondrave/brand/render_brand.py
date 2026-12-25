#!/usr/bin/env python3
"""ONDRAVE vector logo and brand card. The mark is an O cut in half and slid sideways (an O in motion / a wave).
Writes SVGs, then rasterises PNGs with Playwright Chromium."""
import math, re, subprocess, requests, io, json
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
R = Path(__file__).resolve().parent
C = dict(chalk="#EEF0EE", graphite="#23262A", oxblood="#5E1B26", slate="#7C93A6", citron="#D4DF3A")

def mark(x, y, r, w, slide, gap):
    """top half-ring shifted left, bottom half-ring shifted right, split by a gap. (x,y)=centre"""
    a, b, i, s, g = x - slide, x + slide, r - w, r, gap / 2
    top = f"M{a-s:.2f} {y-g:.2f}A{s} {s} 0 0 1 {a+s:.2f} {y-g:.2f}H{a+i:.2f}A{i} {i} 0 0 0 {a-i:.2f} {y-g:.2f}Z"
    bot = f"M{b-s:.2f} {y+g:.2f}A{s} {s} 0 0 0 {b+s:.2f} {y+g:.2f}H{b+i:.2f}A{i} {i} 0 0 1 {b-i:.2f} {y+g:.2f}Z"
    return top + bot

css = requests.get("https://fonts.googleapis.com/css2?family=Unbounded:wght@400", headers={"User-Agent": "curl"}).text
font = TTFont(io.BytesIO(requests.get(re.search(r"url\((.*?\.ttf)\)", css)[1]).content))  # Unbounded, SIL OFL
gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
def text(s, x, base, size, track=0):
    k, d = size / upm, ""
    for ch in s:
        g = cmap[ord(ch)]; p = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}")
        gs[g].draw(TransformPen(p, (k, 0, 0, -k, x, base))); d += p.getCommands(); x += gs[g].width * k + track
    return d, x - track

def lockup():
    xh = font["OS/2"].sxHeight * 200 / upm
    r = xh / 2 + 3
    w, slide = 24, 13
    d, end = text("ndrave", 2 * r + 2 * slide + 16, 200, 200, 2)
    return mark(r + slide, 200 - xh / 2, r, w, slide, 9) + d, end
L, LW = lockup()
def svg(w, h, body, bg=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + (f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else "") + body + "</svg>"
def word(cx, cy, width, col):
    k = width / LW; return f'<path fill="{col}" transform="translate({cx-width/2:.1f} {cy-140*k:.1f}) scale({k:.4f})" d="{L}"/>'
def mk(cx, cy, r, col): return f'<path fill="{col}" d="{mark(cx, cy, r, r*.4, r*.22, r*.13)}"/>'
def tag(s, cx, base, size, col):
    w = text(s, 0, base, size, 2)[1]; return f'<path fill="{col}" d="{text(s, cx - w/2, base, size, 2)[0]}"/>'
files = {
 "ondrave-mark": svg(1024, 1024, mk(512, 512, 330, C["graphite"]), "#FFFFFF"),
 "ondrave-wordmark": svg(2048, 1024, word(1024, 512, 1640, C["graphite"]), "#FFFFFF"),
 "end-card-16x9": svg(1920, 1080, word(960, 500, 900, C["chalk"]) + tag("strong moves softly.", 960, 690, 38, C["citron"]), C["graphite"]),
}
for n, col in C.items():
    files[f"wordmark-clear-{n}"] = svg(int(LW) + 40, 300, f'<path fill="{col}" transform="translate(20 20)" d="{L}"/>')
ink = lambda n: C["graphite"] if n in ("chalk", "citron", "slate") else C["chalk"]
body = f'<rect width="1920" height="1080" fill="{C["chalk"]}"/>' + word(620, 330, 900, C["graphite"]) + mk(1580, 330, 150, C["oxblood"])
for i, (n, h) in enumerate(C.items()):
    x = i * 384; stroke = ' stroke="#c9ccc9"' if n == "chalk" else ""
    body += f'<rect x="{x}" y="660" width="384" height="420" fill="{h}"{stroke}/>' + mk(x + 90, 750, 34, ink(n))
    for j, t in enumerate((n, h)): body += f'<path fill="{ink(n)}" d="{text(t.lower(), x+44, 985+j*42, 24)[0]}"/>'
files["brand-card-16x9"] = svg(1920, 1080, body)
for n, s in files.items(): (R / f"{n}.svg").write_text(s)
js = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
for(const f of JSON.parse(process.argv[1])){const s=fs.readFileSync(f+'.svg','utf8');const [,w,h]=s.match(/viewBox="0 0 (\\d+) (\\d+)"/);
const p=await b.newPage({viewport:{width:+w,height:+h}});await p.setContent('<style>*{margin:0}svg{display:block}</style>'+s);
await p.screenshot({path:f+'.png',omitBackground:true});await p.close()}await b.close()})()"""
subprocess.run(["node", "-e", js, json.dumps(list(files))], cwd=R, check=True)
