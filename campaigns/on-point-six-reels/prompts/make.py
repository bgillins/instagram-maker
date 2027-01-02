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

want = sys.argv[1:] or list(P)
req = []
for i, k in enumerate(P):
    d, man, t = P[k]
    (H / f'{k}.txt').write_text(t + '\n')
    if k in want:
        q = {"model": "muse_video_2_0", "duration": d, "aspect_ratio": "9:16", "prompt": t}
        if man: q["medias"] = [{"value": SHEET, "role": "image_references"}]
        req.append({"index": i, "params": q})
(H / 'requests.json').write_text(json.dumps({"requests": req}))
print({k: len(v[2]) for k, v in P.items()}, sum(r['params']['duration'] for r in req), 'credits')
