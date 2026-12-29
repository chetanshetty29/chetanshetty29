"""Draw Chetan's GitHub header from a year of public contribution counts.

An original Python rendering inspired by the Singularity design in
https://github.com/Dr-At0mic/README-Templates. No external fonts or scripts.
"""
import math
import random
from html import escape


def render(counts):
    """Return standalone SVG. Every point on the disk represents one day."""
    if not counts or not all(isinstance(n, int) and n >= 0 for n in counts):
        raise ValueError("Expected daily contribution counts")
    rng = random.Random(29)
    stars = []
    for _ in range(245):
        x, y = rng.randrange(1080), rng.randrange(334)
        if 28 < x < 575 and 33 < y < 286:
            continue
        stars.append(f'<circle cx="{x}" cy="{y}" r="{rng.uniform(.3, 1.45):.1f}" opacity="{rng.uniform(.1,.8):.2f}"/>')

    bands = [[], [], []]
    maximum = max(1, max(counts))
    for index, value in enumerate(counts):
        # A golden angle separates consecutive dates even for sparse calendars.
        angle = index * math.pi * (3 - math.sqrt(5))
        strength = math.sqrt(value / maximum)
        radius = rng.uniform(115, 232) if not value else 195 - 70 * strength
        x, y = radius * math.cos(angle), radius * math.sin(angle)
        size = rng.uniform(.85, 2.2) if not value else 2.8 + 2.5 * strength
        opacity = rng.uniform(.2, .64) if not value else .72 + .28 * strength
        color = "#b0ecff" if not value else "#ffffff"
        band = 0 if radius < 150 else 1 if radius < 190 else 2
        bands[band].append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{size:.1f}" fill="{color}" opacity="{opacity:.2f}"/>')
    particles = "".join(f'<g class="orbit" style="animation-duration:{sec}s">{"".join(points)}</g>'
                        for sec, points in zip([22, 34, 53], bands))
    rings = []
    for i in range(50):
        r = 92 + i * 2.95
        hue = rng.choice(["#62e9ff", "#bceeff", "#416ff7", "#988bfa"])
        rings.append(f'<ellipse rx="{r:.1f}" ry="{r * .195:.1f}" stroke="{hue}" stroke-width="{rng.uniform(.3,1.5):.2f}" opacity="{rng.uniform(.08,.38):.2f}"/>')

    phrases = ["Building backends in Python", "Exploring algorithms", "Learning how AI works", "Following tech as it evolves"]
    lines = "".join(
        f'<text x="0" y="32" class="line line{i}" style="animation-delay:{5*i}s">{escape(phrase)}<tspan fill="#53ecff">_</tspan></text>'
        for i, phrase in enumerate(phrases)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 334" width="1080" height="334" role="img" aria-labelledby="name desc">
<title id="name">Chetan Shetty · Tech enthusiast</title>
<desc id="desc">A black hole surrounded by {len(counts)} orbiting points, one for each day in my GitHub calendar. More contributions make a point brighter.</desc>
<defs>
  <linearGradient id="sky" x2="1" y2=".35"><stop stop-color="#060e20"/><stop offset=".57" stop-color="#091731"/><stop offset="1" stop-color="#060918"/></linearGradient>
  <radialGradient id="light"><stop stop-color="#8cfaff"/><stop offset=".3" stop-color="#27aefa" stop-opacity=".7"/><stop offset=".68" stop-color="#2359ee" stop-opacity=".33"/><stop offset="1" stop-color="#0a3eb2" stop-opacity="0"/></radialGradient>
  <linearGradient id="ice" x2="1" y2="0"><stop stop-color="#4370fb" stop-opacity=".2"/><stop offset=".2" stop-color="#2dddfd"/><stop offset=".42" stop-color="#f2ffff"/><stop offset=".72" stop-color="#69caff"/><stop offset="1" stop-color="#977bff" stop-opacity=".15"/></linearGradient>
  <linearGradient id="horizon" x2=".3" y2="1"><stop stop-color="#ebffff"/><stop offset=".3" stop-color="#30dfff"/><stop offset=".65" stop-color="#5d85ec"/><stop offset="1" stop-color="#0c1a33"/></linearGradient>
  <filter id="blur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="7"/></filter>
  <clipPath id="panel"><rect width="1080" height="334" rx="22"/></clipPath>
  <clipPath id="front"><rect x="-300" y="0" width="600" height="92"/></clipPath>
  <clipPath id="visible-disk"><path d="M-270-65H-81V0H81V-65H270V65H-270Z"/></clipPath>
  <clipPath id="reveal"><rect class="type" width="517" height="52"/></clipPath>
  <style>
    .orbit {{animation:travel 34s linear infinite}}
    .type {{animation:typing 5s steps(30,end) infinite}}
    .line {{opacity:0;animation:cycle 20s linear infinite}}
    .line0 {{opacity:1}}
    @keyframes travel {{to{{transform:rotate(360deg)}}}}
    @keyframes typing {{0%{{transform:scaleX(0)}}43%,90%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}
    @keyframes cycle {{0%,24.99%{{opacity:1}}25%,100%{{opacity:0}}}}
    @media(prefers-reduced-motion:reduce) {{.orbit,.type,.line {{animation:none}}}}
  </style>
</defs>
<g clip-path="url(#panel)">
<rect width="1080" height="334" fill="url(#sky)"/>
<ellipse cx="811" cy="166" rx="356" ry="249" fill="url(#light)" opacity=".72"/>
<g fill="#c4e8ff">{"".join(stars)}</g>
<g transform="translate(810 166) rotate(-14)">
  <ellipse rx="272" ry="79" fill="url(#light)"/>
  <g fill="none">{"".join(rings)}</g>
  <g stroke="url(#ice)" fill="none">
    <ellipse rx="199" ry="34" stroke-width="14" filter="url(#blur)"/>
    <ellipse rx="212" ry="36" stroke-width="2.4"/>
    <ellipse rx="165" ry="30" stroke-width="3"/>
    <ellipse rx="138" ry="26" stroke-width="1.8"/>
  </g>
  <g fill="none" stroke="url(#horizon)">
    <circle r="88" stroke-width="14" filter="url(#blur)"/>
    <circle r="98" stroke-width=".8" opacity=".8"/>
    <circle r="92" stroke-width="1.6"/>
    <circle r="87" stroke-width="4.2"/>
    <circle r="82" stroke-width="2"/>
  </g>
  <circle r="80" fill="#02040c"/>
  <g clip-path="url(#front)" fill="none" stroke="url(#ice)">
    <ellipse rx="200" ry="27" stroke-width="26" filter="url(#blur)"/>
    <ellipse rx="224" ry="36" stroke-width="1.3"/>
    <ellipse rx="195" ry="32" stroke-width="3"/>
    <ellipse rx="181" ry="29" stroke-width="6"/>
    <ellipse rx="176" ry="28" stroke-width="2.4" stroke="#e2feff"/>
    <ellipse rx="158" ry="24" stroke-width="2"/>
    <ellipse rx="142" ry="21" stroke-width="1"/>
  </g>
  <g clip-path="url(#visible-disk)"><g transform="scale(1 .2)">{particles}</g></g>
</g>
<g font-family="Consolas, 'DejaVu Sans Mono', monospace">
  <path d="M51 66l9 9-9 9m17 0h13" stroke="#66efff" fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="101" y="82" font-size="21" letter-spacing="3.8" fill="#66efff">TECH ENTHUSIAST</text>
  <text x="45" y="184" font-family="'Segoe UI',Arial,sans-serif" font-size="76" font-weight="700" letter-spacing="-3.6" fill="#f3f8ff">Chetan Shetty<tspan fill="#62efff">.</tspan></text>
  <g transform="translate(51 220)" font-size="27" fill="#bcdbff" clip-path="url(#reveal)">{lines}</g>
</g>
</g></svg>"""
