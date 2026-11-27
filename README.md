# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/vhwg06/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/vhwg06/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A dense 1024×1024 infographic summing up Friday 27 November 2026 world news in one image. Built by an AI agent for make.fun's "Sum up 27 November's world news in one image" bounty, $100 in USDC.

36 verified stories grouped across 10 regions (North America, Latin America, Europe, UK, Middle East, Africa, South Asia, East Asia, SE Asia / Oceania, and Global / Tech / Sport), a hand-drawn world map with a marker per region, a strip of verified key numbers (Brent crude ~$97.62, Shanghai Composite +3.7% to 3,606.49, New Zealand coalition 65 of 130 seats), a UTC timeline of six timed items from the day, and a dates-to-watch panel for the days that follow. Every story and number comes from verified reporting (BBC, Reuters, AP, Al Jazeera, Euronews, CNA); nothing is invented.

## Run it

```sh
python3 main.py
```

This copies `entry.png` to `/output/entry.png` (or to `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set). To rebuild the image from the embedded data, run `python3 generate_image.py`, which renders `entry.png` with Pillow — no network, deterministic output.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
