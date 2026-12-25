"""Film 2, 'Court in forty': phone-shot vlog that becomes the ad. Frames look like stills from a phone video, never a studio shoot."""
from jobs_models import JOBS, MARK
PH = ("An unedited frame from a real person's phone video, horizontal 16:9. Phone wide lens, deep focus, slightly crooked framing, someone's elbow or a door edge cutting into frame, ordinary available light with mixed colour, slightly blown window "
  "highlights, mild sensor noise, a little motion blur on moving hands. Real unretouched skin: pores, shine, uneven tone, flyaway hair, no make-up look. Lived-in clutter, creased fabric. Caught mid-moment, nobody posing. "
  "Not a photoshoot, no studio light, no background blur, no beauty retouching, no phone interface, no captions, no other brand names or logos anywhere. ")
WHO = {"v": ("model-valentina-sheet-v2", "VALENTINA (dark waves, beauty mark)", "slate-blue sleeveless zip top and slate leggings"),
 "z": ("model-zola-sheet-v1", "ZOLA (deep-brown skin, braided ponytail)", "oxblood cropped zip jacket and oxblood leggings"),
 "a": ("model-amara-sheet-v2", "AMARA (freckles, big honey-brown curls)", "citron full-length zip one-piece"),
 "k": ("kofi-sheet-v2", "KOFI (tall broad Black man, short twists)", "graphite full-zip hoodie, hood down, and graphite joggers")}
ROOM, COURT = "vlog/loc-bedroom.jpg", "vlog/loc-court.jpg"
RAIL = ("a simple black metal clothes rail holding five garments on plain wooden hangers: an oxblood #5E1B26 cropped long-sleeve zip jacket, a slate-blue #7C93A6 sleeveless zip top, a citron #D4DF3A long-sleeve zip one-piece, a graphite #23262A zip "
  "hoodie, matching leggings folded over hangers, each with one small split-ring mark (image 1) on the left chest. ")
JOBS["loc-bedroom"] = dict(stage="vlogloc", out=ROOM, refs=[MARK, "products/zip-range-v1.jpg"], prompt=PH + "A real rented-flat bedroom at 9 am, nobody in it: unmade bed with a grey duvet, a tall leaning mirror, trainers and a tote bag on "
  "the wooden floor, a half-drunk coffee on the windowsill, sun through thin curtains, and " + RAIL + "Garments as in image 2.")
JOBS["loc-court"] = dict(stage="vlogloc", out=COURT, refs=[], prompt=PH + "An outdoor PADEL court on a bright partly cloudy morning, empty, filmed from just inside the side door: blue artificial turf with scattered sand and worn patches, white lines, a low net "
  "across the middle, tall clear glass back walls with smudges and ball marks, green metal mesh side fences, floodlight poles, trees and flats beyond, a bench with towels and water bottles, a few yellow balls.")
def K(n, who, shot, loc=None, dressed=True):
    refs = [f"characters/{WHO[w][0]}.jpg" for w in who] + ([loc] if loc else [])
    ids = " ".join(f"Image {i+1} is {WHO[w][1]}: keep face, hair and build exactly" + (f", wearing the {WHO[w][2]} from the sheet." if dressed else ", but wearing the plain home clothes described below, not the sheet outfit.") for i, w in enumerate(who))
    JOBS[n] = dict(stage="vlog", out=f"vlog/{n}.jpg", refs=refs, prompt=PH + ids + (f" Image {len(who)+1} is the location: same place, same objects." if loc else "") + " The sheets are for identity only; output one single frame. FRAME: " + shot)
RK = "Padel rackets are short, solid, stringless, plain black with drilled holes. "
K("k01","v","arm's-length selfie video. Valentina in an oversized washed grey t-shirt, hair messy, half laughing mid-sentence to the phone, one eye squinting at the sun. Behind her the unmade bed and the clothes rail.",ROOM,False)
K("k02","a","the phone looks at the clothes rail from close by; a woman's freckled hand pushes along the hanging garments, hangers swinging, fabric swaying, the oxblood jacket and citron one-piece nearest.",ROOM,False)
K("k03","a","Amara in a baggy white t-shirt and grey joggers holds the citron one-piece, still on its hanger, against her front and grins over her shoulder at the phone, guarding it from someone's reaching hand.",ROOM,False)
K("k04","k","Kofi in a plain black t-shirt and grey shorts, one arm into the graphite zip hoodie, looking down at an empty wooden hanger that has just dropped, mouth open in a laugh. Filmed from low on the bed.",ROOM,False)
K("k05","z","waist-up from close by: Zola has just pulled the oxblood cropped jacket on over a plain white t-shirt and is drawing the front zip up, chin tucked, looking down, pleased surprise starting on her face.",ROOM,False)
K("k06","vzak","mirror video: the four friends fully dressed crowd into the tall leaning mirror, Valentina in front holding the phone at chest height, Zola tying a shoe on one knee, Amara pulling a face, Kofi behind ducking to fit in. Phone visible only in the reflection.")
K("k07","zak","filmed from behind and to the side while walking quickly along a sunny residential pavement: Zola, Amara and Kofi with racket bags and water bottles, Amara walking backwards and laughing at the phone. " + RK)
K("k08","vk","arm's-length selfie at the court door, wind in Valentina's hair, she is deadpan to the phone; behind her Kofi is spinning a padel racket and dropping it. " + RK,COURT)
K("k09","k","Kofi mid huge swing having completely missed the ball, off balance, face scrunched, yellow ball bouncing past behind him toward the glass. Filmed through the open door, mesh fence edge in frame. " + RK,COURT)
K("k10","z","Zola at the net, knees bent, punching a clean backhand volley, eyes locked on the yellow ball just off her racket, braids swinging, sand kicking from her shoes. " + RK,COURT)
K("k11","a","Amara sprinting straight toward the phone to reach a ball off the glass, racket stretched out, curls flying, laughing and shouting, frame tilted as if the person filming is jumping back. " + RK,COURT)
K("k12","vzak","arm's-length selfie from slightly above: all four squeezed together after winning a point, sweaty, eyes shut with laughter, Kofi's arm round everyone, a racket edge blocking a corner of frame. " + RK,COURT)
K("k13","zak","the three sit on the blue turf with their backs against the glass wall, legs out, worn out and shiny with sweat, water bottles beside them, Zola in the middle looking up at the phone with a slow smile, jacket zip half down over a white t-shirt. " + RK,COURT)

# ---- court reshoot: the first location still had a bystander that leaked into every frame
C2 = "vlog/loc-court-v2.jpg"
JOBS["loc-court2"] = dict(stage="vlogloc2", out=C2, refs=[COURT], prompt="Same padel court, same light, completely empty of people: remove the person, arm and hair at the left edge and show the green mesh fence there instead. Keep everything else.")
JOBS["k07b"] = dict(stage="vlog2", out="vlog/k07b.jpg", refs=["vlog/k07.jpg"], prompt="Remove the printed word on the black racket bag so the bag is plain, and remove the arm at the far left edge. Keep everything else exactly the same.")
NEW = " Image of the court shows WHICH court it is, NOT the camera angle: film from a clearly different position as described. Only the named people are in frame. " + RK
K("k08b","vk","arm's-length selfie in the middle of the court, phone held low and tilted, Valentina's face large at the left third, deadpan, wind blowing hair across her mouth; the net close behind her and Kofi beyond it fumbling a racket he tried to spin."+NEW,C2)
K("k09b","k","filmed from a bench at knee height looking along the net: Kofi, full body, mid huge overhead swing that has missed, twisted off balance on one leg, face scrunched, the yellow ball dropping behind his shoulder; mesh fence close behind him."+NEW,C2)
K("k10b","z","filmed handheld from right beside the net post, close: Zola waist-up at the net punching a compact volley, yellow ball just leaving the racket, braids swinging, glass wall and trees behind her, frame slightly tilted."+NEW,C2)
K("k11b","a","filmed through the smudged glass back wall from outside: Amara running straight at the glass with racket low to scoop a ball that is bouncing off it, curls flying, mouth open laughing, reflections of trees on the glass."+NEW,C2)
K("k12b","vzak","high arm's-length selfie looking steeply down, blue turf filling the background: four sweaty faces squeezed together, eyes shut with laughter, Kofi's arm round everyone, Amara half cropped out of frame, blue turf and white line below them."+NEW,C2)
K("k13b","zak","filmed sitting on the ground facing them at eye level, close: the three slumped shoulder to shoulder against the smudged glass wall, legs stretched toward the phone, shiny with sweat, Zola in the middle, jacket unzipped over a white t-shirt, slow tired smile into the phone; Amara drinking water, Kofi with head tipped back and eyes closed."+NEW,C2)
def E(n, src, what): JOBS[n] = dict(stage="vlog3", out=f"vlog/{n}.jpg", refs=[f"vlog/{src}.jpg"], prompt=what + " Keep everything else exactly the same, same phone-video look.")
E("k09c","k09","Remove the person, arm and hair at the left edge, show the green mesh fence there. Move the camera closer so the man is larger and the frame tilts slightly; the yellow ball is in mid-air just behind his shoulder, clearly missed.")
E("k10c","k10b","Her oxblood zip jacket has full-length LONG sleeves to the wrists on both arms. Remove the bit of arm at the far left edge.")
E("k12c","k12b","Remove the phone and the hand at the top left: his raised arm simply runs out of frame at the top left corner toward the lens as in a selfie.")
E("k13c","k13b","The woman in the middle wears full-length oxblood leggings to the ankles, legs fully covered, not shorts.")
