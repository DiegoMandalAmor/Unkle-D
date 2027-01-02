# Food before fridges (8:09)
- `shots.py`: 154 shots, each tied to the spoken words that start it. `python3 shots.py` prints the timing check.
- `build_page.py`: writes `page/index.html`, the Flow to-do page with only the missing images, `page/kit/` and `out/flow-kit.zip`.
- `render.py --draft`: full video with placeholders for missing images, to `out/draft.mp4`. Without `--draft`, every image must exist in `images/` (`001.png`...).
- `cards.js`: note cards and date labels. Exact text is drawn here, never by the image generator.
- The narration is not in the repo (the repo is public). Put it at `audio/narration.mp3`.

## Making the images (no cash cost)
Google Flow, by hand, with a model that shows 0 credits. Our own finished pictures in `page/kit/` are the style references. New images go in `images/` with the file name on the card; run `build_page.py` again to refresh the list.
`REUSE` in `shots.py` maps shots to crops of other pictures, which cut the list from 137 to 95 unique shots. Canva's allowance ran out on 2 January 2027. ElevenLabs cost 460 to 610 credits an image: do not use it for this.
