# Food before fridges (8:09)
- `shots.py`: 154 shots, each tied to the spoken words that start it. `python3 shots.py` prints the timing check.
- `build_page.py`: writes `page/index.html`, the prompt page.
- `render.py --draft`: full video with placeholders for missing images, to `out/draft.mp4`. Without `--draft`, every image must exist in `images/` (`001.png`...).
- `cards.js`: note cards and date labels. Exact text is drawn here, never by the image generator.
- The narration is not in the repo (the repo is public). Put it at `audio/narration.mp3`.

## Making the images (no cash cost)
Canva `generate-image`, 16:9, with the STYLE image and the named references attached; uses the Canva plan's AI allowance. Put the result full-bleed on a 1920x1080 page and export PNG with `export_quality: pro` (the regular export is soft: sharpness 75 against 765). Flow (0 credits, by hand) is the fallback. ElevenLabs cost 460 to 610 credits an image: do not use it for this.
