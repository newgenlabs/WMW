# ClipRadar

Ranks and analyzes TikTok affiliate videos from data you export, including AI-generated ones.
Python 3.10+, no dependencies (except for the optional AI breakdown).

## Try it

    python3 make_sample.py                                  # synthetic data
    python3 analyze.py sample.csv --sample-data --out report
    open report/index.html                                  # or double-click it
    python3 -m unittest discover -s tests

## Use real data

    python3 analyze.py export1.csv export2.json --out report

**ClipRadar does not collect data from TikTok.** Give it CSV or JSON from a source you are allowed to use:
your TikTok Shop affiliate reports, an export from an analytics vendor, or a sheet you fill in.
Check the vendor's terms. Scraping TikTok is against its terms, so no scraper is included.

Columns are matched loosely (`Views`, `play_count` and `video views` all work; see `ALIASES` in `analyze.py`).
Use as many as you have:

`video_id, url, creator, product, category, caption, transcript, posted, duration, views, likes, comments,
shares, units_sold, price, gmv, is_affiliate, ai_label, ai_manual`

Optional columns that fill in the cards:

- `gmv_history`: daily GMV, `2026-12-13:1200;2026-12-14:900`. Needed for the chart, recent GMV, change and spike.
- `affiliate_earn` (per sale), or `commission_rate` with `price`.
- `saves`, `creator_name`, and `thumbnail`, `product_image`, `avatar` (https image links).
- `saturation` (0-100). If absent, it is the share of creators in your files who promote the same product.

Images load from their host when you open the report.

## How it decides

- **Affiliate:** the `is_affiliate` column if present; otherwise signals such as `#ad`, `#affiliate`,
  `#tiktokshop` or "orange cart". The signals can include sellers' own ads and miss undisclosed affiliates.
- **AI:** `ai_manual` (you watched it), `ai_label` (TikTok's label, if your source exports it) or the
  creator's own disclosure. Everything else is "not flagged", which does **not** mean human-made.
  There is no visual detection.
- **Score:** percentile rank of GMV (40%), GMV per 1K views (20%), views per day (20%), engagement (20%).
  A video missing some metrics is scored on the rest, so compare sparse rows with care.

## AI breakdown (optional, paid)

    pip install anthropic pydantic
    ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
    python3 analyze.py export.csv --breakdown 10

Sends the text and stats (not the video) of the top N videos that have transcripts to the Claude API,
one request each. If Claude Code says its own `/login` is expiring or has ended, run `/login` before going on,
or it can switch to this sign-in without asking, which sends this conversation to your Console organization
and bills it.
