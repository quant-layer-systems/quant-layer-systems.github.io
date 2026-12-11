import math
from common import W, H, G0, G1, G2, G3, n, rot, proj, morph, still, wrap

C30, S30 = math.cos(math.pi / 6), 0.5
LABELS = ["SOURCE", "BUILD", "TEST", "PACKAGE", "RELEASE"]


def iso(x, y, z, ox=640, oy=430):
    return (ox + (x - y) * C30, oy + (x + y) * S30 - z)


def pts(ps):
    return " ".join(f"{n(a)} {n(b)}" for a, b in ps)


def slab(cx, cy, s, h):
    t = [iso(cx - s, cy - s, h), iso(cx + s, cy - s, h), iso(cx + s, cy + s, h), iso(cx - s, cy + s, h)]
    l = [iso(cx - s, cy + s, h), iso(cx + s, cy + s, h), iso(cx + s, cy + s, 0), iso(cx - s, cy + s, 0)]
    r = [iso(cx + s, cy - s, h), iso(cx + s, cy + s, h), iso(cx + s, cy + s, 0), iso(cx + s, cy - s, 0)]
    return t, l, r


def build(animate=True):
    body = ""
    grid = []
    for k in range(-9, 10):
        a, b = iso(k * 80, -800, 0), iso(k * 80, 800, 0)
        c, d = iso(-800, k * 80, 0), iso(800, k * 80, 0)
        grid.append(f"M{n(a[0])} {n(a[1])}L{n(b[0])} {n(b[1])}M{n(c[0])} {n(c[1])}L{n(d[0])} {n(d[1])}")
    body += f'<path d="{"".join(grid)}" stroke="{G0}" stroke-opacity=".13"/>'
    centers = [(-300 + 150 * k, 300 - 150 * k) for k in range(5)]
    route = [iso(x, y, 22) for x, y in centers]
    rd = "M" + "L".join(f"{n(x)} {n(y)}" for x, y in route)
    body += f'<path d="{rd}" stroke="{G0}" stroke-opacity=".5" stroke-width="10" stroke-linecap="round"/>'
    body += f'<path class="fl" d="{rd}" stroke="{G2}" stroke-width="3" stroke-linecap="round"/>'
    for k, (x, y) in enumerate(centers):
        t, l, r = slab(x, y, 50, 22)
        body += (f'<polygon points="{pts(l)}" fill="#120E07" stroke="{G0}" stroke-opacity=".7"/>'
                 f'<polygon points="{pts(r)}" fill="#0D0A05" stroke="{G0}" stroke-opacity=".7"/>'
                 f'<polygon points="{pts(t)}" fill="#1A140A" stroke="{G1}"/>'
                 f'<polygon class="lt" style="animation-delay:{k * 1.2:.1f}s" points="{pts(t)}" fill="{G2}" fill-opacity=".35" stroke="{G3}" stroke-width="2"/>')
        bx, by = iso(x, y, 22)
        for j in range(3 if k != 2 else 0):
            h0 = 34 + j * 26
            tt, ll, rr = slab(x, y, 26 - j * 6, 14)
            sh = lambda ps: pts([(a, b - h0) for a, b in ps])
            body += (f'<g class="bob" style="animation-delay:-{k * .7 + j * .3:.1f}s">'
                     f'<polygon points="{sh(ll)}" fill="#1A140A" stroke="{G0}"/><polygon points="{sh(rr)}" fill="#120E07" stroke="{G0}"/>'
                     f'<polygon points="{sh(tt)}" fill="#2A2010" stroke="{G2}"/></g>')
        lx, ly = iso(x + 50, y + 50, 0)
        body += f'<text x="{n(iso(x, y, 0)[0])}" y="{n(ly + 34)}" fill="{G1}" font-family="ui-monospace,Menlo,monospace" font-size="15" letter-spacing="3" text-anchor="middle">{LABELS[k]}</text>'
    cube = [(sx * 46, sy * 46, sz * 46) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    ce = [(a, b) for a in range(8) for b in range(a + 1, 8) if bin(a ^ b).count("1") == 1]
    mx, my = iso(*centers[2], 185)
    fr = []
    for t in range(32):
        a = 2 * math.pi * t / 32
        p = [proj(rot(q, 0.6, a, 0.62), cx=mx, cy=my) for q in cube]
        fr.append("".join(f"M{n(p[i][0])} {n(p[i][1])}L{n(p[j][0])} {n(p[j][1])}" for i, j in ce))
    defs = (morph if animate else still)("cb", fr, 12)
    body += f'<use href="#cb" xlink:href="#cb" stroke="{G2}" stroke-opacity=".25" stroke-width="9" stroke-linecap="round"/>'
    body += f'<use href="#cb" xlink:href="#cb" stroke="{G3}" stroke-width="2" stroke-linecap="round"/>'
    if animate:
        for j in range(4):
            body += (f'<path d="M-7 -4L0 -8L7 -4L7 4L0 8L-7 4Z" fill="{G3}"><animateMotion dur="8s" begin="-{j * 2}s" '
                     f'repeatCount="indefinite" path="{rd}"/></path>')
    style = (".fl{stroke-dasharray:4 26;animation:fl 1.6s linear infinite}@keyframes fl{to{stroke-dashoffset:-30}}"
             ".lt{opacity:0;animation:lt 6s ease-in-out infinite}@keyframes lt{0%,30%,100%{opacity:0}10%{opacity:1}}"
             ".bob{animation:bob 3.6s ease-in-out infinite}@keyframes bob{50%{transform:translateY(-8px)}}"
             ) if animate else ".fl{stroke-dasharray:4 26}.lt{opacity:0}"
    return wrap("Delivery pipeline",
                "Five isometric stages, source to release, light in turn while work packets travel between them.",
                "sw", defs, body, style)
