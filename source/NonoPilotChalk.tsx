import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Easing,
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
  concrete: '#9B978C',
  concreteDark: '#726F67',
  chalk: '#F8F3E7',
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

  // Nono slide-in from left to centre, then a planted idle:
  // walk amp decays to 0 (no scissoring feet at rest), bob dies out, weight squash on landing.
  const nonoX = interpolate(frame, [0, 42], [-260, 700], { ...clamp, easing: easeOut });
  const walkAmp = interpolate(frame, [42, 72], [1, 0], clamp);
  const legSwing = Math.sin(frame / 3.2) * 24 * walkAmp;
  const armSwing = Math.sin(frame / 3.2 + Math.PI) * 20 * walkAmp;
  const runBob = Math.sin(frame / 3.8) * 10 * interpolate(frame, [42, 58], [1, 0], clamp);
  const settleY = interpolate(frame, [42, 58, 72], [0, 14, 0], { ...clamp, easing: easeOut });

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
              <stop offset="0%" stopColor={C.paperLight} />
              <stop offset="52%" stopColor="#EFD9B4" />
              <stop offset="100%" stopColor={C.ochre} stopOpacity="0.72" />
            </linearGradient>
            <radialGradient id="sun" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stopColor="#FFF3CF" stopOpacity="0.98" />
              <stop offset="42%" stopColor="#F3C36D" stopOpacity="0.72" />
              <stop offset="100%" stopColor={C.ochre} stopOpacity="0" />
            </radialGradient>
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
            <filter id="softPaper" x="-5%" y="-5%" width="110%" height="110%">
              <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="3" seed="4" result="t" />
              <feColorMatrix in="t" type="saturate" values="0" />
              <feColorMatrix
                in="t"
                type="matrix"
                values="0 0 0 0 0.80  0 0 0 0 0.68  0 0 0 0 0.48  0 0 0 0.11 0"
              />
              <feBlend in="SourceGraphic" in2="t" mode="multiply" />
            </filter>
            <filter id="roughen">
              <feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="11" result="noise" />
              <feDisplacementMap in="SourceGraphic" in2="noise" scale="5" xChannelSelector="R" yChannelSelector="G" />
            </filter>
          </defs>

          {/* sky + warm haze */}
          <rect width="1920" height="1080" fill="url(#sky)" />
          <circle cx="1380" cy={sunY} r="340" fill="url(#sun)" opacity={sunGlow} />
          <circle cx="1380" cy={sunY} r="96" fill="#F8D993" opacity="0.82" />
          <rect width="1920" height="1080" fill="none" filter="url(#softPaper)" opacity="0.3" />

          {/* distant bairro rooftops */}
          <g opacity="0.86" filter="url(#roughen)">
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

          {/* power lines + little tree */}
          <g stroke={C.ink} strokeOpacity="0.48" strokeWidth="4" fill="none">
            <path d="M0 286 Q540 236 1040 300 T1920 262" />
            <path d="M0 332 Q600 282 1100 344 T1920 310" strokeWidth="2.5" />
            <path d="M0 250 Q540 194 1040 258 T1920 222" strokeWidth="2" />
            <line x1="320" y1="238" x2="320" y2="760" strokeWidth="7" />
            <line x1="1640" y1="250" x2="1640" y2="790" strokeWidth="7" />
          </g>
          <g>
            <path d="M1770 760 Q1740 650 1778 560" stroke={C.leather} strokeWidth="18" fill="none" strokeLinecap="round" />
            <ellipse cx="1770" cy="520" rx="120" ry="82" fill={C.bottle} opacity="0.85" />
            <ellipse cx="1715" cy="552" rx="92" ry="64" fill="#2F5640" opacity="0.85" />
            <ellipse cx="1830" cy="566" rx="72" ry="54" fill="#4A8060" opacity="0.78" />
          </g>

          {/* ground / concrete court */}
          <path d="M0 790 L1920 790 L1920 1080 L0 1080 Z" fill="url(#ground)" />
          <path d="M0 790 L1920 790" stroke={C.ink} strokeOpacity="0.28" strokeWidth="4" />
          {/* faded court lines */}
          <g stroke={C.chalk} strokeOpacity="0.7" fill="none" strokeLinejoin="round">
            <path d="M230 1080 L510 804 L1410 804 L1710 1080" strokeWidth="8" />
            <path d="M560 1080 L690 804" strokeWidth="6" strokeOpacity="0.38" />
            <path d="M1260 1080 L1230 804" strokeWidth="6" strokeOpacity="0.38" />
            <path d="M960 940 C1085 940 1085 1035 960 1035 C835 1035 835 940 960 940 Z" strokeWidth="7" strokeOpacity="0.62" />
            <path d="M650 790 L650 660 L1270 660 L1270 790" strokeWidth="12" strokeOpacity="0.64" />
            <line x1="650" y1="660" x2="1270" y2="660" strokeWidth="17" stroke="#F2E6CE" strokeOpacity="0.12" />
          </g>
          <g stroke={C.ink} strokeWidth="5" strokeOpacity="0.3" fill="none">
            <path d="M540 1058 L690 912 M640 1072 L850 908 M1210 1060 L1130 900 M1440 1062 L1260 904" />
            <path d="M430 842 l42 -12 M1510 930 l62 14 M1040 1030 l46 6" />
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
            <ellipse cx="3" cy="72" rx="50" ry="13" fill={C.shadow} opacity="0.28" />
            <g transform={`rotate(${ballSpin} 0 0)`}>
              <circle r="43" fill="#E9DFC7" stroke={C.ink} strokeWidth="4" />
              <path d="M-22 -31 L0 -19 L22 -31 M-37 6 L-17 -4 L-23 -25 M37 6 L17 -4 L23 -25 M-12 36 L0 18 L12 36" fill="none" stroke={C.ink} strokeWidth="4" />
              <path d="M0 -19 L0 18" stroke={C.leather} strokeWidth="3" opacity="0.65" />
            </g>
          </g>

          {/* NONO character, code-drawn simplified vector */}
          <g transform={`translate(${nonoX} ${680 + runBob + settleY})`}>
            <ellipse cx="8" cy="242" rx="112" ry="22" fill={C.shadow} opacity="0.26" />

            {/* legs */}
            <g transform={`rotate(${legSwing} 0 160)`} style={{ transformOrigin: '0px 160px' }}>
              <path d="M-34 150 L-66 226 L-28 236 L4 158 Z" fill={C.skin} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              <path d="M-73 222 Q-96 228 -89 241 Q-68 249 -48 238 L-27 232 Z" fill={C.skinLight} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              {/* chalk stripe pair on left foot */}
              <path d="M-82 225 Q-70 220 -53 224" stroke={C.chalk} strokeWidth="9" strokeLinecap="round" fill="none" strokeDasharray="30" strokeDashoffset={34 * stripeProg(0)} />
              <path d="M-78 234 Q-67 231 -52 235" stroke={C.chalk} strokeWidth="8" strokeLinecap="round" fill="none" strokeDasharray="28" strokeDashoffset={32 * stripeProg(1)} />
            </g>
            <g transform={`rotate(${-legSwing} 0 160)`} style={{ transformOrigin: '0px 160px' }}>
              <path d="M28 150 L58 224 L20 238 L-6 158 Z" fill={C.skin} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              <path d="M66 220 Q91 228 82 241 Q58 249 38 238 L18 232 Z" fill={C.skinLight} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              {/* chalk stripe pair on right foot */}
              <path d="M48 224 Q62 219 78 224" stroke={C.chalk} strokeWidth="9" strokeLinecap="round" fill="none" strokeDasharray="30" strokeDashoffset={34 * stripeProg(2)} />
              <path d="M54 234 Q68 230 82 235" stroke={C.chalk} strokeWidth="8" strokeLinecap="round" fill="none" strokeDasharray="28" strokeDashoffset={32 * stripeProg(3)} />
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
