#!/usr/bin/env python3
"""Generate crisp SVG figures for The "Pro Enough" Guide to Astronomy & Astrophotography.

Run with:
  MPLCONFIGDIR=/tmp/mpl /Users/sam/.local/bin/uv run --offline --no-project \
    --with matplotlib --with numpy python figures/make_figures.py
"""
from __future__ import annotations

import html
import math
import xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent

FONT = "Helvetica, Arial, sans-serif"
INK = "#0f172a"
SLATE = "#475569"
MUTED = "#94a3b8"
BORDER = "#cbd5e1"
BG_LIGHT = "#f8fafc"
BLUE = "#2563eb"
BLUE_LIGHT = "#dbeafe"
RED = "#dc2626"
RED_LIGHT = "#fee2e2"
GREEN = "#16a34a"
GREEN_LIGHT = "#dcfce7"
AMBER = "#d97706"
AMBER_LIGHT = "#fef3c7"
INDIGO = "#4f46e5"
SKY_DARK = "#0b132b"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def svg_wrap(w: int, h: int, body: str, defs: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" style="background:#ffffff;font-family:{FONT};">\n'
        f'<defs>{defs}</defs>\n'
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>\n'
        f'{body}\n</svg>\n'
    )


def make_fig01_celestial_mounts() -> None:
    """Figure 1: Alt-Azimuth vs. Equatorial Mount Axes & Field Rotation."""
    defs = """
    <marker id="arr-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563eb"/>
    </marker>
    <marker id="arr-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626"/>
    </marker>
    <marker id="arr-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#16a34a"/>
    </marker>
    """
    body = f"""
    <!-- Left panel: Alt-Azimuth Mount -->
    <rect x="14" y="14" width="338" height="312" rx="10" fill="{BG_LIGHT}" stroke="{BORDER}" stroke-width="1.2"/>
    <text x="183" y="38" text-anchor="middle" font-size="14" font-weight="700" fill="{INK}">Alt-Azimuth Mount (Up/Down, Left/Right)</text>
    <text x="183" y="55" text-anchor="middle" font-size="11" fill="{SLATE}">Tracks in stair-steps; frame rotates over time</text>

    <!-- Horizon ground -->
    <line x1="40" y1="228" x2="326" y2="228" stroke="{SLATE}" stroke-width="1.5"/>
    <text x="56" y="243" font-size="10.5" fill="{SLATE}">Local Horizon (0°)</text>

    <!-- Sky arc -->
    <path d="M 62 212 Q 183 84 304 198" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5,4"/>
    <text x="278" y="140" font-size="10" fill="{SLATE}" text-anchor="middle">Star arc</text>

    <!-- Tripod & vertical axis -->
    <line x1="183" y1="228" x2="183" y2="115" stroke="{BLUE}" stroke-width="2.2" marker-end="url(#arr-b)"/>
    <text x="190" y="110" font-size="10.5" font-weight="600" fill="{BLUE}">Zenith (Azimuth axis)</text>
    <ellipse cx="183" cy="212" rx="34" ry="9" fill="none" stroke="{BLUE}" stroke-width="1.5"/>
    <path d="M 158 219 L 152 213 L 160 210" fill="none" stroke="{BLUE}" stroke-width="1.5"/>
    <text x="224" y="216" font-size="10" fill="{BLUE}">Azimuth</text>

    <!-- Scope tube tilted -->
    <g transform="translate(183,182) rotate(-38)">
      <rect x="-12" y="-34" width="24" height="58" rx="4" fill="#e2e8f0" stroke="{INK}" stroke-width="1.6"/>
      <rect x="-14" y="-38" width="28" height="8" rx="2" fill="{INK}"/>
    </g>
    <circle cx="183" cy="182" r="5" fill="{RED}"/>
    <path d="M 142 182 A 41 41 0 0 1 162 146" fill="none" stroke="{RED}" stroke-width="1.6" marker-end="url(#arr-r)"/>
    <text x="98" y="158" font-size="10.5" font-weight="600" fill="{RED}">Altitude</text>

    <!-- Field rotation inset -->
    <rect x="34" y="256" width="298" height="56" rx="6" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>
    <text x="46" y="274" font-size="10.5" font-weight="700" fill="{RED}">Result: Field Rotation</text>
    <text x="46" y="290" font-size="10" fill="{SLATE}">Camera stays level with horizon</text>
    <text x="46" y="303" font-size="10" fill="{SLATE}">while sky tilts — corners blur/crop.</text>
    <g transform="translate(232,284)">
      <rect x="-16" y="-12" width="32" height="24" fill="none" stroke="{SLATE}" stroke-width="1.3"/>
      <circle cx="0" cy="0" r="2.2" fill="{INK}"/>
      <circle cx="10" cy="-6" r="1.8" fill="{RED}"/>
    </g>
    <g transform="translate(274,284) rotate(18)">
      <rect x="-16" y="-12" width="32" height="24" fill="none" stroke="{RED}" stroke-width="1.3" stroke-dasharray="3,2"/>
      <circle cx="0" cy="0" r="2.2" fill="{INK}"/>
      <circle cx="10" cy="-6" r="1.8" fill="{RED}"/>
    </g>
    <g transform="translate(310,284) rotate(36)">
      <rect x="-16" y="-12" width="32" height="24" fill="none" stroke="{RED}" stroke-width="1.3"/>
      <circle cx="0" cy="0" r="2.2" fill="{INK}"/>
      <circle cx="10" cy="-6" r="1.8" fill="{RED}"/>
    </g>

    <!-- Right panel: Equatorial Mount -->
    <rect x="368" y="14" width="338" height="312" rx="10" fill="{BG_LIGHT}" stroke="{BORDER}" stroke-width="1.2"/>
    <text x="537" y="38" text-anchor="middle" font-size="14" font-weight="700" fill="{INK}">Equatorial Mount (Tilted to Earth&apos;s Axis)</text>
    <text x="537" y="55" text-anchor="middle" font-size="11" fill="{SLATE}">One smooth motor turns with Earth; zero rotation</text>

    <!-- Ground -->
    <line x1="394" y1="228" x2="680" y2="228" stroke="{SLATE}" stroke-width="1.5"/>
    <text x="404" y="243" font-size="10.5" fill="{SLATE}">Wedge angle = your latitude</text>

    <!-- Polar axis pointing to Polaris -->
    <line x1="510" y1="228" x2="615" y2="95" stroke="{GREEN}" stroke-width="2.4" marker-end="url(#arr-g)"/>
    <circle cx="622" cy="86" r="4.5" fill="{AMBER}" stroke="{INK}" stroke-width="1"/>
    <text x="630" y="90" font-size="10.5" font-weight="700" fill="{INK}">Polaris</text>
    <text x="630" y="103" font-size="9.5" fill="{SLATE}">(Celestial Pole)</text>

    <!-- Latitude angle arc -->
    <path d="M 555 228 A 45 45 0 0 0 537 192" fill="none" stroke="{AMBER}" stroke-width="1.6"/>
    <text x="562" y="218" font-size="10" font-weight="600" fill="{AMBER}">Latitude</text>

    <!-- RA rotation ring & clean non-overlapping label -->
    <ellipse cx="556" cy="170" rx="28" ry="11" transform="rotate(-52 556 170)" fill="none" stroke="{GREEN}" stroke-width="1.5"/>
    <text x="394" y="90" font-size="10.5" font-weight="700" fill="{GREEN}">RA Axis</text>
    <text x="394" y="103" font-size="9.5" fill="{SLATE}">(1 rev / 23h 56m)</text>
    <line x1="448" y1="96" x2="554" y2="128" stroke="{GREEN}" stroke-width="1" stroke-dasharray="3,2"/>

    <!-- Scope tube + counterweight -->
    <line x1="525" y1="146" x2="588" y2="195" stroke="{INK}" stroke-width="3"/>
    <rect x="576" y="188" width="16" height="12" rx="2" fill="{SLATE}"/>
    <g transform="translate(523,144) rotate(-52)">
      <rect x="-11" y="-30" width="22" height="54" rx="4" fill="#e2e8f0" stroke="{INK}" stroke-width="1.6"/>
      <rect x="-13" y="-34" width="26" height="7" rx="2" fill="{INK}"/>
    </g>
    <text x="598" y="205" font-size="9.5" fill="{SLATE}">Counterweight</text>

    <!-- No field rotation inset -->
    <rect x="388" y="256" width="298" height="56" rx="6" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>
    <text x="400" y="274" font-size="10.5" font-weight="700" fill="{GREEN}">Result: Zero Field Rotation</text>
    <text x="400" y="290" font-size="10" fill="{SLATE}">Camera rolls along the sky arc</text>
    <text x="400" y="303" font-size="10" fill="{SLATE}">— multi-minute subs stay pinpoint.</text>
    <g transform="translate(588,284)">
      <rect x="-16" y="-12" width="32" height="24" fill="none" stroke="{GREEN}" stroke-width="1.4"/>
      <circle cx="0" cy="0" r="2.2" fill="{INK}"/>
      <circle cx="10" cy="-6" r="1.8" fill="{GREEN}"/>
    </g>
    <g transform="translate(630,284)">
      <rect x="-16" y="-12" width="32" height="24" fill="none" stroke="{GREEN}" stroke-width="1.4"/>
      <circle cx="0" cy="0" r="2.2" fill="{INK}"/>
      <circle cx="10" cy="-6" r="1.8" fill="{GREEN}"/>
    </g>
    <g transform="translate(668,284)">
      <rect x="-16" y="-12" width="32" height="24" fill="none" stroke="{GREEN}" stroke-width="1.4"/>
      <circle cx="0" cy="0" r="2.2" fill="{INK}"/>
      <circle cx="10" cy="-6" r="1.8" fill="{GREEN}"/>
    </g>
    """
    (OUT / "fig01_celestial_mounts.svg").write_text(svg_wrap(720, 340, body, defs))


def make_fig02_bortle_scale() -> None:
    """Figure 2: The Bortle Dark-Sky Scale (Classes 1 to 9)."""
    classes = [
        ("1", "Excellent Dark", "#050914", "Milky Way casts shadows; M33 naked eye"),
        ("2", "Typical Dark", "#0b132b", "Airglow visible; rich Milky Way dust lanes"),
        ("3", "Rural Sky", "#112042", "Low light domes on horizon; M31 obvious"),
        ("4", "Rural / Suburb", "#1b3360", "Milky Way clear overhead; great imaging"),
        ("5", "Suburban", "#2a4a7f", "Milky Way washed out near horizon"),
        ("6", "Bright Suburb", "#3e6299", "Zenith gray-blue; dual-band shines here"),
        ("7", "Suburb / City", "#587ab0", "Milky Way invisible; planets & bright DSOs"),
        ("8", "City Sky", "#7b96c2", "Only main constellations; Moon & planets"),
        ("9", "Inner City", "#a5b8d6", "Brightest stars & planets; narrowband only"),
    ]
    rows = []
    rows.append(f'<text x="20" y="28" font-size="14" font-weight="700" fill="{INK}">The Bortle Dark-Sky Scale (Classes 1–9)</text>')
    rows.append(f'<text x="700" y="28" text-anchor="end" font-size="11" fill="{SLATE}">{esc("Darker & fainter targets at top")}</text>')

    y0 = 44
    rh = 30
    rng = np.random.default_rng(42)
    star_x = rng.uniform(22, 168, 60)
    star_y = rng.uniform(5, 25, 60)
    star_r = rng.uniform(0.6, 1.8, 60)

    for idx, (num, name, bg, desc) in enumerate(classes):
        y = y0 + idx * (rh + 4)
        rows.append(f'<rect x="18" y="{y}" width="160" height="{rh}" rx="5" fill="{bg}" stroke="{BORDER}" stroke-width="0.8"/>')
        n_stars = max(2, int(60 * ((10 - int(num)) / 9) ** 1.6))
        for s in range(n_stars):
            sx = star_x[s]
            sy = y + star_y[s]
            sr = star_r[s]
            op = 0.95 if s < n_stars // 2 else 0.55
            rows.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="#ffffff" opacity="{op:.2f}"/>')
        rows.append(f'<rect x="188" y="{y}" width="136" height="{rh}" rx="5" fill="{BG_LIGHT}" stroke="{BORDER}" stroke-width="1"/>')
        rows.append(f'<text x="197" y="{y+19}" font-size="11.5" font-weight="700" fill="{INK}">Class {esc(num)}</text>')
        rows.append(f'<text x="245" y="{y+19}" font-size="10" fill="{SLATE}">{esc(name)}</text>')
        rows.append(f'<rect x="332" y="{y}" width="370" height="{rh}" rx="5" fill="#ffffff" stroke="{BORDER}" stroke-width="1"/>')
        rows.append(f'<text x="344" y="{y+19}" font-size="11" fill="{INK}">{esc(desc)}</text>')

    y_bot = y0 + 9 * (rh + 4) + 12
    rows.append(f'<rect x="18" y="{y_bot}" width="218" height="28" rx="5" fill="{GREEN_LIGHT}" stroke="{GREEN}" stroke-width="1"/>')
    rows.append(f'<text x="127" y="{y_bot+18}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{GREEN}">{esc("Class 1–4: Galaxies & Milky Way shine")}</text>')
    rows.append(f'<rect x="246" y="{y_bot}" width="222" height="28" rx="5" fill="{BLUE_LIGHT}" stroke="{BLUE}" stroke-width="1"/>')
    rows.append(f'<text x="357" y="{y_bot+18}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{BLUE}">{esc("Class 5–7: Smart scopes & dual-band")}</text>')
    rows.append(f'<rect x="478" y="{y_bot}" width="224" height="28" rx="5" fill="{AMBER_LIGHT}" stroke="{AMBER}" stroke-width="1"/>')
    rows.append(f'<text x="590" y="{y_bot+18}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{AMBER}">{esc("Class 8–9: Moon, planets, narrowband")}</text>')

    (OUT / "fig02_bortle_scale.svg").write_text(svg_wrap(720, y_bot + 42, "\n".join(rows)))


def make_fig03_angular_sizes() -> None:
    """Figure 3: Apparent Angular Size Comparison to Scale (Why Magnification Is a Trap)."""
    defs = """
    <radialGradient id="m31g" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fef9c3" stop-opacity="0.95"/>
      <stop offset="28%" stop-color="#bfdbfe" stop-opacity="0.55"/>
      <stop offset="70%" stop-color="#60a5fa" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#1e3a8a" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="m42g" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="35%" stop-color="#f472b6" stop-opacity="0.65"/>
      <stop offset="75%" stop-color="#c084fc" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#4c1d95" stop-opacity="0"/>
    </radialGradient>
    """
    px = 135.0
    body = []
    body.append(f'<rect x="10" y="10" width="700" height="394" rx="10" fill="{SKY_DARK}"/>')
    body.append(f'<text x="28" y="36" font-size="14" font-weight="700" fill="#ffffff">Apparent Sky Sizes to True Scale (Why Magnification Is a Trap)</text>')
    body.append(f'<text x="28" y="53" font-size="11" fill="#cbd5e1">Every object below is drawn at the exact same angular scale (1° = 135 px). Deep-sky targets are huge, just faint.</text>')

    # M31 top center-left: 3.0° x 0.9°
    cx1, cy1 = 270, 128
    body.append(f'<g transform="translate({cx1},{cy1}) rotate(-10)">')
    body.append(f'  <ellipse cx="0" cy="0" rx="{1.5*px:.1f}" ry="{0.45*px:.1f}" fill="url(#m31g)" stroke="#60a5fa" stroke-width="1" stroke-dasharray="4,3"/>')
    body.append(f'  <ellipse cx="0" cy="0" rx="22" ry="11" fill="#fef3c7" opacity="0.9"/>')
    body.append('</g>')
    body.append(f'<text x="488" y="106" font-size="12" font-weight="700" fill="#93c5fd">Andromeda Galaxy (M31)</text>')
    body.append(f'<text x="488" y="122" font-size="10.5" fill="#e2e8f0">~3.0° × 1.0° (6 Full Moons wide)</text>')
    body.append(f'<text x="488" y="137" font-size="10" fill="#94a3b8">Best with 135–400 mm lens/scope</text>')
    body.append(f'<line x1="482" y1="114" x2="466" y2="117" stroke="#60a5fa" stroke-width="1.2"/>')

    # Bottom row at y = 252
    y2 = 250
    mx = 96
    mr = 0.25 * px
    body.append(f'<circle cx="{mx}" cy="{y2}" r="{mr:.1f}" fill="#e2e8f0" stroke="#ffffff" stroke-width="1.2"/>')
    body.append(f'<circle cx="{mx-8}" cy="{y2-6}" r="10" fill="#94a3b8" opacity="0.45"/>')
    body.append(f'<circle cx="{mx+9}" cy="{y2-8}" r="8" fill="#94a3b8" opacity="0.4"/>')
    body.append(f'<circle cx="{mx+4}" cy="{y2+9}" r="7" fill="#94a3b8" opacity="0.35"/>')
    body.append(f'<text x="{mx}" y="{y2+mr+20:.0f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#ffffff">Full Moon</text>')
    body.append(f'<text x="{mx}" y="{y2+mr+34:.0f}" text-anchor="middle" font-size="10" fill="#cbd5e1">0.5° (30 arcmin)</text>')

    ox = 262
    body.append(f'<ellipse cx="{ox}" cy="{y2}" rx="{0.55*px:.1f}" ry="{0.48*px:.1f}" fill="url(#m42g)" stroke="#f472b6" stroke-width="1" stroke-dasharray="4,3"/>')
    body.append(f'<circle cx="{ox-3}" cy="{y2-2}" r="2.2" fill="#ffffff"/>')
    body.append(f'<circle cx="{ox+3}" cy="{y2+1}" r="1.8" fill="#ffffff"/>')
    body.append(f'<text x="{ox}" y="{y2+0.48*px+18:.0f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#f9a8d4">Orion Nebula (M42)</text>')
    body.append(f'<text x="{ox}" y="{y2+0.48*px+32:.0f}" text-anchor="middle" font-size="10" fill="#cbd5e1">~1.1° × 1.0° (2+ Moons)</text>')

    px_c = 478
    body.append(f'<ellipse cx="{px_c}" cy="{y2}" rx="{0.72*px:.1f}" ry="{0.46*px:.1f}" fill="#1d4ed8" fill-opacity="0.18" stroke="#38bdf8" stroke-width="1" stroke-dasharray="4,3"/>')
    seven_sisters = [(-38,-14,3.5),(-18,-6,4.0),(4,2,4.5),(26,8,3.6),(36,-10,3.2),(-6,20,3.0),(18,-22,2.8)]
    for dx, dy, sr in seven_sisters:
        body.append(f'<circle cx="{px_c+dx}" cy="{y2+dy}" r="{sr*2.3:.1f}" fill="#38bdf8" opacity="0.25"/>')
        body.append(f'<circle cx="{px_c+dx}" cy="{y2+dy}" r="{sr:.1f}" fill="#ffffff"/>')
    body.append(f'<text x="{px_c}" y="{y2+0.46*px+18:.0f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#7dd3fc">Pleiades (M45)</text>')
    body.append(f'<text x="{px_c}" y="{y2+0.46*px+32:.0f}" text-anchor="middle" font-size="10" fill="#cbd5e1">~1.5° wide (3 Moons)</text>')

    jx = 636
    body.append(f'<circle cx="{jx}" cy="{y2}" r="14" fill="none" stroke="#fbbf24" stroke-width="1" stroke-dasharray="2,2"/>')
    body.append(f'<circle cx="{jx}" cy="{y2}" r="1.4" fill="#fde68a"/>')
    body.append(f'<text x="{jx}" y="{y2+34}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fde68a">Jupiter</text>')
    body.append(f'<text x="{jx}" y="{y2+48}" text-anchor="middle" font-size="10" fill="#cbd5e1">{esc("0.012° (45\")")}</text>')
    body.append(f'<text x="{jx}" y="{y2+62}" text-anchor="middle" font-size="9.5" fill="#94a3b8">Needs long FL</text>')

    # Scale bar well below all object captions
    sby = 376
    body.append(f'<line x1="36" y1="{sby}" x2="{36+2*px:.0f}" y2="{sby}" stroke="#94a3b8" stroke-width="1.5"/>')
    for d in [0, 0.5, 1.0, 2.0]:
        tx = 36 + d * px
        body.append(f'<line x1="{tx:.0f}" y1="{sby-4}" x2="{tx:.0f}" y2="{sby+4}" stroke="#94a3b8" stroke-width="1.5"/>')
        body.append(f'<text x="{tx:.0f}" y="{sby+17}" text-anchor="middle" font-size="9.5" fill="#cbd5e1">{d:g}°</text>')
    body.append(f'<text x="688" y="{sby+4}" text-anchor="end" font-size="9.5" fill="#94a3b8">60 arcminutes (′) = 1°  ·  3,600 arcseconds (″) = 1°</text>')

    (OUT / "fig03_angular_sizes.svg").write_text(svg_wrap(720, 412, "\n".join(body), defs))


def make_fig04_optical_paths() -> None:
    """Figure 4: Four Optical Designs Side by Side."""
    body = []
    panels = [
        (14, 14, "1. Refractor (Achromat / APO)", "Lenses bend light straight back", "Zero collimation, crisp stars, pricey per inch"),
        (368, 14, "2. Newtonian Reflector / Dobsonian", "Parabolic primary mirror + flat secondary", "Best aperture per dollar; occasional collimation"),
        (14, 184, "3. Schmidt-Cassegrain (SCT)", "Folded light path: corrector + 2 mirrors", "Compact long focal length; great for planets"),
        (368, 184, "4. Smart Telescope (All-in-One)", "Compact APO lens + filter wheel + CMOS sensor", "No eyepiece; plate-solves & live-stacks to phone"),
    ]
    for x, y, title, sub, foot in panels:
        body.append(f'<rect x="{x}" y="{y}" width="338" height="158" rx="9" fill="{BG_LIGHT}" stroke="{BORDER}" stroke-width="1.2"/>')
        body.append(f'<text x="{x+14}" y="{y+24}" font-size="12.5" font-weight="700" fill="{INK}">{esc(title)}</text>')
        body.append(f'<text x="{x+14}" y="{y+39}" font-size="10" fill="{SLATE}">{esc(sub)}</text>')
        body.append(f'<text x="{x+14}" y="{y+146}" font-size="10" font-weight="600" fill="{BLUE}">{esc(foot)}</text>')

    # Panel 1: Refractor
    body.append(f'<rect x="78" y="66" width="185" height="58" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    body.append(f'<path d="M 86 67 Q 95 95 86 123 Q 77 95 86 67 Z" fill="{BLUE_LIGHT}" stroke="{BLUE}" stroke-width="1.6"/>')
    body.append(f'<line x1="34" y1="76" x2="86" y2="76" stroke="{AMBER}" stroke-width="1.8"/>')
    body.append(f'<line x1="34" y1="114" x2="86" y2="114" stroke="{AMBER}" stroke-width="1.8"/>')
    body.append(f'<line x1="86" y1="76" x2="282" y2="95" stroke="{AMBER}" stroke-width="1.8"/>')
    body.append(f'<line x1="86" y1="114" x2="282" y2="95" stroke="{AMBER}" stroke-width="1.8"/>')
    body.append(f'<rect x="263" y="84" width="26" height="22" fill="#e2e8f0" stroke="{INK}" stroke-width="1.4"/>')
    body.append(f'<circle cx="298" cy="95" r="7" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    body.append(f'<circle cx="298" cy="95" r="2.5" fill="{INK}"/>')
    body.append(f'<text x="86" y="135" text-anchor="middle" font-size="9.5" fill="{SLATE}">Objective lens</text>')
    body.append(f'<text x="292" y="118" text-anchor="middle" font-size="9.5" fill="{SLATE}">Eyepiece/Cam</text>')

    # Panel 2: Newtonian Reflector
    body.append(f'<path d="M 432 66 L 656 66 L 656 124 L 432 124" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    body.append(f'<path d="M 648 69 Q 638 95 648 121 L 654 121 L 654 69 Z" fill="#cbd5e1" stroke="{BLUE}" stroke-width="1.6"/>')
    body.append(f'<line x1="472" y1="86" x2="490" y2="104" stroke="{BLUE}" stroke-width="3"/>')
    body.append(f'<line x1="392" y1="76" x2="645" y2="76" stroke="{AMBER}" stroke-width="1.8"/>')
    body.append(f'<line x1="392" y1="114" x2="645" y2="114" stroke="{AMBER}" stroke-width="1.8"/>')
    body.append(f'<line x1="645" y1="76" x2="481" y2="95" stroke="{AMBER}" stroke-width="1.8"/>')
    body.append(f'<line x1="645" y1="114" x2="481" y2="95" stroke="{AMBER}" stroke-width="1.8"/>')
    body.append(f'<line x1="481" y1="95" x2="481" y2="54" stroke="{AMBER}" stroke-width="1.8"/>')
    body.append(f'<rect x="470" y="54" width="22" height="12" fill="#e2e8f0" stroke="{INK}" stroke-width="1.4"/>')
    body.append(f'<text x="434" y="62" text-anchor="middle" font-size="9.5" fill="{SLATE}">Side eyepiece</text>')
    body.append(f'<text x="635" y="135" text-anchor="middle" font-size="9.5" fill="{SLATE}">Primary mirror</text>')

    # Panel 3: Schmidt-Cassegrain
    body.append(f'<rect x="86" y="236" width="160" height="60" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    body.append(f'<line x1="90" y1="237" x2="90" y2="295" stroke="{BLUE}" stroke-width="2.5"/>')
    body.append(f'<path d="M 94 257 Q 100 266 94 275" fill="none" stroke="{BLUE}" stroke-width="2.8"/>')
    body.append(f'<path d="M 240 238 Q 233 250 237 259" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    body.append(f'<path d="M 237 273 Q 233 282 240 294" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    body.append(f'<line x1="38" y1="246" x2="237" y2="246" stroke="{AMBER}" stroke-width="1.7"/>')
    body.append(f'<line x1="38" y1="286" x2="237" y2="286" stroke="{AMBER}" stroke-width="1.7"/>')
    body.append(f'<line x1="237" y1="246" x2="97" y2="260" stroke="{AMBER}" stroke-width="1.7"/>')
    body.append(f'<line x1="237" y1="286" x2="97" y2="272" stroke="{AMBER}" stroke-width="1.7"/>')
    body.append(f'<line x1="97" y1="260" x2="278" y2="266" stroke="{AMBER}" stroke-width="1.7"/>')
    body.append(f'<line x1="97" y1="272" x2="278" y2="266" stroke="{AMBER}" stroke-width="1.7"/>')
    body.append(f'<rect x="246" y="256" width="24" height="20" fill="#e2e8f0" stroke="{INK}" stroke-width="1.4"/>')
    body.append(f'<text x="90" y="307" text-anchor="middle" font-size="9.5" fill="{SLATE}">Corrector</text>')
    body.append(f'<text x="275" y="294" text-anchor="middle" font-size="9.5" fill="{SLATE}">Rear focus</text>')

    # Panel 4: Smart Telescope
    body.append(f'<rect x="424" y="238" width="130" height="54" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    body.append(f'<path d="M 434 240 Q 442 265 434 290 Q 426 265 434 240 Z" fill="{BLUE_LIGHT}" stroke="{BLUE}" stroke-width="1.5"/>')
    body.append(f'<rect x="512" y="250" width="6" height="30" fill="{GREEN_LIGHT}" stroke="{GREEN}" stroke-width="1.3"/>')
    body.append(f'<rect x="536" y="252" width="10" height="26" fill="{INDIGO}" stroke="{INK}" stroke-width="1.2"/>')
    body.append(f'<line x1="388" y1="248" x2="434" y2="248" stroke="{AMBER}" stroke-width="1.7"/>')
    body.append(f'<line x1="388" y1="282" x2="434" y2="282" stroke="{AMBER}" stroke-width="1.7"/>')
    body.append(f'<line x1="434" y1="248" x2="536" y2="265" stroke="{AMBER}" stroke-width="1.7"/>')
    body.append(f'<line x1="434" y1="282" x2="536" y2="265" stroke="{AMBER}" stroke-width="1.7"/>')
    body.append(f'<rect x="572" y="242" width="54" height="46" rx="5" fill="{BLUE_LIGHT}" stroke="{BLUE}" stroke-width="1.3"/>')
    body.append(f'<text x="599" y="262" text-anchor="middle" font-size="9.5" font-weight="700" fill="{BLUE}">Onboard</text>')
    body.append(f'<text x="599" y="275" text-anchor="middle" font-size="9" fill="{INK}">Stack/Solve</text>')
    body.append(f'<line x1="546" y1="265" x2="572" y2="265" stroke="{INK}" stroke-width="1.5"/>')
    body.append(f'<rect x="646" y="242" width="38" height="50" rx="5" fill="{SKY_DARK}" stroke="{INK}" stroke-width="1.4"/>')
    body.append(f'<circle cx="665" cy="264" r="9" fill="#60a5fa" opacity="0.5"/>')
    body.append(f'<circle cx="665" cy="264" r="3" fill="#fef08a"/>')
    body.append(f'<text x="665" y="304" text-anchor="middle" font-size="9" fill="{SLATE}">App + FITS</text>')
    body.append(f'<line x1="626" y1="265" x2="646" y2="265" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="3,2"/>')
    body.append(f'<text x="515" y="304" text-anchor="middle" font-size="9" fill="{GREEN}">Filter + CMOS</text>')

    (OUT / "fig04_optical_paths.svg").write_text(svg_wrap(720, 356, "\n".join(body)))


def make_fig05_fov_framing() -> None:
    """Figure 5: Field-of-View Framing Boxes on M31 (APS-C & Smart Scope Sensor)."""
    px = 68.0
    cx, cy = 278, 206
    defs = """
    <radialGradient id="m31fov" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fef9c3" stop-opacity="0.95"/>
      <stop offset="25%" stop-color="#bfdbfe" stop-opacity="0.6"/>
      <stop offset="65%" stop-color="#60a5fa" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#0b132b" stop-opacity="0"/>
    </radialGradient>
    """
    body = []
    body.append(f'<rect x="14" y="14" width="528" height="354" rx="8" fill="{SKY_DARK}"/>')
    rng = np.random.default_rng(7)
    for _ in range(95):
        sx = rng.uniform(22, 534)
        sy = rng.uniform(46, 360)
        sr = rng.uniform(0.6, 1.5)
        body.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.1f}" fill="#ffffff" opacity="{rng.uniform(0.35,0.9):.2f}"/>')

    body.append(f'<g transform="translate({cx},{cy}) rotate(-26)">')
    body.append(f'  <ellipse cx="0" cy="0" rx="{1.55*px:.1f}" ry="{0.48*px:.1f}" fill="url(#m31fov)"/>')
    body.append(f'  <ellipse cx="0" cy="0" rx="18" ry="9" fill="#fef3c7" opacity="0.9"/>')
    body.append(f'  <ellipse cx="-10" cy="-38" rx="14" ry="8" fill="#dbeafe" opacity="0.45"/>')
    body.append(f'  <circle cx="8" cy="24" r="5" fill="#fef9c3" opacity="0.7"/>')
    body.append('</g>')
    body.append(f'<text x="26" y="36" font-size="12.5" font-weight="700" fill="#ffffff">Andromeda Galaxy (M31) — Framing by Focal Length</text>')

    boxes = [
        (6.7, 4.4, "#38bdf8", "200mm (APS-C)", "6.7° × 4.4° — generous sky margin", "6,3"),
        (3.36, 2.23, "#4ade80", "400mm (APS-C)", "3.4° × 2.2° — ideal full-M31 frame", ""),
        (2.24, 1.49, "#fbbf24", "600mm (APS-C)", "2.2° × 1.5° — tight; clips tips", ""),
        (1.28, 0.73, "#f87171", "Smart Scope 250mm", "1.3° × 0.7° — core (use mosaic!)", ""),
    ]
    for wd, hd, col, title, desc, dash in boxes:
        w = wd * px
        h = hd * px
        da = f' stroke-dasharray="{dash}"' if dash else ""
        body.append(f'<rect x="{cx - w/2:.1f}" y="{cy - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="{col}" stroke-width="2"{da}/>')

    body.append(f'<text x="{cx - 3.35*px + 6:.1f}" y="{cy - 2.2*px + 14:.1f}" font-size="10" font-weight="700" fill="#38bdf8">200mm APS-C</text>')
    body.append(f'<text x="{cx - 1.68*px + 6:.1f}" y="{cy - 1.115*px + 13:.1f}" font-size="10" font-weight="700" fill="#4ade80">400mm APS-C</text>')
    body.append(f'<text x="{cx + 1.12*px - 6:.1f}" y="{cy - 0.745*px + 13:.1f}" text-anchor="end" font-size="10" font-weight="700" fill="#fbbf24">600mm</text>')
    body.append(f'<text x="{cx}" y="{cy + 0.365*px + 13:.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#f87171">250mm 1/2.8&quot; sensor</text>')

    body.append(f'<rect x="552" y="14" width="156" height="354" rx="8" fill="{BG_LIGHT}" stroke="{BORDER}" stroke-width="1.2"/>')
    body.append(f'<text x="564" y="38" font-size="12" font-weight="700" fill="{INK}">Sensor + FL Legend</text>')
    ly = 66
    for wd, hd, col, title, desc, dash in boxes:
        body.append(f'<rect x="564" y="{ly-10}" width="14" height="10" fill="{SKY_DARK}" stroke="{col}" stroke-width="2"/>')
        body.append(f'<text x="584" y="{ly-1}" font-size="10.5" font-weight="700" fill="{INK}">{esc(title)}</text>')
        parts = desc.split(" — ")
        body.append(f'<text x="564" y="{ly+14}" font-size="9.5" fill="{SLATE}">{esc(parts[0])}</text>')
        body.append(f'<text x="564" y="{ly+26}" font-size="9.5" fill="{SLATE}">{esc(parts[1])}</text>')
        ly += 60

    body.append(f'<line x1="564" y1="312" x2="696" y2="312" stroke="{BORDER}" stroke-width="1"/>')
    body.append(f'<text x="564" y="330" font-size="9.5" font-weight="600" fill="{BLUE}">Tip: Smaller sensors</text>')
    body.append(f'<text x="564" y="343" font-size="9.5" fill="{SLATE}">zoom in more at the</text>')
    body.append(f'<text x="564" y="355" font-size="9.5" fill="{SLATE}">same focal length!</text>')

    (OUT / "fig05_fov_framing.svg").write_text(svg_wrap(720, 382, "\n".join(body), defs))


def make_fig06_calibration_matrix() -> None:
    """Figure 6: Calibration Frames Visual Pipeline (Light - Dark) / (Flat - Bias)."""
    defs = """
    <radialGradient id="vig" cx="50%" cy="50%" r="65%">
      <stop offset="0%" stop-color="#334155"/>
      <stop offset="70%" stop-color="#1e293b"/>
      <stop offset="100%" stop-color="#020617"/>
    </radialGradient>
    <radialGradient id="flatg" cx="50%" cy="50%" r="65%">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="70%" stop-color="#cbd5e1"/>
      <stop offset="100%" stop-color="#64748b"/>
    </radialGradient>
    <marker id="arr-k" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f172a"/>
    </marker>
    """
    body = []
    body.append(f'<text x="20" y="28" font-size="14" font-weight="700" fill="{INK}">How Calibration Frames Clean Every Raw Exposure</text>')
    body.append(f'<text x="20" y="45" font-size="11" fill="{SLATE}">Formula:  Calibrated Frame  =  (Raw Light − Master Dark)  /  Normalized (Master Flat − Master Bias)</text>')

    y = 66
    w, h = 114, 114
    xs = [18, 162, 306, 450, 588]

    x = xs[0]
    body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="url(#vig)" stroke="{INK}" stroke-width="1.4"/>')
    body.append(f'<ellipse cx="{x+57}" cy="{y+57}" rx="28" ry="12" transform="rotate(-25 {x+57} {y+57})" fill="#93c5fd" opacity="0.6"/>')
    body.append(f'<ellipse cx="{x+57}" cy="{y+57}" rx="8" ry="5" transform="rotate(-25 {x+57} {y+57})" fill="#fef9c3"/>')
    for sx, sy in [(22,26),(92,32),(82,88),(30,84),(62,22)]:
        body.append(f'<circle cx="{x+sx}" cy="{y+sy}" r="1.6" fill="#ffffff"/>')
    body.append(f'<circle cx="{x+32}" cy="{y+44}" r="11" fill="none" stroke="#020617" stroke-width="4" opacity="0.55"/>')
    for hx, hy, hc in [(26,64,"#ef4444"),(86,52,"#22c55e"),(68,94,"#ef4444"),(44,24,"#38bdf8")]:
        body.append(f'<rect x="{x+hx}" y="{y+hy}" width="2.5" height="2.5" fill="{hc}"/>')
    body.append(f'<text x="{x+w/2}" y="{y+h+18}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{INK}">1. Raw Light</text>')
    body.append(f'<text x="{x+w/2}" y="{y+h+32}" text-anchor="middle" font-size="9.5" fill="{SLATE}">Signal + hot pixels</text>')
    body.append(f'<text x="{x+w/2}" y="{y+h+44}" text-anchor="middle" font-size="9.5" fill="{SLATE}">+ vignette + dust</text>')

    body.append(f'<text x="147" y="{y+64}" text-anchor="middle" font-size="22" font-weight="700" fill="{RED}">−</text>')

    x = xs[1]
    body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#090d16" stroke="{INK}" stroke-width="1.4"/>')
    for hx, hy, hc in [(26,64,"#ef4444"),(86,52,"#22c55e"),(68,94,"#ef4444"),(44,24,"#38bdf8")]:
        body.append(f'<rect x="{x+hx}" y="{y+hy}" width="2.5" height="2.5" fill="{hc}"/>')
    body.append(f'<text x="{x+w/2}" y="{y+h+18}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{RED}">2. Master Dark</text>')
    body.append(f'<text x="{x+w/2}" y="{y+h+32}" text-anchor="middle" font-size="9.5" fill="{SLATE}">Cap ON; same exp,</text>')
    body.append(f'<text x="{x+w/2}" y="{y+h+44}" text-anchor="middle" font-size="9.5" fill="{SLATE}">ISO &amp; temperature</text>')

    body.append(f'<text x="291" y="{y+64}" text-anchor="middle" font-size="22" font-weight="700" fill="{BLUE}">÷</text>')

    x = xs[2]
    body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="url(#flatg)" stroke="{INK}" stroke-width="1.4"/>')
    body.append(f'<circle cx="{x+32}" cy="{y+44}" r="11" fill="none" stroke="#475569" stroke-width="4" opacity="0.65"/>')
    body.append(f'<text x="{x+w/2}" y="{y+h+18}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{BLUE}">3. Master Flat</text>')
    body.append(f'<text x="{x+w/2}" y="{y+h+32}" text-anchor="middle" font-size="9.5" fill="{SLATE}">Even light source;</text>')
    body.append(f'<text x="{x+w/2}" y="{y+h+44}" text-anchor="middle" font-size="9.5" fill="{SLATE}">maps dust &amp; vignette</text>')

    body.append(f'<text x="435" y="{y+64}" text-anchor="middle" font-size="18" font-weight="700" fill="{SLATE}">(−)</text>')

    x = xs[3]
    body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#1e293b" stroke="{INK}" stroke-width="1.4"/>')
    for bx in range(8, w-6, 12):
        body.append(f'<line x1="{x+bx}" y1="{y+4}" x2="{x+bx}" y2="{y+h-4}" stroke="#334155" stroke-width="2"/>')
    body.append(f'<text x="{x+w/2}" y="{y+h+18}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{SLATE}">4. Master Bias</text>')
    body.append(f'<text x="{x+w/2}" y="{y+h+32}" text-anchor="middle" font-size="9.5" fill="{SLATE}">Cap ON; fastest</text>')
    body.append(f'<text x="{x+w/2}" y="{y+h+44}" text-anchor="middle" font-size="9.5" fill="{SLATE}">shutter (read noise)</text>')

    body.append(f'<line x1="568" y1="{y+57}" x2="583" y2="{y+57}" stroke="{INK}" stroke-width="2.2" marker-end="url(#arr-k)"/>')

    x = xs[4]
    body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#172033" stroke="{GREEN}" stroke-width="2.2"/>')
    body.append(f'<ellipse cx="{x+57}" cy="{y+57}" rx="28" ry="12" transform="rotate(-25 {x+57} {y+57})" fill="#93c5fd" opacity="0.7"/>')
    body.append(f'<ellipse cx="{x+57}" cy="{y+57}" rx="8" ry="5" transform="rotate(-25 {x+57} {y+57})" fill="#fef9c3"/>')
    for sx, sy in [(22,26),(92,32),(82,88),(30,84),(62,22)]:
        body.append(f'<circle cx="{x+sx}" cy="{y+sy}" r="1.6" fill="#ffffff"/>')
    body.append(f'<text x="{x+w/2}" y="{y+h+18}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{GREEN}">Clean Light!</text>')
    body.append(f'<text x="{x+w/2}" y="{y+h+32}" text-anchor="middle" font-size="9.5" fill="{SLATE}">Flat field, no dust</text>')
    body.append(f'<text x="{x+w/2}" y="{y+h+44}" text-anchor="middle" font-size="9.5" fill="{SLATE}">rings or hot pixels</text>')

    (OUT / "fig06_calibration_matrix.svg").write_text(svg_wrap(720, 240, "\n".join(body), defs))


def make_fig07_snr_curve() -> None:
    """Figure 7: Signal-to-Noise Ratio Improvement vs. Stacked Exposures (Matplotlib)."""
    plt.rcParams.update({
        "svg.fonttype": "none",
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 10.5,
    })
    fig, ax = plt.subplots(figsize=(6.8, 3.6), dpi=120)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    N = np.linspace(1, 240, 400)
    snr_gain = np.sqrt(N)

    ax.plot(N, snr_gain, color=BLUE, linewidth=2.5, label=r"SNR Gain = $\sqrt{N}$")
    ax.fill_between(N, 0, snr_gain, color=BLUE, alpha=0.08)

    milestones = [
        (1, 1.0, "1 min (1×)", (14, 1.3), SLATE),
        (15, math.sqrt(15), "15 min (3.9×)", (24, 2.3), AMBER),
        (60, math.sqrt(60), "1 hr (7.7×)\nSweet spot", (68, 4.9), GREEN),
        (120, math.sqrt(120), "2 hrs (11.0×)", (124, 8.2), BLUE),
        (240, math.sqrt(240), "4 hrs (15.5×)\n2× cleaner than 1 hr", (158, 11.2), RED),
    ]
    for mx, my, txt, (tx, ty), col in milestones:
        ax.scatter([mx], [my], color=col, s=55, zorder=5, edgecolor="white", linewidth=1.2)
        ax.annotate(
            txt,
            xy=(mx, my),
            xytext=(tx, ty),
            fontsize=9.5,
            fontweight="bold",
            color=col,
            arrowprops=dict(arrowstyle="->", color=col, lw=1.2, shrinkA=2, shrinkB=5),
        )

    ax.set_xlabel("Total Integration Time (minutes, assuming 1-minute sub-exposures)", color=INK, fontweight="bold")
    ax.set_ylabel("SNR Improvement Factor", color=INK, fontweight="bold")
    ax.set_xlim(0, 252)
    ax.set_ylim(0, 17.5)
    ax.grid(True, linestyle="--", alpha=0.45, color=MUTED)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(SLATE)
    ax.spines["bottom"].set_color(SLATE)
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor=BORDER)

    plt.tight_layout()
    fig.savefig(OUT / "fig07_snr_curve.svg", format="svg")
    plt.close(fig)


def make_fig08_linear_vs_stretched() -> None:
    """Figure 8: Linear vs. Stretched Astro Histogram (Matplotlib)."""
    plt.rcParams.update({
        "svg.fonttype": "none",
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 10,
    })
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 3.3), dpi=120)
    fig.patch.set_facecolor("white")

    x = np.linspace(0, 1, 500)

    y_lin = np.exp(-0.5 * ((x - 0.028) / 0.012) ** 2) + 0.03 * np.exp(-x * 12)
    ax1.fill_between(x, 0, y_lin, color=BLUE, alpha=0.28)
    ax1.plot(x, y_lin, color=BLUE, lw=2)
    ax1.set_title("1. Raw Linear Stack (Looks Pitch Black!)", fontsize=11, fontweight="bold", color=INK, pad=8)
    ax1.set_xlabel("Pixel Brightness (0 = Black, 1 = White)", color=SLATE, fontsize=9.5)
    ax1.set_ylabel("Pixel Count (Relative)", color=SLATE, fontsize=9.5)
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1.18)
    ax1.set_yticks([])
    ax1.annotate(
        "99% of your galaxy &\nnebula lives here\n(bottom 5% of scale)",
        xy=(0.04, 0.72),
        xytext=(0.28, 0.76),
        fontsize=9,
        fontweight="bold",
        color=RED,
        arrowprops=dict(arrowstyle="->", color=RED, lw=1.2),
    )
    ax1.annotate(
        "Only bright star cores\nreach here",
        xy=(0.82, 0.02),
        xytext=(0.48, 0.25),
        fontsize=8.5,
        color=SLATE,
        arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.0),
    )

    y_str = (
        0.95 * np.exp(-0.5 * ((x - 0.14) / 0.045) ** 2)
        + 0.32 * np.exp(-0.5 * ((x - 0.34) / 0.14) ** 2)
        + 0.08 * np.exp(-0.5 * ((x - 0.68) / 0.16) ** 2)
    )
    ax2.fill_between(x, 0, y_str, color=GREEN, alpha=0.25)
    ax2.plot(x, y_str, color=GREEN, lw=2)
    ax2.axvline(0.02, color=RED, linestyle=":", lw=1.3)
    ax2.set_title("2. After GHS Stretch (Detail Revealed)", fontsize=11, fontweight="bold", color=INK, pad=8)
    ax2.set_xlabel("Pixel Brightness (0 = Black, 1 = White)", color=SLATE, fontsize=9.5)
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1.18)
    ax2.set_yticks([])
    ax2.annotate(
        "Dark charcoal sky\n(don't clip to 0!)",
        xy=(0.13, 0.94),
        xytext=(0.30, 0.95),
        fontsize=9,
        fontweight="bold",
        color=GREEN,
        arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.2),
    )
    ax2.annotate(
        "Faint nebula &\ndust lanes lifted",
        xy=(0.38, 0.32),
        xytext=(0.48, 0.56),
        fontsize=9,
        color=BLUE,
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2),
    )

    for ax in (ax1, ax2):
        ax.grid(True, linestyle="--", alpha=0.35, color=MUTED)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color(SLATE)
        ax.spines["bottom"].set_color(SLATE)

    plt.tight_layout(w_pad=2.0)
    fig.savefig(OUT / "fig08_linear_vs_stretched.svg", format="svg")
    plt.close(fig)


def make_fig09_star_diagnosis() -> None:
    """Figure 9: Visual Star-Shape Diagnostic Reference Card (6 Boxes)."""
    boxes = [
        ("1. Pinpoint (Good!)", "Tight, round, crisp", GREEN, "good"),
        ("2. Uniform Trails", "Shutter too long / tracking off", RED, "trails"),
        ("3. Curved / Corner Arcs", "Alt-Az field rotation", AMBER, "rotation"),
        ("4. Soft Bloated Discs", "Missed focus or dew/seeing", BLUE, "defocus"),
        ("5. Jagged / Double Stars", "Wind gust or tripod bump", RED, "wind"),
        ("6. Diagonal Streaks", "Walking noise (need dithering)", INDIGO, "walking"),
    ]
    body = []
    body.append(f'<text x="18" y="26" font-size="14" font-weight="700" fill="{INK}">Star-Shape Diagnostic Card: Zoom to 200% and Match What You See</text>')

    bw, bh = 222, 132
    xs = [18, 249, 480]
    ys = [42, 186]

    star_pts = [(46, 36), (112, 54), (176, 34), (72, 82), (146, 78)]

    for idx, (title, fix, col, kind) in enumerate(boxes):
        bx = xs[idx % 3]
        by = ys[idx // 3]
        body.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="{BG_LIGHT}" stroke="{BORDER}" stroke-width="1.2"/>')
        body.append(f'<rect x="{bx+10}" y="{by+10}" width="{bw-20}" height="82" rx="5" fill="{SKY_DARK}"/>')

        if kind == "good":
            for sx, sy in star_pts:
                body.append(f'<circle cx="{bx+sx}" cy="{by+sy}" r="2.4" fill="#ffffff"/>')
        elif kind == "trails":
            for sx, sy in star_pts:
                body.append(f'<line x1="{bx+sx-10}" y1="{by+sy+3}" x2="{bx+sx+10}" y2="{by+sy-3}" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round"/>')
        elif kind == "rotation":
            body.append(f'<circle cx="{bx+111}" cy="{by+51}" r="2.4" fill="#ffffff"/>')
            arcs = [
                (bx+44, by+28, bx+36, by+42),
                (bx+178, by+30, bx+184, by+44),
                (bx+40, by+66, bx+50, by+78),
                (bx+180, by+64, bx+168, by+78),
            ]
            for x1, y1, x2, y2 in arcs:
                body.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fde68a" stroke-width="2.4" stroke-linecap="round"/>')
        elif kind == "defocus":
            for sx, sy in star_pts:
                body.append(f'<circle cx="{bx+sx}" cy="{by+sy}" r="8" fill="#93c5fd" opacity="0.28"/>')
                body.append(f'<circle cx="{bx+sx}" cy="{by+sy}" r="5" fill="#e2e8f0" opacity="0.7"/>')
        elif kind == "wind":
            for sx, sy in star_pts:
                body.append(f'<polyline points="{bx+sx-7},{by+sy+2} {bx+sx-1},{by+sy-4} {bx+sx+4},{by+sy+3} {bx+sx+8},{by+sy-2}" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
        elif kind == "walking":
            for rx in range(20, bw-18, 12):
                for ry in range(18, 84, 14):
                    body.append(f'<line x1="{bx+rx}" y1="{by+ry}" x2="{bx+rx+7}" y2="{by+ry+9}" stroke="#475569" stroke-width="1.2" opacity="0.65"/>')
            for sx, sy in star_pts:
                body.append(f'<circle cx="{bx+sx}" cy="{by+sy}" r="2.2" fill="#ffffff"/>')

        body.append(f'<text x="{bx+12}" y="{by+109}" font-size="11" font-weight="700" fill="{col}">{esc(title)}</text>')
        body.append(f'<text x="{bx+12}" y="{by+124}" font-size="9.5" fill="{SLATE}">{esc(fix)}</text>')

    (OUT / "fig09_star_diagnosis.svg").write_text(svg_wrap(720, 332, "\n".join(body)))


def main() -> None:
    make_fig01_celestial_mounts()
    make_fig02_bortle_scale()
    make_fig03_angular_sizes()
    make_fig04_optical_paths()
    make_fig05_fov_framing()
    make_fig06_calibration_matrix()
    make_fig07_snr_curve()
    make_fig08_linear_vs_stretched()
    make_fig09_star_diagnosis()
    # Validate every generated SVG parses as strict XML!
    for svg in sorted(OUT.glob("*.svg")):
        ET.parse(svg)
    print("Generated and XML-validated 9 SVG figures in", OUT)


if __name__ == "__main__":
    main()
