"""Build the single-file HTML dashboard. All data values are escaped: exports are untrusted."""
from html import escape

CSS = """
body{font:14px/1.45 system-ui,sans-serif;margin:0;background:#f6f6f8;color:#17171c}
main{max-width:1200px;margin:auto;padding:24px}h1{margin:0}h2{margin:32px 0 8px;font-size:17px}
.note{color:#5d5d68}.warn{background:#fff3cd;border:1px solid #e8cf73;padding:10px;border-radius:8px}
.wrap{overflow-x:auto;background:#fff;border:1px solid #e3e3e8;border-radius:10px}
table{border-collapse:collapse;width:100%}th,td{padding:7px 10px;border-bottom:1px solid #eee;text-align:right;vertical-align:top}
th{cursor:pointer;background:#fafafa;white-space:nowrap}td.t,th.t{text-align:left}
.controls{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px}input,select{font:inherit;padding:6px 8px}
details{max-width:340px}
@media(prefers-color-scheme:dark){body{background:#111115;color:#eee}.wrap,th{background:#1b1b21;border-color:#33333c}
th,td{border-color:#2c2c34}.note{color:#a6a6b0}.warn{background:#3b3214;border-color:#6b5a20}a{color:#8ab4ff}}
"""

JS = """
const table=document.getElementById('videos'),body=table.tBodies[0];
const search=document.getElementById('q'),ai=document.getElementById('ai');
function filter(){for(const r of body.rows)r.hidden=!(r.textContent.toLowerCase().includes(search.value.toLowerCase())
&&(!ai.value||(ai.value==='ai')===(r.dataset.ai==='1')))}
search.oninput=ai.onchange=filter;
for(const t of document.querySelectorAll('table'))[...t.tHead.rows[0].cells].forEach((th,i)=>th.onclick=()=>{
const dir=th.dataset.dir==='-1'?1:-1;th.dataset.dir=dir;
const val=r=>r.cells[i].dataset.v??r.cells[i].textContent;
[...t.tBodies[0].rows].sort((a,b)=>{const x=val(a),y=val(b);
return dir*((x!==''&&y!==''&&!isNaN(x)&&!isNaN(y))?x-y:x.localeCompare(y))}).forEach(r=>t.tBodies[0].append(r))});
"""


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


def cell(value, kind="count"):
    if kind == "text":
        return f'<td class="t">{escape(str(value))}</td>'
    return f'<td data-v="{"" if value is None else value}">{num(value, kind)}</td>'


def table(headers, rows, attrs=""):
    head = "".join(f'<th{" class=t" if t else ""}>{escape(h)}</th>' for h, t in headers)
    return f'<div class="wrap"><table {attrs}><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


def group_table(title, rows):
    if not rows:
        return ""
    headers = [(title, True), ("Videos", False), ("Median views", False), ("Median GMV", False),
               ("Median GMV / 1K views", False), ("Median engagement", False)]
    body = ["<tr>" + cell(r["name"], "text") + cell(r["videos"]) + cell(r["median_views"])
            + cell(r["median_gmv"], "money") + cell(r["median_gmv_per_1k"], "money")
            + cell(r["median_engagement"], "pct") + "</tr>" for r in rows]
    return f"<h2>By {escape(title.lower())}</h2>" + table(headers, body)


def video_row(rank, v):
    url = v["url"]
    name = escape(v["product"] or v["caption"][:60] or v["id"])
    if url.startswith(("https://www.tiktok.com/", "https://tiktok.com/", "https://vm.tiktok.com/")):
        name = f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{name}</a>'
    detail = f'<b>{escape(v["hook_type"])}</b>: {escape(v["hook"])}'
    if v.get("breakdown"):
        items = "".join(f"<p><b>{escape(k.replace('_', ' ').title())}:</b> {escape(str(x))}</p>"
                        for k, x in v["breakdown"].items())
        detail += f"<details><summary>AI breakdown</summary>{items}</details>"
    flagged = "0" if v["ai"] == "not flagged" else "1"
    return (f'<tr data-ai="{flagged}">' + cell(rank) + cell(v["score"]) + f'<td class="t">{name}<br>'
            f'<span class="note">{escape(v["creator"])}</span></td>' + cell(v["ai"], "text")
            + cell(v["views"]) + cell(v["gmv"], "money") + cell(v["gmv_per_1k"], "money")
            + cell(v["engagement"], "pct") + cell(v["velocity"]) + f'<td class="t">{detail}</td></tr>')


def write_html(result, path, synthetic=False):
    videos = result["videos"]
    banner = ('<p class="warn"><b>SYNTHETIC SAMPLE DATA.</b> Every creator, product and number is '
              "made up. It says nothing about TikTok.</p>") if synthetic else ""
    headers = [("#", False), ("Score", False), ("Video", True), ("AI status", True), ("Views", False),
               ("GMV", False), ("GMV / 1K", False), ("Engagement", False), ("Views / day", False),
               ("Hook", True)]
    shown = videos[:500]
    share_rows = ["<tr>" + cell(r["trait"], "text") + cell(r["top"], "pct") + cell(r["all"], "pct") + "</tr>"
                  for r in result["shares"]]
    tags = " ".join(f"{escape(t)} ({n})" for t, n in result["hashtags"]) or "none"
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>ClipRadar report</title><style>{CSS}</style></head><body><main>
<h1>ClipRadar</h1><p class="note">{len(videos)} affiliate videos, as of {result["as_of"]:%Y-%m-%d}.
{result["excluded"]} non-affiliate excluded, {result["duplicates"]} duplicates merged.
Covers only the files you loaded, not all of TikTok.</p>{banner}
<h2>Top videos{" (first 500)" if len(videos) > 500 else ""}</h2>
<div class="controls"><input id="q" type="search" placeholder="Filter by creator, product, hook">
<select id="ai"><option value="">All videos</option><option value="ai">AI flagged</option>
<option value="other">Not flagged</option></select></div>
{table(headers, [video_row(i, v) for i, v in enumerate(shown, 1)], 'id="videos"')}
<p class="note">Score (0-100) is a weighted percentile rank: GMV 40%, GMV per 1K views 20%, views per day 20%,
engagement 20%. Missing metrics are left out and the rest reweighted. "Not flagged" means no AI evidence was
found, not that a person made the video.</p>
{group_table("AI status", result["ai_compare"])}
<h2>What the top {result["top_count"]} have in common</h2>
{table([("Trait", True), ("Share of top 10%", False), ("Share of all", False)], share_rows)}
<p class="note">Correlation only. Small groups swing widely; check the video counts below.<br>
Hashtags in the top 10%: {tags}</p>
{group_table("Hook type", result["hooks"])}{group_table("Length", result["lengths"])}
{group_table("Category", result["categories"])}{group_table("Product", result["products"])}
{group_table("Creator", result["creators"])}
</main><script>{JS}</script></body></html>"""
    path.write_text(html, encoding="utf-8")
