# Case: viral-intro

25–35s intro film for a product people are already talking about, made to be shared on X / Threads: a fan film, a
"how I would present it" film, or a launch clip that must work with the sound off. **Music-led, no voiceover by
default.** Worked example: the Muse fan film (`media/demo_muse.mp4` in the public repo, 27.2s). First cut in 15 minutes,
final in 38, after four rounds of notes. Those notes are the rules below.

- Length: 25–35s (`qa_check.py … 25 35 1`; shots flow into each other, so hard cuts are rare. The Muse film has 3).
- Theme: the product's own canvas and accent.
- Music: three genres, see "Music".
- VO: none. If the user wants a voice, make it a second cut of the same film.

## Before building
1. **Facts and footage come from the official announcement only.** Download the product's own demo clips and press
   images; every price, name and step on screen must be visible in them. Do not redraw the UI.
2. **Find the one concrete event inside the official demo.** For Muse it was "a $320 stroller bought for $80 in three
   taps". One object, one number, one action beats a feature list. That event is the film.
3. **A reference film gives genre only.** Measure its rhythm (SPEC.md), then write your own script, layout and shots.
4. **It is not the company's ad.** Put "Unofficial fan film" and the footage source on the end card and in the post.
   Never imply the company made or approved it.

## Shape (27s)
| # | s | beat | picture |
|---|---|---|---|
| 1 | 0–3 | the most rewatchable moment, starting on frame 0 | logo stroke → mark → character swaps on every half beat |
| 2 | 3–7 | the event, told with one full-screen object | "You didn't buy this." → "Your AI did." → price drop → three screen-wide taps |
| 3 | 7–13 | what it does: 3 short proofs, one per bar pair | real app footage |
| 4 | 13–19 | **twist 1: the opposite choice** | music stops, "Wait.", rewind, Deny instead of Allow, the object rolls away |
| 5 | 19–24 | **twist 2: about the film itself** | "[Company] didn't make this ad." → the film's real source code beside the film |
| 6 | 24–27 | end card: mark, one line, URL, unofficial note | slow push to the last frame |

## Hook ("3초 후킹이 너무 약하다")
- The rejected hook was a phone screen beside a sentence: small phone, thin type, nowhere to look first.
- **Judge frame 0 at phone size.** Shrink it to 360px wide. If you can't name the subject and read the line, it fails.
- Use one object cut out of the footage, filling half the frame or more, already moving. Type 180–220px, 700 weight.
- Say what happened to the viewer ("You didn't buy this."), not what the product is.
- **When a first cut exists, look for a better hook inside it.** The user picked the moment at 4s; moving it to 0s fixed
  the film. Before delivering, list the three seconds you would rewatch and test each one as the opening.

## Sound-off cut ("말 없이 후킹")
- Drop the voice, don't just mute it: every line the voice carried must become a 2–5 word line on screen, or go.
- Without a voice to wait for, the body can run about 1.25× faster. Re-render at that speed; do not drop frames.
- `post.json`: `"vo": {"take": null}`, `"words": ""`. Music then plays undocked at full level.

## Music ("노래가 너무 별론데")
- You can measure tempo and level but you cannot hear taste. **Don't replace a rejected song with one more guess.** Put
  three clearly different genres on the *same* picture and let the user pick a letter.
- Ask the generator for: exact BPM, "the full groove is already playing from the very first beat", no intro, no riser,
  the second where the break falls, a clean final hit, instrumental.
- Use each song in one piece. The rejected track had been spliced three times.
- Check with `scripts/music_check.py <bpm> <files>`: tempo, beat phase drift through the song, loudness per second
  (a quiet first second kills the hook).
- 150 BPM works well here: a beat is 0.4s, so half-beat swaps are 0.2s and every cut lands on a 30fps frame.

## Beat-locked footage
Source clips never cut on your beat. Cut the clip at its own scene changes and re-time each piece to the grid:
`python3 scripts/recut_beats.py in.mp4 out.mp4 cuts.json` (`[[start, end, target_seconds], …]`).
Fast swaps are fine when the framing stays still and only the subject changes; unrelated full-screen clips at that speed
read as a strobe.

## The middle ("15초쯤부터 지루한데")
- The boredom came from explaining, in the second half, the purchase the hook had already shown. **Never tell the same
  event twice.** For each shot after the hook, write what is new in it. If nothing is, cut it.
- Fix it with a reversal, not with faster cuts. Two that worked:
  - **Take the other branch.** Stop the music dead, rewind the picture to the decision, press the opposite button and
    show the consequence. It proves the safety feature without a sentence about safety.
  - **Reveal how the film was made.** It must be true: the code on screen is this film's own source.
- Silence makes the twist. Cut the music on the frame the text lands, hold about 2 beats, then bring the groove back on
  a downbeat for twist 2.

## SFX and FX
- Zoom punch, shake and RGB split stay off (`"fx": {}`). Weight comes from the object, the type and the sound.
- One sound per visible action, named after it: wheels skidding to a stop, cash register on the price drop, big button
  press, record stop, tape rewind, a low "no" on Deny. Write them to `audio/sfx/kit.json` and run `sfx_gen.py`.
- Repeated sounds (one per swap) sit very low, around `vol` 0.16.

## Posting
- Open the person's profile and check the handle on **each** network; they differ (the same person was
  `@alexandr_wang` on X and `@alexandr` on Threads).
- Post text: what happens in the film, one line on the product, how it was made, the tag with a question, the
  unofficial note and credit to the reference.
- Show the user the final cut before posting. Two of the four rounds of notes arrived right before upload.
