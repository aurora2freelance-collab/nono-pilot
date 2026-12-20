#!/usr/bin/env python3
"""NONO scratch test - extra views (3/4, action, expressions).

Imports the helpers and palette from scratch_test_build.py. Every view keeps the
same head unit (116 px, chin 384 -> hair top 500) so all figures share one scale.
"""

import math

from scratch_test_build import *  # noqa: F401,F403 - helpers, palette, View, text
from scratch_test_build import _stitches


# ============================================================================
# 3/4 HEAD  (turned ~30 deg to the viewer's right = his left)
# ============================================================================
def head_34(v, cx=0, look=0):
    face = [
        (cx + 4, 384),
        (cx - 14, 388),
        (cx - 25, 396),
        (cx - 31, 408),
        (cx - 34, 424),
        (cx - 34, 440),
        (cx - 30, 456),
        (cx - 24, 470),
        (cx - 14, 482),
        (cx - 2, 487),
        (cx + 12, 484),
        (cx + 24, 476),
        (cx + 33, 462),
        (cx + 38, 446),
        (cx + 40, 428),
        (cx + 38, 412),
        (cx + 32, 398),
        (cx + 20, 388),
    ]
    # neck (behind the jaw and the collar)
    v.add(
        shape(
            [(cx - 12, 400), (cx - 13, 386), (cx - 16, 372), (cx - 10, 365),
             (cx + 12, 365), (cx + 18, 372), (cx + 16, 386), (cx + 14, 400)],
            SKIN,
            W_MID,
        )
    )
    v.add(sliver([(cx - 11, 396), (cx - 8, 384), (cx - 9, 372)], 2.2, SKIN_D))
    # near ear only
    v.add(ell(cx + 38, 430, 6.5, 10.5, SKIN, W_MID, rot=12))
    v.add(line([(cx + 42, 434), (cx + 38, 430), (cx + 41, 424)], W_DET))
    v.add(shape(face, SKIN, W_OUT))
    # far side away from the key
    v.add(
        sliver(
            [(cx - 34, 450), (cx - 35.5, 436), (cx - 33, 420), (cx - 28, 405)],
            3.6,
            SKIN_D,
        )
    )
    v.add(sliver([(cx - 10, 390), (cx, 388.5), (cx + 10, 390)], 2.0, SKIN_D))
    # hair: cranium bulges on the far side (back of skull comes into view)
    dome = [
        (cx - 50, 458),
        (cx - 53, 469),
        (cx - 49, 481),
        (cx - 41, 489),
        (cx - 29, 495),
        (cx - 14, 499),
        (cx + 2, 498),
        (cx + 18, 494),
        (cx + 32, 488),
        (cx + 43, 478),
        (cx + 48, 467),
        (cx + 46, 456),
        (cx + 38, 462),
        (cx + 28, 457),
        (cx + 18, 463),
        (cx + 8, 458),
        (cx - 2, 464),
        (cx - 12, 459),
        (cx - 22, 465),
        (cx - 32, 461),
        (cx - 43, 464),
    ]
    curls = [
        (cx - 48, 466, 8),
        (cx - 43, 477, 9),
        (cx - 32, 486, 9.5),
        (cx - 17, 491, 9),
        (cx - 2, 490.5, 9.5),
        (cx + 13, 488, 9),
        (cx + 27, 484, 8.5),
        (cx + 38, 475, 8.5),
        (cx + 45, 464, 7.5),
    ]
    ds = [dpath(dome, True)]
    for x, y, r in curls:
        ds.append(
            f"M{f(x - r)},{f(y)}a{f(r)},{f(r)} 0 1,0 {f(2 * r)},0a{f(r)},{f(r)} 0 1,0 {f(-2 * r)},0Z"
        )
    v.add(union(ds, HAIR, W_OUT))
    for pts in [
        [(cx - 41, 472), (cx - 36, 476), (cx - 32, 473)],
        [(cx - 29, 487), (cx - 23, 491), (cx - 18, 488)],
        [(cx - 10, 497), (cx - 3, 500), (cx + 4, 497)],
        [(cx + 15, 491), (cx + 22, 494), (cx + 28, 490)],
        [(cx + 33, 479), (cx + 39, 482), (cx + 42, 477)],
    ]:
        v.add(sliver(pts, 2.0, HAIR_L))
    v.add(sliver([(cx - 24, 501), (cx - 16, 504)], 2.2, "#C9A87A"))
    v.add(sliver([(cx + 25, 491), (cx + 32, 487)], 2.0, "#C9A87A"))
    v.add(
        sliver(
            [
                (cx - 34, 461),
                (cx - 18, 465),
                (cx - 2, 461),
                (cx + 14, 467),
                (cx + 30, 459),
                (cx + 38, 460),
            ],
            1.8,
            SKIN_D,
        )
    )
    # brows
    v.add(sliver([(cx - 30, 450), (cx - 22, 454.5), (cx - 14, 454)], 4.6))
    v.add(sliver([(cx + 2, 455), (cx + 14, 457), (cx + 25, 452)], 5.0))

    def eye34(ex, ey, w, h, flip=1):
        white = [
            (ex - 8.8 * w, ey + 1),
            (ex - 7.6 * w, ey + 8.2 * h),
            (ex - 2.6 * w, ey + 11.5 * h),
            (ex + 3.0 * w, ey + 11.0 * h),
            (ex + 8.4 * w, ey + 7.4 * h),
            (ex + 9.4 * w, ey + 0.5),
            (ex + 7.6 * w, ey - 7.0 * h),
            (ex + 2.6 * w, ey - 9.6 * h),
            (ex - 3.0 * w, ey - 9.4 * h),
            (ex - 7.6 * w, ey - 6.4 * h),
        ]
        return "".join(
            [
                shape(white, WHITE, W_MID),
                ell(ex + 0.4 * flip, ey - 0.4 - look, 6.8 * w, 7.6 * h, "#4A2E1E", 0),
                ell(ex + 0.4 * flip, ey - 0.6 - look, 3.3 * w, 3.7 * h, INK, 0),
                ell(ex + 2.6 * flip, ey + 3.4 * h - look, 2.0 * w, 2.1 * h, WHITE, 0),
                sliver(
                    [
                        (ex - 8.0 * w, ey + 6.6 * h),
                        (ex - 2.0 * w, ey + 11.2 * h),
                        (ex + 5.0 * w, ey + 10.6 * h),
                        (ex + 8.6 * w, ey + 6.8 * h),
                    ],
                    2.6,
                ),
                sliver(
                    [
                        (ex - 7.2 * w, ey - 7.4 * h),
                        (ex - 1, ey - 9.8 * h),
                        (ex + 5 * w, ey - 8.8 * h),
                    ],
                    1.3,
                ),
            ]
        )

    v.add(eye34(cx - 22, 436, 0.62, 0.86, flip=-1))
    v.add(eye34(cx + 14, 437, 1.0, 1.0, flip=1))
    # nose: bridge on the centre line, tip pushed to the near side
    v.add(sliver([(cx - 9, 447), (cx - 10, 432), (cx - 8, 421)], 1.6, SKIN_D))
    v.add(
        line(
            [
                (cx - 12, 418.5),
                (cx - 9.5, 413.8),
                (cx - 4, 412.5),
                (cx + 1.5, 414.2),
                (cx + 3.5, 417.5),
            ],
            W_DET,
        )
    )
    v.add(line([(cx - 12, 418.5), (cx - 13.5, 415.8), (cx - 11.5, 412.8)], W_DET))
    v.add(line([(cx + 3.5, 417.5), (cx + 5, 415.2), (cx + 3, 412.5)], W_DET))
    v.add(ell(cx - 2.2, 415.6, 1.6, 0.9, INK, 0))
    v.add(ell(cx - 8.6, 415.9, 1.1, 0.7, INK, 0))
    v.add(sliver([(cx - 5.5, 419.2), (cx - 2.5, 418.4)], 1.4, SKIN_L))
    # mouth: far corner compressed
    v.add(
        sliver(
            [
                (cx - 15, 405.2),
                (cx - 8, 401.2),
                (cx - 1, 400.2),
                (cx + 5, 401.8),
                (cx + 8, 404.8),
            ],
            3.2,
            INK,
        )
    )
    v.add(ell(cx - 15.4, 405.4, 1.1, 1.1, INK, 0))
    v.add(ell(cx + 8.3, 405.0, 1.1, 1.1, INK, 0))
    v.add(sliver([(cx - 10, 396.4), (cx - 3, 394.8), (cx + 3, 397)], 2.4, SKIN_L))
    v.add(sliver([(cx - 7, 390.8), (cx - 2, 390.0)], 1.4, SKIN_D))
    v.add(sliver([(cx - 26, 428), (cx - 22, 420), (cx - 17, 415)], 1.4, SKIN_D))


# ============================================================================
# 3/4 BODY
# ============================================================================
def body_34(v):
    # ground shadow
    v.add(ell(4, 2, 46, 7.5, "#B08A5E", 0, op=0.30))
    v.add(ell(-16, 2, 36, 6.5, "#B08A5E", 0, op=0.26))
    # far leg (behind), then near leg with weight
    far_leg = limb_d(
        [
            (-12, 236),
            (-13, 200),
            (-14, 165),
            (-14, 136),
            (-13, 104),
            (-14, 64),
            (-14, 30),
        ],
        [24, 22, 19, 16.5, 20, 13, 10],
    )
    v.add(shape_d(far_leg, SKIN, W_MID))
    v.add(shape(FOOT_R_BASE, SKIN, W_DET, closed=False))
    near_leg = limb_d(
        [(16, 238), (17, 202), (18, 164), (18, 134), (19, 104), (18, 64), (18, 30)],
        [27, 24.5, 20.5, 17.5, 21.5, 14, 10.5],
    )
    v.add(shape_d(near_leg, SKIN, W_MID))
    v.add(shape(FOOT_L_BASE, SKIN, W_DET, closed=False))
    # knee, shin, shade details
    v.add(line([(-21, 142), (-14, 138), (-9, 142)], 1.3, SKIN_D))
    v.add(line([(12, 140), (18, 136), (24, 140)], 1.4, SKIN_D))
    v.add(sliver([(12, 100), (13, 80), (12, 58)], 1.8, SKIN_L))
    v.add(sliver([(22, 108), (23, 84), (22, 60)], 1.8, SKIN_D))
    v.add(sliver([(-19, 150), (-20, 116), (-19, 78), (-18, 44)], 2.0, SKIN_D))
    v.add(ell(24.2, 28.5, 2.1, 1.7, SKIN_L, 0))
    # shorts: near opening low, far opening higher and partly hidden
    shorts = [
        (-26, 242),
        (-30, 226),
        (-31, 206),
        (-30, 186),
        (-28, 166),
        (-25, 149),
        (-14, 146),
        (-6, 154),
        (0, 168),
        (4, 180),
        (10, 172),
        (16, 156),
        (24, 144),
        (34, 142),
        (40, 160),
        (42, 186),
        (42, 210),
        (40, 230),
        (36, 242),
    ]
    v.add(shape(shorts, SHORTS, W_OUT))
    v.add(line([(-25, 149), (-18, 145.4), (-10, 145.6), (-5, 150)], W_MID))
    v.add(line([(34, 142), (28, 139.2), (21, 140.4), (15, 146)], W_MID))
    v.add(sliver([(-27, 178), (-20, 168), (-17, 156)], 1.5, SHORTS_D))
    v.add(sliver([(1, 180), (-6, 168), (-9, 153)], 1.6, SHORTS_D))
    v.add(sliver([(1, 180), (9, 167), (13, 152)], 1.4, SHORTS_D))
    v.add(sliver([(39, 218), (34, 206), (33, 190)], 1.4, SHORTS_D))
    # patch on the near thigh
    v.add(
        shape(
            [(24, 164), (35, 160.5), (37, 170), (26, 173.5)],
            SHORTS_L,
            W_DET,
            smooth=False,
        )
    )
    _stitches(v, (25, 162.6), (35.6, 159.2))
    _stitches(v, (36.4, 169.4), (25.4, 172.6))
    # far arm (behind the torso): only the forearm and hand show
    far_arm = limb_d(
        [(-36, 330), (-38, 292), (-38, 260), (-38, 236)], [13, 11.5, 10, 9]
    )
    v.add(shape_d(far_arm, SKIN, W_MID))
    v.add(
        shape(
            [
                (-43, 238),
                (-45, 230),
                (-44.5, 220),
                (-41.5, 214),
                (-37.5, 216),
                (-36.5, 226),
                (-37, 238),
            ],
            SKIN,
            W_DET,
            closed=False,
        )
    )
    # shirt
    shirt = [
        (-20, 370),
        (-34, 366),
        (-44, 356),
        (-50, 342),
        (-52, 326),
        (-38, 322),
        (-31, 310),
        (-30, 290),
        (-28, 268),
        (-24, 250),
        (-26, 228),
        (-29, 210),
        (-12, 206),
        (4, 204),
        (22, 206),
        (40, 212),
        (38, 232),
        (36, 254),
        (42, 276),
        (46, 296),
        (48, 312),
        (60, 318),
        (72, 322),
        (71, 336),
        (62, 350),
        (48, 360),
        (27, 367),
        (8, 372),
        (0, 362),
        (-8, 370),
    ]
    v.add(shape(shirt, SHIRT, W_OUT))
    v.add(
        sliver(
            [(-36, 352), (-38, 330), (-37, 305), (-34, 280), (-31, 255)], 2.4, SHIRT_D
        )
    )
    v.add(sliver([(-47, 330), (-40, 324), (-34, 314)], 2.0, SHIRT_D))
    v.add(sliver([(-24, 220), (-16, 216), (-8, 218)], 1.4, SHIRT_D))
    v.add(sliver([(14, 208), (24, 205), (34, 208)], 1.3, SHIRT_D))
    v.add(sliver([(-24, 356), (-14, 352), (-4, 354)], 1.8, SHIRT_L))
    v.add(sliver([(14, 342), (26, 340), (36, 344)], 1.6, SHIRT_L))
    v.add(sliver([(-9, 228), (2, 226), (12, 229)], 1.4, SHIRT_L))
    v.add(sliver([(44, 306), (38, 290), (34, 274)], 1.5, SHIRT_D))
    # collar (wraps the neck: near side low, far side high)
    v.add(
        shape(
            [
                (-14, 372),
                (-6, 367),
                (0, 364.5),
                (7, 367),
                (14, 371),
                (13, 365),
                (6, 360.5),
                (0, 358.8),
                (-6, 360.5),
                (-13, 365),
            ],
            TRIM,
            W_MID,
        )
    )
    v.add(sliver([(-10, 368.5), (0, 362.5), (10, 368)], 1.3, TRIM_D))
    # cuffs
    v.add(
        shape(
            [(-51.6, 325), (-38, 321), (-38, 315.5), (-51, 319)],
            TRIM,
            W_MID,
            smooth=False,
        )
    )
    v.add(
        shape(
            [(71.6, 325), (60, 321), (60, 315.5), (71, 319)], TRIM, W_MID, smooth=False
        )
    )
    # chest patch
    v.add(
        shape(
            [(-16, 304), (-4, 301), (-2.5, 311), (-14.5, 314)],
            TRIM,
            W_DET,
            smooth=False,
        )
    )
    # near arm in front of the shirt
    near_arm = limb_d(
        [(52, 344), (57, 318), (59, 292), (61, 278), (60, 252), (62, 234)],
        [18.5, 16, 14, 13, 11.5, 10],
    )
    v.add(shape_d(near_arm, SKIN, W_MID))
    # near hand (thumb medial = -x side, facing viewer's right)
    v.add(
        shape(
            [
                (69.6, 236),
                (71.8, 228),
                (72.6, 219),
                (71.8, 211),
                (71.4, 202),
                (69.4, 205),
                (67.0, 197.5),
                (64.8, 201.5),
                (62.2, 196),
                (60.2, 200.5),
                (57.6, 198),
                (55.4, 205),
                (53.0, 213),
                (52.6, 224),
                (54.0, 236),
            ],
            SKIN,
            1.3,
            closed=False,
        )
    )
    v.add(
        shape(
            [
                (52.8, 225),
                (49.4, 222),
                (47.2, 215.5),
                (47.4, 208.5),
                (49.8, 205),
                (52.0, 207.5),
                (52.6, 214),
            ],
            SKIN,
            1.4,
            closed=False,
        )
    )
    for x, y in [(69.4, 205), (64.8, 201.5), (60.2, 200.5)]:
        v.add(sliver([(x, y), (x - 0.3, y + 4.6)], 0.9))
    v.add(line([(70.0, 232.5), (62.0, 231.0), (55.0, 232.8)], 0.9, SKIN_D))
    # head last, on the shoulders
    head_34(v)


# ============================================================================
# EXPRESSIONS (front head, features replaced)
# ============================================================================
def head_expr(v, cx, expr):
    v.add(shape([(cx - 14, 400), (cx - 15, 386), (cx - 18, 372), (cx + 18, 372),
                 (cx + 15, 386), (cx + 14, 400)], SKIN, W_MID))
    v.add(sliver([(cx - 12, 396), (cx - 9, 384), (cx - 10, 374)], 2.2, SKIN_D))
    head_front(v, cx, features=False)
    v.add(shape([(cx - 16, 375), (cx - 8, 369), (cx, 366.5), (cx + 8, 369), (cx + 16, 375),
                 (cx + 15, 368.5), (cx + 7, 363.5), (cx, 361.5), (cx - 7, 363.5), (cx - 15, 368.5)],
                TRIM, W_MID))
    if expr == "neutral":
        v.add(sliver([(cx - 29, 450), (cx - 19.5, 454.5), (cx - 8, 452)], 5.0))
        v.add(sliver([(cx + 8, 455.5), (cx + 19.5, 457), (cx + 29, 451.5)], 4.6))
        _eye_expr(v, cx - 19.5, 437, -1, 1.0, "open")
        _eye_expr(v, cx + 19.5, 436, 1, 1.0, "open")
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
        v.add(sliver([(cx - 7.5, 396.6), (cx, 394.5), (cx + 7.5, 397)], 2.5, SKIN_L))
    elif expr == "grin":
        v.add(sliver([(cx - 29, 454), (cx - 20, 458.5), (cx - 9, 456.5)], 5.0))
        v.add(sliver([(cx + 9, 459.5), (cx + 20, 460.5), (cx + 29, 455.5)], 4.6))
        _eye_expr(v, cx - 19.5, 438, -1, 1.0, "happy")
        _eye_expr(v, cx + 19.5, 437, 1, 1.0, "happy")
        # open laugh: upper teeth band, dark mouth, tongue
        v.add(
            shape(
                [
                    (cx - 13, 403),
                    (cx - 6, 399),
                    (cx + 6, 399.5),
                    (cx + 13.5, 403.5),
                    (cx + 9, 391),
                    (cx - 8.5, 390.5),
                ],
                MOUTH,
                W_MID,
            )
        )
        v.add(
            shape(
                [
                    (cx - 11, 402.5),
                    (cx - 4, 400),
                    (cx + 4, 400.2),
                    (cx + 11, 403),
                    (cx + 10, 399.5),
                    (cx + 3, 397.4),
                    (cx - 4, 397.4),
                    (cx - 9.5, 399.6),
                ],
                WHITE,
                0,
                smooth=True,
            )
        )
        v.add(
            shape(
                [
                    (cx - 6, 393.5),
                    (cx, 391.5),
                    (cx + 6, 393.8),
                    (cx + 2, 389.5),
                    (cx - 3, 389.8),
                ],
                TONGUE,
                0,
            )
        )
        v.add(sliver([(cx - 8, 386.5), (cx, 385.5), (cx + 8, 387)], 2.2, SKIN_L))
    elif expr == "effort":
        # brows driven down and in, eyes narrowed, mouth tight
        v.add(sliver([(cx - 30, 452), (cx - 20, 449.5), (cx - 8, 446)], 5.2))
        v.add(sliver([(cx + 8, 449.5), (cx + 20, 453), (cx + 30, 455)], 4.8))
        _eye_expr(v, cx - 19.5, 436, -1, 1.0, "effort")
        _eye_expr(v, cx + 19.5, 435, 1, 1.0, "effort")
        # gritted mouth: a wide band with teeth
        v.add(
            shape(
                [
                    (cx - 12, 404),
                    (cx - 4, 401.5),
                    (cx + 5, 402),
                    (cx + 12, 404.5),
                    (cx + 8, 396),
                    (cx - 8, 395.5),
                ],
                MOUTH,
                W_MID,
            )
        )
        v.add(
            shape(
                [
                    (cx - 10, 403),
                    (cx - 2, 401),
                    (cx + 5, 401.5),
                    (cx + 10, 403.5),
                    (cx + 9.5, 400),
                    (cx + 3.5, 398.6),
                    (cx - 4, 398.6),
                    (cx - 9, 400),
                ],
                WHITE,
                0,
            )
        )
        v.add(line([(cx - 5, 401.2), (cx - 5, 398.2)], 0.8, INK))
        v.add(line([(cx + 0.5, 401.0), (cx + 0.5, 397.8)], 0.8, INK))
        v.add(line([(cx + 5.5, 401.3), (cx + 5.5, 398.2)], 0.8, INK))
        # sweat drop at the temple + a taut neck line
        v.add(
            shape(
                [
                    (cx + 36, 452),
                    (cx + 40.5, 442),
                    (cx + 37.5, 436.5),
                    (cx + 33.8, 441.5),
                ],
                "#D9E2E0",
                W_DET,
            )
        )
        v.add(sliver([(cx + 1.5, 449.8), (cx + 2.2, 444)], 1.2, SKIN_D))


def _eye_expr(v, ex, ey, flip, w, kind):
    if kind == "open":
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
        v.add(shape(white, WHITE, W_MID))
        v.add(ell(ex + 0.4 * flip, ey - 0.4, 7.3, 8.0, "#4A2E1E", 0))
        v.add(ell(ex + 0.4 * flip, ey - 0.6, 3.6, 3.9, INK, 0))
        v.add(ell(ex + 2.8 * flip, ey + 3.6, 2.2, 2.3, WHITE, 0))
        v.add(
            sliver(
                [
                    (ex - 8.6, ey + 6.9),
                    (ex - 2, ey + 11.4),
                    (ex + 5, ey + 11.0),
                    (ex + 9.2, ey + 7.1),
                ],
                2.8,
            )
        )
    elif kind == "happy":
        # eyes squeezed by a grin: a low upper lid over a white sliver + catchlight
        v.add(
            shape(
                [
                    (ex - 9.0, ey + 2),
                    (ex - 6, ey + 7.5),
                    (ex, ey + 9.2),
                    (ex + 6, ey + 8.0),
                    (ex + 9.2, ey + 2.5),
                    (ex + 6, ey - 2.5),
                    (ex, ey - 4.2),
                    (ex - 6, ey - 2.8),
                ],
                WHITE,
                W_MID,
            )
        )
        v.add(ell(ex + 0.4 * flip, ey + 1.5, 5.6, 4.6, "#4A2E1E", 0))
        v.add(ell(ex + 0.4 * flip, ey + 1.3, 3.0, 2.8, INK, 0))
        v.add(ell(ex + 2.6 * flip, ey + 4.0, 1.8, 1.7, WHITE, 0))
        v.add(
            sliver(
                [
                    (ex - 9.0, ey + 2.2),
                    (ex - 2, ey + 9.0),
                    (ex + 5, ey + 8.0),
                    (ex + 9.2, ey + 2.8),
                ],
                3.0,
            )
        )
    elif kind == "effort":
        # narrowed: heavy upper lid low, lower lid up, iris fixed on the ball
        v.add(
            shape(
                [
                    (ex - 8.8, ey + 1),
                    (ex - 7, ey + 5.8),
                    (ex - 2, ey + 8.2),
                    (ex + 4, ey + 7.6),
                    (ex + 8.4, ey + 4.0),
                    (ex + 8.8, ey - 2),
                    (ex + 5, ey - 5.2),
                    (ex - 1, ey - 5.6),
                    (ex - 7, ey - 3.4),
                ],
                WHITE,
                W_MID,
            )
        )
        v.add(ell(ex + 0.2 * flip, ey + 0.4, 6.2, 5.6, "#4A2E1E", 0))
        v.add(ell(ex + 0.2 * flip, ey + 0.2, 3.1, 3.2, INK, 0))
        v.add(ell(ex + 2.2 * flip, ey + 2.6, 1.7, 1.7, WHITE, 0))
        v.add(
            sliver(
                [
                    (ex - 8.8, ey + 2.6),
                    (ex - 2, ey + 8.4),
                    (ex + 5, ey + 7.8),
                    (ex + 8.8, ey + 3.6),
                ],
                3.2,
            )
        )
        v.add(sliver([(ex - 6.5, ey - 4.4), (ex, ey - 6.0), (ex + 6, ey - 4.8)], 1.8))


# ============================================================================
# test sheet
# ============================================================================
if __name__ == "__main__":
    import sys

    v34 = View(300, 800, "three_quarter")
    body_34(v34)
    ex1 = View(1150, 660, "expr_neutral", k=0.8)
    head_expr(ex1, 0, "neutral")
    ex2 = View(1150, 480, "expr_grin", k=0.8)
    head_expr(ex2, 0, "grin")
    ex3 = View(1150, 300, "expr_effort", k=0.8)
    head_expr(ex3, 0, "effort")
    body = v34.svg() + ex1.svg() + ex2.svg() + ex3.svg()
    sys.path.insert(0, ".")
    from scratch_test_build import sheet

    open("/tmp/opencode/nono_views_test.svg", "w").write(sheet(body))
    print("wrote /tmp/opencode/nono_views_test.svg")


# ============================================================================
# ACTION: dribbling, facing the viewer's left, leaning over the ball
# ============================================================================
def foot_marks(v, dx, side):
    """Toe separations, nail and the two chalk stripes, translated with the foot."""
    if side == "R":
        for x, y in [(14.8, 5.8), (20.2, 6.0), (25.0, 6.2), (29.4, 7.2)]:
            v.add(sliver([(x + dx, y), (x - 0.5 + dx, y + 3.4)], 1.2))
        v.add(ell(11.9 + dx, 5.6, 2.4, 1.8, SKIN_L, 0))
        v.add(line([(30.1 + dx, 13.0), (25.6 + dx, 16.0), (20.6 + dx, 17.0),
                    (15.6 + dx, 15.8), (12.2 + dx, 12.8)], 2.2, CHALK, dash="8 2 7 1.6 6"))
        v.add(line([(29.2 + dx, 19.2), (24.6 + dx, 22.0), (20.1 + dx, 22.8),
                    (15.6 + dx, 21.6), (12.8 + dx, 19.0)], 2.0, CHALK, dash="5 1.8 9 1.4 5"))
    else:
        for x, y in [(-14.7, 5.9), (-19.6, 5.8), (-24.4, 6.0), (-28.8, 7.0)]:
            v.add(sliver([(x + dx, y), (x + 0.5 + dx, y + 3.4)], 1.2))
        v.add(ell(-11.4 + dx, 5.4, 2.4, 1.8, SKIN_L, 0))
        v.add(line([(-29.5 + dx, 12.8), (-25 + dx, 15.8), (-20 + dx, 16.8),
                    (-15 + dx, 15.6), (-11.6 + dx, 12.6)], 2.2, CHALK, dash="9 2 6 1.6 7"))
        v.add(line([(-28.6 + dx, 19.0), (-24 + dx, 21.8), (-19.5 + dx, 22.6),
                    (-15 + dx, 21.4), (-12.2 + dx, 18.8)], 2.0, CHALK, dash="6 1.8 8 1.4 5"))


def draw_ball(v, cx, cy, r):
    v.add(ell(cx + 4, 1.5, r * 1.0, 5, "#B08A5E", 0, op=0.30))
    v.add(ell(cx, cy, r, r, BALL, W_MID))
    # shade crescent along the lower-right edge
    v.add(
        shape(
            [(cx + 0.30 * r, cy - 0.95 * r), (cx + 0.72 * r, cy - 0.62 * r),
             (cx + 0.95 * r, cy - 0.15 * r), (cx + 0.80 * r, cy + 0.35 * r),
             (cx + 0.42 * r, cy + 0.10 * r), (cx + 0.28 * r, cy - 0.35 * r),
             (cx + 0.05 * r, cy - 0.55 * r)],
            BALL_D, 0, op=0.55,
        )
    )
    # worn centre pentagon
    v.add(shape([(cx - 6, cy + 4), (cx + 1.5, cy + 6), (cx + 7, cy + 1),
                 (cx + 3.5, cy - 6), (cx - 4.5, cy - 4.5)], "#7A5A38", 1.4, smooth=False))
    # seams radiating from it
    v.add(line([(cx - 6, cy + 4), (cx - 0.75 * r, cy + 0.62 * r)], 1.1, "#6B4A2E"))
    v.add(line([(cx + 1.5, cy + 6), (cx + 0.55 * r, cy + 0.80 * r)], 1.1, "#6B4A2E"))
    v.add(line([(cx + 7, cy + 1), (cx + 0.92 * r, cy + 0.12 * r)], 1.1, "#6B4A2E"))
    v.add(line([(cx + 3.5, cy - 6), (cx + 0.62 * r, cy - 0.72 * r)], 1.1, "#6B4A2E"))
    v.add(line([(cx - 4.5, cy - 4.5), (cx - 0.45 * r, cy - 0.86 * r)], 1.1, "#6B4A2E"))
    # two edge patches cut by the silhouette
    v.add(shape([(cx - 0.82 * r, cy + 0.48 * r), (cx - 0.55 * r, cy + 0.66 * r),
                 (cx - 0.42 * r, cy + 0.44 * r), (cx - 0.66 * r, cy + 0.28 * r)],
                "#7A5A38", 1.3, smooth=False))
    v.add(shape([(cx + 0.52 * r, cy - 0.74 * r), (cx + 0.80 * r, cy - 0.52 * r),
                 (cx + 0.88 * r, cy - 0.70 * r), (cx + 0.62 * r, cy - 0.86 * r)],
                "#7A5A38", 1.3, smooth=False))
    # scuffs
    v.add(sliver([(cx - 14, cy - 8), (cx - 9, cy - 10)], 1.0, "#8C7048"))
    v.add(sliver([(cx + 8, cy + 12), (cx + 13, cy + 10)], 1.0, "#8C7048"))


def action_view(v):
    # ground shadows
    v.add(ell(22, 2, 42, 7, "#B08A5E", 0, op=0.30))
    # ---- far leg, planted (his right), behind
    far_leg = limb_d(
        [(14, 236), (18, 200), (22, 160), (24, 130), (24, 98), (24, 60), (24, 30)],
        [25, 23, 19, 16, 20, 13, 10],
    )
    v.add(shape_d(far_leg, SKIN, W_MID))
    v.add(shape(sh(FOOT_R_BASE, 4), SKIN, W_DET, closed=False))
    foot_marks(v, 4, "R")
    v.add(line([(18, 140), (24, 136), (30, 140)], 1.3, SKIN_D))
    v.add(sliver([(19, 108), (20, 84), (19, 62)], 1.8, SKIN_D))
    # ---- ball (the foot goes over it)
    draw_ball(v, -48, 30, 30)
    # ---- near leg lifted and bent, foot resting on the ball (his left)
    near_leg = limb_d(
        [(4, 238), (-2, 214), (-10, 182), (-14, 156), (-22, 122), (-30, 96), (-36, 76)],
        [27, 25, 22, 20, 18, 14, 11],
    )
    v.add(shape_d(near_leg, SKIN, W_MID))
    v.add(line([(-24, 150), (-15, 146), (-8, 150)], 1.3, SKIN_D))
    v.add(sliver([(-20, 130), (-26, 108), (-33, 88)], 1.8, SKIN_D))
    # foot over the ball: heel up, toes curling down the ball's top
    v.add(
        shape(
            [(-28, 82), (-36, 79), (-43, 73), (-49, 67), (-52, 61), (-51, 55),
             (-47.5, 53.5), (-44, 55.5), (-40.5, 57.5), (-37, 60.5), (-33, 64.5), (-27, 71)],
            SKIN, W_DET,
        )
    )
    v.add(shape([(-47.5, 53.8), (-45.0, 52.4), (-43.4, 54.6), (-45.2, 56.2)], SKIN, 1.2, smooth=False))
    v.add(shape([(-43.0, 55.8), (-40.6, 54.6), (-39.0, 56.8), (-40.8, 58.2)], SKIN, 1.2, smooth=False))
    v.add(shape([(-38.8, 58.4), (-36.6, 57.4), (-35.2, 59.4), (-36.8, 60.8)], SKIN, 1.2, smooth=False))
    for x, y in [(-46.6, 57.0), (-42.2, 59.0), (-38.0, 61.4)]:
        v.add(sliver([(x, y), (x + 0.6, y + 3.0)], 0.9))
    v.add(line([(-46, 66), (-42, 62), (-37, 59)], 1.1, SKIN_D))
    v.add(line([(-43, 70), (-38, 66), (-34, 63)], 1.0, CHALK, dash="5 1.6 4"))
    v.add(line([(-39, 64), (-35, 61), (-31.5, 58.5)], 1.0, CHALK, dash="4 1.4 5"))
    v.add(ell(-34.5, 74.5, 2.1, 1.7, SKIN_L, 0))
    # ---- far arm reaching forward, on the far side
    far_arm = limb_d([(-26, 352), (-36, 322), (-44, 298), (-50, 282)], [15, 12.5, 10.5, 9.5])
    v.add(shape_d(far_arm, SKIN, W_MID))
    v.add(shape([(-55, 284), (-56.5, 276), (-56, 266), (-53.2, 260), (-49.8, 262), (-49, 272), (-49.6, 284)],
                SKIN, W_DET, closed=False))
    v.add(sliver([(-53.4, 282.5), (-54.4, 274), (-54.2, 266)], 0.9, SKIN_D))
    # ---- shorts
    shorts = [
        (-24, 246), (-28, 230), (-28, 210), (-26, 190), (-24, 172), (-14, 168),
        (-6, 178), (0, 190),
        (6, 180), (12, 162), (20, 152),
        (30, 148), (34, 168), (36, 192), (36, 216), (34, 234), (30, 246),
    ]
    v.add(shape(shorts, SHORTS, W_OUT))
    v.add(line([(-23, 172), (-16, 168.4), (-9, 170), (-4, 175)], W_MID))
    v.add(line([(30, 148), (24, 145.2), (17, 146.4), (11, 151)], W_MID))
    v.add(sliver([(1, 190), (-6, 180), (-9, 165)], 1.6, SHORTS_D))
    v.add(sliver([(1, 190), (9, 178), (12, 163)], 1.4, SHORTS_D))
    v.add(sliver([(34, 224), (30, 210), (29, 192)], 1.4, SHORTS_D))
    v.add(shape([(16, 168), (27, 164.5), (29, 174), (18, 177.5)], SHORTS_L, W_DET, smooth=False))
    _stitches(v, (17, 166.6), (27.6, 163.2))
    # ---- shirt leaning left over the ball
    shirt = [
        (-16, 372), (-6, 362), (4, 371),
        (28, 366), (42, 356), (50, 342), (52, 326), (38, 322), (30, 310),
        (28, 290), (26, 268), (24, 250), (26, 228), (30, 212),
        (16, 206), (0, 202), (-16, 202), (-30, 206), (-36, 216),
        (-34, 234), (-32, 254), (-34, 274), (-32, 294), (-30, 312),
        (-38, 322), (-50, 326), (-48, 342), (-38, 356), (-24, 366),
    ]
    v.add(shape(shirt, SHIRT, W_OUT))
    v.add(sliver([(-36, 356), (-38, 334), (-37, 308), (-34, 282), (-31, 258)], 2.4, SHIRT_D))
    v.add(sliver([(-46, 338), (-39, 331), (-33, 320)], 2.0, SHIRT_D))
    v.add(sliver([(48, 336), (42, 328), (36, 318)], 2.0, SHIRT_D))
    v.add(sliver([(-26, 220), (-16, 216), (-6, 218)], 1.4, SHIRT_D))
    v.add(sliver([(10, 210), (20, 207), (28, 210)], 1.3, SHIRT_D))
    v.add(sliver([(-22, 352), (-12, 348), (-2, 350)], 1.8, SHIRT_L))
    v.add(sliver([(8, 342), (20, 340), (30, 344)], 1.6, SHIRT_L))
    v.add(sliver([(32, 302), (27, 288), (24, 274)], 1.5, SHIRT_D))
    v.add(
        shape(
            [(-22, 373), (-14, 368), (-7, 365.5), (0, 368), (7, 372),
             (6, 365.5), (-1, 361), (-7, 359.2), (-13, 361), (-21, 365.5)],
            TRIM, W_MID,
        )
    )
    v.add(sliver([(-18, 369.5), (-7, 363.5), (3, 368.5)], 1.3, TRIM_D))
    v.add(shape([(-49, 325), (-36, 321), (-36, 315.5), (-48.4, 319)], TRIM, W_MID, smooth=False))
    v.add(shape([(51.6, 325), (38, 321), (38, 315.5), (51, 319)], TRIM, W_MID, smooth=False))
    v.add(shape([(-20, 304), (-8, 301), (-6.5, 311), (-18.5, 314)], TRIM, W_DET, smooth=False))
    # ---- near arm swinging back
    near_arm = limb_d([(34, 348), (46, 320), (54, 296), (58, 284), (62, 262), (64, 246)],
                      [18, 15.5, 13.5, 12.5, 11, 9.5])
    v.add(shape_d(near_arm, SKIN, W_MID))
    v.add(shape([(68.4, 248), (70.6, 240), (71.4, 231), (70.6, 223), (70.2, 214), (68.2, 217),
                 (65.8, 209.5), (63.6, 213.5), (61.0, 208), (59.0, 212.5), (56.4, 210),
                 (54.2, 217), (51.8, 225), (51.4, 236), (52.8, 248)], SKIN, 1.3, closed=False))
    for x, y in [(68.2, 217), (63.6, 213.5), (59.0, 212.5)]:
        v.add(sliver([(x, y), (x - 0.3, y + 4.6)], 0.9))
    v.add(line([(65.0, 244.5), (58.8, 243.0), (53.8, 244.8)], 0.9, SKIN_D))
    # ---- head, pitched forward over the ball
    h = View(0, 0, "acthead")
    head_34(h, -16)
    v.add(f'<g transform="rotate(-16 -18 400)">{"".join(h.items)}</g>')
