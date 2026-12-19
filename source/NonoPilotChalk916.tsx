// NONO pilot — 9:16 cut (NonoPilotChalk916).
// Re-blocked for vertical, NOT a crop of the 16:9 master: sky band up top,
// court filling the lower two-thirds, Nono + ball re-staged above the Shorts
// caption zone, macro insert re-centred for vertical. Shares palette/easings/
// captions and the chalk-macro insert with the film master via ./shared.
import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
} from 'remotion';
import { Captions } from '../../lib/shorts';
import { FONT_BODY, FONT_SERIF } from '../../fonts';
import { C, clamp, easeOut, easeInOut, rnd, CAPTION_LINES, ChalkMacro } from './shared';

export const compositionConfig = {
  id: 'NonoPilotChalk916',
  durationInSeconds: 6.7,
  fps: 30,
  width: 1080,
  height: 1920,
};

const NonoPilotChalk916: React.FC<{ watermark?: boolean; previsGuides?: boolean }> = ({
  watermark = false,
  previsGuides = false,
}) => {
  const frame = useCurrentFrame();

  // camera: slow push-in + tiny drift
  const camScale = interpolate(frame, [0, 201], [1, 1.05], { ...clamp, easing: easeInOut });
  const camX = interpolate(frame, [0, 201], [0, -10], clamp);

  // sun/haze
  const sunGlow = interpolate(frame, [0, 60, 201], [0.55, 0.82, 0.68], clamp);
  const sunY = interpolate(frame, [0, 201], [310, 300], clamp);

  // composed at frame 0: Nono holds centre; breathing micro-motion only
  const nonoX = 540;
  const legSwing = Math.sin(frame / 3.2) * 3;
  const armSwing = Math.sin(frame / 3.2 + Math.PI) * 3;
  const runBob = Math.sin(frame / 3.8) * 2.5;

  // ball rolls in from the right to rest beside Nono — spin stops with the roll
  const ballX = interpolate(frame, [0, 56], [960, 700], { ...clamp, easing: easeOut });
  const ballSpin = interpolate(frame, [0, 92], [0, 560], { ...clamp, easing: easeOut });
  const ballBounce = Math.abs(Math.sin(frame / 4.2)) * 30 * interpolate(frame, [0, 50, 120], [1, 0.6, 0], clamp);

  // chalk drawing beat (mirrors the film master's windows)
  const stripeProg = (order: number) =>
    interpolate(frame, [72 + order * 16, 100 + order * 16], [1, 0], {
      ...clamp,
      easing: easeInOut,
    });
  const chalkDust = interpolate(frame, [72, 150, 200], [0, 1, 0.25], clamp);

  const titleOp = 1;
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
          transformOrigin: '50% 42%',
        }}
      >
        <svg viewBox="0 0 1080 1920" width="100%" height="100%" style={{ display: 'block' }}>
          <defs>
            <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
              {/* signed golden sky — storyboard/tools/stylekit.py SKY['golden'] */}
              <stop offset="0%" stopColor="#E8D3AC" />
              <stop offset="38%" stopColor="#F2C888" />
              <stop offset="74%" stopColor="#EEAB6C" />
              <stop offset="100%" stopColor="#D98A5A" />
            </linearGradient>
            <radialGradient id="sun" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stopColor="#FFE4AC" stopOpacity="0.95" />
              <stop offset="42%" stopColor="#F2C477" stopOpacity="0.55" />
              <stop offset="100%" stopColor={C.ochre} stopOpacity="0" />
            </radialGradient>
            <linearGradient id="keyFall" x1="1" y1="0" x2="0" y2="0">
              <stop offset="0%" stopColor="#2A211A" stopOpacity="0" />
              <stop offset="55%" stopColor="#2A211A" stopOpacity="0.10" />
              <stop offset="100%" stopColor="#2A211A" stopOpacity="0.26" />
            </linearGradient>
            <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#C9BBA1" />
              <stop offset="22%" stopColor={C.concrete} />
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

          {/* sky + signed sun core */}
          <rect width="1080" height="1920" fill="url(#sky)" />
          <circle cx="780" cy={sunY} r="210" fill="url(#sun)" opacity={Math.min(1, 0.95 * sunGlow)} />
          <circle cx="780" cy={sunY} r="66" fill="#FFE4AC" opacity="0.8" />
          <circle cx="780" cy={sunY} r="40" fill="#FFFDF2" opacity="0.95" />
          {/* gouache cloud bands (stylekit recipe) */}
          <g filter="url(#blur10)" fill="none" strokeLinecap="round">
            <path d="M90 120 q 46 -14 92 -4 q 24 -8 48 2 q 16 5 32 1" stroke={C.paperLight} strokeWidth="18" opacity="0.17" />
            <path d="M420 170 q 52 -12 104 -2 q 26 -7 52 3 q 17 5 34 1" stroke={C.paperLight} strokeWidth="22" opacity="0.15" />
            <path d="M160 240 q 48 -12 96 -2 q 24 -8 48 2 q 16 5 32 1" stroke={C.paperLight} strokeWidth="26" opacity="0.14" />
            <path d="M620 300 q 46 -10 94 -2 q 24 -7 48 2 q 15 5 31 1" stroke={C.paperLight} strokeWidth="30" opacity="0.12" />
          </g>

          {/* distant bairro rooftops (multiplane slowest band) */}
          <g opacity="0.86" filter="url(#roughen)" transform={`translate(${-6 * (frame / 201)} 0)`}>
            <path
              d="M0 500 L0 420 L70 400 L140 424 L210 398 L280 424 L350 400 L420 426 L490 402 L560 428 L630 404 L700 428 L770 406 L840 430 L910 408 L980 432 L1040 412 L1080 424 L1080 520 L0 520 Z"
              fill={C.terracotta}
              opacity="0.62"
            />
            <path
              d="M0 540 L0 468 L120 478 L260 460 L400 480 L540 462 L680 480 L820 464 L950 478 L1080 462 L1080 560 L0 560 Z"
              fill="#A9573A"
              opacity="0.76"
            />
            {[90, 230, 370, 510, 650, 790, 930].map((x, i) => (
              <g key={`win-${x}`}>
                <rect x={x} y={474 + (i % 3) * 8} width={24} height={32} rx="3" fill={C.paperLight} opacity="0.72" />
                <rect x={x + 4} y={480 + (i % 3) * 8} width={16} height={20} fill={C.ochre} opacity="0.5" />
              </g>
            ))}
            <path d="M0 560 L1080 560 L1080 640 L0 640 Z" fill={C.terracotta} opacity="0.5" />
            <path d="M0 600 Q360 566 720 600 T1080 596 L1080 660 L0 660 Z" fill={C.ochre} opacity="0.46" />
          </g>

          {/* wall brush strokes — per-material texture */}
          <g stroke={C.inkSoft} strokeOpacity="0.35" strokeWidth="2" fill="none" strokeLinecap="round">
            <path d="M90 596 q 52 -12 108 -4" />
            <path d="M300 628 q 58 -9 116 -2" />
            <path d="M560 604 q 48 -10 100 -3" />
            <path d="M790 636 q 54 -9 110 -2" />
            <path d="M200 690 q 64 -8 128 -2" />
            <path d="M640 700 q 60 -8 120 -2" />
          </g>

          {/* power lines (mid band) + tree (near band, fastest drift) */}
          <g stroke={C.ink} strokeOpacity="0.48" strokeWidth="3.5" fill="none" transform={`translate(${-4 * (frame / 201)} 0)`}>
            <path d="M0 240 Q300 208 600 248 T1080 224" />
            <path d="M0 286 Q340 258 680 292 T1080 270" strokeWidth="2" />
            <line x1="150" y1="212" x2="150" y2="660" strokeWidth="6" />
            <line x1="930" y1="220" x2="930" y2="668" strokeWidth="6" />
          </g>
          <g transform={`translate(${-12 * (frame / 201)} 0)`}>
            <polygon points="880,642 1000,642 800,706 620,712" fill={C.shadow} opacity="0.16" />
            <path d="M935 660 Q915 566 945 496" stroke={C.leather} strokeWidth="14" fill="none" strokeLinecap="round" />
            <ellipse cx="935" cy="462" rx="88" ry="60" fill={C.bottle} opacity="0.85" />
            <ellipse cx="888" cy="488" rx="66" ry="46" fill="#2F5640" opacity="0.85" />
            <ellipse cx="982" cy="500" rx="52" ry="40" fill="#4A8060" opacity="0.78" />
          </g>

          {/* ground / concrete court */}
          <path d="M0 660 L1080 660 L1080 1920 L0 1920 Z" fill="url(#ground)" />
          <rect x="0" y="660" width="1080" height="1260" fill="url(#keyFall)" />
          <path d="M0 660 L1080 660" stroke={C.ink} strokeOpacity="0.28" strokeWidth="3.5" />

          {/* faded court lines */}
          <g stroke={C.chalk} strokeOpacity="0.7" fill="none" strokeLinejoin="round">
            <path d="M140 1920 L300 900 L780 900 L940 1920" strokeWidth="8" />
            <path d="M280 1920 L352 900" strokeWidth="6" strokeOpacity="0.38" />
            <path d="M810 1920 L738 900" strokeWidth="6" strokeOpacity="0.38" />
            <path d="M540 1420 C655 1420 655 1530 540 1530 C425 1530 425 1420 540 1420 Z" strokeWidth="7" strokeOpacity="0.62" />
            {/* goal seated on the floor plane, posts converging */}
            <path d="M242 1010 L262 780 L826 776 L838 996" strokeWidth="12" strokeOpacity="0.72" />
            <line x1="262" y1="780" x2="826" y2="776" strokeWidth="16" stroke="#F2E6CE" strokeOpacity="0.14" />
          </g>
          <polygon points="250,1012 830,1012 660,1058 330,1062" fill={C.shadow} opacity="0.16" />
          <g stroke={C.ink} strokeWidth="4" strokeOpacity="0.45" fill="none">
            <path d="M300 1852 L410 1740 M380 1868 L540 1742 M700 1856 L640 1744 M860 1860 L720 1746" />
            <path d="M230 780 l30 -9 M880 905 l44 10 M600 1660 l34 4" />
          </g>
          {/* concrete speckle */}
          <g>
            {Array.from({ length: 30 }).map((_, i) => {
              const sx = 60 + rnd(i + 300) * 960;
              const sy = 700 + rnd(i + 340) * 1180;
              return (
                <circle
                  key={`spec-${i}`}
                  cx={sx}
                  cy={sy}
                  r={1.4 + rnd(i + 380) * 2.2}
                  fill={i % 3 === 0 ? C.inkSoft : C.chalkDim}
                  opacity={0.16 + rnd(i + 420) * 0.18}
                />
              );
            })}
          </g>

          {/* dust in air */}
          {Array.from({ length: 24 }).map((_, i) => {
            const px = 80 + rnd(i) * 920 + Math.sin((frame + i * 17) / 42) * 14;
            const py = 320 + rnd(i + 50) * 1480 - ((frame * (0.15 + rnd(i) * 0.25)) % 90);
            const op = 0.14 + 0.3 * rnd(i + 9);
            return <circle key={`dust-${i}`} cx={px} cy={py} r={2 + rnd(i + 3) * 4} fill={C.chalk} opacity={op} />;
          })}

          {/* ball */}
          <g transform={`translate(${ballX} ${900 - ballBounce}) scale(1.25)`}>
            <polygon points="-45,56 45,56 -62,86 -190,86" fill={C.shadow} opacity="0.2" />
            <g transform={`rotate(${ballSpin} 0 0)`}>
              <circle r="43" fill="#E9DFC7" stroke={C.ink} strokeWidth="4" />
              <path d="M-22 -31 L0 -19 L22 -31 M-37 6 L-17 -4 L-23 -25 M37 6 L17 -4 L23 -25 M-12 36 L0 18 L12 36" fill="none" stroke={C.ink} strokeWidth="4" />
              <path d="M0 -19 L0 18" stroke={C.leather} strokeWidth="3" opacity="0.65" />
            </g>
          </g>

          {/* NONO character — re-staged for vertical (feet ≈ y 990, above caption zone) */}
          <g transform={`translate(${nonoX} ${660 + runBob}) scale(1.35)`}>
            <polygon points="-70,246 70,246 -50,338 -318,338" fill={C.shadow} opacity="0.2" />
            {/* legs */}
            <g transform={`rotate(${legSwing} 0 160)`} style={{ transformOrigin: '0px 160px' }}>
              <path d="M-34 150 L-66 226 L-28 236 L4 158 Z" fill={C.skin} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              <path d="M-73 222 Q-96 228 -89 241 Q-68 249 -48 238 L-27 232 Z" fill={C.skinLight} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              {/* chalk stripe pair on left foot — across the instep */}
              <path d="M-92 224 Q-62 218 -32 225" stroke={C.chalk} strokeWidth="6" strokeLinecap="round" fill="none" strokeDasharray="30" strokeDashoffset={34 * stripeProg(0)} opacity="0.86" filter="url(#roughen)" />
              <path d="M-90 235 Q-62 230 -34 236" stroke={C.chalk} strokeWidth="6" strokeLinecap="round" fill="none" strokeDasharray="28" strokeDashoffset={32 * stripeProg(1)} opacity="0.86" filter="url(#roughen)" />
            </g>
            <g transform={`rotate(${-legSwing} 0 160)`} style={{ transformOrigin: '0px 160px' }}>
              <path d="M28 150 L58 224 L20 238 L-6 158 Z" fill={C.skin} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              <path d="M66 220 Q91 228 82 241 Q58 249 38 238 L18 232 Z" fill={C.skinLight} stroke={C.ink} strokeWidth="4" strokeLinejoin="round" />
              {/* chalk stripe pair on right foot — across the instep */}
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
            <ellipse cx="-34" cy="-44" rx="13" ry="6" fill={C.skinLight} opacity="0.5" />
          </g>

          {/* chalk dust puffs around feet during the draw */}
          <g opacity={chalkDust}>
            {Array.from({ length: 14 }).map((_, i) => {
              const a = (i / 14) * Math.PI * 2;
              const r = 34 + rnd(i + 20) * 90;
              return (
                <circle
                  key={`puff-${i}`}
                  cx={540 + Math.cos(a) * r}
                  cy={920 + Math.sin(a) * r * 0.36 - stripeProg(0) * 14}
                  r={3 + rnd(i + 80) * 5}
                  fill={C.chalk}
                  opacity={0.55}
                />
              );
            })}
          </g>

          {/* chalk motif annotation (previs only, gated) */}
          {previsGuides ? (
            <g opacity={guidelineOp}>
              <path d="M70 130 L70 190 M70 130 L140 130" stroke={C.chalk} strokeWidth="5" strokeLinecap="round" />
              <path d="M1010 134 L1010 194 M1010 134 L940 134" stroke={C.chalk} strokeWidth="5" strokeLinecap="round" />
              <circle cx="540" cy="930" r="96" fill="none" stroke={C.chalk} strokeWidth="5" strokeDasharray="14 16" opacity="0.72" />
            </g>
          ) : null}

          {/* vignette/paper grain overlay */}
          <rect width="1080" height="1920" fill="none" filter="url(#grain)" opacity="0.16" />
          <rect width="1080" height="1920" fill="url(#sun)" opacity={0.08 + warmBand * 0.04} />
        </svg>
      </div>

      {/* chalk macro insert — re-centred for vertical (3.2s–5.27s) */}
      <Sequence from={96} durationInFrames={62} layout="none">
        <ChalkMacro feet={[415, 665]} ankleY={620} s={1.5} />
      </Sequence>

      {/* pilot chrome — previs only, gated off for any delivery cut */}
      {previsGuides ? (
        <>
          <div
            style={{
              position: 'absolute',
              left: 60,
              top: 96,
              fontFamily: FONT_SERIF,
              fontSize: 64,
              fontWeight: 700,
              letterSpacing: 10,
              color: C.ink,
              opacity: titleOp,
            }}
          >
            NONO
          </div>
          <div
            style={{
              position: 'absolute',
              left: 62,
              top: 172,
              fontFamily: FONT_BODY,
              fontSize: 22,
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
            right: 48,
            top: 110,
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
      {/* timed PT-BR captions — studio kit, in the Shorts safe zone */}
      <Captions lines={CAPTION_LINES} y={1280} size={58} accent={C.yellow} plate maxWords={4} />
    </AbsoluteFill>
  );
};

export default NonoPilotChalk916;
