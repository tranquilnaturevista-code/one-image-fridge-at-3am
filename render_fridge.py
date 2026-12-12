"""Draw the entry image: the fridge at 3 a.m.

One frame, one joke: a slice of cake tiptoes away with a tiny suitcase,
sneaking past the milk carton who is supposed to be standing guard but
has fallen asleep on duty, flashlight drooping. A wall clock shows
3:00. No words carry the joke.

Drawn with Pillow at 2x and downscaled to 1024x1024 for clean edges.
Deterministic: no randomness, no network, no timestamps.
Run locally to (re)create entry.png next to this file.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2                      # supersample factor
W = 1024 * S
INK = (16, 28, 58)         # deep navy outline
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def sc(box):
    return [v * S for v in box]


def pts(points):
    return [(x * S, y * S) for x, y in points]


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(size, top, bottom):
    img = Image.new("RGB", size)
    d = ImageDraw.Draw(img)
    for y in range(size[1]):
        d.line([(0, y), (size[0], y)], fill=lerp(top, bottom, y / size[1]))
    return img


def glow_layer(center, radius, color, alpha):
    layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = center[0] * S, center[1] * S
    r = radius * S
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (alpha,))
    return layer.filter(ImageFilter.GaussianBlur(60 * S))


def thick_line(d, points, fill, width):
    d.line(pts(points), fill=fill, width=width * S, joint="curve")
    for x, y in (points[0], points[-1]):
        r = width * S / 2
        d.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=fill)


def eye(d, cx, cy, r, look=0):
    d.ellipse(sc([cx - r, cy - r, cx + r, cy + r]), fill=(255, 255, 255),
              outline=INK, width=5 * S)
    pr = r * 0.45
    px, py = cx + look, cy + 2
    d.ellipse(sc([px - pr, py - pr, px + pr, py + pr]), fill=INK)
    hr = pr * 0.35
    d.ellipse(sc([px - pr * 0.5 - hr, py - pr * 0.6 - hr,
                  px - pr * 0.5 + hr, py - pr * 0.6 + hr]),
              fill=(255, 255, 255))


def draw():
    img = vertical_gradient((W, W), (10, 16, 46), (4, 8, 28)).convert("RGBA")
    d = ImageDraw.Draw(img, "RGBA")

    # ---- fridge interior -------------------------------------------------
    d.rounded_rectangle(sc([58, 42, 966, 982]), radius=42 * S,
                        fill=(150, 196, 220), outline=(226, 244, 250),
                        width=10 * S)
    inner = vertical_gradient((872 * S, 904 * S), (128, 182, 212),
                              (52, 92, 138)).convert("RGBA")
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).rounded_rectangle(sc([76, 60, 948, 964]),
                                           radius=34 * S, fill=255)
    img.paste(inner, (76 * S, 60 * S), mask.crop((76 * S, 60 * S,
                                                  948 * S, 964 * S)))
    d = ImageDraw.Draw(img, "RGBA")

    # bulb glow from the top
    img.alpha_composite(glow_layer((512, 110), 430, (255, 244, 190), 120))
    img.alpha_composite(glow_layer((512, 470), 560, (170, 220, 245), 55))
    d = ImageDraw.Draw(img, "RGBA")

    # top shelf with dim jars and a carton of watching eggs
    d.rectangle(sc([76, 252, 948, 272]), fill=(210, 236, 246),
                outline=INK, width=4 * S)
    for x, w, h, c in [(120, 58, 96, (120, 160, 140)), (196, 46, 74, (170, 120, 90)),
                       (692, 52, 88, (140, 130, 180))]:
        d.rounded_rectangle(sc([x, 252 - h, x + w, 252]), radius=10 * S,
                            fill=c + (200,), outline=INK, width=4 * S)
        d.rectangle(sc([x + 4, 252 - h - 14, x + w - 4, 252 - h + 4]),
                    fill=(70, 90, 120), outline=INK, width=3 * S)
    # egg carton, eggs peeking over the rim
    for i, ex in enumerate((392, 452, 512)):
        d.ellipse(sc([ex - 27, 156, ex + 27, 252]), fill=(250, 240, 220),
                  outline=INK, width=4 * S)
        eye(d, ex - 10, 196, 8, look=3)
        eye(d, ex + 12, 196, 8, look=3)
    d.polygon(pts([(348, 252), (362, 222), (554, 222), (568, 252)]),
              fill=(196, 150, 104), outline=INK, width=4 * S)

    # wall clock: 3:00
    cx, cy, r = 862, 158, 56
    d.ellipse(sc([cx - r, cy - r, cx + r, cy + r]), fill=(252, 250, 240),
              outline=INK, width=7 * S)
    for ang in range(0, 360, 90):
        a = math.radians(ang)
        d.ellipse(sc([cx + 42 * math.sin(a) - 5, cy - 42 * math.cos(a) - 5,
                      cx + 42 * math.sin(a) + 5, cy - 42 * math.cos(a) + 5]),
                  fill=INK)
    thick_line(d, [(cx, cy), (cx, cy - 36)], INK, 8)          # minute hand up
    thick_line(d, [(cx, cy), (cx + 30, cy)], (214, 48, 70), 9)  # hour hand at 3
    d.ellipse(sc([cx - 7, cy - 7, cx + 7, cy + 7]), fill=INK)

    # bulb
    d.ellipse(sc([486, 66, 538, 118]), fill=(255, 246, 190), outline=INK,
              width=5 * S)
    d.rectangle(sc([500, 52, 524, 70]), fill=(90, 110, 140), outline=INK,
                width=4 * S)

    # main shelf the characters stand on
    d.rectangle(sc([76, 788, 948, 824]), fill=(216, 240, 248), outline=INK,
                width=5 * S)
    d.rectangle(sc([76, 824, 948, 964]), fill=(70, 108, 150))
    # crisper drawer below, vegetables asleep inside
    d.rounded_rectangle(sc([120, 848, 904, 950]), radius=18 * S,
                        fill=(86, 128, 164, 235), outline=INK, width=5 * S)
    d.rounded_rectangle(sc([452, 862, 572, 882]), radius=9 * S,
                        fill=(60, 96, 132), outline=INK, width=4 * S)
    # broccoli tree and a carrot, dim behind the drawer front
    d.rectangle(sc([238, 916, 262, 946]), fill=(70, 120, 80, 220))
    for bx, by, br in [(214, 902, 30), (252, 886, 34), (290, 902, 30)]:
        d.ellipse(sc([bx - br, by - br, bx + br, by + br]),
                  fill=(56, 140, 84, 220))
    d.polygon(pts([(640, 946), (700, 892), (736, 906), (690, 946)]),
              fill=(226, 126, 52, 220))
    thick_line(d, [(712, 898), (738, 866)], (70, 150, 90, 220), 9)
    thick_line(d, [(722, 902), (762, 878)], (70, 150, 90, 220), 9)

    # floor shadows
    for box in ([168, 768, 470, 806], [560, 764, 940, 808]):
        sh = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse(sc(box), fill=(10, 30, 60, 110))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10 * S)))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- the milk carton, asleep on guard duty ---------------------------
    # legs and shoes
    thick_line(d, [(258, 742), (252, 782)], INK, 17)
    thick_line(d, [(372, 742), (380, 782)], INK, 17)
    d.rounded_rectangle(sc([206, 772, 292, 800]), radius=13 * S,
                        fill=(40, 90, 190), outline=INK, width=5 * S)
    d.rounded_rectangle(sc([338, 772, 424, 800]), radius=13 * S,
                        fill=(40, 90, 190), outline=INK, width=5 * S)
    # body
    d.rounded_rectangle(sc([186, 356, 448, 756]), radius=18 * S,
                        fill=(250, 251, 252), outline=INK, width=8 * S)
    # gable top
    d.polygon(pts([(186, 372), (258, 282), (376, 282), (448, 372)]),
              fill=(226, 240, 250), outline=INK, width=8 * S)
    d.polygon(pts([(258, 282), (376, 282), (376, 318), (258, 318)]),
              fill=(70, 140, 220), outline=INK, width=6 * S)
    thick_line(d, [(317, 318), (317, 372)], (160, 190, 215), 6)
    # blue band with a white drop, no words
    d.rectangle(sc([194, 648, 440, 748]), fill=(52, 120, 215))
    d.polygon(pts([(317, 668), (348, 706), (317, 732), (286, 706)]),
              fill=(240, 248, 255))
    d.ellipse(sc([292, 692, 342, 734]), fill=(240, 248, 255))
    # sleepy face: closed eyes, small open mouth, cheeks
    for ex in (262, 372):
        d.arc(sc([ex - 34, 446, ex + 34, 498]), start=15, end=165,
              fill=INK, width=9 * S)
    d.ellipse(sc([300, 522, 334, 562]), fill=(120, 60, 70), outline=INK,
              width=5 * S)
    for chx in (222, 412):
        d.ellipse(sc([chx - 26, 500, chx + 26, 536]),
                   fill=(248, 170, 180, 170))
    # gold guard badge on the chest
    star = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = 26 if i % 2 == 0 else 11
        star.append((398 + rad * math.cos(ang), 432 + rad * math.sin(ang)))
    d.polygon(pts(star), fill=(250, 196, 60), outline=INK, width=4 * S)
    # drooping arm with the flashlight, beam sagging to the floor
    thick_line(d, [(438, 560), (508, 648)], INK, 20)
    beam = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon(pts([(540, 676), (640, 800), (470, 806)]),
               fill=(255, 238, 160, 150))
    bd.ellipse(sc([462, 776, 648, 818]), fill=(255, 238, 160, 175))
    img.alpha_composite(beam.filter(ImageFilter.GaussianBlur(7 * S)))
    d = ImageDraw.Draw(img, "RGBA")
    d.polygon(pts([(492, 628), (540, 656), (528, 692), (484, 664)]),
              fill=(245, 180, 40), outline=INK, width=6 * S)
    d.polygon(pts([(528, 650), (556, 666), (544, 700), (520, 688)]),
              fill=(255, 240, 180), outline=INK, width=5 * S)
    # other arm hanging limp
    thick_line(d, [(196, 560), (150, 664)], INK, 20)
    d.ellipse(sc([132, 652, 172, 692]), fill=(250, 251, 252), outline=INK,
              width=5 * S)
    # Zzz drifting up
    for i, (zx, zy, size) in enumerate([(458, 438, 40), (498, 384, 54),
                                        (546, 316, 70)]):
        font = ImageFont.truetype(FONT, size * S)
        d.text((zx * S, zy * S), "Z", font=font, fill=(210, 235, 255),
               stroke_width=3 * S, stroke_fill=INK)

    # ---- the cake slice, sneaking off with a suitcase --------------------
    cake = [(578, 742), (884, 742), (884, 452), (578, 640)]
    # tiptoe legs first (behind the body bottom edge)
    thick_line(d, [(672, 736), (652, 776)], INK, 15)
    thick_line(d, [(812, 736), (838, 764)], INK, 15)
    d.rounded_rectangle(sc([606, 768, 686, 794]), radius=12 * S,
                        fill=(214, 48, 70), outline=INK, width=5 * S)
    d.polygon(pts([(820, 752), (884, 776), (876, 798), (814, 778)]),
              fill=(214, 48, 70), outline=INK, width=5 * S)
    # layered body via a mask so stripes stay inside the wedge
    layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rectangle(sc([560, 430, 900, 742]), fill=(255, 226, 170, 255))
    ld.rectangle(sc([560, 598, 900, 640]), fill=(244, 140, 170, 255))
    ld.rectangle(sc([560, 682, 900, 716]), fill=(244, 140, 170, 255))
    for sx in range(600, 890, 46):  # sprinkles in the sponge
        ld.ellipse(sc([sx, 548 + (sx % 3) * 9, sx + 16, 560 + (sx % 3) * 9]),
                   fill=(90, 180, 220, 255))
    cmask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(cmask).polygon(pts(cake), fill=255)
    img.paste(layer, (0, 0), cmask)
    d = ImageDraw.Draw(img, "RGBA")
    d.polygon(pts(cake), outline=INK, width=8 * S)
    # pink frosting along the sloping top, with drips
    thick_line(d, [(578, 640), (884, 452)], (248, 110, 160), 44)
    for t in (0.14, 0.34, 0.54, 0.74, 0.92):
        x = 578 + (884 - 578) * t
        y = 640 + (452 - 640) * t + 26
        d.ellipse(sc([x - 17, y - 8, x + 17, y + 38]), fill=(248, 110, 160))
    d.line(pts([(578, 640), (884, 452)]), fill=INK, width=4 * S)
    # cherry on top
    thick_line(d, [(846, 436), (884, 392)], (70, 130, 60), 8)
    d.ellipse(sc([812, 404, 884, 476]), fill=(222, 36, 64), outline=INK,
              width=6 * S)
    d.ellipse(sc([830, 420, 852, 442]), fill=(255, 190, 200))
    # nervous face, eyes locked on the sleeping guard
    eye(d, 706, 618, 27, look=-11)
    eye(d, 778, 618, 27, look=-11)
    d.arc(sc([716, 656, 768, 700]), start=200, end=340, fill=INK, width=8 * S)
    for chx in (656, 828):
        d.ellipse(sc([chx - 24, 648, chx + 24, 682]),
                   fill=(248, 150, 160, 160))
    # sweat drop flying off
    d.polygon(pts([(640, 520), (664, 566), (616, 566)]), fill=(140, 210, 250),
              outline=INK, width=4 * S)
    d.ellipse(sc([618, 548, 662, 584]), fill=(140, 210, 250), outline=INK,
              width=4 * S)
    # suitcase in the other hand
    thick_line(d, [(868, 660), (894, 686)], INK, 17)
    d.rounded_rectangle(sc([826, 686, 944, 796]), radius=14 * S,
                        fill=(150, 96, 52), outline=INK, width=7 * S)
    d.rectangle(sc([826, 732, 944, 752]), fill=(110, 66, 34))
    d.arc(sc([862, 660, 912, 700]), start=180, end=360, fill=INK, width=9 * S)
    for sx, sy, c in [(852, 710, (90, 200, 230)), (918, 772, (250, 210, 80)),
                      (856, 772, (240, 130, 170))]:
        d.ellipse(sc([sx - 11, sy - 11, sx + 11, sy + 11]), fill=c,
                  outline=INK, width=3 * S)
    # crumb trail behind the escape
    for cxr, cyr, r in [(540, 786, 9), (500, 796, 7), (462, 788, 6),
                        (588, 798, 6)]:
        d.ellipse(sc([cxr - r, cyr - r, cxr + r, cyr + r]),
                  fill=(232, 190, 120), outline=INK, width=3 * S)

    # vignette: night pressing in at the corners
    vig = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.rectangle([0, 0, W, W], fill=(4, 8, 30, 150))
    vd.ellipse(sc([-180, -140, 1204, 1160]), fill=(0, 0, 0, 0))
    img.alpha_composite(vig.filter(ImageFilter.GaussianBlur(90 * S)))

    return img.convert("RGB").resize((1024, 1024), Image.LANCZOS)


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "entry.png"
    draw().save(out, "PNG", optimize=True)
    print("wrote", out, out.stat().st_size, "bytes")
