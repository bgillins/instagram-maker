# Ask for Discount (Expert Stone Repair)

11.5 s reel, 9:16. Format copied from Inspiration Board #003 (instagram.com/reel/DeaUqwfosqe).

- Cut: Robert's window rolls down > house pan > Robert looks > house pan > "What?" > house pan > end card.
- Overlay: "POV: You visit a client's house who asked for a discount"
- Robert clip: AI (Muse Video 2, take 2, trimmed before the camera angle changes).
- Build: `python3 campaigns/ask-for-discount/build.py`

## Before posting

- [ ] Permission from the owner of reel #003: the three house pans are their footage.
- [ ] Rights to the song (taken from reel #003), or pick the same song in the Instagram app when posting.
- [ ] Robert Falzone's OK on the joke and his AI likeness.

`assets/clips/house-pans.mp4`, `assets/clips/original-track.m4a` and `out/robert-discount.mp4` contain that third-party footage and music, and this repo is public, so they are gitignored.

## Muse prompt (Robert at the truck window)

Model `muse_video_2_0`, 8 s, 9:16, 2 takes. References attached: image_references `596eced0-0268-47f9-86e2-8c956321f3e4`.

```
An 8-second sequence of three shots with hard cuts, from a dry 2020s American comedy film about working tradesmen: a stone worker sits behind the wheel of his parked gray electric pickup truck on a quiet desert street, his window slides down, somebody standing at his door has just asked him for something ridiculous, and he can only say one word.

Every attached image is a reference only. None is a first frame or a last frame.

NO ON-SCREEN TEXT: no captions, no subtitles, no titles, no watermarks, no logos, no timecode, from first frame to last.

The whole look is a modern naturalistic American comedy shot on location on a large-sensor cinema camera with old lenses: honest, sun-baked, a little dusty, real and never glossy, never like an advertisement. Nothing looks staged. The joke is played completely straight.

Light: only what is really there. Low late-afternoon desert sun, warm and hard, coming from the far side of the truck through the windshield and the passenger window. Open blue sky gives a weak cool fill on the near side. A pale concrete driveway throws a little warm light up from below.

He is filmed from the shadow side: the camera stands outside the driver's door, on the dark side of his face, and the sun comes across from beyond him. The cheek nearest the lens stays in soft cool shadow, still fully readable, while the far cheek, the bridge of the nose, the rim of his glasses, the lashes and the edge of the cap brim catch the warm sun. The brim lays a soft shadow over his forehead, but his eyes stay clearly visible behind clear lenses.

The light behaves: as the window glass moves down, the reflection of bright sky and palm fronds slides down with it and drains off his face, so he goes from a ghost behind a reflection to a clear, solid man. A branch moves somewhere in the sun and the warm edge on his far cheek trembles slightly.

Colour: satin gray paint, dusty tan, pale concrete, warm gold on the edges, cool blue-gray in the shadows. Skin is natural, with pores, sun-worn texture and a faint shine, never smoothed.

Lens and camera: a fast 40mm held close to the door, then closer. Shallow focus. Shoulder-held by an operator who is standing right beside the truck, breathing, half a beat late, tilted a touch off level. Every shot starts in one place and ends in another.

Speech: one single word in the whole clip, spoken by him, in shot 2, in his own close-up, with his lips clearly moving: "What?" He says it once. Flat, quiet, disbelieving, a breath of a pause before it, the word lifting at the end like a real question. He says nothing else before or after. The person at the door is never seen and never heard.

His eyes: on the face of the person standing at his door, who is just to the right of the lens, at standing height, slightly above his own eyeline. His eyes stay on that person in every shot until the cut. Never on us.

Acting: small, real, deadpan. What causes it: he has just heard a request so cheeky he is sure he misheard it. How he hides it: he stays polite and keeps his face still, one hand resting on the wheel. The moment control slips: his eyebrows climb above the frame of his glasses and his chin pulls back into his neck. It shows in the brows, a slow blink, the chin, a small tilt of the head, the mouth left slightly open after the word. No mugging, no laughing, no big gestures, no anger.

The man is the man in @Image1: take his face, his glasses, his build, his hair and his clothes, exactly: the plain cap, the plain tan work T-shirt and the charcoal work pants. Everything else of the sheet stays behind: the gray studio backdrop, the three-panel layout, the standing pose and the flat studio light. The cap and the shirt are plain, with no logo and no lettering. He wears his seat belt across his chest. There is a trace of pale stone dust on his forearm.

The truck: a modern full-size American electric pickup, crew cab, satin medium-gray paint, a smooth slab-sided door, a large square side mirror, a thin film of road dust, clean body lines, no badges, no lettering, no stickers, no company name anywhere. It is parked and completely still and makes no engine noise. Inside: dark gray seats, a wide dashboard with one dim, blurred screen that shows no readable text, a plain steering wheel with no emblem, a rolled work towel on the dash.

The place: an ordinary quiet desert suburb street, low stucco houses in sand colours, gravel yards, one or two palms, pale mountains far away and soft. All of it far behind and blurred, no street signs.

Shot 1, 0-3 s. Medium shot from outside the driver's door, the big gray side mirror blurred and huge at the left edge of the frame. The window is fully closed. Sky and palm fronds lie across the glass and he is only a dim shape in a cap behind it, already turned toward us. Then the glass slides smoothly down into the door in one motion, the reflection drains away with it, and he is there, clear, listening. The camera drifts in from beside the mirror toward the open window. The glass is completely gone into the door by the end of the shot.

Shot 2, 3-6 s. Close-up through the open window, his face large in the frame, the soft gray edge of the window sill blurred along the bottom. He holds perfectly still for a beat. One slow blink. His chin pulls back, his eyebrows climb above his glasses, and he says "What?" The camera creeps closer as he says it and stops when he stops.

Shot 3, 6-8 s. From a little lower and further toward the front of the door, the side mirror soft at the edge of the frame, his forearm now resting on the sill of the open window. He does not speak. His mouth stays slightly open, his head tips a few degrees to one side, and he keeps looking at the person at his door, waiting for them to say it was a joke. The camera sinks slowly and settles. His eyes are still on that person at the cut.

Rules. Only live sound, as a microphone beside the truck door records it, without music: the soft electric hum of the window motor, the rubber seal wiping the glass, a light breeze in palm fronds, a dove far away, a distant car, his breath, and the one word. No narration, no voice-over, no second voice. He is the only person in the picture. The window only goes down, once, and stays down. The door, the glass and the mirror are solid and have real weight; his arm never passes through the door. He has two hands with five fingers each. Nothing anywhere carries readable words, numbers or logos. It is the present day. Nobody looks into the lens.
```

## Image prompt for the robert-cap character sheet

Model `nano_banana_2`, 16:9 4k. References attached: image_references `c5e10d86-38b4-4ba2-87d5-619ac489a5ff`. This sheet became the element `robert-cap`, used in every later video.

```
Edit this three-panel character sheet. Change only the man's clothing and add a cap. Keep everything else identical: the same man, same face, skin texture, moles, age, same hair visible at the temples and nape, same square black glasses, same build, same expression, same three poses and framing, same white dividers, same gray-brown studio backdrop, same lighting and film look.

New outfit, identical in all three panels: a stone-restoration tradesman's work clothes. Plain black cotton baseball cap with a curved brim, worn level, brim high enough that his eyes and glasses are fully visible and evenly lit. Plain sand-tan heavyweight cotton crew-neck work T-shirt, short sleeves, relaxed fit, untucked, softly creased and a little worn, with a faint trace of pale stone dust near the hem. Dark charcoal canvas work pants with reinforced knees and a side utility pocket, lightly scuffed. Worn black leather lace-up work boots. Bare forearms with natural skin, no tattoos. Remove the blazer, sweater, collared shirt, gray trousers and dress shoes completely; no collar showing at the neck. No logos, no lettering, no patches anywhere. Hands empty.
```
