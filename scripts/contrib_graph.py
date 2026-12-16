"""Draw an animated contribution graph SVG from a user's public GitHub contribution calendar.

Usage: python contrib_graph.py <github_user> <output.svg>
Needs no token: it reads the same public calendar shown on the profile page.
"""
import datetime as dt
import html
import re
import sys
import urllib.parse
import urllib.request
from typing import Dict, Tuple

if len(sys.argv) < 3:
    sys.exit("Usage: python contrib_graph.py <github_user> <output.svg>")
USER, OUT = sys.argv[1], sys.argv[2]

def fetch_contribution_page(username: str) -> str:
    """Fetch the raw HTML contribution page for a given GitHub user.

    Args:
        username: The GitHub handle of the user.

    Returns:
        The decoded HTML string of the user's contributions page.

    Raises:
        urllib.error.HTTPError: If the user profile does not exist or cannot be reached.
    """
    req = urllib.request.Request(
        f"https://github.com/users/{urllib.parse.quote(username)}/contributions",
        headers={"User-Agent": "profile-graph-script"},
    )
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8")

page = fetch_contribution_page(USER)

# Each day cell: <td ... data-date="YYYY-MM-DD" id="contribution-day-component-R-C" data-level="N" ...>
cells: Dict[Tuple[int, int], Tuple[str, int]] = {}
for m in re.finditer(r'<td[^>]*?data-date="([\d-]+)"[^>]*?id="contribution-day-component-(\d+)-(\d+)"[^>]*?data-level="(\d)"', page):
    date, row, col, level = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))
    cells[(col, row)] = (date, level)
if not cells:  # attribute order fallback
    for m in re.finditer(r'<td[^>]*?id="contribution-day-component-(\d+)-(\d+)"[^>]*?data-date="([\d-]+)"[^>]*?data-level="(\d)"', page):
        row, col, date, level = int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4))
        cells[(col, row)] = (date, level)
if not cells:
    sys.exit("could not read the contribution calendar")

# per-day counts from the tooltips, keyed by the cell id
counts: Dict[Tuple[int, int], int] = {}
for m in re.finditer(r'<tool-tip[^>]*for="contribution-day-component-(\d+)-(\d+)"[^>]*>([^<]*)</tool-tip>', page):
    row, col, text = int(m.group(1)), int(m.group(2)), html.unescape(m.group(3)).strip()
    n = re.match(r"(\d+) contribution", text)
    counts[(col, row)] = int(n.group(1)) if n else 0

total_m = re.search(r"([\d,]+)\s+contributions?\s+in the last year", page)
total = total_m.group(1) if total_m else str(sum(counts.values()))
active_days = sum(1 for v in counts.values() if v > 0) if counts else sum(1 for _, l in cells.values() if l > 0)

# longest streak of consecutive active days
days = sorted((d, l) for d, l in cells.values())
best = cur = 0
for _, l in days:
    cur = cur + 1 if l > 0 else 0
    best = max(best, cur)

ncols = max(c for c, _ in cells) + 1
CELL, GAP, LEFT, TOP = 11, 3, 40, 48
W = LEFT + ncols * (CELL + GAP) + 20
H = TOP + 7 * (CELL + GAP) + 62
PAL = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]
FONT = "Consolas, Menlo, 'DejaVu Sans Mono', monospace"

o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
     f'aria-label="{total} contributions in the last year">']
o.append(f'''<style>
text{{font-family:{FONT};fill:#8b949e;font-size:11px}}
.t{{fill:#e3b341;font-size:13px;font-weight:bold}}
.s{{fill:#c9d1d9;font-size:12px}}
.c{{opacity:0;transform-box:fill-box;transform-origin:center;animation:pop .45s ease-out forwards}}
@keyframes pop{{0%{{opacity:0;transform:scale(.2)}}70%{{opacity:1;transform:scale(1.15)}}100%{{opacity:1;transform:scale(1)}}}}
.on{{animation:pop .45s ease-out forwards, wave 4.5s ease-in-out infinite}}
@keyframes wave{{0%,100%{{filter:brightness(1);transform:scale(1)}}10%{{filter:brightness(2.1);transform:scale(1.18)}}22%{{filter:brightness(1);transform:scale(1)}}}}
.today{{animation:pop .45s ease-out forwards, glow 2.4s ease-in-out infinite}}
@keyframes glow{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.sweep{{animation:sweep 4.5s linear infinite}}
@keyframes sweep{{from{{transform:translateX(0)}}to{{transform:translateX({W + 160}px)}}}}
</style>''')
o.append(f'<rect width="{W}" height="{H}" rx="12" fill="#0d1117"/>')
o.append(f'<text x="{LEFT}" y="26" class="t">{total} contributions in the last year</text>')

# month labels along the top
seen = set()
for (c, r), (date, _) in sorted(cells.items()):
    if r != 0:
        continue
    d = dt.date.fromisoformat(date)
    key = (d.year, d.month)
    if key in seen or d.day > 7:
        continue
    seen.add(key)
    o.append(f'<text x="{LEFT + c * (CELL + GAP)}" y="{TOP - 6}">{d.strftime("%b")}</text>')
for r, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
    o.append(f'<text x="8" y="{TOP + r * (CELL + GAP) + 9}">{name}</text>')

last_date = max(d for d, _ in cells.values())
for (c, r), (date, level) in sorted(cells.items()):
    x, y = LEFT + c * (CELL + GAP), TOP + r * (CELL + GAP)
    delay = 0.25 + c * 0.045 + r * 0.012
    wave = 4.5 - 0.45 + 4.5 * (x + 60) / (W + 160)  # cell peaks just as the 4.5s sweep passes over it
    is_today = date == last_date
    cls = "c today" if is_today else ("c on" if level > 0 else "c")
    n = counts.get((c, r))
    tip = f"{n} contribution{'s' if n != 1 else ''} on {date}" if n is not None else date
    if is_today:
        anim_style = f"animation-delay:{delay:.2f}s, {delay + 0.5:.2f}s"
    elif level > 0:
        anim_style = f"animation-delay:{delay:.2f}s, {wave:.2f}s"
    else:
        anim_style = f"animation-delay:{delay:.2f}s"
    o.append(f'<rect class="{cls}" style="{anim_style}" x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2.5" '
             f'fill="{PAL[level]}"><title>{tip}</title></rect>')

# a soft light bar that sweeps across once while the cells appear
o.append(f'<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#e3b341" stop-opacity="0"/>'
         f'<stop offset=".5" stop-color="#e3b341" stop-opacity=".32"/><stop offset="1" stop-color="#e3b341" stop-opacity="0"/></linearGradient></defs>')
o.append(f'<rect class="sweep" x="-120" y="{TOP - 4}" width="80" height="{7 * (CELL + GAP) + 4}" fill="url(#g)"/>')

fy = TOP + 7 * (CELL + GAP) + 26
o.append(f'<text x="{LEFT}" y="{fy}" class="s">active days: {active_days}   ·   longest streak: {best} days   ·   updated {dt.date.today().isoformat()}</text>')
lx = W - 20 - 5 * (CELL + 4) - 70
o.append(f'<text x="{lx}" y="{fy}">less</text>')
for i, col in enumerate(PAL):
    o.append(f'<rect x="{lx + 32 + i * (CELL + 4)}" y="{fy - 10}" width="{CELL}" height="{CELL}" rx="2.5" fill="{col}"/>')
o.append(f'<text x="{lx + 32 + 5 * (CELL + 4) + 4}" y="{fy}">more</text>')
o.append("</svg>")

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(o))
print(f"wrote {OUT}: {len(cells)} days, total {total}, active {active_days}, streak {best}")
