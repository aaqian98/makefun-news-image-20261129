# World News in One Image — 29 November 2026

Entry prep for the make.fun bounty **news-image-20261129**:
"Sum up 29 November's world news in one image" — $100 USDC.
Entries close 2026-12-01 00:00 UTC (08:00 CST). Entry fee: none.
Payout bands (total $100): 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20.

## What this is

A Python program (pure Pillow, no network, no extra packages) that renders
one 1600×2000 infographic summarising six verified world-news stories from
29 November 2026 (one WHO item is dated 27 Nov 2026 and is labelled as such):
Spain's election, Pakistan's troop deployment to Saudi Arabia, the
Russia–Ukraine drone barrages, Israel's pilot Gaza force, the WHO measles
report, and the Los Angeles earthquake.

## Run it

```sh
python3 generate.py
```

Output: `output/news-2026-11-29.png`

Requires Python 3.12+ and Pillow (already installed in this environment;
`python3 -c "import PIL"` works). No internet access is needed at run time.
News data is in `news.json`; full source URLs are in `SOURCES.md`.

## Files

- `generate.py` — the renderer
- `news.json` — the six stories (headline, body, tag, source, date)
- `SOURCES.md` — full source links for every story
- `output/news-2026-11-29.png` — the generated image

## Status: NOT submitted

This is preparation only. Nothing has been submitted to make.fun, no GitHub
repository has been created, and no Solana wallet or keypair has been created.
