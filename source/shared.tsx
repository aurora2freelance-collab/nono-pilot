// NONO pilot shared module — palette, easings, caption lines and the chalk-macro
// insert, used by both masters: 16:9 film (NonoPilotChalk) and 9:16 cut
// (NonoPilotChalk916). Tokens follow art/style_bible.md (§2).
import React from 'react';
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { CAPTIONS_PT, type CaptionCue } from './captions.pt';
import type { VoLine } from '../../lib/shorts';

export const C = {
  paper: '#F2E6CE',
  paperLight: '#F7EFDC',
  terracotta: '#B85C38',
  ochre: '#D89A4A',
  concrete: '#8C887E',
  concreteDark: '#726F67',
  chalk: '#F5F0E4',
  chalkDim: '#DFD7C2',
  skinD: '#7E452C',
  inkSoft: '#4A3A2E',
  cobalt: '#2F5D8A',
  yellow: '#E3B23C',
  leather: '#6B4630',
  skin: '#9C5B3C',
  skinLight: '#B8714E',
  hair: '#231B15',
  bottle: '#3F6B4F',
  shadow: '#3E4C6B',
  ink: '#2A211A',
} as const;

export const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
export const easeOut = Easing.bezier(0.33, 1, 0.68, 1);
export const easeInOut = Easing.bezier(0.37, 0, 0.63, 1);
export const easeIn = Easing.bezier(0.32, 0, 0.67, 0);

export const rnd = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};

// Cue-level estimated captions → per-line VoLine windows (kit `timeWords` estimates
// words inside each line; swap for forced alignment in step 4).
export const CAPTION_LINES: VoLine[] = ((): VoLine[] => {
  const cues: CaptionCue[] = CAPTIONS_PT;
  return cues.flatMap((cue) => {
    const weights = cue.lines.map((s) => Math.max(1, s.length));
    const total = weights.reduce((a, b) => a + b, 0);
    const span = cue.end - cue.start;
    let t = cue.start;
    return cue.lines.map((text, i) => {
      const d = (weights[i] / total) * span;
      const line: VoLine = { text, start: t, end: t + d };
      t += d;
      return line;
    });
  });
})();

// =============================================================================
// CHALK MACRO INSERT — the beat the scene is named for, staged at signed sf03
// scale. Foot geometry ported from storyboard/tools/anatomy.py `foot_top`
// (top view: heel up, toes down; w=150, h=230).
// =============================================================================
const FOOT_OUTLINE =
  'M -42.3 -57.5 Q -45.9 -25.99 -37.22 -69 Q -38.92 -110.06 0 -112.01 Q 38.92 -110.06 37.22 -69 Q 47.7 -2.3 45 78.2 Q 60.39 78.2 -58.04 93.43 Q -52.42 112.55 -47.92 126.5 Q -41.17 132.35 -31.72 125.6 Q -26.32 114.8 -24.97 96.8 Q -29.75 125.99 -25.49 139.2 Q -19.1 144.73 -10.16 138.34 Q -5.05 128.12 -3.77 111.08 Q -6.91 131.2 -3.01 143.29 Q 2.84 148.36 11.03 142.51 Q 15.71 133.15 16.88 117.55 Q 15.14 124.64 18.5 135.06 Q 23.54 139.42 30.59 134.38 Q 34.63 126.32 35.63 112.88 Q 35.15 109.94 37.91 118.5 Q 42.05 122.08 47.85 117.94 Q 51.16 111.32 51.99 100.28 Q 52.4 94.07 45.9 6.9 Q -45 -53.36 -42.3 -57.5 Z';
const FOOT_SEPS = [
  'M -39.82 99.05 Q -34.52 110.45 -28.9 112.36',
  'M -17.83 113.21 Q -12.21 120.35 -6.13 118.72',
  'M 4.01 119.5 Q 9.56 120.53 15.81 113.89',
  'M 24.55 114.56 Q 29.74 111.02 35.71 101.11',
];
const FOOT_MODEL = 'M -18 6.9 Q -4.5 69 20.7 87.4 Q 29.7 71.3 22.5 -2.3 Z';
const FOOT_PADS: [number, number, number, number][] = [
  [-43.42, 113.68, 10.35, 6.75],
  [-21.23, 127.06, 9.8, 6.39],
  [0.89, 132.18, 8.97, 5.85],
  [21.86, 125.48, 7.73, 5.04],
  [40.67, 110.63, 6.35, 4.14],
];

export const FootTop: React.FC<{ x: number; y: number; s?: number; rot?: number; flip?: boolean }> = ({
  x,
  y,
  s = 1,
  rot = 0,
  flip,
}) => (
  <g transform={`translate(${x} ${y}) scale(${flip ? -s : s} ${s}) rotate(${flip ? -rot : rot})`}>
    <ellipse cx="0" cy="126" rx="98" ry="30" fill={C.shadow} opacity="0.2" />
    <path d={FOOT_OUTLINE} fill={C.skin} stroke={C.ink} strokeWidth={5 / s} strokeLinejoin="round" />
    {FOOT_SEPS.map((d, i) => (
      <path key={`sep-${i}`} d={d} fill="none" stroke={C.skinD} strokeWidth={2.2 / s} strokeLinecap="round" opacity="0.26" />
    ))}
    <path d={FOOT_MODEL} fill={C.skinLight} opacity="0.18" />
    {FOOT_PADS.map(([cx, cy, rx, ry], i) => (
      <ellipse key={`pad-${i}`} cx={cx} cy={cy} rx={rx} ry={ry} fill={C.skinLight} opacity="0.24" />
    ))}
  </g>
);

// two thick stripes per foot across the instep (sf03: stripe ≈154×25 px)
const CHALK_WINS: [number, number][] = [
  [2, 16],
  [16, 28],
  [28, 40],
  [40, 54],
];
const STRIPE_A: [number, number] = [-55, 30];
const STRIPE_B: [number, number] = [88, 36];
const STRIPE_C: [number, number] = [-55, 64];
const STRIPE_D: [number, number] = [88, 70];
const STRIPE_PATHS = [
  `M ${STRIPE_A[0]} ${STRIPE_A[1]} Q 10 22 ${STRIPE_B[0]} ${STRIPE_B[1]}`,
  `M ${STRIPE_C[0]} ${STRIPE_C[1]} Q 10 56 ${STRIPE_D[0]} ${STRIPE_D[1]}`,
];

// Full-frame macro insert. `feet`/`ankleY`/`s` are per-layout: the film master uses
// the defaults; the 9:16 cut passes its own vertical blocking.
export const ChalkMacro: React.FC<{ feet?: [number, number]; ankleY?: number; s?: number }> = ({
  feet = [848, 1072],
  ankleY = 430,
  s = 1.12,
}) => {
  const f = useCurrentFrame();
  const { width: W, height: H } = useVideoConfig();
  const zoom = interpolate(f, [0, 61], [1, 1.035], clamp);
  const dust = interpolate(f, [0, 30, 58], [0.25, 1, 0.35], clamp);
  return (
    <AbsoluteFill style={{ backgroundColor: C.concreteDark }}>
      <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" style={{ display: 'block', position: 'absolute', inset: 0 }}>
        <rect width={W} height={H} fill="url(#ground)" />
        <rect width={W} height={H} fill="url(#keyFall)" opacity="0.9" />
        <rect width={W} height={H} fill="url(#sun)" opacity="0.14" />
        {/* concrete speckle */}
        {Array.from({ length: 30 }).map((_, i) => (
          <circle
            key={`mspec-${i}`}
            cx={0.06 * W + rnd(i + 500) * 0.88 * W}
            cy={0.05 * H + rnd(i + 540) * 0.9 * H}
            r={1.6 + rnd(i + 580) * 2.6}
            fill={i % 3 === 0 ? C.inkSoft : C.chalkDim}
            opacity={0.14 + rnd(i + 620) * 0.16}
          />
        ))}
        <g transform={`scale(${zoom})`} style={{ transformOrigin: '50% 55%' }}>
          {/* the two bare feet, big toes toward centre, slight outward splay */}
          <FootTop x={feet[0]} y={ankleY} s={s} rot={-7} />
          <FootTop x={feet[1]} y={ankleY} s={s} rot={7} flip />
          {/* stripes drawn in sequence across each instep */}
          {[0, 1].map((foot) =>
            [0, 1].map((si) => {
              const order = foot * 2 + si;
              const [a, b] = CHALK_WINS[order];
              const p = interpolate(f, [a, b], [0, 1], { ...clamp, easing: easeInOut });
              const A = si === 0 ? STRIPE_A : STRIPE_C;
              const B = si === 0 ? STRIPE_B : STRIPE_D;
              const fx = feet[foot];
              const mir = foot === 1 ? -1 : 1;
              const tipX = fx + (A[0] + (B[0] - A[0]) * p) * mir * s;
              const tipY = ankleY + (A[1] + (B[1] - A[1]) * p) * s;
              return (
                <g key={`stripe-${order}`}>
                  <path
                    d={STRIPE_PATHS[si]}
                    transform={`translate(${fx} ${ankleY}) scale(${mir * s} ${s})`}
                    stroke={C.chalk}
                    strokeWidth="24"
                    strokeLinecap="round"
                    fill="none"
                    strokeDasharray="150"
                    strokeDashoffset={150 * (1 - p)}
                    opacity="0.92"
                  />
                  {/* chalk stick + dust at the tip while drawing */}
                  {p > 0.02 && p < 0.99 ? (
                    <g>
                      {Array.from({ length: 7 }).map((_, i) => (
                        <circle
                          key={`mdust-${order}-${i}`}
                          cx={tipX + (rnd(i + order * 9) - 0.5) * 70 * s}
                          cy={tipY + (rnd(i + order * 21) - 0.6) * 46 * s}
                          r={2.5 + rnd(i + order * 33) * 5}
                          fill={C.chalk}
                          opacity={0.5 * dust}
                        />
                      ))}
                      <g transform={`translate(${tipX} ${tipY}) rotate(-58) scale(${s})`} opacity="0.96">
                        <rect x={-7} y={-66} width={14} height={68} rx={6} fill={C.chalk} stroke="#B9AE93" strokeWidth={2 / s} />
                        <ellipse cx={0} cy={2} rx={9} ry={5} fill={C.chalkDim} opacity={0.6} />
                      </g>
                    </g>
                  ) : null}
                </g>
              );
            }),
          )}
        </g>
        <rect width={W} height={H} fill="none" filter="url(#grain)" opacity="0.16" />
      </svg>
    </AbsoluteFill>
  );
};
