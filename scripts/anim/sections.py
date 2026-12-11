"""Section and card background animations (CSS-animated, transparent, static under reduced motion).
Usage: python3 scripts/anim/sections.py . [page ...]"""
import math
import pathlib
import random
import sys

from common import G0, G1, G2, G3

BASE = ("text{font:600 11px ui-monospace,Menlo,monospace;letter-spacing:2px;fill:#C9A24B}"
        "@media (prefers-reduced-motion: reduce){*{animation:none!important}}")


def svg(w, h, css, body, align="xMidYMin slice", fs=11):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'preserveAspectRatio="{align}" aria-hidden="true"><style>{css}{BASE}text{{font-size:{fs}px}}</style>{body}</svg>')


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


# ---- home: domain pillar overlays (300 x 460, motif in the top band) ----

def pillar_sw():
    css = (".l{transform-box:fill-box;transform-origin:left;animation:l 6s ease-out infinite}"
           "@keyframes l{0%{transform:scaleX(0)}25%,85%{transform:scaleX(1)}100%{transform:scaleX(1);opacity:0}}"
           ".k{animation:k 1s steps(1) infinite}@keyframes k{50%{opacity:0}}"
           ".b{animation:b 5s linear infinite}@keyframes b{to{transform:translateY(60px)}}"
           ".p{animation:p 3s ease-in infinite}@keyframes p{0%{transform:translateY(0);opacity:0}15%{opacity:1}100%{transform:translateY(-130px);opacity:0}}")
    body = (f'<rect x="12" y="4" width="176" height="128" rx="6" fill="#050505" fill-opacity=".82" stroke="{G1}"/>'
            f'<path d="M12 18H188" stroke="{G0}"/>'
            + "".join(f'<circle cx="{22 + i * 9}" cy="11" r="2.5" fill="{G1}"/>' for i in range(3)))
    rows = [(0, .7), (1, .5), (1, .8), (2, .4), (1, .6), (0, .3)]
    for i, (ind, w) in enumerate(rows):
        y = 28 + i * 16
        body += (f'<rect class="l" style="animation-delay:{i * .5:.1f}s" x="{24 + ind * 16}" y="{y}" '
                 f'width="{f(150 * w)}" height="7" rx="3" fill="{G3}"/>')
    body += f'<rect class="k" x="{24 + 150 * .3 + 6:.0f}" y="106" width="7" height="12" fill="{G3}"/>'
    # layer stack: bare metal to browser
    for k in range(4):
        y = 190 - k * 34
        body += (f'<path d="M190 {y}l40-14 40 14-40 14z" fill="#050505" fill-opacity=".75" stroke="{G2}" '
                 f'stroke-opacity="{.5 + k * .15:.2f}"/>')
    for k in range(3):
        body += (f'<rect class="p" style="animation-delay:{k:.0f}s" x="227" y="186" width="6" height="6" '
                 f'transform-origin="230 189" fill="{G3}"/>')
    col = "".join(f'<text x="282" y="{y}" text-anchor="middle" style="font-size:9px;fill:{G0}">{"01"[(y // 15) % 2]}</text>'
                  for y in range(-60, 230, 15))
    body += f'<g class="b">{col}</g>'
    return svg(300, 460, css, body)


def pillar_ai():
    css = (".e{stroke:#F6E6B0;stroke-width:1.5;stroke-dasharray:5 60;fill:none;animation:e 2.4s linear infinite}"
           "@keyframes e{to{stroke-dashoffset:-65}}"
           ".n{animation:n 3s ease-in-out infinite}@keyframes n{50%{fill-opacity:1;r:6px}}")
    layers = [(40, [60, 120, 180]), (120, [40, 95, 150, 205]), (200, [60, 120, 180]), (270, [120])]
    body = ""
    k = 0
    for (x1, ys1), (x2, ys2) in zip(layers, layers[1:]):
        for y1 in ys1:
            for y2 in ys2:
                d = f"M{x1} {y1}L{x2} {y2}"
                body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".45"/>'
                body += f'<path class="e" style="animation-delay:-{(k * .37) % 2.4:.2f}s" d="{d}"/>'
                k += 1
    for j, (x, ys) in enumerate(layers):
        for i, y in enumerate(ys):
            body += (f'<circle class="n" style="animation-delay:-{(i + j * 2) * .4:.1f}s" cx="{x}" cy="{y}" r="4" '
                     f'fill="{G2}" fill-opacity=".5" stroke="{G3}"/>')
    return svg(300, 460, css, body)


def pillar_quant():
    css = (".c{opacity:0;animation:c 8s linear infinite}@keyframes c{3%,80%{opacity:1}92%,100%{opacity:0}}"
           ".q{stroke-dasharray:400;stroke-dashoffset:400;animation:q 8s linear infinite}"
           "@keyframes q{75%,100%{stroke-dashoffset:0}}"
           ".v{animation:v 2s ease-in-out infinite}@keyframes v{50%{opacity:.3}}")
    body = ""
    price, pts = 150.0, []
    seq = [1, -1, 1, 1, -1, 1, -1, -1, 1, 1, 1, -1, 1, 1]
    for i, s in enumerate(seq):
        o, c = price, price - s * (8 + (i * 7) % 13)
        x = 20 + i * 19
        hi, lo = min(o, c) - 6 - i % 4, max(o, c) + 5 + i % 3
        col = G2 if s > 0 else G0
        body += (f'<g class="c" style="animation-delay:{i * .45:.2f}s"><path d="M{x} {hi}V{lo}" stroke="{col}"/>'
                 f'<rect x="{x - 5}" y="{min(o, c)}" width="10" height="{abs(o - c):.0f}" fill="{col}" fill-opacity=".8"/></g>')
        pts.append(f"{x} {c:.0f}")
        price = c
    body += f'<path class="q" d="M{" L".join(pts)}" fill="none" stroke="{G3}" stroke-width="1.5"/>'
    body += f'<path class="v" d="M10 112H290" stroke="{G1}" stroke-dasharray="3 5"/>'
    for i in range(10):
        h = 10 + (i * 37) % 40
        body += f'<rect x="{20 + i * 27}" y="{235 - h}" width="18" height="{h}" fill="{G0}" fill-opacity=".35"/>'
    return svg(300, 460, css, body)


def pillar_ent():
    css = (".t{animation:t 4s ease-in-out infinite}@keyframes t{50%{fill-opacity:.65}}"
           ".w{stroke-dasharray:3 9;animation:w 1.5s linear infinite}@keyframes w{to{stroke-dashoffset:-12}}")
    body = ""
    cubes = []
    for r in range(3):
        for c in range(3):
            x = 150 + (c - r) * 44
            y = 50 + (c + r) * 26
            cubes.append((x, y))
    for (x1, y1), (x2, y2) in zip(cubes, cubes[1:]):
        body += f'<path class="w" d="M{x1} {y1 + 6}L{x2} {y2 + 6}" stroke="{G3}" fill="none"/>'
    for i, (x, y) in enumerate(sorted(cubes, key=lambda p: p[1])):
        body += (f'<path d="M{x - 24} {y}l24 14v30l-24-14z" fill="{G0}" fill-opacity=".35" stroke="{G1}" stroke-opacity=".7"/>'
                 f'<path d="M{x + 24} {y}l-24 14v30l24-14z" fill="{G0}" fill-opacity=".2" stroke="{G1}" stroke-opacity=".7"/>'
                 f'<path class="t" style="animation-delay:-{(i * .7) % 4:.1f}s" d="M{x} {y - 14}l24 14-24 14-24-14z" '
                 f'fill="{G2}" fill-opacity=".15" stroke="{G2}"/>')
    return svg(300, 460, css, body)


# ---- home: method banner (eleven stages, readiness at five, dry run at seven) ----

def method_line():
    w, h, x0, x1, y, dur = 1200, 190, 560, 1170, 80, 11
    css = (f".u{{stroke-dasharray:8 200;stroke-dashoffset:8;animation:u {dur}s linear infinite}}"
           f"@keyframes u{{85%,100%{{stroke-dashoffset:-100}}}}"
           f".s{{animation:s {dur}s ease-out infinite}}"
           "@keyframes s{0%{fill-opacity:.12}3%{fill-opacity:1}40%,100%{fill-opacity:.12}}"
           ".r{transform-box:fill-box;transform-origin:center;animation:r 6s linear infinite}@keyframes r{to{transform:rotate(360deg)}}"
           ".g{animation:g 3s ease-in-out infinite}@keyframes g{50%{opacity:.35}}")
    body = f'<path d="M{x0} {y}H{x1}" stroke="{G1}" stroke-width="2"/>'
    body += f'<path class="u" pathLength="100" d="M{x0} {y}H{x1}" stroke="{G3}" stroke-width="5" stroke-linecap="round"/>'
    for i in range(11):
        x = x0 + (x1 - x0) * i / 10
        delay = dur * .85 * (10 * i) / 108
        big = i in (4, 6)
        s = 18 if big else 12
        body += (f'<path class="s" style="animation-delay:{delay:.2f}s" d="M{x:.0f} {y - s}l{s} {s}-{s} {s}-{s}-{s}z" '
                 f'fill="{G2}" fill-opacity=".12" stroke="{G3 if big else G2}" stroke-width="2"/>')
        body += f'<text x="{x:.0f}" y="{y - 30}" text-anchor="middle" style="fill:{G1}">{i + 1:02d}</text>'
    xr, xd = x0 + (x1 - x0) * .4, x0 + (x1 - x0) * .6
    body += (f'<g class="g"><path d="M{xr:.0f} {y + 24}V{y + 52}" stroke="{G2}" stroke-dasharray="2 4"/>'
             f'<text x="{xr:.0f}" y="{y + 72}" text-anchor="middle">READINESS</text></g>')
    body += (f'<circle class="r" cx="{xd:.0f}" cy="{y}" r="30" fill="none" stroke="{G3}" stroke-width="1.5" stroke-dasharray="6 6"/>'
             f'<text x="{xd:.0f}" y="{y + 72}" text-anchor="middle">DRY RUN</text>')
    body += f'<text x="{x1 - 20}" y="{y + 72}" text-anchor="middle">REVIEW</text>'
    return svg(w, h, css, body, "xMaxYMid meet", 14)


# ---- section banners (760 x 280, anchored right, cropped) ----

SW_W, SW_H = 760, 280


def band(css, body):
    return svg(SW_W, SW_H, css, body, "xMaxYMid slice")


def flow(d, cls="fl", delay=0.0, w=1.5):
    return f'<path class="{cls}" style="animation-delay:-{delay:.2f}s" d="{d}" fill="none" stroke="{G3}" stroke-width="{w}"/>'


FLOW = (".fl{stroke-dasharray:12 260;animation:fl 3s linear infinite}@keyframes fl{to{stroke-dashoffset:-272}}")


def sec_systems():
    """Memory map: cells allocate in sequence, the heap pointer walks, the stack grows down."""
    css = ("@keyframes a{0%,100%{fill-opacity:.08}12%,58%{fill-opacity:.7}}.a{animation:a 6s ease-in-out infinite}"
           "@keyframes hp{0%{transform:translateX(0)}84%,100%{transform:translateX(360px)}}"
           ".hp{animation:hp 6s steps(10) infinite}"
           "@keyframes sp{0%,100%{transform:translateY(0)}50%{transform:translateY(78px)}}"
           ".sp{animation:sp 6s ease-in-out infinite}")
    body = f'<defs><rect id="m" width="28" height="19" rx="2" fill="{G2}" stroke="{G0}"/></defs>'
    for r in range(5):
        for c in range(10):
            body += (f'<use class="a" style="animation-delay:{((r * 10 + c) % 20) * .26:.2f}s" href="#m" '
                     f'x="{320 + c * 40}" y="{64 + r * 32}"/>')
    body += f'<text x="320" y="46">HEAP</text><text x="150" y="46">STACK</text>'
    body += f'<g class="hp"><path d="M326 56l14 0-7-10z" fill="{G3}"/></g>'
    for i in range(5):
        body += (f'<rect x="150" y="{64 + i * 32}" width="104" height="19" rx="2" fill="{G0}" fill-opacity=".28" '
                 f'stroke="{G1}" stroke-opacity=".55"/>')
    body += f'<g class="sp"><path d="M118 66h22l-11 13z" fill="{G3}"/></g>'
    body += f'<path d="M288 34V250" stroke="{G1}" stroke-opacity=".5" stroke-dasharray="4 7"/>'
    return band(css, body)


def sec_services():
    """Clients call a gateway; requests fan out to services and responses return."""
    css = (FLOW + ".bk{stroke-dasharray:12 260;animation:bk 3s linear infinite}@keyframes bk{to{stroke-dashoffset:272}}"
           "@keyframes nd{0%,100%{fill-opacity:.15}50%{fill-opacity:.7}}.nd{animation:nd 3s ease-in-out infinite}")
    body = ""
    gx, gy = 360, 140
    for i, cy in enumerate((70, 140, 210)):
        body += (f'<rect x="40" y="{cy - 15}" width="62" height="30" rx="4" fill="#050505" fill-opacity=".7" stroke="{G1}"/>'
                 f'<path d="M102 {cy}H{gx - 46}" stroke="{G0}" stroke-opacity=".5"/>')
        body += flow(f"M102 {cy}H{gx - 46}", delay=i * .6)
    body += (f'<path d="M{gx} {gy - 56}l46 28v56l-46 28-46-28v-56z" fill="{G0}" fill-opacity=".2" stroke="{G2}"/>'
             f'<text x="{gx}" y="{gy + 4}" text-anchor="middle">API</text>')
    for i, sy in enumerate((54, 118, 182, 246)):
        body += (f'<rect class="nd" style="animation-delay:-{i * .5:.1f}s" x="610" y="{sy - 16}" width="110" height="32" '
                 f'rx="4" fill="{G2}" stroke="{G1}"/>')
        d = f"M{gx + 46} {gy}C500 {gy} 540 {sy} 610 {sy}"
        body += f'<path d="{d}" fill="none" stroke="{G0}" stroke-opacity=".45"/>'
        body += flow(d, "bk" if i % 2 else "fl", i * .45)
    return band(css, body)


def sec_scripting():
    """A shell prompt types a pipeline; chunks move between the piped stages."""
    css = (FLOW + ".t{transform-box:fill-box;transform-origin:left;animation:t 5s steps(1) infinite}"
           "@keyframes t{0%{transform:scaleX(0)}20%,88%{transform:scaleX(1)}100%{transform:scaleX(0)}}"
           ".k{animation:k 1s steps(1) infinite}@keyframes k{50%{opacity:0}}"
           "@keyframes st{0%,100%{stroke-opacity:.45}50%{stroke-opacity:1}}.st{animation:st 3s ease-in-out infinite}")
    body = (f'<rect x="60" y="34" width="420" height="104" rx="6" fill="#050505" fill-opacity=".82" stroke="{G1}"/>'
            f'<path d="M60 52H480" stroke="{G0}"/>')
    body += "".join(f'<circle cx="{74 + i * 11}" cy="43" r="3" fill="{G1}"/>' for i in range(3))
    body += f'<text x="78" y="78" style="fill:{G2}">$</text>'
    for i, w in enumerate((176, 128, 92)):
        body += (f'<rect class="t" style="animation-delay:{i * .55:.2f}s" x="96" y="{70 + i * 22}" width="{w}" '
                 f'height="9" rx="2" fill="{G3}" fill-opacity=".75"/>')
    body += f'<rect class="k" x="194" y="114" width="8" height="9" fill="{G3}"/>'
    for i, x in enumerate((100, 300, 500)):
        body += (f'<rect class="st" style="animation-delay:-{i:.0f}s" x="{x}" y="186" width="130" height="56" rx="5" '
                 f'fill="{G0}" fill-opacity=".18" stroke="{G2}"/>')
        if i < 2:
            body += f'<path d="M{x + 130} 214H{x + 200}" stroke="{G0}" stroke-opacity=".5"/>' + flow(f"M{x + 130} 214H{x + 200}", delay=i * .8)
        body += f'<text x="{x + 65}" y="218" text-anchor="middle">{"|"}</text>'
    return band(css, body)


def sec_platforms():
    """One core ships to a desktop window and a phone; both draw their content."""
    css = (FLOW + ".d{stroke-dasharray:150;stroke-dashoffset:150;animation:d 5s ease-out infinite}"
           "@keyframes d{10%{stroke-dashoffset:150}60%,100%{stroke-dashoffset:0}}"
           "@keyframes co{0%,100%{fill-opacity:.15}50%{fill-opacity:.6}}.co{animation:co 4s ease-in-out infinite}")
    body = (f'<rect x="300" y="46" width="300" height="186" rx="7" fill="#050505" fill-opacity=".78" stroke="{G1}"/>'
            f'<path d="M300 68H600" stroke="{G0}"/>'
            f'<path d="M402 232h96v14h-96z" fill="{G0}" fill-opacity=".35" stroke="{G1}" stroke-opacity=".6"/>')
    body += "".join(f'<circle cx="{314 + i * 12}" cy="57" r="3.5" fill="{G1}"/>' for i in range(3))
    for i, w in enumerate((210, 150, 182, 118)):
        body += (f'<path class="d" style="animation-delay:{i * .4:.1f}s" d="M322 {94 + i * 30}h{w}" stroke="{G3}" '
                 f'stroke-width="7" stroke-opacity=".6" stroke-linecap="round"/>')
    body += (f'<rect x="636" y="66" width="86" height="156" rx="12" fill="#050505" fill-opacity=".78" stroke="{G1}"/>'
             f'<path d="M666 78h26" stroke="{G2}" stroke-width="2"/>')
    for i, w in enumerate((54, 38, 46)):
        body += (f'<path class="d" style="animation-delay:{.6 + i * .4:.1f}s" d="M650 {104 + i * 30}h{w}" stroke="{G3}" '
                 f'stroke-width="6" stroke-opacity=".55" stroke-linecap="round"/>')
    body += (f'<path class="co" d="M150 139l44-44 44 44-44 44z" fill="{G2}" stroke="{G3}"/>'
             f'<text x="194" y="214" text-anchor="middle">ONE CORE</text>')
    for i, d in enumerate((f"M238 130C266 120 274 108 300 104", f"M238 150C280 182 560 212 636 180")):
        body += f'<path d="{d}" fill="none" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, delay=i * 1.1)
    return band(css, body)


def sec_embedded():
    """RTOS timing channels scan, an interrupt fires against a deadline, the bus carries frames."""
    css = (".w{stroke-dasharray:760;stroke-dashoffset:760;animation:w 5s linear infinite}"
           "@keyframes w{72%,100%{stroke-dashoffset:0}}"
           "@keyframes isr{0%,34%,100%{opacity:0}44%,58%{opacity:1}}.isr{animation:isr 5s ease-out infinite}"
           ".bus{stroke-dasharray:5 11;animation:bus 1.1s linear infinite}@keyframes bus{to{stroke-dashoffset:-16}}"
           "@keyframes dl{0%,100%{stroke-opacity:1}50%{stroke-opacity:.25}}.dl{animation:dl 2.4s ease-in-out infinite}")
    body = ""
    pats = [[1, 0, 1, 1, 0, 0, 1, 0, 1, 1], [0, 1, 1, 0, 1, 0, 0, 1, 1, 0], [1, 1, 0, 0, 1, 1, 0, 1, 0, 0]]
    for ch, bits in enumerate(pats):
        y0, x = 52 + ch * 58, 150
        d, prev = f"M150 {y0 + (0 if bits[0] else 26)}", bits[0]
        for b in bits[1:]:
            x += 50
            if b != prev:
                d += f"H{x}V{y0 + (0 if b else 26)}"
                prev = b
        d += "H690"
        body += (f'<path d="{d}" fill="none" stroke="{G1}" stroke-opacity=".3"/>'
                 f'<path class="w" style="animation-delay:-{ch * .35:.2f}s" d="{d}" fill="none" stroke="{G3}" stroke-width="1.5"/>'
                 f'<text x="100" y="{y0 + 22}">CH{ch}</text>')
    body += (f'<path class="dl" d="M560 34V232" stroke="{G2}" stroke-dasharray="6 5"/>'
             f'<text x="560" y="26" text-anchor="middle">DEADLINE</text>')
    body += (f'<g class="isr"><path d="M400 232l16-34h-11l13-26-24 34h11z" fill="{G3}"/>'
             f'<text x="416" y="252" text-anchor="middle">ISR</text></g>')
    body += (f'<path class="bus" d="M100 262H690" stroke="{G2}" stroke-width="2"/>'
             f'<text x="60" y="266">CAN</text>')
    return band(css, body)


def sec_data():
    """Records cross three transforms, each boundary reconciled with a tick."""
    css = (FLOW + "@keyframes rc{0%,100%{opacity:.2}50%{opacity:1}}.rc{animation:rc 3s ease-in-out infinite}"
           "@keyframes sg{0%,100%{fill-opacity:.14}50%{fill-opacity:.5}}.sg{animation:sg 3s ease-in-out infinite}"
           "@keyframes rec{0%{transform:translateX(0);opacity:0}8%{opacity:1}92%{opacity:1}100%{transform:translateX(506px);opacity:0}}"
           ".rec{animation:rec 4.5s linear infinite}")
    body = (f'<path d="M80 106c0-11 16-20 36-20s36 9 36 20v68c0 11-16 20-36 20s-36-9-36-20z" fill="{G0}" '
            f'fill-opacity=".2" stroke="{G1}"/>'
            f'<ellipse cx="116" cy="106" rx="36" ry="20" fill="{G0}" fill-opacity=".3" stroke="{G1}"/>'
            f'<text x="116" y="222" text-anchor="middle">SOURCE</text>')
    for i, x in enumerate((220, 380, 540)):
        body += (f'<rect class="sg" style="animation-delay:-{i:.0f}s" x="{x}" y="104" width="112" height="72" rx="5" '
                 f'fill="{G2}" stroke="{G1}"/>'
                 f'<text x="{x + 56}" y="146" text-anchor="middle">T{i + 1}</text>')
        d = f"M{x - 68} 140H{x}" if i else "M152 140H220"
        body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, delay=i * .7)
        body += (f'<path class="rc" style="animation-delay:-{i * .9:.1f}s" d="M{x - 40} 186l7 8 14-17" fill="none" '
                 f'stroke="{G3}" stroke-width="2"/>')
    body += f'<path d="M652 140H700" stroke="{G0}" stroke-opacity=".5"/>' + flow("M652 140H700", delay=1.4)
    for i in range(4):
        body += (f'<rect class="rec" style="animation-delay:-{i * 1.1:.2f}s" x="158" y="{124 + (i % 2) * 22}" '
                 f'width="12" height="12" rx="2" fill="{G3}" fill-opacity=".8"/>')
    return band(css, body)


def sec_storage():
    """Rows become columns, and a retention rollup folds the oldest buckets."""
    css = ("@keyframes rw{0%,100%{fill-opacity:.1}45%{fill-opacity:.65}}.rw{animation:rw 5s ease-in-out infinite}"
           "@keyframes cl{0%,40%{fill-opacity:.1}70%,100%{fill-opacity:.6}}.cl{animation:cl 5s ease-in-out infinite}"
           "@keyframes ro{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.45)}}"
           ".ro{transform-box:fill-box;transform-origin:bottom;animation:ro 4s ease-in-out infinite}"
           "@keyframes ar{0%,100%{opacity:.3}50%{opacity:1}}.ar{animation:ar 5s ease-in-out infinite}")
    body = f'<text x="130" y="48" text-anchor="middle">ROWS</text><text x="420" y="48" text-anchor="middle">COLUMNS</text>'
    for r in range(4):
        for c in range(4):
            body += (f'<rect class="rw" style="animation-delay:-{r * .6:.1f}s" x="{60 + c * 36}" y="{64 + r * 36}" '
                     f'width="30" height="30" rx="2" fill="{G2}" stroke="{G0}" stroke-opacity=".6"/>')
            body += (f'<rect class="cl" style="animation-delay:-{c * .6:.1f}s" x="{350 + c * 36}" y="{64 + r * 36}" '
                     f'width="30" height="30" rx="2" fill="{G2}" stroke="{G0}" stroke-opacity=".6"/>')
    body += (f'<path class="ar" d="M236 124h70l-14-12m14 12l-14 12" fill="none" stroke="{G3}" stroke-width="2"/>')
    body += f'<text x="620" y="48" text-anchor="middle">ROLLUP</text>'
    for i in range(6):
        h = 26 + ((i * 29) % 70)
        cls = ' class="ro"' if i < 3 else ""
        body += (f'<rect{cls} style="animation-delay:-{i * .5:.1f}s" x="{546 + i * 26}" y="{210 - h}" width="18" '
                 f'height="{h}" rx="2" fill="{G0}" fill-opacity=".45" stroke="{G1}" stroke-opacity=".5"/>')
    body += f'<path d="M540 216H700" stroke="{G1}" stroke-opacity=".6"/>'
    return band(css, body)


def sec_verification():
    """A suite turns pass in waves, coverage fills, fuzz input scatters."""
    css = ("@keyframes ps{0%,100%{fill-opacity:.08;stroke-opacity:.4}30%,70%{fill-opacity:.7;stroke-opacity:1}}"
           ".ps{animation:ps 6s ease-in-out infinite}"
           "@keyframes cv{0%{transform:scaleX(.08)}60%,100%{transform:scaleX(1)}}"
           ".cv{transform-box:fill-box;transform-origin:left;animation:cv 6s ease-out infinite}"
           "@keyframes fz{0%{opacity:0;transform:translate(0,0)}20%{opacity:1}100%{opacity:0;transform:translate(26px,-22px)}}"
           ".fz{animation:fz 2.6s ease-out infinite}")
    body = f'<text x="60" y="46">SUITE</text>'
    for r in range(4):
        for c in range(8):
            body += (f'<path class="ps" style="animation-delay:-{((r + c) % 8) * .55:.2f}s" '
                     f'd="M{74 + c * 40} {76 + r * 38}l13 13-13 13-13-13z" fill="{G2}" stroke="{G3}"/>')
    body += (f'<text x="60" y="252">COVERAGE</text>'
             f'<rect x="150" y="240" width="250" height="14" rx="7" fill="{G0}" fill-opacity=".2" stroke="{G1}" stroke-opacity=".6"/>'
             f'<rect class="cv" x="152" y="242" width="246" height="10" rx="5" fill="{G3}" fill-opacity=".7"/>')
    body += f'<text x="600" y="46" text-anchor="middle">FUZZ</text>'
    for i in range(10):
        body += (f'<rect class="fz" style="animation-delay:-{i * .26:.2f}s" x="{520 + (i * 23) % 150}" '
                 f'y="{96 + (i * 37) % 110}" width="9" height="9" fill="{G3}"/>')
    body += (f'<path d="M700 86v120" stroke="{G2}" stroke-dasharray="5 6"/>'
             f'<text x="700" y="226" text-anchor="middle">PASS</text>')
    return band(css, body)


# ---- shared motifs, reused where several pages make the same claim ----

def stack_band(labels):
    """Isometric layers with packets rising through them."""
    css = ("@keyframes ly{0%,100%{fill-opacity:.12}50%{fill-opacity:.42}}.ly{animation:ly 5s ease-in-out infinite}"
           "@keyframes pk{0%{transform:translateY(0);opacity:0}12%{opacity:1}100%{transform:translateY(-176px);opacity:0}}"
           ".pk{animation:pk 3.4s ease-in infinite}")
    body = ""
    for k, lab in enumerate(labels):
        y = 232 - k * 44
        body += (f'<path class="ly" style="animation-delay:-{k * .7:.1f}s" d="M420 {y}l118-42 118 42-118 42z" '
                 f'fill="{G2}" stroke="{G1}" stroke-opacity="{.45 + k * .12:.2f}"/>')
        body += f'<text x="360" y="{y + 5}" text-anchor="end">{lab}</text>'
    for k in range(3):
        body += (f'<rect class="pk" style="animation-delay:-{k * 1.1:.1f}s" x="532" y="226" width="11" height="11" '
                 f'rx="2" fill="{G3}"/>')
    return band(css, body)


def stages_band(marks=(4, 6, 10)):
    """The eleven stages as diamonds with a pulse running the line."""
    x0, x1, y = 120, 700, 128
    css = (".u{stroke-dasharray:7 200;stroke-dashoffset:7;animation:u 9s linear infinite}"
           "@keyframes u{85%,100%{stroke-dashoffset:-100}}"
           "@keyframes s{0%{fill-opacity:.1}4%{fill-opacity:.95}42%,100%{fill-opacity:.1}}"
           ".s{animation:s 9s ease-out infinite}"
           ".r{transform-box:fill-box;transform-origin:center;animation:r 6s linear infinite}"
           "@keyframes r{to{transform:rotate(360deg)}}")
    body = (f'<path d="M{x0} {y}H{x1}" stroke="{G1}" stroke-width="2"/>'
            f'<path class="u" pathLength="100" d="M{x0} {y}H{x1}" stroke="{G3}" stroke-width="5" stroke-linecap="round"/>')
    for i in range(11):
        x = x0 + (x1 - x0) * i / 10
        big = i in marks[:2]
        s = 16 if big else 11
        body += (f'<path class="s" style="animation-delay:{9 * .85 * i / 10.8:.2f}s" d="M{x:.0f} {y - s}l{s} {s}-{s} {s}-{s}-{s}z" '
                 f'fill="{G2}" stroke="{G3 if big else G2}" stroke-width="2"/>')
        body += f'<text x="{x:.0f}" y="{y - 28}" text-anchor="middle">{i + 1:02d}</text>'
    xd = x0 + (x1 - x0) * marks[1] / 10
    body += f'<circle class="r" cx="{xd:.0f}" cy="{y}" r="28" fill="none" stroke="{G3}" stroke-dasharray="6 6"/>'
    body += f'<text x="{xd:.0f}" y="{y + 62}" text-anchor="middle">DRY RUN</text>'
    return band(css, body)


def shield_band(label="EVIDENCE"):
    """A shield under a scan sweep, with evidence ticks landing."""
    css = ("@keyframes sw{0%{transform:translateY(-10px);opacity:0}15%,85%{opacity:1}100%{transform:translateY(180px);opacity:0}}"
           ".sw{animation:sw 4s ease-in-out infinite}"
           "@keyframes tk{0%,100%{opacity:.15}50%{opacity:1}}.tk{animation:tk 3s ease-in-out infinite}")
    cx, cy = 560, 142
    body = (f'<path d="M{cx} {cy - 92}l78 30v62c0 48-36 76-78 92-42-16-78-44-78-92v-62z" fill="{G0}" '
            f'fill-opacity=".2" stroke="{G2}" stroke-width="2"/>'
            f'<g class="sw"><path d="M{cx - 78} {cy - 60}h156" stroke="{G3}" stroke-width="3" stroke-opacity=".8"/></g>'
            f'<path d="M{cx - 30} {cy + 4}l20 22 44-50" fill="none" stroke="{G3}" stroke-width="4"/>')
    for i in range(4):
        body += (f'<g class="tk" style="animation-delay:-{i * .7:.1f}s">'
                 f'<path d="M150 {72 + i * 42}l9 10 18-21" fill="none" stroke="{G3}" stroke-width="2"/>'
                 f'<path d="M190 {74 + i * 42}h{130 - i * 22}" stroke="{G1}" stroke-opacity=".6"/></g>')
    body += f'<text x="{cx}" y="{cy + 112}" text-anchor="middle">{label}</text>'
    return band(css, body)


def tiles_band(n=6):
    """A gallery of project tiles under a light sweep."""
    css = ("@keyframes tl{0%,100%{fill-opacity:.1;stroke-opacity:.45}30%,55%{fill-opacity:.5;stroke-opacity:1}}"
           ".tl{animation:tl 6s ease-in-out infinite}"
           "@keyframes sh{0%{transform:translateX(-180px)}100%{transform:translateX(760px)}}"
           ".sh{animation:sh 5s linear infinite}")
    body = ""
    for i in range(n):
        x, y = 100 + (i % 3) * 210, 54 + (i // 3) * 118
        body += (f'<rect class="tl" style="animation-delay:-{i * .8:.1f}s" x="{x}" y="{y}" width="180" height="94" '
                 f'rx="6" fill="{G2}" stroke="{G1}"/>'
                 f'<path d="M{x + 16} {y + 72}h{90 - i * 6}" stroke="{G3}" stroke-opacity=".5" stroke-width="3"/>')
    body += (f'<g class="sh"><path d="M0 20L80 20L40 260L-40 260z" fill="{G3}" fill-opacity=".07"/></g>')
    return band(css, body)


def sec_stack():
    return stack_band(("METAL", "KERNEL", "RUNTIME", "SERVICE", "BROWSER"))


# ---- about ----

def ab_opensource():
    """A commit line with branches merging back and releases tagged."""
    css = (".cm{stroke-dasharray:640;stroke-dashoffset:640;animation:cm 7s linear infinite}"
           "@keyframes cm{78%,100%{stroke-dashoffset:0}}"
           "@keyframes dt{0%{r:0;fill-opacity:0}10%{r:7px;fill-opacity:1}100%{r:7px;fill-opacity:.5}}"
           ".dt{animation:dt 7s ease-out infinite}"
           "@keyframes tg{0%,100%{opacity:.25}50%{opacity:1}}.tg{animation:tg 3s ease-in-out infinite}")
    main_d = "M80 170H680"
    body = (f'<path d="{main_d}" stroke="{G1}" stroke-opacity=".4" stroke-width="2"/>'
            f'<path class="cm" d="{main_d}" fill="none" stroke="{G3}" stroke-width="2"/>')
    for i, (a, b) in enumerate(((170, 330), (330, 500), (420, 620))):
        d = f"M{a} 170C{a + 40} 170 {a + 40} 86 {a + 90} 86H{b - 60}C{b - 10} 86 {b - 10} 170 {b} 170"
        body += (f'<path d="{d}" fill="none" stroke="{G0}" stroke-opacity=".55" stroke-dasharray="5 6"/>')
        body += (f'<circle class="dt" style="animation-delay:{i * 1.4 + .6:.1f}s" cx="{(a + b) // 2}" cy="86" r="7" '
                 f'fill="{G2}" stroke="{G3}"/>')
    for i in range(7):
        x = 80 + i * 100
        body += f'<circle class="dt" style="animation-delay:{i * .85:.2f}s" cx="{x}" cy="170" r="7" fill="{G2}" stroke="{G3}"/>'
    for i, x in enumerate((240, 480, 660)):
        body += (f'<g class="tg" style="animation-delay:-{i:.0f}s"><path d="M{x - 26} 222h52l10 13-10 13h-52z" '
                 f'fill="{G0}" fill-opacity=".3" stroke="{G2}"/><text x="{x + 2}" y="240" text-anchor="middle">v{i + 1}</text></g>')
    return band(css, body)


def ab_ecosystem():
    """Packages orbit a core, dependencies lighting as they resolve."""
    css = ("@keyframes orb{to{transform:rotate(360deg)}}"
           ".o1{transform-origin:520px 140px;animation:orb 26s linear infinite}"
           ".o2{transform-origin:520px 140px;animation:orb 18s linear infinite reverse}"
           + FLOW +
           "@keyframes cr{0%,100%{fill-opacity:.2}50%{fill-opacity:.7}}.cr{animation:cr 4s ease-in-out infinite}")
    cx, cy = 520, 140
    body = (f'<circle cx="{cx}" cy="{cy}" r="64" fill="none" stroke="{G0}" stroke-opacity=".4" stroke-dasharray="4 7"/>'
            f'<circle cx="{cx}" cy="{cy}" r="108" fill="none" stroke="{G0}" stroke-opacity=".3" stroke-dasharray="4 9"/>'
            f'<path class="cr" d="M{cx} {cy - 34}l34 34-34 34-34-34z" fill="{G2}" stroke="{G3}" stroke-width="2"/>')
    body += '<g class="o1">'
    for i, a in enumerate((0, 1.26, 2.51, 3.77, 5.03)):
        x, y = cx + 108 * math.cos(a), cy + 108 * math.sin(a)
        body += f'<rect x="{x - 15:.0f}" y="{y - 11:.0f}" width="30" height="22" rx="3" fill="{G0}" fill-opacity=".4" stroke="{G2}"/>'
    body += '</g><g class="o2">'
    for a in (0.5, 2.6, 4.7):
        x, y = cx + 64 * math.cos(a), cy + 64 * math.sin(a)
        body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{G2}" fill-opacity=".5" stroke="{G3}"/>'
    body += '</g>'
    for i, y in enumerate((70, 140, 210)):
        d = f"M120 {y}H{cx - 130}"
        body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".45"/>' + flow(d, delay=i * .9)
        body += f'<rect x="60" y="{y - 13}" width="56" height="26" rx="3" fill="#050505" fill-opacity=".65" stroke="{G1}"/>'
    return band(css, body)


def ab_rust_library():
    """Modules assemble into a crate; ownership passes and the version ticks."""
    css = ("@keyframes asm{0%{transform:translate(-40px,26px);opacity:0}30%,80%{transform:translate(0,0);opacity:1}"
           "100%{transform:translate(0,0);opacity:1}}.asm{animation:asm 6s ease-out infinite}"
           "@keyframes own{0%{transform:translateX(0);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateX(150px);opacity:0}}"
           ".own{animation:own 3.6s ease-in-out infinite}"
           "@keyframes vr{0%,100%{fill-opacity:.2}50%{fill-opacity:.85}}.vr{animation:vr 4s ease-in-out infinite}")
    body = ""
    for i in range(4):
        x, y = 110 + (i % 2) * 96, 70 + (i // 2) * 84
        body += (f'<g class="asm" style="animation-delay:-{i * .5:.1f}s"><rect x="{x}" y="{y}" width="80" height="64" '
                 f'rx="4" fill="{G0}" fill-opacity=".3" stroke="{G2}"/>'
                 f'<path d="M{x + 14} {y + 42}h52" stroke="{G3}" stroke-opacity=".55" stroke-width="3"/></g>')
    body += (f'<path d="M470 86l96-34 96 34v108l-96 34-96-34z" fill="{G0}" fill-opacity=".22" stroke="{G2}" stroke-width="2"/>'
             f'<path d="M470 86l96 34 96-34M566 120v108" fill="none" stroke="{G1}" stroke-opacity=".6"/>'
             f'<text x="566" y="256" text-anchor="middle">CRATE</text>')
    for i in range(2):
        body += (f'<g class="own" style="animation-delay:-{i * 1.8:.1f}s"><path d="M316 {112 + i * 50}h40l-8-9m8 9l-8 9" '
                 f'fill="none" stroke="{G3}" stroke-width="2"/></g>')
    body += (f'<g class="vr"><rect x="628" y="40" width="68" height="26" rx="13" fill="{G2}" stroke="{G3}"/>'
             f'<text x="662" y="58" text-anchor="middle">0.1</text></g>')
    return band(css, body)


# ---- ai & ml ----

def ai_mlops():
    """Train, evaluate, register, deploy — with a rollback arc and a live metric."""
    css = (FLOW + "@keyframes st{0%,100%{fill-opacity:.12}50%{fill-opacity:.55}}.st{animation:st 4s ease-in-out infinite}"
           ".rb{stroke-dasharray:10 240;animation:rb 4s linear infinite}@keyframes rb{to{stroke-dashoffset:250}}"
           "@keyframes gu{0%,100%{transform:rotate(-38deg)}50%{transform:rotate(34deg)}}"
           ".gu{transform-box:fill-box;transform-origin:bottom;animation:gu 5s ease-in-out infinite}")
    body = ""
    names = ("TRAIN", "EVAL", "REGISTRY", "DEPLOY")
    for i, nm in enumerate(names):
        x = 70 + i * 150
        body += (f'<rect class="st" style="animation-delay:-{i:.0f}s" x="{x}" y="92" width="118" height="68" rx="5" '
                 f'fill="{G2}" stroke="{G1}"/><text x="{x + 59}" y="132" text-anchor="middle">{nm}</text>')
        if i < 3:
            d = f"M{x + 118} 126H{x + 150}"
            body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".55"/>' + flow(d, delay=i * .8)
    rb = "M588 160C588 222 180 222 129 160"
    body += (f'<path d="{rb}" fill="none" stroke="{G0}" stroke-opacity=".4" stroke-dasharray="4 6"/>'
             f'<path class="rb" d="{rb}" fill="none" stroke="{G3}" stroke-width="1.5"/>'
             f'<text x="360" y="236" text-anchor="middle">ROLLBACK</text>')
    body += (f'<path d="M620 206a86 86 0 0 1 112 0" fill="none" stroke="{G1}" stroke-width="2"/>'
             f'<g class="gu"><path d="M676 206V132" stroke="{G3}" stroke-width="3"/></g>'
             f'<circle cx="676" cy="206" r="6" fill="{G3}"/>')
    return band(css, body)


def ai_quant():
    """Samples fall into a distribution, a fit line settles, residuals shrink."""
    css = ("@keyframes dp{0%{transform:translateY(-70px);opacity:0}25%{opacity:1}100%{transform:translateY(0);opacity:.85}}"
           ".dp{animation:dp 3.2s ease-in infinite}"
           ".ft{stroke-dasharray:420;stroke-dashoffset:420;animation:ft 6s ease-out infinite}"
           "@keyframes ft{65%,100%{stroke-dashoffset:0}}"
           "@keyframes rs{0%,100%{transform:scaleY(1)}55%{transform:scaleY(.25)}}"
           ".rs{transform-box:fill-box;transform-origin:center;animation:rs 6s ease-in-out infinite}")
    body = f'<path d="M80 236H700M80 236V48" stroke="{G1}" stroke-opacity=".55"/>'
    curve = "M110 236C190 236 190 86 290 86C390 86 390 236 470 236"
    body += f'<path d="{curve}" fill="none" stroke="{G0}" stroke-opacity=".5" stroke-width="2"/>'
    for i in range(9):
        h = 24 + int(104 * math.exp(-((i - 4) ** 2) / 5.0))
        body += (f'<rect class="dp" style="animation-delay:-{i * .33:.2f}s" x="{118 + i * 40}" y="{236 - h}" width="26" '
                 f'height="{h}" fill="{G2}" fill-opacity=".45" stroke="{G1}" stroke-opacity=".5"/>')
    pts = [(500, 210), (540, 186), (580, 172), (620, 140), (660, 118), (700, 92)]
    body += f'<path class="ft" d="M{" L".join(f"{x} {y}" for x, y in pts)}" fill="none" stroke="{G3}" stroke-width="2"/>'
    for i, (x, y) in enumerate(pts):
        body += (f'<circle cx="{x}" cy="{y + (10 if i % 2 else -10)}" r="4" fill="{G3}"/>'
                 f'<rect class="rs" style="animation-delay:-{i * .4:.1f}s" x="{x - 1}" y="{min(y, y + (10 if i % 2 else -10))}" '
                 f'width="2" height="10" fill="{G2}"/>')
    return band(css, body)


def ai_generative():
    """Attention links light across a context, then tokens emit one by one."""
    css = ("@keyframes at{0%,100%{stroke-opacity:.12}50%{stroke-opacity:.85}}.at{animation:at 4s ease-in-out infinite}"
           "@keyframes tk{0%{opacity:0;transform:translateY(6px)}12%,70%{opacity:1;transform:translateY(0)}"
           "100%{opacity:0;transform:translateY(0)}}.tk{animation:tk 5s steps(1) infinite}"
           "@keyframes cs{50%{opacity:0}}.cs{animation:cs 1s steps(1) infinite}")
    body = ""
    xs = [90 + i * 56 for i in range(8)]
    for i, x in enumerate(xs):
        body += (f'<rect x="{x}" y="58" width="42" height="30" rx="4" fill="{G0}" fill-opacity=".35" stroke="{G1}"/>')
    for i in range(7):
        for j in range(i + 1, min(i + 3, 8)):
            body += (f'<path class="at" style="animation-delay:-{((i + j) % 6) * .6:.1f}s" '
                     f'd="M{xs[i] + 21} 88C{xs[i] + 21} 126 {xs[j] + 21} 126 {xs[j] + 21} 88" fill="none" stroke="{G3}"/>')
    body += f'<path d="M80 160H700" stroke="{G1}" stroke-opacity=".4" stroke-dasharray="4 6"/>'
    for i in range(9):
        body += (f'<rect class="tk" style="animation-delay:{i * .5:.1f}s" x="{90 + i * 62}" y="192" width="50" '
                 f'height="34" rx="4" fill="{G2}" fill-opacity=".55" stroke="{G3}"/>')
    body += f'<rect class="cs" x="652" y="192" width="8" height="34" fill="{G3}"/>'
    return band(css, body)


def ai_infrastructure():
    """GPU racks under a scheduler queue, utilisation rising, interconnect alive."""
    css = ("@keyframes ut{0%,100%{transform:scaleY(.25)}50%{transform:scaleY(1)}}"
           ".ut{transform-box:fill-box;transform-origin:bottom;animation:ut 4s ease-in-out infinite}"
           "@keyframes qj{0%{transform:translateX(0);opacity:1}100%{transform:translateX(-190px);opacity:0}}"
           ".qj{animation:qj 3s linear infinite}"
           ".ic{stroke-dasharray:6 10;animation:ic 1.4s linear infinite}@keyframes ic{to{stroke-dashoffset:-16}}")
    body = f'<text x="90" y="44">QUEUE</text>'
    for i in range(4):
        body += (f'<rect class="qj" style="animation-delay:-{i * .75:.2f}s" x="{330 - i * 52}" y="28" width="38" '
                 f'height="26" rx="3" fill="{G2}" fill-opacity=".55" stroke="{G1}"/>')
    for r in range(3):
        x = 150 + r * 200
        body += (f'<rect x="{x}" y="84" width="150" height="148" rx="5" fill="#050505" fill-opacity=".6" stroke="{G1}"/>'
                 f'<text x="{x + 75}" y="252" text-anchor="middle">GPU {r}</text>')
        for c in range(5):
            body += (f'<rect class="ut" style="animation-delay:-{(r * 5 + c) * .26:.2f}s" x="{x + 14 + c * 26}" y="100" '
                     f'width="16" height="116" rx="2" fill="{G3}" fill-opacity=".55"/>')
        if r < 2:
            body += f'<path class="ic" d="M{x + 150} 158H{x + 200}" stroke="{G2}" stroke-width="2"/>'
    return band(css, body)


def ai_opencentral():
    """A central hub dispatches waves of agents and collects their returns."""
    css = (FLOW + ".bk{stroke-dasharray:12 240;animation:bk 3.4s linear infinite}@keyframes bk{to{stroke-dashoffset:252}}"
           "@keyframes hb{0%,100%{fill-opacity:.2;r:40px}50%{fill-opacity:.6;r:46px}}.hb{animation:hb 4s ease-in-out infinite}"
           "@keyframes ag{0%,100%{fill-opacity:.15}50%{fill-opacity:.7}}.ag{animation:ag 4s ease-in-out infinite}")
    cx, cy = 300, 142
    body = (f'<circle class="hb" cx="{cx}" cy="{cy}" r="40" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
            f'<text x="{cx}" y="{cy + 76}" text-anchor="middle">CENTRAL</text>')
    for i, a in enumerate((-1.0, -0.4, 0.2, 0.8, 1.4)):
        x, y = cx + 300 * math.cos(a) * .9, cy + 150 * math.sin(a)
        d = f"M{cx + 42} {cy}C{cx + 150} {cy} {x - 90:.0f} {y:.0f} {x - 34:.0f} {y:.0f}"
        body += f'<path d="{d}" fill="none" stroke="{G0}" stroke-opacity=".45"/>'
        body += flow(d, "bk" if i % 2 else "fl", i * .62)
        body += (f'<path class="ag" style="animation-delay:-{i * .8:.1f}s" d="M{x:.0f} {y - 22:.0f}l22 22-22 22-22-22z" '
                 f'fill="{G2}" stroke="{G1}"/>')
    return band(css, body)


# ---- algorithmic trading ----

def tr_research():
    """A hypothesis grid is searched; the surviving equity curve draws out."""
    css = ("@keyframes hy{0%,100%{fill-opacity:.07}22%,40%{fill-opacity:.7}}.hy{animation:hy 7s ease-in-out infinite}"
           ".eq{stroke-dasharray:480;stroke-dashoffset:480;animation:eq 7s linear infinite}"
           "@keyframes eq{80%,100%{stroke-dashoffset:0}}"
           "@keyframes ic{0%,100%{transform:scaleY(.3)}50%{transform:scaleY(1)}}"
           ".ic{transform-box:fill-box;transform-origin:bottom;animation:ic 4s ease-in-out infinite}")
    body = f'<text x="60" y="44">SEARCH</text>'
    for r in range(5):
        for c in range(5):
            body += (f'<rect class="hy" style="animation-delay:-{((r * 5 + c) % 12) * .58:.2f}s" x="{60 + c * 34}" '
                     f'y="{58 + r * 34}" width="26" height="26" rx="2" fill="{G2}" stroke="{G0}" stroke-opacity=".5"/>')
    pts = [(300, 220), (348, 204), (396, 212), (444, 176), (492, 184), (540, 146), (588, 124), (636, 132), (690, 84)]
    body += (f'<path d="M300 236H700M300 236V58" stroke="{G1}" stroke-opacity=".5"/>'
             f'<path class="eq" d="M{" L".join(f"{x} {y}" for x, y in pts)}" fill="none" stroke="{G3}" stroke-width="2"/>')
    for i in range(8):
        h = 12 + (i * 23) % 40
        body += (f'<rect class="ic" style="animation-delay:-{i * .4:.1f}s" x="{312 + i * 46}" y="{236 - h}" width="14" '
                 f'height="{h}" fill="{G0}" fill-opacity=".45"/>')
    return band(css, body)


def tr_execution():
    """A book ladder flickers while a parent order is sliced into children."""
    css = ("@keyframes bk{0%,100%{width:40px;fill-opacity:.3}50%{width:92px;fill-opacity:.65}}"
           ".bk{animation:bk 2.6s ease-in-out infinite}"
           "@keyframes ch{0%{transform:translate(0,0);opacity:0}20%{opacity:1}100%{transform:translate(0,120px);opacity:0}}"
           ".ch{animation:ch 3s ease-in infinite}"
           ".vw{stroke-dasharray:300;stroke-dashoffset:300;animation:vw 6s linear infinite}"
           "@keyframes vw{75%,100%{stroke-dashoffset:0}}")
    body = f'<text x="150" y="40" text-anchor="middle">BOOK</text><path d="M60 142H260" stroke="{G3}" stroke-opacity=".7"/>'
    for i in range(4):
        body += (f'<rect class="bk" style="animation-delay:-{i * .4:.1f}s" x="150" y="{52 + i * 20}" width="40" '
                 f'height="15" fill="{G0}"/>')
        body += (f'<rect class="bk" style="animation-delay:-{i * .4 + 1.3:.1f}s" x="150" y="{150 + i * 20}" width="40" '
                 f'height="15" fill="{G2}"/>')
    body += (f'<path d="M360 54l34 26-34 26-34-26z" fill="{G2}" fill-opacity=".4" stroke="{G3}" stroke-width="2"/>'
             f'<text x="360" y="42" text-anchor="middle">PARENT</text>')
    for i in range(4):
        body += (f'<rect class="ch" style="animation-delay:-{i * .7:.1f}s" x="{330 + i * 18}" y="110" width="12" '
                 f'height="12" rx="2" fill="{G3}"/>')
    body += (f'<path d="M300 244h120" stroke="{G1}" stroke-opacity=".6"/>'
             f'<text x="360" y="266" text-anchor="middle">CHILD</text>')
    body += (f'<path class="vw" d="M470 200C520 182 560 150 610 136S690 110 700 92" fill="none" stroke="{G3}" stroke-width="2"/>'
             f'<path d="M470 236H700" stroke="{G1}" stroke-opacity=".5"/><text x="586" y="262" text-anchor="middle">VWAP</text>')
    return band(css, body)


def tr_measurement():
    """A Sharpe dial, a rolling sparkline, and a drawdown area that recovers."""
    css = ("@keyframes nd{0%,100%{transform:rotate(-54deg)}50%{transform:rotate(48deg)}}"
           ".nd{transform-box:fill-box;transform-origin:bottom;animation:nd 6s ease-in-out infinite}"
           ".sp{stroke-dasharray:300;stroke-dashoffset:300;animation:sp 5s linear infinite}"
           "@keyframes sp{72%,100%{stroke-dashoffset:0}}"
           "@keyframes dd{0%,100%{fill-opacity:.4}50%{fill-opacity:.12}}.dd{animation:dd 5s ease-in-out infinite}")
    body = (f'<path d="M80 196a84 84 0 0 1 168 0" fill="none" stroke="{G1}" stroke-width="3"/>'
            f'<g class="nd"><path d="M164 196V124" stroke="{G3}" stroke-width="4"/></g>'
            f'<circle cx="164" cy="196" r="7" fill="{G3}"/><text x="164" y="228" text-anchor="middle">SHARPE</text>')
    pts = [(310, 150), (344, 132), (378, 142), (412, 108), (446, 120), (480, 86), (514, 96)]
    body += (f'<path class="sp" d="M{" L".join(f"{x} {y}" for x, y in pts)}" fill="none" stroke="{G3}" stroke-width="2"/>'
             f'<text x="412" y="70" text-anchor="middle">ROLLING</text>')
    body += (f'<path class="dd" d="M560 150C592 150 600 214 636 214S680 162 700 158V236H560z" fill="{G0}" stroke="{G2}"/>'
             f'<text x="630" y="262" text-anchor="middle">DRAWDOWN</text>')
    body += f'<path d="M300 196H520M560 150H700" stroke="{G1}" stroke-opacity=".4" stroke-dasharray="3 6"/>'
    return band(css, body)


def tr_risk():
    """Exposures press against a hard cap; a breach trips the control."""
    css = ("@keyframes ex{0%,100%{transform:scaleY(.4)}50%{transform:scaleY(1)}}"
           ".ex{transform-box:fill-box;transform-origin:bottom;animation:ex 5s ease-in-out infinite}"
           "@keyframes cp{0%,100%{stroke-opacity:.5}50%{stroke-opacity:1}}.cp{animation:cp 2.5s ease-in-out infinite}"
           "@keyframes ks{0%,62%,100%{fill-opacity:.15}72%,86%{fill-opacity:.9}}.ks{animation:ks 5s ease-out infinite}")
    body = f'<path class="cp" d="M70 84H560" stroke="{G3}" stroke-width="2" stroke-dasharray="8 6"/><text x="70" y="74">CAP</text>'
    for i in range(7):
        h = 46 + (i * 41) % 104
        body += (f'<rect class="ex" style="animation-delay:-{i * .55:.2f}s" x="{80 + i * 66}" y="{212 - h}" width="40" '
                 f'height="{h}" rx="2" fill="{G2}" fill-opacity=".45" stroke="{G1}"/>')
    body += f'<path d="M70 212H560" stroke="{G1}" stroke-opacity=".6"/>'
    body += (f'<circle class="ks" cx="660" cy="140" r="42" fill="{G3}" stroke="{G2}" stroke-width="2"/>'
             f'<path d="M660 112v34" stroke="{G1}" stroke-width="4"/>'
             f'<text x="660" y="212" text-anchor="middle">LIMIT</text>')
    return band(css, body)


def tr_data():
    """Ticks arrive, are stamped and normalised, then land in the store."""
    css = (FLOW + "@keyframes tc{0%{transform:translateX(0);opacity:0}10%{opacity:1}90%{opacity:1}"
           "100%{transform:translateX(250px);opacity:0}}.tc{animation:tc 3.4s linear infinite}"
           "@keyframes ck{to{transform:rotate(360deg)}}"
           ".ck{transform-box:fill-box;transform-origin:center;animation:ck 8s steps(8) infinite}"
           "@keyframes sg{0%,100%{fill-opacity:.14}50%{fill-opacity:.5}}.sg{animation:sg 4s ease-in-out infinite}")
    body = f'<text x="70" y="44">TICKS</text>'
    for i in range(6):
        body += (f'<rect class="tc" style="animation-delay:-{i * .55:.2f}s" x="70" y="{66 + (i % 3) * 30}" width="10" '
                 f'height="10" fill="{G3}"/>')
    body += (f'<circle cx="368" cy="142" r="40" fill="none" stroke="{G2}" stroke-width="2"/>'
             f'<g class="ck"><path d="M368 142V112" stroke="{G3}" stroke-width="3"/></g>'
             f'<circle cx="368" cy="142" r="5" fill="{G3}"/><text x="368" y="208" text-anchor="middle">STAMP</text>')
    body += (f'<rect class="sg" x="460" y="106" width="110" height="72" rx="5" fill="{G2}" stroke="{G1}"/>'
             f'<text x="515" y="148" text-anchor="middle">NORM</text>')
    for d in ("M330 142H250", "M408 142H460"):
        body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, delay=.6)
    body += (f'<path d="M608 112c0-10 20-18 42-18s42 8 42 18v62c0 10-20 18-42 18s-42-8-42-18z" fill="{G0}" '
             f'fill-opacity=".22" stroke="{G1}"/>'
             f'<ellipse cx="650" cy="112" rx="42" ry="18" fill="{G0}" fill-opacity=".35" stroke="{G1}"/>'
             f'<text x="650" y="222" text-anchor="middle">STORE</text>')
    body += f'<path d="M570 142H608" stroke="{G0}" stroke-opacity=".5"/>' + flow("M570 142H608", delay=1.2)
    return band(css, body)


# ---- capabilities ----

def cp_offer():
    """Three scoped offers; one is selected and its terms fill in."""
    css = ("@keyframes pick{0%,100%{fill-opacity:.1;stroke-width:1}30%,60%{fill-opacity:.5;stroke-width:2.5}}"
           ".pick{animation:pick 7.5s ease-in-out infinite}"
           "@keyframes ln{0%{transform:scaleX(0)}40%,90%{transform:scaleX(1)}100%{transform:scaleX(1)}}"
           ".ln{transform-box:fill-box;transform-origin:left;animation:ln 7.5s ease-out infinite}")
    body = ""
    for i in range(3):
        x = 110 + i * 200
        body += (f'<path class="pick" style="animation-delay:-{i * 2.5:.1f}s" d="M{x} 54h132l22 22v138h-154z" '
                 f'fill="{G2}" stroke="{G3}"/>')
        for j in range(3):
            body += (f'<rect class="ln" style="animation-delay:-{i * 2.5 - j * .3:.1f}s" x="{x + 18}" y="{104 + j * 30}" '
                     f'width="{100 - j * 22}" height="8" rx="4" fill="{G3}" fill-opacity=".6"/>')
        body += f'<text x="{x + 66}" y="244" text-anchor="middle">0{i + 1}</text>'
    return band(css, body)


def cp_scope():
    """Project types sort themselves into the shape of the work."""
    css = ("@keyframes sl{0%,100%{fill-opacity:.1;stroke-opacity:.4}25%,50%{fill-opacity:.6;stroke-opacity:1}}"
           ".sl{animation:sl 6s ease-in-out infinite}"
           "@keyframes mv{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}"
           ".mv{animation:mv 6s ease-in-out infinite}")
    body = ""
    widths = (96, 128, 84, 112, 100, 140, 88, 118)
    x, y = 70, 70
    for i, w in enumerate(widths):
        if x + w > 700:
            x, y = 70, y + 56
        body += (f'<g class="mv" style="animation-delay:-{i * .7:.1f}s"><rect class="sl" '
                 f'style="animation-delay:-{i * .7:.1f}s" x="{x}" y="{y}" width="{w}" height="38" rx="19" '
                 f'fill="{G2}" stroke="{G1}"/></g>')
        x += w + 18
    return band(css, body)


def cp_domains():
    """A domain wheel; each segment takes its turn under the light."""
    css = ("@keyframes sg{0%,100%{fill-opacity:.1}12%,26%{fill-opacity:.7}}.sg{animation:sg 8s ease-in-out infinite}"
           "@keyframes sweep{to{transform:rotate(360deg)}}"
           ".sweep{transform-origin:520px 140px;animation:sweep 8s linear infinite}")
    cx, cy, n = 520, 140, 8
    body = ""
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        x0, y0 = cx + 46 * math.cos(a0), cy + 46 * math.sin(a0)
        x1, y1 = cx + 112 * math.cos(a0), cy + 112 * math.sin(a0)
        x2, y2 = cx + 112 * math.cos(a1), cy + 112 * math.sin(a1)
        x3, y3 = cx + 46 * math.cos(a1), cy + 46 * math.sin(a1)
        body += (f'<path class="sg" style="animation-delay:-{i:.0f}s" d="M{x0:.0f} {y0:.0f}L{x1:.0f} {y1:.0f}'
                 f'A112 112 0 0 1 {x2:.0f} {y2:.0f}L{x3:.0f} {y3:.0f}A46 46 0 0 0 {x0:.0f} {y0:.0f}z" '
                 f'fill="{G2}" stroke="{G1}" stroke-opacity=".7"/>')
    body += f'<g class="sweep"><path d="M{cx} {cy}L{cx + 118} {cy - 26}L{cx + 118} {cy + 26}z" fill="{G3}" fill-opacity=".18"/></g>'
    for i, y in enumerate((80, 140, 200)):
        body += (f'<path d="M110 {y}h150" stroke="{G1}" stroke-opacity=".5"/>'
                 f'<path d="M96 {y - 8}l8 8-8 8-8-8z" fill="{G2}"/>')
    return band(css, body)


def cp_qualification():
    """Candidate work funnels through gates; what does not qualify is turned away."""
    css = ("@keyframes pass{0%{transform:translateX(0);opacity:0}10%{opacity:1}100%{transform:translateX(430px);opacity:1}}"
           ".pass{animation:pass 4.5s linear infinite}"
           "@keyframes rej{0%{transform:translate(0,0);opacity:0}30%{opacity:1}100%{transform:translate(130px,90px);opacity:0}}"
           ".rej{animation:rej 4.5s ease-in infinite}"
           "@keyframes gt{0%,100%{stroke-opacity:.45}50%{stroke-opacity:1}}.gt{animation:gt 3s ease-in-out infinite}")
    body = (f'<path d="M70 70h180l96 54v32l-96 54H70z" fill="{G0}" fill-opacity=".16" stroke="{G1}"/>'
            f'<path d="M480 118h180v44H480z" fill="{G0}" fill-opacity=".16" stroke="{G1}"/>')
    for i, x in enumerate((250, 360, 470)):
        body += f'<path class="gt" style="animation-delay:-{i:.0f}s" d="M{x} 86V194" stroke="{G2}" stroke-width="2" stroke-dasharray="7 5"/>'
    for i in range(4):
        body += (f'<rect class="pass" style="animation-delay:-{i * 1.1:.2f}s" x="96" y="{124 + (i % 2) * 22}" width="14" '
                 f'height="14" rx="2" fill="{G3}"/>')
    for i in range(2):
        body += (f'<rect class="rej" style="animation-delay:-{i * 2.2 + .8:.1f}s" x="190" y="130" width="14" height="14" '
                 f'rx="2" fill="{G0}"/>')
    body += f'<text x="620" y="110" text-anchor="middle">QUALIFIED</text>'
    return band(css, body)


def cp_assurance():
    return shield_band("ASSURANCE")


def cp_method():
    return stages_band()


# ---- credentials ----

def cr_authority():
    """A seal under a turning ring, countersigned."""
    css = ("@keyframes rg{to{transform:rotate(360deg)}}"
           ".rg{transform-origin:540px 140px;animation:rg 14s linear infinite}"
           ".rg2{transform-origin:540px 140px;animation:rg 10s linear infinite reverse}"
           "@keyframes sl{0%,100%{fill-opacity:.2}50%{fill-opacity:.6}}.sl{animation:sl 4s ease-in-out infinite}"
           "@keyframes wr{0%{stroke-dashoffset:260}70%,100%{stroke-dashoffset:0}}"
           ".wr{stroke-dasharray:260;animation:wr 6s ease-out infinite}")
    cx, cy = 540, 140
    body = (f'<g class="rg"><circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="{G2}" stroke-width="2" stroke-dasharray="14 10"/></g>'
            f'<g class="rg2"><circle cx="{cx}" cy="{cy}" r="74" fill="none" stroke="{G1}" stroke-dasharray="4 8"/></g>')
    pts = "".join(f"{cx + 54 * math.cos(a):.0f} {cy + 54 * math.sin(a):.0f}L"
                  for a in [2 * math.pi * k / 6 for k in range(6)])
    body += f'<path class="sl" d="M{pts[:-1]}z" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
    body += f'<path d="M{cx - 22} {cy}l16 18 30-36" fill="none" stroke="{G3}" stroke-width="4"/>'
    body += (f'<path class="wr" d="M90 196c30-34 46 18 72-10s38 16 68-12 48 14 74-16" fill="none" stroke="{G3}" stroke-width="2"/>'
             f'<path d="M80 220h250" stroke="{G1}" stroke-opacity=".6"/><text x="80" y="244">SIGNED</text>')
    return band(css, body)


def cr_badges():
    """A rank of badges, each taking the light in turn."""
    css = ("@keyframes bd{0%,100%{fill-opacity:.1;stroke-opacity:.5}18%,34%{fill-opacity:.7;stroke-opacity:1}}"
           ".bd{animation:bd 6s ease-in-out infinite}"
           "@keyframes rb{0%,100%{opacity:.3}50%{opacity:.9}}.rb{animation:rb 3s ease-in-out infinite}")
    body = ""
    for i in range(6):
        x, y = 90 + (i % 3) * 200, 76 + (i // 3) * 112
        pts = "".join(f"{x + 36 * math.cos(a):.0f} {y + 36 * math.sin(a):.0f}L"
                      for a in [math.pi / 6 + 2 * math.pi * k / 6 for k in range(6)])
        body += (f'<path class="bd" style="animation-delay:-{i * 1:.0f}s" d="M{pts[:-1]}z" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
                 f'<path class="rb" style="animation-delay:-{i * .5:.1f}s" d="M{x + 48} {y}h{104}" stroke="{G1}" stroke-width="2"/>')
    return band(css, body)


def cr_transcript():
    """A chain of records, each verified as the check walks the links."""
    css = ("@keyframes vf{0%,100%{fill-opacity:.1;stroke-opacity:.45}16%,30%{fill-opacity:.65;stroke-opacity:1}}"
           ".vf{animation:vf 6s ease-in-out infinite}"
           "@keyframes mk{0%,100%{opacity:0}18%,34%{opacity:1}}.mk{animation:mk 6s ease-in-out infinite}"
           ".ln{stroke-dasharray:5 7;animation:ln 1.3s linear infinite}@keyframes ln{to{stroke-dashoffset:-12}}")
    body = ""
    for i in range(5):
        x = 70 + i * 134
        body += (f'<rect class="vf" style="animation-delay:-{i * 1.2:.1f}s" x="{x}" y="96" width="102" height="88" '
                 f'rx="5" fill="{G2}" stroke="{G1}"/>')
        body += (f'<path d="M{x + 18} 126h66M{x + 18} 148h44" stroke="{G3}" stroke-opacity=".5" stroke-width="3"/>'
                 f'<g class="mk" style="animation-delay:-{i * 1.2:.1f}s">'
                 f'<path d="M{x + 32} {208}l12 13 24-28" fill="none" stroke="{G3}" stroke-width="3"/></g>')
        if i < 4:
            body += f'<path class="ln" d="M{x + 102} 140H{x + 134}" stroke="{G2}" stroke-width="2"/>'
    return band(css, body)


# ---- engagement ----

def en_model():
    """Two parties, one scope, milestones released in order."""
    css = (FLOW + "@keyframes ms{0%,100%{fill-opacity:.12}40%,60%{fill-opacity:.75}}.ms{animation:ms 6s ease-in-out infinite}"
           "@keyframes sc{0%,100%{stroke-opacity:.45}50%{stroke-opacity:1}}.sc{animation:sc 4s ease-in-out infinite}")
    body = (f'<rect x="60" y="100" width="118" height="80" rx="5" fill="#050505" fill-opacity=".7" stroke="{G1}"/>'
            f'<text x="119" y="146" text-anchor="middle">CLIENT</text>'
            f'<rect x="582" y="100" width="118" height="80" rx="5" fill="#050505" fill-opacity=".7" stroke="{G1}"/>'
            f'<text x="641" y="146" text-anchor="middle">QLS</text>')
    body += (f'<path class="sc" d="M200 76h360v128H200z" fill="{G0}" fill-opacity=".12" stroke="{G2}" stroke-dasharray="8 6"/>'
             f'<text x="380" y="62" text-anchor="middle">SCOPE</text>')
    for i in range(4):
        x = 236 + i * 96
        body += (f'<path class="ms" style="animation-delay:-{i * 1.4:.1f}s" d="M{x} 118l22 22-22 22-22-22z" '
                 f'fill="{G2}" stroke="{G3}" stroke-width="2"/>')
        if i < 3:
            body += f'<path d="M{x + 22} 140H{x + 74}" stroke="{G0}" stroke-opacity=".5"/>' + flow(f"M{x + 22} 140H{x + 74}", delay=i * .8)
    body += f'<path d="M178 140h22M560 140h22" stroke="{G1}"/>'
    return band(css, body)


def en_process():
    return stages_band()


def en_contact():
    """A signal leaves the mark and is answered."""
    css = ("@keyframes wv{0%{r:18px;opacity:.85}100%{r:140px;opacity:0}}.wv{animation:wv 4s ease-out infinite}"
           "@keyframes em{0%,100%{fill-opacity:.2}50%{fill-opacity:.7}}.em{animation:em 3.5s ease-in-out infinite}")
    cx, cy = 560, 140
    body = ""
    for i in range(3):
        body += (f'<circle class="wv" style="animation-delay:-{i * 1.33:.2f}s" cx="{cx}" cy="{cy}" r="18" fill="none" '
                 f'stroke="{G3}" stroke-width="2"/>')
    body += (f'<path class="em" d="M{cx} {cy - 26}l26 26-26 26-26-26z" fill="{G2}" stroke="{G3}" stroke-width="2"/>')
    body += (f'<rect class="em" x="90" y="100" width="150" height="92" rx="5" fill="{G2}" stroke="{G1}"/>'
             f'<path d="M90 104l75 56 75-56" fill="none" stroke="{G3}" stroke-width="2"/>'
             f'<text x="165" y="222" text-anchor="middle">REPLY</text>')
    body += f'<path d="M248 146h240" stroke="{G0}" stroke-opacity=".5" stroke-dasharray="5 7"/>'
    return band(css, body)


# ---- enterprise architecture ----

def ea_practice():
    """A blueprint draws itself on the grid."""
    css = (".dr{stroke-dasharray:300;stroke-dashoffset:300;animation:dr 6s ease-out infinite}"
           "@keyframes dr{10%{stroke-dashoffset:300}70%,100%{stroke-dashoffset:0}}"
           "@keyframes pin{0%,100%{fill-opacity:.2}50%{fill-opacity:.8}}.pin{animation:pin 3s ease-in-out infinite}")
    body = ""
    for x in range(60, 740, 34):
        body += f'<path d="M{x} 30V250" stroke="{G0}" stroke-opacity=".16"/>'
    for y in range(40, 260, 34):
        body += f'<path d="M60 {y}H720" stroke="{G0}" stroke-opacity=".16"/>'
    shapes = ("M128 94h204v108H128z", "M366 60h130v142h-130z", "M530 128h156v74h-156z",
              "M332 148h34M496 112h34")
    for i, d in enumerate(shapes):
        body += f'<path class="dr" style="animation-delay:{i * .55:.1f}s" d="{d}" fill="none" stroke="{G3}" stroke-width="2"/>'
    for i, (x, y) in enumerate(((128, 94), (496, 60), (686, 202))):
        body += f'<circle class="pin" style="animation-delay:-{i:.0f}s" cx="{x}" cy="{y}" r="7" fill="{G3}"/>'
    return band(css, body)


def ea_estate():
    """Racks on the floor, links lit, the estate reporting in."""
    css = ("@keyframes rk{0%,100%{fill-opacity:.12}50%{fill-opacity:.5}}.rk{animation:rk 5s ease-in-out infinite}"
           ".lk{stroke-dasharray:4 9;animation:lk 1.5s linear infinite}@keyframes lk{to{stroke-dashoffset:-13}}"
           "@keyframes bl{0%,100%{opacity:.25}50%{opacity:1}}.bl{animation:bl 2s ease-in-out infinite}")
    body = ""
    cubes = [(150 + (c - r) * 72, 92 + (c + r) * 40) for r in range(3) for c in range(3)]
    for (x1, y1), (x2, y2) in zip(cubes, cubes[1:]):
        body += f'<path class="lk" d="M{x1} {y1 + 10}L{x2} {y2 + 10}" stroke="{G3}" fill="none"/>'
    for i, (x, y) in enumerate(sorted(cubes, key=lambda p: p[1])):
        body += (f'<path d="M{x - 36} {y}l36 20v44l-36-20z" fill="{G0}" fill-opacity=".32" stroke="{G1}" stroke-opacity=".65"/>'
                 f'<path d="M{x + 36} {y}l-36 20v44l36-20z" fill="{G0}" fill-opacity=".18" stroke="{G1}" stroke-opacity=".65"/>'
                 f'<path class="rk" style="animation-delay:-{(i * .55) % 5:.1f}s" d="M{x} {y - 20}l36 20-36 20-36-20z" '
                 f'fill="{G2}" stroke="{G2}"/>')
        body += f'<circle class="bl" style="animation-delay:-{i * .3:.1f}s" cx="{x - 20}" cy="{y + 30}" r="3" fill="{G3}"/>'
    return band(css, body)


def ea_cloud():
    """A region with zones; instances scale out behind the balancer."""
    css = (FLOW + "@keyframes up{0%{transform:translateY(16px);opacity:0}30%,80%{transform:translateY(0);opacity:.75}"
           "100%{transform:translateY(0);opacity:0}}.up{animation:up 5s ease-out infinite}"
           "@keyframes zn{0%,100%{stroke-opacity:.35}50%{stroke-opacity:.9}}.zn{animation:zn 4s ease-in-out infinite}")
    body = (f'<path d="M70 118c0-26 24-44 50-38 8-22 40-30 58-14 20-14 50-2 52 22 24 2 38 24 30 44H70z" '
            f'fill="{G0}" fill-opacity=".18" stroke="{G2}"/><text x="152" y="166" text-anchor="middle">REGION</text>')
    body += (f'<path d="M300 112l32 30-32 30-32-30z" fill="{G2}" fill-opacity=".4" stroke="{G3}" stroke-width="2"/>'
             f'<text x="300" y="206" text-anchor="middle">LB</text>')
    body += f'<path d="M236 142H268" stroke="{G0}" stroke-opacity=".5"/>' + flow("M236 142H268", delay=.4)
    for z in range(3):
        x = 400 + z * 110
        body += (f'<rect class="zn" style="animation-delay:-{z * 1.3:.1f}s" x="{x}" y="62" width="92" height="162" rx="5" '
                 f'fill="#050505" fill-opacity=".45" stroke="{G1}" stroke-dasharray="6 5"/>'
                 f'<text x="{x + 46}" y="248" text-anchor="middle">AZ{z + 1}</text>')
        for k in range(3):
            body += (f'<rect class="up" style="animation-delay:-{(z * 3 + k) * .5:.1f}s" x="{x + 14}" y="{80 + k * 46}" '
                     f'width="64" height="34" rx="4" fill="{G2}" stroke="{G1}"/>')
        d = f"M332 142H{x}" if z == 0 else f"M{x - 18} 142H{x}"
        body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".4"/>'
    return band(css, body)


def ea_security():
    """Segments behind a boundary: what is permitted passes, the rest is dropped."""
    css = ("@keyframes ok{0%{transform:translateX(0);opacity:0}12%{opacity:1}100%{transform:translateX(420px);opacity:1}}"
           ".ok{animation:ok 4s linear infinite}"
           "@keyframes no{0%{transform:translateX(0);opacity:0}20%{opacity:1}62%{transform:translateX(196px);opacity:1}"
           "80%,100%{transform:translateX(196px);opacity:0}}.no{animation:no 4s ease-out infinite}"
           "@keyframes fw{0%,100%{stroke-opacity:.5}50%{stroke-opacity:1}}.fw{animation:fw 2.6s ease-in-out infinite}")
    body = (f'<path class="fw" d="M300 34V248" stroke="{G3}" stroke-width="3"/>'
            f'<text x="300" y="26" text-anchor="middle">BOUNDARY</text>')
    for i in range(3):
        y = 78 + i * 62
        body += (f'<rect x="420" y="{y - 24}" width="230" height="48" rx="5" fill="{G0}" fill-opacity=".18" '
                 f'stroke="{G1}" stroke-dasharray="7 5"/><text x="535" y="{y + 5}" text-anchor="middle">SEG {i + 1}</text>')
    for i in range(3):
        body += (f'<rect class="ok" style="animation-delay:-{i * 1.3:.1f}s" x="90" y="{72 + i * 62}" width="14" '
                 f'height="14" rx="2" fill="{G3}"/>')
    body += (f'<rect class="no" x="90" y="200" width="14" height="14" rx="2" fill="{G0}"/>'
             f'<path class="fw" d="M278 196l22 22m0-22l-22 22" stroke="{G2}" stroke-width="2"/>')
    return band(css, body)


def ea_governance():
    """Legacy and target run together while the policy gate holds."""
    css = (FLOW + "@keyframes fd{0%,100%{fill-opacity:.55}50%{fill-opacity:.12}}.fd{animation:fd 7s ease-in-out infinite}"
           "@keyframes gr{0%,100%{fill-opacity:.12}50%{fill-opacity:.55}}.gr{animation:gr 7s ease-in-out infinite}"
           "@keyframes pg{0%,100%{stroke-opacity:.4}50%{stroke-opacity:1}}.pg{animation:pg 3s ease-in-out infinite}")
    body = (f'<rect class="fd" x="70" y="66" width="140" height="78" rx="5" fill="{G0}" stroke="{G1}"/>'
            f'<text x="140" y="112" text-anchor="middle">LEGACY</text>'
            f'<rect class="gr" x="540" y="140" width="150" height="78" rx="5" fill="{G2}" stroke="{G1}"/>'
            f'<text x="615" y="186" text-anchor="middle">TARGET</text>')
    for i, d in enumerate(("M210 104C320 104 380 104 420 128", "M210 128C320 170 400 178 540 178")):
        body += f'<path d="{d}" fill="none" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, delay=i * .9)
    body += (f'<path class="pg" d="M420 68l44 22v102l-44 22-44-22V90z" fill="{G0}" fill-opacity=".2" stroke="{G2}" stroke-width="2"/>'
             f'<text x="420" y="236" text-anchor="middle">POLICY</text>'
             f'<path d="M400 128l14 15 30-32" fill="none" stroke="{G3}" stroke-width="3"/>')
    body += f'<text x="300" y="46" text-anchor="middle">DUAL RUN</text>'
    return band(css, body)


# ---- method ----

def me_stages():
    return stages_band()


def me_readiness():
    """Three classes in turn: ready closed, conditional with gaps, not yet open."""
    css = ("@keyframes cl{0%,100%{fill-opacity:.1;stroke-opacity:.45}14%,30%{fill-opacity:.6;stroke-opacity:1}}"
           ".cl{animation:cl 9s ease-in-out infinite}"
           "@keyframes gp{0%,100%{opacity:.2}50%{opacity:1}}.gp{animation:gp 3s ease-in-out infinite}")
    body = ""
    for i, (lab, gaps) in enumerate((("READY", 0), ("CONDITIONAL", 2), ("NOT YET", 4))):
        cx = 170 + i * 210
        body += (f'<path class="cl" style="animation-delay:-{i * 3:.0f}s" d="M{cx} 70l64 64-64 64-64-64z" '
                 f'fill="{G2}" stroke="{G3}" stroke-width="2"/>'
                 f'<text x="{cx}" y="222" text-anchor="middle">{lab}</text>')
        for g in range(gaps):
            body += (f'<path class="gp" style="animation-delay:-{(i + g) * .6:.1f}s" '
                     f'd="M{cx - 30 + g * 24} {104 + g * 18}h22" stroke="{G0}" stroke-width="4"/>')
    return band(css, body)


def me_dry_run():
    """An instance is assembled, exercised, measured, and discarded."""
    css = ("@keyframes inst{0%{opacity:0;transform:scale(.7)}14%,58%{opacity:1;transform:scale(1)}"
           "80%,100%{opacity:0;transform:scale(1.25)}}"
           ".inst{transform-box:fill-box;transform-origin:center;animation:inst 6s ease-in-out infinite}"
           "@keyframes lp{to{transform:rotate(360deg)}}"
           ".lp{transform-origin:540px 140px;animation:lp 6s linear infinite}"
           "@keyframes mt{0%,100%{transform:scaleY(.2)}50%{transform:scaleY(1)}}"
           ".mt{transform-box:fill-box;transform-origin:bottom;animation:mt 1.6s ease-in-out infinite}")
    cx, cy = 540, 140
    body = (f'<circle cx="{cx}" cy="{cy}" r="88" fill="none" stroke="{G1}" stroke-opacity=".5" stroke-dasharray="9 7"/>'
            f'<g class="lp"><circle cx="{cx + 88}" cy="{cy}" r="8" fill="{G3}"/></g>')
    body += (f'<g class="inst"><path d="M{cx} {cy - 46}l46 46-46 46-46-46z" fill="{G2}" fill-opacity=".45" '
             f'stroke="{G3}" stroke-width="2"/></g><text x="{cx}" y="{cy + 112}" text-anchor="middle">DISCARDED</text>')
    for i in range(6):
        body += (f'<rect class="mt" style="animation-delay:-{i * .27:.2f}s" x="{90 + i * 38}" y="104" width="22" '
                 f'height="96" rx="2" fill="{G2}" fill-opacity=".5" stroke="{G1}" stroke-opacity=".5"/>')
    body += f'<path d="M80 200h250" stroke="{G1}" stroke-opacity=".6"/><text x="80" y="84">MEASURED</text>'
    return band(css, body)


def me_refusals():
    """Work that does not meet the bar is turned back at the line."""
    css = ("@keyframes tb{0%{transform:translateX(0);opacity:0}16%{opacity:1}48%{transform:translateX(190px)}"
           "70%{transform:translateX(60px);opacity:1}100%{transform:translateX(0);opacity:0}}"
           ".tb{animation:tb 5s ease-in-out infinite}"
           "@keyframes br{0%,100%{stroke-opacity:.5}50%{stroke-opacity:1}}.br{animation:br 2.4s ease-in-out infinite}")
    body = (f'<path class="br" d="M420 34V248" stroke="{G3}" stroke-width="3"/>')
    for i in range(5):
        body += f'<path class="br" style="animation-delay:-{i * .4:.1f}s" d="M402 {56 + i * 42}h36" stroke="{G2}" stroke-width="2"/>'
    for i in range(3):
        body += (f'<rect class="tb" style="animation-delay:-{i * 1.6:.1f}s" x="130" y="{86 + i * 54}" width="40" '
                 f'height="40" rx="4" fill="{G0}" fill-opacity=".5" stroke="{G1}"/>')
    body += (f'<path d="M500 110l56 56m0-56l-56 56" stroke="{G2}" stroke-width="4" stroke-opacity=".7"/>'
             f'<text x="528" y="208" text-anchor="middle">REFUSED</text>')
    return band(css, body)


def me_assurance():
    return shield_band("EVIDENCE")


def me_engagement():
    return en_model()


def me_appendix():
    """A commercial ledger fills line by line and totals."""
    css = ("@keyframes rw{0%{transform:scaleX(0);opacity:0}10%{opacity:1}36%,88%{transform:scaleX(1);opacity:1}"
           "100%{transform:scaleX(1);opacity:1}}"
           ".rw{transform-box:fill-box;transform-origin:left;animation:rw 7s ease-out infinite}"
           "@keyframes tt{0%,62%{fill-opacity:.1}76%,100%{fill-opacity:.7}}.tt{animation:tt 7s ease-out infinite}")
    body = f'<path d="M80 56H700" stroke="{G2}" stroke-width="2"/>'
    for i in range(5):
        y = 86 + i * 32
        body += (f'<rect class="rw" style="animation-delay:{i * .5:.1f}s" x="80" y="{y}" width="{420 - i * 36}" '
                 f'height="12" rx="3" fill="{G3}" fill-opacity=".5"/>')
        body += (f'<rect class="rw" style="animation-delay:{i * .5 + .2:.1f}s" x="{600 + i * 8}" y="{y}" '
                 f'width="{96 - i * 8}" height="12" rx="3" fill="{G2}" fill-opacity=".6"/>')
    body += (f'<path d="M560 254H700" stroke="{G2}" stroke-width="2"/>'
             f'<rect class="tt" x="596" y="222" width="100" height="18" rx="4" fill="{G3}"/>'
             f'<text x="500" y="238" text-anchor="end">TOTAL</text>')
    return band(css, body)


# ---- interface: button auras and the hero overlay ----

def btn(w, h, css, body):
    return svg(w, h, css, body, "xMidYMid meet", 9)


def btn_method():
    """Five stage diamonds with a pulse crossing them."""
    css = (".u{stroke-dasharray:6 160;stroke-dashoffset:6;animation:u 4s linear infinite}"
           "@keyframes u{82%,100%{stroke-dashoffset:-100}}"
           "@keyframes s{0%{fill-opacity:.12}8%{fill-opacity:.9}46%,100%{fill-opacity:.12}}"
           ".s{animation:s 4s ease-out infinite}")
    body = (f'<path d="M14 36H266" stroke="{G1}" stroke-opacity=".55"/>'
            f'<path class="u" pathLength="100" d="M14 36H266" stroke="{G3}" stroke-width="3" stroke-linecap="round"/>')
    for i in range(5):
        x = 14 + i * 63
        body += (f'<path class="s" style="animation-delay:{i * .62:.2f}s" d="M{x} 27l9 9-9 9-9-9z" '
                 f'fill="{G2}" stroke="{G3}"/>')
    return btn(280, 72, css, body)


def btn_capabilities():
    """A domain wheel turning beside a short scope ladder."""
    css = ("@keyframes sg{0%,100%{fill-opacity:.12}16%,32%{fill-opacity:.75}}.sg{animation:sg 5s ease-in-out infinite}"
           "@keyframes sp{to{transform:rotate(360deg)}}.sp{transform-origin:224px 36px;animation:sp 9s linear infinite}")
    body = ""
    for i in range(6):
        a0, a1 = 2 * math.pi * i / 6, 2 * math.pi * (i + 1) / 6
        x0, y0 = 224 + 11 * math.cos(a0), 36 + 11 * math.sin(a0)
        x1, y1 = 224 + 28 * math.cos(a0), 36 + 28 * math.sin(a0)
        x2, y2 = 224 + 28 * math.cos(a1), 36 + 28 * math.sin(a1)
        x3, y3 = 224 + 11 * math.cos(a1), 36 + 11 * math.sin(a1)
        body += (f'<path class="sg" style="animation-delay:-{i * .83:.2f}s" d="M{x0:.0f} {y0:.0f}L{x1:.0f} {y1:.0f}'
                 f'A28 28 0 0 1 {x2:.0f} {y2:.0f}L{x3:.0f} {y3:.0f}A11 11 0 0 0 {x0:.0f} {y0:.0f}z" '
                 f'fill="{G2}" stroke="{G1}" stroke-opacity=".6"/>')
    body += f'<g class="sp"><path d="M224 36L258 26v20z" fill="{G3}" fill-opacity=".2"/></g>'
    for i in range(4):
        body += (f'<path class="sg" style="animation-delay:-{i * .7:.1f}s" d="M24 {16 + i * 14}h{104 - i * 18}" '
                 f'stroke="{G3}" stroke-width="4" fill="none"/>')
    return btn(280, 72, css, body)


def btn_contact():
    """A mark sends and the signal spreads."""
    css = ("@keyframes wv{0%{r:8px;opacity:.9}100%{r:48px;opacity:0}}.wv{animation:wv 3.4s ease-out infinite}"
           "@keyframes em{0%,100%{fill-opacity:.25}50%{fill-opacity:.8}}.em{animation:em 3.4s ease-in-out infinite}")
    body = ""
    for i in range(3):
        body += (f'<circle class="wv" style="animation-delay:-{i * 1.13:.2f}s" cx="92" cy="36" r="8" fill="none" '
                 f'stroke="{G3}" stroke-width="1.5"/>')
    body += f'<path class="em" d="M92 25l11 11-11 11-11-11z" fill="{G2}" stroke="{G3}"/>'
    body += (f'<rect class="em" x="190" y="18" width="62" height="38" rx="3" fill="{G2}" stroke="{G1}"/>'
             f'<path d="M190 20l31 23 31-23" fill="none" stroke="{G3}" stroke-width="1.5"/>')
    body += f'<path d="M112 36h66" stroke="{G0}" stroke-opacity=".6" stroke-dasharray="4 5"/>'
    return btn(280, 72, css, body)


# ---- hero scenes: each one echoes the object in that page's backdrop render ----


def hero(w, h, css, body):
    return svg(w, h, css, body, "xMidYMid meet", 12)


def hero_home():
    """Layered isometric plates with light climbing the stack and beads on the risers."""
    css = ("@keyframes pl{0%,100%{stroke-opacity:.35}50%{stroke-opacity:1}}.pl{animation:pl 5s ease-in-out infinite}"
           "@keyframes cl{0%{transform:translateY(0);opacity:0}14%{opacity:1}100%{transform:translateY(-196px);opacity:0}}"
           ".cl{animation:cl 3.6s ease-in infinite}"
           "@keyframes bd{0%{transform:translateY(-14px);opacity:0}25%,70%{opacity:1}100%{transform:translateY(58px);opacity:0}}"
           ".bd{animation:bd 3s ease-in-out infinite}")
    body = ""
    for k in range(5):
        y = 300 - k * 48
        w = 230 - k * 30
        body += (f'<path class="pl" style="animation-delay:-{k * .6:.1f}s" d="M260 {y}l{w} -{w * 0.42:.0f} '
                 f'{w} {w * 0.42:.0f} -{w} {w * 0.42:.0f}z" fill="{G2}" fill-opacity=".1" stroke="{G3}" stroke-width="2"/>')
    for k in range(3):
        body += f'<rect class="cl" style="animation-delay:-{k * 1.2:.1f}s" x="254" y="296" width="12" height="12" rx="3" fill="{G3}"/>'
    for i, x in enumerate((176, 260, 344)):
        body += f'<path d="M{x} 118V300" stroke="{G1}" stroke-opacity=".45"/>'
        body += f'<circle class="bd" style="animation-delay:-{i * 1:.0f}s" cx="{x}" cy="170" r="7" fill="{G3}"/>'
    return hero(520, 400, css, body)


def hero_software():
    """Exploded circular plates turning on one axis, the escapement alight."""
    css = ("@keyframes sp{to{transform:rotate(360deg)}}"
           "@keyframes gl{0%,100%{fill-opacity:.2}50%{fill-opacity:.75}}.gl{animation:gl 4s ease-in-out infinite}"
           "@keyframes ri{0%,100%{stroke-opacity:.4}50%{stroke-opacity:1}}.ri{animation:ri 5s ease-in-out infinite}")
    body = ""
    for k in range(4):
        cy = 310 - k * 76
        rx = 180 - k * 14
        body += (f'<ellipse class="ri" style="animation-delay:-{k * .8:.1f}s" cx="230" cy="{cy}" rx="{rx}" ry="{rx * 0.34:.0f}" '
                 f'fill="{G0}" fill-opacity=".12" stroke="{G3}" stroke-width="2"/>')
        for t in range(10):
            a = 2 * math.pi * t / 10
            x, y = 230 + rx * 0.84 * math.cos(a), cy + rx * 0.34 * 0.84 * math.sin(a)
            body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="{G2}" fill-opacity=".6"/>'
    body += (f'<g style="transform-origin:230px 234px;animation:sp 11s linear infinite">'
             f'<circle cx="230" cy="234" r="56" fill="none" stroke="{G3}" stroke-width="3" stroke-dasharray="11 9"/></g>'
             f'<g style="transform-origin:230px 234px;animation:sp 7s linear infinite reverse">'
             f'<circle cx="230" cy="234" r="30" fill="none" stroke="{G2}" stroke-width="2.5" stroke-dasharray="7 6"/></g>'
             f'<circle class="gl" cx="230" cy="234" r="15" fill="{G3}"/>')
    for i, x in enumerate((96, 230, 364)):
        body += f'<path d="M{x} 352v26" stroke="{G2}" stroke-width="3" stroke-opacity=".6"/>'
    return hero(460, 400, css, body)


def hero_ai():
    """Nested armillary rings turning around a lit core, nodes firing on the lattice."""
    css = ("@keyframes sp{to{transform:rotate(360deg)}}"
           "@keyframes core{0%,100%{r:22px;fill-opacity:.55}50%{r:28px;fill-opacity:.95}}"
           ".core{animation:core 4s ease-in-out infinite}"
           "@keyframes nd{0%,100%{fill-opacity:.2}50%{fill-opacity:1}}.nd{animation:nd 3s ease-in-out infinite}")
    cx, cy = 210, 210
    body = (f'<g style="transform-origin:{cx}px {cy}px;animation:sp 26s linear infinite">'
            f'<ellipse cx="{cx}" cy="{cy}" rx="170" ry="64" fill="none" stroke="{G3}" stroke-width="3"/></g>'
            f'<g style="transform-origin:{cx}px {cy}px;animation:sp 20s linear infinite reverse">'
            f'<ellipse cx="{cx}" cy="{cy}" rx="64" ry="170" fill="none" stroke="{G2}" stroke-width="3"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="170" fill="none" stroke="{G1}" stroke-width="2" stroke-opacity=".6"/>')
    pts = []
    for i, a in enumerate([2 * math.pi * k / 12 for k in range(12)]):
        r = 170 if i % 2 == 0 else 112
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    for i, (x, y) in enumerate(pts):
        nx, ny = pts[(i + 1) % len(pts)]
        body += f'<path d="M{x:.0f} {y:.0f}L{nx:.0f} {ny:.0f}" stroke="{G0}" stroke-opacity=".55"/>'
        body += f'<path d="M{x:.0f} {y:.0f}L{cx} {cy}" stroke="{G0}" stroke-opacity=".3"/>'
        body += (f'<circle class="nd" style="animation-delay:-{i * .25:.2f}s" cx="{x:.0f}" cy="{y:.0f}" r="7" '
                 f'fill="{G3}"/>')
    body += f'<circle class="core" cx="{cx}" cy="{cy}" r="22" fill="{G3}"/>'
    return hero(420, 420, css, body)


def hero_trading():
    """Candles rising along a ribbon, the dial sweeping at the end of the run."""
    css = ("@keyframes ca{0%{opacity:0;transform:translateY(16px)}8%,78%{opacity:1;transform:translateY(0)}"
           "92%,100%{opacity:0}}.ca{animation:ca 8s linear infinite}"
           ".rb{stroke-dasharray:560;stroke-dashoffset:560;animation:rb 8s linear infinite}"
           "@keyframes rb{72%,100%{stroke-dashoffset:0}}"
           "@keyframes nd{0%,100%{transform:rotate(-52deg)}50%{transform:rotate(46deg)}}"
           ".nd{transform-box:fill-box;transform-origin:bottom;animation:nd 6s ease-in-out infinite}")
    ribbon = "M20 300C90 300 110 206 190 196S290 250 360 196"
    body = (f'<path d="{ribbon}" fill="none" stroke="{G1}" stroke-width="7" stroke-opacity=".35"/>'
            f'<path class="rb" d="{ribbon}" fill="none" stroke="{G3}" stroke-width="3"/>')
    tops = [(44, 286), (82, 262), (120, 236), (158, 206), (196, 216), (234, 234), (272, 212), (310, 188), (348, 176)]
    for i, (x, y) in enumerate(tops):
        h = 38 + (i * 19) % 46
        body += (f'<g class="ca" style="animation-delay:{i * .42:.2f}s">'
                 f'<path d="M{x} {y - h - 14}V{y + 10}" stroke="{G2}" stroke-width="2"/>'
                 f'<rect x="{x - 9}" y="{y - h}" width="18" height="{h}" rx="2" fill="{G2}" fill-opacity=".75" stroke="{G3}"/></g>')
    body += (f'<circle cx="446" cy="238" r="76" fill="{G0}" fill-opacity=".14" stroke="{G3}" stroke-width="3"/>'
             f'<circle cx="446" cy="238" r="52" fill="none" stroke="{G1}" stroke-width="1.5" stroke-dasharray="4 8"/>'
             f'<g class="nd"><path d="M446 238V176" stroke="{G3}" stroke-width="4"/></g>'
             f'<circle cx="446" cy="238" r="8" fill="{G3}"/>')
    return hero(540, 380, css, body)


def hero_enterprise():
    """Spires rising from a tiered platform, crowns lighting across the estate."""
    css = ("@keyframes cr{0%,100%{fill-opacity:.15}50%{fill-opacity:.9}}.cr{animation:cr 4s ease-in-out infinite}"
           "@keyframes lk{to{stroke-dashoffset:-16}}.lk{stroke-dasharray:5 11;animation:lk 1.6s linear infinite}"
           "@keyframes pf{0%,100%{stroke-opacity:.4}50%{stroke-opacity:.9}}.pf{animation:pf 5s ease-in-out infinite}")
    cx = 260
    body = (f'<path class="pf" d="M{cx} 268l200 76-200 76-200-76z" fill="{G0}" fill-opacity=".16" stroke="{G3}" stroke-width="2"/>'
            f'<path class="pf" style="animation-delay:-2s" d="M{cx} 300l160 60-160 60-160-60z" fill="none" stroke="{G2}" stroke-width="1.5"/>')
    towers = [(cx, 70, 96), (cx - 104, 150, 62), (cx + 104, 150, 62), (cx - 184, 212, 42), (cx + 184, 212, 42)]
    for i, (x, top, h) in enumerate(towers):
        base = top + h + 78
        body += (f'<path d="M{x - 22} {top + h}l22-{h} 22 {h}v{78}l-22 12-22-12z" fill="{G0}" fill-opacity=".3" '
                 f'stroke="{G1}" stroke-width="1.5"/>')
        body += (f'<path class="cr" style="animation-delay:-{i * .8:.1f}s" d="M{x} {top}l20 {h * .5:.0f}-20 {h * .5:.0f}'
                 f'-20-{h * .5:.0f}z" fill="{G3}" stroke="{G3}" stroke-width="1.5"/>')
    for i in range(4):
        x1, y1 = towers[i][0], towers[i][1] + towers[i][2] + 40
        x2, y2 = towers[i + 1][0], towers[i + 1][1] + towers[i + 1][2] + 40
        body += f'<path class="lk" style="animation-delay:-{i * .4:.1f}s" d="M{x1} {y1}L{x2} {y2}" stroke="{G3}" stroke-width="2"/>'
    return hero(520, 440, css, body)


def hero_projects():
    """A lit cabinet: each shelf takes the light and the pieces on it answer."""
    css = ("@keyframes sh{0%,100%{opacity:.14}24%,42%{opacity:.75}}.sh{animation:sh 7.5s ease-in-out infinite}"
           "@keyframes ob{0%,100%{fill-opacity:.15}24%,42%{fill-opacity:.85}}.ob{animation:ob 7.5s ease-in-out infinite}"
           "@keyframes fr{0%,100%{stroke-opacity:.5}50%{stroke-opacity:1}}.fr{animation:fr 5s ease-in-out infinite}")
    body = (f'<path class="fr" d="M60 96a130 42 0 0 1 260 0v264H60z" fill="{G0}" fill-opacity=".1" stroke="{G3}" stroke-width="2.5"/>'
            f'<path d="M44 360h292v26H44z" fill="{G0}" fill-opacity=".3" stroke="{G2}" stroke-width="2"/>')
    for s in range(3):
        y = 168 + s * 66
        body += f'<path d="M66 {y}h248" stroke="{G3}" stroke-width="2.5" stroke-opacity=".7"/>'
        body += (f'<path class="sh" style="animation-delay:-{s * 2.5:.1f}s" d="M110 {y - 58}l34 56h-68z" fill="{G3}"/>')
        for o in range(3):
            x = 104 + o * 76
            body += (f'<circle class="ob" style="animation-delay:-{(s * 3 + o) * .8:.1f}s" cx="{x}" cy="{y - 18}" r="15" '
                     f'fill="{G2}" stroke="{G3}" stroke-width="1.5"/>')
    return hero(380, 420, css, body)


def hero_about():
    """A long colonnade curve with light running its rail, a small orrery holding station."""
    css = (".rl{stroke-dasharray:14 300;animation:rl 4.5s linear infinite}@keyframes rl{to{stroke-dashoffset:-314}}"
           "@keyframes sp{to{transform:rotate(360deg)}}"
           "@keyframes pod{0%,100%{fill-opacity:.2}50%{fill-opacity:.8}}.pod{animation:pod 4s ease-in-out infinite}")
    arc = "M120 300C240 196 400 150 540 150"
    body = (f'<path d="{arc}" fill="none" stroke="{G1}" stroke-width="8" stroke-opacity=".3"/>'
            f'<path class="rl" d="{arc}" fill="none" stroke="{G3}" stroke-width="3"/>'
            f'<path d="M120 342C240 238 400 192 540 192" fill="none" stroke="{G0}" stroke-width="6" stroke-opacity=".35"/>')
    for i, (x, y) in enumerate(((196, 252), (278, 212), (366, 184), (458, 164))):
        body += (f'<path d="M{x} {y}v42" stroke="{G2}" stroke-width="2.5" stroke-opacity=".7"/>'
                 f'<circle class="pod" style="animation-delay:-{i * .9:.1f}s" cx="{x}" cy="{y - 16}" r="14" '
                 f'fill="{G2}" stroke="{G3}" stroke-width="1.5"/>')
    gx, gy = 72, 250
    body += (f'<g style="transform-origin:{gx}px {gy}px;animation:sp 17s linear infinite">'
             f'<ellipse cx="{gx}" cy="{gy}" rx="46" ry="18" fill="none" stroke="{G3}" stroke-width="2.5"/></g>'
             f'<g style="transform-origin:{gx}px {gy}px;animation:sp 12s linear infinite reverse">'
             f'<ellipse cx="{gx}" cy="{gy}" rx="18" ry="46" fill="none" stroke="{G2}" stroke-width="2.5"/></g>'
             f'<circle class="pod" cx="{gx}" cy="{gy}" r="19" fill="{G3}"/>'
             f'<path d="M{gx} {gy + 46}v24m-20 0h40" stroke="{G2}" stroke-width="2.5"/>')
    return hero(580, 380, css, body)


def hero_capabilities():
    """An instrument case: every compartment lights in turn, lid and base alike."""
    css = ("@keyframes cp{0%,100%{fill-opacity:.1;stroke-opacity:.5}12%,26%{fill-opacity:.7;stroke-opacity:1}}"
           ".cp{animation:cp 8s ease-in-out infinite}"
           "@keyframes ls{0%,100%{opacity:.15}50%{opacity:.6}}.ls{animation:ls 4s ease-in-out infinite}")
    body = (f'<path d="M80 150l180-72 240 48-180 76z" fill="{G0}" fill-opacity=".16" stroke="{G3}" stroke-width="2.5"/>'
            f'<path d="M80 150v34l240 54 180-76v-34" fill="{G0}" fill-opacity=".1" stroke="{G2}" stroke-width="2"/>'
            f'<path d="M100 238l220 50 170-72" fill="none" stroke="{G1}" stroke-width="2" stroke-opacity=".6"/>')
    for i in range(4):
        x = 126 + i * 86
        body += (f'<path class="cp" style="animation-delay:-{i * 2:.0f}s" d="M{x} {136 - i * 7}l54 11-30 30-54-12z" '
                 f'fill="{G2}" stroke="{G3}" stroke-width="1.5"/>')
    for i in range(4):
        x = 150 + i * 80
        body += (f'<path class="cp" style="animation-delay:-{i * 2 + 1:.0f}s" d="M{x} {252 + i * 2}l52 11 34-15-52-11z" '
                 f'fill="{G2}" stroke="{G3}" stroke-width="1.5"/>')
    body += f'<path class="ls" d="M260 80l20 -22M340 92l20-22M420 104l20-22" stroke="{G3}" stroke-width="3"/>'
    return hero(560, 340, css, body)


def hero_credentials():
    """A struck medallion turning before a receding wall of seals, each verified under a passing light."""
    css = ("@keyframes sp{to{transform:rotate(360deg)}}"
           "@keyframes sl{0%,100%{fill-opacity:.28}50%{fill-opacity:.72}}.sl{animation:sl 5s ease-in-out infinite}"
           "@keyframes sg{0%,100%{fill-opacity:.08;stroke-opacity:.4}10%,24%{fill-opacity:.7;stroke-opacity:1}}"
           ".sg{animation:sg 9s ease-in-out infinite}"
           "@keyframes mk{0%,100%{opacity:0}12%,26%{opacity:1}}.mk{animation:mk 9s ease-in-out infinite}"
           "@keyframes sweep{0%{transform:translateX(-80px);opacity:0}12%,80%{opacity:.5}"
           "100%{transform:translateX(330px);opacity:0}}.sweep{animation:sweep 9s linear infinite}"
           "@keyframes bo{0%,100%{fill-opacity:.6;r:17px}50%{fill-opacity:1;r:21px}}.bo{animation:bo 4s ease-in-out infinite}")
    cx, cy = 124, 206
    body = (f'<g style="transform-origin:{cx}px {cy}px;animation:sp 24s linear infinite">'
            f'<circle cx="{cx}" cy="{cy}" r="110" fill="none" stroke="{G3}" stroke-width="3" stroke-dasharray="15 11"/></g>'
            f'<g style="transform-origin:{cx}px {cy}px;animation:sp 16s linear infinite reverse">'
            f'<circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="{G1}" stroke-width="1.5" stroke-dasharray="4 9"/></g>')
    body += (f'<circle class="sl" cx="{cx}" cy="{cy}" r="84" fill="{G2}" stroke="{G3}" stroke-width="2.5"/>'
             f'<circle cx="{cx}" cy="{cy}" r="68" fill="none" stroke="{G3}" stroke-width="1.5" stroke-opacity=".8"/>'
             f'<circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="{G1}" stroke-width="1.5"/>')
    for t in range(16):
        a = 2 * math.pi * t / 16
        r0, r1 = (70, 82) if t % 2 == 0 else (75, 82)
        body += (f'<path d="M{cx + r0 * math.cos(a):.0f} {cy + r0 * math.sin(a):.0f}L'
                 f'{cx + r1 * math.cos(a):.0f} {cy + r1 * math.sin(a):.0f}" stroke="{G3}" stroke-opacity=".75"/>')
    for t in range(12):
        a = math.pi / 12 + 2 * math.pi * t / 12
        body += (f'<path d="M{cx} {cy}l{44 * math.cos(a):.0f} {44 * math.sin(a):.0f}" stroke="{G1}" stroke-opacity=".45"/>')
    body += f'<circle class="bo" cx="{cx}" cy="{cy}" r="17" fill="{G3}"/>'
    body += f'<path d="M232 72V344" stroke="{G1}" stroke-width="2" stroke-opacity=".4"/>'
    cols = ((272, 48, 132, 282), (372, 40, 146, 272), (452, 33, 157, 263), (516, 27, 165, 256))
    for c, (x, r, ya, yb) in enumerate(cols):
        body += (f'<path d="M{x} {ya - r - 14}V{yb + r + 14}" stroke="{G1}" stroke-width="1.5" stroke-opacity=".35"/>')
        for row, y in enumerate((ya, yb)):
            i = row * 4 + c
            body += (f'<circle class="sg" style="animation-delay:-{i * 1.1:.2f}s" cx="{x}" cy="{y}" r="{r}" '
                     f'fill="{G2}" stroke="{G3}" stroke-width="2"/>')
            if c < 2:
                for t in range(6):
                    a = 2 * math.pi * t / 6
                    body += (f'<path d="M{x + r * .55 * math.cos(a):.0f} {y + r * .55 * math.sin(a):.0f}L'
                             f'{x + r * .86 * math.cos(a):.0f} {y + r * .86 * math.sin(a):.0f}" stroke="{G1}" stroke-opacity=".6"/>')
            body += (f'<g class="mk" style="animation-delay:-{i * 1.1:.2f}s"><path d="M{x - r * .4:.0f} {y}l'
                     f'{r * .3:.0f} {r * .32:.0f} {r * .55:.0f}-{r * .62:.0f}" fill="none" stroke="{G3}" stroke-width="3"/></g>')
    body += (f'<g class="sweep"><path d="M250 64l34 0-22 292h-34z" fill="{G3}" fill-opacity=".16"/></g>')
    body += f'<path d="M244 352h300" stroke="{G2}" stroke-width="2" stroke-opacity=".5"/>'
    return hero(560, 400, css, body)


def hero_engagement():
    """Sand running in the glass while the terms are signed beneath it."""
    css = ("@keyframes fall{0%{transform:translateY(0);opacity:0}15%{opacity:1}85%{opacity:1}"
           "100%{transform:translateY(96px);opacity:0}}.fall{animation:fall 2.4s linear infinite}"
           "@keyframes top{0%{transform:scaleY(1)}100%{transform:scaleY(.15)}}"
           ".top{transform-box:fill-box;transform-origin:top;animation:top 9s ease-in-out infinite alternate}"
           "@keyframes bot{0%{transform:scaleY(.15)}100%{transform:scaleY(1)}}"
           ".bot{transform-box:fill-box;transform-origin:bottom;animation:bot 9s ease-in-out infinite alternate}"
           ".sig{stroke-dasharray:260;stroke-dashoffset:260;animation:sig 9s ease-out infinite}"
           "@keyframes sig{20%{stroke-dashoffset:260}70%,100%{stroke-dashoffset:0}}")
    body = (f'<path d="M78 48h164M78 268h164" stroke="{G3}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M96 48c0 64 64 86 64 110s-64 46-64 110" fill="none" stroke="{G2}" stroke-width="3"/>'
            f'<path d="M224 48c0 64-64 86-64 110s64 46 64 110" fill="none" stroke="{G2}" stroke-width="3"/>')
    body += (f'<path class="top" d="M104 62h112c0 50-56 72-56 90-0-18-56-40-56-90z" fill="{G3}" fill-opacity=".75"/>'
             f'<path class="bot" d="M110 254h100c0-44-50-62-50-78 0 16-50 34-50 78z" fill="{G3}" fill-opacity=".75"/>')
    for i in range(3):
        body += f'<rect class="fall" style="animation-delay:-{i * .8:.1f}s" x="157" y="158" width="6" height="12" fill="{G3}"/>'
    body += (f'<path d="M40 332h240" stroke="{G1}" stroke-width="2" stroke-opacity=".6"/>'
             f'<path class="sig" d="M60 322c26-26 38 12 58-6s32 10 54-10 38 14 60-8" fill="none" stroke="{G3}" stroke-width="2.5"/>')
    return hero(320, 380, css, body)


def hero_method():
    """A receding colonnade of gates; the light clears each one in fixed order."""
    css = ("@keyframes gt{0%,100%{stroke-opacity:.35;fill-opacity:.06}10%,22%{stroke-opacity:1;fill-opacity:.4}}"
           ".gt{animation:gt 9s ease-in-out infinite}"
           "@keyframes mv{0%{transform:translateX(0);opacity:0}6%{opacity:1}88%{opacity:1}"
           "100%{transform:translateX(470px);opacity:0}}.mv{animation:mv 9s linear infinite}"
           "@keyframes rl{0%,100%{stroke-opacity:.4}50%{stroke-opacity:.9}}.rl{animation:rl 4s ease-in-out infinite}")
    body = ""
    n = 6
    for i in range(n):
        x = 40 + i * 92
        h = 250 - i * 32
        w = 54 - i * 6
        y = 300 - h
        body += (f'<g class="gt" style="animation-delay:{i * .82:.2f}s">'
                 f'<path d="M{x} 300V{y + w}a{w} {w} 0 0 1 {w * 2} 0V300" fill="{G2}" stroke="{G3}" stroke-width="2.5"/>'
                 f'<circle cx="{x + w}" cy="{y + w}" r="{max(7, w * 0.3):.0f}" fill="none" stroke="{G3}" stroke-width="2"/></g>')
    body += (f'<path class="rl" d="M20 312h520" stroke="{G3}" stroke-width="3"/>'
             f'<path class="rl" style="animation-delay:-2s" d="M20 326h520" stroke="{G1}" stroke-width="2"/>')
    body += f'<circle class="mv" cx="52" cy="292" r="13" fill="{G3}"/>'
    return hero(560, 340, css, body)



def hero_legal():
    """A charter under seal, its clauses ruled, the balance holding above."""
    css = (".cl{transform-box:fill-box;transform-origin:left;animation:cl 7s ease-out infinite}"
           "@keyframes cl{0%{transform:scaleX(0)}16%,86%{transform:scaleX(1)}100%{transform:scaleX(1)}}"
           "@keyframes sp{to{transform:rotate(360deg)}}"
           "@keyframes se{0%,54%{fill-opacity:.2}70%,100%{fill-opacity:.85}}.se{animation:se 7s ease-out infinite}"
           "@keyframes tp{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}"
           ".tp{transform-origin:300px 70px;animation:tp 6s ease-in-out infinite}")
    body = (f'<path d="M150 120h300v210H150z" fill="#050505" fill-opacity=".62" stroke="{G3}" stroke-width="2.5"/>'
            f'<path d="M150 120l-22 18v210l22-18M450 120l22 18v210l-22-18" fill="{G0}" fill-opacity=".2" '
            f'stroke="{G2}" stroke-width="2"/>')
    for i, w in enumerate((250, 190, 238, 160, 214)):
        body += (f'<rect class="cl" style="animation-delay:{i * .55:.1f}s" x="176" y="{150 + i * 30}" width="{w}" '
                 f'height="9" rx="4" fill="{G3}" fill-opacity=".62"/>')
    body += (f'<g style="transform-origin:396px 300px;animation:sp 20s linear infinite">'
             f'<circle cx="396" cy="300" r="46" fill="none" stroke="{G3}" stroke-width="2.5" stroke-dasharray="12 9"/></g>'
             f'<circle class="se" cx="396" cy="300" r="30" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
             f'<path d="M382 300l10 11 19-22" fill="none" stroke="{G3}" stroke-width="3"/>')
    body += (f'<path d="M300 48v44M274 96h52" stroke="{G3}" stroke-width="2.5"/>'
             '<g class="tp">'
             f'<path d="M244 70h112" stroke="{G3}" stroke-width="2.5"/>'
             f'<path d="M228 70h32l-16 26z" fill="{G2}" fill-opacity=".5" stroke="{G3}" stroke-width="1.5"/>'
             f'<path d="M340 70h32l-16 26z" fill="{G2}" fill-opacity=".5" stroke="{G3}" stroke-width="1.5"/>'
             '</g>')
    return hero(600, 380, css, body)


# ---- cards: small motifs behind domain groups, stages and clauses (300 x 200) ----


def card(css, body):
    return svg(300, 200, css, body, "xMaxYMid meet", 10)


def cap_lang_systems():
    css = ("@keyframes a{0%,100%{fill-opacity:.1}14%,55%{fill-opacity:.8}}.a{animation:a 5s ease-in-out infinite}"
           "@keyframes pt{0%{transform:translateX(0)}80%,100%{transform:translateX(150px)}}"
           ".pt{animation:pt 5s steps(6) infinite}")
    body = f'<defs><rect id="c" width="22" height="16" rx="2" fill="{G2}" stroke="{G0}"/></defs>'
    for r in range(4):
        for c in range(6):
            body += (f'<use class="a" style="animation-delay:{((r * 6 + c) % 12) * .4:.1f}s" href="#c" '
                     f'x="{120 + c * 28}" y="{56 + r * 26}"/>')
    body += f'<g class="pt"><path d="M124 48l12 0-6-9z" fill="{G3}"/></g>'
    body += f'<path d="M104 40V168" stroke="{G1}" stroke-dasharray="3 5"/>'
    return card(css, body)


def cap_lang_services():
    css = (FLOW + "@keyframes nd{0%,100%{fill-opacity:.15}50%{fill-opacity:.8}}.nd{animation:nd 3s ease-in-out infinite}")
    body = f'<rect x="92" y="84" width="46" height="32" rx="4" fill="#050505" fill-opacity=".7" stroke="{G2}"/>'
    for i, y in enumerate((56, 100, 144)):
        d = f"M138 100C176 100 190 {y} 226 {y}"
        body += f'<path d="{d}" fill="none" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, delay=i * .7)
        body += (f'<rect class="nd" style="animation-delay:-{i * .6:.1f}s" x="226" y="{y - 14}" width="54" height="28" '
                 f'rx="4" fill="{G2}" stroke="{G1}"/>')
    return card(css, body)


def cap_lang_scripting():
    css = (".t{transform-box:fill-box;transform-origin:left;animation:t 4s steps(1) infinite}"
           "@keyframes t{0%{transform:scaleX(0)}25%,88%{transform:scaleX(1)}100%{transform:scaleX(0)}}"
           "@keyframes k{50%{opacity:0}}.k{animation:k 1s steps(1) infinite}")
    body = (f'<rect x="96" y="48" width="180" height="104" rx="5" fill="#050505" fill-opacity=".82" stroke="{G2}"/>'
            f'<path d="M96 68H276" stroke="{G1}"/>'
            f'<text x="110" y="96" style="fill:{G2}">$</text>')
    for i, w in enumerate((104, 72, 128)):
        body += (f'<rect class="t" style="animation-delay:{i * .5:.1f}s" x="126" y="{86 + i * 20}" width="{w}" '
                 f'height="8" rx="3" fill="{G3}" fill-opacity=".8"/>')
    body += f'<rect class="k" x="196" y="126" width="7" height="9" fill="{G3}"/>'
    return card(css, body)


def cap_platform_desktop():
    css = (".d{stroke-dasharray:130;stroke-dashoffset:130;animation:d 4.5s ease-out infinite}"
           "@keyframes d{12%{stroke-dashoffset:130}66%,100%{stroke-dashoffset:0}}"
           "@keyframes fr{0%,100%{stroke-opacity:.5}50%{stroke-opacity:1}}.fr{animation:fr 4s ease-in-out infinite}")
    body = (f'<rect class="fr" x="92" y="44" width="186" height="118" rx="5" fill="#050505" fill-opacity=".72" stroke="{G3}"/>'
            f'<path d="M92 64H278" stroke="{G1}"/>')
    body += "".join(f'<circle cx="{104 + i * 11}" cy="54" r="3" fill="{G2}"/>' for i in range(3))
    for i, w in enumerate((122, 86, 104)):
        body += (f'<path class="d" style="animation-delay:{i * .4:.1f}s" d="M108 {88 + i * 24}h{w}" stroke="{G3}" '
                 f'stroke-width="6" stroke-opacity=".65" stroke-linecap="round"/>')
    return card(css, body)


def cap_platform_mobile():
    css = ("@keyframes rp{0%{r:4px;opacity:.9}100%{r:38px;opacity:0}}.rp{animation:rp 3s ease-out infinite}"
           "@keyframes sc{0%,100%{fill-opacity:.1}50%{fill-opacity:.4}}.sc{animation:sc 4s ease-in-out infinite}")
    body = (f'<rect x="196" y="38" width="76" height="130" rx="11" fill="#050505" fill-opacity=".78" stroke="{G3}" stroke-width="2"/>'
            f'<rect class="sc" x="204" y="52" width="60" height="96" rx="4" fill="{G2}"/>'
            f'<path d="M222 46h24" stroke="{G2}" stroke-width="2"/>')
    for i in range(3):
        body += (f'<circle class="rp" style="animation-delay:-{i:.0f}s" cx="140" cy="100" r="4" fill="none" '
                 f'stroke="{G3}" stroke-width="2"/>')
    body += f'<circle cx="140" cy="100" r="6" fill="{G3}"/>'
    return card(css, body)


def cap_platform_embedded():
    css = (".w{stroke-dasharray:300;stroke-dashoffset:300;animation:w 4s linear infinite}"
           "@keyframes w{74%,100%{stroke-dashoffset:0}}"
           "@keyframes ti{0%,40%,100%{opacity:0}52%,68%{opacity:1}}.ti{animation:ti 4s ease-out infinite}")
    bits = [1, 0, 1, 1, 0, 0, 1, 0]
    d, x, prev = "M96 118", 96, bits[0]
    for b in bits[1:]:
        x += 24
        if b != prev:
            d += f"H{x}V{118 if b == 0 else 76}"
            prev = b
    d += "H276"
    body = (f'<path d="{d}" fill="none" stroke="{G1}" stroke-opacity=".4"/>'
            f'<path class="w" d="{d}" fill="none" stroke="{G3}" stroke-width="2"/>')
    body += (f'<g class="ti"><path d="M196 160l10-24h-7l9-20-17 26h7z" fill="{G3}"/></g>'
             f'<path d="M96 160H276" stroke="{G2}" stroke-dasharray="4 7"/>')
    return card(css, body)


def cap_data_movement():
    css = (FLOW + "@keyframes sg{0%,100%{fill-opacity:.14}50%{fill-opacity:.55}}.sg{animation:sg 3.5s ease-in-out infinite}")
    body = ""
    for i, x in enumerate((104, 180, 256)):
        body += (f'<rect class="sg" style="animation-delay:-{i:.0f}s" x="{x - 22}" y="80" width="44" height="40" '
                 f'rx="4" fill="{G2}" stroke="{G1}"/>')
        if i < 2:
            d = f"M{x + 22} 100H{x + 54}"
            body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, delay=i * .8)
    body += f'<path d="M96 148h180" stroke="{G1}" stroke-opacity=".4" stroke-dasharray="3 6"/>'
    return card(css, body)


def cap_data_storage():
    css = ("@keyframes rw{0%,100%{fill-opacity:.12}45%{fill-opacity:.7}}.rw{animation:rw 4.5s ease-in-out infinite}"
           "@keyframes cl{0%,40%{fill-opacity:.12}72%,100%{fill-opacity:.65}}.cl{animation:cl 4.5s ease-in-out infinite}")
    body = ""
    for r in range(3):
        for c in range(3):
            body += (f'<rect class="rw" style="animation-delay:-{r * .5:.1f}s" x="{104 + c * 26}" y="{64 + r * 26}" '
                     f'width="21" height="21" rx="2" fill="{G2}" stroke="{G0}" stroke-opacity=".6"/>')
            body += (f'<rect class="cl" style="animation-delay:-{c * .5:.1f}s" x="{206 + c * 26}" y="{64 + r * 26}" '
                     f'width="21" height="21" rx="2" fill="{G2}" stroke="{G0}" stroke-opacity=".6"/>')
    body += f'<path d="M184 100h16l-6-6m6 6l-6 6" fill="none" stroke="{G3}" stroke-width="2"/>'
    return card(css, body)


def cap_ai_ml():
    css = (".e{stroke:#F6E6B0;stroke-width:1.5;stroke-dasharray:4 40;fill:none;animation:e 2.2s linear infinite}"
           "@keyframes e{to{stroke-dashoffset:-44}}"
           "@keyframes n{0%,100%{fill-opacity:.2}50%{fill-opacity:.95}}.n{animation:n 3s ease-in-out infinite}")
    layers = [(118, [66, 100, 134]), (196, [80, 120]), (266, [100])]
    body = ""
    k = 0
    for (x1, ys1), (x2, ys2) in zip(layers, layers[1:]):
        for y1 in ys1:
            for y2 in ys2:
                d = f"M{x1} {y1}L{x2} {y2}"
                body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".5"/>'
                body += f'<path class="e" style="animation-delay:-{(k * .3) % 2.2:.2f}s" d="{d}"/>'
                k += 1
    for j, (x, ys) in enumerate(layers):
        for i, y in enumerate(ys):
            body += (f'<circle class="n" style="animation-delay:-{(i + j) * .4:.1f}s" cx="{x}" cy="{y}" r="6" '
                     f'fill="{G2}" stroke="{G3}"/>')
    return card(css, body)


def cap_infra_cloud():
    css = ("@keyframes up{0%{transform:translateY(10px);opacity:0}30%,78%{transform:translateY(0);opacity:.8}"
           "100%{opacity:0}}.up{animation:up 4s ease-out infinite}"
           "@keyframes cd{0%,100%{stroke-opacity:.5}50%{stroke-opacity:1}}.cd{animation:cd 4s ease-in-out infinite}")
    body = (f'<path class="cd" d="M104 78c0-18 17-30 35-26 6-15 28-21 40-10 14-10 35-1 36 15 17 1 27 17 21 31H104z" '
            f'fill="{G0}" fill-opacity=".2" stroke="{G3}"/>')
    for i in range(3):
        body += (f'<rect class="up" style="animation-delay:-{i * .7:.1f}s" x="{118 + i * 54}" y="118" width="44" '
                 f'height="30" rx="4" fill="{G2}" stroke="{G1}"/>')
    body += f'<path d="M104 160h172" stroke="{G1}" stroke-opacity=".5"/>'
    return card(css, body)


def cap_infra_delivery():
    css = (FLOW + "@keyframes st{0%,100%{fill-opacity:.12}50%{fill-opacity:.6}}.st{animation:st 3.6s ease-in-out infinite}"
           "@keyframes ok{0%,100%{opacity:.2}50%{opacity:1}}.ok{animation:ok 3s ease-in-out infinite}")
    body = ""
    for i, x in enumerate((110, 176, 242)):
        body += (f'<path class="st" style="animation-delay:-{i:.0f}s" d="M{x} 66l26 15v30l-26 15-26-15V81z" '
                 f'fill="{G2}" stroke="{G1}"/>')
        if i < 2:
            d = f"M{x + 26} 96H{x + 40}"
            body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, delay=i * .7)
        body += (f'<path class="ok" style="animation-delay:-{i * .8:.1f}s" d="M{x - 9} 142l7 8 13-15" fill="none" '
                 f'stroke="{G3}" stroke-width="2"/>')
    return card(css, body)


def cap_verify_test():
    css = ("@keyframes ps{0%,100%{fill-opacity:.1}30%,66%{fill-opacity:.8}}.ps{animation:ps 5s ease-in-out infinite}"
           "@keyframes cv{0%{transform:scaleX(.1)}62%,100%{transform:scaleX(1)}}"
           ".cv{transform-box:fill-box;transform-origin:left;animation:cv 5s ease-out infinite}")
    body = ""
    for r in range(3):
        for c in range(5):
            body += (f'<path class="ps" style="animation-delay:-{((r + c) % 6) * .6:.1f}s" '
                     f'd="M{116 + c * 32} {60 + r * 30}l10 10-10 10-10-10z" fill="{G2}" stroke="{G3}"/>')
    body += (f'<rect x="106" y="156" width="160" height="11" rx="5" fill="{G0}" fill-opacity=".25" stroke="{G1}"/>'
             f'<rect class="cv" x="108" y="158" width="156" height="7" rx="3" fill="{G3}" fill-opacity=".8"/>')
    return card(css, body)


def cap_assure_security():
    css = ("@keyframes sw{0%{transform:translateY(-8px);opacity:0}18%,82%{opacity:1}"
           "100%{transform:translateY(96px);opacity:0}}.sw{animation:sw 3.6s ease-in-out infinite}"
           "@keyframes lk{0%,100%{fill-opacity:.25}50%{fill-opacity:.75}}.lk{animation:lk 4s ease-in-out infinite}")
    body = (f'<path class="lk" d="M212 46l50 19v38c0 30-23 47-50 57-27-10-50-27-50-57V65z" fill="{G2}" '
            f'stroke="{G3}" stroke-width="2"/>'
            f'<path d="M198 104v-13a14 14 0 0 1 28 0v13" fill="none" stroke="{G3}" stroke-width="2"/>'
            f'<rect x="194" y="104" width="36" height="26" rx="3" fill="{G0}" fill-opacity=".5" stroke="{G3}"/>')
    body += f'<g class="sw"><path d="M160 62h104" stroke="{G3}" stroke-width="2"/></g>'
    for i in range(3):
        body += (f'<path d="M104 {70 + i * 28}l7 8 14-16" fill="none" stroke="{G3}" stroke-width="2" stroke-opacity=".6"/>')
    return card(css, body)



# ---- stage, example, mandate and clause cards ----


def st_mandate_brief():
    css = (".l{transform-box:fill-box;transform-origin:left;animation:l 5s ease-out infinite}"
           "@keyframes l{0%{transform:scaleX(0)}20%,84%{transform:scaleX(1)}100%{transform:scaleX(1)}}"
           "@keyframes se{0%,56%{fill-opacity:.15}72%,100%{fill-opacity:.85}}.se{animation:se 5s ease-out infinite}")
    body = f'<rect x="120" y="40" width="130" height="120" rx="5" fill="#050505" fill-opacity=".7" stroke="{G3}"/>'
    for i, w in enumerate((92, 68, 100, 54)):
        body += (f'<rect class="l" style="animation-delay:{i * .5:.1f}s" x="134" y="{58 + i * 20}" width="{w}" '
                 f'height="7" rx="3" fill="{G3}" fill-opacity=".75"/>')
    body += f'<circle class="se" cx="228" cy="146" r="16" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
    return card(css, body)


def st_precedent_research():
    css = ("@keyframes mg{0%{transform:translate(0,0)}50%{transform:translate(86px,34px)}100%{transform:translate(0,0)}}"
           ".mg{animation:mg 6s ease-in-out infinite}"
           "@keyframes hit{0%,100%{fill-opacity:.12}50%{fill-opacity:.7}}.hit{animation:hit 3s ease-in-out infinite}")
    body = ""
    for i in range(4):
        body += (f'<rect class="hit" style="animation-delay:-{i * .7:.1f}s" x="112" y="{52 + i * 28}" width="140" '
                 f'height="20" rx="3" fill="{G2}" stroke="{G1}" stroke-opacity=".6"/>')
    body += (f'<g class="mg"><circle cx="146" cy="70" r="24" fill="{G0}" fill-opacity=".25" stroke="{G3}" stroke-width="2.5"/>'
             f'<path d="M163 87l18 18" stroke="{G3}" stroke-width="3"/></g>')
    return card(css, body)


def st_domain_intelligence():
    css = ("@keyframes sw{to{transform:rotate(360deg)}}.sw{transform-origin:200px 100px;animation:sw 5s linear infinite}"
           "@keyframes bl{0%,100%{fill-opacity:.1}22%,38%{fill-opacity:.95}}.bl{animation:bl 5s ease-in-out infinite}")
    body = (f'<circle cx="200" cy="100" r="68" fill="{G0}" fill-opacity=".12" stroke="{G2}"/>'
            f'<circle cx="200" cy="100" r="42" fill="none" stroke="{G1}" stroke-dasharray="3 6"/>'
            f'<path d="M132 100h136M200 32v136" stroke="{G1}" stroke-opacity=".5"/>')
    body += f'<g class="sw"><path d="M200 100L268 78v44z" fill="{G3}" fill-opacity=".25"/></g>'
    for i, (x, y) in enumerate(((232, 74), (176, 132), (222, 128), (168, 72))):
        body += f'<circle class="bl" style="animation-delay:-{i * 1.25:.2f}s" cx="{x}" cy="{y}" r="6" fill="{G3}"/>'
    return card(css, body)


def st_feasibility_analysis():
    css = ("@keyframes tp{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(9deg)}}"
           ".tp{transform-origin:200px 64px;animation:tp 5s ease-in-out infinite}"
           "@keyframes rs{0%,100%{fill-opacity:.2}50%{fill-opacity:.8}}.rs{animation:rs 4s ease-in-out infinite}")
    body = f'<path d="M200 44v104M168 160h64" stroke="{G3}" stroke-width="3"/>'
    body += ('<g class="tp">'
             f'<path d="M132 64h136" stroke="{G3}" stroke-width="3"/>'
             f'<path class="rs" d="M112 64h40l-20 30z" fill="{G2}" stroke="{G3}"/>'
             f'<path class="rs" style="animation-delay:-2s" d="M248 64h40l-20 30z" fill="{G2}" stroke="{G3}"/>'
             '</g>')
    body += f'<circle cx="200" cy="44" r="7" fill="{G3}"/>'
    return card(css, body)


def st_readiness_determination():
    css = ("@keyframes cl{0%,100%{fill-opacity:.1;stroke-opacity:.5}16%,30%{fill-opacity:.8;stroke-opacity:1}}"
           ".cl{animation:cl 7.5s ease-in-out infinite}"
           "@keyframes gp{0%,100%{opacity:.2}50%{opacity:1}}.gp{animation:gp 3s ease-in-out infinite}")
    body = ""
    for i, gaps in enumerate((0, 2, 3)):
        cx = 136 + i * 66
        body += (f'<path class="cl" style="animation-delay:-{i * 2.5:.1f}s" d="M{cx} 62l28 28-28 28-28-28z" '
                 f'fill="{G2}" stroke="{G3}" stroke-width="2"/>')
        for g in range(gaps):
            body += (f'<path class="gp" style="animation-delay:-{(i + g) * .5:.1f}s" d="M{cx - 14} {134 + g * 12}h28" '
                     f'stroke="{G0}" stroke-width="3"/>')
    return card(css, body)


def st_capability_assembly():
    css = ("@keyframes sn{0%{transform:translate(-26px,18px);opacity:0}34%,86%{transform:translate(0,0);opacity:1}"
           "100%{transform:translate(0,0);opacity:1}}.sn{animation:sn 5s ease-out infinite}"
           "@keyframes fr{0%,100%{stroke-opacity:.45}50%{stroke-opacity:1}}.fr{animation:fr 4s ease-in-out infinite}")
    body = f'<rect class="fr" x="118" y="46" width="146" height="110" rx="5" fill="none" stroke="{G3}" stroke-width="2" stroke-dasharray="7 5"/>'
    for i in range(4):
        x, y = 130 + (i % 2) * 70, 58 + (i // 2) * 52
        body += (f'<rect class="sn" style="animation-delay:-{i * .6:.1f}s" x="{x}" y="{y}" width="58" height="40" '
                 f'rx="4" fill="{G2}" fill-opacity=".45" stroke="{G1}"/>')
    return card(css, body)


def st_dry_run():
    css = ("@keyframes inst{0%{opacity:0;transform:scale(.6)}16%,56%{opacity:1;transform:scale(1)}"
           "82%,100%{opacity:0;transform:scale(1.3)}}"
           ".inst{transform-box:fill-box;transform-origin:center;animation:inst 5s ease-in-out infinite}"
           "@keyframes lp{to{transform:rotate(360deg)}}.lp{transform-origin:200px 100px;animation:lp 5s linear infinite}")
    body = (f'<circle cx="200" cy="100" r="58" fill="none" stroke="{G1}" stroke-dasharray="8 6"/>'
            f'<g class="lp"><circle cx="258" cy="100" r="7" fill="{G3}"/></g>'
            f'<g class="inst"><path d="M200 70l30 30-30 30-30-30z" fill="{G2}" fill-opacity=".5" stroke="{G3}" stroke-width="2"/></g>')
    return card(css, body)


def st_terms_and_acceptance():
    css = (".sig{stroke-dasharray:200;stroke-dashoffset:200;animation:sig 6s ease-out infinite}"
           "@keyframes sig{16%{stroke-dashoffset:200}68%,100%{stroke-dashoffset:0}}"
           "@keyframes ck{0%,66%{opacity:0}80%,100%{opacity:1}}.ck{animation:ck 6s ease-out infinite}")
    body = f'<rect x="114" y="48" width="150" height="104" rx="5" fill="#050505" fill-opacity=".65" stroke="{G2}"/>'
    for i in range(3):
        body += f'<path d="M130 {68 + i * 16}h{104 - i * 18}" stroke="{G1}" stroke-opacity=".6" stroke-width="3"/>'
    body += (f'<path d="M130 136h118" stroke="{G1}"/>'
             f'<path class="sig" d="M136 130c18-18 26 8 40-4s22 8 38-6" fill="none" stroke="{G3}" stroke-width="2.5"/>'
             f'<path class="ck" d="M232 120l8 9 16-19" fill="none" stroke="{G3}" stroke-width="3"/>')
    return card(css, body)


def st_delivery():
    css = ("@keyframes mv{0%{transform:translateX(0);opacity:0}12%{opacity:1}82%{opacity:1}"
           "100%{transform:translateX(104px);opacity:0}}.mv{animation:mv 4s ease-in-out infinite}"
           "@keyframes tg{0%,100%{stroke-opacity:.45}50%{stroke-opacity:1}}.tg{animation:tg 3s ease-in-out infinite}")
    body = (f'<path class="tg" d="M252 100m-34 0a34 34 0 1 0 68 0a34 34 0 1 0-68 0" fill="none" stroke="{G3}" stroke-width="2"/>'
            f'<circle cx="252" cy="100" r="16" fill="none" stroke="{G2}"/><circle cx="252" cy="100" r="5" fill="{G3}"/>')
    for i in range(2):
        body += (f'<rect class="mv" style="animation-delay:-{i * 2:.0f}s" x="116" y="86" width="30" height="28" '
                 f'rx="3" fill="{G2}" fill-opacity=".7" stroke="{G3}"/>')
    body += f'<path d="M110 134h150" stroke="{G1}" stroke-opacity=".5" stroke-dasharray="4 6"/>'
    return card(css, body)


def st_assurance():
    css = ("@keyframes sw{0%{transform:translateY(-10px);opacity:0}18%,80%{opacity:1}"
           "100%{transform:translateY(88px);opacity:0}}.sw{animation:sw 3.6s ease-in-out infinite}"
           "@keyframes tk{0%,100%{opacity:.2}50%{opacity:1}}.tk{animation:tk 3s ease-in-out infinite}")
    body = (f'<path d="M216 44l44 17v34c0 27-20 42-44 51-24-9-44-24-44-51V61z" fill="{G2}" fill-opacity=".3" '
            f'stroke="{G3}" stroke-width="2"/>'
            f'<path d="M198 100l13 14 26-30" fill="none" stroke="{G3}" stroke-width="4"/>')
    body += f'<g class="sw"><path d="M168 64h96" stroke="{G3}" stroke-width="2"/></g>'
    for i in range(3):
        body += (f'<path class="tk" style="animation-delay:-{i * .7:.1f}s" d="M112 {68 + i * 26}l7 8 13-15" '
                 f'fill="none" stroke="{G3}" stroke-width="2"/>')
    return card(css, body)


def st_outcome_review():
    css = ("@keyframes lp{to{stroke-dashoffset:-180}}.lp{stroke-dasharray:14 166;animation:lp 4s linear infinite}"
           "@keyframes bar{0%,100%{transform:scaleY(.3)}50%{transform:scaleY(1)}}"
           ".bar{transform-box:fill-box;transform-origin:bottom;animation:bar 4s ease-in-out infinite}")
    body = (f'<path d="M200 46a54 54 0 1 1-38 16" fill="none" stroke="{G1}" stroke-width="2.5"/>'
            f'<path class="lp" d="M200 46a54 54 0 1 1-38 16" fill="none" stroke="{G3}" stroke-width="3"/>'
            f'<path d="M158 50l6 20 20-6z" fill="{G3}"/>')
    for i in range(4):
        h = 18 + (i * 17) % 34
        body += (f'<rect class="bar" style="animation-delay:-{i * .5:.1f}s" x="{114 + i * 16}" y="{156 - h}" '
                 f'width="10" height="{h}" fill="{G2}" fill-opacity=".6"/>')
    return card(css, body)


def ex_quantitative():
    css = ("@keyframes dp{0%{transform:translateY(-26px);opacity:0}30%{opacity:1}100%{transform:translateY(0);opacity:.85}}"
           ".dp{animation:dp 3s ease-in infinite}"
           ".ft{stroke-dasharray:180;stroke-dashoffset:180;animation:ft 5s ease-out infinite}"
           "@keyframes ft{62%,100%{stroke-dashoffset:0}}")
    body = f'<path d="M106 158h170M106 158V48" stroke="{G1}" stroke-opacity=".6"/>'
    for i in range(7):
        h = 16 + int(84 * math.exp(-((i - 3) ** 2) / 3.2))
        body += (f'<rect class="dp" style="animation-delay:-{i * .3:.1f}s" x="{116 + i * 22}" y="{158 - h}" '
                 f'width="16" height="{h}" fill="{G2}" fill-opacity=".5" stroke="{G1}" stroke-opacity=".5"/>')
    body += (f'<path class="ft" d="M112 140C150 128 176 78 272 58" fill="none" stroke="{G3}" stroke-width="2.5"/>')
    return card(css, body)


def ex_architecture():
    css = ("@keyframes sep{0%,100%{transform:translateX(0)}50%{transform:translateX(-16px)}}"
           ".sep{animation:sep 5s ease-in-out infinite}"
           "@keyframes sep2{0%,100%{transform:translateX(0)}50%{transform:translateX(16px)}}"
           ".sep2{animation:sep2 5s ease-in-out infinite}"
           "@keyframes ln{0%,100%{stroke-opacity:.8}50%{stroke-opacity:.2}}.ln{animation:ln 5s ease-in-out infinite}")
    body = (f'<g class="sep"><rect x="110" y="62" width="70" height="76" rx="5" fill="{G2}" fill-opacity=".3" '
            f'stroke="{G3}" stroke-width="2"/></g>'
            f'<g class="sep2"><rect x="198" y="62" width="70" height="76" rx="5" fill="{G2}" fill-opacity=".3" '
            f'stroke="{G3}" stroke-width="2"/></g>'
            f'<path class="ln" d="M180 100h18" stroke="{G3}" stroke-width="3" stroke-dasharray="4 4"/>')
    return card(css, body)


def ex_data_pipeline():
    css = (FLOW + "@keyframes mg{0%,100%{fill-opacity:.15}50%{fill-opacity:.7}}.mg{animation:mg 4s ease-in-out infinite}")
    body = ""
    for i, y in enumerate((58, 100, 142)):
        body += (f'<rect x="106" y="{y - 14}" width="44" height="28" rx="3" fill="{G0}" fill-opacity=".35" stroke="{G1}"/>')
        d = f"M150 {y}C186 {y} 190 100 224 100"
        body += f'<path d="{d}" fill="none" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, delay=i * .7)
    body += (f'<rect class="mg" x="224" y="76" width="54" height="48" rx="4" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
             f'<path d="M238 100l8 9 16-18" fill="none" stroke="{G3}" stroke-width="2.5"/>')
    return card(css, body)


def md_software():
    css = (".l{transform-box:fill-box;transform-origin:left;animation:l 5s ease-out infinite}"
           "@keyframes l{0%{transform:scaleX(0)}24%,86%{transform:scaleX(1)}100%{transform:scaleX(1)}}"
           "@keyframes p{0%{transform:translateY(0);opacity:0}16%{opacity:1}100%{transform:translateY(-72px);opacity:0}}"
           ".p{animation:p 3s ease-in infinite}")
    body = (f'<rect x="104" y="44" width="110" height="80" rx="5" fill="#050505" fill-opacity=".75" stroke="{G2}"/>'
            f'<path d="M104 60H214" stroke="{G1}"/>')
    for i, w in enumerate((74, 50, 84)):
        body += (f'<rect class="l" style="animation-delay:{i * .5:.1f}s" x="114" y="{70 + i * 16}" width="{w}" '
                 f'height="7" rx="3" fill="{G3}" fill-opacity=".8"/>')
    for k in range(3):
        y = 150 - k * 26
        body += f'<path d="M226 {y}l28-10 28 10-28 10z" fill="{G0}" fill-opacity=".3" stroke="{G2}"/>'
    body += f'<rect class="p" x="250" y="146" width="7" height="7" fill="{G3}"/>'
    return card(css, body)


def md_ai():
    return cap_ai_ml()


def md_trading():
    css = ("@keyframes c{0%{opacity:0}8%,82%{opacity:1}94%,100%{opacity:0}}.c{animation:c 6s linear infinite}"
           ".q{stroke-dasharray:200;stroke-dashoffset:200;animation:q 6s linear infinite}"
           "@keyframes q{76%,100%{stroke-dashoffset:0}}")
    price, pts = 120.0, []
    for i, s in enumerate([1, -1, 1, 1, -1, 1, 1, -1]):
        o, c = price, price - s * (7 + (i * 5) % 11)
        x = 116 + i * 21
        col = G2 if s > 0 else G0
        body_i = (f'<g class="c" style="animation-delay:{i * .4:.2f}s">'
                  f'<path d="M{x} {min(o, c) - 6}V{max(o, c) + 6}" stroke="{col}"/>'
                  f'<rect x="{x - 6}" y="{min(o, c)}" width="12" height="{abs(o - c):.0f}" fill="{col}" fill-opacity=".8"/></g>')
        pts.append(f"{x} {c:.0f}")
        price = c
        if i == 0:
            body = body_i
        else:
            body += body_i
    body += f'<path class="q" d="M{" L".join(pts)}" fill="none" stroke="{G3}" stroke-width="2"/>'
    body += f'<path d="M106 164h170" stroke="{G1}" stroke-opacity=".5"/>'
    return card(css, body)


def md_enterprise():
    css = ("@keyframes t{0%,100%{fill-opacity:.14}50%{fill-opacity:.7}}.t{animation:t 4s ease-in-out infinite}"
           "@keyframes w{to{stroke-dashoffset:-13}}.w{stroke-dasharray:4 9;animation:w 1.6s linear infinite}")
    cubes = [(200 + (c - r) * 40, 66 + (c + r) * 22) for r in range(2) for c in range(2)]
    body = ""
    for (x1, y1), (x2, y2) in zip(cubes, cubes[1:]):
        body += f'<path class="w" d="M{x1} {y1 + 6}L{x2} {y2 + 6}" stroke="{G3}" fill="none"/>'
    for i, (x, y) in enumerate(sorted(cubes, key=lambda p: p[1])):
        body += (f'<path d="M{x - 22} {y}l22 12v26l-22-12z" fill="{G0}" fill-opacity=".3" stroke="{G1}" stroke-opacity=".6"/>'
                 f'<path d="M{x + 22} {y}l-22 12v26l22-12z" fill="{G0}" fill-opacity=".18" stroke="{G1}" stroke-opacity=".6"/>'
                 f'<path class="t" style="animation-delay:-{i * .7:.1f}s" d="M{x} {y - 12}l22 12-22 12-22-12z" '
                 f'fill="{G2}" stroke="{G2}"/>')
    return card(css, body)


# ---- legal clause motifs ----

def lg_seal():
    css = ("@keyframes sp{to{transform:rotate(360deg)}}.sp{transform-origin:214px 100px;animation:sp 18s linear infinite}"
           "@keyframes bo{0%,100%{fill-opacity:.3}50%{fill-opacity:.8}}.bo{animation:bo 4s ease-in-out infinite}")
    body = (f'<g class="sp"><circle cx="214" cy="100" r="52" fill="none" stroke="{G3}" stroke-width="2" stroke-dasharray="11 8"/></g>'
            f'<circle class="bo" cx="214" cy="100" r="34" fill="{G2}" stroke="{G3}"/>'
            f'<path d="M198 100l10 11 20-24" fill="none" stroke="{G3}" stroke-width="3"/>')
    return card(css, body)


def lg_empty_store():
    css = ("@keyframes ep{0%,100%{fill-opacity:.06}50%{fill-opacity:.3}}.ep{animation:ep 5s ease-in-out infinite}"
           "@keyframes no{0%,100%{stroke-opacity:.4}50%{stroke-opacity:1}}.no{animation:no 3s ease-in-out infinite}")
    body = (f'<path class="ep" d="M192 70c0-9 20-16 44-16s44 7 44 16v60c0 9-20 16-44 16s-44-7-44-16z" fill="{G2}" stroke="{G1}"/>'
            f'<ellipse class="ep" cx="236" cy="70" rx="44" ry="16" fill="{G2}" stroke="{G1}"/>'
            f'<path class="no" d="M202 134l68-68" stroke="{G3}" stroke-width="3"/>')
    return card(css, body)


def lg_envelope():
    css = ("@keyframes wv{0%{r:10px;opacity:.8}100%{r:46px;opacity:0}}.wv{animation:wv 3.4s ease-out infinite}"
           "@keyframes em{0%,100%{fill-opacity:.25}50%{fill-opacity:.75}}.em{animation:em 3.4s ease-in-out infinite}")
    body = ""
    for i in range(2):
        body += (f'<circle class="wv" style="animation-delay:-{i * 1.7:.1f}s" cx="200" cy="100" r="10" fill="none" '
                 f'stroke="{G3}" stroke-width="2"/>')
    body += (f'<rect class="em" x="162" y="74" width="76" height="52" rx="4" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
             f'<path d="M162 78l38 28 38-28" fill="none" stroke="{G3}" stroke-width="2"/>')
    return card(css, body)


def lg_request():
    css = (FLOW + "@keyframes ok{0%,100%{opacity:.25}50%{opacity:1}}.ok{animation:ok 3s ease-in-out infinite}")
    body = (f'<rect x="112" y="72" width="54" height="56" rx="4" fill="{G0}" fill-opacity=".3" stroke="{G2}"/>'
            f'<rect x="234" y="72" width="54" height="56" rx="4" fill="{G0}" fill-opacity=".3" stroke="{G2}"/>')
    for i, d in enumerate(("M166 88H234", "M234 112H166")):
        body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, "fl", i * .9)
    body += f'<path class="ok" d="M246 148l8 9 16-18" fill="none" stroke="{G3}" stroke-width="2.5"/>'
    return card(css, body)


def lg_revision():
    css = ("@keyframes rv{0%,100%{fill-opacity:.12}50%{fill-opacity:.7}}.rv{animation:rv 4s ease-in-out infinite}"
           "@keyframes ar{to{transform:rotate(360deg)}}.ar{transform-origin:200px 100px;animation:ar 9s linear infinite}")
    body = (f'<g class="ar"><path d="M200 56a44 44 0 1 1-31 13" fill="none" stroke="{G3}" stroke-width="2.5"/>'
            f'<path d="M166 58l4 16 16-5z" fill="{G3}"/></g>')
    for i in range(3):
        body += (f'<rect class="rv" style="animation-delay:-{i * .8:.1f}s" x="{168 + i * 24}" y="92" width="16" '
                 f'height="16" rx="3" fill="{G2}" stroke="{G1}"/>')
    return card(css, body)


def lg_static_site():
    css = ("@keyframes fl{0%,100%{fill-opacity:.12}50%{fill-opacity:.6}}.fl{animation:fl 4.5s ease-in-out infinite}")
    body = f'<rect x="120" y="48" width="160" height="104" rx="5" fill="#050505" fill-opacity=".7" stroke="{G3}"/>'
    body += f'<path d="M120 68H280" stroke="{G1}"/>'
    for i in range(6):
        x, y = 134 + (i % 3) * 50, 80 + (i // 3) * 36
        body += (f'<rect class="fl" style="animation-delay:-{i * .6:.1f}s" x="{x}" y="{y}" width="38" height="24" '
                 f'rx="3" fill="{G2}" stroke="{G1}" stroke-opacity=".6"/>')
    return card(css, body)


def lg_permitted():
    css = ("@keyframes pa{0%{transform:translateX(0);opacity:0}16%{opacity:1}100%{transform:translateX(74px);opacity:1}}"
           ".pa{animation:pa 3.6s linear infinite}"
           "@keyframes gt{0%,100%{stroke-opacity:.45}50%{stroke-opacity:1}}.gt{animation:gt 3s ease-in-out infinite}")
    body = (f'<path class="gt" d="M214 50V150" stroke="{G3}" stroke-width="3" stroke-dasharray="8 6"/>'
            f'<rect class="pa" x="126" y="90" width="18" height="18" rx="3" fill="{G3}"/>'
            f'<path d="M248 92l9 10 18-21" fill="none" stroke="{G3}" stroke-width="2.5"/>')
    return card(css, body)


def lg_property():
    css = ("@keyframes mk{0%,100%{fill-opacity:.2}50%{fill-opacity:.8}}.mk{animation:mk 4s ease-in-out infinite}"
           "@keyframes rg{to{transform:rotate(360deg)}}.rg{transform-origin:200px 100px;animation:rg 16s linear infinite}")
    body = (f'<g class="rg"><circle cx="200" cy="100" r="50" fill="none" stroke="{G2}" stroke-width="2" stroke-dasharray="9 7"/></g>'
            f'<circle class="mk" cx="200" cy="100" r="32" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
            f'<path d="M190 114V86h12a10 10 0 0 1 0 20h-12" fill="none" stroke="{G3}" stroke-width="3"/>')
    return card(css, body)


def lg_accuracy():
    css = ("@keyframes mg{0%,100%{transform:translate(0,0)}50%{transform:translate(58px,20px)}}"
           ".mg{animation:mg 5s ease-in-out infinite}")
    body = ""
    for i in range(4):
        body += f'<path d="M124 {62 + i * 26}h126" stroke="{G1}" stroke-opacity=".55" stroke-width="3"/>'
    body += (f'<g class="mg"><circle cx="152" cy="74" r="22" fill="{G0}" fill-opacity=".25" stroke="{G3}" stroke-width="2.5"/>'
             f'<path d="M168 90l16 16" stroke="{G3}" stroke-width="3"/></g>')
    return card(css, body)


def lg_liability():
    css = ("@keyframes tp{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}"
           ".tp{transform-origin:200px 66px;animation:tp 5s ease-in-out infinite}")
    body = (f'<path d="M200 48v100M172 156h56" stroke="{G3}" stroke-width="3"/>'
            '<g class="tp">'
            f'<path d="M144 66h112" stroke="{G3}" stroke-width="3"/>'
            f'<path d="M128 66h32l-16 26z" fill="{G2}" fill-opacity=".5" stroke="{G3}"/>'
            f'<path d="M240 66h32l-16 26z" fill="{G2}" fill-opacity=".5" stroke="{G3}"/>'
            '</g>')
    return card(css, body)


def lg_jurisdiction():
    css = ("@keyframes sp{to{transform:rotate(360deg)}}.sp{transform-origin:200px 100px;animation:sp 22s linear infinite}"
           "@keyframes pin{0%,100%{fill-opacity:.3}50%{fill-opacity:.9}}.pin{animation:pin 4s ease-in-out infinite}")
    body = (f'<circle cx="200" cy="100" r="50" fill="{G0}" fill-opacity=".15" stroke="{G3}" stroke-width="2"/>'
            f'<g class="sp"><ellipse cx="200" cy="100" rx="50" ry="20" fill="none" stroke="{G2}"/>'
            f'<ellipse cx="200" cy="100" rx="20" ry="50" fill="none" stroke="{G2}"/></g>'
            f'<path class="pin" d="M200 78l10 16-10 20-10-20z" fill="{G3}"/>')
    return card(css, body)


def lg_no_offer():
    css = ("@keyframes xs{0%,100%{stroke-opacity:.4}50%{stroke-opacity:1}}.xs{animation:xs 3s ease-in-out infinite}"
           "@keyframes doc{0%,100%{fill-opacity:.1}50%{fill-opacity:.4}}.doc{animation:doc 5s ease-in-out infinite}")
    body = (f'<rect class="doc" x="150" y="52" width="100" height="96" rx="5" fill="{G2}" stroke="{G1}"/>'
            f'<path d="M164 76h72M164 96h52M164 116h64" stroke="{G1}" stroke-opacity=".7" stroke-width="2.5"/>'
            f'<path class="xs" d="M156 150l88-104" stroke="{G3}" stroke-width="3.5"/>')
    return card(css, body)


def lg_capital_risk():
    css = ("@keyframes dn{0%{opacity:0;transform:translateY(-16px)}20%,80%{opacity:1}"
           "100%{opacity:0;transform:translateY(22px)}}.dn{animation:dn 3.4s ease-in infinite}"
           ".ln{stroke-dasharray:190;stroke-dashoffset:190;animation:ln 5s ease-out infinite}"
           "@keyframes ln{70%,100%{stroke-dashoffset:0}}")
    body = (f'<path d="M106 54h170M106 158h170" stroke="{G1}" stroke-opacity=".4"/>'
            f'<path class="ln" d="M112 68C148 90 160 140 196 128S248 70 276 142" fill="none" stroke="{G3}" stroke-width="2.5"/>')
    for i in range(3):
        body += (f'<path class="dn" style="animation-delay:-{i * 1.1:.1f}s" d="M{150 + i * 46} 112l10 16h-20z" fill="{G0}"/>')
    return card(css, body)


def lg_evidence():
    css = ("@keyframes tk{0%,100%{opacity:.18}50%{opacity:1}}.tk{animation:tk 3.4s ease-in-out infinite}"
           "@keyframes bar{0%{transform:scaleX(.15)}62%,100%{transform:scaleX(1)}}"
           ".bar{transform-box:fill-box;transform-origin:left;animation:bar 5s ease-out infinite}")
    body = ""
    for i in range(3):
        body += (f'<g class="tk" style="animation-delay:-{i * .8:.1f}s">'
                 f'<path d="M118 {70 + i * 30}l8 9 15-17" fill="none" stroke="{G3}" stroke-width="2.5"/></g>')
        body += (f'<rect class="bar" style="animation-delay:-{i * .5:.1f}s" x="152" y="{66 + i * 30}" '
                 f'width="{112 - i * 20}" height="9" rx="4" fill="{G2}" fill-opacity=".6"/>')
    body += f'<path d="M110 158h166" stroke="{G1}" stroke-opacity=".5"/>'
    return card(css, body)


def lg_regulatory():
    css = ("@keyframes col{0%,100%{fill-opacity:.15}50%{fill-opacity:.6}}.col{animation:col 4.5s ease-in-out infinite}")
    body = (f'<path d="M134 74l66-28 66 28z" fill="{G2}" fill-opacity=".4" stroke="{G3}" stroke-width="2"/>'
            f'<path d="M126 150h148" stroke="{G3}" stroke-width="3"/>')
    for i in range(4):
        body += (f'<rect class="col" style="animation-delay:-{i * .7:.1f}s" x="{144 + i * 32}" y="82" width="16" '
                 f'height="62" fill="{G2}" stroke="{G1}" stroke-opacity=".6"/>')
    return card(css, body)


def lg_external():
    css = (FLOW + "@keyframes ex{0%,100%{stroke-opacity:.4}50%{stroke-opacity:1}}.ex{animation:ex 4s ease-in-out infinite}")
    body = (f'<rect x="112" y="76" width="56" height="48" rx="4" fill="{G0}" fill-opacity=".3" stroke="{G2}"/>'
            f'<rect class="ex" x="232" y="76" width="56" height="48" rx="4" fill="none" stroke="{G3}" stroke-dasharray="6 5"/>')
    d = "M168 100H232"
    body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, delay=.4)
    body += f'<path d="M250 94h22v22m0-22l-20 20" fill="none" stroke="{G3}" stroke-width="2"/>'
    return card(css, body)



# ---- references page: hero + section and card motifs ----


def hero_references():
    """Voices across an estate converge on one standard — nodes light and send a pulse inward."""
    css = ("@keyframes nd{0%,100%{fill-opacity:.2}50%{fill-opacity:.95}}.nd{animation:nd 4s ease-in-out infinite}"
           ".sg{stroke-dasharray:10 180;animation:sg 3.4s linear infinite}@keyframes sg{to{stroke-dashoffset:-190}}"
           "@keyframes core{0%,100%{fill-opacity:.5}50%{fill-opacity:.95}}.core{animation:core 4s ease-in-out infinite}")
    cx, cy = 300, 210
    body = ""
    nodes = []
    for i in range(10):
        a = 2 * math.pi * i / 10 - math.pi / 2
        r = 150 if i % 2 == 0 else 182
        nodes.append((cx + r * math.cos(a), cy + r * 0.82 * math.sin(a)))
    for i, (x, y) in enumerate(nodes):
        d = f"M{x:.0f} {y:.0f}L{cx} {cy}"
        body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".4"/>'
        body += f'<path class="sg" style="animation-delay:-{i * .34:.2f}s" d="{d}" fill="none" stroke="{G3}" stroke-width="1.5"/>'
        body += (f'<path class="nd" style="animation-delay:-{i * .4:.1f}s" d="M{x - 20:.0f} {y - 16:.0f}h40v24h-22l-8 11v-11h-10z" '
                 f'fill="{G2}" stroke="{G1}" stroke-width="2"/>')
    body += (f'<circle class="core" cx="{cx}" cy="{cy}" r="30" fill="{G3}"/>'
             f'<path d="M{cx - 15} {cy}l11 12 21-24" fill="none" stroke="#050505" stroke-width="4"/>')
    return hero(600, 420, css, body)


def ref_voices():
    """Endorsement cards light in sequence, each ticked as it lands."""
    css = ("@keyframes cd{0%,100%{fill-opacity:.1;stroke-opacity:.5}18%,36%{fill-opacity:.6;stroke-opacity:1}}"
           ".cd{animation:cd 6s ease-in-out infinite}"
           "@keyframes mk{0%,100%{opacity:.15}50%{opacity:1}}.mk{animation:mk 3s ease-in-out infinite}")
    body = ""
    for i in range(6):
        x, y = 96 + (i % 3) * 72, 60 + (i // 3) * 70
        body += (f'<rect class="cd" style="animation-delay:-{i * .8:.1f}s" x="{x}" y="{y}" width="60" height="50" '
                 f'rx="5" fill="{G2}" stroke="{G1}"/>'
                 f'<path d="M{x + 12} {y + 16}h36M{x + 12} {y + 28}h24" stroke="{G0}" stroke-opacity=".7" stroke-width="2.5"/>'
                 f'<path class="mk" style="animation-delay:-{i * .6:.1f}s" d="M{x + 12} {y + 40}l6 6 11-13" '
                 f'fill="none" stroke="{G3}" stroke-width="2.5"/>')
    return card(css, body)


def ref_outcomes():
    """A long bar collapses to a short one — weeks to hours — as a metric climbs."""
    css = ("@keyframes shrink{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.22)}}"
           ".shrink{transform-box:fill-box;transform-origin:left;animation:shrink 5s ease-in-out infinite}"
           ".rise{stroke-dasharray:240;stroke-dashoffset:240;animation:rise 5s ease-out infinite}"
           "@keyframes rise{64%,100%{stroke-dashoffset:0}}"
           "@keyframes dot{0%,100%{fill-opacity:.3}50%{fill-opacity:1}}.dot{animation:dot 2.5s ease-in-out infinite}")
    body = (f'<rect x="96" y="54" width="200" height="22" rx="4" fill="{G0}" fill-opacity=".25" stroke="{G1}" stroke-opacity=".5"/>'
            f'<rect class="shrink" x="98" y="56" width="196" height="18" rx="3" fill="{G2}" fill-opacity=".55"/>'
            f'<text x="96" y="98" style="font-size:9px;fill:{G1}">WEEKS \u2192 HOURS</text>')
    pts = [(104, 176), (148, 160), (192, 166), (236, 138), (280, 116)]
    body += f'<path d="M96 184h200M96 184V112" stroke="{G1}" stroke-opacity=".5"/>'
    body += f'<path class="rise" d="M{" L".join(f"{x} {y}" for x, y in pts)}" fill="none" stroke="{G3}" stroke-width="2.5"/>'
    for x, y in pts:
        body += f'<circle class="dot" cx="{x}" cy="{y}" r="4" fill="{G3}"/>'
    return card(css, body)


def ref_standard():
    """A seal under a turning ring stamps the mark every reference traces back to."""
    css = ("@keyframes sp{to{transform:rotate(360deg)}}.sp{transform-origin:200px 102px;animation:sp 16s linear infinite}"
           "@keyframes se{0%,54%{fill-opacity:.25}70%,100%{fill-opacity:.85}}.se{animation:se 6s ease-out infinite}"
           "@keyframes tk{0%,100%{opacity:.18}50%{opacity:1}}.tk{animation:tk 3s ease-in-out infinite}")
    cx, cy = 200, 102
    body = (f'<g class="sp"><circle cx="{cx}" cy="{cy}" r="64" fill="none" stroke="{G3}" stroke-width="2.5" stroke-dasharray="13 10"/></g>'
            f'<circle class="se" cx="{cx}" cy="{cy}" r="48" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
            f'<circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{G3}" stroke-width="1.5" stroke-dasharray="5 6"/>'
            f'<path d="M{cx - 16} {cy}l12 13 24-28" fill="none" stroke="{G3}" stroke-width="3.5"/>')
    for i in range(3):
        body += (f'<g class="tk" style="animation-delay:-{i * .7:.1f}s">'
                 f'<path d="M300 {64 + i * 36}l7 8 14-16" fill="none" stroke="{G3}" stroke-width="2.5"/>'
                 f'<path d="M330 {66 + i * 36}h40" stroke="{G1}" stroke-opacity=".6" stroke-width="2.5"/></g>')
    return card(css, body)


def cr_speaking():
    """A podium broadcast: waves radiate and sessions tick out along a line."""
    css = ("@keyframes wv{0%{r:12px;opacity:.85}100%{r:52px;opacity:0}}.wv{animation:wv 3.4s ease-out infinite}"
           "@keyframes se{0%,100%{fill-opacity:.15}50%{fill-opacity:.7}}.se{animation:se 4s ease-in-out infinite}"
           "@keyframes sess{0%,100%{opacity:.25}50%{opacity:1}}.sess{animation:sess 3s ease-in-out infinite}")
    cx, cy = 150, 100
    body = ""
    for i in range(3):
        body += (f'<circle class="wv" style="animation-delay:-{i * 1.13:.2f}s" cx="{cx}" cy="{cy}" r="12" fill="none" '
                 f'stroke="{G3}" stroke-width="2"/>')
    body += (f'<path class="se" d="M{cx} {cy - 22}l20 22-20 22-20-22z" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
             f'<path d="M{cx - 26} {cy + 48}h52l-10 14h-32z" fill="{G0}" fill-opacity=".4" stroke="{G1}"/>')
    for i in range(3):
        body += (f'<g class="sess" style="animation-delay:-{i * .8:.1f}s">'
                 f'<circle cx="252" cy="{66 + i * 34}" r="6" fill="{G2}" stroke="{G3}"/>'
                 f'<path d="M266 {66 + i * 34}h30" stroke="{G1}" stroke-opacity=".6" stroke-width="2.5"/></g>')
    return card(css, body)

# ---- mentorship: hero + section bands ----


def hero_mentorship():
    """A rising staircase of levels; a guiding mark lights each step as the climber reaches it."""
    css = ("@keyframes st{0%,100%{fill-opacity:.12;stroke-opacity:.45}20%,40%{fill-opacity:.65;stroke-opacity:1}}"
           ".st{animation:st 7s ease-in-out infinite}"
           "@keyframes cb{0%{offset-distance:0%;opacity:0}8%{opacity:1}92%{opacity:1}100%{offset-distance:100%;opacity:0}}"
           ".cb{animation:cb 7s ease-in-out infinite}"
           "@keyframes gd{0%,100%{fill-opacity:.4}50%{fill-opacity:1}}.gd{animation:gd 3.5s ease-in-out infinite}"
           "@keyframes rg{to{transform:rotate(360deg)}}.rg{transform-origin:480px 92px;animation:rg 18s linear infinite}")
    body = ""
    path = []
    for i in range(6):
        x, y = 70 + i * 74, 340 - i * 46
        body += (f'<rect class="st" style="animation-delay:{i * 1.1:.1f}s" x="{x}" y="{y}" width="74" height="{360 - y}" '
                 f'fill="{G2}" stroke="{G1}"/>')
        path.append(f"{x + 37} {y - 12}")
    route = "M" + " L".join(path)
    body += f'<path d="{route}" fill="none" stroke="{G0}" stroke-opacity=".5" stroke-dasharray="4 6"/>'
    body += f'<circle class="cb" r="9" fill="{G3}" style="offset-path:path(\'{route}\')"/>'
    body += (f'<g class="rg"><circle cx="480" cy="92" r="46" fill="none" stroke="{G2}" stroke-width="2" stroke-dasharray="12 9"/></g>'
             f'<path class="gd" d="M480 62l9 21 22 2-17 14 5 22-19-12-19 12 5-22-17-14 22-2z" fill="{G3}" stroke="{G1}"/>')
    return hero(600, 420, css, body)


def mt_program():
    """A two-week calendar: sessions light every other week, recorded, then assessed."""
    css = ("@keyframes ss{0%,100%{fill-opacity:.1;stroke-opacity:.45}15%,35%{fill-opacity:.75;stroke-opacity:1}}"
           ".ss{animation:ss 6s ease-in-out infinite}"
           "@keyframes rc{0%,100%{opacity:.2}50%{opacity:1}}.rc{animation:rc 2s ease-in-out infinite}")
    body = ""
    for w in range(4):
        for d in range(7):
            x, y = 330 + d * 52, 60 + w * 46
            live = d == 2 and w % 2 == 0
            cls = f' class="ss" style="animation-delay:-{w * 1.5:.1f}s"' if live else ""
            body += (f'<rect{cls} x="{x}" y="{y}" width="40" height="34" rx="4" fill="{G2 if live else G0}" '
                     f'fill-opacity="{1 if live else .12}" stroke="{G1}" stroke-opacity="{1 if live else .35}"/>')
    body += (f'<circle class="rc" cx="700" cy="40" r="6" fill="{G3}"/><text x="652" y="44">REC</text>'
             f'<text x="330" y="262">2 H · EVERY OTHER WEEK</text>')
    return band(css, body)


def mt_skills():
    """Eight skills on a ring, each wired to the centre and lit in turn."""
    css = ("@keyframes nd{0%,100%{fill-opacity:.15}20%,40%{fill-opacity:.85}}.nd{animation:nd 8s ease-in-out infinite}"
           + FLOW)
    cx, cy = 540, 140
    body = (f'<circle cx="{cx}" cy="{cy}" r="26" fill="{G2}" fill-opacity=".5" stroke="{G3}" stroke-width="2"/>'
            f'<path d="M{cx - 12} {cy}l9 10 17-20" fill="none" stroke="{G3}" stroke-width="3"/>')
    for i in range(8):
        a = 2 * math.pi * i / 8 - math.pi / 2
        x, y = cx + 170 * math.cos(a), cy + 100 * math.sin(a)
        d = f"M{cx:.0f} {cy:.0f}L{x:.0f} {y:.0f}"
        body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".45"/>' + flow(d, delay=i * .37)
        body += (f'<path class="nd" style="animation-delay:{i:.0f}s" d="M{x:.0f} {y - 14:.0f}l14 14-14 14-14-14z" '
                 f'fill="{G2}" stroke="{G3}" stroke-width="2"/>')
    return band(css, body)


def mt_benefits():
    """A ladder of benefits: projects, career, certification — rungs light as the mark climbs."""
    css = ("@keyframes rn{0%,100%{stroke-opacity:.35}30%,50%{stroke-opacity:1}}.rn{animation:rn 6s ease-in-out infinite}"
           "@keyframes ck{0%,100%{opacity:.15}30%,50%{opacity:1}}.ck{animation:ck 6s ease-in-out infinite}")
    body = f'<path d="M420 250V30M560 250V30" stroke="{G1}" stroke-width="2"/>'
    for i in range(6):
        y = 230 - i * 38
        dl = f' style="animation-delay:{i * .8:.1f}s"'
        body += (f'<path class="rn"{dl} d="M420 {y}H560" stroke="{G3}" stroke-width="3"/>'
                 f'<path class="ck"{dl} d="M590 {y}l7 8 14-16" fill="none" stroke="{G3}" stroke-width="2.5"/>'
                 f'<path class="ck"{dl} d="M622 {y}h70" stroke="{G1}" stroke-opacity=".6" stroke-width="2.5"/>')
    return band(css, body)


def mt_certification():
    """The exam path: fundamentals branch into the administrator, then four expert tracks light in turn."""
    css = (FLOW + "@keyframes ex{0%,100%{fill-opacity:.12;stroke-opacity:.5}20%,40%{fill-opacity:.7;stroke-opacity:1}}"
           ".ex{animation:ex 8s ease-in-out infinite}")
    nodes = [("AZ-900", 360, 140), ("AZ-104", 480, 140)] + [(n, 640, 44 + i * 64) for i, n in
                                                             enumerate(["AZ-305", "AZ-400", "AZ-500", "AZ-700"])]
    body = ""
    for i, (_, x, y) in enumerate(nodes[1:]):
        x0, y0 = (nodes[0][1], nodes[0][2]) if i == 0 else (nodes[1][1], nodes[1][2])
        d = f"M{x0 + 44} {y0}L{x - 44} {y}"
        body += f'<path d="{d}" stroke="{G0}" stroke-opacity=".5"/>' + flow(d, delay=i * .6)
    for i, (label, x, y) in enumerate(nodes):
        body += (f'<rect class="ex" style="animation-delay:{i * 1.2:.1f}s" x="{x - 44}" y="{y - 16}" width="88" height="32" '
                 f'rx="5" fill="{G2}" stroke="{G3}"/><text x="{x}" y="{y + 4}" text-anchor="middle">{label}</text>')
    return band(css, body)


def mt_mentees():
    """Voices of past mentees: speech cards light in sequence, each ticked."""
    css = ("@keyframes cd{0%,100%{fill-opacity:.1;stroke-opacity:.5}18%,36%{fill-opacity:.6;stroke-opacity:1}}"
           ".cd{animation:cd 8s ease-in-out infinite}"
           "@keyframes mk{0%,100%{opacity:.15}50%{opacity:1}}.mk{animation:mk 4s ease-in-out infinite}")
    body = ""
    for i in range(8):
        x, y = 360 + (i % 4) * 96, 60 + (i // 4) * 96
        body += (f'<path class="cd" style="animation-delay:{i:.0f}s" d="M{x} {y}h80v52h-46l-12 14v-14h-22z" '
                 f'fill="{G2}" stroke="{G1}"/>'
                 f'<path d="M{x + 12} {y + 16}h56M{x + 12} {y + 28}h36" stroke="{G0}" stroke-opacity=".7" stroke-width="2.5"/>'
                 f'<path class="mk" style="animation-delay:-{i * .5:.1f}s" d="M{x + 56} {y + 38}l5 5 10-11" '
                 f'fill="none" stroke="{G3}" stroke-width="2.5"/>')
    return band(css, body)


def mt_apply():
    """An application lands; the evaluation seal answers it."""
    css = ("@keyframes wv{0%{r:18px;opacity:.85}100%{r:120px;opacity:0}}.wv{animation:wv 4s ease-out infinite}"
           "@keyframes sl{0%,50%{fill-opacity:.15}70%,100%{fill-opacity:.8}}.sl{animation:sl 4s ease-out infinite}")
    cx, cy = 600, 140
    body = (f'<rect x="300" y="86" width="120" height="110" rx="5" fill="{G0}" fill-opacity=".2" stroke="{G1}"/>'
            f'<path d="M318 112h84M318 132h60M318 152h72M318 172h40" stroke="{G2}" stroke-opacity=".6" stroke-width="3"/>'
            f'<path d="M428 141h120" stroke="{G0}" stroke-opacity=".5" stroke-dasharray="5 7"/>' + flow("M428 141h120"))
    for i in range(3):
        body += (f'<circle class="wv" style="animation-delay:-{i * 1.33:.2f}s" cx="{cx}" cy="{cy}" r="18" fill="none" '
                 f'stroke="{G3}" stroke-width="2"/>')
    body += (f'<circle class="sl" cx="{cx}" cy="{cy}" r="34" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
             f'<path d="M{cx - 15} {cy}l11 12 21-24" fill="none" stroke="#050505" stroke-width="4"/>')
    return band(css + FLOW, body)


# ---- blockchain: hero, home pillar, mandate card and section bands ----

def iso_cube(x, y, a, cls="", delay=0.0, lit=G3):
    """Glass block standing on (x, y): two faces, a lid and a core that takes the light."""
    b, h = a * .52, a * 1.08
    st = f' class="{cls}" style="animation-delay:{delay:.2f}s"' if cls else ""
    return (f'<g{st}><path d="M{x - a:.0f} {y - b - h:.0f}L{x:.0f} {y - h:.0f}V{y:.0f}L{x - a:.0f} {y - b:.0f}z" '
            f'fill="{G2}" fill-opacity=".08" stroke="{G2}" stroke-width="1.5"/>'
            f'<path d="M{x:.0f} {y - h:.0f}L{x + a:.0f} {y - b - h:.0f}V{y - b:.0f}L{x:.0f} {y:.0f}z" '
            f'fill="{G1}" fill-opacity=".05" stroke="{G2}" stroke-width="1.5"/>'
            f'<path d="M{x:.0f} {y - h:.0f}L{x - a:.0f} {y - b - h:.0f}L{x:.0f} {y - 2 * b - h:.0f}L{x + a:.0f} {y - b - h:.0f}z" '
            f'fill="{lit}" fill-opacity=".14" stroke="{G3}" stroke-width="1.5"/>'
            f'<path d="M{x:.0f} {y - h * .5 - b * .9:.0f}l{a * .34:.0f} {b * .5:.0f}-{a * .34:.0f} {b * .5:.0f}-{a * .34:.0f}-{b * .5:.0f}z" '
            f'fill="{G3}"/></g>')


BLK = ("@keyframes bl{0%,100%{opacity:.45}8%,30%{opacity:1}}.bl{animation:bl 6s ease-out infinite}"
       "@keyframes pk{0%{stroke-dashoffset:8}20%,100%{stroke-dashoffset:-100}}.pk{stroke-dasharray:8 100;animation:pk 6s linear infinite}")


def chain_link(x1, y1, x2, y2, delay):
    d = f"M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}"
    return (f'<path d="{d}" stroke="{G1}" stroke-opacity=".5" stroke-width="1.5"/>'
            f'<path class="pk" style="animation-delay:{delay:.2f}s" d="{d}" pathLength="100" stroke="{G3}" stroke-width="3" stroke-linecap="round"/>')


def hero_blockchain():
    """The coin on its podium, three blocks sealing in turn along the chain behind it."""
    css = (BLK + "@keyframes fl{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.6)}}"
           ".fl{transform-box:fill-box;transform-origin:center;animation:fl 9s ease-in-out infinite}"
           "@keyframes rg{to{stroke-dashoffset:-100}}.rg{stroke-dasharray:6 94;animation:rg 10s linear infinite}")
    cx = 260
    body = ""
    for k, (rx, y) in enumerate([(220, 372), (176, 346), (132, 322)]):
        body += (f'<path d="M{cx - rx} {y}v14A{rx} {rx * .25:.0f} 0 0 0 {cx + rx} {y + 14}v-14" fill="#0D0A05" stroke="{G0}"/>'
                 f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{rx * .25:.0f}" fill="#17120A" stroke="{G1}" stroke-width="1.5"/>')
    body += (f'<ellipse cx="{cx}" cy="350" rx="250" ry="70" fill="none" stroke="{G0}" stroke-opacity=".6"/>'
             f'<ellipse class="rg" cx="{cx}" cy="350" rx="250" ry="70" fill="none" stroke="{G3}" stroke-width="2" pathLength="100"/>')
    blocks = [(64, 250, 26), (130, 166, 22), (390, 166, 22), (456, 250, 26)]
    for i, ((x1, y1, a1), (x2, y2, a2)) in enumerate(zip(blocks, blocks[1:])):
        if i != 1:
            body += chain_link(x1, y1 - a1, x2, y2 - a2, i * 1.5 + 1.2)
    body += chain_link(130, 144, 390, 144, 2.7)
    for i, (x, y, a) in enumerate(blocks):
        body += iso_cube(x, y, a, "bl", i * 1.5)
    r = 92
    hexa = lambda rr, ox=0, oy=0: " ".join(
        f"{cx + ox + rr * math.cos(math.pi / 6 + k * math.pi / 3):.0f} {196 + oy + rr * math.sin(math.pi / 6 + k * math.pi / 3):.0f}"
        for k in range(6))
    body += (f'<g class="fl"><circle cx="{cx - 10}" cy="198" r="{r}" fill="#3A2A10" stroke="{G0}" stroke-width="2"/>'
             f'<circle cx="{cx}" cy="196" r="{r}" fill="{G1}" fill-opacity=".9" stroke="{G3}" stroke-width="3"/>'
             f'<circle cx="{cx}" cy="196" r="{r - 18}" fill="none" stroke="{G3}" stroke-dasharray="2 4 10 4"/>'
             f'<polygon points="{hexa(42)}" fill="#3A2A10" stroke="{G3}" stroke-width="2"/>'
             f'<polygon points="{hexa(21, 0, -21)}" fill="{G2}" fill-opacity=".45" stroke="{G3}"/>'
             f'<polygon points="{hexa(21, -18, 10)}" fill="{G1}" fill-opacity=".4" stroke="{G3}"/>'
             f'<polygon points="{hexa(21, 18, 10)}" fill="{G0}" fill-opacity=".6" stroke="{G3}"/>'
             f'<polygon points="{hexa(9)}" fill="{G3}"/></g>')
    return hero(520, 420, css, body)


def pillar_chain():
    """Blocks append left to right; each seal sends a packet down the chain."""
    css = BLK + ".hx{animation:bl 6s ease-out infinite}"
    pos = [(52, 118, 22), (120, 80, 20), (186, 118, 22), (252, 80, 20)]
    body = ""
    for i, ((x1, y1, a1), (x2, y2, a2)) in enumerate(zip(pos, pos[1:])):
        body += chain_link(x1, y1 - a1, x2, y2 - a2, i * 1.5 + 1.2)
    for i, (x, y, a) in enumerate(pos):
        body += iso_cube(x, y, a, "bl", i * 1.5)
        body += f'<text class="hx" style="animation-delay:{i * 1.5:.1f}s" x="{x}" y="{y + 22}" text-anchor="middle">#{204 + i}</text>'
    body += f'<path d="M14 182H286" stroke="{G1}" stroke-opacity=".5" stroke-dasharray="2 6"/>'
    return svg(300, 460, css, body)


def md_blockchain():
    css = BLK
    pos = [(150, 132, 20), (208, 100, 18), (266, 132, 20)]
    body = ""
    for i, ((x1, y1, a1), (x2, y2, a2)) in enumerate(zip(pos, pos[1:])):
        body += chain_link(x1, y1 - a1, x2, y2 - a2, i * 2 + 1.2)
    for i, (x, y, a) in enumerate(pos):
        body += iso_cube(x, y, a, "bl", i * 2)
    body += f'<path d="M116 164h170" stroke="{G1}" stroke-opacity=".5"/>'
    return card(css, body)


def cap_blockchain():
    """Four blocks seal in turn; a key signs the newest."""
    css = BLK + "@keyframes ks{0%,60%{opacity:.3}70%,95%{opacity:1}100%{opacity:.3}}.ks{animation:ks 6s ease-out infinite}"
    pos = [(118, 150, 16), (164, 120, 15), (210, 150, 16), (256, 120, 15)]
    body = ""
    for i, ((x1, y1, a1), (x2, y2, a2)) in enumerate(zip(pos, pos[1:])):
        body += chain_link(x1, y1 - a1, x2, y2 - a2, i * 1.5 + 1.2)
    for i, (x, y, a) in enumerate(pos):
        body += iso_cube(x, y, a, "bl", i * 1.5)
    body += (f'<g class="ks"><circle cx="256" cy="58" r="9" fill="none" stroke="{G3}" stroke-width="2"/>'
             f'<path d="M256 67v22M256 80h7M256 86h5" stroke="{G3}" stroke-width="2"/></g>'
             f'<path d="M96 176h178" stroke="{G1}" stroke-opacity=".5" stroke-dasharray="2 5"/>')
    return card(css, body)


def bc_nodes():
    """A peer ring gossips blocks; the validator at the top keeps signing."""
    css = ("@keyframes gs{0%{stroke-dashoffset:6}40%,100%{stroke-dashoffset:-100}}"
           ".gs{stroke-dasharray:6 100;animation:gs 2.8s linear infinite}"
           "@keyframes nd{0%,100%{fill-opacity:.25}50%{fill-opacity:1}}.nd{animation:nd 2.8s ease-in-out infinite}"
           "@keyframes sg{0%,100%{transform:scale(1)}50%{transform:scale(1.25)}}"
           ".sg{transform-box:fill-box;transform-origin:center;animation:sg 2s ease-in-out infinite}")
    cx, cy, r = 470, 150, 100
    pts = [(cx + r * math.cos(2 * math.pi * k / 9 - math.pi / 2), cy + r * .78 * math.sin(2 * math.pi * k / 9 - math.pi / 2))
           for k in range(9)]
    body = f'<text x="{cx}" y="28" text-anchor="middle">VALIDATOR</text>'
    for i, (x, y) in enumerate(pts):
        for j in (i + 1, i + 3):
            qx, qy = pts[j % 9]
            d = f"M{x:.0f} {y:.0f}L{qx:.0f} {qy:.0f}"
            body += (f'<path d="{d}" stroke="{G0}" stroke-opacity=".55"/>'
                     f'<path class="gs" style="animation-delay:-{(i * .31 + j * .17) % 2.8:.2f}s" d="{d}" pathLength="100" '
                     f'stroke="{G3}" stroke-width="2"/>')
    for i, (x, y) in enumerate(pts):
        if i == 0:
            body += (f'<path class="sg" d="M{x:.0f} {y - 14:.0f}l14 14-14 14-14-14z" fill="{G3}" stroke="{G3}"/>')
        else:
            body += (f'<circle class="nd" style="animation-delay:-{i * .3:.1f}s" cx="{x:.0f}" cy="{y:.0f}" r="7" '
                     f'fill="{G2}" stroke="{G3}"/>')
    body += (f'<text x="{cx}" y="{cy + 4}" text-anchor="middle" style="fill:{G2}">PEERS 64</text>'
             f'<text x="{cx}" y="{cy + 22}" text-anchor="middle" style="fill:{G0}">SYNCED</text>'
             f'<path d="M640 70v160M600 70h80M600 230h80" stroke="{G1}" stroke-opacity=".5"/>')
    for k in range(5):
        body += (f'<rect class="nd" style="animation-delay:-{k * .5:.1f}s" x="612" y="{84 + k * 28}" width="56" height="18" rx="2" '
                 f'fill="{G0}" stroke="{G1}"/>')
    body += '<text x="640" y="256" text-anchor="middle">RPC</text>'
    return band(css, body)


def bc_contracts():
    """Source types itself, compiles into a block, and deploys to three runtimes."""
    css = (".ln{transform-box:fill-box;transform-origin:left;animation:ln 7s ease-out infinite}"
           "@keyframes ln{0%{transform:scaleX(0)}25%,90%{transform:scaleX(1)}100%{transform:scaleX(1);opacity:0}}"
           "@keyframes dp{0%,35%{stroke-dashoffset:100}70%,100%{stroke-dashoffset:0}}.dp{stroke-dasharray:100;animation:dp 7s ease-in-out infinite}"
           "@keyframes rt{0%,62%{fill-opacity:.1}75%,95%{fill-opacity:.85}100%{fill-opacity:.1}}.rt{animation:rt 7s ease-out infinite}"
           + BLK.replace("6s", "7s"))
    body = (f'<rect x="250" y="46" width="170" height="190" rx="6" fill="#050505" fill-opacity=".75" stroke="{G2}"/>'
            f'<path d="M250 68H420" stroke="{G1}"/><text x="262" y="62" style="font-size:9px">VAULT.SOL</text>')
    for i, w in enumerate((120, 84, 134, 60, 110, 92, 70, 124)):
        body += (f'<rect class="ln" style="animation-delay:{i * .22:.2f}s" x="{262 + (12 if i % 3 else 0)}" y="{80 + i * 18}" '
                 f'width="{w}" height="7" rx="3" fill="{G3 if i % 2 else G1}" fill-opacity=".8"/>')
    body += iso_cube(492, 168, 28, "bl", 1.6)
    for i, (y, lab) in enumerate([(70, "EVM"), (140, "SVM"), (210, "MOVE")]):
        body += (f'<path class="dp" pathLength="100" d="M520 136C560 136 570 {y} 616 {y}" fill="none" stroke="{G3}" stroke-width="2"/>'
                 f'<rect class="rt" x="620" y="{y - 14}" width="96" height="28" rx="4" fill="{G2}" stroke="{G3}"/>'
                 f'<text x="668" y="{y + 4}" text-anchor="middle" style="fill:{G3}">{lab}</text>')
    return band(css, body)


def bc_payments():
    """An invoice is paid in stablecoins; confirmations fill and the ledger reconciles."""
    css = ("@keyframes cn{0%{offset-distance:0%;opacity:0}8%{opacity:1}70%{offset-distance:100%;opacity:1}80%,100%{offset-distance:100%;opacity:0}}"
           ".cn{offset-path:path('M300 150C380 70 500 70 590 150');animation:cn 5s ease-in-out infinite}"
           "@keyframes cf{0%,55%{fill-opacity:.1}65%,95%{fill-opacity:1}100%{fill-opacity:.1}}.cf{animation:cf 5s linear infinite}"
           "@keyframes ok{0%,80%{stroke-dashoffset:40}92%,100%{stroke-dashoffset:0}}.ok{stroke-dasharray:40;animation:ok 5s ease-out infinite}"
           "@keyframes rc{to{transform:rotate(360deg)}}.rc{transform-origin:300px 150px;animation:rc 12s linear infinite}")
    body = (f'<rect x="240" y="96" width="120" height="110" rx="5" fill="#050505" fill-opacity=".7" stroke="{G2}"/>'
            f'<text x="300" y="120" text-anchor="middle">INVOICE</text>'
            f'<path d="M258 140h84M258 158h60M258 176h72" stroke="{G1}" stroke-opacity=".7" stroke-width="3"/>'
            f'<g class="rc"><circle cx="300" cy="150" r="78" fill="none" stroke="{G0}" stroke-dasharray="3 9"/></g>'
            f'<path d="M300 150C380 70 500 70 590 150" fill="none" stroke="{G1}" stroke-opacity=".4" stroke-dasharray="4 6"/>')
    for k in range(3):
        body += (f'<g class="cn" style="animation-delay:-{k * 1.66:.2f}s"><circle r="13" fill="{G2}" stroke="{G3}" stroke-width="2"/>'
                 f'<text y="4" text-anchor="middle" style="font-size:9px;fill:#050505">$</text></g>')
    body += (f'<rect x="560" y="110" width="150" height="80" rx="5" fill="#050505" fill-opacity=".7" stroke="{G2}"/>'
             f'<text x="635" y="134" text-anchor="middle">SETTLED</text>'
             f'<path class="ok" d="M612 160l14 14 28-30" fill="none" stroke="{G3}" stroke-width="4"/>')
    for k in range(6):
        body += (f'<path class="cf" style="animation-delay:{k * .18:.2f}s" d="M{580 + k * 22} 214l6 7-6 7-6-7z" fill="{G3}" stroke="{G2}"/>')
    body += '<text x="635" y="252" text-anchor="middle">CONFIRMATIONS</text>'
    return band(css, body)


def bc_standards():
    """Standard plates light in turn, like a registry being read."""
    css = ("@keyframes sd{0%,100%{fill-opacity:.06;stroke-opacity:.45}10%,26%{fill-opacity:.28;stroke-opacity:1}}"
           ".sd{animation:sd 8s ease-in-out infinite}")
    tags = ["ERC-20", "ERC-721", "ERC-1155", "ERC-4626", "EIP-712", "ERC-4337", "ERC-3643", "EIP-1559",
            "SPL", "BIP-32", "BIP-174", "W3C DID"]
    body = ""
    for i, t in enumerate(tags):
        r, c = divmod(i, 3)
        x, y = 330 + c * 132, 44 + r * 54
        body += (f'<rect class="sd" style="animation-delay:{(i * 5 % 12) * .66:.2f}s" x="{x}" y="{y}" width="118" height="38" rx="4" fill-opacity=".06" '
                 f'fill="{G2}" stroke="{G3}"/><text x="{x + 59}" y="{y + 24}" text-anchor="middle" style="fill:{G3}">{t}</text>')
    return band(css, body)


def bc_security():
    """Fuzz inputs rain on the contract; the invariant line holds under the shield."""
    css = ("@keyframes fz{0%{transform:translateY(-30px);opacity:0}15%{opacity:1}100%{transform:translateY(96px);opacity:0}}"
           ".fz{animation:fz 2.4s linear infinite}"
           "@keyframes sh{0%,100%{fill-opacity:.12}50%{fill-opacity:.45}}.sh{animation:sh 4s ease-in-out infinite}"
           "@keyframes sc{0%{transform:translateY(0)}100%{transform:translateY(170px)}}.sc{animation:sc 3.2s ease-in-out infinite alternate}")
    rnd = random.Random(9)
    body = ""
    for k in range(18):
        body += (f'<rect class="fz" style="animation-delay:-{rnd.uniform(0, 2.4):.2f}s" x="{rnd.randint(250, 470)}" '
                 f'y="{rnd.randint(30, 60)}" width="5" height="5" fill="{G2}"/>')
    body += (f'<rect x="240" y="150" width="240" height="90" rx="6" fill="#050505" fill-opacity=".75" stroke="{G2}"/>'
             f'<text x="360" y="176" text-anchor="middle">CONTRACT</text>'
             f'<path d="M260 212C300 196 330 224 360 208S420 196 460 212" fill="none" stroke="{G3}" stroke-width="2"/>'
             f'<text x="360" y="232" text-anchor="middle" style="fill:{G0};font-size:9px">INVARIANT HOLDS</text>')
    body += (f'<path class="sh" d="M620 40l70 24v58c0 52-34 86-70 102-36-16-70-50-70-102V64z" fill="{G2}" stroke="{G3}" stroke-width="2.5"/>'
             f'<path d="M592 128l20 20 38-42" fill="none" stroke="{G3}" stroke-width="5"/>'
             f'<clipPath id="bcsc"><path d="M620 40l70 24v58c0 52-34 86-70 102-36-16-70-50-70-102V64z"/></clipPath>'
             f'<g clip-path="url(#bcsc)"><rect class="sc" x="540" y="40" width="160" height="4" fill="{G3}" fill-opacity=".7"/></g>')
    return band(css, body)


def bc_crypto():
    """A certificate chain verifies root to leaf; a signature seals and a proof circuit resolves."""
    css = ("@keyframes vf{0%,8%{stroke-dashoffset:100}30%,100%{stroke-dashoffset:0}}.vf{stroke-dasharray:100;animation:vf 6s ease-out infinite}"
           "@keyframes ck{0%,30%{fill-opacity:.08;stroke-opacity:.4}40%,92%{fill-opacity:.16;stroke-opacity:1}100%{fill-opacity:.08}}"
           ".ck{animation:ck 6s ease-out infinite}"
           "@keyframes sl{0%,55%{transform:scale(0);opacity:0}65%{transform:scale(1.2);opacity:1}72%,95%{transform:scale(1);opacity:1}100%{opacity:0}}"
           ".sl{transform-box:fill-box;transform-origin:center;animation:sl 6s ease-out infinite}"
           "@keyframes zk{0%,100%{fill-opacity:.15}50%{fill-opacity:1}}.zk{animation:zk 1.6s ease-in-out infinite}")
    body = ""
    certs = [(260, 40, "ROOT CA"), (260, 116, "INTERMEDIATE"), (260, 192, "LEAF · mTLS")]
    for i, (x, y, lab) in enumerate(certs):
        body += (f'<rect class="ck" style="animation-delay:{i * .5:.1f}s" x="{x}" y="{y}" width="170" height="52" rx="4" fill-opacity=".08" '
                 f'fill="{G2}" stroke="{G3}"/><text x="{x + 14}" y="{y + 22}" style="fill:{G3}">{lab}</text>'
                 f'<path d="M{x + 14} {y + 34}h{90 - i * 14}" stroke="{G1}" stroke-width="3" stroke-opacity=".7"/>')
        if i:
            body += (f'<path class="vf" style="animation-delay:{i * .5:.1f}s" pathLength="100" d="M{x + 30} {y - 24}v24" '
                     f'stroke="{G3}" stroke-width="2.5"/>')
    body += (f'<g class="sl"><circle cx="470" cy="218" r="20" fill="{G1}" stroke="{G3}" stroke-width="2"/>'
             f'<path d="M462 218l6 6 12-13" fill="none" stroke="#050505" stroke-width="3"/></g>'
             f'<rect x="600" y="104" width="44" height="36" rx="4" fill="none" stroke="{G3}" stroke-width="2.5"/>'
             f'<path d="M608 104v-12a14 14 0 0 1 28 0v12" fill="none" stroke="{G3}" stroke-width="2.5"/>'
             f'<circle cx="622" cy="122" r="4" fill="{G3}"/><text x="622" y="164" text-anchor="middle">HSM</text>')
    for r in range(3):
        for c in range(4):
            x, y = 560 + c * 34, 196 + r * 20
            body += (f'<rect class="zk" style="animation-delay:-{(r * 4 + c) * .13:.2f}s" x="{x}" y="{y}" width="24" height="12" '
                     f'rx="2" fill="{G2}"/>')
    body += '<text x="616" y="270" text-anchor="middle">ZK PROOF</text>'
    return band(css, body)


def bc_interop():
    """Two chains run in parallel; a message crosses the bridge and an oracle feeds both."""
    css = (BLK + "@keyframes br{0%,20%{stroke-dashoffset:10}70%,100%{stroke-dashoffset:-100}}"
           ".br{stroke-dasharray:10 100;animation:br 4s ease-in-out infinite}"
           "@keyframes or{0%,100%{r:8px;fill-opacity:.5}50%{r:12px;fill-opacity:1}}.or{animation:or 3s ease-in-out infinite}"
           "@keyframes ry{0%{stroke-dashoffset:0}100%{stroke-dashoffset:-20}}.ry{stroke-dasharray:4 6;animation:ry 1.2s linear infinite}")
    body = ""
    for row, y in enumerate((96, 236)):
        xs = [250 + k * 70 for k in range(6)]
        for i, (a, b) in enumerate(zip(xs, xs[1:])):
            body += chain_link(a + 18, y - 22, b - 18, y - 22, i + row * .7)
        for i, x in enumerate(xs):
            body += iso_cube(x, y, 18, "bl", i + row * .7)
    body += (f'<path d="M460 76C470 150 470 150 460 214" fill="none" stroke="{G1}" stroke-opacity=".5" stroke-width="2"/>'
             f'<path class="br" pathLength="100" d="M460 76C470 150 470 150 460 214" fill="none" stroke="{G3}" stroke-width="4" stroke-linecap="round"/>'
             f'<text x="490" y="154">BRIDGE</text>'
             f'<circle class="or" cx="700" cy="150" r="10" fill="{G3}"/>'
             f'<circle cx="700" cy="150" r="24" fill="none" stroke="{G2}" stroke-dasharray="3 5"/>'
             f'<path class="ry" d="M676 140L620 84M676 160L620 214" stroke="{G2}" stroke-width="1.5"/>'
             f'<text x="700" y="196" text-anchor="middle">ORACLE</text>')
    return band(css, body)


def bc_tokenisation():
    """An asset is fractioned into tokens that pass an allowlist gate."""
    css = ("@keyframes tk{0%{transform:translateX(0);opacity:0}10%{opacity:1}80%{opacity:1}100%{transform:translateX(250px);opacity:0}}"
           ".tk{animation:tk 4.5s linear infinite}"
           "@keyframes gt{0%,100%{stroke-opacity:.4}50%{stroke-opacity:1}}.gt{animation:gt 1.5s ease-in-out infinite}")
    body = ""
    for r in range(3):
        for c in range(3):
            x, y = 330 + (c - r) * 30, 70 + (c + r) * 17
            body += (f'<path d="M{x - 26} {y}l26 15v40l-26-15z" fill="{G0}" fill-opacity=".35" stroke="{G1}" stroke-opacity=".7"/>'
                     f'<path d="M{x + 26} {y}l-26 15v40l26-15z" fill="{G0}" fill-opacity=".2" stroke="{G1}" stroke-opacity=".7"/>'
                     f'<path d="M{x} {y - 15}l26 15-26 15-26-15z" fill="{G2}" fill-opacity=".2" stroke="{G2}"/>')
    body += '<text x="330" y="236" text-anchor="middle">ASSET</text>'
    for k in range(5):
        body += (f'<g class="tk" style="animation-delay:-{k * .9:.1f}s"><circle cx="420" cy="{110 + (k % 3) * 30}" r="10" '
                 f'fill="{G2}" stroke="{G3}" stroke-width="2"/></g>')
    body += (f'<path class="gt" d="M560 70V230M590 70V230" stroke="{G3}" stroke-width="3"/>'
             f'<text x="575" y="58" text-anchor="middle">ALLOWLIST</text>'
             f'<text x="690" y="154" text-anchor="middle">HOLDERS</text>')
    return band(css, body)


PAGES = {
    "stage": {"1-mandate-brief": st_mandate_brief, "2-precedent-research": st_precedent_research,
              "3-domain-intelligence": st_domain_intelligence, "4-feasibility-analysis": st_feasibility_analysis,
              "5-readiness-determination": st_readiness_determination, "6-capability-assembly": st_capability_assembly,
              "7-dry-run": st_dry_run, "8-terms-and-acceptance": st_terms_and_acceptance,
              "9-delivery": st_delivery, "10-assurance": st_assurance, "11-outcome-review": st_outcome_review},
    "ex": {"quantitative": ex_quantitative, "architecture": ex_architecture, "data-pipeline": ex_data_pipeline},
    "md": {"software": md_software, "ai": md_ai, "trading": md_trading, "enterprise": md_enterprise,
           "blockchain": md_blockchain},
    "lg": {"controller": lg_seal, "data-collected": lg_empty_store, "correspondence": lg_envelope,
           "requests": lg_request, "changes": lg_revision, "status": lg_static_site,
           "permitted-use": lg_permitted, "intellectual-property": lg_property, "accuracy": lg_accuracy,
           "liability": lg_liability, "governing-law": lg_jurisdiction, "changes-terms": lg_revision,
           "no-offer": lg_no_offer, "capital-at-risk": lg_capital_risk, "evidence": lg_evidence,
           "regulatory-status": lg_regulatory, "external-material": lg_external},
    "cap": {"lang-systems": cap_lang_systems, "lang-services": cap_lang_services,
            "lang-scripting": cap_lang_scripting, "platform-desktop": cap_platform_desktop,
            "platform-mobile": cap_platform_mobile, "platform-embedded": cap_platform_embedded,
            "data-movement": cap_data_movement, "data-storage": cap_data_storage, "ai-ml": cap_ai_ml, "blockchain": cap_blockchain,
            "infra-cloud": cap_infra_cloud, "infra-delivery": cap_infra_delivery,
            "verify-test": cap_verify_test, "assure-security": cap_assure_security},
    "ui": {"btn-method": btn_method, "btn-capabilities": btn_capabilities, "btn-contact": btn_contact},
    "hero": {"home": hero_home, "software": hero_software, "ai": hero_ai, "trading": hero_trading,
             "enterprise": hero_enterprise, "credentials": hero_credentials, "projects": hero_projects,
             "about": hero_about, "capabilities": hero_capabilities, "engagement": hero_engagement,
             "method": hero_method, "legal": hero_legal, "references": hero_references,
             "blockchain": hero_blockchain, "mentorship": hero_mentorship},
    "mentorship": {"program": mt_program, "skills": mt_skills, "benefits": mt_benefits,
                   "certification": mt_certification, "mentees": mt_mentees, "apply": mt_apply},
    "home": {"pillar-sw": pillar_sw, "pillar-ai": pillar_ai, "pillar-quant": pillar_quant,
             "pillar-ent": pillar_ent, "pillar-chain": pillar_chain, "method": method_line},
    "software": {"systems": sec_systems, "services": sec_services, "scripting": sec_scripting,
                 "platforms": sec_platforms, "embedded": sec_embedded, "data": sec_data,
                 "storage": sec_storage, "verification": sec_verification, "stack": sec_stack},
    "about": {"opensource": ab_opensource, "ecosystem": ab_ecosystem, "rust-library": ab_rust_library},
    "ai": {"mlops": ai_mlops, "quant": ai_quant, "generative": ai_generative,
           "infrastructure": ai_infrastructure, "our-projects": lambda: tiles_band(6),
           "opencentral": ai_opencentral,
           "stack": lambda: stack_band(("DATA", "FEATURES", "TRAINING", "SERVING", "PRODUCT"))},
    "trading": {"research": tr_research, "execution": tr_execution, "measurement": tr_measurement,
                "risk": tr_risk, "data": tr_data,
                "stack": lambda: stack_band(("FEED", "BOOK", "SIGNAL", "OMS", "RISK"))},
    "capabilities": {"offer": cp_offer, "scope": cp_scope, "domains": cp_domains,
                     "qualification": cp_qualification, "assurance-link": cp_assurance,
                     "method-link": cp_method},
    "credentials": {"authority": cr_authority, "badges": cr_badges, "transcript": cr_transcript,
                     "speaking": cr_speaking},
    "ref": {"references": ref_voices, "outcomes": ref_outcomes, "standard": ref_standard},
    "engagement": {"model": en_model, "process": en_process, "contact": en_contact},
    "enterprise": {"practice": ea_practice, "estate": ea_estate, "cloud": ea_cloud,
                   "security": ea_security, "governance": ea_governance,
                   "capabilities-link": lambda: stack_band(("NETWORK", "COMPUTE", "PLATFORM", "DATA", "BUSINESS"))},
    "blockchain": {"nodes": bc_nodes, "contracts": bc_contracts, "payments": bc_payments,
                   "standards": bc_standards, "security": bc_security, "crypto": bc_crypto, "interop": bc_interop,
                   "tokenisation": bc_tokenisation,
                   "stack": lambda: stack_band(("NODE", "RPC", "CONTRACT", "INDEXER", "PRODUCT"))},
    "method": {"stages": me_stages, "readiness": me_readiness, "dry-run": me_dry_run,
               "refusals": me_refusals, "assurance": me_assurance,
               "engagement-link": me_engagement, "appendix": me_appendix},
    "projects": {"ai-ml-projects": lambda: tiles_band(6)},
}

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]) / "media/derived/anim/sec"
    out.mkdir(parents=True, exist_ok=True)
    for page in sys.argv[2:] or list(PAGES):
        for name, fn in PAGES[page].items():
            p = out / f"{page}-{name}.svg"
            p.write_text(fn())
            print(p.name, p.stat().st_size)
