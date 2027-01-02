# Food before fridges (8:09)
- `shots.py`: 154 shots, each tied to the spoken words that start it. `python3 shots.py` prints the timing check.
- `build_page.py`: writes `page/index.html`, the prompt page.
- `render.py --draft`: full video with placeholders for missing images, to `out/draft.mp4`. Without `--draft`, every image must exist in `images/` (`001.png`...).
- `cards.js`: note cards and date labels. Exact text is drawn here, never by the image generator.
- The narration is not in the repo (the repo is public). Put it at `audio/narration.mp3`.
