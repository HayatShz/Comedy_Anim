# Acting and directing

## The principle

People act with their eyes first, then lids, then head. The engine smooths them at different speeds and starts each new pose about four frames into the beat, so a reaction reads as hearing and then responding. Give it clear targets and leave them alone.

## Pose controls

| Key | Range | Meaning |
|---|---|---|
| `look` | (-1..1, -1..1) | Left/right, up/down. Directions are always the screen's |
| `lid` | 0..1 | 0 wide open, .3 awake, .45 tired, .6 looking down |
| `brow` | 0..1.1 | Inner ends rise: worry, pity |
| `browu`, `browf` | 0..1 | Whole brow up (surprise), frown |
| `browl`, `browr` | 0..1 | One eyebrow (humans) |
| `down` / `smile` | 0..1 | Mouth corners |
| `sad` | 0..1 | Creature mouth droop |
| `nod`, `tilt`, `turn`, `lean` | small | Head. `tilt` is radians: .05 is plenty |
| `wet`, `tear`, `quiver` | 0..1 | Creature eyes. Once per film |

`mo`, `mw`, `mr` (mouth open, wide, round) come from the voice. Don't pose them during lines.

## Useful poses

- **Deadpan question:** `look` at guest, `lid=.42`, `brow=.4`, `down=.6`
- **Reading notes:** `look=(.45,.95)`, `lid=.60`, `nod=1.6`
- **To camera:** `look=(.05,0)`, `turn=0`, `tilt=0`
- **Shy:** eyes down and away, `lid=.46`, `brow=.7`
- **Hurt, hiding it:** eyes half down, `brow=.95`, `lid=.36`, `wet=.35`
- **Almost a smile:** `smile=.2`, `lid=.5`, one time, late

## Cutting

- **Stay on whoever is listening.** Start on the speaker and cut to the listener 40 to 60% into the line: `L('n1',[('NC',.5),('GC',1)])`.
- **Hold after the line, not before.** 0.7 to 1.2 s for a small reaction, 2 to 3 s for a judgement, 4 s or more once, at the heart of the film.
- **Go wide on awkwardness.** Two people, one room, nobody speaking.
- **Save the tightest shot** for the quietest line.
- **In a long silence give one small action:** a swallow, eyes to the lamp, a hand opening and closing. Mark the beat `key='still'` and list it in the character's `still` so no blink lands there.
- **End scenes on the bad note.** No goodbyes.

Special actions use a hook: `cast['N']['hook'] = fn(key, curves, frames, u)`, where `u` runs 0 to 1 across the beat. Example:
```
def hook(key, O, fr, u):
    if key == 'swallow': O['swallow'][fr] = np.exp(-((u-.34)/.045)**2)*2.2
```

## Rhythm

Default gaps between lines are .34 s when the speaker changes and .25 s when it doesn't. Shorten for interruptions, lengthen by adding an `H`. A film where every gap matches feels generated; vary the holds by what the listener has to process.
