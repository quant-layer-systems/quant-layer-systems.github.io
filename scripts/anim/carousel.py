import math
from common import W, H, G0, G1, G2, G3, n, rot, proj, poly, morph, still, wrap, floor

FR, DUR, R = 48, 32, 380
PANELS = [("SOFTWARE DEVELOPMENT", None), ("AI &amp; ML", "OPENCENTRAL"),
          ("ALGORITHMIC TRADING", None), ("ENTERPRISE ARCHITECTURE", None), ("BLOCKCHAIN", None)]
CY, TILT = 350, 0.2


def panel(a, w=290, h=190):
    c, s = math.cos(a), math.sin(a)
    def P(u, v):
        x, z = R * c + u * -s, R * s + u * c
        return proj(rot((x, v, z), TILT, 0), cy=CY)
    d = poly([P(-w / 2, -h / 2), P(w / 2, -h / 2), P(w / 2, h / 2), P(-w / 2, h / 2)], True)
    for k, f in enumerate((0.55, 0.85, 0.4, 0.7)):
        v = -h / 2 + 62 + k * 24
        d += poly([P(-w / 2 + 24, v), P(-w / 2 + 24 + (w - 48) * f, v)])
    return d


def build(animate=True):
    mk = morph if animate else still
    defs, back, front = "", "", ""
    for k, (name, proj_name) in enumerate(PANELS):
        fr, tr, sc, fo, bo = [], [], [], [], []
        for t in range(FR + 1):
            a = 2 * math.pi * t / FR + k * 2 * math.pi / len(PANELS) + math.pi / 2
            if t < FR:
                fr.append(panel(a))
            p = rot((R * math.cos(a), -55, R * math.sin(a)), TILT, 0)
            x, y = proj(p, cy=CY)
            f = min(1, max(0, -p[2] / R * 3 + 0.5))
            tr.append(f"{n(x)} {n(y)}")
            sc.append(f"{1100 / (1100 + p[2]):.2f}")
            fo.append(f"{f:.2f}")
            bo.append(f"{(1 - f) * 0.35:.2f}")
        defs += mk(f"pn{k}", fr, DUR)
        hl = proj_name is not None
        txt = (f'<text text-anchor="middle" font-family="ui-monospace,Menlo,monospace" font-size="15" letter-spacing="3" fill="{G3}">{name}</text>')
        if hl:
            txt += (f'<g transform="translate(0 150)"><rect x="-92" y="-22" width="184" height="34" fill="#050505" stroke="{G3}" stroke-width="1.5"/>'
                    f'<text text-anchor="middle" font-family="ui-monospace,Menlo,monospace" font-size="15" font-weight="700" letter-spacing="3" fill="{G3}">◆ {proj_name}</text></g>')
        if animate:
            defs += (f'<g id="pl{k}" transform="translate({tr[0]})"><animateTransform attributeName="transform" type="translate" dur="{DUR}s" '
                     f'repeatCount="indefinite" values="{";".join(tr)}"/><g transform="scale({sc[0]})"><animateTransform attributeName="transform" '
                     f'type="scale" dur="{DUR}s" repeatCount="indefinite" values="{";".join(sc)}"/>{txt}</g></g>')
            op = lambda v, extra="": (f'<g opacity="{v[0]}"><animate attributeName="opacity" dur="{DUR}s" repeatCount="indefinite" '
                                      f'values="{";".join(v)}"/>{extra}</g>')
        else:
            defs += f'<g id="pl{k}" transform="translate({tr[0]}) scale({sc[0]})">{txt}</g>'
            op = lambda v, extra="": f'<g opacity="{v[0]}">{extra}</g>'
        stroke = G3 if hl else G1
        shape = (f'<use href="#pn{k}" xlink:href="#pn{k}" fill="{G2 if hl else G1}" fill-opacity="{".16" if hl else ".07"}" '
                 f'stroke="{stroke}" stroke-width="{2 if hl else 1.2}" stroke-linejoin="round"/>')
        lab = f'<use href="#pl{k}" xlink:href="#pl{k}"/>'
        back += op(bo, shape + lab)
        front += op(fo, shape + lab)
    defs += ('<linearGradient id="beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#E8C77A" stop-opacity=".5"/>'
             '<stop offset="1" stop-color="#E8C77A" stop-opacity="0"/></linearGradient>')
    body = floor(cy=620, op=".14")
    body += f'<ellipse cx="640" cy="{CY + 96}" rx="425" ry="92" fill="none" stroke="{G0}" stroke-opacity=".5"/>'
    body += back
    body += f'<rect x="628" y="150" width="24" height="330" fill="url(#beam)"/><ellipse cx="640" cy="480" rx="60" ry="14" fill="{G2}" fill-opacity=".3"/>'
    if animate:
        for j in range(6):
            body += (f'<circle cx="{632 + j * 3}" r="2" fill="{G3}"><animate attributeName="cy" values="480;150" dur="3s" begin="-{j * .5}s" '
                     f'repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="3s" begin="-{j * .5}s" repeatCount="indefinite"/></circle>')
    body += front
    return wrap("Projects by domain",
                "Five domain panels turn on a carousel; the AI and machine learning panel carries the OpenCentral project.",
                "pj", defs, body)
