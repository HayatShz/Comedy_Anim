# Faces, hands, hair and cloth

Contents: 1 proportions, 2 eyes, 3 brows and lids, 4 nose and mouth, 5 skin and age, 6 hands, 7 hair and fur, 8 cloth, 9 likeness between shots.

Helpers are in `library/features.py`. Pass `key=+1` when the lamp is screen right of the character, `-1` when left.

## 1. Proportions

- Eyes sit on the halfway line of the skull. Hats and hoods make people place them too high.
- One eye's width between the eyes. A little wider reads gentle; closer reads sharp.
- Three-quarter view: the far eye is 6-8% smaller and the nose crosses toward it.
- Break symmetry: one brow higher, one lid heavier, mouth a touch off centre. Perfect mirrors look dead.
- Big creature: small features low on a large head. Small features make size.

## 2. Eyes

Draw in this order, all inside the eye clip:

1. `eyeball`: never white. Shaded at the top, pinker in the inner corner, darker away from the lamp.
2. `iris(c, x, y, r, (ring, colour, glow), key)`: dark ring, colour, fine fibres, and a **glow opposite the lamp** where light has crossed the eye. This glow is what makes eyes look wet and alive.
3. Pupil: `.44` of the iris. `.36` in bright light, `.55` for affection or fear.
4. Two catchlights: the lamp (round, warm, sharp) and the window (small, cool, dim). Same clock position in both eyes. A person without catchlights looks dead, so remove them only for that.
5. `lid_shadow`: the upper lid shades the top third of the ball.
6. Lids, then `wetline` along the lower lid.

The upper lid always covers the top of the iris. If white shows above it, the person is terrified. Show white below for sadness or exhaustion.

Tears: raise `wet` for two seconds before any tear falls. One tear, one eye.

## 3. Brows and lids

| Feeling | Inner brow | Outer brow | Lid | Lower lid |
|---|---|---|---|---|
| Worry | up | level | open | slack |
| Pity | up, soft | down | half | slack |
| Doubt | one up | level | half | tight |
| Holding it in | up slightly | down | lowering | tight |
| Tired | level | down | .45-.55 | bagged |

Brows are hair: a tapered body plus short strokes that follow the direction of growth.

## 4. Nose and mouth

- A nose is a shadow, not an outline: `nose_shadow` down the side away from the lamp, a soft highlight on the ball, small dark nostrils, a small cast shadow above the lip.
- Upper lip dark, lower lip light, shadow beneath the lower lip. That shadow places the mouth in space.
- The corners carry the feeling. Move them 2 pixels, not 10.
- Speech: upper teeth show on open vowels, lower teeth almost never. Round sounds narrow the mouth, they don't just shrink it. Close the lips fully on m, b and p.
- With a beard or moustache, the hair sits over the lip and rides with it.

## 5. Skin and age

Sculpt with `bumps`: cheekbones out (+5), eye sockets in (-4.5), forehead (+3.5), chin (+4), bridge of the nose (+5). For an old face add sockets -7, softer cheeks, a jowl bump each side of the chin, and three or four thin fold lines with a light line beside each.

One or two marks are enough: a mole, a scar, a freckle patch. They also help people recognise the character at any size.

## 6. Hands

- A hand is as long as the face from chin to hairline.
- Group fingers: two together, one apart. Four evenly spread fingers look like a rake.
- Knuckles warm, fingertips warm, back of the hand cooler.
- Every hand holds something, rests on something, or holds the other hand. Shadow beneath it.
- Rest poses first. Move a hand once per scene and make it mean something.

## 7. Hair and fur

1. Dark base shape.
2. Big light and shadow from the form.
3. Hairs in growth direction, bottom up, in three sizes: many short, some medium, few long.
4. Clumps: the edge breaks into uneven locks, not a regular fringe.
5. A dozen stray hairs outside the outline on the lit side.

Fur gets shorter and finer near eyes, lips and hands. Let 5-10% of hairs disobey the flow.

## 8. Cloth

- Folds start from a point of tension: shoulder, elbow, pin, seated lap. Draw the point first, then fan three to five folds from it.
- Each fold is a pair, dark and light, with one hard side and one soft side.
- Heavy cloth has few, long folds. Thin cloth has many, short ones.
- Leave large quiet areas. Folds everywhere means none are read.
- Hijab: smooth over the crown, two or three folds framing the cheek, weight gathered at the neck, shadow onto the face. Draw it as good clothing, with care.

## 9. Keeping likeness

Keep one drawing function per character for every shot. Compare the close-up and the wide side by side: same colour, same silhouette, same mark. Change light through the look, never by repainting the person.
