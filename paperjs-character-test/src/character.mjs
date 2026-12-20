/**
 * Jot the field-note wren - shared Paper.js scene source.
 *
 * Used by BOTH:
 *   - canvas.html   (browser viewer, window.paper from paper-full.min.js)
 *   - build.mjs     (headless Node export via paper/node)
 *
 * This module never imports paper itself: the caller passes the paper scope in,
 * so the exact same geometry code runs in both environments.
 *
 * Style: illustration-outlined-cartoon, locked by ART-DIRECTION.md.
 * Palette: 7 swatches, flat fills only - no gradients, filters or textures.
 * Master artboard: 1200 x 1600, feet on the baseline y = 1360.
 */

export const PALETTE = {
  ink: '#1E1B1B',
  paper: '#F7F2E8',
  ochre: '#C08A3E',
  rust: '#8C321B',
  moss: '#23584A',
  blue: '#1A5A9B',
  blush: '#E8A79B',
}

export const MASTER = { width: 1200, height: 1600, baseline: 1360 }

/**
 * Display layers, back to front. `z` is normalised 0..1 and is what the
 * manifest and the Three.js stage use for render order.
 */
export const LAYER_SPEC = [
  { name: 'tail', z: 0.0 },
  { name: 'wing-far', z: 0.05 },
  { name: 'body', z: 0.1 },
  { name: 'breast', z: 0.2 },
  { name: 'head', z: 0.3 },
  { name: 'eye', z: 0.5 },
  { name: 'brow', z: 0.55 },
  { name: 'pencil', z: 0.62 },
  { name: 'wing-near', z: 0.68 },
  { name: 'decor', z: 0.9 },
]

/** Line-weight hierarchy at the 1200-wide master (ART-DIRECTION §4). */
const LW = { outer: 6.25, part: 5.0, detail: 3.75 }

const BOOL = { insert: false }

export function build(paper, options = {}) {
  const { baseline = false, decor = true } = options
  const C = PALETTE

  const root = new paper.Group({ name: 'jot' })
  const layers = new Map()
  const layerGroup = (name) => {
    const g = new paper.Group({ name })
    layers.set(name, g)
    root.addChild(g)
    return g
  }

  // ---------------------------------------------------------------- tools --
  const tag = (item, role) => {
    item.data = { ...(item.data || {}), role }
    return item
  }

  const P = (x, y) => new paper.Point(x, y)

  const smoothPath = (points, closed = true) => {
    const path = new paper.Path({
      segments: points.map(([x, y]) => new paper.Segment(P(x, y))),
      closed,
      insert: false,
    })
    path.smooth({ type: 'catmull-rom' })
    return path
  }

  /**
   * Bezier path with absolute handle coordinates.
   * spec: [[x, y, [hInX, hInY] | null, [hOutX, hOutY] | null], ...]
   */
  const bezier = (spec, closed = true) => new paper.Path({
    segments: spec.map(([x, y, hIn, hOut]) => new paper.Segment(
      P(x, y),
      hIn ? P(hIn[0], hIn[1]).subtract(P(x, y)) : undefined,
      hOut ? P(hOut[0], hOut[1]).subtract(P(x, y)) : undefined,
    )),
    closed,
    insert: false,
  })

  const polyline = (points) => new paper.Path({
    segments: points.map(([x, y]) => new paper.Segment(P(x, y))),
    closed: false,
    insert: false,
  })

  const ellipse = (cx, cy, rx, ry, angle = 0) => {
    const p = paper.Path.ellipse({
      rectangle: new paper.Rectangle(cx - rx, cy - ry, rx * 2, ry * 2),
      insert: false,
    })
    if (angle) p.rotate(angle, P(cx, cy))
    return p
  }

  const circle = (cx, cy, r) => paper.Path.circle({ center: [cx, cy], radius: r, insert: false })

  /**
   * Closed tapered ribbon along a smooth spine. widthFn(t) is the full width
   * at t in 0..1. Used for legs, toes, wing mass, quills and tapered slivers.
   */
  const ribbon = (spinePoints, widthFn, samples = 34, smoothSpine = true) => {
    const spine = smoothSpine ? smoothPath(spinePoints, false) : polyline(spinePoints)
    const len = spine.length
    const left = []
    const right = []
    for (let i = 0; i <= samples; i++) {
      const t = i / samples
      const d = t * len
      const p = spine.getPointAt(d)
      const n = spine.getTangentAt(d).rotate(90).normalize()
      const w = Math.max(0, widthFn(t)) / 2
      left.push(p.add(n.multiply(w)))
      right.push(p.subtract(n.multiply(w)))
    }
    const segs = [...left, ...right.reverse()]
      .filter((p, i, arr) => i === 0 || !p.equals(arr[i - 1]))
      .map(p => new paper.Segment(p))
    return new paper.Path({ segments: segs, closed: true, insert: false })
  }

  /** Tapered sliver: swells in the middle and ends in two points. */
  const sliver = (spinePoints, maxWidth, { samples = 26, power = 0.8 } = {}) =>
    ribbon(spinePoints, t => maxWidth * Math.pow(Math.sin(Math.PI * t), power), samples)

  /** Outer ink line of visible width `w`, drawn outside `shape`. */
  const inkUnder = (shape, w) => {
    const p = shape.clone()
    p.fillColor = C.ink
    p.strokeColor = C.ink
    p.strokeWidth = w * 2
    p.strokeJoin = 'round'
    p.strokeCap = 'round'
    return tag(p, 'ink')
  }

  /** Ink underlay + flat fill: the standard outlined part. */
  const outlined = (shape, fill, w, parent) => {
    const g = new paper.Group()
    g.addChild(inkUnder(shape, w))
    const f = shape.clone()
    f.fillColor = fill
    g.addChild(tag(f, 'fill'))
    parent.addChild(g)
    return g
  }

  const flat = (shape, color, parent) => {
    if (!shape || shape.isEmpty()) return null
    const f = shape.clone()
    f.fillColor = color
    parent.addChild(tag(f, 'fill'))
    return f
  }

  const inked = (shape, color, w, parent) => {
    const p = shape.clone()
    p.strokeColor = color
    p.strokeWidth = w
    p.strokeJoin = 'round'
    p.strokeCap = 'round'
    p.fillColor = null
    parent.addChild(tag(p, 'ink'))
    return p
  }

  // -------------------------------------------------------------- geometry --
  // Authored in master coordinates (1200 x 1600), feet on y = 1360.

  // HEAD - big round skull, cheek heavier on the beak side, slight tilt.
  const headBase = smoothPath([
    [560, 322], [668, 352], [732, 430], [740, 532], [704, 634],
    [614, 708], [512, 726], [414, 690], [358, 606], [348, 500],
    [380, 392], [458, 338],
  ])

  // upper mandible: hooked cone, outlined sticker-style
  const beakUpper = bezier([
    [424, 588, null, [378, 596]],
    [332, 620, [356, 608], [304, 634]],
    [300, 638, [302, 636], null],
    [414, 650, null, [356, 650]],
  ])
  // lower mandible - pivots open
  const beakLower = bezier([
    [408, 664, null, [360, 672]],
    [322, 678, null, null],
    [400, 700, [350, 696], null],
  ])
  const mouth = new paper.Path({
    segments: [
      new paper.Segment(P(410, 654)),
      new paper.Segment(P(304, 636)),
      new paper.Segment(P(322, 678)),
    ],
    closed: true,
    insert: false,
  })
  const tongue = ellipse(362, 660, 18, 8, -10)
  const nostril = ellipse(388, 608, 4, 3)

  // three quiff quills, united into the head silhouette
  const quills = [
    ribbon([[474, 352], [452, 312], [446, 280]], t => 44 * (1 - t) + 2),
    ribbon([[512, 338], [518, 298], [532, 264]], t => 50 * (1 - t) + 2),
    ribbon([[550, 340], [574, 306], [600, 282]], t => 42 * (1 - t) + 2),
  ]
  const headShape = headBase.unite(quills, BOOL)

  // BODY - egg leaning back, chest full at the lower left.
  const body = smoothPath([
    [628, 676], [732, 704], [800, 792], [814, 902], [788, 1020],
    [704, 1112], [600, 1148], [492, 1120], [442, 1030], [434, 912],
    [464, 796], [540, 714],
  ])

  // TAIL - sabre wedge cocked ~38 degrees, base buried in the back.
  const tailSpinePts = [[742, 1002], [858, 912], [986, 812], [1128, 718]]
  const tail = bezier([
    [726, 946, null, [790, 918]],
    [860, 872, [800, 902], [930, 830]],
    [1010, 786, [960, 800], [1074, 744]],
    [1128, 718, [1102, 726], null],
    [1042, 812, null, [990, 852]],
    [916, 916, [966, 880], [858, 966]],
    [800, 1030, [848, 992], null],
    [736, 1004, null, [762, 1024]],
  ])

  // WING FAR - rust wing peeking past the back.
  const wingFar = smoothPath([[712, 800], [792, 792], [840, 848], [800, 904], [724, 894]])

  // LEGS + FEET
  const legFar = ribbon([[590, 1086], [552, 1178], [520, 1264]], t => 36 - 18 * t)
  const legNear = ribbon([[672, 1080], [686, 1176], [678, 1276]], t => 44 - 22 * t)

  const makeFoot = (ax, ay, s = 1) => {
    const toes = [
      // inner forward toe
      ribbon([[ax - 4, ay + 6], [ax - 52, ay + 38], [ax - 104, ay + 50]], t => 34 - 22 * t),
      // middle forward toe, plants on the baseline
      ribbon([[ax, ay + 8], [ax - 36, ay + 40], [ax - 76, ay + 60]], t => 38 - 24 * t),
      // outer toe
      ribbon([[ax + 6, ay + 8], [ax + 22, ay + 40], [ax + 34, ay + 58]], t => 32 - 20 * t),
      // hallux, back
      ribbon([[ax - 2, ay], [ax + 28, ay + 10], [ax + 46, ay + 24]], t => 26 - 17 * t),
    ]
    const ankle = circle(ax, ay, 17)
    const f = toes[0].unite([...toes.slice(1), ankle], BOOL)
    if (s !== 1) f.scale(s, P(ax, ay))
    return f
  }
  const footNear = makeFoot(678, 1288, 1)
  const footFar = makeFoot(522, 1274, 0.9)

  // All parts that share the one silhouette ink outline.
  const silParts = [
    { name: 'tail', shape: tail },
    { name: 'wing-far', shape: wingFar },
    { name: 'leg-far', shape: legFar },
    { name: 'foot-far', shape: footFar },
    { name: 'body', shape: body },
    { name: 'head', shape: headShape },
    { name: 'leg-near', shape: legNear },
    { name: 'foot-near', shape: footNear },
  ]

  /**
   * Ink outline for one silhouette part, clipped away where the other parts
   * are: together the clipped pieces are exactly the union outline, and each
   * piece travels with its own part in the layered export.
   */
  const outsideMasks = new Map()
  const outsideMask = (other) => {
    if (!outsideMasks.has(other.name)) {
      const frame = paper.Path.rectangle({
        point: [0, 0],
        size: [MASTER.width, MASTER.height],
        insert: false,
      })
      outsideMasks.set(other.name, frame.subtract(other.shape, BOOL))
    }
    return outsideMasks.get(other.name)
  }

  const clippedUnder = (name, shape, w) => {
    let node = inkUnder(shape, w)
    for (const other of silParts) {
      if (other.name === name) continue
      if (!other.shape.bounds.expand(w * 3).intersects(shape.bounds)) continue
      const clip = new paper.Group()
      clip.addChild(outsideMask(other).clone())
      clip.addChild(node)
      clip.clipped = true
      tag(clip, 'clip')
      node = clip
    }
    return node
  }

  // ------------------------------------------------------------- the face --
  // Head is turned back toward camera; the beak points down-left and is short.

  // eye
  const eyeRing = ellipse(604, 516, 96, 104)
  const eyeWhite = ellipse(604, 516, 83, 91)
  const pupil = ellipse(578, 530, 38, 41)
  const highlight = circle(598, 506, 11)
  const highlight2 = circle(556, 548, 5)
  const lid = ribbon([[514, 482], [556, 458], [618, 448], [674, 470]], t => 16 * Math.sin(Math.PI * t) ** 0.7 + 2)

  // one thick raised brow; the far brow is hidden by the turn
  const brow = ribbon([[512, 434], [568, 402], [636, 402], [700, 436]], t => 14 * Math.sin(Math.PI * t) ** 0.6)

  // blush cheek, clipped to the skull
  const blushRaw = ellipse(492, 668, 60, 33, -12)

  // near wing: forearm wedge + four fat primaries fanning from the wrist
  const wingForearm = ribbon([[546, 884], [520, 846], [496, 806]], t => 100 - 20 * t, 24)
  const primaries = [
    ribbon([[494, 808], [416, 754], [336, 700]], t => 58 * (1 - t) + 4),
    ribbon([[496, 814], [430, 744], [368, 676]], t => 62 * (1 - t) + 4),
    ribbon([[498, 820], [444, 742], [402, 668]], t => 58 * (1 - t) + 4),
    ribbon([[500, 828], [458, 748], [432, 678]], t => 50 * (1 - t) + 4),
  ]
  const wingNearRaw = wingForearm.unite(primaries, BOOL)
  const notches = [circle(350, 690, 12), circle(384, 668, 13), circle(416, 662, 13)]
  const wingNear = wingNearRaw.subtract(notches, BOOL)
  const mossPanelRaw = ellipse(512, 832, 66, 34, -52)

  // ------------------------------------------------------------- assembly --

  // LAYER: tail
  {
    const g = layerGroup('tail')
    g.addChild(clippedUnder('tail', tail, LW.outer))
    flat(tail, C.ochre, g)
    const spine = smoothPath(tailSpinePts, false)
    for (const t of [0.34, 0.66]) {
      const d = t * spine.length
      const p = spine.getPointAt(d)
      const tan = spine.getTangentAt(d).normalize()
      const n = tan.rotate(90)
      const half = t > 0.7 ? 9 : 15
      const reach = 280
      const quad = new paper.Path({
        segments: [
          p.add(tan.multiply(-half)).add(n.multiply(reach)),
          p.add(tan.multiply(half)).add(n.multiply(reach)),
          p.add(tan.multiply(half)).subtract(n.multiply(reach)),
          p.add(tan.multiply(-half)).subtract(n.multiply(reach)),
        ],
        closed: true,
        insert: false,
      })
      flat(tail.intersect(quad, BOOL), C.rust, g)
    }
  }

  // LAYER: wing-far
  {
    const g = layerGroup('wing-far')
    g.addChild(clippedUnder('wing-far', wingFar, LW.outer))
    flat(wingFar, C.rust, g)
    flat(sliver([[734, 878], [786, 854], [826, 854]], 10), C.ink, g)
  }

  // LAYER: body (includes both legs and feet)
  {
    const g = layerGroup('body')
    g.addChild(clippedUnder('leg-far', legFar, LW.outer))
    g.addChild(clippedUnder('foot-far', footFar, LW.outer))
    g.addChild(clippedUnder('body', body, LW.outer))
    g.addChild(clippedUnder('leg-near', legNear, LW.outer))
    g.addChild(clippedUnder('foot-near', footNear, LW.outer))

    flat(footFar, C.ochre, g)
    flat(legFar, C.ochre, g)
    flat(body, C.ochre, g)
    flat(legNear, C.ochre, g)
    flat(footNear, C.ochre, g)

    // rust back crescent, tapered along the upper-right edge
    const moved = body.clone()
    moved.translate(P(-30, 26))
    const backRim = body.subtract(moved, BOOL)
    const backMask = ellipse(760, 830, 250, 260, -20)
    flat(backRim.intersect(backMask, BOOL), C.rust, g)

    // shade sliver, lower-left, following the upper-right key
    const moved2 = body.clone()
    moved2.translate(P(18, -14))
    const crescent = body.subtract(moved2, BOOL)
    const mask = ellipse(420, 1080, 240, 290)
    flat(crescent.intersect(mask, BOOL), C.rust, g)

    // toe splits
    for (const [x, y, a] of [[668, 1316, -42], [692, 1318, 6], [712, 1312, 36]]) {
      const rad = a * Math.PI / 180
      flat(sliver([[x, y], [x + Math.cos(rad) * 20, y + Math.sin(rad) * 20]], 7), C.ink, g)
    }
  }

  // LAYER: breast
  {
    const g = layerGroup('breast')
    const bib = smoothPath([
      [502, 796], [568, 826], [588, 900], [566, 976], [522, 1040],
      [480, 1014], [466, 934], [470, 850],
    ])
    const patch = bib.intersect(body, BOOL)
    outlined(patch, C.paper, LW.part, g)
    for (const [x, y, r = 7] of [[508, 862], [542, 908], [496, 950], [534, 992], [510, 1026]]) {
      flat(circle(x, y, r), C.ink, g)
    }
  }

  // LAYER: head
  {
    const g = layerGroup('head')
    g.addChild(clippedUnder('head', headShape, LW.outer))
    flat(headShape, C.ochre, g)

    // quill split lines - tapered slivers, not strokes
    flat(sliver([[488, 344], [466, 302], [452, 272]], 8), C.ink, g)
    flat(sliver([[532, 330], [540, 290], [548, 266]], 8), C.ink, g)

    // open mouth, then the two mandibles
    flat(mouth, C.ink, g)
    outlined(beakUpper, C.rust, LW.part, g)
    outlined(beakLower, C.rust, LW.part, g)
    flat(tongue, C.blush, g)
    flat(nostril, C.ink, g)
  }

  // LAYER: eye
  {
    const g = layerGroup('eye')
    flat(eyeRing, C.moss, g)
    outlined(eyeWhite, C.paper, LW.part, g)
    flat(pupil, C.ink, g)
    flat(highlight, C.paper, g)
    flat(highlight2, C.paper, g)
    flat(lid, C.ink, g)
    flat(blushRaw.intersect(headShape, BOOL), C.blush, g)
  }

  // LAYER: brow
  {
    const g = layerGroup('brow')
    flat(brow, C.ink, g)
  }

  // LAYER: pencil stub - drawn before the wing so the wing grips it
  {
    const g = layerGroup('pencil')
    const a = P(432, 758)
    const b = P(256, 930)
    const dir = b.subtract(a).normalize()
    const n = dir.rotate(90)
    const barrelEnd = a.add(dir.multiply(150))
    const barrel = ribbon([[a.x, a.y], [barrelEnd.x, barrelEnd.y]], () => 40, 2, false)
    outlined(barrel, C.blue, LW.outer, g)

    // facet line along the barrel
    const facet = new paper.Path({
      segments: [new paper.Segment(a.add(n.multiply(7))), new paper.Segment(barrelEnd.add(n.multiply(7)))],
      insert: false,
    })
    inked(facet, C.ink, LW.detail, g)

    const woodTip = barrelEnd.add(dir.multiply(38))
    const wood = new paper.Path({
      segments: [
        new paper.Segment(barrelEnd.add(n.multiply(20))),
        new paper.Segment(woodTip),
        new paper.Segment(barrelEnd.subtract(n.multiply(20))),
      ],
      closed: true,
      insert: false,
    })
    outlined(wood, C.paper, LW.part, g)
    const lead = new paper.Path({
      segments: [
        new paper.Segment(barrelEnd.add(dir.multiply(18)).add(n.multiply(10))),
        new paper.Segment(woodTip),
        new paper.Segment(barrelEnd.add(dir.multiply(18)).subtract(n.multiply(10))),
      ],
      closed: true,
      insert: false,
    })
    flat(lead, C.ink, g)
  }

  // LAYER: wing-near - in front of the pencil, so it reads as gripped
  {
    const g = layerGroup('wing-near')
    outlined(wingNear, C.rust, LW.outer, g)
    flat(mossPanelRaw.intersect(wingNear, BOOL), C.moss, g)
    // long feather separations running out to the notched tip
    for (const f of [
      sliver([[494, 812], [452, 756], [396, 700]], 8),
      sliver([[498, 826], [462, 766], [420, 700]], 7),
    ]) flat(f, C.ink, g)
  }

  // LAYER: decor - 8 marks, top-right, never touching a contour
  if (decor) {
    const g = layerGroup('decor')
    const star = (cx, cy, r, waist = 0.24) => new paper.Path({
      segments: [
        [cx, cy - r], [cx + r * waist, cy - r * waist], [cx + r, cy], [cx + r * waist, cy + r * waist],
        [cx, cy + r], [cx - r * waist, cy + r * waist], [cx - r, cy], [cx - r * waist, cy - r * waist],
      ].map(([x, y]) => new paper.Segment(P(x, y))),
      closed: true,
      insert: false,
    })
    flat(star(948, 226, 26), C.ink, g)
    inked(circle(1050, 300, 13), C.ink, LW.detail, g)
    inked(circle(892, 332, 8), C.ink, LW.detail, g)
    flat(circle(1092, 190, 7), C.ink, g)
    flat(circle(1012, 170, 5), C.ink, g)
    flat(circle(986, 312, 6), C.blue, g)
    const sq = paper.Path.rectangle({ point: [1102, 238], size: [22, 22], insert: false })
    sq.rotate(16, P(1113, 249))
    inked(sq, C.ink, LW.detail, g)
  }

  // hidden-by-default baseline guide (viewer only)
  if (baseline) {
    const guide = new paper.Group({ name: 'sheet/baseline', visible: false })
    const line = new paper.Path({
      segments: [[120, MASTER.baseline], [1080, MASTER.baseline]],
      insert: false,
    })
    line.strokeColor = C.ink
    line.strokeWidth = 1
    line.dashArray = [12, 10]
    line.opacity = 0.5
    guide.addChild(line)
    root.addChild(guide)
    layers.set('sheet/baseline', guide)
  }

  return { root, layers, palette: C, parts: { head: headShape, body, tail, wingFar, legFar, legNear, footFar, footNear } }
}
