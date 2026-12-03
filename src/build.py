"""Build the portfolio front page (index.html, served at akostajnel.com) as one self-contained file.
Projects come from src/work.py. Seekridge screenshots are embedded from src/shots; shots given as a full
URL (the PriceHubble work, served from the ph-work repo) are loaded from that URL instead.
Run from the repo root: python src/build.py"""
import base64, html as h, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from work import GROUPS, P, G

TINTS = {"01": "#FDEBDD", "02": "#E3EEF8", "03": "#EDE7F6", "04": "#E4F2EA", "05": "#F6EEDC", "06": "#E2EAFB"}
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'

def uri(path):
    return "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode()

img = {}
projects, cards, filters = [], [], ['<button class="filter is-on" type="button" data-g="all" aria-pressed="true">All</button>']
n_real = sum(1 for g in GROUPS for r in g[3] if r.get("tag") == "PriceHubble")
filters.append(f'<button class="filter is-real" type="button" data-g="real" aria-pressed="false">PriceHubble<small>{n_real}</small></button>')
n_sk = sum(1 for g in GROUPS for r in g[3] if not r.get("tag"))
filters.append(f'<button class="filter is-sk" type="button" data-g="seekridge" aria-pressed="false">Seekridge<small>{n_sk}</small></button>')
for num, name, sub, rows in GROUPS:
    filters.append(f'<button class="filter" type="button" data-g="{num}" aria-pressed="false">{h.escape(name)}<small>{len(rows)}</small></button>')
    # real work first in every group (PriceHubble work and my real process), otherwise as listed in work.py
    rows = sorted(rows, key=lambda r: 0 if r.get("tag") in ("PriceHubble", "real-process") else 1)
    for r in rows:
        i = len(projects)
        if r.get("video"):
            img[r["poster"]] = r["poster"]
        for f, _ in r["shots"]:
            img[f] = f if f.startswith("http") else uri(HERE / "shots" / (f + ".jpg"))
        projects.append(dict(cat=name, title=r["title"], line=r["line"], stat=r["stat"], note=r["stat_note"],
                             video=r.get("video") or "", poster=r.get("poster", ""), tall=bool(r.get("tall")), shots=r["shots"], links=r["links"]))
        cover = r["poster"] if r.get("video") else r["shots"][0][0]
        tall = " is-tall" if r.get("tall") else ""
        play = f'<span class="card__play">{PLAY}</span>' if r.get("video") else ""
        note = f'<span>{h.escape(r["stat_note"])}</span>' if r["stat_note"] else ""
        t = r.get("tag")
        tag = ('<span class="card__tag is-real">PriceHubble</span>' if t == "PriceHubble"
               else '<span class="card__tag is-real">My launch process</span>' if t == "real-process"
               else '<span class="card__tag is-sk">Seekridge</span>')
        cards.append(
            f'<button class="card rv" type="button" data-i="{i}" data-g="{num}"{' data-real="1"' if t == "PriceHubble" else (' data-sk="1"' if not t else '')} aria-label="Open {h.escape(r["title"])}">'
            f'<span class="card__cover ui-card{tall}"><img data-k="{cover}" alt="">{play}{tag}</span>'
            f'<span class="card__cat">{h.escape(name)}</span>'
            f'<span class="card__title">{h.escape(r["title"])}</span>'
            f'<span class="card__line">{h.escape(r["line"])}</span>'
            f'<span class="card__stat"><b>{h.escape(r["stat"])}</b>{note}</span></button>')

photo = uri(HERE / "akos-tajnel.jpg")
hero = "data:image/webp;base64," + base64.b64encode((HERE / "hero-placeholder.webp").read_bytes()).decode()
css = (HERE / "v2.css").read_text()
safe = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
body = ((HERE / "body.html").read_text()
        .replace("{FILTERS}", "".join(filters)).replace("{CARDS}", "\n        ".join(cards))
        .replace("{IMG}", safe(img)).replace("{PROJECTS}", safe(projects))
        .replace("{PHOTO}", photo).replace("{HERO}", hero).replace("{P}", P).replace("{G}", G))
html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Akos Tajnel — Product marketing</title>
<meta name="description" content="Akos Tajnel, B2B SaaS professional since 2018 and product marketing lead: launches, customer insight, competitive intelligence and sales enablement, with the AI workflows behind them.">
<link rel="icon" href="{photo}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
{css}
</style>
</head>
<body>
{body}
</body>
</html>
"""
out = ROOT / "index.html"
out.write_text(html)
print(out.relative_to(ROOT), len(html) // 1024, "KB")
