"""Brand the mentorship media in the site's gold, keeping the originals intact.

Portrait: the photo is untouched; a gold halo and a fine gold rim are drawn from its
own silhouette (alpha) behind and around it.
CLX badge: the Microsoft logo keeps its own colours; only the white lettering is
re-lit with the site's gold gradient, and a soft gold glow sits behind it.
Usage: python3 scripts/anim/mentor_media.py <portrait.webp> <clx.webp> .
"""
import pathlib
import sys

from PIL import Image, ImageChops, ImageFilter

GOLD = [(138, 106, 47), (201, 162, 75), (232, 199, 122), (246, 230, 176)]


def tint(mask, rgb, k=1.0):
    """A solid colour layer whose alpha is the mask scaled by k."""
    layer = Image.new("RGBA", mask.size, rgb + (0,))
    layer.putalpha(mask.point(lambda v: min(255, int(v * k))))
    return layer


def portrait(src):
    im = src.convert("RGBA")
    pad = 60
    W, H = im.width + 2 * pad, im.height + pad
    a = Image.new("L", (W, H))
    a.paste(im.getchannel("A"), (pad, pad))
    out = Image.new("RGBA", (W, H))
    out.alpha_composite(tint(a.filter(ImageFilter.GaussianBlur(42)), GOLD[1], 0.75))
    out.alpha_composite(tint(a.filter(ImageFilter.GaussianBlur(12)), GOLD[2], 0.55))
    edge = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(5)), a)
    out.alpha_composite(tint(edge.filter(ImageFilter.GaussianBlur(1.2)), GOLD[3], 0.9))
    out.alpha_composite(im, (pad, pad))
    # Fade the cut-off at the bottom of the frame into the page.
    fade = Image.linear_gradient("L").resize((W, H)).point(lambda v: 255 if v < 200 else int(255 * (255 - v) / 55))
    out.putalpha(ImageChops.multiply(out.getchannel("A"), fade))
    return out


def clx(src):
    im = src.convert("RGBA")
    r, g, b, a = im.split()
    # Lettering is white-ish (low saturation, bright); the four logo tiles are saturated.
    sat = ImageChops.subtract(ImageChops.lighter(ImageChops.lighter(r, g), b), ImageChops.darker(ImageChops.darker(r, g), b))
    text = ImageChops.multiply(a, sat.point(lambda v: 255 if v < 40 else 0))
    text = ImageChops.multiply(text, r.point(lambda v: 255 if v > 150 else 0))
    grad = Image.linear_gradient("L").resize(im.size)
    stops = Image.merge("RGB", [grad.point(lambda v, c=c: int(GOLD[3][c] + (GOLD[1][c] - GOLD[3][c]) * v / 255)) for c in range(3)])
    gold = stops.convert("RGBA")
    gold.putalpha(text)
    pad = 40
    W, H = im.width + 2 * pad, im.height + 2 * pad
    out = Image.new("RGBA", (W, H))
    full = Image.new("L", (W, H))
    full.paste(a, (pad, pad))
    out.alpha_composite(tint(full.filter(ImageFilter.GaussianBlur(30)), GOLD[1], 0.35))
    logo = im.copy()
    logo.putalpha(ImageChops.subtract(a, text))
    out.alpha_composite(logo, (pad, pad))
    out.alpha_composite(gold, (pad, pad))
    return out


if __name__ == "__main__":
    web = pathlib.Path(sys.argv[3]) / "media/derived/web"
    for name, img in [("mentor-portrait", portrait(Image.open(sys.argv[1]))), ("clx-instructor", clx(Image.open(sys.argv[2])))]:
        p = web / f"{name}.webp"
        img.save(p, quality=84, method=6)
        print(p, img.size, p.stat().st_size, "bytes")
