import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Easing,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
} from 'remotion';
import { CAPTIONS_PT, type CaptionCue } from './captions.pt';
import { Captions, type VoLine } from '../../lib/shorts';
import { FONT_BODY, FONT_SERIF } from '../../fonts';

// =============================================================================
// COMPOSITION CONFIG — NONO local pipeline pilot (Remotion TSX + local Piper TTS)
// =============================================================================
export const compositionConfig = {
  id: 'NonoPilotChalk',
  durationInSeconds: 6.7,
  fps: 30,
  width: 1920,
  height: 1080,
};

// Cue-level estimated captions → per-line VoLine windows (kit `timeWords` estimates
// words inside each line; swap for forced alignment in step 4).
const CAPTION_LINES: VoLine[] = ((): VoLine[] => {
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
// STYLE CONSTANTS — NONO warm paper/terracotta/chalk palette
// =============================================================================
const C = {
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

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const easeOut = Easing.bezier(0.33, 1, 0.68, 1);
const easeInOut = Easing.bezier(0.37, 0, 0.63, 1);
const easeIn = Easing.bezier(0.32, 0, 0.67, 0);

const rnd = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};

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

const FootTop: React.FC<{ x: number; y: number; s?: number; rot?: number; flip?: boolean }> = ({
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

const ChalkMacro: React.FC = () => {
  const f = useCurrentFrame();
  const zoom = interpolate(f, [0, 61], [1, 1.035], clamp);
  const dust = interpolate(f, [0, 30, 58], [0.25, 1, 0.35], clamp);
  return (
    <AbsoluteFill style={{ backgroundColor: C.concreteDark }}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%" style={{ display: 'block', position: 'absolute', inset: 0 }}>
        <rect width="1920" height="1080" fill="url(#ground)" />
        <rect width="1920" height="1080" fill="url(#keyFall)" opacity="0.9" />
        <rect width="1920" height="1080" fill="url(#sun)" opacity="0.14" />
        {/* concrete speckle */}
        {Array.from({ length: 30 }).map((_, i) => (
          <circle
            key={`mspec-${i}`}
            cx={120 + rnd(i + 500) * 1680}
            cy={60 + rnd(i + 540) * 960}
            r={1.6 + rnd(i + 580) * 2.6}
            fill={i % 3 === 0 ? C.inkSoft : C.chalkDim}
            opacity={0.14 + rnd(i + 620) * 0.16}
          />
        ))}
        <g transform={`scale(${zoom})`} style={{ transformOrigin: '50% 55%' }}>
          {/* the two bare feet, big toes toward centre, slight outward splay */}
          <FootTop x={848} y={430} s={1.12} rot={-7} />
          <FootTop x={1072} y={430} s={1.12} rot={7} flip />
          {/* stripes drawn in sequence across each instep */}
          {[0, 1].map((foot) =>
            [0, 1].map((s) => {
              const order = foot * 2 + s;
              const [a, b] = CHALK_WINS[order];
              const p = interpolate(f, [a, b], [0, 1], { ...clamp, easing: easeInOut });
              const A = s === 0 ? STRIPE_A : STRIPE_C;
              const B = s === 0 ? STRIPE_B : STRIPE_D;
              const fx = foot === 0 ? 848 : 1072;
              const mir = foot === 1 ? -1 : 1;
              const tipX = fx + (A[0] + (B[0] - A[0]) * p) * mir;
              const tipY = 430 + A[1] + (B[1] - A[1]) * p;
              return (
                <g key={`stripe-${order}`}>
                  <path
                    d={STRIPE_PATHS[s]}
                    transform={`translate(${fx} 470) scale(${mir} 1)`}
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
                          cx={tipX + (rnd(i + order * 9) - 0.5) * 70}
                          cy={tipY + (rnd(i + order * 21) - 0.6) * 46}
                          r={2.5 + rnd(i + order * 33) * 5}
                          fill={C.chalk}
                          opacity={0.5 * dust}
                        />
                      ))}
                      <g transform={`translate(${tipX} ${tipY}) rotate(-58)`} opacity="0.96">
                        <rect x={-7} y={-66} width={14} height={68} rx={6} fill={C.chalk} stroke="#B9AE93" strokeWidth={2} />
                        <ellipse cx={0} cy={2} rx={9} ry={5} fill={C.chalkDim} opacity={0.6} />
                      </g>
                    </g>
                  ) : null}
                </g>
              );
            }),
          )}
        </g>
        <rect width="1920" height="1080" fill="none" filter="url(#grain)" opacity="0.16" />
      </svg>
    </AbsoluteFill>
  );
};

// =============================================================================
// SCENE
// =============================================================================
const NonoPilotChalk: React.FC<{ watermark?: boolean; previsGuides?: boolean }> = ({
  watermark = false,
  previsGuides = false,
}) => {
  const frame = useCurrentFrame();

  // camera: slow push-in + tiny drift (monotonic ranges)
  const camScale = interpolate(frame, [0, 201], [1, 1.045], { ...clamp, easing: easeInOut });
  const camX = interpolate(frame, [0, 201], [0, -18], clamp);

  // sun/haze
  const sunGlow = interpolate(frame, [0, 60, 201], [0.55, 0.82, 0.68], clamp);
  const sunY = interpolate(frame, [0, 201], [360, 350], clamp);

  // composed at frame 0 (brand §6 hook rule): Nono holds centre; breathing micro-motion only.
  const nonoX = 700;
  const legSwing = Math.sin(frame / 3.2) * 3;
  const armSwing = Math.sin(frame / 3.2 + Math.PI) * 3;
  const runBob = Math.sin(frame / 3.8) * 2.5;

  // ball rolls in from right to near Nono — spin stops with the roll (no spinning-in-place)
  const ballX = interpolate(frame, [0, 56], [1600, 1215], { ...clamp, easing: easeOut });
  const ballSpin = interpolate(frame, [0, 92], [0, 560], { ...clamp, easing: easeOut });
  const ballBounce = Math.abs(Math.sin(frame / 4.2)) * 26 * interpolate(frame, [0, 50, 120], [1, 0.6, 0], clamp);

  // chalk drawing: 4 stripes appear on Nono's feet (from frame ~78 to ~150)
  const stripeProg = (order: number) =>
    interpolate(frame, [72 + order * 16, 100 + order * 16], [1, 0], {
      ...clamp,
      easing: easeInOut,
    });
  const chalkDust = interpolate(frame, [72, 150, 200], [0, 1, 0.25], clamp);

  // final hold/label
  const titleOp = interpolate(frame, [0, 18], [0, 1], clamp);
  const footerOp = interpolate(frame, [18, 40], [0, 1], clamp);
  const guidelineOp = interpolate(frame, [30, 56, 150, 190], [0, 0.85, 0.85, 0.25], clamp);

  const warmBand = interpolate(frame, [0, 201], [0, 1], clamp);

  return (
    <AbsoluteFill style={{ backgroundColor: C.paper }}>
      <Audio src={staticFile('projects/nono-pilot/vo_pt.mp3')} />

      <div
        style={{
          position: 'absolute',
          inset: 0,
          transform: `scale(${camScale}) translateX(${camX}px)`,
          transformOrigin: '58% 54%',
        }}
      >
        <svg viewBox="0 0 1920 1080" width="100%" height="100%" style={{ display: 'block' }}>
          <defs>
            <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
              {/* signed golden sky — storyboard/tools/stylekit.py SKY['golden'] */}
              <stop offset="0%" stopColor="#E8D3AC" />
              <stop offset="38%" stopColor="#F2C888" />
              <stop offset="74%" stopColor="#EEAB6C" />
              <stop offset="100%" stopColor="#D98A5A" />
            </linearGradient>
            <radialGradient id="sun" cx="50%" cy="50%" r="50%">
              {/* stylekit sun: amber core → amber_l → ochre falloff */}
              <stop offset="0%" stopColor="#FFE4AC" stopOpacity="0.95" />
              <stop offset="42%" stopColor="#F2C477" stopOpacity="0.55" />
              <stop offset="100%" stopColor={C.ochre} stopOpacity="0" />
            </radialGradient>
            {/* key falloff: warm sun sits frame-right, court falls off to the left */}
            <linearGradient id="keyFall" x1="1" y1="0" x2="0" y2="0">
              <stop offset="0%" stopColor="#2A211A" stopOpacity="0" />
              <stop offset="55%" stopColor="#2A211A" stopOpacity="0.10" />
              <stop offset="100%" stopColor="#2A211A" stopOpacity="0.26" />
            </linearGradient>
            <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#C9BBA1" />
              <stop offset="48%" stopColor={C.concrete} />
              <stop offset="100%" stopColor={C.concreteDark} />
            </linearGradient>
            <linearGradient id="shirt" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor={C.cobalt} />
              <stop offset="100%" stopColor="#23486B" />
            </linearGradient>
            <filter id="grain" x="0" y="0" width="100%" height="100%">
              <feTurbulence type="fractalNoise" baseFrequency="0.86" numOctaves="2" seed="7" result="n" />
              <feColorMatrix in="n" type="saturate" values="0" />
              <feColorMatrix
                in="n"
                type="matrix"
                values="0 0 0 0 0.22  0 0 0 0 0.17  0 0 0 0 0.11  0 0 0 0.10 0"
              />
              <feBlend in="SourceGraphic" in2="n" mode="multiply" />
            </filter>
            <filter id="blur10" x="-30%" y="-30%" width="160%" height="160%">
              <feGaussianBlur stdDeviation="10" />
            </filter>
            <filter id="roughen">
              <feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="11" result="noise" />
              <feDisplacementMap in="SourceGraphic" in2="noise" scale="5" xChannelSelector="R" yChannelSelector="G" />
            </filter>
          </defs>

          {/* sky + warm haze + signed sun core */}
          <rect width="1920" height="1080" fill="url(#sky)" />
          <circle cx="1380" cy={sunY} r="300" fill="url(#sun)" opacity={Math.min(1, 0.95 * sunGlow)} />
          <circle cx="1380" cy={sunY} r="96" fill="#FFE4AC" opacity="0.8" />
          <circle cx="1380" cy={sunY} r="58" fill="#FFFDF2" opacity="0.95" />
          {/* gouache cloud bands — stylekit sky_layer recipe (paper_l strokes, blurred) */}
          <g filter="url(#blur10)" fill="none" strokeLinecap="round">
            <path d="M120 84 q 62 -20 128 -5 q 34 -10 68 3 q 22 7 44 2" stroke={C.paperLight} strokeWidth="20" opacity="0.17" />
            <path d="M560 128 q 74 -16 150 -2 q 38 -9 76 4 q 24 7 48 2" stroke={C.paperLight} strokeWidth="25" opacity="0.15" />
            <path d="M1020 96 q 66 -18 136 -3 q 34 -10 70 3 q 22 7 44 2" stroke={C.paperLight} strokeWidth="30" opacity="0.14" />
            <path d="M300 176 q 70 -14 142 -2 q 36 -8 72 3 q 22 6 45 2" stroke={C.paperLight} strokeWidth="35" opacity="0.12" />
          </g>

          {/* distant bairro rooftops — multiplane drift (slowest band) */}
          <g opacity="0.86" filter="url(#roughen)" transform={`translate(${-8 * (frame / 201)} 0)`}>
            <path
              d="M0 590 L0 500 L130 470 L230 505 L360 455 L480 500 L590 462 L700 503 L850 448 L965 492 L1090 455 L1210 500 L1330 460 L1460 502 L1590 466 L1720 508 L1830 478 L1920 502 L1920 640 L0 640 Z"
              fill={C.terracotta}
              opacity="0.62"
            />
            <path
              d="M0 620 L0 545 L160 520 L290 552 L410 510 L540 552 L660 520 L790 555 L920 506 L1070 548 L1200 516 L1340 554 L1480 522 L1610 556 L1760 526 L1920 552 L1920 660 L0 660 Z"
              fill="#A9573A"
              opacity="0.76"
            />
            {[90, 210, 370, 520, 690, 840, 1010, 1170, 1330, 1490, 1640, 1800].map((x, i) => (
              <g key={`win-${x}`}>
                <rect x={x} y={548 + (i % 3) * 12} width={34} height={46} rx="3" fill={C.paperLight} opacity="0.72" />
                <rect x={x + 6} y={556 + (i % 3) * 12} width={22} height={28} fill={C.ochre} opacity="0.5" />
              </g>
            ))}
            <path d="M0 640 L1920 640 L1920 770 L0 770 Z" fill={C.terracotta} opacity="0.5" />
            <path
              d="M0 690 Q480 635 960 682 T1920 676 L1920 800 L0 800 Z"
              fill={C.ochre}
              opacity="0.46"
            />
          </g>

          {/* wall brush strokes — per-material texture on the wall band (ink_soft arcs) */}
          <g stroke={C.inkSoft} strokeOpacity="0.35" strokeWidth="2" fill="none" strokeLinecap="round">
            <path d="M140 596 q 70 -16 150 -5" />
            <path d="M420 640 q 80 -12 160 -2" />
            <path d="M760 610 q 66 -14 138 -4" />
            <path d="M1080 655 q 76 -12 154 -3" />
            <path d="M1380 606 q 70 -14 146 -4" />
            <path d="M1650 648 q 66 -12 136 -3" />
            <path d="M300 712 q 90 -10 180 -2" />
            <path d="M900 726 q 84 -10 168 -2" />
          </g>

          {/* power lines (mid band) + little tree (near band, fastest drift) */}
          <g stroke={C.ink} strokeOpacity="0.48" strokeWidth="4" fill="none" transform={`translate(${-4 * (frame / 201)} 0)`}>
            <path d="M0 286 Q540 236 1040 300 T1920 262" />
            <path d="M0 332 Q600 282 1100 344 T1920 310" strokeWidth="2.5" />
            <path d="M0 250 Q540 194 1040 258 T1920 222" strokeWidth="2" />
            <line x1="320" y1="238" x2="320" y2="760" strokeWidth="7" />
            <line x1="1640" y1="250" x2="1640" y2="790" strokeWidth="7" />
          </g>
          <g transform={`translate(${-14 * (frame / 201)} 0)`}>
            {/* tree shadow — skewed away from the frame-right key */}
            <polygon points="1690,762 1850,762 1540,830 1300,838" fill={C.shadow} opacity="0.16" />
            <path d="M1770 760 Q1740 650 1778 560" stroke={C.leather} strokeWidth="18" fill="none" strokeLinecap="round" />
            <ellipse cx="1770" cy="520" rx="120" ry="82" fill={C.bottle} opacity="0.85" />
            <ellipse cx="1715" cy="552" rx="92" ry="64" fill="#2F5640" opacity="0.85" />
            <ellipse cx="1830" cy="566" rx="72" ry="54" fill="#4A8060" opacity="0.78" />
          </g>

          {/* ground / concrete court */}
          <path d="M0 790 L1920 790 L1920 1080 L0 1080 Z" fill="url(#ground)" />
          {/* directional key falloff (sun frame-right) */}
          <rect x="0" y="790" width="1920" height="290" fill="url(#keyFall)" />
          <path d="M0 790 L1920 790" stroke={C.ink} strokeOpacity="0.28" strokeWidth="4" />
          {/* faded court lines */}
          <g stroke={C.chalk} strokeOpacity="0.7" fill="none" strokeLinejoin="round">
            <path d="M230 1080 L510 804 L1410 804 L1710 1080" strokeWidth="8" />
            <path d="M560 1080 L690 804" strokeWidth="6" strokeOpacity="0.38" />
            <path d="M1260 1080 L1230 804" strokeWidth="6" strokeOpacity="0.38" />
            <path d="M960 940 C1085 940 1085 1035 960 1035 C835 1035 835 940 960 940 Z" strokeWidth="7" strokeOpacity="0.62" />
            {/* goal re-seated on the floor plane: base at y≈836/822, posts converge toward the far touchline */}
            <path d="M652 836 L674 676 L1238 672 L1250 822" strokeWidth="13" strokeOpacity="0.72" />
            <line x1="674" y1="676" x2="1238" y2="672" strokeWidth="18" stroke="#F2E6CE" strokeOpacity="0.14" />
          </g>
          {/* goal shadow — skewed quad pointing down-left from the key */}
          <polygon points="660,838 1252,838 1010,882 400,888" fill={C.shadow} opacity="0.16" />
          <g stroke={C.ink} strokeWidth="5" strokeOpacity="0.45" fill="none">
            <path d="M540 1058 L690 912 M640 1072 L850 908 M1210 1060 L1130 900 M1440 1062 L1260 904" />
            <path d="M430 842 l42 -12 M1510 930 l62 14 M1040 1030 l46 6" />
          </g>
          {/* concrete speckle — per-material tooth (stylekit concrete recipe) */}
          <g>
            {Array.from({ length: 34 }).map((_, i) => {
              const sx = 200 + rnd(i + 300) * 1520;
              const sy = 806 + rnd(i + 340) * 250;
              return (
                <circle
                  key={`spec-${i}`}
                  cx={sx}
                  cy={sy}
                  r={1.6 + rnd(i + 380) * 2.4}
                  fill={i % 3 === 0 ? C.inkSoft : C.chalkDim}
                  opacity={0.16 + rnd(i + 420) * 0.18}
                />
              );
            })}
          </g>

          {/* dust in air */}
          {Array.from({ length: 28 }).map((_, i) => {
            const px = 180 + rnd(i) * 1560 + Math.sin((frame + i * 17) / 42) * 20;
            const py = 500 + rnd(i + 50) * 490 - ((frame * (0.15 + rnd(i) * 0.25)) % 90);
            const op = 0.14 + 0.3 * rnd(i + 9);
            return <circle key={`dust-${i}`} cx={px} cy={py} r={2 + rnd(i + 3) * 4} fill={C.chalk} opacity={op} />;
          })}

          {/* ball */}
          <g transform={`translate(${ballX} ${886 - ballBounce})`}>
            {/* cast shadow — skewed away from the frame-right key */}
            <polygon points="-45,56 45,56 -62,86 -190,86" fill={C.shadow} opacity="0.2" />
            <g transform={`rotate(${ballSpin} 0 0)`}>
              <circle r="43" fill="#E9DFC7" stroke={C.ink} strokeWidth="4" />
              <path d="M-22 -31 L0 -19 L22 -31 M-37 6 L-17 -4 L-23 -25 M37 6 L17 -4 L23 -25 M-12 36 L0 18 L12 36" fill="none" stroke={C.ink} strokeWidth="4" />
              <path d="M0 -19 L0 18" stroke={C.leather} strokeWidth="3" opacity="0.65" />
            </g>
          </g>

          {/* NONO character, code-drawn simplified vector */}
          <g transform={`translate(${nonoX} ${680 + runBob})`}>
            {/* cast shadow — skewed away from the frame-right key */}
            <polygon points="-70,246 70,246 -50,338 -318,338" fill={C.shadow} opacity="0.2" />

            {/* legs */}
            <g transform={`rotate(${legSwing} 0 160)`} style={{ transformOrigin: '0px 160px' }}>
              <path d="M-34 150 L-66 226 L-28 236 L4 158 Z" fill={C.skin} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              <path d="M-73 222 Q-96 228 -89 241 Q-68 249 -48 238 L-27 232 Z" fill={C.skinLight} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              {/* chalk stripe pair on left foot — across the instep, not capping the toe */}
              <path d="M-92 224 Q-62 218 -32 225" stroke={C.chalk} strokeWidth="6" strokeLinecap="round" fill="none" strokeDasharray="30" strokeDashoffset={34 * stripeProg(0)} opacity="0.86" filter="url(#roughen)" />
              <path d="M-90 235 Q-62 230 -34 236" stroke={C.chalk} strokeWidth="6" strokeLinecap="round" fill="none" strokeDasharray="28" strokeDashoffset={32 * stripeProg(1)} opacity="0.86" filter="url(#roughen)" />
            </g>
            <g transform={`rotate(${-legSwing} 0 160)`} style={{ transformOrigin: '0px 160px' }}>
              <path d="M28 150 L58 224 L20 238 L-6 158 Z" fill={C.skin} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              <path d="M66 220 Q91 228 82 241 Q58 249 38 238 L18 232 Z" fill={C.skinLight} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              {/* chalk stripe pair on right foot — across the instep, not capping the toe */}
              <path d="M24 225 Q54 219 86 224" stroke={C.chalk} strokeWidth="6" strokeLinecap="round" fill="none" strokeDasharray="30" strokeDashoffset={34 * stripeProg(2)} opacity="0.86" filter="url(#roughen)" />
              <path d="M22 236 Q52 231 84 235" stroke={C.chalk} strokeWidth="6" strokeLinecap="round" fill="none" strokeDasharray="28" strokeDashoffset={32 * stripeProg(3)} opacity="0.86" filter="url(#roughen)" />
            </g>

            {/* shorts */}
            <path d="M-55 100 L58 100 L78 176 L10 184 L1 140 L-12 184 L-78 174 Z" fill="#6A5A47" stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
            <path d="M-58 144 L-21 149 L-16 164 L-62 158 Z" fill={C.ochre} opacity="0.9" />
            <path d="M31 112 l26 6 l-4 24 l-25 -7 Z" fill={C.terracotta} opacity="0.85" />
            <path d="M-3 104 L-1 137" stroke={C.chalk} strokeWidth="3" strokeOpacity="0.7" strokeDasharray="5 5" />

            {/* torso / shirt */}
            <g transform={`rotate(${armSwing * 0.12} 0 90)`} style={{ transformOrigin: '0px 90px' }}>
              <path d="M-55 18 Q-68 40 -70 102 L-54 110 L-48 66 L-34 112 L42 112 L55 64 L59 108 L74 98 Q70 40 53 16 Q20 0 -55 18 Z" fill="url(#shirt)" stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              <path d="M-49 49 Q0 62 50 48 L47 61 Q0 76 -47 62 Z" fill={C.yellow} opacity="0.94" />
              <path d="M-11 22 L3 34 L18 22 L10 42 L-10 42 Z" fill={C.yellow} opacity="0.9" />
              <path d="M-43 86 l18 4 l-2 9 l-18 -4 Z" fill={C.ochre} opacity="0.55" />
              <path d="M-24 100 l8 1" stroke={C.chalk} strokeWidth="3" strokeOpacity="0.45" />
            </g>

            {/* arms */}
            <g transform={`rotate(${armSwing} -58 42)`} style={{ transformOrigin: '-58px 42px' }}>
              <path d="M-63 38 Q-90 78 -88 128 L-68 131 Q-64 88 -46 55 Z" fill={C.skin} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              <path d="M-88 126 q-15 14 -4 24 q16 4 26 -11 l-4 -12 Z" fill={C.skinLight} stroke={C.ink} strokeWidth="4" />
            </g>
            <g transform={`rotate(${-armSwing} 59 42)`} style={{ transformOrigin: '59px 42px' }}>
              <path d="M63 38 Q90 78 88 128 L68 131 Q64 88 46 55 Z" fill={C.skin} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              <path d="M87 126 q15 14 4 24 q-16 4 -26 -11 l4 -12 Z" fill={C.skinLight} stroke={C.ink} strokeWidth="4" />
            </g>

            {/* neck + head */}
            <path d="M-15 6 L-13 -18 L25 -18 L26 8 Z" fill={C.skin} stroke={C.ink} strokeWidth="4" />
            <ellipse cx="4" cy="-64" rx="54" ry="58" fill={C.skin} stroke={C.ink} strokeWidth="4" />
            {/* ears */}
            <ellipse cx="-51" cy="-59" rx="10" ry="15" fill={C.skinLight} stroke={C.ink} strokeWidth="4" />
            <ellipse cx="59" cy="-59" rx="10" ry="15" fill={C.skinLight} stroke={C.ink} strokeWidth="4" />
            {/* hair — short dark curls */}
            <path d="M-52 -72 Q-62 -118 -28 -128 Q-16 -153 14 -140 Q46 -149 60 -119 Q79 -102 57 -65 Q49 -89 30 -94 Q8 -79 -15 -91 Q-39 -86 -52 -72 Z" fill={C.hair} stroke={C.ink} strokeWidth="4" />
            <circle cx="-34" cy="-119" r="13" fill={C.hair} />
            <circle cx="4" cy="-131" r="14" fill={C.hair} />
            <circle cx="38" cy="-116" r="13" fill={C.hair} />
            <circle cx="-49" cy="-94" r="10" fill={C.hair} />
            <circle cx="54" cy="-89" r="10" fill={C.hair} />
            {/* face */}
            <ellipse cx="-17" cy="-65" rx="8" ry="9" fill={C.ink} />
            <ellipse cx="-15" cy="-68" rx="2.4" ry="2.4" fill={C.chalk} />
            <ellipse cx="27" cy="-65" rx="8" ry="9" fill={C.ink} />
            <ellipse cx="29" cy="-68" rx="2.4" ry="2.4" fill={C.chalk} />
            <path d="M-47 -80 Q-21 -90 -5 -77" stroke={C.ink} strokeWidth="4" fill="none" strokeLinecap="round" />
            <path d="M15 -77 Q34 -88 54 -78" stroke={C.ink} strokeWidth="4" fill="none" strokeLinecap="round" />
            <path d="M1 -51 q5 6 11 0" stroke={C.ink} strokeWidth="4" fill="none" strokeLinecap="round" />
            <path d="M-18 -37 Q4 -17 29 -38" stroke={C.ink} strokeWidth="4.5" fill="none" strokeLinecap="round" />
            <path d="M-8 -34 Q5 -27 18 -35" stroke={C.leather} strokeWidth="3" fill="none" opacity="0.65" />
            {/* small skin highlight */}
            <ellipse cx="-34" cy="-44" rx="13" ry="6" fill={C.skinLight} opacity="0.5" />
          </g>

          {/* chalk dust puffs around feet during chalk drawing */}
          <g opacity={chalkDust}>
            {Array.from({ length: 16 }).map((_, i) => {
              const a = (i / 16) * Math.PI * 2;
              const r = 42 + rnd(i + 20) * 120;
              return (
                <circle
                  key={`puff-${i}`}
                  cx={760 + Math.cos(a) * r}
                  cy={900 + Math.sin(a) * r * 0.36 - stripeProg(0) * 18}
                  r={3 + rnd(i + 80) * 6}
                  fill={C.chalk}
                  opacity={0.55}
                />
              );
            })}
          </g>

          {/* chalk motif lines + annotation style (internal previs feel — gated off for delivery) */}
          {previsGuides ? (
            <g opacity={guidelineOp}>
              <path d="M116 168 L116 242 M116 168 L196 168" stroke={C.chalk} strokeWidth="6" strokeLinecap="round" />
              <path d="M1804 172 L1804 246 M1804 172 L1724 172" stroke={C.chalk} strokeWidth="6" strokeLinecap="round" />
              <path d="M106 1000 Q356 974 606 1004" stroke={C.chalk} strokeWidth="5" fill="none" strokeLinecap="round" />
              <path d="M1312 1004 Q1610 972 1826 1000" stroke={C.chalk} strokeWidth="5" fill="none" strokeLinecap="round" />
              <circle cx="770" cy="920" r="112" fill="none" stroke={C.chalk} strokeWidth="5" strokeDasharray="14 16" opacity="0.72" />
            </g>
          ) : null}

          {/* vignette/paper grain overlay */}
          <rect width="1920" height="1080" fill="none" filter="url(#grain)" opacity="0.16" />
          <rect width="1920" height="1080" fill="url(#sun)" opacity={0.08 + warmBand * 0.04} />
        </svg>
      </div>

      {/* chalk macro insert — sf03-scale close-up of the motif (3.2s–5.27s) */}
      <Sequence from={96} durationInFrames={62} layout="none">
        <ChalkMacro />
      </Sequence>

      {/* pilot chrome — previs only, gated off for any delivery cut */}
      {previsGuides ? (
        <>
          <div
            style={{
              position: 'absolute',
              left: 92,
              top: 64,
              fontFamily: FONT_SERIF,
              fontSize: 70,
              fontWeight: 700,
              letterSpacing: 12,
              color: C.ink,
              opacity: titleOp,
            }}
          >
            NONO
          </div>
          <div
            style={{
              position: 'absolute',
              left: 96,
              top: 146,
              fontFamily: FONT_BODY,
              fontSize: 23,
              letterSpacing: 5,
              textTransform: 'uppercase',
              color: C.ink,
              opacity: footerOp * 0.7,
            }}
          >
            cena piloto · listras de giz
          </div>
        </>
      ) : null}
      {watermark ? (
        <div
          style={{
            position: 'absolute',
            right: 84,
            top: 86,
            fontFamily: FONT_BODY,
            fontSize: 20,
            letterSpacing: 3,
            color: C.chalk,
            opacity: footerOp * 0.92,
            background: 'rgba(42,33,26,0.38)',
            padding: '10px 18px',
            borderRadius: 6,
          }}
        >
          LOCAL TTS · REMOTION TSX · PILOT
        </div>
      ) : null}
      {/* timed PT-BR captions — studio kit (word pops, plate, safe margins) */}
      <Captions lines={CAPTION_LINES} y={960} size={34} accent={C.yellow} plate maxWords={4} />
    </AbsoluteFill>
  );
};

export default NonoPilotChalk;
