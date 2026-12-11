import math
from common import W, H, G0, G1, G2, G3, n, rot, proj, morph, still, wrap, floor

FR, DUR = 36, 30


def sphere(k, r):
    pts = []
    ga = math.pi * (3 - math.sqrt(5))
    for i in range(k):
        y = 1 - 2 * (i + 0.5) / k
        rr = math.sqrt(1 - y * y)
        pts.append((r * rr * math.cos(ga * i), r * y, r * rr * math.sin(ga * i)))
    return pts


def edges(pts, m):
    es = set()
    for i, p in enumerate(pts):
        d = sorted(range(len(pts)), key=lambda j: sum((a - b) ** 2 for a, b in zip(p, pts[j])))
        for j in d[1:m + 1]:
            es.add((min(i, j), max(i, j)))
    return sorted(es)


def build(animate=True):
    outer = sphere(58, 225)
    oe = edges(outer, 3)
    inner = sphere(14, 82)
    ie = edges(inner, 3)
    spokes = [(i, min(range(58), key=lambda j: sum((a - b * 2.7) ** 2 for a, b in zip(outer[j], inner[i])))) for i in range(14)]
    fe, fn, fi = [], [], []
    for t in range(FR):
        a = 2 * math.pi * t / FR
        po = [proj(rot(p, 0.42, a, 0.18), cy=340) for p in outer]
        pi = [proj(rot(p, -0.3, -2 * a, 0.0), cy=340) for p in inner]
        fe.append("".join(f"M{n(po[i][0])} {n(po[i][1])}L{n(po[j][0])} {n(po[j][1])}" for i, j in oe))
        fn.append("".join(f"M{n(x)} {n(y)}h0" for x, y in po))
        fi.append("".join(f"M{n(pi[i][0])} {n(pi[i][1])}L{n(pi[j][0])} {n(pi[j][1])}" for i, j in ie)
                  + "".join(f"M{n(pi[i][0])} {n(pi[i][1])}L{n(po[j][0])} {n(po[j][1])}" for i, j in spokes))
    mk = morph if animate else still
    defs = mk("ne", fe, DUR) + mk("nn", fn, DUR) + mk("ni", fi, DUR / 2)
    defs += ('<radialGradient id="core"><stop offset="0" stop-color="#FFF8E1" stop-opacity=".9"/>'
             f'<stop offset=".35" stop-color="{G2}" stop-opacity=".45"/><stop offset="1" stop-color="{G1}" stop-opacity="0"/></radialGradient>')
    body = floor(cy=620, op=".12")
    body += '<circle class="cp" cx="640" cy="340" r="150" fill="url(#core)"/>'
    lanes = []
    for k in range(7):
        y = 220 + k * 40
        lanes.append(f"M0 {y}C200 {y} 300 {340 + (y - 340) * .4} 470 {340 + (y - 340) * .3}")
        lanes.append(f"M{W} {y}C{W - 200} {y} {W - 300} {340 + (y - 340) * .4} {W - 470} {340 + (y - 340) * .3}")
    ld = "".join(lanes)
    body += f'<path d="{ld}" fill="none" stroke="{G0}" stroke-opacity=".3"/>'
    body += f'<path class="fl" d="{ld}" fill="none" stroke="{G2}" stroke-width="2" stroke-linecap="round"/>'
    body += f'<use href="#ne" xlink:href="#ne" stroke="{G1}" stroke-opacity=".45" stroke-width="1.2"/>'
    body += f'<use class="sp" href="#ne" xlink:href="#ne" stroke="#FFF8E1" stroke-width="2" stroke-linecap="round"/>'
    body += f'<use href="#ni" xlink:href="#ni" stroke="{G2}" stroke-opacity=".55" stroke-width="1"/>'
    body += f'<use href="#nn" xlink:href="#nn" stroke="{G2}" stroke-opacity=".25" stroke-width="16" stroke-linecap="round"/>'
    body += f'<use href="#nn" xlink:href="#nn" stroke="{G3}" stroke-width="6" stroke-linecap="round"/>'
    for r, op in ((262, ".35"), (300, ".18")):
        body += (f'<g class="orb" style="animation-duration:{r // 6}s"><ellipse cx="640" cy="340" rx="{r}" ry="{r * .3:.0f}" '
                 f'fill="none" stroke="{G1}" stroke-opacity="{op}" stroke-dasharray="1 7" stroke-linecap="round"/></g>')
    style = (".sp{stroke-dasharray:5 140;animation:sp 4s linear infinite}@keyframes sp{to{stroke-dashoffset:-145}}"
             ".fl{stroke-dasharray:3 46;animation:fl 2.4s linear infinite}@keyframes fl{to{stroke-dashoffset:-49}}"
             ".cp{transform-origin:640px 340px;animation:cp 4s ease-in-out infinite}@keyframes cp{50%{transform:scale(1.18);opacity:.7}}"
             ".orb{transform-origin:640px 340px;animation:orb linear infinite}@keyframes orb{to{transform:rotate(360deg)}}"
             ) if animate else ".sp{stroke-dasharray:5 140}.fl{stroke-dasharray:3 46}"
    return wrap("Neural sphere",
                "A network of nodes forms a sphere that turns in three dimensions; signals travel along its links and data streams flow in and out.",
                "nu", defs, body, style)
