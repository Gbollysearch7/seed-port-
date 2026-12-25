#!/usr/bin/env python3
"""Captioned storyboard sheet for the 45 s film."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
R = Path(__file__).resolve().parent
B = [("z01","0:00-0:03","The zip. Metal, breath, silence"),("z02","0:03-0:06","Ingrid exhales"),("z03","0:06-0:09","Mateo zips up"),
 ("z04","0:09-0:12","Hana zips up, tiny in colour"),("z05","0:12-0:15","Last zip. Eyes up. Beat drops"),
 ("z06","0:15-0:18","Imani explodes out"),("z07","0:18-0:20.5","Kettlebell swing"),("z08b","0:20.5-0:23","Rope"),
 ("z09","0:23-0:26","The leap, slow motion"),("z10","0:26-0:28","Ball slam"),("z11","0:28-0:30","The wave seam"),
 ("z12","0:30-0:33","Imani, first smile"),("z13b","0:33-0:37.5","Five walk to lens"),("z14","0:37.5-0:41","Studio revealed, a laugh"),
 ("../brand/end-card-16x9","0:41-0:45","End card: strong moves softly.")]
W, H, P, T = 760, 428, 24, 74
im = Image.new("RGB", (P + 3*(W+P), P + 5*(H+T+P)), "#EEF0EE"); d = ImageDraw.Draw(im)
f = lambda s, w: ImageFont.truetype(next(p for p in (f"/usr/share/fonts/truetype/dejavu/DejaVuSans{w}.ttf",) if Path(p).exists()), s)
for i, (n, t, c) in enumerate(B):
    x, y = P + i%3*(W+P), P + i//3*(H+T+P)
    p = next(q for q in (R/f"{n}.jpg", R/f"{n}.png") if q.exists())
    im.paste(Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS), (x, y))
    d.text((x, y+H+10), f"{i+1:02d}   {t}", fill="#5E1B26", font=f(21, "-Bold")); d.text((x, y+H+38), c, fill="#23262A", font=f(22, ""))
im.save(R / "storyboard-45s.jpg", quality=90)
