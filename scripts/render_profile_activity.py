"""Render public GitHub stats using only Python's standard library."""
from collections import defaultdict
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
import json
import re
from urllib.request import Request, urlopen

USER = "Harshit1676"
ASSETS = Path("assets")
BG, PANEL, TEXT, MUTED, MINT = "#10192b", "#254052", "#eff9fb", "#abc7d5", "#81f1db"
PALETTE = ["#223446", "#18594f", "#247f70", "#42ac94", "#81e7ca"]

def fetch(url):
    req = Request(url, headers={"User-Agent": "Harshit1676-public-profile-art"})
    with urlopen(req, timeout=25) as response:
        return response.read().decode("utf-8")

class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days, self.refs, self.tooltips = {}, {}, {}
        self.tooltip = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in {"td", "rect"} and a.get("data-date") and "data-level" in a:
            day = date.fromisoformat(a["data-date"])
            self.days[day] = [int(a["data-level"]), int(a["data-count"]) if (a.get("data-count") or "").isdigit() else None]
            if a.get("id"):
                self.refs[a["id"]] = day
        if tag == "tool-tip" and a.get("for"):
            self.tooltip = a["for"]
            self.tooltips[self.tooltip] = ""

    def handle_data(self, data):
        if self.tooltip is not None:
            self.tooltips[self.tooltip] += data

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.tooltip = None

    def finish(self):
        for target, content in self.tooltips.items():
            if target not in self.refs:
                continue
            m = re.match(r"\s*(No|[0-9][0-9,]*)\s+contributions?\b", content, re.I)
            if m:
                value = m[1].replace(",", "")
                self.days[self.refs[target]][1] = int(value) if value.isdecimal() else 0
        for _, row in self.days.items():
            if row[0] == 0 and row[1] is None:
                row[1] = 0
        if len(self.days) < 350 or any(n is None for _, n in self.days.values()):
            raise ValueError("GitHub public calendar data was incomplete; refusing to publish estimates")
        if any(not 0 <= level <= 4 for level, _ in self.days.values()):
            raise ValueError("Unexpected contribution level")
        return sorted(self.days.items())

def frame(height, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}">'
        f'<rect x="1" y="1" width="958" height="{height-2}" rx="18" fill="{BG}" stroke="{PANEL}"/>'
        f'<g font-family="system-ui,sans-serif">{body}</g></svg>\n'
    )

def label(x, y, value, color=TEXT, size=17, weight=400):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{value}</text>'

def stats(days, profile):
    monthly = defaultdict(int)
    for day, (_, count) in days:
        monthly[day.strftime("%Y-%m")] += count
    values = list(monthly.values())
    max_value = max(1, max(values))
    points = [(388 + i * 533 / (len(values)-1), 187 - value * 113 / max_value) for i, value in enumerate(values)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    months = list(monthly)
    body = (
        '<defs><linearGradient id="fill" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#4cd7ba" stop-opacity=".65"/><stop offset="1" stop-color="#4cd7ba" stop-opacity=".08"/></linearGradient></defs>'
        + label(35, 48, "H A R S H I T  /  G I T H U B", MINT, 15, 700)
        + label(35, 104, f"{sum(values):,}", TEXT, 40, 700)
        + label(35, 129, "public contributions shown", MUTED)
        + label(35, 172, f"{int(profile['public_repos'])} public repositories", TEXT, 20, 650)
        + label(35, 204, f"Member since {int(profile['created_at'][:4])}", MUTED)
        + label(388, 48, "MONTHLY CONTRIBUTIONS · LAST YEAR", MUTED, 14, 700)
        + "".join(f'<path d="M388 {y}H921" stroke="{PANEL}" stroke-dasharray="4 5"/>' for y in (74,112,150,187))
        + f'<polygon points="388,187 {line} 921,187" fill="url(#fill)"/>'
        + f'<polyline points="{line}" fill="none" stroke="{MINT}" stroke-width="3" stroke-linejoin="round"/>'
        + "".join(label(points[i][0]-4, 217, months[i][2:], MUTED, 12) for i in range(0,len(months),3) if points[i][0] < 910)
    )
    return frame(241, body)

def grid(days):
    start = days[0][0]
    offset = (start.weekday() + 1) % 7
    cells = []
    max_col = 0
    for day, (level, _) in days:
        index = offset + (day-start).days
        col, row = divmod(index, 7)
        max_col = max(max_col, col)
        cells.append(f'<rect x="{30 + 17 * col}" y="{56 + 17 * row}" width="13" height="13" rx="3" fill="{PALETTE[level]}"/>')
    route = []
    for col in range(max_col+1):
        rows = range(7) if col % 2 == 0 else range(6,-1,-1)
        route.extend((36.5 + 17 * col, 62.5 + 17 * row) for row in rows)
    path = "M" + " L".join(f"{x},{y}" for x, y in route)
    body = (
        '<style>@media (prefers-reduced-motion:reduce){#snake{display:none}}</style>'
        + label(30, 31, "CONTRIBUTION TRAIL", MINT, 16, 700)
        + "".join(cells)
        + '<g id="snake">'
        + "".join(f'<circle r="{radius}" fill="#d1a3ff" opacity="{opacity}"><animateMotion path="{path}" dur="50s" begin="{delay}s" repeatCount="indefinite"/></circle>'
                  for radius, opacity, delay in [(4,.35,.56),(4.3,.5,.42),(4.6,.7,.28),(5,.85,.14),(6,1,0)])
        + "</g>"
        + label(30, 207, f"{days[0][0]:%b %Y} – {days[-1][0]:%b %Y}", MUTED, 15)
        + label(765, 207, "Less", MUTED, 13)
        + "".join(f'<rect x="{800+17*i}" y="195" width="13" height="13" rx="3" fill="{color}"/>' for i,color in enumerate(PALETTE))
        + label(892, 207, "More", MUTED, 13)
    )
    return frame(231, body)

if __name__ == "__main__":
    parser = Calendar()
    parser.feed(fetch(f"https://github.com/users/{USER}/contributions"))
    days = parser.finish()
    profile = json.loads(fetch(f"https://api.github.com/users/{USER}"))
    stats_svg, calendar_svg = stats(days, profile), grid(days)
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / "github-stats.svg").write_text(stats_svg, encoding="utf-8")
    (ASSETS / "contribution-trail.svg").write_text(calendar_svg, encoding="utf-8")
    print(f"Built both cards from {len(days)} dates")
