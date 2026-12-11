import math, random
from common import W, H, G0, G1, G2, G3, n, rot, proj, poly, morph, still, wrap

FR, DUR, NX, NY = 30, 15, 15, 10


def z(u, v, t):
    smile = 0.9 * (u - 0.5) ** 2 * 4
    wave = 0.35 * math.sin(2 * math.pi * (u * 1.4 - t)) * math.cos(math.pi * (v - 0.5) * 1.3)
    term = 0.25 * (1 - v)
    return -(smile + wave + term) * 120


def candles(rnd, k=40, step=26):
    p = [0.0]
    for _ in range(k):
        p.append(p[-1] + rnd.gauss(0, 1))
    drift = p[-1] / k
    p = [v - drift * i for i, v in enumerate(p)]
    lo, hi = min(p), max(p)
    sc = lambda v: 690 - 26 - (v - lo) / (hi - lo + 1e-9) * 84
    out, line = [], []
    for i in range(k):
        o, c = p[i], p[i + 1]
        x = 13 + i * step
        a, b = sc(max(o, c)), sc(min(o, c))
        wh, wl = a - rnd.uniform(3, 12), b + rnd.uniform(3, 12)
        up = c >= o
        out.append(f'<path d="M{x} {n(wh)}V{n(wl)}" stroke="{G0}"/>'
                   f'<rect x="{x - 6}" y="{n(a)}" width="12" height="{max(2, round(b - a))}" fill="{G2 if up else "none"}" stroke="{G1}"/>')
        line.append((x, sc(c)))
    return "".join(out), line


def build(animate=True):
    fr = []
    for t in range(FR):
        tt = t / FR
        ay = 0.62 + 0.14 * math.sin(2 * math.pi * tt)
        P = lambda u, v: proj(rot(((u - 0.5) * 820, z(u, v, tt) * 1.2, (v - 0.5) * 520), 0.42, ay), cx=540, cy=320, f=1000, d=1200)
        d = "".join(poly([P(i / (NX - 1), j / (NY - 1)) for i in range(NX)]) for j in range(NY))
        d += "".join(poly([P(i / (NX - 1), j / (NY - 1)) for j in range(NY)]) for i in range(NX))
        fr.append(d)
    defs = (morph if animate else still)("sf", fr, DUR)
    defs += ('<linearGradient id="fd" x1="0" x2="1"><stop offset="0" stop-color="#050505"/><stop offset=".08" stop-color="#050505" stop-opacity="0"/>'
             '<stop offset=".92" stop-color="#050505" stop-opacity="0"/><stop offset="1" stop-color="#050505"/></linearGradient>')
    body = f'<use href="#sf" xlink:href="#sf" fill="none" stroke="{G2}" stroke-opacity=".18" stroke-width="5"/>'
    body += f'<use href="#sf" xlink:href="#sf" fill="none" stroke="url(#tr-au)" stroke-width="1.4"/>'
    rnd = random.Random(5)
    for k in range(12):
        y = 120 + k * 22
        w = rnd.randint(40, 150)
        side = G2 if k < 6 else G0
        body += (f'<rect class="bk" style="animation-delay:-{rnd.uniform(0, 3):.1f}s" x="{1180 - w}" y="{y}" width="{w}" height="14" '
                 f'fill="{side}" fill-opacity="{".55" if k < 6 else ".7"}"/>')
    body += f'<path d="M1030 252H1190" stroke="{G3}" stroke-dasharray="4 4"/>'
    for k in range(5):
        body += f'<path d="M0 {590 + k * 22}H{W}" stroke="{G0}" stroke-opacity=".18"/>'
    cs, line = candles(rnd)
    lp = poly(line)
    tape = (f'<g>{cs}<path d="{lp}" fill="none" stroke="{G3}" stroke-width="1.5"/></g>')
    body += f'<g class="tp">{tape}<g transform="translate(1040 0)">{tape}</g><g transform="translate(2080 0)">{tape}</g></g>'
    body += f'<rect y="560" width="{W}" height="154" fill="url(#fd)"/>'
    style = (".tp{animation:tp 26s linear infinite}@keyframes tp{to{transform:translateX(-1040px)}}"
             ".bk{transform-box:fill-box;transform-origin:right;animation:bk 3s ease-in-out infinite}@keyframes bk{50%{transform:scaleX(.55)}}"
             ".pk{animation:pk 1.2s ease-in-out infinite}@keyframes pk{50%{opacity:.2}}") if animate else ""
    return wrap("Market surface",
                "A three-dimensional volatility surface ripples above a scrolling candlestick tape, beside a live order-book depth ladder.",
                "tr", defs, body, style)
