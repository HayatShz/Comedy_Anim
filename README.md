# deadpan-presenter-comedy

A Claude skill for writing and directing deadpan mockumentary comedy: a confident, clueless presenter, serious documentary surroundings and very patient experts.

## What's inside

| File | Covers |
| --- | --- |
| `SKILL.md` | Core rules, workflow, checklist |
| `references/character.md` | Building the presenter and their private world |
| `references/jokes.md` | 16 joke machines, line surgery, pun timing, running gags |
| `references/interview.md` | Interview shape, 12 tactics, expert types, real guests |
| `references/performance.md` | Voice, face, hands, chair, silence, crying, animation and AI voices |
| `references/production.md` | Structures, camera, edit, music, Shorts |
| `references/examples.md` | Six original worked examples |
| `references/punch-up.md` | Editing passes, symptoms and fixes, scoring |

## Install

- **Claude Code:**

  ```bash
  git clone https://github.com/HayatShz/Comedy_Anim.git
  mkdir -p ~/.claude/skills
  cp -r Comedy_Anim/skills/deadpan-presenter-comedy ~/.claude/skills/
  ```

- **Claude app:** zip the `deadpan-presenter-comedy` folder and upload it where you manage your skills, if your plan allows it.

## Try it

> Write a 45-second mockumentary Short about bridges, with one expert interview.

## Credit

The method comes from an analysis of Diane Morgan's Philomena Cunk and of interviews with the show's writers. All example jokes here are original. This project is not affiliated with the show, the BBC or Netflix.

---

# lamplight-gouache

A Claude skill for making 2D animated films that look hand-painted: dry-brush gouache, hair-by-hair fur, one warm lamp against a cold rainy night, real volume and cast shadows, and quiet deadpan acting with lip-sync. Everything is drawn in code, with no paid tools.

![Lamplight Gouache style](skills/lamplight-gouache/assets/style-target.jpg)

| Folder | Covers |
| --- | --- |
| `SKILL.md` | Ten style rules, workflow, common failures |
| `references/` | Nine guides: look, shading, colour, features, scenes, motion, drawing, acting, sound |
| `scripts/` | Brushes, lighting, animation engine, renderer, lip-sync, sound mix |
| `library/` | Ready-made characters, sets and cutaway drawings |
| `starter/` | A working short film to copy |

The same paint before and after the lighting pass:

![Before and after shading](skills/lamplight-gouache/assets/shading-before-after.jpg)

**Install:** same steps as above, using the `lamplight-gouache` folder.

**Needs:** Python with `pycairo numpy opencv-python-headless scipy soundfile`, plus ffmpeg.

**Try it:**

> Make a 20-second Lamplight Gouache scene where Noura interviews a lighthouse keeper.

Bundled fonts are Anton, Caveat and Special Elite. Their licences are in `skills/lamplight-gouache/assets/`.
