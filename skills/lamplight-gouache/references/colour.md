# Colour

## Shift hue as you shift value

Darker is never "add black" and lighter is never "add white". Darks slide toward plum or navy; lights slide toward amber or cream; the middle is the most saturated. Build a ramp from one colour:

```
WOOL = hue_ramp('#2f5266')                               # five steps, warm light and plum dark
MOSS = hue_ramp('#5d6b3a', warm='#ffe2a0', cool='#16203a')
```

Look at the ramp as a strip. If steps 1 and 5 look like the same colour dimmed and brightened, push `spread`.

## Proportions

- **70% quiet:** dark wood, night, dark cloth. Low saturation.
- **25% light:** amber or the sky's glow.
- **5% accent:** one strong colour, on or beside the most important face.

Give each lead one owned colour: Noura plum, Bigfoot rust, the keeper mustard. No prop in the same shot may use it at full strength. Keep red `#b5382f` for one small thing at a time: a stamp, a biscuit packet, a map pin. It tells people where to look.

## Temperature

Warm comes forward, cool goes back. Put warm light on people and cool light behind them. In a cold scene (dawn), reverse it: a cool world, with skin and one garment holding the only warmth.

Atmosphere: every step back, move the colour 20-25% toward the sky or mist colour, cut contrast, cut saturation. The far layer has no dark in it at all.

## Colour script

Plan colour for the film as a row of swatches before the shot list is final. Change it only when the feeling changes.

| Beat | Look | Feeling |
|---|---|---|
| Opening | `dawn` | Uncertain, thin |
| Interview | `hut_night` | Safe, close |
| Hardest question | `hut_low` | The room shrinks |
| Remembered things | `memory` | Faded, slightly violet |
| Records and evidence | `paper` | Flat, official |
| Ending | `dusk` | Loss, warmth going |

Set it once: `looks=dict(default='hut_night', KX='hut_low', sea='paper')`. Move `amb` by .05-.10 between neighbours. Bigger jumps look like a mistake unless they fall on a scene change.

## Grade

Each look ends with `grade=(shadow tint, highlight tint, contrast, saturation, exposure)`. It is a finishing touch: tints under .05, contrast .08 to .26, saturation .95 to 1.05. If you need more, the paint is wrong. The grade ties cutaways, forests and close-ups into one film, so never leave one shot ungraded.

## Skin

- Midtone is the person's true colour. Keep it recognisable in every look.
- Warm zone across cheeks, nose and ears; cooler and darker at the temple and jaw; slightly olive under the eyes.
- Under sunset light, check for "sunburn". Bring `keycol` green up by .04 or lower `skin`.
- Darker skin needs clearer highlights and richer, redder shadows, not a lighter base.
