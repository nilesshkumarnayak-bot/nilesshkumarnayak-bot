#!/usr/bin/env python3
"""Generate cohesive dark-obsidian animated SVG UI components for the GitHub profile."""

from __future__ import annotations

import base64
import html
import io
import json
import os
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

ROOT = Path(__file__).resolve().parent.parent
UI_DIR = ROOT / "ui"
PORTRAIT_PATH = ROOT / "assets" / "me-portrait.jpg"


def esc(value: str) -> str:
    return html.escape(str(value), quote=True)


def write_svg(filename: str, content: str) -> None:
    UI_DIR.mkdir(parents=True, exist_ok=True)
    (UI_DIR / filename).write_text(content.strip() + "\n", encoding="utf-8")


def get_portrait_data_uri(size: int = 440, quality: int = 86) -> str:
    if not PORTRAIT_PATH.exists():
        return ""
    img = Image.open(PORTRAIT_PATH).convert("RGB")
    if img.size != (size, size):
        img = img.resize((size, size), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=quality, optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def build_ascii_lines(cols: int = 82, rows: int = 42) -> list[str]:
    if not PORTRAIT_PATH.exists():
        return []
    img = Image.open(PORTRAIT_PATH).convert("L")
    gray = ImageOps.autocontrast(img, cutoff=1)
    gray = ImageEnhance.Contrast(gray).enhance(1.45)
    small = gray.resize((cols, rows), Image.Resampling.LANCZOS)
    chars = " .:-=+*#%@"
    lines = []
    for y in range(rows):
        line = "".join(
            chars[min(len(chars) - 1, small.getpixel((x, y)) * len(chars) // 256)]
            for x in range(cols)
        )
        lines.append(line)
    return lines


def render_hero_banner() -> None:
    bars = []
    durations = [1.4, 1.7, 1.25, 1.9, 1.5, 1.65, 1.35, 1.8, 1.45, 1.75, 1.55, 1.3]
    heights = [(38, 72), (58, 22), (68, 30), (44, 76), (62, 24), (48, 74), (66, 28), (52, 72), (60, 26), (40, 70), (56, 24), (46, 68)]
    for i, (dur, (h1, h2)) in enumerate(zip(durations, heights)):
        x = i * 19
        y1 = 82 - h1
        y2 = 82 - h2
        bars.append(
            f'<rect x="{x}" y="{y1}" width="10" height="{h1}" rx="5" fill="url(#eqGrad)">'
            f'<animate attributeName="height" values="{h1};{h2};{h1}" dur="{dur}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y1};{y2};{y1}" dur="{dur}s" repeatCount="indefinite"/>'
            f"</rect>"
        )

    avatar_uri = get_portrait_data_uri(size=220, quality=85)
    avatar_block = ""
    if avatar_uri:
        avatar_block = f"""
  <!-- Circular Neon Portrait -->
  <g transform="translate(128, 150)">
    <circle cx="0" cy="0" r="82" fill="none" stroke="url(#ringGrad)" stroke-width="3.5" stroke-dasharray="18 8">
      <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="18s" repeatCount="indefinite"/>
    </circle>
    <circle cx="0" cy="0" r="74" fill="#0b1120" stroke="#22d3ee" stroke-opacity="0.4" stroke-width="1.5"/>
    <image href="{avatar_uri}" x="-70" y="-70" width="140" height="140" clip-path="url(#avatarClip)" preserveAspectRatio="xMidYMid slice"/>
    <circle cx="52" cy="52" r="10" fill="#0b1120"/>
    <circle cx="52" cy="52" r="6.5" fill="#34d399">
      <animate attributeName="opacity" values="1;0.4;1" dur="2s" repeatCount="indefinite"/>
    </circle>
  </g>"""

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" fill="none" role="img" aria-label="Nilesh Kumar Nayak Header">
  <style>
    @keyframes scan {{ 0% {{ transform: translateX(-1200px); }} 100% {{ transform: translateX(1200px); }} }}
    .scan {{ animation: scan 6.5s linear infinite; }}
  </style>
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="1200" y2="300" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="50%" stop-color="#0b1122"/>
      <stop offset="100%" stop-color="#060a16"/>
    </linearGradient>
    <radialGradient id="glowLeft" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(150 150) rotate(28) scale(420 260)">
      <stop offset="0%" stop-color="#8b5cf6" stop-opacity="0.40"/>
      <stop offset="100%" stop-color="#8b5cf6" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowRight" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(1020 245) rotate(-25) scale(460 260)">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="nameGrad" x1="236" y1="95" x2="820" y2="175" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="55%" stop-color="#ddd6fe"/>
      <stop offset="100%" stop-color="#67e8f9"/>
    </linearGradient>
    <linearGradient id="ringGrad" x1="-82" y1="-82" x2="82" y2="82" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#8b5cf6"/>
      <stop offset="50%" stop-color="#22d3ee"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
    <linearGradient id="eqGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="50%" stop-color="#8b5cf6"/>
      <stop offset="100%" stop-color="#6366f1"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0" y1="0" x2="1200" y2="300" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#8b5cf6" stop-opacity="0.6"/>
      <stop offset="50%" stop-color="#22d3ee" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0.45"/>
    </linearGradient>
    <linearGradient id="shimmer" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <pattern id="heroGrid" width="38" height="38" patternUnits="userSpaceOnUse">
      <path d="M 38 0 L 0 0 0 38" fill="none" stroke="#94a3b8" stroke-opacity="0.065" stroke-width="1"/>
    </pattern>
    <clipPath id="heroClip"><rect width="1200" height="300" rx="22"/></clipPath>
    <clipPath id="avatarClip"><circle cx="0" cy="0" r="70"/></clipPath>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect width="1200" height="300" rx="22" fill="url(#heroBg)"/>
    <rect width="1200" height="300" rx="22" fill="url(#heroGrid)"/>
    <rect width="1200" height="300" rx="22" fill="url(#glowLeft)"/>
    <rect width="1200" height="300" rx="22" fill="url(#glowRight)"/>
    <rect class="scan" x="0" y="0" width="420" height="300" fill="url(#shimmer)" transform="skewX(-18)"/>
  </g>
  <rect x="1" y="1" width="1198" height="298" rx="21" stroke="url(#borderGrad)" stroke-width="1.5"/>

  {avatar_block}

  <!-- Status Badge -->
  <rect x="238" y="48" width="318" height="30" rx="15" fill="#0f172a" fill-opacity="0.9" stroke="#22d3ee" stroke-opacity="0.4"/>
  <circle cx="258" cy="63" r="4.5" fill="#34d399">
    <animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="273" y="67" fill="#a5f3fc" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11.5" font-weight="700" letter-spacing="1.4">ANDROID · 3D WEB · OPEN SOURCE</text>

  <!-- Headline -->
  <text x="238" y="136" fill="url(#nameGrad)" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="48" font-weight="800" letter-spacing="-1.2">Nilesh Kumar Nayak</text>
  <text x="238" y="174" fill="#cbd5e1" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="17.5" font-weight="500">Web &amp; Android Developer · Music Apps, 3D Web &amp; Full-Stack Systems</text>

  <!-- Metadata Chips -->
  <rect x="238" y="208" width="218" height="34" rx="10" fill="#0f172a" stroke="#334155"/>
  <text x="254" y="229" fill="#e2e8f0" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12">@nilesshkumarnayak-bot</text>

  <rect x="468" y="208" width="110" height="34" rx="10" fill="#0f172a" stroke="#334155"/>
  <text x="486" y="229" fill="#cbd5e1" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="13">India · IN</text>

  <rect x="590" y="208" width="170" height="34" rx="10" fill="#0f172a" stroke="#8b5cf6" stroke-opacity="0.45"/>
  <text x="608" y="229" fill="#ddd6fe" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12">GPL-3.0 Maintainer</text>

  <!-- Right Panel: Live Equalizer Card -->
  <g transform="translate(866, 56)">
    <rect width="286" height="188" rx="18" fill="#0b1120" fill-opacity="0.82" stroke="#8b5cf6" stroke-opacity="0.35"/>
    <circle cx="24" cy="24" r="5" fill="#fb7185"/>
    <circle cx="42" cy="24" r="5" fill="#fbbf24"/>
    <circle cx="60" cy="24" r="5" fill="#34d399"/>
    <text x="82" y="28" fill="#94a3b8" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="10.5" letter-spacing="1.1">VYBORA // AUDIO ENGINE</text>
    <line x1="16" y1="42" x2="270" y2="42" stroke="#1e293b" stroke-width="1"/>
    <g transform="translate(30, 56)">
      {''.join(bars)}
    </g>
    <text x="24" y="166" fill="#67e8f9" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11.5">Kotlin · Material You · v10.2.2</text>
  </g>
</svg>"""
    write_svg("hero-banner.svg", svg)


def render_about_card() -> None:
    lines = [
        ("01", "role", '"Web & Android Developer"', "#67e8f9"),
        ("02", "location", '"India"', "#a7f3d0"),
        ("03", "flagship", '"VYBORA Music — Open-Source Android Player (Kotlin, GPL-3.0)"', "#ddd6fe"),
        ("04", "crafting", '["Android Apps", "3D Interactive Web", "Full-Stack Platforms"]', "#fde68a"),
        ("05", "motto", '"Clean architecture, privacy-first UX, zero bloat."', "#f9a8d4"),
    ]
    rows = []
    for idx, (num, key, val, color) in enumerate(lines):
        y = 76 + idx * 27
        rows.append(
            f'<text x="34" y="{y}" fill="#475569" font-family="\'SFMono-Regular\',Consolas,Menlo,monospace" font-size="13.5">{num}</text>'
            f'<text x="72" y="{y}" fill="#8b5cf6" font-family="\'SFMono-Regular\',Consolas,Menlo,monospace" font-size="13.5" font-weight="700">{esc(key)}:</text>'
            f'<text x="172" y="{y}" fill="{color}" font-family="\'SFMono-Regular\',Consolas,Menlo,monospace" font-size="13.5">{esc(val)}</text>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="218" viewBox="0 0 1200 218" fill="none" role="img" aria-label="About Nilesh Kumar Nayak">
  <defs>
    <linearGradient id="abBg" x1="0" y1="0" x2="1200" y2="218" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#090d1a"/>
      <stop offset="100%" stop-color="#0e1528"/>
    </linearGradient>
    <linearGradient id="abStroke" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#7c3aed" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0.5"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="216" rx="18" fill="url(#abBg)" stroke="url(#abStroke)" stroke-width="1.4"/>
  <rect x="1" y="1" width="1198" height="38" rx="18" fill="#111827"/>
  <rect x="1" y="22" width="1198" height="17" fill="#111827"/>
  <circle cx="26" cy="20" r="5" fill="#fb7185"/>
  <circle cx="44" cy="20" r="5" fill="#fbbf24"/>
  <circle cx="62" cy="20" r="5" fill="#34d399"/>
  <text x="86" y="24" fill="#94a3b8" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12">nilesh@dev:~ $ cat profile.yml</text>
  <rect x="304" y="13" width="7" height="14" fill="#22d3ee">
    <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
  </rect>
  {''.join(rows)}
</svg>"""
    write_svg("about-card.svg", svg)


def render_heading(slug: str, kicker: str, title: str, accent: str) -> None:
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="66" viewBox="0 0 1200 66" fill="none" role="img" aria-label="{esc(title)}">
  <defs>
    <linearGradient id="hdLine_{slug}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.9"/>
      <stop offset="45%" stop-color="#22d3ee" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0" y="10" width="5" height="36" rx="2.5" fill="{accent}"/>
  <text x="18" y="22" fill="{accent}" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11" font-weight="700" letter-spacing="1.8">{esc(kicker)}</text>
  <text x="18" y="45" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="22" font-weight="800" letter-spacing="-0.3">{esc(title)}</text>
  <rect x="0" y="57" width="1200" height="2" rx="1" fill="url(#hdLine_{slug})"/>
</svg>"""
    write_svg(f"heading-{slug}.svg", svg)


def render_skill_card(slug: str, name: str, tag: str, color: str, icon_svg: str, delay: float) -> None:
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="248" height="68" viewBox="0 0 248 68" fill="none" role="img" aria-label="{esc(name)}">
  <style>
    .pulse {{ animation: breath 3.8s ease-in-out {delay:.2f}s infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes breath {{ 0%, 100% {{ transform: scale(1); }} 50% {{ transform: scale(0.975); }} }}
  </style>
  <defs>
    <filter id="glow_{slug}" x="-15%" y="-30%" width="130%" height="160%">
      <feGaussianBlur stdDeviation="3.5"/>
    </filter>
  </defs>
  <g class="pulse">
    <rect x="4" y="4" width="240" height="60" rx="13" fill="none" stroke="{color}" stroke-width="2.5" filter="url(#glow_{slug})" opacity="0.22">
      <animate attributeName="opacity" values="0.12;0.42;0.12" dur="3.6s" begin="{delay:.2f}s" repeatCount="indefinite"/>
    </rect>
    <rect x="4" y="4" width="240" height="60" rx="13" fill="#0d1322" stroke="{color}" stroke-opacity="0.55" stroke-width="1.3"/>
    <rect x="14" y="15" width="38" height="38" rx="10" fill="{color}" fill-opacity="0.13" stroke="{color}" stroke-opacity="0.35"/>
    <g transform="translate(21, 22)">{icon_svg}</g>
    <text x="64" y="34" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="15.5" font-weight="700">{esc(name)}</text>
    <text x="64" y="50" fill="{color}" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="10.5" font-weight="600">{esc(tag)}</text>
  </g>
</svg>"""
    write_svg(f"skill-{slug}.svg", svg)


def render_project_card(
    slug: str,
    title: str,
    desc1: str,
    desc2: str,
    tags: list[str],
    cta: str,
    color: str,
    delay: float,
) -> None:
    pills = []
    px = 24
    for tag in tags:
        pw = max(62, len(tag) * 7.6 + 20)
        pills.append(
            f'<rect x="{px}" y="148" width="{pw:.0f}" height="24" rx="12" fill="{color}" fill-opacity="0.14" stroke="{color}" stroke-opacity="0.45"/>'
            f'<text x="{px + pw / 2:.1f}" y="164" text-anchor="middle" fill="{color}" font-family="\'SFMono-Regular\',Consolas,Menlo,monospace" font-size="11.5" font-weight="700">{esc(tag)}</text>'
        )
        px += int(pw) + 8

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="468" height="224" viewBox="0 0 468 224" fill="none" role="img" aria-label="{esc(title)}">
  <style>
    .card {{ animation: cardPulse 4.2s ease-in-out {delay:.2f}s infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes cardPulse {{ 0%, 100% {{ transform: scale(1); }} 50% {{ transform: scale(0.985); }} }}
  </style>
  <defs>
    <filter id="pglow_{slug}" x="-10%" y="-15%" width="120%" height="130%">
      <feGaussianBlur stdDeviation="4"/>
    </filter>
    <linearGradient id="pbg_{slug}" x1="0" y1="0" x2="468" y2="224" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0b1120"/>
      <stop offset="100%" stop-color="#11192e"/>
    </linearGradient>
  </defs>
  <g class="card">
    <rect x="6" y="6" width="456" height="212" rx="16" fill="none" stroke="{color}" stroke-width="2.5" filter="url(#pglow_{slug})" opacity="0.2">
      <animate attributeName="opacity" values="0.12;0.4;0.12" dur="4s" begin="{delay:.2f}s" repeatCount="indefinite"/>
    </rect>
    <rect x="6" y="6" width="456" height="212" rx="16" fill="url(#pbg_{slug})" stroke="{color}" stroke-opacity="0.55" stroke-width="1.4"/>
    <path transform="translate(24, 28)" d="M0 4a3 3 0 0 1 3-3h6.5l2.8 3.2H21a3 3 0 0 1 3 3v11.8a3 3 0 0 1-3 3H3a3 3 0 0 1-3-3V4z" fill="{color}" fill-opacity="0.9"/>
    <text x="58" y="45" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="20" font-weight="800">{esc(title)}</text>
    <text x="24" y="84" fill="#cbd5e1" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="14">{esc(desc1)}</text>
    <text x="24" y="106" fill="#94a3b8" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="14">{esc(desc2)}</text>
    {''.join(pills)}
    <line x1="24" y1="186" x2="444" y2="186" stroke="#1e293b" stroke-width="1"/>
    <text x="24" y="204" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11.5">nilesshkumarnayak-bot</text>
    <text x="444" y="204" text-anchor="end" fill="{color}" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12.5" font-weight="700">{esc(cta)}</text>
  </g>
</svg>"""
    write_svg(f"project-{slug}.svg", svg)


def render_service_card(slug: str, title: str, line1: str, line2: str, color: str, icon_path: str) -> None:
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="468" height="148" viewBox="0 0 468 148" fill="none" role="img" aria-label="{esc(title)}">
  <rect x="4" y="4" width="460" height="140" rx="16" fill="#0c1222" stroke="{color}" stroke-opacity="0.48" stroke-width="1.3"/>
  <rect x="22" y="22" width="44" height="44" rx="12" fill="{color}" fill-opacity="0.14" stroke="{color}" stroke-opacity="0.4"/>
  <g transform="translate(32, 32)">{icon_path}</g>
  <text x="80" y="42" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="18" font-weight="800">{esc(title)}</text>
  <text x="80" y="62" fill="{color}" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11" font-weight="700">PRODUCTION ENGINEERING</text>
  <text x="22" y="96" fill="#cbd5e1" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="13.5">{esc(line1)}</text>
  <text x="22" y="118" fill="#94a3b8" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="13.5">{esc(line2)}</text>
</svg>"""
    write_svg(f"service-{slug}.svg", svg)


def render_social_card(slug: str, label: str, handle: str, color: str, icon_svg: str) -> None:
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="368" height="72" viewBox="0 0 368 72" fill="none" role="img" aria-label="{esc(label)}">
  <rect x="3" y="3" width="362" height="66" rx="14" fill="#0d1322" stroke="{color}" stroke-opacity="0.55" stroke-width="1.3"/>
  <rect x="16" y="16" width="40" height="40" rx="11" fill="{color}" fill-opacity="0.15" stroke="{color}" stroke-opacity="0.4"/>
  <g transform="translate(24, 24)">{icon_svg}</g>
  <text x="70" y="34" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="15.5" font-weight="700">{esc(label)}</text>
  <text x="70" y="52" fill="{color}" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12">{esc(handle)}</text>
  <text x="346" y="42" text-anchor="end" fill="#94a3b8" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="15">-&gt;</text>
</svg>"""
    write_svg(f"social-{slug}.svg", svg)


def _render_donut_panel(
    x: int,
    y: int,
    w: int,
    h: int,
    title: str,
    center_val: str,
    center_sub: str,
    items: list[dict],
) -> str:
    import math

    cx = x + 114
    cy = y + 122
    r = 58
    circ = 2 * math.pi * r
    total_pct = sum(float(it["pct"]) for it in items) or 100.0
    offset = 0.0
    arcs = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#1e293b" stroke-width="18"/>']
    legends = []

    for idx, it in enumerate(items[:5]):
        pct = float(it["pct"])
        seg = (pct / total_pct) * circ
        color = it["color"]
        arcs.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="18" '
            f'stroke-dasharray="{seg:.2f} {circ - seg:.2f}" stroke-dashoffset="{-offset:.2f}" '
            f'transform="rotate(-90 {cx} {cy})"/>'
        )
        offset += seg

        ly = y + 70 + idx * 28
        lx = x + 220
        legends.append(
            f'<circle cx="{lx}" cy="{ly}" r="5" fill="{color}"/>'
            f'<text x="{lx + 16}" y="{ly + 4}" fill="#e2e8f0" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',sans-serif" font-size="13.5" font-weight="600">{esc(it["name"])}</text>'
            f'<text x="{x + w - 24}" y="{ly + 4}" text-anchor="end" fill="{color}" font-family="\'SFMono-Regular\',Consolas,Menlo,monospace" font-size="13" font-weight="700">{pct:.1f}%</text>'
        )

    return f"""
  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#0d1322" stroke="#334155" stroke-width="1.2"/>
  <text x="{x + 22}" y="{y + 34}" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="15.5" font-weight="700">{esc(title)}</text>
  {''.join(arcs)}
  <text x="{cx}" y="{cy + 4}" text-anchor="middle" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="23" font-weight="800">{esc(center_val)}</text>
  <text x="{cx}" y="{cy + 22}" text-anchor="middle" fill="#94a3b8" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11">{esc(center_sub)}</text>
  {''.join(legends)}"""


def render_stats_dashboard(stats: dict) -> None:
    import math

    repos = int(stats.get("repo_count", 10))
    contributions = int(stats.get("contributions", 111))
    stars = int(stats.get("total_stars", 1))
    followers = int(stats.get("followers", 0))
    cur_streak = int(stats.get("current_streak", 0))
    cur_range = str(stats.get("current_streak_range", "Start today"))
    long_streak = int(stats.get("longest_streak", 0))
    long_range = str(stats.get("longest_streak_range", "-"))
    weekday_counts = stats.get("weekday_counts") or [0, 0, 0, 0, 0, 0, 0]
    repo_langs = stats.get("repo_langs") or [{"name": "TypeScript", "pct": 66.7, "color": "#38bdf8"}]
    code_langs = stats.get("langs") or [{"name": "Kotlin", "pct": 75.0, "color": "#8b5cf6"}]
    code_kb = int(stats.get("code_kb", 0))
    code_label = f"{code_kb / 1024:.1f}M" if code_kb >= 1024 else f"{code_kb}K"

    # Streak circular gauge math
    sr = 42
    scirc = 2 * math.pi * sr
    ratio = min(1.0, max(0.08, cur_streak / max(1, long_streak, 14))) if cur_streak > 0 else 0.06
    sfill = ratio * scirc

    # Weekday bar chart
    days_labels = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    max_wd = max(weekday_counts) or 1
    best_wd_idx = weekday_counts.index(max(weekday_counts))
    wd_bars = []
    for i, (dl, cnt) in enumerate(zip(days_labels, weekday_counts)):
        bx = 642 + i * 74
        bh = max(8, int((cnt / max_wd) * 90))
        by = 204 - bh
        is_peak = i == best_wd_idx and cnt > 0
        fill = "url(#wdPeakGrad)" if is_peak else "url(#wdBarGrad)"
        txt_col = "#f8fafc" if is_peak else "#94a3b8"
        wd_bars.append(
            f'<text x="{bx + 18}" y="{by - 8}" text-anchor="middle" fill="{txt_col}" font-family="\'SFMono-Regular\',Consolas,Menlo,monospace" font-size="11.5" font-weight="700">{cnt}</text>'
            f'<rect x="{bx}" y="{by}" width="36" height="{bh}" rx="8" fill="{fill}"/>'
            f'<text x="{bx + 18}" y="224" text-anchor="middle" fill="#64748b" font-family="\'SFMono-Regular\',Consolas,Menlo,monospace" font-size="11.5">{dl}</text>'
        )

    donut_repos = _render_donut_panel(26, 260, 562, 224, "Top Languages by Repository", str(repos), "repos", repo_langs)
    donut_code = _render_donut_panel(612, 260, 562, 224, "Top Languages by Code Size", code_label, "bytes", code_langs)

    bottom_pills = [
        ("Public Repos", str(repos), "#38bdf8"),
        ("Total Stars", str(stars), "#f59e0b"),
        ("Followers", str(followers), "#34d399"),
    ]
    pills_svg = []
    for i, (lbl, val, col) in enumerate(bottom_pills):
        px = 26 + i * 388
        pills_svg.append(
            f'<rect x="{px}" y="504" width="372" height="52" rx="14" fill="#0d1322" stroke="{col}" stroke-opacity="0.38"/>'
            f'<circle cx="{px + 24}" cy="530" r="5" fill="{col}"/>'
            f'<text x="{px + 40}" y="535" fill="#cbd5e1" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',sans-serif" font-size="14.5" font-weight="600">{esc(lbl)}</text>'
            f'<text x="{px + 348}" y="536" text-anchor="end" fill="{col}" font-family="\'SFMono-Regular\',Consolas,Menlo,monospace" font-size="20" font-weight="800">{esc(val)}</text>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="580" viewBox="0 0 1200 580" fill="none" role="img" aria-label="GitHub Stats Dashboard">
  <defs>
    <linearGradient id="stBorder" x1="0" y1="0" x2="1200" y2="580" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#8b5cf6" stop-opacity="0.6"/>
      <stop offset="50%" stop-color="#22d3ee" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0.5"/>
    </linearGradient>
    <linearGradient id="wdBarGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8b5cf6"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0.65"/>
    </linearGradient>
    <linearGradient id="wdPeakGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="55%" stop-color="#67e8f9"/>
      <stop offset="100%" stop-color="#8b5cf6"/>
    </linearGradient>
    <linearGradient id="streakGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f59e0b"/>
      <stop offset="50%" stop-color="#ec4899"/>
      <stop offset="100%" stop-color="#8b5cf6"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="1198" height="578" rx="20" fill="#070b15" stroke="url(#stBorder)" stroke-width="1.5"/>
  <text x="28" y="38" fill="#f472b6" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="18" font-weight="800">GitHub Stats</text>
  <text x="1172" y="38" text-anchor="end" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12">live from GitHub · updates every day</text>

  <!-- Top-Left: Contributions & Streaks -->
  <rect x="26" y="56" width="562" height="186" rx="16" fill="#0d1322" stroke="#334155" stroke-width="1.2"/>
  <text x="114" y="138" text-anchor="middle" fill="#38bdf8" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="38" font-weight="800">{contributions:,}</text>
  <text x="114" y="164" text-anchor="middle" fill="#cbd5e1" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="13.5" font-weight="600">Contributions</text>
  <text x="114" y="182" text-anchor="middle" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11">last 12 months</text>

  <!-- Center Streak Gauge -->
  <circle cx="307" cy="124" r="{sr}" fill="none" stroke="#1e293b" stroke-width="8"/>
  <circle cx="307" cy="124" r="{sr}" fill="none" stroke="url(#streakGrad)" stroke-width="8" stroke-linecap="round"
    stroke-dasharray="{sfill:.2f} {scirc - sfill:.2f}" transform="rotate(-90 307 124)"/>
  <circle cx="307" cy="82" r="5" fill="#f59e0b"/>
  <text x="307" y="132" text-anchor="middle" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="26" font-weight="800">{cur_streak}</text>
  <text x="307" y="192" text-anchor="middle" fill="#f472b6" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="13.5" font-weight="700">Current Streak</text>
  <text x="307" y="210" text-anchor="middle" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11">{esc(cur_range)}</text>

  <!-- Right Longest Streak -->
  <text x="496" y="138" text-anchor="middle" fill="#a78bfa" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="38" font-weight="800">{long_streak}</text>
  <text x="496" y="164" text-anchor="middle" fill="#cbd5e1" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="13.5" font-weight="600">Longest Streak</text>
  <text x="496" y="182" text-anchor="middle" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11">{esc(long_range)}</text>

  <!-- Top-Right: Contributions by Weekday -->
  <rect x="612" y="56" width="562" height="186" rx="16" fill="#0d1322" stroke="#334155" stroke-width="1.2"/>
  <text x="634" y="86" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="15.5" font-weight="700">Contributions by Weekday</text>
  <text x="1152" y="86" text-anchor="end" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12">most active: {days_labels[best_wd_idx]}</text>
  {''.join(wd_bars)}

  {donut_repos}
  {donut_code}
  {''.join(pills_svg)}
</svg>"""
    write_svg("stats-dashboard.svg", svg)


def render_activity_dashboard(stats: dict) -> None:
    weeks = stats.get("heatmap_weeks") or [[0] * 7 for _ in range(26)]
    active_days = int(stats.get("active_days", 0))
    best_day = int(stats.get("best_day", 0))
    this_week = int(stats.get("this_week", 0))
    langs = stats.get("langs") or [{"name": "Kotlin", "pct": 75.0, "color": "#8b5cf6"}]

    def heat_color(cnt: int) -> str:
        if cnt <= 0:
            return "#161d2f"
        if cnt <= 2:
            return "#0e7490"
        if cnt <= 5:
            return "#22d3ee"
        if cnt <= 10:
            return "#8b5cf6"
        return "#f472b6"

    cells = []
    # Pad to 26 weeks if fewer
    padded = ([[0] * 7] * max(0, 26 - len(weeks))) + weeks[-26:]
    for wi, week in enumerate(padded):
        for di in range(7):
            cnt = week[di] if di < len(week) else 0
            cx = 508 + wi * 24
            cy = 72 + di * 19
            cells.append(f'<rect x="{cx}" y="{cy}" width="17" height="14" rx="3.5" fill="{heat_color(cnt)}"/>')

    legend_colors = ["#161d2f", "#0e7490", "#22d3ee", "#8b5cf6", "#f472b6"]
    legend_sq = "".join(
        f'<rect x="{546 + i * 19}" y="213" width="14" height="11" rx="3" fill="{c}"/>'
        for i, c in enumerate(legend_colors)
    )

    code_bars = []
    for idx, item in enumerate(langs[:3]):
        bx = 32 + idx * 384
        pct = float(item["pct"])
        col = item["color"]
        fill_w = max(14.0, (pct / 100.0) * 352.0)
        code_bars.append(
            f'<text x="{bx}" y="352" fill="#e2e8f0" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',sans-serif" font-size="14" font-weight="600">{esc(item["name"])}</text>'
            f'<text x="{bx + 352}" y="352" text-anchor="end" fill="{col}" font-family="\'SFMono-Regular\',Consolas,Menlo,monospace" font-size="13.5" font-weight="700">{pct:.1f}%</text>'
            f'<rect x="{bx}" y="364" width="352" height="8" rx="4" fill="#1e293b"/>'
            f'<rect x="{bx}" y="364" width="{fill_w:.1f}" height="8" rx="4" fill="{col}"/>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="404" viewBox="0 0 1200 404" fill="none" role="img" aria-label="Spent My Time Activity">
  <defs>
    <linearGradient id="acBorder" x1="0" y1="0" x2="1200" y2="404" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#8b5cf6" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#f472b6" stop-opacity="0.55"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="1198" height="402" rx="20" fill="#070b15" stroke="url(#acBorder)" stroke-width="1.5"/>
  <text x="28" y="38" fill="#67e8f9" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="18" font-weight="800">Spent My Time</text>
  <text x="1172" y="38" text-anchor="end" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12">last 26 weeks · every square is a day</text>

  <!-- Left Code Card -->
  <rect x="28" y="62" width="444" height="224" rx="16" fill="#0d1322" stroke="#334155" stroke-width="1.2"/>
  <circle cx="52" cy="84" r="5" fill="#fb7185"/>
  <circle cx="70" cy="84" r="5" fill="#fbbf24"/>
  <circle cx="88" cy="84" r="5" fill="#34d399"/>
  <text x="112" y="88" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11.5">nilesh.config.ts</text>
  <line x1="28" y1="104" x2="472" y2="104" stroke="#1e293b" stroke-width="1"/>
  <text x="46" y="134" fill="#c084fc" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="14">const <tspan fill="#38bdf8">dev</tspan> <tspan fill="#94a3b8">=</tspan> <tspan fill="#f8fafc">{{</tspan></text>
  <text x="64" y="160" fill="#94a3b8" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="14">name: <tspan fill="#a7f3d0">"Nilesh Kumar Nayak"</tspan>,</text>
  <text x="64" y="186" fill="#94a3b8" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="14">role: <tspan fill="#a7f3d0">"Web &amp; Android Dev"</tspan>,</text>
  <text x="64" y="212" fill="#94a3b8" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="14">stack: [<tspan fill="#fde68a">"Kotlin"</tspan>, <tspan fill="#fde68a">"TS"</tspan>, <tspan fill="#fde68a">"React"</tspan>]</text>
  <text x="46" y="238" fill="#f8fafc" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="14">}};</text>
  <text x="46" y="264" fill="#67e8f9" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="13.5">building <tspan fill="#34d399">"VYBORA Music"</tspan></text>
  <rect x="234" y="252" width="8" height="15" fill="#22d3ee">
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>
  </rect>

  <!-- Right 26-Week Heatmap -->
  {''.join(cells)}
  <text x="508" y="222" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11.5">Less</text>
  {legend_sq}
  <text x="648" y="222" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11.5">More</text>

  <!-- Heatmap Summary Numbers -->
  <text x="508" y="266" fill="#34d399" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="26" font-weight="800">{active_days}</text>
  <text x="508" y="286" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11.5">Active days</text>

  <text x="738" y="266" fill="#f59e0b" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="26" font-weight="800">{best_day}</text>
  <text x="738" y="286" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11.5">Best day</text>

  <text x="968" y="266" fill="#38bdf8" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif" font-size="26" font-weight="800">{this_week}</text>
  <text x="968" y="286" fill="#64748b" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11.5">This week</text>

  <!-- Bottom: Where My Code Goes -->
  <line x1="28" y1="306" x2="1172" y2="306" stroke="#1e293b" stroke-width="1"/>
  <text x="32" y="330" fill="#94a3b8" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12" font-weight="700" letter-spacing="1.1">WHERE MY CODE GOES</text>
  {''.join(code_bars)}
</svg>"""
    write_svg("activity-dashboard.svg", svg)


def render_cta_and_footer() -> None:
    cta_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="156" viewBox="0 0 1200 156" fill="none" role="img" aria-label="Let us build together">
  <defs>
    <linearGradient id="ctaBg" x1="0" y1="0" x2="1200" y2="156" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#130f26"/>
      <stop offset="50%" stop-color="#0d152a"/>
      <stop offset="100%" stop-color="#081c24"/>
    </linearGradient>
    <linearGradient id="ctaBorder" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#8b5cf6" stop-opacity="0.7"/>
      <stop offset="50%" stop-color="#22d3ee" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0.7"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="154" rx="18" fill="url(#ctaBg)" stroke="url(#ctaBorder)" stroke-width="1.5"/>
  <text x="44" y="54" fill="#67e8f9" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12" font-weight="700" letter-spacing="1.6">OPEN FOR COLLABORATION &amp; FREELANCE</text>
  <text x="44" y="92" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="28" font-weight="800">Have an Android app or Web idea? Let's ship it.</text>
  <text x="44" y="122" fill="#cbd5e1" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="15">Reach out via Telegram (@Developereeu) or explore my portfolio at nilesshkumarnayak-bot.github.io</text>
  <rect x="944" y="52" width="212" height="50" rx="14" fill="#7c3aed"/>
  <text x="1050" y="83" text-anchor="middle" fill="#ffffff" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="15.5" font-weight="700">Say Hello -&gt;</text>
</svg>"""
    write_svg("cta-banner.svg", cta_svg)

    footer_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="120" viewBox="0 0 1200 120" fill="none" role="img" aria-label="Footer Waves">
  <defs>
    <linearGradient id="wave1" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#7c3aed" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="#22d3ee" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0.45"/>
    </linearGradient>
    <linearGradient id="wave2" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#8b5cf6" stop-opacity="0.25"/>
    </linearGradient>
  </defs>
  <path d="M0 64 Q 300 18 600 64 T 1200 64 L 1200 120 L 0 120 Z" fill="url(#wave2)">
    <animate attributeName="d" values="M0 64 Q 300 18 600 64 T 1200 64 L 1200 120 L 0 120 Z;M0 54 Q 300 94 600 54 T 1200 54 L 1200 120 L 0 120 Z;M0 64 Q 300 18 600 64 T 1200 64 L 1200 120 L 0 120 Z" dur="6s" repeatCount="indefinite"/>
  </path>
  <path d="M0 76 Q 300 108 600 76 T 1200 76 L 1200 120 L 0 120 Z" fill="url(#wave1)">
    <animate attributeName="d" values="M0 76 Q 300 108 600 76 T 1200 76 L 1200 120 L 0 120 Z;M0 84 Q 300 44 600 84 T 1200 84 L 1200 120 L 0 120 Z;M0 76 Q 300 108 600 76 T 1200 76 L 1200 120 L 0 120 Z" dur="4.8s" repeatCount="indefinite"/>
  </path>
  <text x="600" y="102" text-anchor="middle" fill="#e2e8f0" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12.5" font-weight="600">Nilesh Kumar Nayak · Crafted with Custom SVGs &amp; Open Source</text>
</svg>"""
    write_svg("footer-waves.svg", footer_svg)


def render_portrait_showcase() -> None:
    photo_uri = get_portrait_data_uri(size=440, quality=88)
    ascii_lines = build_ascii_lines(cols=84, rows=42)
    ascii_svg_rows = []
    for i, line in enumerate(ascii_lines):
        y = 82 + i * 8.6
        # Replace leading/ordinary spaces with non-breaking spaces so monospace spacing stays locked
        safe_line = esc(line).replace(" ", "&#160;")
        ascii_svg_rows.append(
            f'<text x="514" y="{y:.1f}" fill="url(#asciiGrad)" font-family="\'SFMono-Regular\',Consolas,\'Liberation Mono\',Menlo,monospace" font-size="7.4" xml:space="preserve">{safe_line}</text>'
        )

    photo_layer = ""
    if photo_uri:
        photo_layer = (
            f'<image href="{photo_uri}" x="28" y="28" width="428" height="428" clip-path="url(#photoClip)" preserveAspectRatio="xMidYMid slice"/>'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="484" viewBox="0 0 1200 484" fill="none" role="img" aria-label="Nilesh Kumar Nayak Portrait and ASCII Matrix">
  <defs>
    <linearGradient id="psBg" x1="0" y1="0" x2="1200" y2="484" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#060914"/>
      <stop offset="50%" stop-color="#0b1122"/>
      <stop offset="100%" stop-color="#070b16"/>
    </linearGradient>
    <linearGradient id="psBorder" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#8b5cf6" stop-opacity="0.65"/>
      <stop offset="50%" stop-color="#22d3ee" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#34d399" stop-opacity="0.55"/>
    </linearGradient>
    <linearGradient id="asciiGrad" gradientUnits="userSpaceOnUse" x1="514" y1="0" x2="1208" y2="0" spreadMethod="repeat">
      <stop offset="0%" stop-color="#ff5f6d"/>
      <stop offset="20%" stop-color="#ffc371"/>
      <stop offset="40%" stop-color="#34d399"/>
      <stop offset="60%" stop-color="#22d3ee"/>
      <stop offset="80%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#ff5f6d"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="694 0" dur="6.5s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="scanLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="50%" stop-color="#22d3ee" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="photoClip"><rect x="28" y="28" width="428" height="428" rx="18"/></clipPath>
    <filter id="hudGlow" x="-10%" y="-10%" width="120%" height="120%">
      <feGaussianBlur stdDeviation="4"/>
    </filter>
  </defs>

  <rect x="1" y="1" width="1198" height="482" rx="22" fill="url(#psBg)" stroke="url(#psBorder)" stroke-width="1.5"/>

  <!-- Left Panel: Real Cyber Portrait -->
  <rect x="24" y="24" width="436" height="436" rx="20" fill="none" stroke="#8b5cf6" stroke-width="2.5" filter="url(#hudGlow)" opacity="0.28">
    <animate attributeName="opacity" values="0.18;0.45;0.18" dur="4s" repeatCount="indefinite"/>
  </rect>
  <rect x="24" y="24" width="436" height="436" rx="20" fill="#0d1322" stroke="#8b5cf6" stroke-opacity="0.6" stroke-width="1.5"/>
  {photo_layer}
  <g clip-path="url(#photoClip)">
    <rect x="28" y="28" width="428" height="3" fill="url(#scanLine)">
      <animate attributeName="y" values="28;452;28" dur="5.2s" repeatCount="indefinite"/>
    </rect>
    <rect x="28" y="394" width="428" height="62" fill="#060914" fill-opacity="0.78"/>
    <text x="48" y="422" fill="#f8fafc" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif" font-size="16" font-weight="800">Nilesh Kumar Nayak</text>
    <text x="48" y="442" fill="#67e8f9" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="11.5" font-weight="700">DEVELOPER_ID // @nilesshkumarnayak-bot</text>
  </g>
  <!-- HUD Corner Brackets -->
  <path d="M24 52V24H52M432 24H460V52M24 432V460H52M432 460H460V432" stroke="#22d3ee" stroke-width="2.5" stroke-linecap="round"/>

  <!-- Right Panel: Animated Rainbow ASCII Matrix -->
  <rect x="482" y="24" width="694" height="436" rx="20" fill="#070b15" stroke="#22d3ee" stroke-opacity="0.45" stroke-width="1.4"/>
  <rect x="482" y="24" width="694" height="38" rx="20" fill="#0f172a"/>
  <rect x="482" y="44" width="694" height="18" fill="#0f172a"/>
  <circle cx="508" cy="43" r="5" fill="#fb7185"/>
  <circle cx="526" cy="43" r="5" fill="#fbbf24"/>
  <circle cx="544" cy="43" r="5" fill="#34d399"/>
  <text x="568" y="47" fill="#94a3b8" font-family="'SFMono-Regular',Consolas,Menlo,monospace" font-size="12">nilesh@matrix:~ $ ascii-portrait --render --neon</text>
  <rect x="920" y="36" width="7" height="14" fill="#22d3ee">
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>
  </rect>
  {''.join(ascii_svg_rows)}
</svg>"""
    write_svg("portrait-showcase.svg", svg)


def main() -> None:
    stats_path = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    stats = {}
    if stats_path and stats_path.exists():
        stats = json.loads(stats_path.read_text(encoding="utf-8"))

    render_hero_banner()
    render_about_card()
    render_portrait_showcase()

    for slug, kicker, title, accent in [
        ("skills", "01 // ARSENAL", "Tech Stack & Engineering Tools", "#8b5cf6"),
        ("portrait", "02 // IDENTITY", "Developer Portrait & ASCII Matrix", "#22d3ee"),
        ("projects", "03 // OPEN SOURCE", "Featured Projects & Releases", "#22d3ee"),
        ("services", "04 // CAPABILITIES", "What I Architect & Ship", "#34d399"),
        ("stats", "05 // TELEMETRY", "GitHub Stats & Languages", "#f472b6"),
        ("activity", "06 // CODING CADENCE", "Spent My Time", "#22d3ee"),
        ("snake", "07 // CONTRIBUTION GRAPH", "Contribution Snake", "#34d399"),
        ("connect", "08 // CONNECT", "Find Me Online", "#8b5cf6"),
    ]:
        render_heading(slug, kicker, title, accent)

    skills = [
        ("kotlin", "Kotlin", "ANDROID PRIMARY", "#A97BFF", '<path d="M2 2h20L12 12l10 10H2V2z" fill="#A97BFF"/>'),
        ("android", "Android SDK", "MOBILE APPS", "#3DDC84", '<path d="M6 10h12v9a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2v-9zm1.5-5.5l1.3 2.2A7 7 0 0 1 12 6c1.2 0 2.3.3 3.2.7l1.3-2.2 1.2.7-1.2 2A6.5 6.5 0 0 1 18 10H6a6.5 6.5 0 0 1 1.5-2.8l-1.2-2 1.2-.7z" fill="#3DDC84"/>'),
        ("compose", "Jetpack Compose", "DECLARATIVE UI", "#4285F4", '<path d="M12 2l9 5v10l-9 5-9-5V7l9-5zm0 4.2L6.8 9.1v5.8L12 17.8l5.2-2.9V9.1L12 6.2z" fill="#4285F4"/>'),
        ("gradle", "Gradle", "BUILD SYSTEM", "#22d3ee", '<circle cx="12" cy="12" r="9" stroke="#22d3ee" stroke-width="2.4" fill="none"/><circle cx="12" cy="12" r="3.5" fill="#22d3ee"/>'),
        ("typescript", "TypeScript", "TYPED WEB", "#3178C6", '<rect x="2" y="2" width="20" height="20" rx="4" fill="#3178C6"/><text x="12" y="16.5" text-anchor="middle" fill="#fff" font-family="sans-serif" font-size="11" font-weight="800">TS</text>'),
        ("javascript", "JavaScript", "FRONTEND / DOM", "#F7DF1E", '<rect x="2" y="2" width="20" height="20" rx="4" fill="#F7DF1E"/><text x="12" y="16.5" text-anchor="middle" fill="#111" font-family="sans-serif" font-size="11" font-weight="800">JS</text>'),
        ("react", "React", "UI COMPONENTS", "#61DAFB", '<circle cx="12" cy="12" r="2.3" fill="#61DAFB"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" stroke="#61DAFB" stroke-width="1.6" fill="none"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" stroke="#61DAFB" stroke-width="1.6" fill="none" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" stroke="#61DAFB" stroke-width="1.6" fill="none" transform="rotate(120 12 12)"/>'),
        ("tailwind", "Tailwind CSS", "UTILITY STYLING", "#38BDF8", '<path d="M12 6c-3.2 0-5.2 1.6-6 4.8 1.2-1.6 2.6-2.2 4.2-1.8.9.2 1.6.9 2.3 1.6C13.7 11.8 15 13 18 13c3.2 0 5.2-1.6 6-4.8-1.2 1.6-2.6 2.2-4.2 1.8-.9-.2-1.6-.9-2.3-1.6C16.3 7.2 15 6 12 6zm-6 7.2C2.8 13.2.8 14.8 0 18c1.2-1.6 2.6-2.2 4.2-1.8.9.2 1.6.9 2.3 1.6C7.7 19 9 20.2 12 20.2c3.2 0 5.2-1.6 6-4.8-1.2 1.6-2.6 2.2-4.2 1.8-.9-.2-1.6-.9-2.3-1.6-1.2-1.2-2.5-2.4-5.5-2.4z" fill="#38BDF8"/>'),
        ("html", "HTML5", "SEMANTIC MARKUP", "#E34F26", '<path d="M3 2h18l-1.6 18.2L12 22l-7.4-1.8L3 2zm4 5.5l.3 3.5h8.2l-.3 3.3-3.2.9-3.2-.9-.2-2.2H6.5l.4 4.4L12 18l5.1-1.5.7-7.5H8.8l-.2-1.5h9.4l.2-2H6.8z" fill="#E34F26"/>'),
        ("css", "CSS3", "ANIMATIONS / GRID", "#264DE4", '<path d="M3 2h18l-1.6 18.2L12 22l-7.4-1.8L3 2zm3.8 5.5l.2 2h7.6l-.2 2H7.2l.2 2h6.8l-.3 3.1-1.9.6-1.9-.6-.1-1.3H8l.2 2.8 3.8 1.1 3.8-1.1.5-5.6.3-3 .2-2H6.8z" fill="#38bdf8"/>'),
        ("php", "PHP", "BACKEND APIS", "#8892BF", '<ellipse cx="12" cy="12" rx="10" ry="6.5" fill="#8892BF"/><text x="12" y="15" text-anchor="middle" fill="#0d1322" font-family="sans-serif" font-size="8.5" font-weight="900">PHP</text>'),
        ("mariadb", "MariaDB / SQL", "DATABASE", "#00B4D8", '<ellipse cx="12" cy="6" rx="8" ry="3" stroke="#00B4D8" stroke-width="2" fill="none"/><path d="M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3" stroke="#00B4D8" stroke-width="2" fill="none"/>'),
        ("firebase", "Firebase", "AUTH & PUSH", "#FFCA28", '<path d="M5 18L7.5 3.5 12 11l3-5 4 12-7 4-7-4z" fill="#FFCA28"/>'),
        ("nodejs", "Node.js", "RUNTIME / TOOLS", "#5FA04E", '<path d="M12 2l8.5 4.9v9.8L12 21.6l-8.5-4.9V6.9L12 2z" stroke="#5FA04E" stroke-width="2" fill="none"/><text x="12" y="15" text-anchor="middle" fill="#5FA04E" font-family="sans-serif" font-size="8" font-weight="800">JS</text>'),
        ("git", "Git & GitHub", "CI/CD & WORKFLOW", "#F05032", '<circle cx="7" cy="6" r="2.2" fill="#F05032"/><circle cx="17" cy="12" r="2.2" fill="#F05032"/><circle cx="7" cy="18" r="2.2" fill="#F05032"/><path d="M7 8.2v7.6M9 7l6 3.8" stroke="#F05032" stroke-width="2"/>'),
        ("linux", "Linux / Termux", "SERVER & SHELL", "#34d399", '<rect x="3" y="4" width="18" height="16" rx="3" stroke="#34d399" stroke-width="2" fill="none"/><path d="M7 10l3 2.5L7 15m5 0h5" stroke="#34d399" stroke-width="2" stroke-linecap="round"/>'),
    ]
    for i, (slug, name, tag, color, icon_svg) in enumerate(skills):
        render_skill_card(slug, name, tag, color, icon_svg, delay=i * 0.15)

    projects = [
        ("vybora", "VYBORA Music", "Open-source Android music player crafted in", "Kotlin & Material You with GitHub Releases.", ["Kotlin", "Android", "GPL-3.0"], "View Repo ->", "#8b5cf6"),
        ("royal-beats", "Royal Beats Official", "Full-stack music platform split across dedicated", "User Player & Admin Control repositories.", ["TypeScript", "Music App", "Full-Stack"], "Explore App ->", "#22d3ee"),
        ("3d-portfolio", "3D Interactive Portfolio", "Interactive 3D developer portfolio with smooth", "motion design and responsive architecture.", ["3D Web", "TypeScript", "UI/UX"], "View Code ->", "#a78bfa"),
        ("cinevanta", "CineVanta Android", "Android app release channel and versioned", "APK distribution pipeline on GitHub.", ["Android", "APK Releases", "Mobile"], "Releases ->", "#34d399"),
        ("portfolio", "Personal Portfolio", "Primary developer showcase hosted live via", "GitHub Pages with structured SEO metadata.", ["HTML/CSS", "JavaScript", "Live Site"], "Visit Site ->", "#38bdf8"),
        ("personalblog", "PersonalBlog", "Minimal web publishing & blogging frontend", "built for clean reading on desktop & mobile.", ["Web", "Frontend", "Open Source"], "View Repo ->", "#f59e0b"),
    ]
    for i, (slug, title, d1, d2, tags, cta, color) in enumerate(projects):
        render_project_card(slug, title, d1, d2, tags, cta, color, delay=i * 0.25)

    services = [
        ("android", "Android Engineering", "Native Kotlin apps, Jetpack Compose UI,", "media playback engines & APK release pipelines.", "#3DDC84", '<path d="M6 10h12v9a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2v-9z" fill="#3DDC84"/>'),
        ("web", "Modern Web & 3D UI", "High-impact responsive websites, 3D scenes,", "and sleek dark-glass developer experiences.", "#22d3ee", '<circle cx="12" cy="12" r="9" stroke="#22d3ee" stroke-width="2" fill="none"/>'),
        ("backend", "Backend & REST APIs", "Custom PHP & Node.js endpoints, auth flows,", "admin dashboards, and payment integrations.", "#8b5cf6", '<path d="M4 7h16v4H4zm0 6h16v4H4z" fill="#8b5cf6"/>'),
        ("cloud", "Databases & Automation", "MariaDB/MySQL schemas, Firebase, Termux/VPS", "deployments, and GitHub Actions workflows.", "#f59e0b", '<ellipse cx="12" cy="7" rx="8" ry="3" stroke="#f59e0b" stroke-width="2" fill="none"/><path d="M4 7v10c0 1.7 3.6 3 8 3s8-1.3 8-3V7" stroke="#f59e0b" stroke-width="2" fill="none"/>'),
    ]
    for slug, title, l1, l2, color, icon in services:
        render_service_card(slug, title, l1, l2, color, icon)

    socials = [
        ("portfolio", "Portfolio Website", "nilesshkumarnayak-bot.github.io", "#8b5cf6", '<circle cx="12" cy="12" r="9" stroke="#8b5cf6" stroke-width="2" fill="none"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18" stroke="#8b5cf6" stroke-width="1.6" fill="none"/>'),
        ("telegram", "Telegram", "@Developereeu", "#229ED9", '<path d="M21 4L2 11.5l6.5 2.2L18 7.5l-7.2 7.5.3 4.5 3.2-3 4.2 3.1L21 4z" fill="#229ED9"/>'),
        ("github", "GitHub", "@nilesshkumarnayak-bot", "#22d3ee", '<path d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.5-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.3 1.1 2.9.8.1-.6.3-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5a3.9 3.9 0 0 1 1-2.7 3.6 3.6 0 0 1 .1-2.7s.8-.3 2.8 1a9.5 9.5 0 0 1 5 0c2-1.3 2.8-1 2.8-1a3.6 3.6 0 0 1 .1 2.7 3.9 3.9 0 0 1 1 2.7c0 3.9-2.4 4.7-4.6 5 .4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A10 10 0 0 0 12 2z" fill="#22d3ee"/>'),
    ]
    for slug, label, handle, color, icon in socials:
        render_social_card(slug, label, handle, color, icon)

    render_stats_dashboard(stats)
    render_activity_dashboard(stats)
    render_cta_and_footer()


if __name__ == "__main__":
    main()
