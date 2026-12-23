# Motion

Contents: 1 what the engine does, 2 order of movement, 3 timing chart, 4 weight, 5 follow-through, 6 blinks and breath, 7 small actions, 8 walking, 9 camera, 10 cutaways, 11 checks.

## 1. What the engine already does

- **Springs:** heads ease out, pass the mark slightly and settle.
- **Anticipation:** before a big turn or nod, a small move the other way.
- **Eye blinks on big looks,** plus irregular natural blinks.
- **Breath:** slow at rest, a clear breath *in* before each line, spent while speaking.
- **Speech energy:** head and brows follow loudness, not every syllable.
- **Drift:** three slow waves per person, so nobody is perfectly still.
- **`lag`:** loose things arrive after the head and swing.

You supply good poses and time. Don't animate on top of this by hand unless a beat needs it.

## 2. Order of movement

A reaction travels through the body:

```
eyes 0 -> lids +2 -> brows +3 -> head +4 to 6 -> shoulders/breath +8 -> hands +12 or never      (frames at 24 fps)
```

Someone hiding a feeling moves only the first two. Someone lying looks away *after* answering.

## 3. Timing chart (24 fps)

| Action | Frames | Notes |
|---|---|---|
| Eye dart | 2-3 | No easing |
| Blink | 5 | Close 2, open 3 |
| Slow, sad blink | 10-14 | Close 5, hold 2, open 6 |
| Brow change | 5-8 | |
| Head turn, light person | 10-14 | |
| Head turn, giant | 18-26 | |
| Nod | 12-16 | Down faster than up |
| Reach for a mug | 20-28 | Arc, slow at both ends |
| Swallow | 8 | Once, in a long silence |
| Read a line of notes | 30-40 | |
| Look away and come back | 40-60 | Come back slower |

## 4. Weight

Set per character in `cast`:

| | `hz` | `damp` | `tau` | `breath` |
|---|---|---|---|---|
| Child, bird | 2.4 | .60 | .09 | .40 |
| Noura | 1.5 | .72 | .14 | .25 |
| Old man | 1.2 | .85 | .17 | .22 |
| Bigfoot | 1.1 | .66 | .17 | .17 |

`hz` is quickness. `damp` below .7 overshoots; above .9 stops dead. Heavy things start late, move slowly and take longest to stop.

## 5. Follow-through

`f.sway(c, name, shot, fn, t, amp, lag, anchor, hold, reach)` turns a still layer into fur or cloth. Everything within `hold` of the anchor stays fixed, so faces never melt.

| Thing | `amp` | `lag` | `hold` |
|---|---|---|---|
| Bigfoot's head fur | 1.5 | `p['lag']` | 112 |
| Bigfoot's body | 1.3 | `p['lag']*.4` | 60 |
| Beard | .9 | `p['lag']*.6` | 100 |
| Hijab indoors | .35 | `p['lag']*.35` | 85 |
| Hijab outdoors | .8-1.6 | `p['lag']` | 85 |

Indoors with no wind, idle movement is almost invisible. If you can see it at a glance, halve `amp`.

## 6. Blinks and breath

- Blink on a cut, on a thought changing, or at the end of a sentence. Never in the middle of a strong word.
- No blink means tension. Mark the beat `still`.
- Two quick blinks: fighting tears.
- A held breath before a hard line, then a visible release after it.

## 7. Small actions worth more than gestures

Thumb rubbing a mug. Straightening paper that's already straight. A foot pulled back under the chair. Looking at the lamp to stop tears. Opening the mouth and choosing not to. Use one per scene and let it finish.

Move things in arcs, not straight lines. Never move two parts with the same start, speed and end: offset by 2-4 frames.

## 8. Walking

- Steps per second: ordinary 1.8, thoughtful 1.4, Bigfoot 1.1, small careful steps on a slope 1.5 with short stride.
- Four poses: contact, down (lowest, just after contact), passing, up (highest).
- Body dips after each step. Arms swing opposite and late.
- Feet never slide: distance per frame must match stride.
- Tiny distant figures: bob and sway only, no detail.

## 9. Camera

- Default is a slow push that eases in. .004-.008 for conversation, up to .020 for the line that matters.
- Change direction once: push for closeness, then pull back (`push=-.006`) when someone is left alone.
- `pan=(px, py)` in set units per second, 4-12, for forests and paper.
- Rack focus: draw the layer sharp, then again with `blur` and `alpha` running 0 to 1 over 14 frames. Once per film.
- No shake, whip or zoom for comedy. The camera doesn't know it's funny.

## 10. Cutaways

Ink arrives in reading order: ground line, main object, label, red mark. Each part eases out over 8-12 frames with 3-5 frames between starts. Stamps land in 4 frames, overshoot 3%, and hold. Hold the finished drawing for at least 1.2 s.

## 11. Checks

- Watch at double speed: are the poses clear?
- Watch without sound: can you tell who is uncomfortable?
- Pause anywhere in a hold: is it still a good drawing?
- Look at the feet, the neck and where sleeves meet hands. Sliding shows there first.
