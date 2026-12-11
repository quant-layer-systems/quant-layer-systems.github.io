from common import G0, G1, G2, G3

W, H = 1200, 400
NODES = {"op": (900, 40, "OPERATOR"), "en": (900, 98, "ENTRY"), "co": (900, 156, "COORDINATOR"),
         "pl": (900, 214, "PHASE LEAD"), "bu": (740, 290, "BUILDERS"), "ar": (900, 290, "ARCHITECT"),
         "rv": (1060, 290, "REVIEWERS")}
EDGES = [("op", "en"), ("en", "co"), ("co", "pl"), ("pl", "bu"), ("pl", "ar"), ("pl", "rv")]


def build(animate=True):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'preserveAspectRatio="xMaxYMid slice" aria-hidden="true">')
    s += ("<style>.f{fill:none;stroke:#F6E6B0;stroke-width:2;stroke-dasharray:4 40;animation:f 2s linear infinite}"
          "@keyframes f{to{stroke-dashoffset:-44}}"
          ".x{fill:none;stroke:#E8C77A;stroke-width:1.5;stroke-dasharray:3 9;animation:x 1.4s linear infinite}@keyframes x{to{stroke-dashoffset:12}}"
          ".g{animation:g 4s ease-in-out infinite;opacity:.25}@keyframes g{0%,60%,100%{opacity:.25}70%{opacity:1}}"
          ".c{animation:c 10s linear infinite}@keyframes c{0%{opacity:0}6%,85%{opacity:1}95%,100%{opacity:0}}"
          ".n{animation:n 3s ease-in-out infinite}@keyframes n{50%{stroke-opacity:.35}}"
          "text{font:600 11px ui-monospace,Menlo,monospace;letter-spacing:2px;fill:#C9A24B}"
          "@media (prefers-reduced-motion: reduce){.f,.x,.g,.c,.n{animation:none}.c{opacity:1}}</style>")
    s += ('<defs><linearGradient id="oc-fade" x1="0" x2="1"><stop offset=".3" stop-color="#050505"/><stop offset=".55" stop-color="#050505" stop-opacity=".55"/>'
          '<stop offset=".75" stop-color="#050505" stop-opacity="0"/></linearGradient>'
          '<radialGradient id="oc-bg" cx="78%" cy="45%" r="60%"><stop offset="0" stop-color="#17120A"/><stop offset="1" stop-color="#050505"/></radialGradient></defs>')
    s += f'<rect width="{W}" height="{H}" fill="url(#oc-bg)"/>'
    grid = "".join(f"M{x} 0V{H}" for x in range(600, W, 40)) + "".join(f"M560 {y}H{W}" for y in range(0, H, 40))
    s += f'<path d="{grid}" stroke="{G0}" stroke-opacity=".12"/>'
    for i, (a, b) in enumerate(EDGES):
        (x1, y1, _), (x2, y2, _) = NODES[a], NODES[b]
        my = (y1 + y2) / 2
        d = f"M{x1} {y1}C{x1} {my} {x2} {my} {x2} {y2}"
        s += f'<path d="{d}" fill="none" stroke="{G0}" stroke-opacity=".7"/><path class="f" style="animation-delay:-{i * .25:.2f}s" d="{d}"/>'
    s += '<path class="x" d="M1060 304Q900 350 740 304"/>'
    s += f'<text x="900" y="338" text-anchor="middle" style="fill:{G0}">REVIEWERS CHECK THE BUILDERS</text>'
    for k, y in enumerate((127, 185, 250)):
        s += (f'<g class="g" style="animation-delay:{k * 1.3:.1f}s"><path d="M600 {y}H1180" stroke="{G3}" stroke-dasharray="2 6"/>'
              f'<text x="1180" y="{y - 6}" text-anchor="end">GATE {k + 1} ✓</text></g>')
    for key, (x, y, lab) in NODES.items():
        w = max(64, len(lab) * 9 + 18)
        s += (f'<rect class="n" style="animation-delay:-{(x + y) % 30 / 10:.1f}s" x="{x - w / 2}" y="{y - 13}" width="{w}" height="26" '
              f'fill="#0D0A05" stroke="{G2}"/><text x="{x}" y="{y + 4}" text-anchor="middle">{lab}</text>')
    for k in range(10):
        x = 640 + k * 54
        s += (f'<g class="c" style="animation-delay:{k * .9:.1f}s"><rect x="{x}" y="356" width="40" height="22" fill="{G1}" fill-opacity=".14" stroke="{G2}"/>'
              + (f'<path d="M{x - 14} 367h14" stroke="{G2}"/>' if k else "") + "</g>")
    s += f'<text x="640" y="346" style="fill:{G0}">RECORD CHAIN</text>'
    s += f'<rect width="{W}" height="{H}" fill="url(#oc-fade)"/>'
    return s + "</svg>"
