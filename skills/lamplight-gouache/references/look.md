# The look

## Palette

Every material is a ramp of five or six colours, dark to light. Darks lean plum or navy, never neutral black; lights lean amber or cream, never pure white.

| Material | Ramp |
|---|---|
| Rust fur | `#1a1220 #32202a #5a3224 #8a4e2b #c47c3f #f6bd72` |
| Noura's skin | `#4a2720 #8a5038 #c07d55 #e0a377 #f6c79a` |
| Plum hijab | `#24101f #45193a #6e2a58 #99437a #c96f9d` |
| Midnight abaya | `#0c0a12 #15121d #211c2b #342c3d #57474f` |
| Log wood | `#120e16 #241a20 #43291f #77482a #b87a42` |
| Old paper | `#9c8256 #cdb587 #e9d6ab #fbeecb` |
| Ink / red accent / gold | `#241a20` / `#b5382f` / `#d9a441` |
| Night outside | `#1d3b4c #37606a #54807f`, mist `#9cc3bd` |

**Location moods**

- **Hut, night:** amber inside, teal outside. Lamp glow `#ffb860` to `#c8641f`.
- **Forest, dawn:** sky `#7fb0b4 #cfd9bf #f7dfa6`, trees from `#a9bfae` (far) to `#12282d` (near). Opening, uncertain.
- **Forest, dusk:** sky `#1b2350 #5b3a6b #e0714f`, trees from `#8a5a78` to `#0e0c1f`. Ending, tender.
- **New location:** pick one light colour, one opposite shadow colour, and five steps between far and near.

One saturated character colour per person (plum, rust, mustard), so the audience reads the wide shot instantly.

## Brushes

`gouache(c, P, cols, seed, n, ln, w, ang, light, al)`

| Surface | n | length | width | alpha |
|---|---|---|---|---|
| Face | 420-520 | 34 | 8 | .15 |
| Garment | 700-1300 | 70-110 | 11-16 | .15 |
| Log or plank | 400-900 | 230-260 | 8-13 | .22 |
| Paper background | 1500 | 320 | 60 | .10 |

Turn `ang` to follow the material: along the grain, down the cloth, around the cheek.

`fur(c, P, flow, light, cols, n, ln, w, seed)`: body 15000 hairs, head 8000, limb 4000, beard 1500. Hair 20-55 long, 2-5 wide. `flow(x,y)` returns the growth angle: down on the body, radiating from the crown on the head. `edge=.35` adds the broken silhouette. Put a dark `fill` underneath so gaps read as shadow.

The light function returns 0 to 1 for a point. Use a rounded form lit from the lamp (`ball` in `bigfoot.py`, `lit` in `keeper.py`). Side facing the lamp about .8, far side about .15.

This baked-in light is only a gentle guide for the strokes. Real volume and shadow come from `part` afterwards (see `shading.md`).

Finish order for a character: gouache or fur, folds (dark line plus a light line beside it), then `part` with its cast shadow, then the live face.

## Lenses

| Shot | Zoom | Blur | Job |
|---|---|---|---|
| W wide | 1.0 | 0 | Where we are; the silence nobody fills |
| M medium | 1.4-1.7 | 4 | Hands, papers, props |
| C close | 2.0-2.4 | 7 | Default for dialogue |
| CP push | 2.4-2.7 | 9 | The line that matters |
| X tight | 3.0-3.7 | 12-13 | Once or twice per film |

Push-in `push` is .004 to .020 per second: felt, not seen. Add a dark blurred shoulder in the foreground of over-the-shoulder close-ups. Place faces off centre, looking into space.

## Cutaways

Paper background, thin header with a place on the left and a year on the right, ink drawing that builds in 1 to 3 seconds, one red mark or stamp. Three to six seconds long. The drawing stays serious; the joke is one small label ("Seating: none"). Animate by revealing, stamping or walking, never by wobbling.

## Type

Special Elite for labels and tabs, Anton for stamps and titles. Scene titles drop in as a manila folder tab, hold about 2.8 seconds, and leave. End card: black, one gold symbol, name, one dry line.
