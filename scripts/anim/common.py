import math

W, H = 1280, 714
G0, G1, G2, G3 = "#8A6A2F", "#C9A24B", "#E8C77A", "#F6E6B0"


def n(v):
    return str(int(round(v)))


def rot(p, ax, ay, az=0.0):
    x, y, z = p
    c, s = math.cos(ax), math.sin(ax)
    y, z = y * c - z * s, y * s + z * c
    c, s = math.cos(ay), math.sin(ay)
    x, z = x * c + z * s, -x * s + z * c
    c, s = math.cos(az), math.sin(az)
    x, y = x * c - y * s, x * s + y * c
    return (x, y, z)


def proj(p, cx=W / 2, cy=H / 2, f=1100.0, d=1100.0):
    x, y, z = p
    k = f / (d + z)
    return (cx + x * k, cy + y * k)


def poly(pts, close=False):
    s = "M" + " ".join(f"{n(x)} {n(y)}" for x, y in pts)
    return s + ("Z" if close else "")


def morph(pid, frames, dur):
    vals = ";".join(frames + [frames[0]])
    return (f'<path id="{pid}" d="{frames[0]}"><animate attributeName="d" dur="{dur}s" '
            f'repeatCount="indefinite" values="{vals}"/></path>')


def still(pid, frames, dur=0):
    return f'<path id="{pid}" d="{frames[0]}"/>'


def head(title, desc, uid):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="{uid}-t {uid}-d">'
            f'<title id="{uid}-t">{title}</title><desc id="{uid}-d">{desc}</desc>')


def backdrop(uid):
    return (f'<radialGradient id="{uid}-bg" cx="50%" cy="45%" r="70%">'
            f'<stop offset="0" stop-color="#17120A"/><stop offset=".55" stop-color="#0A0A0B"/>'
            f'<stop offset="1" stop-color="#050505"/></radialGradient>'
            f'<linearGradient id="{uid}-au" gradientUnits="userSpaceOnUse" x1="340" y1="60" x2="940" y2="640">'
            f'<stop offset="0" stop-color="{G3}"/><stop offset=".45" stop-color="{G1}"/>'
            f'<stop offset="1" stop-color="{G0}"/></linearGradient>')


def bgrect(uid):
    return f'<rect width="{W}" height="{H}" fill="url(#{uid}-bg)"/>'


def floor(cy=560, rows=9, cols=17, op=".16"):
    """Perspective grid floor receding to a horizon."""
    d = []
    hz = cy - 170
    for i in range(rows):
        t = (i / (rows - 1)) ** 1.9
        y = hz + (H - hz) * t
        d.append(f"M0 {n(y)}H{W}")
    for j in range(cols):
        u = (j / (cols - 1) - 0.5) * 2
        d.append(f"M{n(W / 2 + u * 120)} {n(hz)}L{n(W / 2 + u * 1500)} {H}")
    return f'<path d="{"".join(d)}" fill="none" stroke="{G0}" stroke-opacity="{op}"/>'


def wrap(title, desc, uid, defs, body, style=""):
    st = f"<style>{style}</style>" if style else ""
    return head(title, desc, uid) + st + "<defs>" + backdrop(uid) + defs + "</defs>" + bgrect(uid) + body + "</svg>"
