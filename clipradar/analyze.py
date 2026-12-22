#!/usr/bin/env python3
"""ClipRadar: rank and analyze TikTok affiliate videos from data you export.

    python3 analyze.py videos.csv [more.json ...] --out report
"""
import argparse
import csv
import json
import re
import statistics
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from report import write_html

# canonical field -> accepted column names (compared lowercase, punctuation removed)
ALIASES = {
    "id": ["videoid", "id", "awemeid"],
    "url": ["url", "videourl", "videolink", "link", "tiktokurl"],
    "creator": ["creator", "author", "username", "handle"],
    "product": ["product", "productname", "producttitle"],
    "category": ["category", "productcategory"],
    "caption": ["caption", "description", "videodescription", "title", "videotitle"],
    "transcript": ["transcript", "script", "subtitles"],
    "posted": ["posted", "postedat", "createtime", "publishdate", "date", "posttime"],
    "duration": ["duration", "durationseconds", "videoduration"],
    "views": ["views", "playcount", "videoviews"],
    "likes": ["likes", "likecount", "diggcount"],
    "comments": ["comments", "commentcount"],
    "shares": ["shares", "sharecount"],
    "units": ["units", "unitssold", "itemssold", "sales", "sold"],
    "gmv": ["gmv", "revenue", "videorevenue", "videogmv"],
    "price": ["price", "productprice", "avgprice"],
    "affiliate": ["isaffiliate", "affiliate"],
    "ai_label": ["ailabel", "aigcflag", "isaigc", "aigenerated", "platformailabel"],
    "ai_manual": ["aimanual", "aireviewed"],
    "saves": ["saves", "bookmarks", "collectcount", "favorites"],
    "earn": ["affiliateearn", "commissionpersale", "earnpersale", "commission"],
    "commission_rate": ["commissionrate"],
    "saturation": ["saturation"],
    "history": ["gmvhistory", "dailygmv"],
    "thumbnail": ["thumbnail", "thumbnailurl", "cover", "coverurl"],
    "product_image": ["productimage", "productimageurl"],
    "avatar": ["avatar", "avatarurl", "creatoravatar"],
    "creator_name": ["creatorname", "nickname", "displayname"],
}
NUMBERS = ["duration", "views", "likes", "comments", "shares", "units", "gmv", "price",
           "saves", "earn", "commission_rate", "saturation"]

AFFILIATE_SIGNALS = re.compile(
    r"#(ad|affiliate|sponsored|tiktokshopaffiliate|tiktokaffiliate|commissionearned)\b"
    r"|#(tiktokshop|tiktokmademebuyit)\b|orange (shopping )?cart|link in (my )?bio", re.I)
AI_DISCLOSURE = re.compile(
    r"#(ai|aigenerated|aivideo|aiugc|aiavatar|aiinfluencer|madewithai|sora|veo\d?|heygen|arcads)\b"
    r"|\bAI[- ]generated\b|\bmade with AI\b", re.I)

HOOKS = [  # first match wins
    ("question", r"\?|^(have you|do you|are you|did you|why|what|how|who|ever)\b"),
    ("warning / stop", r"\b(stop|don'?t|never|warning|before you)\b"),
    ("problem", r"\b(tired of|struggl|hate|annoy|sick of|problem|if (you|your))"),
    ("price / deal", r"[$£€]\s?\d|\b(sale|deal|discount|off|cheap|price|free shipping)\b"),
    ("social proof", r"\b(viral|everyone|sold out|obsessed|reviews|people are)\b"),
    ("story / POV", r"^(pov|i |my |so |when |storytime)"),
    ("number / list", r"^(\d+|one|two|three|four|five) "),
]


def key(name):
    return re.sub(r"[^a-z0-9]", "", str(name).lower())


def number(value):
    """Parse 1234, "1,234", "$1.2K", "3.4M". Returns None when unknown."""
    if isinstance(value, (int, float)):
        return float(value)
    match = re.fullmatch(r"[$£€]?\s*([\d,]*\.?\d+)\s*([kmb]?)s?", str(value or "").strip(), re.I)
    if not match:
        return None
    scale = {"": 1, "k": 1e3, "m": 1e6, "b": 1e9}[match[2].lower()]
    return float(match[1].replace(",", "")) * scale


def flag(value):
    text = str("" if value is None else value).strip().lower()
    if text in ("1", "true", "yes", "y", "ai"):
        return True
    if text in ("0", "false", "no", "n"):
        return False
    return None


def date(value):
    text = str(value or "").strip()
    try:
        if re.fullmatch(r"\d{10}", text):
            return datetime.fromtimestamp(int(text), timezone.utc)
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except (ValueError, OSError, OverflowError):
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def history(value):
    """Daily GMV as {"2026-12-13": 1200} or "2026-12-13:1200;2026-12-14:900" -> sorted pairs."""
    if isinstance(value, str) and value.strip().startswith("{"):
        try:
            value = json.loads(value)
        except ValueError:
            return []
    if not isinstance(value, dict):
        value = dict(part.split(":", 1) for part in str(value or "").split(";") if ":" in part)
    days = {}
    for day, amount in value.items():
        parsed, amount = date(str(day).strip()), number(amount)
        if parsed and amount is not None:
            days[parsed.date().isoformat()] = amount
    return sorted(days.items())


def saturate(videos):
    """Where the data has none: share of all loaded creators who promote the same product."""
    creators = {v["creator"] for v in videos if v["creator"]}
    promoting = defaultdict(set)
    for v in videos:
        if v["product"] and v["creator"]:
            promoting[v["product"]].add(v["creator"])
    for v in videos:
        if v["saturation"] is None and v["product"] in promoting:
            v["saturation"] = 100 * len(promoting[v["product"]]) / len(creators)


def read_rows(path):
    path = Path(path)
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        if isinstance(data, dict):
            data = data.get("videos") or data.get("data") or []
        return data
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def normalize(row):
    lookup = {key(k): v for k, v in row.items() if k is not None}
    video = {}
    for field, names in ALIASES.items():
        video[field] = next((lookup[n] for n in names if lookup.get(n) not in (None, "")), None)
    for field in NUMBERS:
        video[field] = number(video[field])
    for field in ("url", "creator", "product", "category", "caption", "transcript", "id",
                  "thumbnail", "product_image", "avatar", "creator_name"):
        video[field] = str(video[field] or "").strip()
    video["posted"] = date(video["posted"])
    video["history"] = history(video["history"])
    if video["earn"] is None and video["price"] is not None and video["commission_rate"] is not None:
        rate = video["commission_rate"]  # 0.15 and 15 both mean 15%
        video["earn"] = video["price"] * (rate / 100 if rate > 1 else rate)
    if video["gmv"] is None and video["units"] is not None and video["price"] is not None:
        video["gmv"] = video["units"] * video["price"]
    return video


def affiliate_reason(video):
    declared = flag(video["affiliate"])
    if declared is not None:
        return "marked in data" if declared else None
    match = AFFILIATE_SIGNALS.search(f"{video['caption']} {video['transcript']}")
    return f"signal: {match[0]}" if match else None


def ai_status(video):
    """Only evidence-based statuses. Absence of evidence is "not flagged", never "human"."""
    if flag(video["ai_manual"]) is True:
        return "AI (reviewed)"
    if flag(video["ai_label"]) is True:
        return "AI (platform label)"
    if AI_DISCLOSURE.search(f"{video['caption']} {video['transcript']}"):
        return "AI (creator disclosed)"
    return "not flagged"


def hook(video):
    text = video["transcript"] or video["caption"]
    first = re.split(r"(?<=[.!?])\s|\n", text.strip(), maxsplit=1)[0][:160] if text else ""
    bare = re.sub(r"#\w+", "", first).strip()
    if not bare:
        return "", "unknown"
    return bare, next((name for name, rx in HOOKS if re.search(rx, bare, re.I)), "other")


def percentiles(values):
    """Percentile rank (0-100) of each value among the known ones; None stays None."""
    known = sorted(v for v in values if v is not None)
    ranks = {}
    for i, v in enumerate(known):
        ranks.setdefault(v, []).append(i)
    top = max(len(known) - 1, 1)
    return [None if v is None else 100 * statistics.mean(ranks[v]) / top for v in values]


def score(videos, as_of):
    weights = {"gmv": .4, "gmv_per_1k": .2, "velocity": .2, "engagement": .2}
    for v in videos:
        views = v["views"]
        actions = [v[k] for k in ("likes", "comments", "shares") if v[k] is not None]
        v["engagement"] = sum(actions) / views if views and actions else None
        v["gmv_per_1k"] = 1000 * v["gmv"] / views if views and v["gmv"] is not None else None
        age = max((as_of - v["posted"]).total_seconds() / 86400, 1) if v["posted"] else None
        v["velocity"] = views / age if age and views is not None else None
    ranks = {m: percentiles([v[m] for v in videos]) for m in weights}
    for i, v in enumerate(videos):
        parts = [(ranks[m][i], w) for m, w in weights.items() if ranks[m][i] is not None]
        v["score"] = round(sum(r * w for r, w in parts) / sum(w for _, w in parts), 1) if parts else 0.0
        v["metrics_used"] = len(parts)


def median(videos, field):
    values = [v[field] for v in videos if v[field] is not None]
    return statistics.median(values) if values else None


def summarize(videos):
    return {"videos": len(videos), "median_views": median(videos, "views"),
            "median_gmv": median(videos, "gmv"), "median_gmv_per_1k": median(videos, "gmv_per_1k"),
            "median_engagement": median(videos, "engagement")}


def group(videos, fn, limit=12):
    buckets = defaultdict(list)
    for v in videos:
        name = fn(v)
        if name:
            buckets[name].append(v)
    rows = [{"name": name, **summarize(items)} for name, items in buckets.items()]
    return sorted(rows, key=lambda r: (-r["videos"], r["name"]))[:limit]


def length_bucket(v):
    d = v["duration"]
    if d is None:
        return None
    return "0-15s" if d <= 15 else "16-30s" if d <= 30 else "31-60s" if d <= 60 else "60s+"


def analyze(rows, as_of=None):
    unique = {}
    for index, row in enumerate(rows):
        v = normalize(row)
        ident = v["id"] or v["url"] or f"row-{index}"
        unique[ident] = {**v, "id": ident}  # later exports replace earlier ones
    videos, excluded = [], 0
    for v in unique.values():
        v["affiliate_reason"] = affiliate_reason(v)
        if v["affiliate_reason"] is None:
            excluded += 1
            continue
        v["ai"] = ai_status(v)
        v["hook"], v["hook_type"] = hook(v)
        videos.append(v)
    dates = [v["posted"] for v in videos if v["posted"]]
    as_of = as_of or (max(dates) if dates else datetime.now(timezone.utc))
    score(videos, as_of)
    saturate(videos)
    videos.sort(key=lambda v: (-v["score"], -(v["gmv"] or 0), v["id"]))

    top = videos[:max(len(videos) // 10, 1)] if videos else []
    shares = []
    for label, fn in (("Hook", lambda v: v["hook_type"]), ("Length", length_bucket),
                      ("AI status", lambda v: v["ai"])):
        everyone, best = Counter(map(fn, videos)), Counter(map(fn, top))
        for name in everyone:
            if name:
                shares.append({"trait": f"{label}: {name}", "top": best[name] / len(top),
                               "all": everyone[name] / len(videos)})
    shares.sort(key=lambda r: r["all"] - r["top"])

    return {
        "as_of": as_of, "videos": videos, "excluded": excluded,
        "duplicates": len(rows) - len(unique), "top_count": len(top), "shares": shares,
        "ai_compare": group(videos, lambda v: "AI flagged" if v["ai"] != "not flagged" else "not flagged"),
        "hooks": group(videos, lambda v: v["hook_type"]),
        "lengths": group(videos, length_bucket),
        "categories": group(videos, lambda v: v["category"]),
        "products": group(videos, lambda v: v["product"]),
        "creators": group(videos, lambda v: v["creator"]),
        "hashtags": Counter(t.lower() for v in top for t in re.findall(r"#\w+", v["caption"])).most_common(15),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("files", nargs="+", help="CSV or JSON exports")
    parser.add_argument("--out", default="report", help="output folder (default: report)")
    parser.add_argument("--as-of", help="date used to compute views per day (default: newest post)")
    parser.add_argument("--sample-data", action="store_true", help="label the report as synthetic")
    parser.add_argument("--breakdown", type=int, default=0, metavar="N",
                        help="have Claude break down the top N videos (paid API calls)")
    args = parser.parse_args(argv)

    as_of = date(args.as_of) if args.as_of else None
    if args.as_of and not as_of:
        parser.error("--as-of must look like 2026-12-01")
    result = analyze([row for f in args.files for row in read_rows(f)], as_of)
    if not result["videos"]:
        parser.error("no affiliate videos found; add an is_affiliate column or check the captions")

    if args.breakdown > 0:
        from breakdown import add_breakdowns
        add_breakdowns(result["videos"][:args.breakdown])

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    write_html(result, out / "index.html", args.sample_data)
    fields = ["score", "ai", "creator", "product", "category", "views", "gmv", "gmv_per_1k",
              "engagement", "velocity", "saturation", "earn", "hook_type", "hook", "affiliate_reason", "url", "id"]
    with (out / "ranked.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fields, extrasaction="ignore")
        writer.writeheader()
        for v in result["videos"]:
            # a leading =+-@ would run as a formula in spreadsheet apps
            writer.writerow({k: "'" + x if isinstance(x, str) and x[:1] in "=+-@" else x
                             for k, x in v.items()})
    print(f"{len(result['videos'])} affiliate videos ranked, {result['excluded']} non-affiliate "
          f"excluded, {result['duplicates']} duplicates merged -> {out / 'index.html'}")


if __name__ == "__main__":
    main()
