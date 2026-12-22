# Prompts that worked

## Contents
1. Stills
2. "After" stills
3. Depth maps
4. AI video
5. Sound effects

Stills go through Higgsfield `generate_image_batch`: `model: "auto"`, `aspect_ratio: "9:16"`, `resolution: "4k"`, `use_case: "places"`. Ask for `"other"` for flat textures and `"edit"` for edits.

## 1. Stills

Write like a photographer's brief: place, materials, camera position, light, and the wear and dirt that make it real. Name the region, because houses in Las Vegas and Boston don't look alike.

> Documentary photograph, vertical. A real single-story tan stucco house in a Las Vegas Nevada suburb at midday in July, seen straight on from the middle of the street at eye level. Large plain stucco wall section centered in frame between the garage and a window, concrete S-tile roof, desert landscaping with gravel, a few agave and a palo verde, sun-bleached asphalt street and concrete curb in the foreground, bare brown desert mountains far behind, hard overhead sun, short shadows, cloudless pale blue sky filling the upper half. Natural color, 35mm lens, deep focus, slight sensor grain, realistic wear and dust. No people, no cars, no text, no signs, no numbers.

What made these work:
- Say what must be in frame and where ("the drain pan front edge is clearly visible in the lower middle").
- Leave plain space at the top for the title and around three quarters down for captions.
- For a cutaway: "clean vertical cutaway, like a sawn museum cross-section", then list the layers from top to bottom.
- For flat textures: "flat orthographic photograph, perfectly even shadowless lighting, camera perpendicular, no vignette".
- Finish with "No people, no logos, no text."

## 2. "After" stills

Edit the finished "before" still (`use_case: "edit"`, the still in `medias` with role `image_references`):

> Edit this exact photograph, keeping camera, framing and every object identical and pixel aligned. Change only this: the metal drain pan under the air handler is completely full of water, brimming at its front edge with reflections, water has run over the front edge, the wooden joists directly below it are dark and wet, and the drywall panel visible in the gap below has a large dark brown water stain with a shallow glistening puddle. Photorealistic. No text.

Flip between the two. If objects moved, redo the edit; a moved object looks like a ghost during the change.

## 3. Depth maps

Optional; they give the guide and any C++ scenes real parallax. Edit the "before" still at 2k:

> Convert this exact image to a smooth grayscale z-depth map, pixel aligned with identical framing. Nearest surfaces white, farthest black. Each object is one smooth flat gray by distance only. Absolutely no lighting, no shadows, no texture, no text.

Skip this for AI-only scenes unless the camera move matters. It saves credits.

## 4. AI video

`bt.py guide` writes the frame of the prompt. The `action` lines carry the quality.

Weak: "The AC leaks."

Strong: "Attic. The drain pan under a metal air handler is full, water spills over its edge and drips onto the ceiling drywall below, leaving a brown stain."

- Name the source, the path and the result of the movement.
- One main event per shot; most shots are only 2 to 5 seconds.
- Say what must not change if a model drifted before: "The opening between the joists stays open."
- The model copies the guide's effects. A glow or scan line in the guide shows up in the clip.

## 5. Sound effects

Describe the source, surface, distance and mood, and say what to leave out:

- "Heavy monsoon rain hammering on concrete roof tiles, water gushing, one distant low thunder rumble" (5 s)
- "Hot desert suburb at noon, steady cicadas buzzing, light dry breeze, no traffic, no voices" (7 s)
- "Soft quick cinematic air whoosh transition, clean" (1 s)
