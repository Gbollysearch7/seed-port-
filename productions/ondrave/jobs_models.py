"""Five new ONDRAVE campaign models. 3-panel sheets: 1 tight face close-up, 2 three-quarter, 3 full length."""
from jobs_zip import JOBS, LOGO, MARK, ZIP
S3 = ("ONE photorealistic model character sheet for a premium activewear campaign, horizontal 16:9, THREE equal vertical panels side by side with thin white gutters, all three the SAME adult woman with identical face, "
  "hair, skin, build and outfit. Plain light-grey seamless studio backdrop, large soft beauty key light from camera left, gentle fill, bright catch-lights, true skin tones. "
  "PANEL 1: TIGHT CLOSE-UP OF THE FACE filling the panel from the top of the hair to just below the chin, straight to lens, every detail of eyes, brows, lips and skin sharp. "
  "PANEL 2: three-quarter view from the waist up, body turned slightly, face toward the lens, soft natural smile, the front zip visible. "
  "PANEL 3: full length head to toe, relaxed confident model stance facing camera, feet fully in frame. "
  "Strikingly beautiful high-fashion face, fresh natural make-up, healthy glowing skin with real pores and fine hairs, slight natural asymmetry, not airbrushed. Believable athletic anatomy, supportive full-coverage sportswear, matte "
  "technical fabric with real seams. No captions, no labels; the brand mark is the only graphic. ")
BUILD = "BUILD: curvy athletic hourglass, full bust, defined waist, rounded hips, strong toned legs and arms. "
SEAM = "a curved S-wave seam from hip to calf, matching training shoes. "
M = {
 "zola": ("Zola, a 28-year-old Nigerian woman: luminous deep-brown skin, sculpted cheekbones, large almond dark-brown eyes, full lips, long sleek knotless braids drawn into a high ponytail. ",
   "OXBLOOD #5E1B26, tone on tone: long-sleeve cropped fitted ZIP-FRONT jacket with stand collar, high-waisted ribbed leggings with " + SEAM + "Small chalk-white mark on the left chest."),
 "valentina": ("Valentina, a 27-year-old Colombian woman: warm golden-tan skin, big hazel eyes, thick natural brows, full lips, a beauty mark above the lip, long glossy dark-brown waves worn loose. ",
   "SLATE BLUE #7C93A6, tone on tone: sleeveless high-neck ZIP-FRONT cropped training top, high-waisted leggings with " + SEAM + "Small graphite mark on the left chest."),
 "amara": ("Amara, a 30-year-old British woman of Jamaican and Irish heritage: light-brown skin covered in freckles, green-grey eyes, a wide soft mouth, a big halo of honey-brown natural curls. ",
   "CITRON #D4DF3A, tone on tone: full-length long-sleeve ZIP-FRONT training one-piece with a short stand collar, zip from collar to waist, " + SEAM + "Small graphite mark on the left chest."),
 "noor": ("Noor, a 29-year-old Lebanese woman: olive skin, striking dark eyes with long lashes, strong arched brows, elegant straight nose, full lips, thick jet-black hair in a sleek low bun with a centre parting. ",
   "GRAPHITE #23262A, tone on tone: fitted ZIP-FRONT hooded training jacket, hood down, high-waisted leggings with " + SEAM + "Small chalk-white mark on the left chest."),
 "freya": ("Freya, a 28-year-old Swedish woman: fair skin with a rosy flush, clear blue eyes, high cheekbones, soft full lips, long honey-blonde hair in one thick loose braid over the shoulder. ",
   "CHALK WHITE #EEF0EE, tone on tone: sleeveless fitted opaque ZIP-FRONT vest with stand collar, opaque high-waisted ribbed leggings with " + SEAM + "Small graphite mark on the left chest."),
}
for n, (who, wear) in M.items():
    JOBS["m-" + n] = dict(stage="models", out=f"characters/model-{n}-sheet-v1.jpg", refs=[MARK], prompt=S3 + LOGO + "THE MODEL: " + who + BUILD + "WARDROBE: " + wear + " " + ZIP)
JOBS["m-amara2"] = dict(stage="modelfix", out="characters/model-amara-sheet-v2.jpg", refs=["characters/model-amara-sheet-v1.jpg"], prompt=
  "Edit only the right panel: the citron zip-front one-piece continues down both legs as opaque full-length citron leggings to the ankles, one continuous garment in the same matte fabric, legs fully covered, with a subtle tone-on-tone "
  "stitched seam curving from hip to calf. No bare thigh. Keep her face, hair, pose, shoes, and the left and middle panels exactly the same.")
JOBS["m-valentina2"] = dict(stage="modelfix", out="characters/model-valentina-sheet-v2.jpg", refs=["characters/model-valentina-sheet-v1.jpg"], prompt=
  "Edit only the face: she has exactly ONE small beauty mark, above the lip on the right side of the image, the same in all three panels. Remove the second mark on the left side of the upper lip in the left panel. Keep everything else exactly the same.")
