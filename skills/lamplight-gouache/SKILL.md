---
name: lamplight-gouache
description: Make 2D animated films in the Lamplight Gouache style, a painterly storybook look with dry-brush gouache, hair-by-hair fur, one warm lamp against a cold rainy dark, glowing layered forests, ink-on-paper cutaways, and quiet deadpan acting with lip-sync. Use whenever the user asks for "Lamplight Gouache", "the Bigfoot style", "the Noura animation style", "same style as last time", a Noura on Us episode or Short in 2D, or any 2D animated interview, mockumentary, storybook or dialogue scene that should look painted, warm and professional rather than flat vector or cartoonish. Covers the look, new characters and sets, shot lists, acting, lip-sync from voice recordings, sound, captions and rendering to MP4, all in code with no paid tools. Not for 3D, live action, or editing an existing video file.
---

# Lamplight Gouache

A painted storybook that behaves like a serious documentary. Everything looks brushed by hand and lit by one warm lamp. Nobody mugs. The comedy or sadness lives in stillness, eyes and what the listener does.

Look at `assets/style-target.jpg` before drawing anything. That is the standard to match.

## The style in ten rules

1. **One warm light, cold everywhere else.** Lamp amber on skin, wood and fur; teal, plum or blue-green beyond the window. Contrast of temperature gives the picture its glow, so don't add a second warm source.
2. **Paint, never flat fill.** Large shapes are a clipped outline filled with hundreds of dry strokes (`gouache`) whose brightness follows the light.
3. **Fur, hair and beards are individual strokes** (`fur`), drawn bottom to top, with a soft uneven silhouette. This is the signature.
4. **Volume and shadow on everything.** Each object goes through `part`: warm toward the lamp, plum away from it, a cast shadow on its neighbour, a contact shadow where it touches ground. No black outlines.
5. **Soft curves only.** Every outline goes through `smooth`; every line swells and thins through `taper`.
6. **Depth in layers.** Far things are paler, cooler, blurrier and move less. Close-ups blur the room behind (`dof`).
7. **Faces are restrained.** Heavy lids, small mouths, worried inner brows. Emotion is one brow and a look, not a big shape.
8. **Movement has weight and order.** Eyes first, then lids, then head, then cloth. Heads settle, fur arrives late, people breathe in before they speak. Nothing bounces for fun.
9. **Cutaways are a different material:** ink and gouache on paper, typewriter labels, one red accent, one dry joke.
10. **Finish every frame the same way:** bloom, vignette, colour grade, fine grain. The engine does this.

## Which guide to read

| Doing | Read |
|---|---|
| Anything, first time | `references/look.md` |
| Lighting, volume, shadows | `references/shading.md` |
| Palettes, mood, colour script | `references/colour.md` |
| Faces, hands, hair, cloth | `references/features.md` |
| Sets, props, weather, composition | `references/scenes.md` |
| Movement, weight, camera | `references/motion.md` |
| Building new characters and sets in code | `references/drawing.md` |
| Directing and cutting | `references/acting.md` |
| Voices, lip-sync, mix | `references/voice-and-sound.md` |

For a whole film read all of them. `assets/shading-before-after.jpg` shows what the lighting pass adds.

## What is in the box

| Path | Use |
|---|---|
| `scripts/art.py` | Brushes: `gouache`, `fur`, `taper`, `smooth`, `rad`, `lin`, `ramp` |
| `scripts/light.py` | `LOOKS`, `part` (volume and cast shadow), `silhouette`, `contact`, `occlude`, `hue_ramp`, grade, bloom |
| `scripts/engine.py` | `Film`: timing, acting curves with springs and breath, cameras, `layer`, `sway`, finishing |
| `scripts/render.py` | `info`, `stills`, `video` (parallel, resumable) |
| `scripts/lips.py` | Voice recordings into lines and mouth shapes |
| `scripts/sound.py` | `Mix`: voices, room, rain, foley, music, -14 LUFS, subtitles |
| `library/` | Ready to use: `noura`, `bigfoot`, `keeper` (example new character), `room` (log hut), `world` (forests, paper kit), `inserts` (13 cutaways), `features` (eyes, nose, cheeks), `air` (beam, dust, steam), `poses`. Use the `lit_...` functions in films; the plain ones are unlit paint |
| `library/example_shotlist.py` | A complete seven-minute film, directed beat by beat (no dialogue included). Older tuple format: read it for acting, not to run |
| `starter/film.py`, `starter/mix.py` | A working short film. Start from this |

## Workflow

**1. Set up.** Needs Python with `pycairo numpy opencv-python-headless scipy soundfile`, and ffmpeg. Copy `assets/*.ttf` to `~/.fonts` and run `fc-cache -f`. Copy `starter/` into the project and set `LG_SKILL` to this skill's folder. Work on copies; never edit an approved film in place.

**2. Lock the words.** Get an approved script. Perform it as written. List each line as `(id, who, text)`.

**3. Direct the shot list.** Use `H` for silences, `L` for lines, `T` for scene titles. Write the pose of the *listener* as well as the speaker. Read `references/acting.md` first: this step decides whether the film is any good.

**4. Preview with stand-in timing.** With no recordings the engine estimates timing, so look and pacing can be judged immediately:
```
python3 $LG_SKILL/scripts/render.py film.py info
python3 $LG_SKILL/scripts/render.py film.py stills look.jpg
```
Open the picture and check it against the ten rules. Redraw anything stiff, flat or angular before going further.

**5. New characters and sets.** Follow `references/drawing.md`. Preview each alone, large, before putting it in a scene.

**6. Voices.** Use the user's recordings or an approved voice tool; state any cost and wait for a yes. Then:
```
python3 $LG_SKILL/scripts/lips.py film.py --out vo N1=noura.wav:n1,n2,n3 G1=guest.wav:g1,g2
```
Timing now follows the real performance. Every line should be reported once. Re-run `info`, since the length will have changed. See `references/voice-and-sound.md`.

**7. Mix.** Edit `mix.py`, then run it. Rain or room tone runs under every silence.

**8. Render once.** Check stills of every shot plus any frame with tears, hands or text. Then:
```
python3 $LG_SKILL/scripts/render.py film.py video out.mp4 --audio mix.wav --keep segs
```
About 0.3 s per 1080p frame per core. A seven-minute film takes roughly 25 minutes on two cores, so run long renders in the background. `--keep` lets a stopped render resume, but delete `segs` after changing art, acting or timing, because finished takes are reused.

**9. Check the file, then deliver.** Pull a frame every 10 to 15 seconds and look at them. Confirm duration, loudness (-14 LUFS, peak at or below -1 dB) and that every line appears once. If you can't hear audio, say so and name the moments a person should listen to. Send the MP4 and the SRT.

## Formats

- **Widescreen:** 1920x1080, 24 fps. Keep 24; it suits the painted look.
- **Shorts and Reels:** `Film(..., size=(1080,1920))`. Re-aim the cameras instead of cropping: one head per shot, eyes in the upper third, the bottom 20% clear for app buttons. Extend cutaways and forests, which are drawn for 16:9.

## Common failures

| Symptom | Cause and fix |
|---|---|
| Looks like flat vector art | Missing light function or too few strokes. Pass `light=` and raise `n` |
| Looks like cut-out stickers | Missing cast, inset or contact shadows. Work through section 4 of `shading.md` |
| Looks plastic or like buttons | `r` too small or `amt` too high |
| Highlights go yellow or white | Lower `keycol`, raise key height |
| Looks cartoonish | Eyes too wide, mouths too open, brows too high. Halve the pose values |
| Characters feel frozen | Pose never changes across beats, or breath and head movement left out |
| Fur or cloth looks like jelly | `amp` too high or `hold` too small |
| Characters twitch | `tau` too low, or a new pose on every line. Change less, hold longer |
| Head slides off the neck | Rotate about the neck, not the head centre |
| Straight lids or stick limbs | Too few points; use 4 or more and let `smooth` curve them |
| Slow frames | Something still is being redrawn. Move it into `f.layer` |
| Layer shows an old drawing | Two things share a layer name. Names must be unique per camera |

## Boundaries

- Invent characters or use the user's own. Don't draw known characters, brands or real people.
- With Noura, her hijab, faith, origin and accent are never the joke. She is deadpan: she doesn't laugh, wink or react to the comedy.
- Prepare files for upload; don't publish. Remind the user about the platform's AI-use disclosure.
