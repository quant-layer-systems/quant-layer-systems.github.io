"""Home capability backgrounds and the Capabilities admission figure. Usage: python3 scripts/anim/gen_anim.py ."""

import math, pathlib, random, sys

out = pathlib.Path(sys.argv[1]) / "media/derived/anim"
out.mkdir(parents=True, exist_ok=True)

HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
RM = "@media (prefers-reduced-motion: reduce){{{sel}{{animation:none}}}}"


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def ai():
    rnd = random.Random(7)
    xs = [110, 330, 550, 770, 990, 1120]
    counts = [4, 6, 7, 7, 6, 3]
    layers = []
    for x, n in zip(xs, counts):
        gap = 220 / (n - 1)
        layers.append([(x, 40 + k * gap) for k in range(n)])
    edges = []
    for a, b in zip(layers, layers[1:]):
        for p in a:
            for q in b:
                edges.append((p, q))
    base = "".join(f"M{f(p[0])} {f(p[1])}L{f(q[0])} {f(q[1])}" for p, q in edges)
    pulses = rnd.sample(edges, 22)
    pl = "".join(
        f'<path class="e" style="animation-delay:{f(rnd.uniform(0, 6))}s" pathLength="100" d="M{f(p[0])} {f(p[1])}L{f(q[0])} {f(q[1])}"/>'
        for p, q in pulses
    )
    nodes = "".join(
        f'<circle class="n" style="animation-delay:{f(rnd.uniform(0, 4))}s" cx="{f(x)}" cy="{f(y)}" r="3.5"/>'
        for layer in layers for x, y in layer
    )
    style = (
        "<style>.e{fill:none;stroke:#E8C77A;stroke-width:1.5;stroke-dasharray:8 92;stroke-dashoffset:100;animation:run 6s linear infinite}"
        ".n{fill:#C9A24B;animation:glow 4s ease-in-out infinite}"
        "@keyframes run{to{stroke-dashoffset:0}}@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}"
        + RM.format(sel=".e,.n") + "</style>"
    )
    return HEAD + style + f'<path d="{base}" fill="none" stroke="#8A6A2F" stroke-opacity=".28"/>' + pl + nodes + "</svg>"


def software():
    rnd = random.Random(11)
    bars = []
    indent = 0
    for i in range(14):
        y = 28 + i * 18
        indent = max(0, min(3, indent + rnd.choice([-1, 0, 0, 1])))
        x = 60 + indent * 30
        w = rnd.randint(70, 260)
        hi = rnd.random() < 0.25
        bars.append(f'<path d="M{x} {y}h{w}" stroke="{"#C9A24B" if hi else "#8A6A2F"}" stroke-opacity="{".7" if hi else ".45"}"/>')
        if rnd.random() < 0.5:
            x2 = x + w + 14
            bars.append(f'<path d="M{x2} {y}h{rnd.randint(30, 120)}" stroke="#8A6A2F" stroke-opacity=".3"/>')
    code = '<g stroke-width="5" stroke-linecap="round">' + "".join(bars) + "</g>"
    def gear(cx, cy, r, cls):
        teeth = 2 * math.pi * r / 16
        return (
            f'<g class="{cls}">'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#8A6A2F" stroke-opacity=".6" stroke-width="12" stroke-dasharray="{f(teeth * .5)} {f(teeth * .5)}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 10}" fill="none" stroke="#C9A24B" stroke-opacity=".5"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * .35:.0f}" fill="none" stroke="#C9A24B" stroke-opacity=".6"/>'
            f'<path d="M{cx - r + 12} {cy}H{cx + r - 12}M{cx} {cy - r + 12}V{cy + r - 12}" stroke="#8A6A2F" stroke-opacity=".5"/></g>'
        )
    style = (
        "<style>.g1,.g2{transform-box:fill-box;transform-origin:center}.g1{animation:spin 24s linear infinite}.g2{animation:spin 16s linear infinite reverse}"
        ".s{animation:scan 7s linear infinite}"
        "@keyframes spin{to{transform:rotate(360deg)}}@keyframes scan{0%{transform:translateY(-40px)}100%{transform:translateY(300px)}}"
        + RM.format(sel=".g1,.g2,.s") + "</style>"
    )
    grad = '<defs><linearGradient id="sc" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#E8C77A" stop-opacity="0"/><stop offset=".7" stop-color="#E8C77A" stop-opacity=".16"/><stop offset="1" stop-color="#E8C77A" stop-opacity=".5"/></linearGradient></defs>'
    scan = '<g class="s"><rect x="40" y="0" width="720" height="34" fill="url(#sc)"/></g>'
    return HEAD + style + grad + code + scan + gear(960, 140, 96, "g1") + gear(1112, 236, 58, "g2") + "</svg>"


def trading():
    rnd = random.Random(3)
    n = 48
    step = 25
    closes = [0.0]
    for _ in range(n):
        closes.append(closes[-1] + rnd.gauss(0.15, 1))
    drift = closes[-1] / n
    closes = [c - drift * i for i, c in enumerate(closes)]
    lo, hi = min(closes) - 1.5, max(closes) + 1.5
    def y(v):
        return 250 - (v - lo) / (hi - lo) * 200
    parts = []
    line = []
    for i in range(n):
        o, c = closes[i], closes[i + 1]
        h = max(o, c) + abs(rnd.gauss(0, .6))
        l = min(o, c) - abs(rnd.gauss(0, .6))
        x = 12 + i * step
        top, bot = y(max(o, c)), y(min(o, c))
        up = c >= o
        parts.append(f'<path d="M{x} {f(y(h))}V{f(y(l))}" stroke="#8A6A2F"/>')
        parts.append(
            f'<rect x="{x - 5}" y="{f(top)}" width="10" height="{f(max(bot - top, 1.5))}" '
            + ('fill="none" stroke="#C9A24B"' if up else 'fill="#8A6A2F" fill-opacity=".7"') + "/>"
        )
        line.append(f"{x} {f(y(c))}")
    one = "".join(parts) + f'<polyline points="{" ".join(line)}" fill="none" stroke="#E8C77A" stroke-opacity=".55"/>'
    style = (
        "<style>.t{animation:tape 48s linear infinite}@keyframes tape{to{transform:translateX(-1200px)}}"
        ".k{animation:blink 2.4s ease-in-out infinite}@keyframes blink{0%,100%{opacity:.3}50%{opacity:1}}"
        + RM.format(sel=".t,.k") + "</style>"
    )
    guides = '<path d="M0 60H1200M0 150H1200M0 250H1200" stroke="#8A6A2F" stroke-opacity=".22" stroke-dasharray="2 8"/>'
    tape = f'<g class="t" stroke-opacity=".9">{one}<g transform="translate(1200 0)">{one}</g></g>'
    cursor = '<path d="M1080 40V270" stroke="#E8C77A" stroke-opacity=".35"/><circle class="k" cx="1080" cy="150" r="5" fill="#F6E6B0"/>'
    return HEAD + style + guides + tape + cursor + "</svg>"


def enterprise():
    rnd = random.Random(5)
    a = 30
    x0, y0 = 60, 175
    cells = [(s, d) for s in range(37) for d in range(-2, 3) if (s + d) % 2 == 0]
    cells.sort(key=lambda c: (c[1], c[0]))
    blocks = []
    tops = {}
    for s, d in cells:
        cx = x0 + s * a
        cy = y0 + d * a / 2
        ht = rnd.choice([0, 0, 0, 14, 28, 44, 70])
        t = cy - ht
        tops[(s, d)] = (cx, t)
        top = f"M{cx} {f(t - a / 2)}L{cx + a} {f(t)}L{cx} {f(t + a / 2)}L{cx - a} {f(t)}z"
        if ht:
            blocks.append(
                f'<path d="M{cx - a} {f(t)}L{cx} {f(t + a / 2)}V{f(cy + a / 2)}L{cx - a} {f(cy)}z" fill="#0A0A0B" stroke="#8A6A2F" stroke-opacity=".5"/>'
                f'<path d="M{cx} {f(t + a / 2)}L{cx + a} {f(t)}V{f(cy)}L{cx} {f(cy + a / 2)}z" fill="#0A0A0B" stroke="#8A6A2F" stroke-opacity=".35"/>'
            )
        blocks.append(f'<path class="p" style="animation-delay:{f(s * 0.22)}s" d="{top}"/>')
    links = []
    tall = [k for k, v in tops.items() if v[1] < y0 - 20]
    for _ in range(8):
        p, q = rnd.sample(tall, 2)
        (ax, ay), (bx, by) = tops[p], tops[q]
        links.append(f'M{ax} {f(ay)}Q{f((ax + bx) / 2)} {f(max(min(ay, by) - 80, 16))} {bx} {f(by)}')
    style = (
        "<style>.p{fill:#C9A24B;fill-opacity:.08;stroke:#C9A24B;stroke-opacity:.55;animation:lit 8s ease-in-out infinite}"
        ".l{stroke-dasharray:4 7;animation:flow 1.8s linear infinite}"
        "@keyframes lit{0%,100%{fill-opacity:.06}12%{fill-opacity:.5}30%{fill-opacity:.06}}@keyframes flow{to{stroke-dashoffset:-22}}"
        + RM.format(sel=".p,.l") + "</style>"
    )
    grid = "".join(blocks)
    return HEAD + style + grid + f'<path class="l" d="{"".join(links)}" fill="none" stroke="#E8C77A" stroke-opacity=".5"/>' + "</svg>"


def admission():
    # Tokens travel at a constant speed; station and card flashes are timed to each pass.
    V, P = 150.0, 10.0
    Y = 190
    st = [(310, "PRECEDENT"), (420, "INTELLIGENCE"), (530, "FEASIBILITY"), (640, "DRY RUN")]
    def bez_len(p0, p1, p2, p3, n=200):
        pts = []
        for k in range(n + 1):
            t = k / n
            mt = 1 - t
            pts.append((mt**3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t**3 * p3[0],
                        mt**3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t**3 * p3[1]))
        return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    pathA = f"M110 {Y}H700C735 {Y} 735 110 770 110"
    lenA = 590 + bez_len((700, Y), (735, Y), (735, 110), (770, 110))
    pathB = f"M110 {Y}H530V290H770"
    lenB = 420 + 100 + 240
    tA, tB = lenA / V, lenB / V
    startA, startB = 0.0, 5.0

    def flashes(times, dim, hot, attr):
        times = sorted(t % P for t in times)
        kt, vals = [0.0], [dim]
        for t in times:
            for dt, v in ((0, dim), (0.08, hot), (0.9, dim)):
                k = min(max((t + dt - 0.08) / P, kt[-1]), 1)
                kt.append(k)
                vals.append(v)
        kt.append(1.0)
        vals.append(dim)
        return f'<animate attributeName="{attr}" dur="{P:g}s" repeatCount="indefinite" values="{";".join(vals)}" keyTimes="{";".join(f"{k:.4f}" for k in kt)}"/>'

    def token(path, travel, begin, fail_at=None):
        ft = travel / P
        anim = (
            f'<animateMotion dur="{P:g}s" begin="{begin:g}s" repeatCount="indefinite" path="{path}" calcMode="linear" keyPoints="0;1;1" keyTimes="0;{ft:.4f};1"/>'
            f'<animate attributeName="opacity" dur="{P:g}s" begin="{begin:g}s" repeatCount="indefinite" values="0;1;1;0;0" keyTimes="0;0.03;{ft:.4f};{min(ft + .08, .99):.4f};1"/>'
        )
        fill = "#F6E6B0"
        if fail_at is not None:
            k = fail_at / P
            anim += f'<animate attributeName="fill" dur="{P:g}s" begin="{begin:g}s" repeatCount="indefinite" values="#F6E6B0;#F6E6B0;#8A6A2F;#8A6A2F" keyTimes="0;{k:.4f};{k + .02:.4f};1"/>'
        return f'<g opacity="0"><circle r="16" fill="url(#gl)"/><path d="M0-7l7 7-7 7-7-7z" fill="{fill}">{anim if fail_at is None else anim}</path></g>'.replace('<path d="M0-7l7 7-7 7-7-7z" fill="#F6E6B0">', '<path d="M0-7l7 7-7 7-7-7z" fill="#F6E6B0">')

    def token2(path, travel, begin, fail_at=None):
        ft = travel / P
        motion = f'<animateMotion dur="{P:g}s" begin="{begin:g}s" repeatCount="indefinite" path="{path}" calcMode="linear" keyPoints="0;1;1" keyTimes="0;{ft:.4f};1"/>'
        op = f'<animate attributeName="opacity" dur="{P:g}s" begin="{begin:g}s" repeatCount="indefinite" values="0;1;1;0;0" keyTimes="0;0.03;{ft:.4f};{min(ft + .08, .99):.4f};1"/>'
        col = ""
        if fail_at is not None:
            k = fail_at / P
            col = f'<animate attributeName="fill" dur="{P:g}s" begin="{begin:g}s" repeatCount="indefinite" values="#F6E6B0;#F6E6B0;#8A6A2F;#8A6A2F" keyTimes="0;{k:.4f};{k + .02:.4f};1"/>'
        return f'<g opacity="0">{motion}{op}<circle r="16" fill="url(#gl)"/><path d="M0-7l7 7-7 7-7-7z" fill="#F6E6B0">{col}</path></g>'

    stations = []
    for i, (x, name) in enumerate(st):
        times = [startA + (x - 110) / V]
        if x <= 530:
            times.append(startB + (x - 110) / V)
        stations.append(
            f'<circle cx="{x}" cy="{Y}" r="14" fill="#0A0A0B" stroke="#8A6A2F" stroke-width="1.5">{flashes(times, "#8A6A2F", "#F6E6B0", "stroke")}</circle>'
            f'<circle cx="{x}" cy="{Y}" r="4" fill="#C9A24B"/>'
            f'<text x="{x}" y="160" class="st">{name}</text>'
        )
    cardA = f'<path d="M782 80H940V128L928 140H770V92z" fill="#0A0A0B" stroke="#8A6A2F">{flashes([startA + tA], "#8A6A2F", "#F6E6B0", "stroke")}</path>'
    cardB = f'<path d="M782 260H940V308L928 320H770V272z" fill="#0A0A0B" stroke="#8A6A2F">{flashes([startB + tB], "#8A6A2F", "#C9A24B", "stroke")}</path>'
    style = (
        "<style>text{font-family:Menlo,Consolas,monospace;text-anchor:middle}"
        ".hd{font-size:11px;letter-spacing:3px;text-anchor:start}.st{font-size:10px;letter-spacing:2px;fill:#C9A24B}"
        ".ct{font-family:Futura,'Avenir Next','Segoe UI',sans-serif;font-size:15px;font-weight:700;letter-spacing:3px}"
        ".cs{font-size:10px;fill:#F6E6B0;fill-opacity:.8}.q{animation:q 3s ease-in-out infinite}"
        "@keyframes q{0%,100%{opacity:.35}50%{opacity:1}}" + RM.format(sel=".q") + "</style>"
    )
    defs = (
        '<defs><filter id="qls-grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>'
        '<pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#8A6A2F" stroke-opacity=".16"/></pattern>'
        '<radialGradient id="gl"><stop offset="0" stop-color="#E8C77A" stop-opacity=".55"/><stop offset="1" stop-color="#E8C77A" stop-opacity="0"/></radialGradient></defs>'
    )
    queue = "".join(
        f'<path class="q" style="animation-delay:{k * .4:.1f}s" d="M70 {y - 8}l8 8-8 8-8-8z" fill="none" stroke="#C9A24B"/>'
        for k, y in enumerate([110, 150, 190, 230, 270])
    )
    body = (
        '<rect width="960" height="360" fill="#0A0A0B"/><rect width="960" height="360" fill="url(#g)"/>'
        '<rect width="960" height="360" filter="url(#qls-grain)" opacity="0.06"/>'
        '<text class="hd" x="24" y="32" fill="#C9A24B">QUALIFYING YOUR PROJECT</text>'
        '<text class="hd" x="936" y="32" fill="#8A6A2F" style="text-anchor:end">ANY TYPE · ONE TEST</text>'
        + queue +
        '<text x="70" y="310" class="st">YOUR PROJECT</text>'
        '<path d="M266 100H690V228L678 240H250V112z" fill="none" stroke="#C9A24B" stroke-opacity=".6"/>'
        '<text x="270" y="124" class="st" style="text-anchor:start;fill:#8A6A2F">THE TEST</text>'
        f'<path d="{pathA}" fill="none" stroke="#8A6A2F" stroke-opacity=".7"/>'
        f'<path d="M530 {Y}V290H770" fill="none" stroke="#8A6A2F" stroke-opacity=".6" stroke-dasharray="4 5"/>'
        + "".join(stations) + cardA + cardB +
        '<text x="855" y="106" class="ct" fill="#F6E6B0">ACCEPTED</text><text x="855" y="126" class="cs">terms agreed at stage 8</text>'
        '<text x="855" y="286" class="ct" fill="#C9A24B">DECLINED</text><text x="855" y="306" class="cs">gap and fix, sent to you</text>'
        + token2(pathA, tA, startA) + token2(pathB, tB, startB, fail_at=(530 - 110) / V)
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 360" width="960" height="360" role="img" aria-labelledby="adm-t adm-d">'
        '<title id="adm-t">How your project is qualified</title>'
        '<desc id="adm-d">Each project passes through the four parts of the test: precedent, domain intelligence, feasibility and a dry run. A project that passes is accepted, with terms agreed at stage eight; a project that fails is declined, and you receive the gap and what would close it, privately.</desc>'
        + style + defs + body + "</svg>"
    )


def blockchain():
    rnd = random.Random(13)
    parts = []
    for i in range(6):
        x = 40 + i * 200
        parts.append(
            f'<rect x="{x}" y="70" width="140" height="160" rx="6" fill="#0A0A0B" fill-opacity=".7" stroke="#C9A24B" stroke-opacity=".7"/>'
            f'<path d="M{x} 104H{x + 140}" stroke="#8A6A2F"/>'
            f'<text x="{x + 12}" y="92" fill="#E8C77A" font-family="ui-monospace,Menlo,monospace" font-size="11" letter-spacing="1">'
            f'#{21044910 + i}</text>'
            f'<text x="{x + 12}" y="122" fill="#8A6A2F" font-family="ui-monospace,Menlo,monospace" font-size="9">'
            f'PREV 0x{rnd.getrandbits(16):04x}..{rnd.getrandbits(8):02x}</text>'
        )
        for k in range(5):
            w = rnd.randint(50, 112)
            parts.append(f'<rect x="{x + 12}" y="{136 + k * 16}" width="{w}" height="7" rx="3" fill="#C9A24B" fill-opacity=".45"/>')
        parts.append(f'<path d="M{x + 140} 150H{x + 200}" stroke="#E8C77A" stroke-width="2" stroke-dasharray="6 4"/>'
                     f'<circle cx="{x + 170}" cy="150" r="5" fill="#F6E6B0"/>')
    one = "".join(parts)
    style = (
        "<style>.t{animation:tape 30s linear infinite}@keyframes tape{to{transform:translateX(-1200px)}}"
        ".k{animation:blink 2s ease-in-out infinite}@keyframes blink{0%,100%{stroke-opacity:.25}50%{stroke-opacity:1}}"
        + RM.format(sel=".t,.k") + "</style>"
    )
    guides = '<path d="M0 46H1200M0 254H1200" stroke="#8A6A2F" stroke-opacity=".22" stroke-dasharray="2 8"/>'
    tape = f'<g class="t">{one}<g transform="translate(1200 0)">{one}</g></g>'
    mint = ('<rect class="k" x="1030" y="60" width="160" height="180" rx="8" fill="none" stroke="#F6E6B0" stroke-width="2" stroke-dasharray="8 6"/>'
            '<text x="1110" y="276" text-anchor="middle" fill="#C9A24B" font-family="ui-monospace,Menlo,monospace" font-size="11" letter-spacing="2">SEALING</text>')
    return HEAD + style + guides + tape + mint + "</svg>"


for name, fn in [("cap-ai", ai), ("cap-software", software), ("cap-trading", trading), ("cap-enterprise", enterprise),
                 ("cap-blockchain", blockchain), ("admission", admission)]:
    svg = fn()
    (out / f"{name}.svg").write_text(svg + "\n")
    print(name, len(svg.encode()))
