# Flow (Veo) prompt format

One JSON object per clip. Clips 1–5: 10 s, 4 shots (0.0–2.5, 2.5–5.0, 5.0–7.5, 7.5–10.0). Clip 6: 9 s (0.0–2.5, 2.5–5.0, 5.0–7.0, 7.0–9.0). Shots may be re-timed when an action needs longer.

Fixed strings (reuse exactly):

- **visual_style:** `Roblox in-engine gameplay look, classic blocky Roblox avatars with 2D decal faces that change expression, Bloxburg-style town, bright saturated colors, soft bloom, candy-bright colors, smooth stiff blocky character animation`
- **audio prefix:** `sound effects only, absolutely no human voices: no speech, no talking, no narration, no dialogue, no words, no singing, no cheering voices, no crowd voices, no laughing sounds, no screaming sounds, no humming, no music. Characters are silent and never speak. Allowed sounds only: ` + the clip's sound effects.
- **negative_prompt:** `speech, talking, voice, voiceover, narration, dialogue, spoken words, lip sync, mouths moving as if speaking, singing, cheering voices, crowd voices, screaming sounds, crying sounds, laughing sounds, humming, music, captions, subtitles, on-screen text, readable signs, letters, numbers, logos, watermark, realistic humans, smooth realistic skin, anime style, distorted limbs, extra fingers, melted faces, morphing characters, inconsistent outfits, blurry, low quality` (+ episode extras, e.g. for winter: `summer clothes, t-shirts without jackets, shorts, bare arms, green grass, leafy summer trees, no snow on the ground`)

Template:

```json
{
  "series": "In This Town",
  "episode_title": "<title>",
  "clip_number": 1,
  "duration_seconds": 10,
  "aspect_ratio": "9:16",
  "resolution": "1080x1920",
  "fps": 60,
  "visual_style": "<visual_style>",
  "characters": [{"name": "Moojo", "description": "<bible text>"}],
  "setting": "<place, no readable signs>",
  "lighting": "<light>",
  "shots": [
    {"time": "0.0-2.5s", "shot_type": "wide", "camera_movement": "slow push-in",
     "action": "<one clear action, matched to the voiceover line>",
     "facial_expression": "<decal face>", "vfx": "<effects>", "transition_out": "hard cut"}
  ],
  "audio": "<audio prefix + sound effects>",
  "negative_prompt": "<negative_prompt>"
}
```

Tips learned in production:
- Describe the exact physical action the voiceover says, step by step (e.g. "opens the fridge door, climbs inside, pulls the door shut") — Flow otherwise does a shorter version of it.
- Show actions silently (e.g. a lie = fingers crossed behind the back), never through talking.
- Precise single-frame flashes and exact text can't be made in Flow; build those in the edit instead.
- The last shot of Clip 6 is medium or wide, in daylight or warm light, `"transition_out": "end of clip"`.
