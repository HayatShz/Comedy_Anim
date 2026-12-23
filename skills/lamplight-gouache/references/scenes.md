# Scene setting

## Start from one sentence

*"A small wet hut where someone enormous has been trying to be a good host."* Every prop answers that sentence or leaves.

## Build in planes

| Plane | Camera depth | Contents | Treatment |
|---|---|---|---|
| Beyond | .3 | Sky, forest, night | Pale or dark flat shapes, cool, no detail |
| Far wall | .45 | Logs, window, shelf, map | Soft, `amt` .55, blurred in close-ups |
| Air | .7 | Lamp, light cone, hanging things | ADD light, faint |
| People | 1 | Characters, chairs, table | Full detail and contrast |
| Front | 1.15+ | Shoulder, door edge, branch, dust | Dark, very blurred, at one side only |

Use at least four in every wide shot. Depth comes from overlap, value and blur together.

## Compose

- Put the lamp off centre or directly between two people. It is the third character.
- Eyes on the upper third line. Leave room in the direction someone looks.
- Difference in size tells the joke: the enormous guest on the tiny chair, both feet in frame.
- Lines lead to the face: sill, table edge, lamp cone.
- Behind each head put a plain area of the opposite value. Never let a window bar or shelf grow out of a head.
- Keep the outer 10% dark and quiet.

## Dress the set

Five to eight props in three groups:

- **Place:** map, antlers, wet window.
- **Life:** two mugs, one unused. A made bed. Coat on a nail.
- **Joke or wound:** the biscuit packet, a framed blurry photo of the guest.

Vary height, width and spacing. Nothing is perfectly straight or evenly spaced. Repeat one prop later with a changed meaning.

## Air and weather (`library/air.py`)

| Tool | Use | Keep it subtle |
|---|---|---|
| `beam` | Cone under a lamp | alpha .15-.20, cached, blurred 6, ADD |
| `motes` | Dust in the cone | 30 or so, only where light is |
| `steam` | Hot mug | Say "just made", then stop when it's forgotten |
| `pool` | Light on floor or table | Under every lamp |
| `corners` | Room falling dark | `k` .4-.6 |
| `shaft` | Moon or sun through a window | alpha .05-.10 |
| `mist` (in `world`) | Between forest layers | Thicker further back |

Rain: two depths at different speeds, a few slow drops crawling on the glass, and sound under every silence.

If someone notices the effect before the face, halve it.

## Exteriors

Five tree layers, pale to dark. A bright gap where the figure walks. Light shafts all lean the same way. Ground plane curves slightly. One moving thing far away (birds) and one near (a branch). Tiny figure, big world.

## Shot order for a scene

1. Wide, held, nobody speaks: where are we?
2. Medium with hands or an object.
3. Close-ups for the talk.
4. Wide again at the most awkward moment.
5. One detail: feet, a mug, the rain.
6. Tight, once.
7. Wide, emptier than before.

Keep one side of the line between the two people, so they always face each other across cuts.

## New location checklist

- [ ] One-sentence idea
- [ ] A look with key, ambient, rim and shadow colour
- [ ] At least four planes
- [ ] Something moving that isn't a person
- [ ] Contact shadow under everything
- [ ] Clear value behind each head, checked in every camera
- [ ] Still reads at 200 pixels wide
