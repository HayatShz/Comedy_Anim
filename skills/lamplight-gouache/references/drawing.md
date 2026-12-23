# Drawing new characters, sets and cutaways

Coordinates are set units: the wide shot is 1920x1080 with the lamp near (940,160). Draw characters where they sit in the wide; the cameras do the rest.

## A new character

Read `library/keeper.py` first. It is a complete person in about fifty lines.

1. **Silhouette.** Name them with one shape: round, tall, square, drooping. It must read at 200 pixels.
2. **Outline points.** 8 to 14 per part, clockwise, gently uneven. Symmetry looks machine-made.
3. **Split into still and live.** Still: body, arms, head, hat, hair. Live: eyes, lids, brows, nose, mouth, and anything lying over the mouth.
4. **Paint** with a ramp and a light function. Head, then face, then hair fringing over the face edge so the skin isn't a sticker.
5. **Face.**
   - Human: call `noura.live(c, p, pal, hair, mole, lips)` with your own skin ramp. Translate, scale or mirror it. If you mirror it, flip `look` and `turn` (see `keeper.live`).
   - Creature: copy `bigfoot.live`. Big soft eyes, heavy brow, small nose detail, wide mouth. Scale eye positions first, then size.
6. **Hands.** `noura.hand` (poses: rest, point, open, pen) or `bigfoot.hand`. Folded or holding something is easier to believe than free in the air.
7. **Light it.** Wrap every painted piece in `part` and write `lit_body`, `lit_arms`, `lit_head` as in the library. Settings are in `shading.md`; eyes and features in `features.md`.
8. **Preview large** with three poses: neutral, worried, speaking. Fix the eyes before anything else.

If you mirror a character, check that eye catchlights and the nose shadow still agree with the lamp.

## Attaching parts

Move the head by rotating about the neck, then offset by turn, nod, breath and drift (`head_move` in the starter). Arms breathe with the chest. A strap, bag or sleeve must be drawn on the same layer as the body part it hangs from, or it will slide through it.

## A new set

Order: far wall, window view, moving weather clipped to the window, frame and clutter, floor, furniture, people, foreground prop. Put far layers at camera depth .45, hanging things at .7, people at 1.

Include three or four props that tell the joke silently (a chair far too small, a map, antlers over the door). Leave quiet dark space around the faces.

## A forest or exterior

Five depth layers from `world.forest_layer`, mist between the first three, light shafts behind the middle. Put a tiny figure in it. Pan each layer at a different speed. Leave a bright gap where the figure walks.

## A cutaway

Shot functions are `fn(film, c, t, take)`; start from `sea` in the starter. Library inserts are `fn(ctx, seconds_in, length)`, so wrap them: `DRAW["hill"] = lambda f,c,t,k: I.hill(c, t-k["a"], k["b"]-k["a"])`. They fill the frame at 1920x1080. Paint the paper once with `f.still`, then animate only the ink.

## Performance

Anything that doesn't change goes in `f.layer(c, name, shot, fn, blur)`. `fn` receives a context already in set units. Fur costs seconds to paint and nothing to reuse. Don't call `fur` per frame except for a handful of strokes.
