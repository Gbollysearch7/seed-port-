"""Collection 2 (client note): zip-front pieces throughout, fuller curvier athletic builds. Same five faces as the v1 sheets."""
from jobs import JOBS, SHEET, MARK, PS, LOGO, FR, OX, SL, CI, GR, CH, G
ZIP = "The front zip is a clear design feature: a full-length centre-front zip with a chunky matte metal puller, running dead straight, closed to the upper chest. "
KEEP = ("Image 2 is the same person's earlier casting sheet: keep the face, hair, skin tone and age exactly. CHANGE the build and the outfit as described. Confident campaign model posture, tasteful premium "
        "sportswear photography, supportive full-coverage garments. ")
CAST2 = {
 "imani": ("Imani, 29. BUILD: full-figured athletic hourglass, full bust, defined waist, full rounded hips, powerful thighs and toned arms.",
  "OXBLOOD #5E1B26 set, tone on tone: a high-support ZIP-FRONT racer-back training top with wide straps, cropped at the ribs, and high-waisted ribbed full-length leggings with a curved S-wave seam from hip to calf, "
  "oxblood training shoes. Small chalk-white mark on the left chest and centred on the upper back."),
 "hana": ("Hana, 27. BUILD: curvy, strong dancer, full bust, small waist, rounded hips, strong shapely legs.",
  "CITRON #D4DF3A one-piece, tone on tone: a sculpted long-sleeve full-length ZIP-FRONT training bodysuit with a short stand collar, the zip running from collar to waist, a curved S-wave seam from hip to calf, barefoot. "
  "Small graphite mark on the left chest and between the shoulder blades."),
 "ingrid": ("Ingrid, 51. BUILD: tall, statuesque and strong, full bust, broad rower's shoulders, shapely hips, muscular arms.",
  "CHALK WHITE #EEF0EE set, tone on tone: a sleeveless fitted opaque ZIP-FRONT training vest with a stand collar, hem at the waist, over opaque high-waisted ribbed leggings with a curved S-wave seam, chalk-white training shoes. "
  "Small graphite mark on the left chest and centred on the upper back."),
 "mateo": ("Mateo, 32. BUILD: heavily muscular strength coach, big chest, thick arms, broad back, trim waist, powerful thighs.",
  "SLATE BLUE #7C93A6 set, tone on tone: a fitted short-sleeve FULL-ZIP training jacket with raglan sleeves and a short collar, 7-inch woven shorts over fitted liner shorts, white ankle socks, slate training shoes. "
  "Small graphite mark on the left chest and below the back collar."),
 "kofi": ("Kofi, 25. BUILD: 6 foot 3 heavyweight boxer, very wide shoulders, deep muscular chest, big arms, narrow waist.",
  "GRAPHITE #23262A set, tone on tone: a FULL-ZIP training hoodie with the hood down, sleeves pushed to the elbows, tapered stretch joggers with a curved S-wave seam and zipped ankles, graphite training shoes. "
  "Small chalk-white mark on the left chest and on the upper back."),
}
for n, (who, wear) in CAST2.items():
    JOBS[n + "-zip"] = dict(stage="cast2", out=f"characters/{n}-sheet-v2.jpg", refs=[MARK, f"characters/{n}-sheet-v1.jpg"],
                            prompt=SHEET + LOGO + KEEP + "THE MODEL: " + who + " WARDROBE: " + wear + " " + ZIP)
JOBS["zip-range"] = dict(stage="cast2", out="products/zip-range-v1.jpg", refs=[MARK, "products/range-v2.jpg"], prompt=PS + LOGO +
  "Same set, light and spacing as image 2, but a new five-piece ZIP-FRONT collection on invisible mannequins, left to right: 1 OXBLOOD #5E1B26 cropped racer-back training top, full front zip; 2 SLATE BLUE #7C93A6 "
  "short-sleeve full-zip training jacket; 3 CITRON #D4DF3A long-sleeve fitted jacket with stand collar and full front zip; 4 GRAPHITE #23262A full-zip hoodie; 5 CHALK WHITE sleeveless full-zip vest with stand collar. "
  "Every zip runs straight down the centre front with a chunky matte metal puller. One small mark on each left chest. No other text.")
JOBS["zip-detail"] = dict(stage="cast2", out="products/zip-detail-v1.jpg", refs=[MARK], prompt=PS + LOGO +
  "Macro of a chunky matte gunmetal zip on oxblood #5E1B26 ribbed performance fabric, zip half open on the flat garment, the pull tab die-cut in the exact shape of the split-ring mark, raking light over teeth and rib knit, shallow focus.")

# ---------------------------------------------------------------- STORYBOARD 2: the zip is the trigger
for k in [k for k in JOBS if JOBS[k]["stage"] in ("frames", "finale")]: del JOBS[k]
def Z(n, who, set_, shot, extra=()):
    JOBS[n] = dict(stage="frames", out=f"storyboard/{n}.jpg", refs=[f"characters/{who}-sheet-v2.jpg", *extra],
        prompt=FR + "Keep the build and the ZIP-FRONT garment exactly as on the sheet. " + set_ + "SHOT: " + shot)
PULL = " Image 2 shows the zip pull, a gunmetal tab in the shape of the split-ring mark: use it on her zip."
Z("z01", "imani", OX, "extreme macro of her fingers gripping the zip pull at the top of the closed oxblood training top just below the collarbone, rib-knit fabric, warm raking light, very shallow focus." + PULL, ["products/zip-detail-v1.jpg"])
Z("z02", "ingrid", CH, "tight close-up, her face in clean profile facing right, eyes closed, lips slightly parted on a slow exhale, the stand collar and zip of the white vest at the bottom of frame.")
Z("z03", "mateo", SL, "waist-up, looking down, he pulls the front zip of his slate training jacket up with one hand, chalk on his fingers, a little chalk dust hanging in the light.")
Z("z04", "hana", CI, "wide, full body in profile, standing barefoot and tall in the citron one-piece, one hand drawing the front zip up to the collar, chin lifted, a small figure in a large field of colour.")
Z("z05", "kofi", GR, "medium close-up, he finishes pulling the zip of his graphite hoodie to the chest with a hand wrapped in plain black cotton and lifts his eyes straight into the lens, rim light on jaw and shoulder.")
Z("z06", "imani", OX, "low camera at floor level, she explodes out of a sprinter's crouch moving left to right, back leg fully extended, front knee driving, opposite arm forward, slight motion blur on the trailing foot.")
Z("z07", "mateo", SL, "full body, side on, at the top of a two-handed kettlebell swing: hips locked, arms straight at chest height, one plain matte graphite kettlebell, big shoulders and thighs working.")
Z("z08", "kofi", GR, "full body, he skips rope at speed, both feet a few centimetres off the floor, one plain black rope blurred in an arc beneath his shoes, hoodie moving, haze lit from behind.")
Z("z09", "hana", CI, "full body in mid-air at the peak of a split leap in profile, front and back legs long and straight, barefoot, arms open, ponytail trailing, crisp shadow on the floor below.")
Z("z10", "ingrid", CH, "full body, she drives a plain grey slam ball overhead at full stretch, up on the balls of her feet, arms and shoulders working, fierce focus, front zip of the vest clearly visible.")
Z("z11", "hana", CI, "close detail of her outer leg from mid-thigh to ankle in side profile as she rises onto the ball of one bare foot, calf engaged, raking light making the raised S-wave seam of the citron garment stand out from thigh to calf.")
Z("z12", "imani", OX, "head-and-shoulders portrait straight to lens after effort, sweat on forehead and collarbone, the first hint of a smile, the closed front zip and the chalk-white mark on her chest visible.")
ALL5 = [f"characters/{n}-sheet-v2.jpg" for n in ("imani", "mateo", "hana", "kofi", "ingrid")] + ["set/studio-v2.jpg"]
G2 = G.replace("Exactly five people", "Every garment keeps its front zip and every person keeps their build. Exactly five people")
JOBS["z13"] = dict(stage="frames", out="storyboard/z13.jpg", refs=ALL5, prompt=G2 + "wide, chest-height camera, all five walk side by side toward the lens in one loose line, left to right: slate blue, "
  "citron, oxblood in the centre slightly ahead, graphite, chalk white. Easy powerful stride. Background is only the clean white cyclorama.")
JOBS["z14"] = dict(stage="frames", out="storyboard/z14.jpg", refs=ALL5, prompt=G2 + "wide reveal of the whole studio with its lights, flags and overhead light bank visible, the five stand close together in the middle, sweaty and relaxed, "
  "the woman in oxblood and the man in slate blue sharing a laugh, the others looking into the lens.")
JOBS["z13b"] = dict(stage="frames", out="storyboard/z13b.jpg", refs=["storyboard/z13.jpg", "characters/kofi-sheet-v2.jpg"], prompt=
  "Edit image 1: only the man in the graphite hoodie, second from right, now has his hood DOWN resting behind his neck, showing his short twists and tapered sides exactly as in image 2. Keep everything else exactly the same.")
Z("z08b", "kofi", GR, "full body, he skips rope: both feet a few centimetres off the floor, elbows tucked, hands low at hip height, ONE single plain black rope forming one U-shaped arc from hand to hand passing just beneath his shoes, "
  "nothing above his head. Hood down. Haze lit from behind.")
