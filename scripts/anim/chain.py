import math, random
from common import W, H, G0, G1, G2, G3, n, floor, wrap

CX, CY = 640, 456          # podium centre
COIN = (640, 318, 112)     # coin centre and radius
ORBIT = (470, 168)         # block ring radii
ANGLES = [160, 203, 236, 304, 337, 20]
HASHES = ["0x9c41..e1", "0x3fa7..0b", "0xd208..7c", "0x51ee..a4", "0x0b93..f2", "0x7a6c..3e"]
CYCLE = 9.0
TAPE = 1720


def cube(x, y, a, cls, delay):
    b, h = a * .52, a * 1.08
    p = lambda pts: " ".join(f"{n(u)} {n(v)}" for u, v in pts)
    back = (f'<path d="M{n(x - a)} {n(y - b)}L{n(x)} {n(y - 2 * b)}L{n(x + a)} {n(y - b)}M{n(x)} {n(y - 2 * b)}V{n(y - 2 * b - h)}" '
            f'stroke="{G1}" stroke-opacity=".35" stroke-dasharray="3 4" fill="none"/>')
    left = p([(x - a, y - b - h), (x, y - h), (x, y), (x - a, y - b)])
    right = p([(x, y - h), (x + a, y - b - h), (x + a, y - b), (x, y)])
    top = p([(x, y - h), (x - a, y - b - h), (x, y - 2 * b - h), (x + a, y - b - h)])
    core = p([(x, y - h * .5 - b * .9), (x + a * .34, y - h * .5 - b * .4), (x, y - h * .5 + b * .1), (x - a * .34, y - h * .5 - b * .4)])
    st = f'style="animation-delay:{delay:.2f}s"'
    return (back +
            f'<g class="{cls}" {st}><polygon points="{left}" fill="{G2}" fill-opacity=".07" stroke="{G2}" stroke-width="1.5"/>'
            f'<polygon points="{right}" fill="{G1}" fill-opacity=".05" stroke="{G2}" stroke-width="1.5"/>'
            f'<polygon points="{top}" fill="{G3}" fill-opacity=".1" stroke="{G3}" stroke-width="1.5"/></g>'
            f'<polygon class="core" {st} points="{core}" fill="{G3}" fill-opacity=".85"/>')


def pedestal(x, y, a):
    rx, ry = a * 1.55, a * .5
    return (f'<path d="M{n(x - rx)} {n(y + 4)}v12A{n(rx)} {n(ry)} 0 0 0 {n(x + rx)} {n(y + 16)}v-12" fill="#0D0A05" stroke="{G0}"/>'
            f'<ellipse cx="{n(x)}" cy="{n(y + 4)}" rx="{n(rx)}" ry="{n(ry)}" fill="#1A140A" stroke="{G1}"/>'
            f'<ellipse cx="{n(x)}" cy="{n(y + 4)}" rx="{n(rx * .68)}" ry="{n(ry * .68)}" fill="none" stroke="{G0}" stroke-dasharray="2 5"/>')


def podium():
    out = ""
    for k, (rx, ry, y) in enumerate([(300, 74, 560), (246, 60, 522), (196, 48, 488), (150, 36, 458)]):
        out += (f'<path d="M{CX - rx} {y}v18A{rx} {ry} 0 0 0 {CX + rx} {y + 18}v-18" fill="#0D0A05" stroke="{G0}"/>'
                f'<ellipse class="tier" style="animation-delay:-{k * .7:.1f}s" cx="{CX}" cy="{y}" rx="{rx}" ry="{ry}" '
                f'fill="#17120A" stroke="{G1}" stroke-width="1.5"/>'
                f'<ellipse cx="{CX}" cy="{y}" rx="{rx - 16}" ry="{ry - 4}" fill="none" stroke="{G0}" stroke-dasharray="1 6 8 6"/>')
    out += f'<ellipse class="spot" cx="{CX}" cy="458" rx="54" ry="13" fill="url(#bc-coin)" fill-opacity=".8"/>'
    return out


def coin():
    x, y, r = COIN
    leaves = ""
    for k in range(44):
        a = 2 * math.pi * k / 44
        if 1.35 < a < 1.8:
            continue
        lx, ly = x + (r - 14) * math.cos(a), y + (r - 14) * math.sin(a)
        leaves += (f'<ellipse cx="{n(lx)}" cy="{n(ly)}" rx="5" ry="2" transform="rotate({n(math.degrees(a) + 90)} {n(lx)} {n(ly)})" '
                   f'fill="{G0}"/>')
    hexa = lambda rr, ox=0, oy=0: " ".join(
        f"{n(x + ox + rr * math.cos(math.pi / 6 + k * math.pi / 3))} {n(y + oy + rr * math.sin(math.pi / 6 + k * math.pi / 3))}" for k in range(6))
    em = (f'<polygon points="{hexa(52)}" fill="#3A2A10" stroke="{G3}" stroke-width="2"/>'
          f'<path d="M{x} {y}L{x} {y - 52}M{x} {y}L{n(x - 45)} {y + 26}M{x} {y}L{n(x + 45)} {y + 26}" stroke="{G3}" stroke-width="1.5"/>'
          f'<polygon points="{hexa(26, 0, -26)}" fill="{G2}" fill-opacity=".25" stroke="{G2}"/>'
          f'<polygon points="{hexa(26, -22, 13)}" fill="{G1}" fill-opacity=".25" stroke="{G2}"/>'
          f'<polygon points="{hexa(26, 22, 13)}" fill="{G0}" fill-opacity=".35" stroke="{G2}"/>'
          f'<polygon points="{hexa(12)}" fill="{G3}"/>')
    face = (f'<circle cx="{x - 12}" cy="{y + 2}" r="{r}" fill="#3A2A10" stroke="{G0}" stroke-width="2"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#bc-coin)" stroke="{G3}" stroke-width="3"/>'
            f'<circle cx="{x}" cy="{y}" r="{r - 26}" fill="none" stroke="{G1}" stroke-width="1.5"/>'
            f'<circle cx="{x}" cy="{y}" r="{r - 32}" fill="none" stroke="{G0}" stroke-dasharray="2 3 9 3"/>'
            + leaves + em +
            f'<g clip-path="url(#bc-clip)"><rect class="shine" x="{x - r - 120}" y="{y - r - 20}" width="44" height="{2 * r + 40}" '
            f'fill="{G3}" fill-opacity=".28" transform="rotate(18 {x} {y})"/></g>')
    beam = f'<rect x="{x - 3}" y="{y + r - 4}" width="6" height="{458 - y - r + 4}" fill="url(#bc-beam)"/>'
    return beam + f'<g class="flip">{face}</g>'


def build(animate=True):
    rnd = random.Random(11)
    x, y, r = COIN
    defs = (f'<radialGradient id="bc-coin" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="{G3}"/>'
            f'<stop offset=".45" stop-color="{G2}"/><stop offset=".8" stop-color="{G1}"/><stop offset="1" stop-color="{G0}"/></radialGradient>'
            f'<linearGradient id="bc-beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{G3}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{G3}"/></linearGradient>'
            f'<clipPath id="bc-clip"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>')
    body = floor(cy=600, op=".12")
    for k, (rx, ry) in enumerate([(610, 196), (520, 166), (380, 120)]):
        body += (f'<ellipse cx="{CX}" cy="520" rx="{rx}" ry="{ry}" fill="none" stroke="{G0}" stroke-opacity=".55"/>'
                 f'<ellipse class="orb" style="animation-delay:-{k * 2.3:.1f}s" cx="{CX}" cy="520" rx="{rx}" ry="{ry}" fill="none" '
                 f'stroke="{G3}" stroke-width="2" pathLength="100"/>')
    body += (f'<ellipse cx="{CX}" cy="520" rx="566" ry="181" fill="none" stroke="{G1}" stroke-opacity=".35" '
             f'stroke-width="7" stroke-dasharray="1 3 2 2 4 3"/>')
    for _ in range(46):
        sx, sy = rnd.uniform(20, W - 20), rnd.uniform(16, 420)
        body += (f'<circle class="spk" style="animation-delay:-{rnd.uniform(0, 4):.1f}s" cx="{n(sx)}" cy="{n(sy)}" '
                 f'r="{rnd.choice([1, 1, 1.5, 2])}" fill="{G3}"/>')
    pos = []
    for t in ANGLES:
        a = math.radians(t)
        px, py = CX + ORBIT[0] * math.cos(a), CY + ORBIT[1] * math.sin(a)
        pos.append((px, py, 30 + 9 * math.sin(a)))
    links = ""
    for i, ((x1, y1, a1), (x2, y2, a2)) in enumerate(zip(pos, pos[1:])):
        d = f"M{n(x1)} {n(y1 - a1 * 1.3)}L{n(x2)} {n(y2 - a2 * 1.3)}"
        links += (f'<path d="{d}" stroke="{G1}" stroke-opacity=".5" stroke-width="2"/>'
                  f'<path class="pk" style="animation-delay:{(i + 1) * CYCLE / 6 - .6:.2f}s" d="{d}" stroke="{G3}" stroke-width="3" '
                  f'stroke-linecap="round" pathLength="100" stroke-dasharray="8 100"/>')
    spokes = "".join(f'<path d="M{n(px)} {n(py)}L{CX} {CY + 10}" stroke="{G0}" stroke-opacity=".35" stroke-dasharray="2 6"/>'
                     for px, py, _ in pos)
    back = [i for i, (_, py, _) in enumerate(pos) if py < CY]
    front = [i for i in range(len(pos)) if i not in back]

    def node(i):
        px, py, a = pos[i]
        d = i * CYCLE / 6
        return (pedestal(px, py, a) + cube(px, py, a, "blk", d) +
                f'<text class="hx" style="animation-delay:{d:.2f}s" x="{n(px)}" y="{n(py - a * 2.5 if py < CY else py + a * 1.25)}" text-anchor="middle" '
                f'font-family="ui-monospace,Menlo,monospace" font-size="13" letter-spacing="1" fill="{G2}">{HASHES[i]}</text>')

    body += spokes + links + "".join(node(i) for i in back) + podium() + coin() + "".join(node(i) for i in front)

    mono = 'font-family="ui-monospace,Menlo,monospace" letter-spacing="3"'
    body += f'<text x="64" y="84" {mono} font-size="15" fill="{G1}">MEMPOOL</text><path d="M64 96H230" stroke="{G0}"/>'
    for k in range(5):
        body += (f'<g class="tx" style="animation-delay:-{k * 1.1:.1f}s"><rect x="64" y="{108 + k * 22}" width="{90 + (k * 37) % 70}" '
                 f'height="12" rx="2" fill="{G2}" fill-opacity=".5"/>'
                 f'<rect x="{168 + (k * 37) % 70 - 6}" y="{108 + k * 22}" width="40" height="12" rx="2" fill="{G0}" fill-opacity=".6"/></g>')
    body += f'<text x="1216" y="84" {mono} font-size="15" fill="{G1}" text-anchor="end">FINALITY</text><path d="M1050 96H1216" stroke="{G0}"/>'
    for k in range(12):
        body += (f'<path class="pip" style="animation-delay:{k * CYCLE / 12:.2f}s" d="M{1060 + k * 13} 116l5 6-5 6-5-6z" '
                 f'fill="{G3}" stroke="{G2}"/>')
    body += f'<text x="1216" y="150" {mono} font-size="12" fill="{G0}" text-anchor="end">12 / 12 CONFIRMED</text>'
    tape = ("SETTLED  USDC 12,400.00  INVOICE 0412    GAS 0.0021 GWEI    EPOCH 318 044 FINALISED    "
            "SAFE 3/5 SIGNED    PAYOUT BATCH 64 TX    ORACLE ETH/USD UPDATED    ")
    body += (f'<rect y="664" width="{W}" height="34" fill="#050505" fill-opacity=".8"/><path d="M0 664H{W}M0 698H{W}" stroke="{G0}"/>'
             f'<g class="tape">' + "".join(
                 f'<text x="{k * TAPE}" y="686" {mono} font-size="13" fill="{G2}" textLength="{TAPE}" lengthAdjust="spacing">{tape}</text>'
                 for k in range(2)) + '</g>')
    style = ("@keyframes orb{to{stroke-dashoffset:-100}}.orb{stroke-dasharray:6 94;animation:orb 14s linear infinite}"
             "@keyframes spk{0%,100%{opacity:.15}50%{opacity:1}}.spk{animation:spk 4s ease-in-out infinite}"
             f"@keyframes blk{{0%,100%{{opacity:.55}}6%,20%{{opacity:1;filter:drop-shadow(0 0 6px {G3})}}}}"
             f".blk{{animation:blk {CYCLE}s ease-out infinite}}"
             f"@keyframes core{{0%,100%{{fill-opacity:.2}}6%,30%{{fill-opacity:1}}}}.core{{animation:core {CYCLE}s ease-out infinite}}"
             f"@keyframes hx{{0%,100%{{opacity:.25}}6%,30%{{opacity:1}}}}.hx{{animation:hx {CYCLE}s ease-out infinite}}"
             f"@keyframes pk{{0%{{stroke-dashoffset:8}}12%,100%{{stroke-dashoffset:-100}}}}.pk{{animation:pk {CYCLE}s linear infinite}}"
             "@keyframes flip{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.62)}}"
             ".flip{transform-box:fill-box;transform-origin:center;animation:flip 10s ease-in-out infinite}"
             "@keyframes shine{0%,40%{transform:translateX(0)}70%,100%{transform:translateX(330px)}}"
             ".shine{animation:shine 5s ease-in-out infinite}"
             "@keyframes tier{0%,100%{stroke-opacity:.45}50%{stroke-opacity:1}}.tier{animation:tier 4s ease-in-out infinite}"
             "@keyframes spot{0%,100%{fill-opacity:.5}50%{fill-opacity:1}}.spot{animation:spot 3s ease-in-out infinite}"
             "@keyframes tx{0%{transform:translateY(0);opacity:1}80%{opacity:1}100%{transform:translateY(-22px);opacity:0}}"
             ".tx{animation:tx 1.1s linear infinite}"
             f"@keyframes pip{{0%,4%{{fill-opacity:.1}}8%,92%{{fill-opacity:1}}100%{{fill-opacity:.1}}}}.pip{{animation:pip {CYCLE}s linear infinite}}"
             f"@keyframes tape{{to{{transform:translateX(-{TAPE}px)}}}}.tape{{animation:tape 40s linear infinite}}") if animate else ""
    return wrap("Settlement ledger",
                "A gold coin stands on a stepped podium inside orbit rings; glass blocks on pedestals seal one after another "
                "along the chain while a mempool drains, finality pips fill and a settlement ticker scrolls.",
                "bc", defs, body, style)
