# Voices, lip-sync and sound

## Recording

- One file per speaker per scene, lines in order, about a second between lines. Mono WAV or MP3.
- Direct each line with an intention and a pace, not "funny". Long silences are made in the edit, not the recording.
- Interviewee and host should differ in pitch, pace and energy. Contrast does half the comedy.
- Before a paid voice tool, state the cost including any premium-voice multiplier and wait for a yes. Never re-run a take just to retry.
- Use a real person's voice only with their consent.

## Lip-sync

`lips.py` finds bursts of speech, matches them to the lines by length and gaps, and measures the mouth from the sound: openness from the vowel band, width from bright sounds, roundness from low closed sounds. Set `LG_WHISPER` to a folder with sherpa-onnx Whisper files to have each line's words checked. Without it, confirm the line lengths look plausible and ask the user to listen.

If lines are missing: pauses are too short or two lines ran together. Split the file by hand and pass one file per line (`n4=n4.wav`).

## Mix

Voices lead. Rain or room tone sits near -41 dB under the whole scene so silences stay alive. Effects are tiny: paper about -30, footsteps and biscuit about -32, stamp about -14. Pan speakers no more than 10% toward their chairs.

Music only where the script earns it, usually the opening and closing. Slow strings, played straight. Stopping music dead on a flat line is worth more than any sting. Never score a sad silence.

Prefer real recordings for prominent effects (`add(m.fx, load(path), t, gain)`), with licences noted. The generated ones are for small detail.

`finish()` masters to -14 LUFS with peaks held below -1 dB after encoding. `srt()` writes captions with the exact script words. Change nothing in captions but line breaks.
