"""Film 3, 'Shoot day': the five new models, dressing room to photo set, phone vlog with fast cuts. Women only."""
from jobs_vlog import JOBS, MARK, PH, WHO
import jobs_vlog
WHO["n"] = ("model-noor-sheet-v1", "NOOR (olive skin, jet-black sleek low bun)", "graphite zip hooded jacket, hood down, and graphite leggings")
WHO["f"] = ("model-freya-sheet-v1", "FREYA (fair skin, long blonde braid)", "chalk-white sleeveless zip vest and chalk-white leggings")
DR, ST = "shoot/loc-dressing.jpg", "set/studio-v2.jpg"
JOBS["loc-dressing"] = dict(stage="shootloc", out=DR, refs=[MARK, "products/zip-range-v1.jpg"], prompt=PH + "The empty dressing room of a hired photo studio, nobody in it, no hands or arms: a long counter with a wide mirror edged in round bulbs, "
  "some off, make-up bags, hair tools, water bottles, half-eaten pastries, coats dumped on a small sofa, trainers on a scuffed grey floor, a cold window on one side, and a black metal clothes rail with plain wooden hangers holding, left to right: "
  "an oxblood #5E1B26 cropped zip jacket, a slate-blue #7C93A6 sleeveless zip top, a citron #D4DF3A full-length zip one-piece, a graphite #23262A zip hooded jacket, a chalk-white sleeveless zip vest, and matching leggings folded over hangers. "
  "Garments as in image 2, each with one small split-ring mark (image 1) on the left chest.")
def K(n, who, shot, loc=DR, dressed=True):
    jobs_vlog.K(n, who, shot + " Only the named women are in frame, no men, no crew. Every garment stays on and fully covering.", loc, dressed)
    JOBS[n].update(stage="shoot", out=f"shoot/{n}.jpg")
    JOBS[n]["prompt"] = JOBS[n]["prompt"].replace("same place, same objects.", "same place and objects, but film from a clearly different position as described.")
Z = "Studio lights, stands and cables visible at the edges, a bare white cove behind. "
K("s01","v","arm's-length selfie in a narrow scuffed white corridor, Valentina in a washed grey t-shirt with a tote on her shoulder, no make-up, hair messy, pushing a door open with her back, mid-sentence, eyebrows up.",None,False)
K("s02","zanf","the phone comes through the door into the busy dressing room: Zola in a white t-shirt eating a croissant, Amara in a baggy white t-shirt waving, Noor in a black t-shirt bent over a bag, Freya in an old striped shirt tying her hair, all half turned.",DR,False)
K("s03","n","close on the clothes rail from the side: a woman's hand with plain nails slides hangers along, the oxblood jacket, slate top and citron one-piece swinging with motion blur, Noor's face just visible between two garments.",DR,False)
K("s04","a","Amara in a baggy white t-shirt and grey joggers hugs the citron one-piece, still on its wooden hanger, to her chest and turns away from the phone protectively, grinning.",DR,False)
K("s05","f","seen in the bulb mirror from over her shoulder: Freya in an old striped shirt holds the chalk-white zip vest on its hanger under her chin, head tilted, deciding, nose scrunched.",DR,False)
K("s06","n","Noor in a black t-shirt, one arm into the graphite zip jacket, the other sleeve inside out and stuck, laughing at herself, a wooden hanger falling past her knee.",DR,False)
K("s07","z","close, waist-up: Zola wears the oxblood cropped jacket open over a plain white t-shirt, both hands at the zip near the hem about to pull it up, chin tucked, looking down.",DR,False)
K("s08","nf","Noor, dressed, stands behind seated Freya, dressed, finishing her blonde braid with a hair tie held in her teeth, Freya wincing and laughing; seen from the counter among make-up bags.")
K("s09","a","low on the floor: Amara, dressed, sits on the scuffed floor pulling a citron trainer lace tight, curls falling over her face, looking up at the phone with one eye closed.")
K("s10","vzanf","mirror video: all five women dressed crowd into the bulb-edged mirror, Valentina in front holding the phone at chest height, Zola leaning on her shoulder, Amara pulling a face, Noor fixing her zip, Freya squeezing in at the edge half cropped. The phone visible only in the reflection.",None)
K("s11","zanf","filmed from behind, phone at hip height, walking fast down a scuffed white corridor toward a bright open studio door: Zola, Amara, Noor and Freya, Amara looking back over her shoulder laughing.",None)
K("s12","v","arm's-length selfie on the photo set, Valentina squinting into bright light, embarrassed half smile, one hand awkwardly in the air. "+Z,ST)
K("s13","n","filmed from the side behind a light stand: Noor on the white cove in a strong still stance, zip to the chin, eyes toward the photo camera out of frame, caught in a white flash, hard bright light on her. "+Z,ST)
K("s14","a","Amara mid jump on the white cove, knees up, curls exploding upward, mouth open laughing, trainers well off the floor, filmed low from the floor cables. "+Z,ST)
K("s15","z","close, slightly shaky: Zola breaking out of a serious pose into a real belly laugh, hand coming up to her mouth, braids swinging. "+Z,ST)
K("s16","f","Freya spinning round on the white cove, blonde braid whipping across the frame with motion blur, vest zip catching light, eyes finding the lens. "+Z,ST)
K("s17","vzanf","all five women packed shoulder to shoulder bending toward a glowing laptop screen on a trolley, faces lit by it, Zola's hand over her mouth, Amara pointing, Valentina open-mouthed; filmed from beside the laptop, screen facing away. ",ST)
JOBS["s18"] = dict(stage="shoot", out="shoot/s18.jpg", refs=[f"characters/{WHO[w][0]}.jpg" for w in "vazfn"], prompt="A finished high-end activewear campaign frame, photoreal, 16:9, straight on, perfectly level and still. The five women from images 1 to 5, same faces, builds and "
  "outfits, stand side by side in a loose confident line on a seamless white cove, full length with feet in frame, left to right: slate, citron, oxblood, chalk white, graphite. Calm strong gazes to the lens, relaxed hands. Large soft key light, real contact shadows, natural skin. No equipment, no text.")
