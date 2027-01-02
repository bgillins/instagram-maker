#!/usr/bin/env python3
"""Writes the Muse Video 2 prompts for the six reels, and requests.json for Higgsfield.
Shared blocks (look, man, references) live here so every clip describes him the same way."""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
EL, SHEET = '951f2b78-8e88-4287-badb-61abe0f7da1d', '1fee4d54-bc49-458a-ad5c-391db657ff22'
REF = "Every attached image is a reference only. None is a first frame or a last frame."
NOTEXT = "NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no logos, no phone interface, no timecode, from first frame to last."
LOOK = "The whole look is an honest, present-day video that a co-worker shot on a good modern phone: true household colours, clear exposure, everything readable, nothing staged, never glossy, never like an advertisement. Skin keeps its pores, its fine lines, a little redness and a faint working shine. Slight natural noise in the shadows. The comedy is played completely straight, like something that really happened."
MAN = (f"The man is <<<{EL}>>>, the man in @Image1. His face is the most important thing in the picture and it stays exactly the same from first frame to last: take his face, his completely shaved head, his ears, his short trimmed brown beard, his dark brown eyes, his broad build and his clothes. Leave behind the gray studio, the studio light, the poses and the three-panel layout. "
       "He wears a plain black short-sleeve polo with a soft collar, untucked, dark brown canvas work trousers and black leather work boots. The polo is plain, with no logo and no lettering. Bare head, bare wrists, no glasses, no gloves, no tool belt.")
SHADOW = "He is filmed from the darker side: the light comes across from beyond him, so the cheek nearest us stays in gentle, fully readable shade while the far cheek, the bridge of his nose, his brow and the curve of his bare head catch it. His eyes can always be read."
END = "He has two hands with five normal fingers each. Tools, pipes and water are solid and have real weight. Nothing anywhere carries readable words, numbers or logos. It is the present day."
P = {}

P['truck'] = (6, True, f"""A 6-second sequence of two shots with one hard cut, from a dry 2020s American comedy about working tradesmen: a plumber pulls up in his work truck outside a customer's house, rolls down the window, looks at the house for a long moment, and quietly says one word.

{REF}

{NOTEXT}

{LOOK} Dusk, a little underexposed, cool and calm.

Light: only what is really there. The last blue light of a clear desert evening falls through the open window from the left of the picture, soft and even. Inside the cab it is dim. A faint warm glow from the house across the street touches the edge of his cheekbone and sits as two small lights in his eyes. {SHADOW}

Colour: deep dusk blue, black truck, black shirt, warm natural skin.

Lens and camera: a normal lens, handheld by someone standing on the street beside the driver's door, outside the truck in both shots. Shot 2 stands in exactly the same spot as shot 1 and looks through the same open window, only closer. Small breathing movement, never locked off, never shaky.

Eyes: in both shots his face is turned toward the left edge of the picture, a three-quarter profile facing left, because the house is far off to the left and slightly above us. His eyes stay on the house the whole time and travel slowly over it, left to right and up. Never on us.

Acting: small, real, deadpan. What causes it: this customer asked him for a discount, and the house is a mansion. How he hides it: he keeps his face perfectly polite. The moment control slips: his brows pull together, his head tips forward a centimetre, and the word gets out. No mugging.

{MAN} The seat belt is across his chest.

The place: the driver's door of a clean black pickup truck parked at a kerb, a dark cab, a blurred line of dark red desert hills and the pale evening sky in the far window behind him.

Shot 1, 0-3 s. From the street, the whole driver's window in the picture, the dark side mirror big and soft at the lower left. The tinted glass is closed and reflects the sky. From the first frame it slides smoothly down and uncovers him in the driver's seat, one hand on the wheel, his head already turned to the house. The camera drifts half a step closer.
Shot 2, 3-6 s. Hard cut, much closer, his head and shoulders filling the picture, still framed by the black edge of the same open window, his face in the middle, still facing the left side of the picture. He looks the house over in silence. His brows pull together. At about four and a half seconds he says, low, flat and honestly confused: "What?" Then his mouth closes and he keeps staring at the house until the cut.

Rules. Only live sound, as the phone on the street records it, without music: the small electric motor of the window, a cricket, a far-off car, his one word. He says "What?" exactly once, his lips moving only on that word. No narration. He is the only person. {END}""")

P['estate'] = (6, False, f"""A 6-second sequence of three shots of 2 seconds each with hard cuts, a real phone video filmed by an astonished visitor at dusk: three slow pans over one enormous modern desert mansion.

{NOTEXT}

THE LOOK: an honest present-day phone video, sharp and natural, slightly noisy in the sky, never like a real estate advertisement. The wealth is real and absurd.

THE PLACE: a vast contemporary Southwest estate at the foot of glowing red sandstone cliffs in southern Utah: long low walls of cream stucco and stacked red stone, deep flat roofs, huge glass walls lit warm from inside, sculpted junipers, agave and smooth boulders. No people, no vehicles.

LIGHT: the blue hour just after sunset. A clear deep-blue sky with the last pink on the top of the red cliffs. Warm golden light pours out of every window and from small lamps along the paths, and lies on the water and the pale stone.

COLOUR: dusk blue, red rock, cream stucco, warm gold.

CAMERA: a phone held upright at a standing person's eye level. Every shot is one smooth, steady pan that is already moving at its first frame and still moving at its last. No zoom.

Shot 1, 0-2 s. The front of the house from the circular drive of pale pavers: a tall glass entrance two storeys high, a long sheet of water falling down a stone wall beside it. The camera pans slowly left to right along the facade, the red cliffs huge behind.
Shot 2, 2-4 s. The back terrace: a very long infinity pool, still and turquoise, running toward the red cliffs, fire bowls burning along its edge, a row of cream loungers, an outdoor kitchen under a deep roof. The camera pans slowly left to right along the water.
Shot 3, 4-6 s. Inside: a master bathroom the size of an apartment, all pale travertine, a freestanding stone bathtub in front of a glass wall with the red cliffs outside, a long row of brass faucets over stone basins, a glass shower with many brass shower heads. The camera pans slowly left to right past the faucets.

RULES. Only quiet live sound: falling water, a light evening breeze, no music, nobody speaks. No people. The building stands straight and solid and does not change while the camera moves. Nothing carries readable words.""")

P['point'] = (5, True, f"""A single continuous shot of 5 seconds with no cuts, one unbroken take, from a dry 2020s American comedy about working tradesmen: in plain daylight, a plumber walks out of the open steel door of a basic plumbing warehouse, straight toward us, stops, and with a completely straight face points one finger up at the sky.

{REF}

{NOTEXT}

{LOOK}

Light: only what is really there. Bright, soft, late-morning daylight from a thinly clouded sky, high and a little to the left of the picture. The pale concrete apron throws soft light back up from below. One side of his face is a little brighter, the other falls into gentle, fully readable shade, and his eyes stay clearly visible. The inside of the warehouse behind the door is dim and plain. As he steps out, the daylight slides over his bare head, then his face, then his shirt.

Colour: warm sand-coloured metal wall, dark gray door frame, light gray concrete, black polo, brown trousers.

Lens and camera: a normal phone lens at chest height, four metres from the wall, square to it, vertical picture. The camera stays where it is for the whole shot, with only the tiny breathing of a person standing still and holding a phone. No zoom, no pan, no push-in. It is wide enough that the whole door is in the picture, and the plain empty metal wall above the door fills the top quarter of the picture from first frame to last. His head and his raised hand never go into that top quarter.

His eyes: on the phone lens, on us, calm and level, the whole time. His head stays level and his eyes do not follow his finger up.

Acting: small, real, deadpan. He has one very wise thing to pass on and he takes it seriously. What he hides: he knows it is silly. It shows only in the firm closed mouth, one slow blink, and a tiny lift of the eyebrows as the finger goes up. No smile, no talking, no lip movement, no nodding.

{MAN} His hands are empty.

The place: the outside of a basic light-industrial warehouse in the desert. One flat wall of tall vertical corrugated metal panels in a warm sand colour, with small screw heads and a little red dust along the bottom. In the middle of it one plain single steel door in a dark gray steel frame, already standing wide open, hinged on the right, swung outward against the wall. Beside the door a short bundle of copper pipes leans against the wall. In front of it a wide, plain concrete apron with a few hairline cracks and one straight joint. Nothing else: no signs, no numbers, no stickers, no windows, no vehicles, no other people.

The shot, in one unbroken take:
0-2 s. From the very first frame he is already in the open doorway in mid-stride, full length, stepping over the threshold. He walks straight toward us at a brisk, ordinary pace, three steps, arms swinging loosely.
2-3 s. He plants both feet and stops about two metres in front of the door, seen from the knees up, in the middle of the picture. In the same movement his right hand comes up, elbow bent, to beside his head, and the index finger points straight up at the sky. The other three fingers are folded into the palm with the thumb over them. His left arm hangs relaxed at his side.
3-5 s. He holds it, perfectly still, looking at us. One slow blink. The raised finger does not move. He is still holding it at the last frame.

Rules. Only live sound, as the phone records it, without music: boots on concrete, a light breeze, faint distant traffic. Nobody speaks. He is the only person in the picture. Exactly one finger points up. The door, the frame and the ground are solid, and the door does not move. {END} One take, no cuts, no change of angle.""")

P['caught'] = (12, True, f"""A single continuous shot of 12 seconds with no cuts, one unbroken take, a real phone video filmed by a homeowner from her own eyes: she steps round a wall corner into her kitchen and catches the plumber filming himself beside her open sink cabinet, and he slides his phone away across the floor, drops to his knees and pretends he was working all along.

{REF}

{NOTEXT}

HIS FACE matters most. It is steady, sharp and the same man in every frame. He stays between two and two and a half metres from the lens, his head never comes toward it and never smears.

{LOOK}

LIGHT: only what is really in the room. Late-morning daylight comes through the window over the sink at the left. Warm recessed ceiling lights fill the rest. {SHADOW} The light stays steady.

COLOUR: white painted cabinets, pale oak floor, light gray stone counter, black shirt, one red toolbox. Warm and ordinary.

LENS AND CAMERA: the normal lens of a phone held upright at a standing woman's eye level. We are her eyes. She starts tight behind the wall, leans round the corner, takes two slow quiet steps into the kitchen, and stops about two and a half metres from him with a clear view of him and the floor behind him. Small footstep bounce, one little jolt of surprise when he sees her. When the phone slides away the camera dips after it half a beat late, then comes back to his face and stays there. It never zooms and never circles him.

SPEECH: three short lines, each spoken once, in natural American English.
The man, to his own phone, bright and a bit too rehearsed: "Hey, this is On Point Plumbing."
The homeowner, a woman, unseen, close to the microphone, flat and curious: "Hey."
The man, a second and a half later, too casual, a little out of breath, eyes on the pipe: "I'm not doing anything here."
His lips move only on his two lines. Her voice comes from behind the camera and his mouth stays shut while she speaks.

EYES: first he looks only at the screen of his own phone, on the left of the frame. At "Hey" his eyes jump to the homeowner. We are the homeowner, so for that one frozen second he looks straight at us. Then his eyes drop to the pipe under the sink and stay there. After his last line one quick sideways glance at us to see if it worked, and back to the pipe.

ACTING: what causes it: a grown man has been caught making a selfie video at work. How he hides it: speed, and a very serious working face. The moment control slips: the frozen second with his mouth still half open from his own sentence, and the tiny glance at the end. Small and real. No mugging, no wide cartoon eyes.

{MAN} He is the only person we see. Of the homeowner we see only one bare hand in the first second, a slim woman's hand with short plain nails on the wall corner.

THE PLACE: a lived-in family kitchen. A run of white shaker cabinets along the left with a light gray stone counter and a farmhouse sink under the window. The two doors under the sink stand wide open and show a white plastic trap and two braided supply hoses. A folded gray towel and a red steel toolbox with a big steel pipe wrench lying on top stand on the floor in front of the open cabinet. Behind him the pale oak floor runs clear and empty down the kitchen to a plain white door.

THE TAKE, in one piece:
0-2 s. We are close behind the wall. A plain painted wall corner fills half the picture at the right, soft and huge, with the homeowner's fingers on its edge. We lean round it and the kitchen opens up. We can already hear him clear his throat.
2-5 s. Now we see him, framed from head to thighs, standing beside the open sink cabinet, turned three quarters to the left, one arm stretched out in front of him with a black phone held upright at face height, its screen toward his own face. He smiles at the screen and says: "Hey, this is On Point Plumbing." He has not noticed us. We take two quiet steps closer. The wall and the hand slip out of the frame.
5-7 s. From behind the camera the homeowner says: "Hey." His head turns and his eyes land on us. He freezes, arm still out, phone still up, mouth half open. One full second of nothing.
7-8 s. All at once he bends his knees, swoops the arm down low past his hip and lets the phone go at floor level. It slides flat on its back over the wood, away from us toward the white door, and comes to rest two metres behind him. A quick, low, soft slide. The phone never leaves the floor. He does not look at it.
8-9 s. In the same movement he is down on his knees at the open cabinet, takes the big wrench from the toolbox and sets its jaws on the white plastic trap under the sink.
9-12 s. Kneeling in profile, his face clear and well lit in the upper half of the picture, he turns the wrench in tiny careful moves, very serious, and says to the pipe: "I'm not doing anything here." A short pause. One quick sideways glance at us, and back to the pipe. The take ends on him working.

RULES. Only live sound, as the homeowner's phone records it, without music: her soft footsteps, the quiet hum of a fridge, his voice with a little kitchen echo, one soft dry hiss as the phone slides over wood, a small clink of the wrench. No crash. No narration. There is one phone, the same black phone from start to finish, and after the slide his hands hold only the wrench. No water leaks and nothing breaks. One man, one unseen woman, no one else. {END} One unbroken take with no cuts.""")

P['heater'] = (6, True, f"""A 6-second sequence of two shots of 3 seconds each with one hard cut, from an honest documentary about American tradesmen: in a desert garage, a plumber sets a brand-new tank water heater in place and tightens the last copper fitting on top of it, calm and completely sure of himself.

{REF}

{NOTEXT}

{LOOK}

Light: only what is really there. The garage door is open at the far left and hard, clean morning daylight comes in low from there. One bare bulb glows warm on the ceiling. {SHADOW} The bright daylight runs as one long soft line down the white steel tank.

Colour: white tank, bright new copper, raw drywall, black shirt, warm skin.

Lens and camera: a normal lens close to him, handheld, shoulder height, breathing with him, always travelling a little. In both shots his head and hands are in the upper half of the picture, and the lower third holds only the plain white side of the tank.

Eyes: on his own hands and the fitting. Never on us.

Acting: concentration. What causes it: this has to be right the first time. It shows in the set jaw, the slow breath out through the nose, the small satisfied nod he gives to the pipe and not to anybody else.

{MAN}

The place: a tidy two-car garage with raw drywall. In the corner a low, square, sturdy platform of raw lumber on the concrete floor. Two copper pipes come down the drywall above the platform. A dolly and an old rusty tank stand blurred behind.

Shot 1, 0-3 s. From the front at chest height: the new tank is completely bare, a plain smooth white steel cylinder as tall as his chest, with nothing connected on top of it: no pipes, no vent, no small blue tank. He has both arms round it and walks it the last few centimetres into place on the wooden platform, shoulders working, then it settles flat with a low thud and he lets go. The camera slides from left to right with him.
Shot 2, 3-6 s. Later, the same tank in the same corner, now connected: two flexible braided steel hoses run from the wall pipes down to the two fittings on its flat top. Closer, from the side, his face in profile above the top of the tank: he turns a big steel wrench on a brass and copper fitting, one slow strong quarter turn, then a second. He stops, runs his thumb once round the dry joint, and gives it one small nod. The camera eases in toward his hands and face.

Rules. Only live sound, as a microphone in the garage records it, without music: the thud of the tank, the click of steel on brass, his breath, birds outside. Nobody speaks. He is alone. No leak, no steam, no sparks. {END}""")

P['undersink'] = (10, True, f"""A single continuous shot of 10 seconds with no cuts, one unbroken take, from a deadpan crime comedy: seen from deep inside a dark kitchen sink cabinet, a plumber leans in with a flashlight, looks round like a man hiding something, and quietly takes the drain pipe apart.

{REF}

{NOTEXT}

The look: real, close and a little sinister, like a thriller that happens to be about plumbing. A true present-day picture, natural colours, deep but readable shadows, real skin with pores and a faint shine of sweat.

Light: only what is really there. Behind him the kitchen is bright with plain daylight, which rims his bare head, his ears and his shoulders. In front, a small steel flashlight lies on the cabinet floor at the left and throws one hard white beam up across the pipes and onto his face from below and to the side. One side of his face is lit, the other falls into soft brown shadow. His eyes can always be read and catch a small point of light.

Colour: dark wood, white plastic pipe, black shirt, cool daylight behind, warm skin.

Lens and camera: a wide lens standing on the floor at the back wall of the cabinet, looking out through the two open doors at him. The cabinet frame makes a dark border on both sides. The camera creeps forward by a hand's width over the whole take. His face is in the upper third of the picture from first frame to last, never lower. The white curved trap hangs large in the middle. The lower half of the picture is dark, plain cabinet floor.

Eyes: on the pipe in front of him, and twice over his shoulder into the kitchen behind him. Never on us.

Acting: completely serious. What causes it: nothing at all, it is an ordinary drain repair. How it looks: like he is getting rid of evidence. It shows in the held breath, the slow careful fingers, the quick check over the shoulder, the jaw that only relaxes at the end.

{MAN} Here he also wears thin black rubber work gloves.

The place: the inside of an ordinary sink cabinet of dark brown wood: the underside of a steel sink, a white plastic P-trap with two big ring nuts, two braided steel supply hoses with small oval valves, a low gray bucket standing right under the trap. Behind him a clean bright kitchen, out of focus.

The take, in one piece:
0-2 s. He is already crouching in the open doors, leaning in, his face lit from the side. He glances quickly over his shoulder into the empty kitchen, then back.
2-4 s. His gloved hand reaches up to the small valve at the right and slowly turns it shut, a quarter turn.
4-8 s. With both hands he unscrews the ring nut of the white trap, turn by turn, and lowers the curved pipe out of its place. A short gush of gray water drops into the bucket.
8-10 s. Holding the curved pipe in both hands like something precious, he looks over his shoulder once more, then down at the pipe, and breathes out.

Rules. Only live sound, as a microphone in the cabinet records it, without music: his breath, the squeak of the valve, plastic threads turning, water hitting the bucket. Nobody speaks. He is alone. No blood, no weapon, nothing but plumbing. {END} One take, no cuts.""")

P['stress-open'] = (6, True, f"""A single continuous shot of 6 seconds with no cuts, one unbroken take, from a dry comedy about small business owners: a plumber finishes a pipe joint, wipes it dry, leans back satisfied, and one single drop of water forms and falls.

{REF}

{NOTEXT}

{LOOK}

Light: only what is really there. A small window high on the right gives cool daylight. One bare warm bulb hangs at the left. {SHADOW}

Colour: bright copper, pale plaster, black shirt, warm skin.

Lens and camera: a normal lens at his eye level, one and a half metres away, handheld and breathing. The camera starts a little to the left of him and drifts slowly to the right and closer. His face stays in the upper half of the picture, above the middle. Blurred copper pipes cross the near corner of the frame.

Eyes: on the joint in front of him, then slowly up to the ceiling. Never on us.

Acting: what causes it: he has fixed this joint three times today. How he hides it: he stays very calm. The moment control slips: the breath leaves him, his lids close, his shoulders drop. No shouting, no mugging.

{MAN}

The place: a narrow utility room with an opened plaster wall, two vertical copper pipes with a brass valve at the height of his chest, a white washing machine behind him.

The take, in one piece:
0-2 s. He stands at the open wall and tightens the brass nut with a wrench, one last firm pull, then wipes the joint dry with a small blue cloth.
2-3 s. He lowers his hands, looks at it and gives one small proud nod.
3-4 s. One clear drop swells under the brass nut and falls.
4-6 s. He does not move. His eyes follow the drop down. Then his lips press together, his cheeks puff, he breathes out very slowly and his eyes go up to the ceiling and stay there.

Rules. Only live sound, without music: the click of the wrench, the cloth, one clear drip, one long breath. Nobody speaks. He is alone. Exactly one small drop, no spray, no flood. {END}""")

P['stress-a'] = (12, True, f"""A 12-second sequence of four shots of 3 seconds each with hard cuts, from a dry comedy about a man who owns a small plumbing business: four different days, four different worries, one very straight face.

{REF}

{NOTEXT}

{LOOK}

Light: in every shot only the daylight or the lamps that are really in that place, always from one side. {SHADOW}

Lens and camera: a normal lens, handheld, close to him, always drifting a little. In every shot his face is in the upper half of the picture, above the middle.

Eyes: on the thing in front of him in each shot. Never on us.

Acting: deadpan. Each shot holds one feeling, and he tries to keep it off his face. It shows in the breath, the jaw, the lids.

{MAN} The same clothes in all four shots.

Shot 1, 0-3 s. NOT ENOUGH WORK. A silent workshop with shelves of pipe fittings, dusty sun from a side window. He sits hunched on an upturned white bucket, elbows on his knees, staring down at a black phone that lies face up and dark on the concrete floor between his boots. Nothing happens. His thumb taps his knee. The camera creeps closer.
Shot 2, 3-6 s. TOO MUCH WORK. The open front door of a house, bright day behind him. He squeezes in sideways through the doorway, overloaded: a brand-new white toilet bowl hugged against his chest, a coil of blue pipe over one shoulder, a red toolbox hanging from one hand. His cheeks are puffed, his eyes search for somewhere to put it all. The camera backs away ahead of him.
Shot 3, 6-9 s. TOO MANY SMALL JOBS. Very close, a bright bathroom: he holds one tiny black rubber faucet washer between finger and thumb right in front of his eyes and studies it with enormous seriousness, a chrome faucet blurred big at the edge. He blinks once. The camera slides round his hand.
Shot 4, 9-12 s. TOO MANY BIG JOBS. A huge industrial boiler hall with cold ceiling lights. He stands with his back half to us, looking up, very small beside two endless rows of giant steel tanks and a ceiling full of thick pipes. He holds one small wrench. His head turns slowly from left to right along all of it, and we see his face in profile. The camera tilts down from the pipes to him.

Rules. Only live sound of each place, without music: a ticking clock and distant traffic, a door and heavy breathing, a dripping faucet, the deep hum of machines. Nobody speaks. He is alone in every shot. {END}""")

P['stress-b'] = (12, True, f"""A 12-second sequence of four shots of 3 seconds each with hard cuts, from a dry comedy about a man who owns a small plumbing business: four different days, four different worries, one very straight face.

{REF}

{NOTEXT}

{LOOK}

Light: in every shot only the daylight or the lamps that are really in that place, always from one side. {SHADOW}

Lens and camera: a normal lens, handheld, close to him, always drifting a little. In every shot his face is in the upper half of the picture, above the middle.

Eyes: on the thing in front of him in each shot. Never on us.

Acting: deadpan. Each shot holds one feeling, and he tries to keep it off his face. It shows in the breath, the jaw, the lids.

{MAN} The same clothes in all four shots.

Shot 1, 0-3 s. UNDER QUOTING A JOB. A hallway with a big square hole cut in the plaster wall. Seen from inside the wall, past a blurred pipe: he leans into the opening with a flashlight and finds a hopeless tangle of old, green, crusted pipes running in every direction. The beam moves over them. His mouth opens a little, his eyes close, and he lowers his forehead against the edge of the hole. The camera drifts sideways behind the pipes.
Shot 2, 3-6 s. OVER QUOTING A JOB. The front step of a suburban house in flat daylight, seen from the side. He stands facing a plain blue front door with a plain clipboard in one hand and a hopeful half smile. The door swings firmly shut a hand's width from his nose. He stays exactly as he is. Only the smile slowly goes out. The camera eases in on his profile.
Shot 3, 6-9 s. NOT HAVING A DAY OFF. Deep night in a dark basement, the only light a small headlamp on a black strap round his bare head and one warm lamp far behind. He kneels at a pipe with a wrench, eyelids falling, head sinking slowly forward. He jerks awake and carries on turning the wrench. The camera creeps closer.
Shot 4, 9-12 s. HAVING A DAY OFF. His own sunny living room with an open kitchen. A kitchen faucet stands big and blurred at the left edge of the frame, close to the lens, and lets go one slow drop after another. Behind it, in focus, he sits stiffly on a gray sofa with his hands flat on his knees, staring straight at the faucet, one knee bouncing. His right hand creeps toward a wrench on the cushion beside him. The camera drifts slowly toward him.

Rules. Only live sound of each place, without music: a flashlight click and a long breath, a door shutting, a slow ratchet and a snore cut short, a steady drip. Nobody speaks. He is the only person visible in every shot, and the door closes without showing anyone. The headlamp is worn only in shot 3. {END}""")


# ---- Round 2: plumbing shots built on checked stills (prompts/plates.py). One shot per clip, nothing taken apart, no leaks.
PLATE = {}   # clip -> Higgsfield job of its approved still
TRUE = ("Everything about the plumbing is correct and physically possible, as a licensed plumber would do it. Pipes, tanks and fittings are rigid: they never bend, move, merge, appear or vanish. "
        "Hands, arms and tools never pass through a cabinet, a door, a wall, a pipe or a tank. Every joint is dry: no drip, no leak, no spray, no puddle.")
REAL = ("It must pass for a clip off a real plumber's phone: slightly imperfect exposure, a bright window or doorway that burns out a little, mild noise in the dark corners. Surfaces are used: scuffs, dust on the concrete, fingerprints on metal, pencil marks on the wall. "
        "His polo is creased, with a little drywall dust, his forearms have a few smudges, his forehead shines. Movement has real weight and small hesitations.")
def still(key, plate, sec, opening, light, cam, act, take, sound):
    PLATE[key] = plate
    P[key] = (sec, True, f"""A single continuous shot of {sec} seconds with no cuts, one unbroken take, {opening}

Every attached image is a reference only. @Image1 is the man. @Image2 is the real place: copy its room, its plumbing, its objects, their sizes, his position and the framing exactly as they are there. Do not copy its clean, over-polished finish.

{NOTEXT}

{LOOK} {REAL}

Light: only what is really there, as in @Image2, a little uneven. {light}

Lens and camera: a normal phone lens held by a co-worker. {cam}

Acting: small, real, deadpan. {act}

{MAN}

The take: {take}

Rules. Only live sound, as the phone records it, without music: {sound} Nobody speaks and his lips do not form words. He is the only person. {TRUE} {END}""")

still('dolly', 'ceba2c6b-fc6a-4678-9b6d-46faa09800c5', 4,
 "from an honest video about tradesmen: a plumber wheels a brand-new 50 gallon gas water heater into a garage on an appliance dolly, and it is heavy.",
 "Bright driveway behind him, soft daylight on the floor.",
 "It backs away slowly ahead of him at chest height, so the full tank and the man stay in the picture from the floor to above his head.",
 "The tank weighs 150 pounds and he feels it: arms straight, shoulders loaded, slow short steps, jaw set, one breath out through the nose. His eyes are on the floor in front of the wheels.",
 "the tall tank is strapped upright to the dolly and tipped back toward him, its top level with his chin. Both his hands grip the two handles behind it. From the first frame he is already walking, pushing it slowly toward us, three heavy careful steps, the two rubber wheels rolling on the concrete. The tank stays strapped to the dolly the whole time and is never lifted, carried or set down.",
 "rubber wheels on concrete, the strap creaking, boots, his breath.")
still('valve', 'VALVE', 4,
 "from an honest video about tradesmen: a plumber finishes a 50 gallon water heater installation in a garage alcove and opens the cold water valve.",
 "Soft even daylight from the open garage at the right.",
 "Almost still at chest height, drifting a hand's width closer. His head and raised hand stay in the upper half of the picture.",
 "Calm pride in a clean job. His eyes stay on the valve, then travel once slowly down the tank. One small nod to the tank, not to anybody else.",
 "he already has his fingers on the small red valve lever above the tank. In the first second and a half he turns that lever a quarter turn until it lies along the pipe. He lets go, lowers his arm to his side, looks the tank over from top to bottom and gives it one small nod. Nothing else moves.",
 "the click of the valve, water running quietly inside the pipe, birds outside.")
still('undersink', '812d7c4d-f506-454c-82ca-6c41137754e3', 10,
 "from a deadpan crime comedy: seen from deep inside a dark sink cabinet, a plumber crouches outside, checks the drain under the sink by hand and looks over his shoulder like a man hiding something.",
 "A bright kitchen behind him, and a slim work light in the cabinet that lights the pipes and one side of his face. His eyes can always be read.",
 "It stands on the cabinet floor and creeps forward by a hand's width over the whole take. His face is in the upper third from first frame to last. The lower half is dark, plain cabinet floor.",
 "Completely serious. Nothing is wrong, it is an ordinary check of a drain, but he does it like he is getting rid of evidence: the held breath, the slow careful fingers, the quick looks behind him.",
 "0-3 s: his gloved hand rests on the curved trap. He looks slowly over his shoulder into the empty kitchen, then back at the pipe. 3-7 s: his gloved fingers close round the ring nut on the trap and try it, one small slow turn to tighten it. The drain stays fully connected and does not move. 7-10 s: he lets go, wipes the trap once with his thumb, glances over his shoulder once more, looks back at the pipe and breathes out. Nothing is ever taken apart, and no water appears.",
 "his breath, the faint squeak of the glove on plastic, a fridge humming in the kitchen.")
still('stress-open', 'OPEN', 6,
 "from a dry comedy about small business owners: a plumber has just finished a perfect copper repair, and then his phone starts to buzz.",
 "Daylight from the window at the left.",
 "At his eye level, one and a half metres away, breathing, drifting slowly closer. His face stays in the upper half of the picture.",
 "What causes it: the work is perfect, and the phone never stops. How he hides it: he stays very calm. The moment control slips: lids close, cheeks fill, the breath leaves him slowly.",
 "0-2 s: he looks at the two finished copper pipes in the wall opening beside him, holding a folded gray rag, and gives one small proud nod. 2-3 s: a phone buzzes in his trouser pocket. He freezes. He does not take it out. 3-6 s: it buzzes again and again. His lips press together, his cheeks puff, he breathes out very slowly and his eyes go up to the ceiling and stay there. The pipes stay perfectly dry and still the whole time.",
 "a phone buzzing in a pocket, one long breath, quiet room tone. No dripping sound.")
still('underquote', 'c6c1c24e-e364-40d5-972e-a46b208fa25d', 4,
 "from a dry comedy about small business owners: a plumber looks into an opened wall and finds rusted old pipes that he did not price for.",
 "Warm hallway light behind him and his small flashlight.",
 "Inside the wall, looking out between the two old pipes, easing slowly closer to his face, which stays in the upper half of the picture.",
 "What causes it: he gave a price before he opened the wall. How he hides it: he does not, for once. His eyes close.",
 "he leans in behind the two rusted pipes and moves the flashlight slowly up one pipe and down the other. His mouth opens a little. Then his eyes close and his head sinks forward. He touches nothing, and the old pipes do not move.",
 "the click of the flashlight, one long breath, a floorboard.")
still('night', 'NIGHT', 4,
 "from a dry comedy about small business owners: late at night a plumber has fallen asleep on the garage floor against a water heater he has just finished.",
 "One warm work lamp far behind him and the small headlamp on his head.",
 "Low, at his eye level, creeping closer. His face stays in the upper half of the picture.",
 "Pure exhaustion, played straight.",
 "he sits asleep against the tank, chest rising and falling, mouth slightly open, one short snore. His head slips a little to the side, his eyes open for a moment, he looks at the wrench in his lap, and his eyes fall shut again.",
 "one short snore, the quiet hiss of a burner, a cricket outside.")
still('dayoff', '95ff57e3-f26a-4c69-ac56-793e4b7aaa16', 4,
 "from a dry comedy about small business owners: on his day off a plumber sits bolt upright on his own sofa with his tool bag on his lap and does not know what to do.",
 "Low morning sun from the window.",
 "Straight in front of him, easing slowly closer, never above his eye level.",
 "He is trying to relax and failing. It shows in one bouncing knee and the fingers on the bag.",
 "he sits with both arms round the tool bag, one knee bouncing. His eyes go to the coffee, to the window, then straight ahead past us. His arms tighten round the bag.",
 "a wall clock ticking, tools clinking softly in the bag, birds.")

P['toomuch'] = (4, True, f"""A single continuous shot of 4 seconds with no cuts, one unbroken take, from a dry comedy about small business owners: a plumber sits in his parked work truck between two jobs, and every phone he owns wants something from him.

{REF}

{NOTEXT}

{LOOK} {REAL}

Light: only what is really there. Hard desert midday light through the windshield and the side window, the cab itself in softer shade. {SHADOW}

Lens and camera: a normal phone lens held by someone in the passenger seat, at his eye level, breathing, easing slowly closer. His face stays in the upper half of the picture.

Eyes: on the phone in his hand, then out through the windshield. Never on us.

Acting: small, real, deadpan. Far too much work, and he tries to look in control. It shows in the slow blink and the breath he lets out through puffed cheeks.

{MAN} The seat belt is off.

The place: the front of an ordinary, used work truck: dusty dashboard, a coffee cup, a roll of white pipe tape, a folded rag, a clipboard with a messy pile of handwritten paper sheets leaning on the steering wheel, a stucco house blurred outside.

The take: he holds one phone to his ear with his left hand, listening and nodding. On the dashboard a second phone lights up and buzzes, sliding a little. He looks at it, closes his eyes for a moment, opens them, and stares out through the windshield while it goes on buzzing.

Rules. Only live sound, as the phone records it, without music: a phone buzzing on plastic, a tiny unclear voice in the other phone, a far lawn mower. Nobody speaks and his lips do not form words. He is the only person. {END}""")

P['bigjobs'] = (4, True, f"""A single continuous shot of 4 seconds with no cuts, one unbroken take, from a dry comedy about small business owners: a plumber stands alone on the dirt in front of a huge half-built apartment building and realises that all of it needs plumbing.

{REF}

{NOTEXT}

{LOOK} {REAL}

Light: only what is really there. Flat, bright, hazy desert morning light from the left. {SHADOW}

Lens and camera: a normal phone lens held by a co-worker behind his right shoulder, at shoulder height. It starts on his face in three-quarter profile, large in the upper half of the picture at the right, and drifts slowly sideways so more and more of the building shows behind him.

Eyes: on the building, moving slowly up and along it. Never on us.

Acting: small, real, deadpan. The job is far too big for one man. His mouth opens slightly, he swallows, his shoulders sink.

{MAN} He also wears a plain scuffed white hard hat with no logo, and holds one roll of building plans under his arm.

The place: a real construction site in southern Utah: a four-storey apartment building in bare wood framing, open floors, rows of studs, house wrap on one side, a telescopic forklift parked far off, stacks of lumber, tyre tracks in red dirt, red cliffs far behind. Ordinary, messy and real.

The take: he stands still and looks up at the building, then slowly along it from left to right, floor after floor. He swallows, looks down at the one roll of plans under his arm, and back up.

Rules. Only live sound, as the phone records it, without music: wind, a far nail gun, a reversing beeper. Nobody speaks. He is the only person close to us, a few workers far off are only dots. The building is rigid and correct. {END}""")

P['greatroom'] = (4, False, f"""A single continuous shot of 4 seconds with no cuts: a real phone video by an astonished visitor, one slow pan across the absurdly large great room of a desert mansion at dusk.

Every attached image is a reference only. @Image1 is the real room: copy it exactly.

{NOTEXT}

The look: an honest present-day phone video, sharp and natural, never like a real estate advertisement. Warm lamps inside, blue dusk and red cliffs outside the glass.

Camera: a phone held upright at a standing person's eye level, one smooth steady pan from left to right that is already moving at the first frame and still moving at the last. No zoom.

Rules. Only quiet live sound: a low fire and the room. No music, nobody speaks, no people. The building and the furniture are solid and do not change while the camera moves. No readable words.""")
PLATE['greatroom'] = '1b143c32-83cb-49e2-8867-334064a6e317'

P['caught'] = (12, True, f"""A single continuous shot of 12 seconds with no cuts, one unbroken take, a real phone video filmed by a homeowner from her own eyes: she steps into her kitchen and catches the plumber filming himself beside her open sink cabinet. He is so startled that the phone slips out of his hand, and he quickly kneels and ducks under the sink as if he had been working all along.

Every attached image is a reference only. @Image1 is the man. @Image2 is the real kitchen: copy its cabinets, its sink, its drain pipes, its window and its floor exactly. In @Image2 his head and shoulders are already inside the cabinet under the sink, which is exactly where he ends up.

{NOTEXT}

HIS FACE matters most. It is steady, sharp and the same man in every frame. He stays about two metres from the lens, his head never comes toward it and never smears.

{LOOK}

Light: only what is really in the room. Soft daylight through the window over the sink and quiet ceiling light. It stays steady.

Lens and camera: the normal lens of a phone held upright at a standing woman's eye level. We are her eyes. She takes two slow quiet steps into the kitchen and stops with a clear view of him, the open cabinet and the floor at his feet. Small footstep bounce. She tilts down with him when he kneels and stays on him. No zoom.

Speech: three short lines, each spoken once, in natural American English.
The man, to his own phone, bright and a bit too rehearsed: "Hey, this is On Point Plumbing."
The homeowner, a woman, unseen, close to the microphone, friendly and curious: "Hey."
The man, from under the sink, too casual: "I'm not doing anything here."
His mouth stays shut while she speaks.

Eyes: first only on the screen of his own phone. At "Hey" his eyes jump to the homeowner, which is us, for one frozen second. Then down to the pipes under the sink. At the very end one quick sideways glance at us, and back to the pipes.

Acting: polite, embarrassed, likeable. A grown man has been caught making a selfie video at work. He is never angry and never rough. Small and real, no mugging.

{MAN} He is the only person we see.

The place: the kitchen of @Image2. The sink cabinet is one wide clear opening with no post in the middle, both doors already wide open. Inside it is clean, dry and empty apart from the connected white drain pipe and the two shutoff valves. No tools, no toolbox and no towel anywhere in the room.

The take, in one piece:
0-4 s. He stands beside the open sink cabinet, seen from head to thighs, turned three quarters to the left, one arm stretched out with a black phone held upright at face height, its screen toward his own face. He smiles at the screen and says: "Hey, this is On Point Plumbing." He has not noticed us. We take two quiet steps closer.
4-6 s. From behind the camera the homeowner says: "Hey." His head turns, his eyes land on us and he freezes, arm still out, eyebrows up.
6-7 s. The phone simply slips out of his loosened fingers. It falls straight down beside his own foot, lands flat on the floor with one small soft clack and lies still. He does not throw it, does not push it and does not swing his arm.
7-9 s. He sinks down onto both knees in front of the open cabinet and ducks his head and shoulders in under the sink through the clear opening, one hand resting on the cabinet floor.
9-12 s. His head and both shoulders are now fully under the sink, below the top edge of the opening, and stay there until the end. His face in profile, clear and well lit, he looks up at the drain pipe very seriously, rests his fingertips lightly on the white trap and says: "I'm not doing anything here." A short pause, one quick sideways glance at us, and back to the pipe.

Rules. Only live sound, as the homeowner's phone records it, without music: her soft footsteps, a fridge humming, his voice, one small clack of the phone. He holds no tool at any time. There is one phone, and after it falls it stays on the floor and his hands are empty. {TRUE} One man, one unseen woman, no one else. {END} One unbroken take with no cuts.""")
PLATE['caught'] = '7a9b13aa-57ea-400c-af26-9b934f1672d6'
PLATE |= json.loads((H / 'plates-approved.json').read_text())

# ---- "What nobody sees" (owner's idea): crawl space, then attic in summer. One shot per clip, built on checked stills.
GEAR = (f"The man is <<<{EL}>>>, the man in @Image1. His face is the most important thing in the picture and it stays exactly the same from first frame to last: take his face, his completely shaved head, his ears, his short trimmed brown beard, his dark brown eyes and his broad build. Leave behind the gray studio, the clean clothes, the poses and the three-panel layout. "
        "His clothes, gloves, headlamp, dirt and sweat are exactly those of @Image2.")
def hard(key, plate, sec, opening, cam, act, take, sound):
    PLATE[key] = plate
    P[key] = (sec, True, f"""A single continuous shot of {sec} seconds with no cuts, one unbroken take, from an honest documentary about working plumbers: {opening}

Every attached image is a reference only. @Image1 is the man. @Image2 is the real place: copy its space, its height, its dirt, its wood, its pipes, his position and the framing exactly as they are there. Do not copy its clean, over-polished finish.

{NOTEXT}

The look: a real phone video that a co-worker shot on the job, in there with him. Nothing staged, never glossy, never like an advertisement. Skin keeps its pores, its redness and its sweat. Real noise in the dark corners, slightly imperfect exposure, dust in every beam of light.

Light: only what is really there, as in @Image2: his headlamp, which swings with his head, and the little daylight that gets in. His eyes can always be read.

Lens and camera: a normal phone lens held by a co-worker who is in the same cramped space. {cam}

Eyes: on the work and on where he is going. Never on us.

Acting: no acting. Real physical effort, real weight, no mugging and no smile. {act}

{GEAR}

The take: {take}

Rules. Only live sound, as the phone records it, without music: {sound} Nobody speaks and his lips do not form words. He is the only person. {TRUE} Any water line in the picture is one continuous length and stays as it is in @Image2. {END}""")

hard('crawl', 'dde9633e-c8c4-421a-9893-c3fcbb1400b8', 6,
 "a plumber crawls military style on his stomach through a tight crawl space under a house, over dirt and rocks.",
 "It lies just above the dirt and backs away slowly ahead of him, bumping once on a rock. His face stays in the upper half of the picture.",
 "Every half metre costs him. Jaw set, breath short, a wince when a rock digs into his forearm.",
 "from the first frame he is already crawling toward us, flat on his belly, military style: left elbow forward, right knee drags up, right elbow forward, left knee drags up, four slow heavy pulls. His back scrapes along under the floor joists. Small stones roll away under his forearms and dust rises into the beam of his headlamp. At four seconds he stops, lowers his forehead almost to the dirt, blows out one breath that lifts a puff of dust, looks up and pulls himself on.",
 "gravel grinding under elbows, cloth dragging over dirt, his short breath, a knock of his headlamp against wood.")
hard('crawlwork', '1cc7ec2d-d072-425a-9995-c2ded9224bb7', 5,
 "a plumber lies on his back in the dirt of a crawl space, his face a hand's length from the floor above, and fastens a new water line to a joist.",
 "Low beside his shoulder, almost still, easing a hand's width closer to his face, which stays in the upper half of the picture.",
 "Arms tired from being held up. He blinks dust out of his eyes and keeps going.",
 "both hands are already up at the joist. He pushes the plastic clip over the blue line with his thumb until it clicks flat against the wood. Dust trickles down onto his face, he squeezes his eyes shut, turns his head aside and blows it off his lips. He opens his eyes, gives the line one short tug to test it, and it holds. The line, the clips and the joist do not change.",
 "one click of plastic, grit falling, his breath close to the microphone, a footstep creaking on the floor above.")
hard('attic', 'a783aaf8-bc85-4512-84ec-a7b184c2aea0', 6,
 "a plumber crawls on hands and knees through a low, brutally hot attic in the middle of summer, past deep loose insulation.",
 "It backs away slowly ahead of him at his eye level. His face stays in the upper half of the picture.",
 "The heat is the enemy. Mouth open, slow blinks, sweat running into his eyes.",
 "from the first frame he is already crawling toward us along the narrow board, one hand, one knee, the next hand, the next knee, slow and careful to stay on the board. His forearm sweeps through the loose insulation and tufts float up into the sunbeams and stick to his wet skin. He ducks his head under a truss. At four seconds he stops, sweat drips from his nose and chin, he blinks hard, breathes out through his mouth and crawls on.",
 "knees knocking on plywood, soft rustle of insulation, heavy open-mouthed breath, wood ticking in the heat.")
hard('atticwork', 'acdaeb96-9041-4d31-a7cd-ff55928e0a71', 5,
 "a plumber kneels soaked in sweat in a summer attic beside the new water lines he has just run.",
 "Close, at his eye level, breathing, easing slowly closer. His face stays in the upper half of the picture.",
 "Worn out, but he checks his work anyway.",
 "one gloved hand rests on the two water lines on the truss. He drags his other forearm slowly across his forehead and leaves a smear of dust and insulation on it. Sweat drips from his chin. He runs his gloved hand along the red line, looks along it into the dark of the attic, takes one deep breath and nods once to himself. The lines and clips do not move.",
 "his heavy breath, a drop of sweat landing on plywood, insulation rustling, wood ticking in the heat.")
hard('out', 'f65b6d7a-3166-4ce1-a8d9-d015e1bed70a', 4,
 "a plumber sits in the sun beside the crawl space opening he has just climbed out of, covered in dirt from head to foot.",
 "At his eye level, three steps away, almost still, easing slowly closer. His face stays in the upper half of the picture.",
 "Exhausted and quietly satisfied. It shows in the long breath and the dropped shoulders.",
 "he sits against the wall, chest rising and falling. He slaps his gloves once against his thigh and a big cloud of pale dust rises into the sunlight. He squints, lets his head sink back against the wall, closes his eyes and breathes out slowly.",
 "one slap of gloves, birds, a light wind, one long breath out.")

# ---- "Wrong headphones" (agency's idea): references are only him, the customer and the empty garage.
CUST, GARAGE = 'f8485521-83d7-4eaf-96fb-2a38f36f5ebe', '0de73b7b-a22c-4f8d-937f-030f9f7f8e12'
WOMAN = ("The woman is the woman in @Image2, the homeowner. Take her face exactly: wide-set round pale green eyes, the small mole above the left corner of her mouth, the gap between her front teeth, her straight silver-blonde hair, and her clothes: butter-yellow knitted cardigan, white blouse, blue jeans, white canvas sneakers. Leave behind the studio, its light, the poses and the three-panel layout.")
ROOM = ("The place is the garage of @Image3: gray concrete floor with cracks, white scuffed walls, the white door into the house standing open at the back, shelf and bicycle on the left, workbench on the right, one bulb, and soft warm daylight coming in low from the open garage door. The water heater is the one of @Image3: one brand-new full-size gray tank, chest-high to him and heavy, strapped upright to the red two-wheel dolly. There is only one heater, and it stays strapped and whole.")
PHONES = "Each of them wears exactly one small glossy white wireless earbud, the common kind with a short white stem that hangs down from the ear: his sits in his right ear, hers in her left ear. The two earbuds are identical, thumb-sized, with no cable and no logo. There are exactly two earbuds in the whole scene. Nobody wears over-ear headphones, nothing goes over the top of a head, and there is no charging case."
def duo(key, sec, form, opening, cam, eyes, act, shots, sound):
    P[key] = (sec, True, f"""{form} from a dry, quiet American comedy about a plumber who works alone: {opening}

Every attached image is a reference only. None is a first frame or a last frame.

{NOTEXT}

{LOOK}

Light: only what is really there: low warm daylight from the open garage door on one side and a weak warm bulb above. People are filmed from the darker side, so the near cheek is in gentle readable shade and the far cheek, the nose and the brow catch the daylight. Eyes can always be read.

Colour: gray concrete, white walls, his black shirt, her soft yellow cardigan, warm natural skin.

Lens and camera: {cam}

Eyes: {eyes}

Acting: small, real, played completely straight. {act}

{MAN}

{WOMAN}

{PHONES}

{ROOM}

{shots}

Rules. Only live sound, as a microphone in the garage records it, without music: {sound} Nobody speaks and nobody's lips form words. No music and no voice is heard from the earbuds. Only these two people. Their faces, clothes and sizes stay the same throughout, he is a head taller than she is. The dolly, the tank and the earbuds are solid and have real weight, nothing passes through anything else. {END} Nobody looks into the lens.""")
    TRIO[key] = [SHEET, CUST, GARAGE]
TRIO = {}

duo('hp-bump', 13, "A 13-second sequence of four shots with hard cuts,",
 "in a home garage a plumber wheels in a new water heater with an earbud in his ear, the homeowner wanders out of the house with one in hers, they bump into each other and both earbuds fall on the floor.",
 "a normal lens, handheld by a calm operator, breathing, each shot drifting a little.",
 "on what they are doing, then on the floor.",
 "Both are lost in what they are listening to. The bump is light and harmless, two polite people who did not see each other. A small startled blink, a sheepish half smile, and both bend down at once.",
 """Shot 1, 0-4 s. Wide, from inside the garage beside the workbench. He comes in from the bright open garage door with the white earbud in his ear, leaning into the red dolly, pushing the tall gray tank tipped back on its two wheels, slow and heavy, his head nodding slightly to a beat. In the middle of the floor he sets it upright and lets go of the handles.
Shot 2, 4-7 s. Medium, heads and shoulders, he on the left in profile facing right with his right ear and the white earbud toward us, she coming from the house door on the right, in profile facing left with her left ear and the white earbud toward us, both with eyes down, far away in their thoughts. Their shoulders bump softly. Both flinch, and the one small white earbud pops out of his ear and the one out of hers; both drop out of the bottom of the picture. Their ears are now empty. They look down.
Shot 3, 7-10 s. Very low and very close, the lens on the concrete floor. Two identical small white earbuds land a hand's width apart with two tiny clicks, bounce, roll half a turn and lie still, large and sharp in the foreground, bright white on the gray concrete. Behind them, soft, his black work boots and her white sneakers.
Shot 4, 10-13 s. Same low place. Two hands reach down into the picture and cross: her small hand from a yellow knitted cuff pinches one earbud between finger and thumb, his big bare hand pinches the other one. Both lift up and out of the picture at the same time. The floor is empty.""",
 "small hard wheels rolling on concrete, his boots, her soft sneakers, the soft bump, two tiny plastic clicks, cloth rustling.")

duo('hp-him', 12, "A single continuous shot of 12 seconds with no cuts, one unbroken take,",
 "in a home garage a plumber puts in a small white earbud he has just picked up from the floor, and slowly understands that it is not his.",
 "a normal lens close to him, his head and shoulders large in the picture, his face in the upper half, the gray water heater on its red dolly soft behind him. It creeps slowly closer until his face fills the picture.",
 "first on nothing, then to the right edge of the picture, where the homeowner stands just outside the frame. He never looks anywhere else after that.",
 "What causes it: a calm voice in the earbud is explaining something terrible, one step at a time. How he hides it: he stays perfectly polite and does not move. The crack: one swallow.",
 """The take. 0-2 s: he stands in the garage turned a little to the right, his right ear toward us, and presses the small white earbud into that ear with finger and thumb, then lowers the hand, relaxed, ready to go back to work. 2-4 s: he listens, his head stops nodding, his brows pull together, he is puzzled. 4-7 s: he goes completely still. Only his eyes slide slowly to the right edge of the picture and stay there. 7-10 s: his eyes widen a little. He swallows, and we see it in his throat. 10-12 s: he keeps looking at her, tries a small, very polite smile that does not reach his eyes, and holds it. Only he is in the picture; she is never seen in this shot.""",
 "the hum of a far-off fridge, a bird outside, his swallow.")

duo('hp-her', 7, "A single continuous shot of 7 seconds with no cuts, one unbroken take,",
 "in a home garage a sweet older homeowner puts in a small white earbud she has just picked up from the floor, hears cheerful pop music she did not expect, and likes it.",
 "a normal lens close to her, her head and shoulders large in the picture, her face in the upper half, the open white door into the house soft behind her. It creeps slowly closer.",
 "first down, then to the left edge of the picture, where the plumber stands just outside the frame, slightly above her.",
 "What causes it: a loud happy pop song where she expected a calm voice. She hides nothing: surprise, then quiet delight, then a sweet, slightly too long, unblinking look at him.",
 """The take. 0-2 s: turned a little to the left with her left ear toward us, she tucks her hair behind that ear, presses the small white earbud into it with finger and thumb and lowers the hand. 2-3 s: her brows jump up and her eyes go round. 3-5 s: her head starts to bob to a quick bright beat, tiny and prim, and a little smile shows the gap in her teeth. 5-7 s: still bobbing, she turns her eyes to the left edge of the picture and looks up at him, and the bobbing slows and stops, the smile stays, she does not blink. Only she is in the picture; he is never seen in this shot.""",
 "a rub of knitted wool, a bird outside, a far-off fridge.")

duo('hp-look', 6, "A single continuous shot of 6 seconds with no cuts, one unbroken take,",
 "in a home garage a plumber and a sweet older homeowner, each with the other's small white earbud in the ear nearest us, stand face to face and look at each other for far too long.",
 "a normal lens at chest height, almost still, the two of them in profile from the waist up, he on the left facing right, she on the right facing left, the gray water heater on its red dolly between and behind them, the open house door far back. Their heads are in the upper half of the picture.",
 "his on her, hers on him, the whole time.",
 "He is frozen and polite. She is calm and sweet. The longer it lasts the worse it gets.",
 """The take. 0-2 s: both stand completely still the white earbud and its short stem clearly visible in the near ear of each, an arm's length apart, looking at each other. 2-4 s: she tilts her head a few degrees to one side and smiles sweetly. 4-6 s: without taking his eyes off her, he slowly lifts one hand, closes it around the handle of the red dolly beside him, and takes one very small step backward. She does not move.""",
 "silence, a far-off fridge, the small creak of one rubber wheel.")

want = sys.argv[1:] or list(P)
req = []
for i, k in enumerate(P):
    d, man, t = P[k]
    (H / f'{k}.txt').write_text(t + '\n')
    if k in want:
        q = {"model": "muse_video_2_0", "duration": d, "aspect_ratio": "9:16", "prompt": t}
        refs = ([SHEET] if man else []) + ([PLATE[k]] if k in PLATE else [])
        refs = TRIO.get(k, refs)
        if refs: q["medias"] = [{"value": r, "role": "image_references"} for r in refs]
        req.append({"index": i, "params": q})
(H / 'requests.json').write_text(json.dumps({"requests": req}))
print({k: len(v[2]) for k, v in P.items()}, sum(r['params']['duration'] for r in req), 'credits')
