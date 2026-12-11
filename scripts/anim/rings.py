import math
from common import W, H, G0, G1, G2, G3, n, rot, proj, poly, morph, still, wrap, floor

FR, DUR = 40, 24


def ring_pts(c, normal_tilt, r, k=48):
    ax, az = normal_tilt
    out = []
    for i in range(k):
        a = 2 * math.pi * i / k
        p = rot((r * math.cos(a), r * math.sin(a), 0.0), ax, 0.0, az)
        out.append((p[0] + c[0], p[1] + c[1], p[2] + c[2]))
    return out


def gem():
    v, e = [], []
    for i in range(8):
        a = 2 * math.pi * i / 8
        v.append((44 * math.cos(a), -58, 44 * math.sin(a)))
    for i in range(8):
        a = 2 * math.pi * (i + 0.5) / 8
        v.append((78 * math.cos(a), -28, 78 * math.sin(a)))
    v.append((0, 96, 0))
    for i in range(8):
        j = (i + 1) % 8
        e += [(i, j), (8 + i, 8 + j), (i, 8 + i), (j, 8 + i), (8 + i, 16)]
    return v, e


DOMAINS = ["SOFTWARE DEVELOPMENT", "AI &amp; ML", "ALGORITHMIC TRADING", "ENTERPRISE ARCHITECTURE", "BLOCKCHAIN"]


def labels(animate, R=375, tilt=0.3, cy=330):
    defs, back, front, orbit = "", "", "", []
    for t in range(96):
        p = rot((R * math.cos(2 * math.pi * t / 96), 0, R * math.sin(2 * math.pi * t / 96)), tilt, 0)
        orbit.append(proj(p, cy=cy))
    ring = poly(orbit, True)
    for k, name in enumerate(DOMAINS):
        tr, sc, fo, bo = [], [], [], []
        for t in range(FR + 1):
            a = 2 * math.pi * t / FR + k * 2 * math.pi / len(DOMAINS)
            p = rot((R * math.cos(a), 0, R * math.sin(a)), tilt, 0)
            x, y = proj(p, cy=cy)
            s = 1100 / (1100 + p[2])
            f = min(1, max(0, -p[2] / R * 3 + 0.5))
            tr.append(f"{n(x)} {n(y)}")
            sc.append(f"{s:.2f}")
            fo.append(f"{f:.2f}")
            bo.append(f"{(1 - f) * 0.4:.2f}")
        txt = (f'<text text-anchor="middle" dy="6" font-family="ui-monospace,Menlo,monospace" font-size="17" letter-spacing="4" '
               f'fill="{G3}" stroke="#050505" stroke-width="5" paint-order="stroke">'
               f'<tspan fill="{G1}">◆ </tspan>{name}</text>')
        if animate:
            defs += (f'<g id="lb{k}" transform="translate({tr[0]})">'
                     f'<animateTransform attributeName="transform" type="translate" dur="{DUR}s" repeatCount="indefinite" values="{";".join(tr)}"/>'
                     f'<g transform="scale({sc[0]})"><animateTransform attributeName="transform" type="scale" dur="{DUR}s" '
                     f'repeatCount="indefinite" values="{";".join(sc)}"/>{txt}</g></g>')
            op = lambda v: (f'<g opacity="{v[0]}"><animate attributeName="opacity" dur="{DUR}s" repeatCount="indefinite" '
                            f'values="{";".join(v)}"/><use href="#lb{k}" xlink:href="#lb{k}"/></g>')
            back += op(bo)
            front += op(fo)
        else:
            defs += f'<g id="lb{k}" transform="translate({tr[0]}) scale({sc[0]})">{txt}</g>'
            back += f'<use opacity="{bo[0]}" href="#lb{k}" xlink:href="#lb{k}"/>'
            front += f'<use opacity="{fo[0]}" href="#lb{k}" xlink:href="#lb{k}"/>'
    back = f'<path d="{ring}" fill="none" stroke="{G1}" stroke-opacity=".22"/>' + back
    return defs, back, front


def build(animate=True):
    rings = []
    for i in range(3):
        a = 2 * math.pi * i / 3 - math.pi / 2
        c = (78 * math.cos(a), 78 * math.sin(a) * 0.6, 0)
        rings.append(ring_pts(c, (1.05 + 0.2 * i, a + 0.4), 190))
    gv, ge = gem()
    rf = [[] for _ in rings]
    gf = []
    for t in range(FR):
        u = t / FR
        ay = 2 * math.pi * u
        ax = 0.32 + 0.14 * math.sin(2 * math.pi * u)
        for i, r in enumerate(rings):
            rf[i].append(poly([proj(rot(p, ax, ay), cy=330) for p in r], True))
        gp = [proj(rot(p, 0.25, -2 * ay), cy=330) for p in gv]
        gf.append("".join(f"M{n(gp[a][0])} {n(gp[a][1])}L{n(gp[b][0])} {n(gp[b][1])}" for a, b in ge))
    mk = morph if animate else still
    defs = "".join(mk(f"r{i}", rf[i], DUR) for i in range(3)) + mk("gm", gf, DUR / 2)
    defs += (
        '<linearGradient id="sh" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="420" y2="0">'
        f'<stop offset="0" stop-color="{G3}" stop-opacity="0"/><stop offset=".5" stop-color="#FFF8E1" stop-opacity=".95"/>'
        f'<stop offset="1" stop-color="{G3}" stop-opacity="0"/>'
        + ('<animateTransform attributeName="gradientTransform" type="translate" values="-500 0;1300 0" dur="7s" repeatCount="indefinite"/>' if animate else "")
        + "</linearGradient>"
        '<radialGradient id="hl"><stop offset="0" stop-color="#E8C77A" stop-opacity=".35"/><stop offset="1" stop-color="#E8C77A" stop-opacity="0"/></radialGradient>'
    )
    body = floor(cy=600)
    body += f'<ellipse cx="640" cy="330" rx="330" ry="250" fill="url(#hl)"/>'
    body += f'<ellipse cx="640" cy="640" rx="300" ry="26" fill="{G1}" fill-opacity=".07"/>'
    ldefs, lback, lfront = labels(animate)
    defs += ldefs
    body += lback
    for i in range(3):
        body += f'<use href="#r{i}" xlink:href="#r{i}" fill="none" stroke="{G2}" stroke-opacity=".12" stroke-width="30"/>'
    for i in range(3):
        body += (f'<use href="#r{i}" xlink:href="#r{i}" fill="none" stroke="url(#ug-au)" stroke-width="11" stroke-linejoin="round"/>'
                 f'<use href="#r{i}" xlink:href="#r{i}" fill="none" stroke="url(#sh)" stroke-width="4"/>')
    body += (f'<use href="#gm" xlink:href="#gm" stroke="{G3}" stroke-opacity=".25" stroke-width="7"/>'
             f'<use href="#gm" xlink:href="#gm" stroke="{G3}" stroke-width="1.6" stroke-linecap="round"/>')
    body += lfront
    orbits = ["M190 330a450 120 0 1 0 900 0a450 120 0 1 0 -900 0", "M260 300a380 190 -18 1 1 760 0a380 190 -18 1 1 -760 0"]
    for k, o in enumerate(orbits):
        body += f'<path d="{o}" fill="none" stroke="{G0}" stroke-opacity=".3" stroke-dasharray="2 9"/>'
        if animate:
            for j in range(3):
                body += (f'<circle r="{3 - k}" fill="{G3}"><animateMotion dur="{14 + 6 * k}s" begin="-{j * (14 + 6 * k) / 3:.1f}s" '
                         f'repeatCount="indefinite" path="{o}"/></circle>')
    stars = [(468, 170), (842, 214), (560, 498), (902, 452), (360, 380), (700, 120)]
    for i, (x, y) in enumerate(stars):
        body += (f'<path class="tw" style="animation-delay:{i * 0.9:.1f}s" d="M{x} {y - 9}L{x + 2} {y - 2}L{x + 9} {y}L{x + 2} {y + 2}'
                 f'L{x} {y + 9}L{x - 2} {y + 2}L{x - 9} {y}L{x - 2} {y - 2}Z" fill="#FFF8E1"/>')
    style = (".tw{opacity:0;transform-box:fill-box;transform-origin:center;animation:tw 5.4s ease-in-out infinite}"
             "@keyframes tw{0%,70%,100%{opacity:0;transform:scale(.3)}80%{opacity:1;transform:scale(1)}}") if animate else ".tw{opacity:.5}"
    return wrap("Interlocking rings",
                "Three gold rings interlock around a cut diamond and turn slowly in three dimensions, orbited by the five domains: "
                "software development, AI and machine learning, algorithmic trading, enterprise architecture and blockchain.",
                "ug", defs, body, style)
