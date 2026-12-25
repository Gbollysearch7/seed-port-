"""All ONDRAVE still prompts: cast sheets, products, set, storyboard frames."""
MARK, WORD = "brand/ondrave-mark.png", "brand/ondrave-wordmark.png"
LOGO = ("Image 1 is the brand mark: a ring cut in half horizontally, the top half-ring slid to the left and the bottom half-ring slid to the "
        "right. Reproduce its shape exactly, small and crisp. ")
JOBS = {}

# ---------------------------------------------------------------- CAST
SHEET = ("ONE photorealistic casting sheet for a premium activewear campaign, horizontal 16:9, THREE equal vertical panels side by side with thin "
  "white gutters, all three the SAME adult person with identical face, hair, skin, build and outfit. Plain light-grey seamless studio backdrop, "
  "large soft key light from camera left, gentle fill, true skin tones. PANEL 1: front head-and-shoulders portrait, looking into the lens. "
  "PANEL 2: three-quarter back view from the knees up, showing the back of the garments. PANEL 3: full length head to toe, standing relaxed "
  "and strong, feet fully in frame. Real photography, visible pores, fine body hair and small natural asymmetries, believable athletic anatomy, "
  "matte technical fabric with real seams and tension folds. No captions, no labels; the brand mark is the only graphic. ")
CAST = {
 "imani": ("Imani, a 29-year-old Black woman, a former 200-metre sprinter: tall, powerful shoulders, strong quads, defined arms. Deep-brown skin, "
   "close-cropped natural hair with a clean fade, high cheekbones, calm unblinking gaze, bare-faced with a light sheen.",
   "OXBLOOD #5E1B26 set, tone on tone: a supportive wide-strap high-neck training top cropped at the ribs with a clean racer back, full-length "
   "high-waisted ribbed compression leggings with a curved seam sweeping from hip to calf, oxblood low-profile training shoes. Small chalk-white mark "
   "on the left chest and at the centre of the upper back."),
 "mateo": ("Mateo, a 32-year-old Brazilian man, a strength coach: medium height, broad back, thick forearms, lean waist. Warm olive-brown skin, dark "
   "loose curls, short beard, slightly crooked nose, easy confident look.",
   "SLATE BLUE #7C93A6 set, tone on tone: a boxy short-sleeve performance tee with raglan sleeves, 7-inch woven training shorts over fitted "
   "slate liner shorts, white ankle socks, slate low-profile training shoes. Small graphite mark on the left chest and centred below the back collar."),
 "hana": ("Hana, a 27-year-old Korean woman, a contemporary dancer: long lines, upright posture, lean strong legs. Fair neutral skin, black hair "
   "in a low tight ponytail with a centre parting, straight brows, a small mole under the left eye, quiet focused expression.",
   "CITRON #D4DF3A set, tone on tone: a second-skin long-sleeve top with thumbholes and a soft mock neck, full-length high-waisted leggings with a "
   "curved seam sweeping from hip to calf, barefoot. Small graphite mark on the left chest and centred between the shoulder blades."),
 "kofi": ("Kofi, a 25-year-old Ghanaian-British man, an amateur boxer: 6 foot 3, long arms, wide shoulders, narrow waist. Very dark skin, short "
   "twists with tapered sides, clean-shaven, strong jaw, a small scar through the right eyebrow.",
   "GRAPHITE #23262A set, tone on tone: a lightweight half-zip training hoodie with the hood down and sleeves pushed to the elbows, tapered "
   "stretch-woven joggers with a curved seam from hip to calf, graphite low-profile training shoes. Small chalk-white mark on the left chest "
   "and centred on the upper back."),
 "ingrid": ("Ingrid, a 51-year-old Danish woman, a competitive rower: tall, broad-shouldered, visibly strong arms and back. Fair weathered skin with "
   "real laugh lines and freckles, natural silver-grey hair in a short textured crop, pale grey eyes, dry half-smile.",
   "CHALK WHITE #EEF0EE set, tone on tone: a fitted opaque racer-back training tank tucked into full-length high-waisted opaque ribbed leggings with a "
   "curved seam from hip to calf, chalk-white low-profile training shoes. Small graphite mark on the left chest and centred on the upper back."),
}
for n, (who, wear) in CAST.items():
    JOBS[n] = dict(stage="cast", out=f"characters/{n}-sheet-v1.jpg", refs=[MARK], prompt=SHEET + LOGO + "THE MODEL: " + who + " WARDROBE: " + wear)

# ---------------------------------------------------------------- PRODUCTS
PS = "Premium studio product photograph for an activewear brand, 16:9, large soft light from camera left, soft contact shadows, real fabric weave and stitching. "
JOBS["range"] = dict(stage="products", out="products/range-v1.jpg", refs=[MARK], prompt=PS + LOGO +
  "Five garments shown on invisible mannequins, evenly spaced in a row and floating slightly above a chalk-white floor against a chalk-white wall, left "
  "to right: 1 an OXBLOOD #5E1B26 high-neck cropped training top; 2 a SLATE BLUE #7C93A6 boxy raglan performance tee; 3 a CITRON #D4DF3A long-sleeve "
  "mock-neck second-skin top with thumbholes; 4 a GRAPHITE #23262A half-zip training hoodie; 5 a CHALK WHITE racer-back tank. Each has one small mark on "
  "the left chest: chalk-white on the oxblood and graphite pieces, graphite on the others. No other text.")
JOBS["leggings"] = dict(stage="products", out="products/wave-seam-legging-v1.jpg", refs=[MARK], prompt=PS + LOGO +
  "Hero close-up of one pair of OXBLOOD #5E1B26 high-waisted ribbed compression leggings on an invisible mannequin, three-quarter view from hip to calf "
  "against a seamless oxblood backdrop, tone on tone. The signature detail is a raised curved seam that starts at the hip and sweeps in one long S-wave "
  "down to the calf. A small chalk-white mark sits at the back waistband. Raking light shows the rib texture.")
JOBS["kit"] = dict(stage="products", out="products/kit-v1.jpg", refs=[MARK, WORD], prompt=PS + LOGO + "Image 2 is the wordmark 'ondrave', lowercase, whose first "
  "letter is the split ring. Reproduce it exactly. A still life on a slate-blue #7C93A6 seamless set: a structured graphite gym duffel with the "
  "chalk-white wordmark on its side, a matte citron #D4DF3A steel water bottle with a graphite mark, a rolled oxblood #5E1B26 training mat with a "
  "chalk-white mark on its outer end, and a folded chalk-white towel. Clean overlapping arrangement, low camera, plenty of empty space above.")

# ---------------------------------------------------------------- SET
JOBS["set"] = dict(stage="set", out="set/studio-v1.jpg", prompt=
  "Wide photograph of an empty professional photo studio used for an activewear commercial, 16:9, camera at chest height. A huge chalk-white #EEF0EE "
  "infinity cyclorama whose wall curves seamlessly into the floor fills most of the frame. One very large soft overhead light bank just visible at the top "
  "edge, a tall soft key light at the far left edge, black negative-fill flags at the far right edge. Smooth matte floor with a few faint scuffs and "
  "trainer marks. A long, soft gradient from bright left to shaded right. Quiet, spacious, real location photography, no people, no text.")

# ---------------------------------------------------------------- FIXES (v2 supersedes v1)
JOBS["set2"] = dict(stage="fix", out="set/studio-v2.jpg", refs=["set/studio-v1.jpg"], prompt=
  "Remove the duffel bag and shoes on the floor beside the left light stand, and the round reflector at the lower left corner. Fill with clean studio "
  "floor and wall. Keep everything else in the photograph exactly the same.")
JOBS["range2"] = dict(stage="fix", out="products/range-v2.jpg", refs=["products/range-v1.jpg", "characters/imani-sheet-v1.jpg"], prompt=
  "Edit image 1: replace only the first garment on the left, the oxblood long-sleeve top, with the sleeveless high-neck cropped racer-back training top "
  "worn by the woman in image 2, shown empty on an invisible mannequin with the same chalk-white mark on the left chest. Keep the other four garments, "
  "marks, wall, floor and light exactly the same.")
JOBS["leggings2"] = dict(stage="fix", out="products/wave-seam-legging-v2.jpg", refs=[MARK, "products/wave-seam-legging-v1.jpg"], prompt=PS + LOGO +
  "The same oxblood ribbed legging as image 2, now laid perfectly flat and shot from directly above on a seamless oxblood #5E1B26 surface, tone on tone, "
  "the full garment from waistband to ankle lying diagonally across the frame with one leg visible in side profile. The raised curved seam sweeps in one long "
  "S-wave from hip to calf. One small chalk-white mark on the waistband. Raking light shows the rib texture.")

# ---------------------------------------------------------------- STORYBOARD FRAMES
FR = ("ONE single full-bleed 16:9 film still from a premium activewear commercial shot in a studio, one continuous image. Image 1 is a casting sheet: use it only "
      "for the person's exact face, hair, skin, build and outfit, including the small brand mark. Photoreal, real skin with pores and sweat, true anatomy, fine "
      "film grain, no captions, no text. ")
OX  = "SET: seamless oxblood #5E1B26 wall and floor, tone on tone with the outfit, one hard-edged warm key light from camera left, deep soft shadow right. "
SL  = "SET: seamless slate-blue #7C93A6 wall and floor, tone on tone with the outfit, large soft key light from camera left. "
CI  = "SET: seamless citron #D4DF3A wall and floor, tone on tone with the outfit, broad even top light, one clean soft shadow under the body. "
GR  = "SET: seamless graphite #23262A wall and floor, tone on tone with the outfit, a narrow cool rim light from behind right, light haze. "
CH  = "SET: seamless chalk-white #EEF0EE wall and floor, tone on tone with the outfit, soft light from camera left, gentle grey shadow side. "
def F(n, who, set_, shot):
    JOBS[n] = dict(stage="frames", out=f"storyboard/{n}.jpg", refs=[f"characters/{who}-sheet-v1.jpg"], prompt=FR + set_ + "SHOT: " + shot)
F("s01", "imani", OX, "extreme close-up of the back of her shoulder and upper back as she breathes in, the oxblood training-top strap and curved seam stretching over muscle, "
  "fine sweat beads, the small chalk-white mark on the racer back in sharp focus.")
F("s02", "ingrid", CH, "tight close-up of her face in profile facing right, eyes closed, lips slightly parted on a slow exhale, silver hair, soft light along the nose and cheek.")
F("s03", "mateo", SL, "waist-up, he claps chalked hands together in front of his chest and a burst of white chalk dust hangs in the light, eyes down on his hands.")
F("s04", "hana", CI, "wide, symmetrical, full body in profile: she stands barefoot folding forward from the hips with a long flat back, arms reaching down, fingertips nearly touching "
  "the floor, a small figure in a large field of colour.")
F("s05", "kofi", GR, "medium close-up, he wraps a plain black cotton hand wrap around his knuckles and lifts his eyes straight into the lens, rim light on jaw and shoulder.")
F("s06", "imani", OX, "low camera at floor level, she explodes out of a sprinter's crouch moving left to right, back leg fully extended, front knee driving, opposite arm forward, "
  "slight motion blur on the trailing foot.")
F("s07", "mateo", SL, "full body, side on, at the top of a two-handed kettlebell swing: hips locked, arms straight at chest height, one plain matte graphite kettlebell, "
  "shirt fabric snapping with the movement.")
F("s08", "kofi", GR, "full body, he skips rope at speed, both feet a few centimetres off the floor, one plain black rope blurred in an arc beneath his shoes, hoodie moving, haze lit from behind.")
F("s09", "hana", CI, "full body in mid-air at the peak of a split leap in profile, front and back legs long and straight, barefoot, arms open, ponytail trailing, crisp shadow on the floor below.")
F("s10", "ingrid", CH, "full body, she drives a plain grey slam ball overhead at full stretch, up on the balls of her feet, arms and shoulders working, fierce focus.")
F("s11", "hana", CI, "close-up detail of her hip and thigh in profile as she holds a deep lunge, the raised curved wave seam of the citron legging sweeping across frame, visible knit texture, hand resting on thigh.")
F("s12", "imani", OX, "tight close-up portrait straight to lens after effort, chest heaving, sweat on forehead and collarbone, the first hint of a smile, chalk-white mark visible at the bottom of frame.")

ALL5 = [f"characters/{n}-sheet-v1.jpg" for n in ("imani", "mateo", "hana", "kofi", "ingrid")]
G = ("ONE single full-bleed 16:9 film still from a premium activewear commercial, one continuous image. Images 1 to 5 are casting sheets of five different people, used only for exact faces, "
     "hair, skin, builds and outfits. Image 6 is the studio: a chalk-white cyclorama; frame inside the clean white area. Exactly five people, true height differences, each in their own single-colour "
     "outfit from their sheet: image 1 woman in oxblood, image 2 man in slate blue, image 3 woman in citron, barefoot, image 4 the tallest, man in graphite hoodie, image 5 silver-haired woman in chalk white. "
     "Photoreal, true anatomy, fine film grain, no text. SHOT: ")
JOBS["s13"] = dict(stage="finale", out="storyboard/s13.jpg", refs=ALL5 + ["set/studio-v2.jpg"], prompt=G +
  "wide, chest-height camera, all five walk side by side toward the lens in one loose line across the white studio, left to right: slate blue, citron, oxblood in the centre slightly ahead, graphite, chalk white. Easy stride, relaxed, a shared look of effort just finished.")
JOBS["s14"] = dict(stage="finale", out="storyboard/s14.jpg", refs=ALL5 + ["set/studio-v2.jpg"], prompt=G +
  "medium group portrait, the five stand close together shoulder to shoulder in a tight cluster, sweaty and still, three looking into the lens, Hana and Mateo sharing a small laugh.")
F("s05-v2", "kofi", GR, "medium close-up, wearing the graphite half-zip HOODIE from his sheet with the hood resting behind his neck and sleeves pushed to the elbows, he winds a plain black cotton hand wrap "
  "around his knuckles and lifts his eyes straight into the lens, rim light on jaw and shoulder, chalk-white mark on the left chest visible.")
F("s11-v2", "hana", CI, "close detail of her outer leg from mid-thigh to ankle in side profile as she rises onto the ball of one bare foot, calf engaged, raking side light making the raised curved S-wave seam "
  "of the citron legging stand out as it sweeps from the thigh across the knee to the calf, visible rib-knit texture.")
