import math, random
from common import W, H, G0, G1, G2, G3, n, rot, proj, poly, morph, still, wrap
from pipeline import iso, slab, pts

ZONES = [((-260, -260), "COMPUTE"), ((260, -260), "DATA"), ((260, 260), "NETWORK"), ((-260, 260), "IDENTITY")]


def build(animate=True):
    O = dict(ox=640, oy=360)
    I = lambda x, y, z=0: iso(x, y, z, **O)
    body = ""
    g = []
    for k in range(-12, 13):
        a, b = I(k * 50, -600), I(k * 50, 600)
        c, d = I(-600, k * 50), I(600, k * 50)
        g.append(f"M{n(a[0])} {n(a[1])}L{n(b[0])} {n(b[1])}M{n(c[0])} {n(c[1])}L{n(d[0])} {n(d[1])}")
    body += f'<path d="{"".join(g)}" stroke="{G0}" stroke-opacity=".14"/>'
    rnd = random.Random(3)
    blocks = []
    for (zx, zy), name in ZONES:
        b = [I(zx - 150, zy - 150), I(zx + 150, zy - 150), I(zx + 150, zy + 150), I(zx - 150, zy + 150)]
        body += f'<polygon points="{pts(b)}" fill="{G1}" fill-opacity=".04" stroke="{G1}" stroke-opacity=".6" stroke-dasharray="6 6"/>'
        lx, ly = I(zx - 150, zy + 150)
        body += f'<text x="{n(lx)}" y="{n(ly + 30)}" fill="{G1}" font-family="ui-monospace,Menlo,monospace" font-size="20" letter-spacing="3" text-anchor="middle">{name}</text>'
        for i in (-1, 1):
            for j in (-1, 1):
                blocks.append((zx + i * 62, zy + j * 62, rnd.choice([30, 50, 70, 95, 120])))
    blocks.sort(key=lambda b: b[0] + b[1])
    for bx, by, h in blocks:
        t, l, r = slab(bx, by, 34, h)
        f = lambda ps: [(a - 640 + O["ox"], b - 430 + O["oy"]) for a, b in ps]
        dl = math.hypot(bx, by) / 400
        body += (f'<polygon points="{pts(f(l))}" fill="#120E07" stroke="{G0}"/><polygon points="{pts(f(r))}" fill="#0C0905" stroke="{G0}"/>'
                 f'<polygon points="{pts(f(t))}" fill="#221A0C" stroke="{G2}"/>'
                 f'<polygon class="lt" style="animation-delay:{dl * 1.6:.2f}s" points="{pts(f(t))}" fill="{G3}" fill-opacity=".6"/>')
    hub = I(0, 0, 0)
    for (zx, zy), _ in ZONES:
        e = I(zx * .55, zy * .55, 0)
        mx, my = (hub[0] + e[0]) / 2, (hub[1] + e[1]) / 2 - 90
        d = f"M{n(hub[0])} {n(hub[1] - 120)}Q{n(mx)} {n(my)} {n(e[0])} {n(e[1])}"
        body += f'<path d="{d}" fill="none" stroke="{G1}" stroke-opacity=".45"/>'
        body += f'<path class="fl" d="{d}" fill="none" stroke="{G3}" stroke-width="2.5" stroke-linecap="round"/>'
    t, l, r = slab(0, 0, 26, 120)
    f = lambda ps: [(a - 640 + O["ox"], b - 430 + O["oy"]) for a, b in ps]
    body += (f'<polygon points="{pts(f(l))}" fill="#1A140A" stroke="{G1}"/><polygon points="{pts(f(r))}" fill="#120E07" stroke="{G1}"/>'
             f'<polygon points="{pts(f(t))}" fill="{G2}" fill-opacity=".5" stroke="{G3}"/>')
    ring = [(70 * math.cos(2 * math.pi * k / 40), 0, 70 * math.sin(2 * math.pi * k / 40)) for k in range(40)]
    frs = [[], []]
    for q in range(30):
        a = 2 * math.pi * q / 30
        for i, tilt in enumerate((0.5, -0.9)):
            frs[i].append(poly([proj(rot(p, tilt, a * (1 if i else -1), 0.3 * a), cx=hub[0], cy=hub[1] - 150) for p in ring], True))
    mk = morph if animate else still
    defs = mk("o0", frs[0], 10) + mk("o1", frs[1], 14)
    defs += ('<linearGradient id="swg" x1="0" x2="1"><stop offset="0" stop-color="#E8C77A" stop-opacity="0"/>'
             '<stop offset=".5" stop-color="#E8C77A" stop-opacity=".09"/><stop offset="1" stop-color="#E8C77A" stop-opacity="0"/></linearGradient>')
    for i in range(2):
        body += f'<use href="#o{i}" xlink:href="#o{i}" fill="none" stroke="{G3}" stroke-width="1.6"/>'
    body += f'<circle class="pu" cx="{n(hub[0])}" cy="{n(hub[1] - 150)}" r="9" fill="#FFF8E1"/>'
    body = '<g transform="translate(640 380) scale(.66) translate(-640 -360)">' + body + '</g>' + f'<rect class="sw" x="-400" y="0" width="300" height="{H}" fill="url(#swg)"/>'
    style = (".lt{opacity:0;animation:lt 4.8s ease-out infinite}@keyframes lt{0%{opacity:0}8%{opacity:1}40%,100%{opacity:0}}"
             ".fl{stroke-dasharray:3 30;animation:fl 1.8s linear infinite}@keyframes fl{to{stroke-dashoffset:-33}}"
             ".sw{animation:sw 9s linear infinite}@keyframes sw{to{transform:translateX(1800px)}}"
             ".pu{transform-box:fill-box;transform-origin:center;animation:pu 2.4s ease-in-out infinite}@keyframes pu{50%{transform:scale(1.6);opacity:.5}}"
             ) if animate else ".lt,.sw{opacity:0}.fl{stroke-dasharray:3 30}"
    return wrap("Estate blueprint",
                "An isometric estate of four zones, compute, data, network and identity, linked to a central hub; a pulse of light travels outward across the blocks.",
                "ea", defs, body, style)
