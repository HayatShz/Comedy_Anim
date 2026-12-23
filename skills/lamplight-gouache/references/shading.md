# Light, shadow and shading

Contents: 1 the light plan, 2 volume with `part`, 3 the five zones, 4 the four kinds of shadow, 5 materials, 6 recipes, 7 checks.

## 1. The light plan

Decide this before drawing, in one sentence: *where is the lamp, what colour is it, and what colour is everything it can't reach?* Then choose a look from `light.LOOKS` or add one.

| Part of a look | Job | Rule of thumb |
|---|---|---|
| `key` (x, y, height) | The lamp | Above and between the people. Height 150-300 gives drama; 600+ gives daylight |
| `keycol` | Warm multiplier | Red strongest, blue weakest. Keep every value near or under 1 |
| `amb` | What shadows look like | Cool: blue 20-30% above red. .45 is moody, .65 is gentle |
| `rim`, `rimcol` | Cold edge from a window behind | Opposite temperature to the key |
| `bounce` | Light coming back off the floor | The floor's own colour, very weak |
| `shadow` | Colour of cast shadows | Dark plum or navy. Never black |
| `reach` | How fast the lamp fades | 700 a candle, 980 a hut, 4000 the sun |

One key only. If a face is unreadable, raise `amb`; don't add a lamp.

## 2. Volume with `part`

Painting gives colour and texture. `part` gives form. Wrap each separate object:

`part(c, fn, r, bump, amt, skin, bumps, cast, inset, fade)`

- **`r`: roundness.** Distance from the edge over which the surface keeps curving. Use about half the narrowest width: finger 6, hand 11-22, sleeve 36, head 46-62, torso 95, Bigfoot's body 170, a plank or paper 5-9. Too small looks like a bevelled button. Too large flattens it.
- **`bump`: raised paint.** Brush strokes and hairs catch the light. Skin .2, cloth .45, wool .9, fur .8, glass or china 0.
- **`amt`: strength.** People .85, props .6, background .55. Things further back get less, so attention goes to faces.
- **`skin`: glow at the shadow edge.** 1 for faces, .6-.8 for hands, 0 for everything else.
- **`bumps`: sculpting.** `(x, y, width, height, lift)`. Positive swells out, negative sinks in.

Light each object on its own. Lighting a whole character as one lump gives one balloon.

## 3. The five zones

A rounded form under one lamp reads from light to dark like this. Check all five on every main character:

1. **Light:** the paint's own colour, warmed.
2. **Hot edge:** a thin line where the form turns to the lamp. Never a wide white patch.
3. **Terminator:** where light runs out. On skin this is the most saturated place on the body: orange-red, narrow.
4. **Core shadow:** darkest band, just past the terminator. Cool.
5. **Reflected light:** slightly lighter again near the far edge, from the floor or window. Always darker than the light side.

If the far edge is darkest, zone 5 is missing and the form looks cut out.

## 4. The four kinds of shadow

| Kind | Tool | Look | Where |
|---|---|---|---|
| **Cast on a neighbour** | `cast=(length, soft, k)` | Sharp near contact, softer with distance | Chin on scarf, arm on chest, hat on brow |
| **Cast inward** | `inset=(length, soft, k)` | Falls from a border onto what is inside | Face inside a hijab or hood, wrist in a cuff |
| **Contact** | `contact(c, x, y, w)` | Small, dark, tight core in a wide faint one | Feet, chair legs, mug on table |
| **On the room** | `silhouette(...)` in a blurred layer | Big, soft, slides away from the lamp | Person on wall, person along floor |

Numbers that work (length, softness, strength):

- Head on shoulders `(26, 15, .62)`; Bigfoot's head `(40, 26, .7)`
- Arm on torso `(14, 10, .5)`
- Hand on paper `(9, 5, .6)`
- Hijab onto face `inset=(9, 8, .72)`
- Hat brim on brow `(14, 8, .65)`
- Wall shadow: offset 70 out and 34 down, scale 1.07, blur `15*zoom`, `k=.62`

Rules:

- All shadows point away from the same lamp. The tools do this; don't draw one by hand that disagrees.
- Length equals height above the surface. A hand flat on paper throws almost nothing.
- Softness grows with length. A long sharp shadow looks like a sticker.
- Two touching things always share a dark line. Add `occlude(c, points, width, k)`.
- Nothing floats: if it touches ground, it has a `contact`.

**Joins.** A sleeve is painted as its own shape, so its top would round off like a sausage. Pass `fade=(x0,y0,x1,y1)` from the shoulder to just below it to keep the join flat.

## 5. Materials

| Material | Treatment |
|---|---|
| Skin | Low bump, `skin=1`, soft inset under cloth, highlight on nose, lower lip, cheekbone only |
| Dark cloth | The lightest fold reaches mid-grey, never white. Read it by its rim and folds |
| Wool, knit | High bump, no shine |
| Fur | Light and shadow follow the big form first, hairs second. Lit side cream to rust, far side plum |
| Wood | Slight warmth, dark seams, brightest edge toward the lamp |
| China, metal | `bump=0`, one crisp highlight, a dark edge beside it |
| Paper | Almost flat, `r=5`, but a clear cast shadow |
| Glass at night | Cold view, warm frame, one faint reflection |

## 6. Recipes

**A head in a hood**
```
def lit_head(c):
    part(c, hijab, r=62, bump=.5, cast=(26,15,.62))
    part(c, face, r=46, bump=.2, skin=1, inset=(9,8,.72), bumps=FACE_BUMPS)
```

**A person in a room**, in this order:
```
wall -> rain -> window frame and floor -> wall shadow (blurred) -> beam (ADD) -> floor shadow
-> body -> arms -> head -> live face -> table -> dust
```

**Hard drama:** use `hut_low`, drop `amb` by .08, let one third of the face go dark.
**Tenderness:** raise `amb` by .08, lower grade contrast, warm the bounce.
**Fear:** key from below (`key` y greater than the face). Use once.

## 7. Checks

- Shrink the frame to 200 pixels. Can you still see where the lamp is?
- Turn it greyscale. Is the face the clearest light-against-dark in the frame?
- Is any shadow neutral grey or pure black? Tint it.
- Does everyone's bright side face the lamp, including mirrored characters?
- Is any highlight lemon yellow or white across a large area? Lower `keycol` or raise key height.
