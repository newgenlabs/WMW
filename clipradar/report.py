"""Build the single-file HTML dashboard. All data values are escaped: exports are untrusted."""
import hashlib
import json
from datetime import date
from html import escape
from pathlib import Path

HERE = Path(__file__).parent


def num(value, kind="count"):
    if value is None:
        return "–"
    if kind == "pct":
        return f"{value:.1%}"
    money = "$" if kind == "money" else ""
    for size, suffix in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(value) >= size:
            return f"{money}{value / size:.1f}{suffix}"
    return f"{money}{value:,.0f}" if value >= 100 or value == int(value) else f"{money}{value:.2f}"


def icon(name):
    return f'<svg class="i" aria-hidden="true"><use href="#{name}"/></svg>'


def image(url, cls, fallback=""):
    if url.startswith("https://"):
        return (f'<img class="{cls}" src="{escape(url)}" alt="" loading="lazy" '
                'referrerpolicy="no-referrer">')
    return f'<span class="{cls} ph">{escape(fallback[:1].upper())}</span>'


def tiktok_url(url):
    ok = url.startswith(("https://www.tiktok.com/", "https://tiktok.com/", "https://vm.tiktok.com/"))
    return url if ok else ""


def info(text):
    return f'<button class="info" data-tip="{escape(text)}" aria-label="{escape(text)}">{icon("info")}</button>'


def point(day, cls=""):
    when = date.fromisoformat(day[0])
    return f'<div><span class="muted">{when:%b} {when.day}</span><b class="{cls}">{num(day[1], "money")}</b></div>'


def sales_panel(v):
    saturation = v["saturation"]
    width = 0 if saturation is None else min(max(saturation, 0), 100)
    out = (f'<div class="row">Saturation {info("From your data, or the share of loaded creators promoting this product.")}'
           f'<b class="end">{"–" if saturation is None else f"{saturation:.0f}%"}</b></div>'
           f'<div class="bar"><i style="width:{width:.0f}%"></i></div>')
    days = v["history"]
    if not days:
        return (out + f'<div class="row">GMV {info("Total GMV from your data.")}</div>'
                f'<div class="gmv">{num(v["gmv"], "money")}</div>'
                '<p class="empty">No daily GMV history in your data</p>')
    recent = days[-7:]
    change = ""
    if len(days) > 1 and days[-2][1]:
        delta = days[-1][1] / days[-2][1] - 1
        change = (f'<span class="chip {"down" if delta < 0 else "up"}">{"↘" if delta < 0 else "↗"} '
                  f'{abs(delta):.1%}</span><span class="muted">1 day</span>')
    window = days[-14:]
    rise, before, after = max(((b[1] / a[1] - 1, a, b) for a, b in zip(window, window[1:]) if a[1]),
                              default=(0, None, None))
    spiked = rise >= .25
    out += (f'<div class="row">Est. {len(recent)}D GMV {info("Sum of the newest daily GMV values in your data.")}</div>'
            f'<div class="row"><span class="gmv">{num(sum(a for _, a in recent), "money")}</span>{change}</div>'
            + (f'<div class="move">{point(before)}<span>→</span>{point(after, "amber")}</div>' if spiked else "")
            + f'<div class="chart" data-days="{escape(json.dumps(days))}" data-spike="{after[0] if spiked else ""}"></div>'
              '<div class="ranges">'
            + "".join(f'<button data-n="{n}"{" class=on" if n == 14 else ""}>{label}</button>'
                      for n, label in ((7, "7D"), (14, "14D"), (0, "All"))) + "</div>")
    if spiked:
        out += (f'<div class="spike">↗ Recent GMV spike · <b>+{rise:.0%}</b>'
                f'{info("Largest day-over-day rise in the last 14 days of your data.")}</div>')
    return out


def stat_list(rows):
    return "<dl>" + "".join(f"<dt>{escape(k)}</dt><dd>{escape(str(v))}</dd>" for k, v in rows) + "</dl>"


def card(rank, v):
    url = tiktok_url(v["url"])
    product = v["product"] or v["caption"][:50] or v["id"]
    handle = v["creator"] if v["creator"].startswith("@") or not v["creator"] else "@" + v["creator"]
    name = v["creator_name"] or v["creator"].lstrip("@") or "Unknown creator"
    tags = [w for w in v["caption"].split() if w.startswith("#")]
    caption = " ".join(w for w in v["caption"].split() if not w.startswith("#"))
    ai = v["ai"] != "not flagged"
    posted = f'{v["posted"]:%b %d, %Y}' if v["posted"] else "Date unknown"
    breakdown = ""
    if v.get("breakdown"):
        breakdown = "<details><summary>AI breakdown</summary>" + stat_list(
            (k.replace("_", " ").title(), x) for k, x in v["breakdown"].items()) + "</details>"
    link = (f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer" title="Open on TikTok">{icon("open")}</a>'
            if url else f'<span class="off" title="No TikTok link in data">{icon("open")}</span>')
    search = " ".join((product, name, handle, v["caption"], v["hook"], v["category"])).lower()
    copy_link = (f'<button class="tools copy" data-copy="{escape(url)}" title="Copy link">{icon("tool")}</button>'
                 if url else f'<span class="tools off" title="No TikTok link in data">{icon("tool")}</span>')
    return f"""<article class="card" data-id="{hashlib.sha256(v["id"].encode()).hexdigest()[:16]}" data-ai="{int(ai)}" data-search="{escape(search)}"
 data-score="{v["score"]}" data-gmv="{v["gmv"] or 0}" data-views="{v["views"] or 0}">
<div class="media">{image(v["thumbnail"], "thumb", product)}<span class="rank">#{rank} · {v["score"]:.0f}</span>
{f'<span class="aitag">{escape(v["ai"])}</span>' if ai else ""}</div>
<div class="dark"><div class="product">{image(v["product_image"], "pimg", product)}<div><div class="title">{escape(product)}</div>
<div class="muted">Affiliate earn <b class="green">{num(v["earn"], "money")}</b></div></div></div>{sales_panel(v)}</div>
<div class="actions">{link}<button class="copy" data-copy="{escape(v["hook"])}" title="Copy hook">{icon("quote")}</button>
<button class="save" title="Save" aria-pressed="false">{icon("mark")}</button>
{copy_link}</div>
<div class="pane info-pane"><div class="creator">{image(v["avatar"], "avatar", name.lstrip("@"))}<div><b>{escape(name)}</b>
<div class="muted">{escape(handle)}</div></div></div>
<p class="{"" if caption else "muted none"}">{escape(caption) or "No caption"}</p>
<p class="muted">{icon("cal")} {posted}</p><div class="tags">{"".join(f"<span>{escape(t)}</span>" for t in tags[:6])}</div></div>
<div class="pane product-pane" hidden>{stat_list([("Product", product), ("Category", v["category"] or "–"),
    ("Price", num(v["price"], "money")), ("Earn per sale", num(v["earn"], "money")), ("Units sold", num(v["units"])),
    ("Total GMV", num(v["gmv"], "money"))])}</div>
<div class="pane stats-pane" hidden>{stat_list([("Score", v["score"]), ("GMV / 1K views", num(v["gmv_per_1k"], "money")),
    ("Engagement", num(v["engagement"], "pct")), ("Views / day", num(v["velocity"])), ("Shares", num(v["shares"])),
    ("AI status", v["ai"]), ("Hook", f'{v["hook_type"]}: {v["hook"]}')])}{breakdown}</div>
<div class="counts"><b>{num(v["views"])}</b> views<div>{icon("heart")} {num(v["likes"])} {icon("chat")} {num(v["comments"])}
 {icon("flag")} {num(v["saves"])}</div></div>
<div class="tabs"><button class="on" data-pane="info">Info</button><button data-pane="product">Product</button>
<button data-pane="stats">Stats</button></div></article>"""


def table(headers, rows):
    head = "".join(f"<th>{escape(h)}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{escape(str(c))}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def group_table(title, rows):
    if not rows:
        return ""
    return f"<h3>By {escape(title.lower())}</h3>" + table(
        [title, "Videos", "Median views", "Median GMV", "GMV / 1K views", "Engagement"],
        [(r["name"], r["videos"], num(r["median_views"]), num(r["median_gmv"], "money"),
          num(r["median_gmv_per_1k"], "money"), num(r["median_engagement"], "pct")) for r in rows])


def write_html(result, path, synthetic=False):
    videos = result["videos"]
    shown = videos[:200]
    banner = ('<p class="warn"><b>SYNTHETIC SAMPLE DATA.</b> Every creator, product and number is '
              "made up. It says nothing about TikTok.</p>") if synthetic else ""
    insights = (
        f'<h3>What the top {result["top_count"]} have in common</h3>'
        + table(["Trait", "Share of top 10%", "Share of all"],
                [(r["trait"], num(r["top"], "pct"), num(r["all"], "pct")) for r in result["shares"]])
        + '<p class="muted">Correlation only. Small groups swing widely.<br>Top hashtags: '
        + (escape(" ".join(f"{t} ({n})" for t, n in result["hashtags"])) or "none") + "</p>"
        + "".join(group_table(t, result[k]) for t, k in (
            ("AI status", "ai_compare"), ("Hook type", "hooks"), ("Length", "lengths"),
            ("Category", "categories"), ("Product", "products"), ("Creator", "creators"))))
    template = (HERE / "board.html").read_text(encoding="utf-8")
    parts = {
        "banner": banner,
        "summary": (f'{len(videos)} affiliate videos as of {result["as_of"]:%b %d, %Y}'
                    + (f", showing the top {len(shown)}" if len(videos) > len(shown) else "")
                    + f'. {result["excluded"]} non-affiliate excluded, {result["duplicates"]} duplicates merged.'),
        "cards": "".join(card(i, v) for i, v in enumerate(shown, 1)),
        "insights": insights,
    }
    # split once so that placeholder-like text inside the data is never substituted
    pieces = template.split("%%")
    path.write_text("".join(parts[p] if i % 2 else p for i, p in enumerate(pieces)), encoding="utf-8")
