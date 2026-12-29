"""Build a small, public-data-only GitHub dashboard with the standard library."""
import json
import os
from collections import Counter
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

from hero import render

owner = "chetanshetty29"
out = Path("assets")
out.mkdir(exist_ok=True)


def api(path, query=None):
    body = json.dumps({"query": query}).encode() if query else None
    headers = {"Authorization": "Bearer " + os.environ["GH_TOKEN"],
               "User-Agent": "profile-dashboard"}
    with urlopen(Request("https://api.github.com/" + path, body, headers), timeout=30) as response:
        return json.load(response)


calendar = api("graphql", """{
  user(login:"chetanshetty29") {
    contributionsCollection { contributionCalendar {
      weeks { contributionDays { date contributionCount } }
    } }
  }
}""")["data"]["user"]["contributionsCollection"]["contributionCalendar"]
days = [day for week in calendar["weeks"] for day in week["contributionDays"]][-365:]
counts = [d["contributionCount"] for d in days]
assert counts
(out / "header.svg").write_text(render(counts), encoding="utf-8")
languages = Counter()
repos = 0
page = 1
while True:
    batch = api(f"users/{owner}/repos?type=owner&per_page=100&page={page}")
    for repo in batch:
        if repo["private"] or repo["fork"] or repo["name"] == owner:
            continue
        repos += 1
        languages.update(api(f"repos/{owner}/{repo['name']}/languages"))
    if len(batch) < 100:
        break
    page += 1

parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 222" width="900" height="222">',
         '<rect width="900" height="222" rx="16" fill="#0b1525"/>',
         '<path d="M440 26v170" stroke="#243750"/>']


def label(x, y, value, size=16, color="#c6d6ea", weight=500):
    parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{weight}">{escape(str(value))}</text>')


cyan = "#54e6f4"
label(28, 37, "GITHUB ACTIVITY", 15, cyan, 700)
label(28, 92, sum(counts), 40, "#ffffff", 700)
label(242, 92, sum(c > 0 for c in counts), 40, "#ffffff", 700)
label(28, 117, "Contributions")
label(242, 117, "Active days")
for i in range(52):
    value = sum(counts[-364+i*7:-357+i*7 or None])
    h = min(35, 2 + value**0.5 * 4)
    parts.append(f'<rect x="{28+7.25*i}" y="{167-h}" width="5" height="{h}" rx="2" fill="{"#329eff" if value else "#344661"}"/>')
label(28, 199, f'{days[0]["date"]}   –   {days[-1]["date"]}', 15)
label(470, 37, "LANGUAGES BY CODE SIZE", 15, cyan, 700)
for i, (lang, size) in enumerate(languages.most_common(4)):
    y = 68 + 31*i
    share = size / sum(languages.values())
    label(470, y, lang, 15)
    label(800, y, f"{share:.1%}", 15)
    for w, color in [(160, "#21314a"), (160*share, [cyan,"#499ffa","#998afa","#59c9aa"][i])]:
        parts.append(f'<rect x="624" y="{y-10}" width="{w}" height="8" rx="4" fill="{color}"/>')
label(470, 199, f"Public projects: {repos} · excludes forks & profile", 14)
parts.append("</svg>")
(out / "activity.svg").write_text("\n".join(parts), encoding="utf-8")
