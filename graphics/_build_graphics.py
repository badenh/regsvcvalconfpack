"""Build the two SVGs embedded in analysis-writeup.md.

Hand-rolled, no mapping-library dependency. Equirectangular projection.
Run from the repo root:

    python3 graphics/_build_graphics.py
"""

from __future__ import annotations

import html
from pathlib import Path

OUT = Path(__file__).parent

# --- shared style ---
STYLE = """
.ocean { fill: #e8eef4; }
.land  { fill: #cfd6de; stroke: #a9b2bc; stroke-width: 0.5; }
.grid  { fill: none; stroke: #c9d0d8; stroke-width: 0.3; stroke-dasharray: 2 3; }
.frame { fill: none; stroke: #8995a3; stroke-width: 0.8; }
.pin   { stroke: white; stroke-width: 1.2; }
.pin-green  { fill: #2e8b57; }
.pin-amber  { fill: #d68e2a; }
.pin-red    { fill: #b23a3a; }
.label { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; font-size: 10px; fill: #222; }
.label-light { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; font-size: 10px; fill: #555; }
.title { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; font-size: 14px; fill: #111; font-weight: 600; }
.axis  { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif; font-size: 10px; fill: #444; }
.bar-green { fill: #2e8b57; }
.bar-amber { fill: #d68e2a; }
.bar-red   { fill: #b23a3a; }
.gridline  { stroke: #d6dce4; stroke-width: 0.6; }
.legend-box { fill: white; stroke: #a9b2bc; stroke-width: 0.5; }
"""


# --- world map: schematic equirectangular, continents as simplified polygons ---
# Coordinates are approximate - intent is recognisable, not cartographic.
# Equirectangular: x = (lon + 180) * W/360, y = (90 - lat) * H/180

MAP_W, MAP_H = 1000, 500


def ll(lon: float, lat: float) -> tuple[float, float]:
    return (lon + 180) * MAP_W / 360.0, (90 - lat) * MAP_H / 180.0


# Hand-drafted continent outlines. Rough but recognisable.
# Each is a list of (lon, lat) vertices, projected on output.
CONTINENTS: list[list[tuple[float, float]]] = [
    # North America
    [(-168,66),(-157,71),(-141,70),(-128,70),(-105,73),(-80,75),(-60,83),(-27,83),
     (-20,74),(-50,68),(-65,61),(-55,52),(-60,47),(-70,42),(-75,36),(-82,25),
     (-97,18),(-105,21),(-110,24),(-115,32),(-125,39),(-124,48),(-130,54),
     (-152,58),(-168,66)],
    # Central America + Caribbean
    [(-105,21),(-95,16),(-83,9),(-78,8),(-82,15),(-88,16),(-97,18),(-105,21)],
    # South America
    [(-82,8),(-76,12),(-62,11),(-52,5),(-35,-5),(-35,-18),(-42,-23),(-52,-35),
     (-58,-39),(-66,-55),(-73,-54),(-75,-46),(-72,-40),(-71,-18),(-78,-5),
     (-80,0),(-82,8)],
    # Greenland
    [(-55,60),(-45,60),(-20,64),(-14,72),(-18,82),(-45,82),(-55,76),(-55,60)],
    # Europe (west + central)
    [(-10,43),(-3,37),(5,43),(12,45),(20,40),(28,36),(30,45),(35,52),(40,60),
     (30,66),(20,70),(10,65),(5,58),(-8,55),(-10,50),(-10,43)],
    # Scandinavia + Baltic (merged into Europe polygon above approx; add Fennoscandia loop)
    # Africa
    [(-17,35),(-6,33),(10,36),(23,32),(35,30),(42,12),(51,12),(43,-2),(39,-15),
     (33,-26),(25,-33),(18,-34),(14,-25),(13,-10),(8,2),(-8,5),(-12,10),(-17,20),
     (-17,35)],
    # Middle East + Arabia
    [(35,38),(45,40),(55,37),(57,25),(52,16),(43,12),(35,30),(35,38)],
    # Russia / N Asia (broad strip)
    [(27,60),(50,56),(80,56),(110,55),(135,54),(170,65),(180,70),(180,78),
     (140,78),(90,78),(50,75),(30,70),(27,60)],
    # India subcontinent
    [(60,36),(75,36),(80,30),(90,28),(94,22),(92,15),(82,8),(75,8),(68,21),
     (62,25),(60,36)],
    # SE Asia + mainland
    [(92,28),(98,28),(105,26),(110,22),(109,13),(104,8),(98,10),(94,15),(92,22),
     (92,28)],
    # China + Korea + Japan
    [(80,48),(110,48),(130,46),(142,46),(146,40),(140,33),(128,32),(120,30),
     (112,22),(104,22),(100,28),(90,32),(80,40),(80,48)],
    # Indonesia (broad)
    [(95,5),(105,2),(118,-2),(130,-5),(140,-4),(141,-10),(130,-11),(118,-8),
     (108,-7),(100,-3),(95,5)],
    # Philippines
    [(119,18),(122,18),(126,14),(126,6),(122,5),(120,10),(119,18)],
    # Australia
    [(113,-22),(120,-20),(130,-12),(140,-11),(144,-14),(152,-25),(153,-28),
     (150,-37),(140,-38),(130,-32),(118,-35),(113,-30),(113,-22)],
    # Tasmania
    [(144,-41),(148,-41),(148,-44),(144,-44),(144,-41)],
    # New Zealand (two islands approx)
    [(172,-34),(175,-37),(178,-38),(177,-42),(168,-46),(166,-45),(172,-34)],
    # Antarctica (clipping top edge)
    [(-180,-60),(-120,-70),(-50,-72),(0,-70),(60,-67),(140,-66),(180,-70),
     (180,-85),(-180,-85),(-180,-60)],
]


def svg_continents() -> str:
    paths = []
    for coords in CONTINENTS:
        pts = [ll(lon, lat) for lon, lat in coords]
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
        paths.append(f'<path class="land" d="{d}" />')
    return "\n".join(paths)


# --- pin data ---
# score_band: 'green' >= 90, 'amber' 60..89, 'red' < 60
PINS = [
    # (lon, lat, label_lines, region_code, band, label_dx, label_dy, label_anchor)
    (103.8,  1.3,  ["SG — MAS/ABS", "ap-southeast-1"],      "SG",  "green",  8,   0, "start"),
    ( 72.9, 19.0,  ["IN Mumbai — RBI",    "ap-south-1"],    "IN1", "green",  8, -10, "start"),
    ( 78.5, 17.4,  ["IN Hyderabad — RBI", "ap-south-2"],    "IN2", "amber",  8,  12, "start"),
    (151.2,-33.9,  ["AU Sydney — APRA/ACSC",   "ap-southeast-2"], "AU2", "green", -10,  0, "end"),
    (144.9,-37.8,  ["AU Melbourne — APRA",     "ap-southeast-4"], "AU4", "amber", -10, 14, "end"),
    (174.8,-36.8,  ["NZ Auckland — NZISM",     "ap-southeast-6"], "NZ",  "red",   -10,  0, "end"),
    (101.7,  3.1,  ["MY — BNM-RMiT",           "ap-southeast-5"], "MY",  "red",     8, 14, "start"),
    ( -0.1, 51.5,  ["UK — NCSC",               "eu-west-2"],      "UK",  "green",  -8, -4, "end"),
    (  8.7, 50.1,  ["DE — C5",                 "eu-central-1"],   "DE",  "green",   8, 10, "start"),
    ( -0.9, 41.6,  ["ES — CCN-ENS",            "eu-south-2"],     "ES",  "amber",  -8, 14, "end"),
    (-73.6, 45.5,  ["CA Montreal — CCCS",      "ca-central-1"],   "CAc", "green",   8, -4, "start"),
    (-114.1,51.0,  ["CA Calgary — CCCS",       "ca-west-1"],      "CAw", "red",    -8, -4, "end"),
    ( -78.5,38.0,  ["US — FFIEC/HIPAA/CISA/NERC-CIP", "us-east-1 + us-east-2 + us-west-1 + us-west-2"], "US",  "green", 8, 24, "start"),
    ( -82.9,40.4,  [],                                                                                 "US2", "green",  0,  0, "start"),
    (-122.0,37.4,  [],                                                                                 "US3", "green",  0,  0, "start"),
    (-122.7,45.5,  [],                                                                                 "US4", "green",  0,  0, "start"),
    ( 100.5, 13.75,["TH — NBC-TRMG (KH)", "ap-southeast-7"],                                           "TH",  "amber",   8, 14, "start"),
    ( 126.9, 37.5, ["KR — KISMS",          "ap-northeast-2"],                                          "KR",  "green",   8,  0, "start"),
]


def svg_pins() -> str:
    out = []
    for lon, lat, lines, code, band, dx, dy, anchor in PINS:
        cx, cy = ll(lon, lat)
        out.append(f'<circle class="pin pin-{band}" cx="{cx:.1f}" cy="{cy:.1f}" r="5" />')
        for i, ln in enumerate(lines):
            tx = cx + dx
            ty = cy + dy + i * 11
            cls = "label" if i == 0 else "label-light"
            out.append(
                f'<text class="{cls}" x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}">{html.escape(ln)}</text>'
            )
    return "\n".join(out)


def svg_gridlines() -> str:
    lines = []
    for lon in range(-150, 180, 30):
        x = (lon + 180) * MAP_W / 360.0
        lines.append(f'<line class="grid" x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{MAP_H}" />')
    for lat in range(-60, 90, 30):
        y = (90 - lat) * MAP_H / 180.0
        lines.append(f'<line class="grid" x1="0" y1="{y:.1f}" x2="{MAP_W}" y2="{y:.1f}" />')
    # Equator slightly stronger
    y_eq = (90 - 0) * MAP_H / 180.0
    lines.append(f'<line stroke="#a9b2bc" stroke-width="0.5" x1="0" y1="{y_eq:.1f}" x2="{MAP_W}" y2="{y_eq:.1f}" />')
    return "\n".join(lines)


def svg_legend_map() -> str:
    x0, y0 = 20, MAP_H - 70
    return f"""
<g transform="translate({x0},{y0})">
  <rect class="legend-box" x="0" y="0" width="200" height="56" rx="4" />
  <text class="label" x="10" y="16">% of pack rules deployable</text>
  <circle class="pin pin-green" cx="18" cy="32" r="5" />
  <text class="label-light" x="28" y="36">≥ 90% — default region</text>
  <circle class="pin pin-amber" cx="18" cy="48" r="5" />
  <text class="label-light" x="28" y="52">60-89% — mid</text>
  <circle class="pin pin-red" cx="140" cy="48" r="5" />
  <text class="label-light" x="150" y="52">&lt; 60% — low</text>
</g>
"""


def build_map() -> None:
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {MAP_W} {MAP_H}" width="100%" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Jurisdictional Conformance Pack to AWS region pairings, projected on a schematic world map.">
<style>{STYLE}</style>
<rect class="ocean" x="0" y="0" width="{MAP_W}" height="{MAP_H}" />
{svg_gridlines()}
{svg_continents()}
<rect class="frame" x="0" y="0" width="{MAP_W}" height="{MAP_H}" />
<text class="title" x="20" y="24">Jurisdictional packs × AWS regions tested</text>
{svg_pins()}
{svg_legend_map()}
</svg>
"""
    (OUT / "map-pack-region-pairs.svg").write_text(svg)


# --- scoreboard bar chart ---
# One bar per (pack, region) pair. Label: "<pack> × <region>".
# Ordered descending by %-clean. Excludes the cross-jurisdictional
# MAS-TRMG @ ap-southeast-5 run (not in the writeup's table either).
SCOREBOARD_RAW = [
    # (pack_label, region, pct)
    ("ACSC-ISM-Part2",             "ap-southeast-2", 100),
    ("FFIEC",                      "us-east-1",       99),
    ("FFIEC",                      "us-east-2",       99),
    ("FFIEC",                      "us-west-1",       99),
    ("FFIEC",                      "us-west-2",       99),
    ("MAS-TRMG",                   "ap-southeast-1",  98),
    ("APRA-CPG-234",               "ap-southeast-2",  98),
    ("ACSC-Essential8",            "ap-southeast-2",  98),
    ("RBI-MasterDirection",        "ap-south-1",      98),
    ("RBI-Basic-Cyber-Security",   "ap-south-1",      98),
    ("NCSC-CAF",                   "eu-west-2",       98),
    ("NCSC-CloudSec-Principles",   "eu-west-2",       98),
    ("Germany-C5",                 "eu-central-1",    98),
    ("CCCS-Medium",                "ca-central-1",    98),
    ("KISMS",                      "ap-northeast-2",  97),
    ("NBC-TRMG",                   "ap-southeast-1",  97),
    ("CISA-Cyber-Essentials",      "us-east-1",       98),
    ("CISA-Cyber-Essentials",      "us-east-2",       98),
    ("CISA-Cyber-Essentials",      "us-west-1",       98),
    ("CISA-Cyber-Essentials",      "us-west-2",       98),
    ("NERC-CIP",                   "us-east-1",       98),
    ("NERC-CIP",                   "us-east-2",       98),
    ("NERC-CIP",                   "us-west-1",       98),
    ("NERC-CIP",                   "us-west-2",       98),
    ("MAS-Notice-655",             "ap-southeast-1",  97),
    ("ABS-CCIGv2-Material",        "ap-southeast-1",  97),
    ("HIPAA-Security",             "us-east-1",       97),
    ("HIPAA-Security",             "us-east-2",       97),
    ("HIPAA-Security",             "us-west-1",       97),
    ("HIPAA-Security",             "us-west-2",       97),
    ("ACSC-ISM-Part1",             "ap-southeast-2",  96),
    ("APRA-CPG-234",               "ap-southeast-4",  76),
    ("NBC-TRMG",                   "ap-southeast-7",  72),
    ("RBI-MasterDirection",        "ap-south-2",      67),
    ("RBI-Basic-Cyber-Security",   "ap-south-2",      67),
    ("CCN-ENS-Low",                "eu-south-2",      64),
    ("CCN-ENS-Medium",             "eu-south-2",      62),
    ("CCN-ENS-High",               "eu-south-2",      62),
    ("CCCS-Medium",                "ca-west-1",       58),
    ("NBC-TRMG",                   "ap-southeast-5",  56),
    ("BNM-RMiT",                   "ap-southeast-5",  55),
    ("NZISM-Foundation",           "ap-southeast-6",  47),
    ("NZISM-Extension",            "ap-southeast-6",  33),
]


def _band(pct: int) -> str:
    if pct >= 90:
        return "green"
    if pct >= 60:
        return "amber"
    return "red"


REGION_LOCATION = {
    "ap-southeast-1": ("Singapore", "SG"),
    "ap-southeast-2": ("Sydney", "AU"),
    "ap-southeast-4": ("Melbourne", "AU"),
    "ap-southeast-5": ("Kuala Lumpur", "MY"),
    "ap-southeast-6": ("Auckland", "NZ"),
    "ap-south-1":     ("Mumbai", "IN"),
    "ap-south-2":     ("Hyderabad", "IN"),
    "eu-west-2":      ("London", "UK"),
    "eu-south-2":     ("Zaragoza", "ES"),
    "eu-central-1":   ("Frankfurt", "DE"),
    "ca-central-1":   ("Montreal", "CA"),
    "ca-west-1":      ("Calgary", "CA"),
    "us-east-1":      ("N. Virginia", "US"),
    "us-east-2":      ("Ohio", "US"),
    "us-west-1":      ("N. California", "US"),
    "us-west-2":      ("Oregon", "US"),
}


def _region_label(code: str) -> str:
    city, country = REGION_LOCATION.get(code, ("?", "?"))
    return f"{code} ({city}, {country})"


US_REGIONS = {"us-east-1", "us-east-2", "us-west-1", "us-west-2"}


def _build_rows(raw):
    return [
        (f"{pack} × {_region_label(region)}", pct, _band(pct))
        for pack, region, pct in raw
    ]


SCOREBOARD_NONUS = _build_rows([r for r in SCOREBOARD_RAW if r[1] not in US_REGIONS])
SCOREBOARD_US    = _build_rows([r for r in SCOREBOARD_RAW if r[1] in US_REGIONS])


def _render_scoreboard(rows, title: str, out_name: str) -> None:
    W = 1200
    LEFT = 460
    RIGHT = 60
    TOP = 48
    BOTTOM = 44
    ROW_H = 20
    H = TOP + BOTTOM + len(rows) * ROW_H
    plot_w = W - LEFT - RIGHT

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Horizontal bar chart: percentage of rules deployable, per pack and region pairing.">',
        f'<style>{STYLE}</style>',
        f'<rect fill="white" x="0" y="0" width="{W}" height="{H}" />',
        f'<text class="title" x="20" y="24">{html.escape(title)}</text>',
    ]

    for pct in (0, 25, 50, 75, 100):
        x = LEFT + plot_w * pct / 100.0
        parts.append(f'<line class="gridline" x1="{x:.1f}" y1="{TOP - 6}" x2="{x:.1f}" y2="{H - BOTTOM + 4}" />')
        parts.append(f'<text class="axis" x="{x:.1f}" y="{H - BOTTOM + 18}" text-anchor="middle">{pct}%</text>')

    for i, (label, pct, band) in enumerate(rows):
        y = TOP + i * ROW_H + 4
        bar_h = ROW_H - 10
        bar_w = plot_w * pct / 100.0
        parts.append(
            f'<text class="axis" x="{LEFT - 10:.1f}" y="{y + bar_h - 3:.1f}" text-anchor="end">{html.escape(label)}</text>'
        )
        parts.append(
            f'<rect class="bar-{band}" x="{LEFT}" y="{y:.1f}" width="{bar_w:.1f}" height="{bar_h}" rx="2" />'
        )
        parts.append(
            f'<text class="axis" x="{LEFT + bar_w + 6:.1f}" y="{y + bar_h - 3:.1f}">{pct}%</text>'
        )

    lg_x = W - 300
    lg_y = H - 28
    parts.append(f'<g transform="translate({lg_x},{lg_y})">')
    parts.append('<rect class="bar-green" x="0"   y="0" width="12" height="12" rx="2" />')
    parts.append('<text class="axis" x="18" y="10">≥ 90% (default region)</text>')
    parts.append('<rect class="bar-amber" x="130" y="0" width="12" height="12" rx="2" />')
    parts.append('<text class="axis" x="148" y="10">60-89%</text>')
    parts.append('<rect class="bar-red"   x="215" y="0" width="12" height="12" rx="2" />')
    parts.append('<text class="axis" x="233" y="10">&lt; 60%</text>')
    parts.append('</g>')

    parts.append('</svg>')
    (OUT / out_name).write_text("\n".join(parts))


def build_scoreboard() -> None:
    _render_scoreboard(
        SCOREBOARD_NONUS,
        "% of pack rules deployable in the paired AWS region (non-US packs)",
        "scoreboard-nonus.svg",
    )
    _render_scoreboard(
        SCOREBOARD_US,
        "% of pack rules deployable in the paired AWS region (US packs)",
        "scoreboard-us.svg",
    )


if __name__ == "__main__":
    build_map()
    build_scoreboard()
    print("wrote", OUT / "map-pack-region-pairs.svg")
    print("wrote", OUT / "scoreboard-nonus.svg")
    print("wrote", OUT / "scoreboard-us.svg")
