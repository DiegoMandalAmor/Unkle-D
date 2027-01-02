# Video 01: How people kept food cold
- `SCRIPT.md`: approved script with sources. `voice.txt`: the narrator's text only.
- `voice/1.mp3` to `7.mp3`: original recordings, one per chapter. Voice: Chris (ElevenLabs `vrZ1gMhrsD9LI0gRKrLh`, model `eleven_v4`).
- `voice_join.py`: compares the recording with the script, adds pauses and joins the chapters.
- `words.json`: chapter starts and the time of every word in the joined narration (8:06).
- `shots.json`, `sound.py`, `build.py`: pictures timed to the voice. First run `voice_join.py` (needs word times from faster-whisper), then `python3 build.py <workdir> <narration.wav> <out.mp4>`. Chapter 1 is done (0:00 to 1:10); its pictures are in `scenes/ch1-race.js`.
