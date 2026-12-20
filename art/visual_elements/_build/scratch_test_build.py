#!/usr/bin/env python3
"""NONO - visual elements 02 - scratch build test v1.

Built from the drawing method (references/drawing-method):
  stage 0 read -> gesture -> block-in -> construction -> masses -> contour -> ink -> fill -> correct.

Coordinate system: every view is its own group
    <g transform="translate(tx gy) scale(1 -1)">
so inside a view y is UP and y=0 is the ground line. All lengths are delivered px.
The sheet is 1920x1080. Figure height 500 px = 4.3 head units (head unit u = 116.3 px).

Marks are written one by one with their own numbers; the helpers only interpolate
(catmull through points I placed) or offset a polyline I placed (sliver / limb), never
generate a form I did not choose.
"""

import math

# ----------------------------------------------------------------------------
# palette (style bible tokens; shirt locked to the bible's worn cobalt)
# ----------------------------------------------------------------------------
INK = "#2A211A"
PAPER = "#EDE0C4"
SKIN = "#9C5B3C"
SKIN_D = "#6E3A24"
SKIN_L = "#BB7A52"
HAIR = "#2E2019"
HAIR_L = "#5A3B2A"
SHIRT = "#2F5D8A"
SHIRT_D = "#22466A"
SHIRT_L = "#4C7CA8"
TRIM = "#E3B23C"
TRIM_D = "#B6862B"
SHORTS = "#6E6353"
SHORTS_D = "#524A3F"
SHORTS_L = "#8B7E6D"
CHALK = "#F5F0E4"
WHITE = "#FBF7EC"
MOUTH = "#6B2A20"
TONGUE = "#B96A52"
BALL = "#D8C39A"
BALL_D = "#A88C60"

# ink tiers at sheet scale: silhouette > part > detail (2.4x span)
W_OUT = 4.4
W_MID = 3.0
W_DET = 1.8


def f(n):
    s = f"{n:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ----------------------------------------------------------------------------
# path helpers: catmull-rom through my points -> cubic bezier
# ----------------------------------------------------------------------------
def catmull(pts, closed=False, tension=1.0):
    n = len(pts)
    if n < 2:
        return ""

    def p(i):
        if closed:
            return pts[i % n]
        return pts[max(0, min(n - 1, i))]

    out = [f"M{f(pts[0][0])},{f(pts[0][1])}"]
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0, p1, p2, p3 = p(i - 1), p(i), p(i + 1), p(i + 2)
        c1 = (
            p1[0] + (p2[0] - p0[0]) / 6 * tension,
            p1[1] + (p2[1] - p0[1]) / 6 * tension,
        )
        c2 = (
            p2[0] - (p3[0] - p1[0]) / 6 * tension,
            p2[1] - (p3[1] - p1[1]) / 6 * tension,
        )
        out.append(
            f"C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}"
        )
    if closed:
        out.append("Z")
    return "".join(out)


def poly(pts, closed=False):
    s = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts)
    return s + (" Z" if closed else "")


def dpath(pts, closed=False, smooth=True):
    return catmull(pts, closed) if smooth else poly(pts, closed)


def shape(pts, fill, w=W_OUT, closed=True, smooth=True, stroke=INK, op=None):
    d = dpath(pts, closed, smooth)
    st = (
        (
            f' stroke="{stroke}" stroke-width="{f(w)}" stroke-linejoin="round" '
            f'stroke-linecap="round"'
        )
        if w
        else ""
    )
    o = f' opacity="{f(op)}"' if op is not None else ""
    return f'<path d="{d}" fill="{fill}"{st}{o}/>'


def shape_d(d, fill, w=W_OUT, stroke=INK):
    st = (
        (
            f' stroke="{stroke}" stroke-width="{f(w)}" stroke-linejoin="round" '
            f'stroke-linecap="round"'
        )
        if w
        else ""
    )
    return f'<path d="{d}" fill="{fill}"{st}/>'


def union(ds, fill, w=W_OUT):
    """Same-colour adjoining forms: one ink silhouette, then the fills. No seam."""
    ink = "".join(shape_d(d, INK, 2 * w) for d in ds)
    fl = "".join(f'<path d="{d}" fill="{fill}"/>' for d in ds)
    return ink + fl


def line(pts, w=W_DET, col=INK, smooth=True, dash=None):
    d = dpath(pts, False, smooth)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(w)}" '
        f'stroke-linecap="round" stroke-linejoin="round"{da}/>'
    )


def ell(cx, cy, rx, ry, fill, w=W_MID, rot=0, stroke=INK, op=None):
    st = f' stroke="{stroke}" stroke-width="{f(w)}"' if w else ""
    tf = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"' if rot else ""
    o = f' opacity="{f(op)}"' if op is not None else ""
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{st}{tf}{o}/>'


def resample(pts, step=2.0):
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        dist = math.hypot(dx, dy)
        k = max(1, int(dist / step))
        for i in range(1, k + 1):
            out.append((a[0] + dx * i / k, a[1] + dy * i / k))
    return out


def sliver(pts, w=1.8, col=INK, power=0.7):
    """A tapered mark: swells to w at the middle, ends in two points."""
    rs = resample(pts, 2.0)
    n = len(rs)
    if n < 3:
        return ""
    left, right = [], []
    for i, (x, y) in enumerate(rs):
        t = i / (n - 1)
        ww = w * (math.sin(math.pi * t) ** power)
        a = rs[max(0, i - 1)]
        b = rs[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        left.append((x + nx * ww / 2, y + ny * ww / 2))
        right.append((x - nx * ww / 2, y - ny * ww / 2))
    d = dpath(left + right[::-1], True, False)
    return f'<path d="{d}" fill="{col}"/>'


def limb_d(pts, ws):
    """Offset polyline with a per-station width -> closed d string."""
    seg = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    total = sum(seg) or 1
    rs, acc = [], 0.0
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        k = max(1, int(seg[i] / 1.5))
        for j in range(k):
            u = j / k
            rs.append(
                (
                    a[0] + (b[0] - a[0]) * u,
                    a[1] + (b[1] - a[1]) * u,
                    (acc + seg[i] * u) / total,
                )
            )
        acc += seg[i]
    rs.append((pts[-1][0], pts[-1][1], 1.0))

    def wid(t):
        x = t * (len(ws) - 1)
        i = min(int(x), len(ws) - 2)
        u = x - i
        return ws[i] * (1 - u) + ws[i + 1] * u

    left, right = [], []
    for i, (x, y, t) in enumerate(rs):
        a = rs[max(0, i - 1)]
        b = rs[min(len(rs) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        w = wid(t) / 2
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return dpath(left + right[::-1], True, False)


def limb(pts, ws, fill, w=W_MID):
    return shape_d(limb_d(pts, ws), fill, w)


# ----------------------------------------------------------------------------
# view container
# ----------------------------------------------------------------------------
class View:
    def __init__(self, tx, gy, name="", k=1.0):
        self.tx, self.gy, self.name, self.k = tx, gy, name, k
        self.items = []

    def add(self, *s):
        self.items.extend(s)

    def svg(self):
        inner = "".join(self.items)
        return (
            f'<g id="{self.name}" transform="translate({f(self.tx)} {f(self.gy)}) '
            f'scale({f(self.k)} {f(-self.k)})">{inner}</g>'
        )


TEXTS = []  # (x, y, size, text, anchor, weight) for the collision lint
TEXTS_SVG = []


def text(
    x, y, s, size=14, col=INK, anchor="start", weight="normal", family="Ubuntu", op=None
):
    TEXTS.append((x, y, size, s, anchor, weight))
    o = f' opacity="{f(op)}"' if op is not None else ""
    svg = (
        f'<text x="{f(x)}" y="{f(y)}" font-family="{family}" font-size="{f(size)}" '
        f'font-weight="{weight}" fill="{col}" text-anchor="{anchor}"{o}>{s}</text>'
    )
    TEXTS_SVG.append(svg)
    return svg


# ============================================================================
# FRONT VIEW  (500 px tall, ground y=0, y up)
# head unit: chin 384 -> hair top 500 = 116 px
# ============================================================================
def head_front(v, cx=0, features=True):
    face = [
        (cx + 0, 384),
        (cx - 11, 386),
        (cx - 24, 392),
        (cx - 32, 402),
        (cx - 38, 416),
        (cx - 40, 431),
        (cx - 39, 447),
        (cx - 35, 461),
        (cx - 28, 473),
        (cx - 15, 483),
        (cx + 0, 487),
        (cx + 15, 483),
        (cx + 28, 473),
        (cx + 35, 461),
        (cx + 39, 447),
        (cx + 40, 431),
        (cx + 38, 416),
        (cx + 32, 402),
        (cx + 24, 392),
        (cx + 11, 386),
    ]
    # ears behind the cheek edge
    v.add(ell(cx - 39, 431, 7.0, 11.0, SKIN, W_MID, rot=-8))
    v.add(ell(cx + 39, 431, 7.0, 11.0, SKIN, W_MID, rot=8))
    v.add(line([(cx - 42, 435), (cx - 38, 431), (cx - 41, 425)], W_DET))
    v.add(line([(cx + 42, 435), (cx + 38, 431), (cx + 41, 425)], W_DET))
    # face
    v.add(shape(face, SKIN, W_OUT))
    # shade: key top-right, so the left side and under-forms darken
    v.add(
        sliver(
            [(cx - 36, 450), (cx - 37.5, 436), (cx - 35, 419), (cx - 30, 404)],
            3.6,
            SKIN_D,
        )
    )
    v.add(sliver([(cx - 13, 390), (cx - 3, 388.5), (cx + 7, 390)], 2.2, SKIN_D))
    # ---- hair: dome + curl lobes unioned, then interior curls
    dome = [
        (cx - 46, 458),
        (cx - 49, 469),
        (cx - 46, 480),
        (cx - 38, 488),
        (cx - 26, 493),
        (cx - 12, 496),
        (cx + 3, 496),
        (cx + 17, 493),
        (cx + 30, 488),
        (cx + 41, 481),
        (cx + 47, 470),
        (cx + 46, 460),
        (cx + 38, 466),
        (cx + 30, 462),
        (cx + 21, 467),
        (cx + 12, 463),
        (cx + 3, 468),
        (cx - 7, 464),
        (cx - 16, 469),
        (cx - 25, 465),
        (cx - 34, 469),
        (cx - 42, 465),
    ]
    curls = [
        (cx - 45, 468, 7.5),
        (cx - 39, 479, 8.5),
        (cx - 27, 488, 9),
        (cx - 12, 491.5, 8.5),
        (cx + 3, 491, 9),
        (cx + 17, 490, 8.5),
        (cx + 30, 486, 8),
        (cx + 41, 477, 8),
        (cx + 45, 465, 7),
    ]
    ds = [dpath(dome, True)]
    for x, y, r in curls:
        ds.append(
            f"M{f(x - r)},{f(y)}a{f(r)},{f(r)} 0 1,0 {f(2 * r)},0a{f(r)},{f(r)} 0 1,0 {f(-2 * r)},0Z"
        )
    v.add(union(ds, HAIR, W_OUT))
    for pts in [
        [(cx - 38, 468), (cx - 33, 472), (cx - 29, 469)],
        [(cx - 26, 479), (cx - 20, 483), (cx - 15, 480)],
        [(cx - 8, 489), (cx - 1, 492), (cx + 6, 489)],
        [(cx + 12, 483), (cx + 19, 486), (cx + 25, 482)],
        [(cx + 30, 473), (cx + 36, 476), (cx + 39, 471)],
    ]:
        v.add(sliver(pts, 2.0, HAIR_L))
    v.add(sliver([(cx - 20, 492), (cx - 12, 495)], 2.2, "#C9A87A"))
    v.add(sliver([(cx + 22, 486), (cx + 29, 482)], 2.0, "#C9A87A"))
    # shadow of the hairline on the forehead
    v.add(
        sliver(
            [
                (cx - 33, 467),
                (cx - 16, 464),
                (cx + 2, 468),
                (cx + 20, 463),
                (cx + 36, 466),
            ],
            2.0,
            SKIN_D,
        )
    )
    if not features:
        return
    # ---- brows (thick tapered, one higher)
    v.add(sliver([(cx - 30, 450), (cx - 20, 454.5), (cx - 8.5, 452)], 5.0))
    v.add(sliver([(cx + 8.5, 455.5), (cx + 20, 457), (cx + 30, 451.5)], 4.6))

    def eye(ex, ey, flip=1, w=1.0):
        white = [
            (ex - 9.2 * w, ey + 1),
            (ex - 8.2 * w, ey + 8.2),
            (ex - 3 * w, ey + 11.8),
            (ex + 3 * w, ey + 11.4),
            (ex + 8.6 * w, ey + 7.6),
            (ex + 9.6 * w, ey + 0.5),
            (ex + 8.0 * w, ey - 7.2),
            (ex + 3 * w, ey - 10.0),
            (ex - 3 * w, ey - 9.8),
            (ex - 8.0 * w, ey - 6.6),
        ]
        return "".join(
            [
                shape(white, WHITE, W_MID),
                ell(ex + 0.4 * flip, ey - 0.4, 7.3, 8.0, "#4A2E1E", 0),
                ell(ex + 0.4 * flip, ey - 0.6, 3.6, 3.9, INK, 0),
                ell(ex + 2.8 * flip, ey + 3.6, 2.2, 2.3, WHITE, 0),
                ell(ex - 2.6 * flip, ey - 3.2, 0.9, 0.9, WHITE, 0),
                sliver(
                    [
                        (ex - 8.6, ey + 6.9),
                        (ex - 2, ey + 11.4),
                        (ex + 5, ey + 11.0),
                        (ex + 9.2, ey + 7.1),
                    ],
                    2.8,
                ),
                sliver(
                    [(ex - 7.8, ey - 7.6), (ex - 1, ey - 10.2), (ex + 5, ey - 9.2)], 1.3
                ),
            ]
        )

    v.add(eye(cx - 19.5, 437, flip=-1, w=1.03))
    v.add(eye(cx + 19.5, 436, flip=1))
    # ---- nose: bridge, ball, wings, nostrils
    v.add(sliver([(cx - 1.5, 447), (cx - 2.6, 431), (cx - 2, 421)], 1.6, SKIN_D))
    v.add(
        line(
            [
                (cx - 8, 419.5),
                (cx - 6.2, 414.5),
                (cx - 1, 412.8),
                (cx + 4.2, 414.2),
                (cx + 8, 418.5),
            ],
            W_DET,
        )
    )
    v.add(line([(cx - 8, 419.5), (cx - 9.8, 416.5), (cx - 7.8, 413)], W_DET))
    v.add(line([(cx + 8, 418.5), (cx + 9.8, 415.8), (cx + 7.6, 412.5)], W_DET))
    v.add(ell(cx - 4.7, 415.8, 1.7, 0.95, INK, 0))
    v.add(ell(cx + 4.7, 415.8, 1.7, 0.95, INK, 0))
    v.add(sliver([(cx - 2, 419.5), (cx + 1, 418.6)], 1.4, SKIN_L))
    # ---- mouth: warm closed smile with corner nodes and a lower-lip pillow
    v.add(
        sliver(
            [
                (cx - 12, 405.4),
                (cx - 5.5, 401.4),
                (cx + 0.5, 400.3),
                (cx + 6.5, 401.6),
                (cx + 12.5, 405.8),
            ],
            3.3,
            INK,
        )
    )
    v.add(ell(cx - 12.4, 405.7, 1.2, 1.2, INK, 0))
    v.add(ell(cx + 12.9, 406.1, 1.2, 1.2, INK, 0))
    v.add(sliver([(cx - 7.5, 396.6), (cx, 394.5), (cx + 7.5, 397)], 2.5, SKIN_L))
    v.add(sliver([(cx - 4, 390.5), (cx + 1, 389.5)], 1.5, SKIN_D))
    v.add(sliver([(cx - 13, 403.5), (cx - 15, 407)], 1.2, SKIN_D))
    v.add(sliver([(cx + 13, 404), (cx + 15.5, 407.5)], 1.2, SKIN_D))
    v.add(sliver([(cx - 28, 429), (cx - 24, 421), (cx - 19, 416)], 1.5, SKIN_D))


def neck_front(v, cx=0):
    v.add(
        shape(
            [
                (cx - 15, 398),
                (cx - 15.5, 386),
                (cx - 18, 374),
                (cx - 12, 368),
                (cx + 12, 368),
                (cx + 18, 374),
                (cx + 15.5, 386),
                (cx + 15, 398),
            ],
            SKIN,
            W_MID,
        )
    )
    v.add(sliver([(cx - 12, 394), (cx - 9, 385), (cx - 10, 375)], 2.4, SKIN_D))
    v.add(sliver([(cx + 8, 392), (cx + 11, 380), (cx + 10, 372)], 1.2, SKIN_L))


# ---- feet -------------------------------------------------------------------
FOOT_L_BASE = [
    (-13, 32), (-11.5, 25), (-10, 18), (-9, 13),
    (-8.5, 9),
    (-10, 5), (-12, 3.2),
    (-14.2, 5.6),
    (-16.5, 3.4),
    (-18.8, 6.0),
    (-21, 3.6),
    (-23.2, 6.2),
    (-25.4, 4.0),
    (-27.4, 6.6),
    (-29.6, 5.4),
    (-32, 8.5), (-33.5, 13), (-32.5, 19), (-30, 25.5), (-26, 30), (-19, 32.5),
]
FOOT_R_BASE = [
    (13, 32), (11.5, 25), (10, 18), (9, 13),
    (8.5, 9),
    (10.4, 5.2), (12.4, 3.4),
    (14.6, 5.8),
    (16.9, 3.6),
    (19.2, 6.2),
    (21.4, 3.8),
    (23.6, 6.4),
    (25.8, 4.2),
    (27.8, 6.8),
    (30.0, 5.6),
    (32.4, 8.9), (33.9, 13.4), (32.9, 19.4), (30.4, 25.9), (26.4, 30.2), (19, 32.7),
]


def sh(pts, dx=0, dy=0):
    """Translate points I chose (never mirrors, never generates a form)."""
    return [(x + dx, y + dy) for x, y in pts]


def circle_d(x, y, rx, ry):
    return (
        f"M{f(x - rx)},{f(y)}a{f(rx)},{f(ry)} 0 1,0 {f(2 * rx)},0"
        f"a{f(rx)},{f(ry)} 0 1,0 {f(-2 * rx)},0Z"
    )


def legs_front(v):
    # his right leg (viewer left) + his left leg, each unioned with its foot
    leg_l = limb_d(
        [
            (-20, 240),
            (-20.5, 205),
            (-21, 165),
            (-21, 132),
            (-22, 102),
            (-21, 62),
            (-20, 30),
        ],
        [28, 26, 22, 18.5, 23, 15, 11],
    )
    leg_r = limb_d(
        [(20, 238), (20.5, 203), (21, 163), (21, 136), (22, 106), (21.5, 64), (21, 30)],
        [27, 25, 21.5, 18, 22.5, 14.5, 11],
    )
    v.add(shape_d(leg_l, SKIN, W_MID))
    v.add(shape_d(leg_r, SKIN, W_MID))
    v.add(shape(FOOT_L_BASE, SKIN, W_DET, closed=False))
    v.add(shape(FOOT_R_BASE, SKIN, W_DET, closed=False))
    # knee caps, scar, shin highlights, shade
    v.add(line([(-27.5, 140), (-21, 136), (-15.5, 140)], 1.4, SKIN_D))
    v.add(line([(15.5, 144), (21, 140), (27.5, 144)], 1.4, SKIN_D))
    v.add(sliver([(-24, 128), (-21, 126.5)], 1.6, "#E8DCC0"))
    v.add(sliver([(-16, 102), (-15, 82), (-16, 56)], 2.0, SKIN_L))
    v.add(sliver([(16, 106), (15, 84), (16, 60)], 2.0, SKIN_L))
    v.add(sliver([(-27, 152), (-28, 117), (-27, 77), (-25, 42)], 2.2, SKIN_D))
    v.add(sliver([(27, 157), (28, 122), (27, 80), (25.5, 44)], 2.0, SKIN_D))
    # ankle bones
    v.add(ell(-26.2, 28.5, 2.1, 1.7, SKIN_L, 0))
    v.add(ell(26.2, 29.0, 2.1, 1.7, SKIN_L, 0))
    # foot details: toe separations, nails, arch shade, two chalk stripes each
    for x, y in [(-13.6, 6.4), (-17.8, 6.8), (-22.2, 7.0), (-26.5, 7.4)]:
        v.add(sliver([(x, y), (x + 0.4, y + 3.6)], 1.2))
    for x, y in [(14.0, 6.6), (18.2, 7.0), (22.6, 7.2), (26.9, 7.6)]:
        v.add(sliver([(x, y), (x - 0.4, y + 3.6)], 1.2))
    v.add(ell(-10.4, 6.2, 2.6, 1.9, SKIN_L, 0))
    v.add(ell(10.9, 6.4, 2.6, 1.9, SKIN_L, 0))
    v.add(ell(-17.2, 6.0, 1.7, 1.3, SKIN_L, 0))
    v.add(ell(17.6, 6.2, 1.7, 1.3, SKIN_L, 0))
    v.add(sliver([(-9.6, 12), (-10.6, 18), (-10.2, 24)], 1.8, SKIN_D))
    v.add(sliver([(9.6, 12.5), (10.6, 18.5), (10.2, 24.5)], 1.8, SKIN_D))
    # chalk stripes are cross-contours: they bow UP over the instep and drop down the sides
    v.add(line([(-29.5, 12.8), (-25, 15.8), (-20, 16.8), (-15, 15.6), (-11.6, 12.6)], 2.2, CHALK, dash="9 2 6 1.6 7"))
    v.add(line([(-28.6, 19.0), (-24, 21.8), (-19.5, 22.6), (-15, 21.4), (-12.2, 18.8)], 2.0, CHALK, dash="6 1.8 8 1.4 5"))
    v.add(line([(30.1, 13.0), (25.6, 16.0), (20.6, 17.0), (15.6, 15.8), (12.2, 12.8)], 2.2, CHALK, dash="8 2 7 1.6 6"))
    v.add(line([(29.2, 19.2), (24.6, 22.0), (20.1, 22.8), (15.6, 21.6), (12.8, 19.0)], 2.0, CHALK, dash="5 1.8 9 1.4 5"))
    for x, y in [(-26.2, 18.0), (-16.0, 18.4), (26.6, 18.2), (16.4, 18.6)]:
        v.add(ell(x, y, 0.8, 0.6, CHALK, 0))


def _stitches(v, a, b, n=5):
    for i in range(1, n + 1):
        t = i / (n + 1)
        x = a[0] + (b[0] - a[0]) * t
        y = a[1] + (b[1] - a[1]) * t
        v.add(
            line([(x - 1.4, y - 1.1), (x + 1.4, y + 1.1)], 0.9, SHORTS_D, smooth=False)
        )


def shorts_front(v):
    body = [
        (-37, 244),
        (-40, 228),
        (-41, 208),
        (-40, 188),
        (-38, 165),
        (-35, 144),
        (-24, 140.5),
        (-14, 145),
        (-8, 158),
        (-4, 170),
        (0, 176),
        (4, 170),
        (9, 156),
        (15, 146),
        (24, 143.5),
        (36, 141),
        (39, 162),
        (41, 188),
        (41.5, 212),
        (40.5, 231),
        (37, 244),
    ]
    v.add(shape(body, SHORTS, W_OUT))
    # leg-opening hems as cross-contours (two openings, different heights)
    v.add(line([(-35, 144), (-28, 139.6), (-20, 138.4), (-13.6, 142)], W_MID))
    v.add(line([(36, 141), (29, 138.2), (21, 139.0), (14.6, 144.6)], W_MID))
    v.add(
        sliver([(-34, 146.5), (-26, 142.5), (-18, 141.6), (-13, 144.6)], 1.6, SHORTS_D)
    )
    v.add(sliver([(35, 143.6), (28, 141.0), (21, 141.8), (15.4, 146.8)], 1.6, SHORTS_D))
    # patches with stitch dashes
    v.add(
        shape(
            [(-31, 176), (-17, 172), (-14, 183), (-28, 188)],
            SHORTS_L,
            W_DET,
            smooth=False,
        )
    )
    for a, b in [
        ((-30, 174), (-18, 170.6)),
        ((-31, 177), (-15, 185.4)),
        ((-17.6, 172.4), (-13.6, 182)),
    ]:
        _stitches(v, a, b)
    v.add(
        shape(
            [(17, 158), (29, 154.5), (31, 164), (19, 167.5)],
            SHORTS_D,
            W_DET,
            smooth=False,
        )
    )
    for a, b in [((18, 156.8), (29.6, 153.4)), ((30.4, 163.6), (18.6, 166.6))]:
        _stitches(v, a, b)
    # side seams and folds
    v.add(sliver([(-39, 220), (-38, 195), (-36.5, 170), (-34.5, 150)], 1.5, SHORTS_D))
    v.add(sliver([(40, 222), (39, 198), (37.5, 172), (35.5, 148)], 1.4, SHORTS_D))
    v.add(sliver([(1, 176), (-6, 166), (-10, 152)], 1.7, SHORTS_D))
    v.add(sliver([(1, 176), (9, 165), (13, 151)], 1.5, SHORTS_D))
    v.add(sliver([(-37, 215), (-31, 205), (-30, 192)], 1.6, SHORTS_D))
    v.add(sliver([(38, 218), (33, 207), (32, 194)], 1.5, SHORTS_D))
    v.add(sliver([(-36, 232), (-28, 228), (-20, 230)], 1.4, SHORTS_D))


# ---- hands ------------------------------------------------------------------
def hand_left_front(v):
    """His right hand (viewer's left), hanging. Back visible; thumb is medial (+x)."""
    arm = limb_d(
        [(-49, 344), (-53, 318), (-56, 292), (-58.5, 278), (-58, 252), (-60, 234)],
        [18.5, 16, 14, 13, 11.5, 10],
    )
    v.add(shape_d(arm, SKIN, W_MID))
    # palm + one finger band with a shallow scalloped edge (open at the wrist)
    hand = [
        (-67.6, 236),
        (-69.8, 228),
        (-70.6, 219),
        (-69.8, 211),
        (-69.4, 200),
        (-67.4, 202.5),
        (-65.0, 195.5),
        (-62.8, 198.5),
        (-60.2, 194),
        (-58.2, 197),
        (-55.6, 196),
        (-53.4, 205),
        (-51.0, 213),
        (-50.6, 224),
        (-52.0, 236),
    ]
    v.add(shape(hand, SKIN, 1.3, closed=False))
    # thumb: root left open so it grows out of the palm
    v.add(
        shape(
            [
                (-51.0, 225),
                (-47.6, 222),
                (-45.4, 215.5),
                (-45.6, 208.5),
                (-48.0, 205),
                (-50.2, 207.5),
                (-50.8, 214),
            ],
            SKIN,
            1.4,
            closed=False,
        )
    )
    # finger separations, knuckle shade, wrist crease
    for x, y in [(-67.4, 202.5), (-62.8, 198.5), (-58.2, 197)]:
        v.add(sliver([(x, y), (x + 0.3, y + 4.6)], 0.9))
    v.add(sliver([(-67.0, 208.5), (-62.0, 206.5), (-56.0, 207.5)], 0.8, SKIN_D))
    v.add(line([(-67.6, 232.5), (-60.0, 231.0), (-53.2, 232.8)], 0.9, SKIN_D))
    v.add(sliver([(-46.8, 219.0), (-46.4, 213.0), (-47.6, 208.2)], 0.9, SKIN_D))


def hand_right_front(v):
    """His left hand (viewer's right), hanging. Back visible; thumb is medial (-x)."""
    arm = limb_d(
        [(49, 342), (53, 316), (56, 290), (58.5, 276), (58, 250), (60, 232)],
        [18.5, 16, 14, 13, 11.5, 10],
    )
    v.add(shape_d(arm, SKIN, W_MID))
    hand = [
        (67.6, 234),
        (69.8, 226),
        (70.6, 217),
        (69.8, 209),
        (69.4, 198),
        (67.4, 200.5),
        (65.0, 193.5),
        (62.8, 196.5),
        (60.2, 192),
        (58.2, 195),
        (55.6, 194),
        (53.4, 203),
        (51.0, 211),
        (50.6, 222),
        (52.0, 234),
    ]
    v.add(shape(hand, SKIN, 1.3, closed=False))
    v.add(
        shape(
            [
                (50.8, 223),
                (47.4, 220),
                (45.2, 213.5),
                (45.4, 206.5),
                (47.8, 203),
                (50.0, 205.5),
                (50.6, 212),
            ],
            SKIN,
            1.4,
            closed=False,
        )
    )
    for x, y in [(67.4, 200.5), (62.8, 196.5), (58.2, 195)]:
        v.add(sliver([(x, y), (x - 0.3, y + 4.6)], 0.9))
    v.add(sliver([(67.0, 206.5), (62.0, 204.5), (56.0, 205.5)], 0.8, SKIN_D))
    v.add(line([(67.6, 230.5), (60.0, 229.0), (53.2, 230.8)], 0.9, SKIN_D))
    v.add(sliver([(46.8, 217.0), (46.4, 211.0), (47.6, 206.2)], 0.9, SKIN_D))


def shirt_front(v):
    body = [
        (-9, 371),
        (-30, 368),
        (-47, 362),
        (-60, 350),
        (-69, 334),
        (-70, 318),
        (-53, 312),
        (-47, 304),
        (-45, 290),
        (-44, 272),
        (-39, 252),
        (-40, 230),
        (-43, 212),
        (-30, 208),
        (-14, 206),
        (0, 205),
        (14, 207),
        (30, 209),
        (43, 214),
        (40, 232),
        (39, 254),
        (43, 274),
        (44, 292),
        (45, 304),
        (53, 310),
        (70, 316),
        (69, 332),
        (60, 348),
        (48, 360),
        (30, 366),
        (9, 371),
        (0, 362),
    ]
    v.add(shape(body, SHIRT, W_OUT))
    v.add(
        sliver(
            [(-48, 358), (-49, 330), (-48, 300), (-45, 270), (-42, 240)], 2.6, SHIRT_D
        )
    )
    v.add(sliver([(-64, 330), (-56, 324), (-49, 313)], 2.2, SHIRT_D))
    v.add(sliver([(-38, 250), (-30, 244), (-20, 246)], 1.6, SHIRT_D))
    v.add(sliver([(46, 306), (40, 290), (36, 274)], 1.6, SHIRT_D))
    v.add(sliver([(-36, 356), (-26, 352), (-16, 354)], 2.0, SHIRT_L))
    v.add(sliver([(10, 344), (22, 342), (33, 346)], 1.8, SHIRT_L))
    v.add(sliver([(-12, 226), (0, 224), (10, 227)], 1.6, SHIRT_L))
    v.add(sliver([(-45, 308), (-38, 292), (-33, 276)], 1.8, SHIRT_D))
    v.add(sliver([(-34, 214), (-24, 210), (-14, 212)], 1.5, SHIRT_D))
    v.add(sliver([(14, 210), (24, 207), (34, 210)], 1.4, SHIRT_D))
    # collar band (mustard trim)
    v.add(
        shape(
            [
                (-14, 373),
                (-7, 368),
                (0, 365.5),
                (7, 368),
                (14, 373),
                (13, 366.5),
                (6, 361.5),
                (0, 359.5),
                (-6, 361.5),
                (-13, 366.5),
            ],
            TRIM,
            W_MID,
        )
    )
    v.add(sliver([(-11, 369.5), (0, 363.5), (11, 369)], 1.3, TRIM_D))
    # sleeve cuff bands
    v.add(
        shape(
            [(-69.6, 320.5), (-53.2, 314.6), (-53.2, 309.0), (-69.0, 314.6)],
            TRIM,
            W_MID,
            smooth=False,
        )
    )
    v.add(
        shape(
            [(69.6, 318.5), (53.2, 312.6), (53.2, 307.0), (69.0, 312.6)],
            TRIM,
            W_MID,
            smooth=False,
        )
    )
    # small chest patch
    v.add(
        shape(
            [(-24, 306), (-12, 303), (-10.5, 313), (-22.5, 316)],
            TRIM,
            W_DET,
            smooth=False,
        )
    )
    v.add(line([(-22, 305), (-13, 302.6)], 0.9, TRIM_D, smooth=False))
    v.add(line([(-21.6, 314.4), (-11.4, 312)], 0.9, TRIM_D, smooth=False))
    # a faded repair on the hem
    v.add(
        shape(
            [(24, 212), (36, 214), (35, 220), (23, 218)], SHIRT_D, W_DET, smooth=False
        )
    )


def build_front(v):
    v.add(ell(-20, 2, 42, 7, "#B08A5E", 0, op=0.30))
    v.add(ell(21, 2, 40, 7, "#B08A5E", 0, op=0.30))
    legs_front(v)
    shorts_front(v)
    hand_left_front(v)
    hand_right_front(v)
    neck_front(v)
    shirt_front(v)
    head_front(v)


# ============================================================================
# SHEET
# ============================================================================
def sheet(body):
    texts = "\n".join(TEXTS_SVG)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
<defs>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.62" numOctaves="3" seed="11" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.16  0 0 0 0 0.12  0 0 0 0 0.08  0 0 0 0.55 0"/>
  </filter>
</defs>
<rect width="1920" height="1080" fill="{PAPER}"/>
{body}
<rect width="1920" height="1080" filter="url(#grain)" opacity="0.16"/>
{texts}
</svg>
'''


if __name__ == "__main__":
    v = View(290, 800, "front")
    build_front(v)
    body = v.svg()
    text(290, 838, "FRONT  ·  500 px  ·  4.3 heads", 15, anchor="middle")
    out = sheet(body)
    with open("02_nono_scratch_test_v1.svg", "w") as fh:
        fh.write(out)
    print("wrote svg", len(out))
