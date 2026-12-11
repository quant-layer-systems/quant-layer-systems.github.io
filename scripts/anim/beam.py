"""Build the shared diagonal beam (media/derived/web/beam.webp) from the R2 diagonal-glow.png.

The source's own alpha gives the beam's shape; it is rebuilt as gold light on black
(the haze canvas adds it with "screen", so black is transparent): a wide glow, a warm
body, a pale halo and a near-white core, faded in from both corners.
Usage: python3 scripts/anim/beam.py <diagonal-glow.png> .
"""
import pathlib
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter

W, H = 1920, 1080
# Centre line measured from the source, as fractions of the height at x=0 and x=W.
# aristocrat.js uses the same two numbers to run its glint along the beam.
Y0, Y1 = 0.935, 0.03


def scale(im, k):
    return im.point(lambda v: min(255, int(v * k)))


def build(src):
    shape = src.getchannel("A").resize((W, H)).point(lambda v: min(255, v * 5))
    y0, y1 = Y0 * H, Y1 * H
    core = Image.new("L", (W, H), 0)
    slope = (y0 - y1) / W
    ImageDraw.Draw(core).line([(-40, y0 + 40 * slope), (W + 40, y1 - 40 * slope)], fill=255, width=4)
    layers = [
        (shape.filter(ImageFilter.GaussianBlur(70)), (150, 105, 35), 0.55),
        (shape.filter(ImageFilter.GaussianBlur(18)), (201, 150, 62), 0.45),
        (core.filter(ImageFilter.GaussianBlur(14)), (238, 200, 120), 0.9),
        (core.filter(ImageFilter.GaussianBlur(1.6)), (255, 244, 214), 1.0),
    ]
    out = Image.new("RGB", (W, H))
    for mask, rgb, k in layers:
        out = ImageChops.add(out, ImageChops.multiply(Image.new("RGB", (W, H), rgb), Image.merge("RGB", [scale(mask, k)] * 3)))
    fade = Image.linear_gradient("L").rotate(90).resize((W, H))
    ends = ImageChops.multiply(fade, fade.transpose(Image.FLIP_LEFT_RIGHT)).point(lambda v: min(255, v * 4))
    return ImageChops.multiply(out, Image.merge("RGB", [ends] * 3))


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[2]) / "media/derived/web/beam.webp"
    build(Image.open(sys.argv[1])).save(out, quality=82, method=6)
    print(out, out.stat().st_size, "bytes")
