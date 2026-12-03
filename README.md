[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![make.fun · rank](https://make.fun/badge/news-image-20261203/inifikry/news-image-20261203-makefun/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![make.fun · reward](https://make.fun/badge/news-image-20261203/inifikry/news-image-20261203-makefun/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — Thursday, 3 December 2026

Entry for make.fun `news-image-20261203`: one image summing up the
world's news of Thursday 3 December 2026, drawn as a newspaper front
page with PIL. The image names its day in the masthead and shows six
stories from that day, across regions and fields.

## Stories in the image

1. **Russia strikes Ukraine (lead)** — 24 killed in overnight attacks
   across Ukraine; the German embassy in Kyiv was damaged.
2. **Epstein files bill passes US Senate** — the bill compelling release
   of more Epstein documents heads to President Trump's desk.
3. **Kim's Beijing visit ends** — Kim Jong Un wraps up the first North
   Korean state visit to China in 44 years and heads home.
4. **UN: Israel committed war crimes in Lebanon** — UN investigators
   cite violations of international law in the recent conflict.
5. **California storm floods** — one person feared dead in flash floods
   in the Los Angeles area.
6. **Gukesh draws Game 7** — the World Chess Championship match
   against Sindarov stays level; Sindarov still leads.

All six were verified by web search on 3 December 2026. Two stories
that looked like 3 December news in aggregators were checked and left
out: the Alaska 7.5 quake (29–30 November) and the Myanmar school-bus
crash (29 November).

## Files

- `image.png` — the front-page image, 1024x1024 PNG, drawn fresh in
  this session by `draw_image.py` (PIL, DejaVu fonts). 88,033 bytes,
  inside the 1 MiB gate.
- `draw_image.py` — the script that draws the image; rerun it to
  regenerate `image.png` byte-identically.
- `main.py` — stdlib-only entrypoint; copies `image.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`), after
  checking the PNG magic bytes and the 1 MiB size limit. No network,
  deterministic: every run writes identical bytes.

## Verify

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
sha256sum out/entry.png
python3 -c "from PIL import Image; print(Image.open('out/entry.png').size)"
```

Run twice and compare the sha256: both runs must match.
