// build_family.mjs — NONO G3 styleframe FAMILY (12 beats, D021 kit + sf01 env lineage)
// Frames: fam_A_s01, fam_A_s03, fam_A_s05, fam_A_s07, fam_B_s13, fam_B_s14,
//         fam_C_s21, fam_D_s26, fam_D_s30, fam_E_s35, fam_F_s45, fam_G_s53
// System locked: illustration-outlined-cartoon ink tiers (2.5/2/1.5 px @300px fig)
// Light: W2 table — per-seq sun vector, raking pose-matched shadows, rims+2-tone.
// Interior/stall/dream set pieces built new; court env ported from sf01_court_golden_v2.
import { figure, leg, arm, head, torso, shorts as shortsFn, PAL, KIDS, INK, f } from './nono_kit_v4.mjs';

const W = 1920, H = 1080;
const CHALK = '#F5F0E4', VIOLET = '#3E4C6B', SHAD = '#33395C', OCHRE = '#D89A4A',
      TERRA = '#B85C38', LEATHER = '#6B4630', CONC = '#9B978C', CREAM = '#E8DCC0',
      TIN = '#B9BDBA', GREEN = '#3F6B4F', AMBER = '#C87A3A';

// ---------- adult: Sr. Paulo (inferred palette, logged §21) ----------
const PAULO = {
  skin: '#8C5B42', shade: '#6E4330', shirt: '#7A6E52', shirtShade: '#5F563E', core: '#6B6247',
  trim: '#9A8F6A', shorts: '#575046', shortsShade: '#443E36', patch: LEATHER, patchC: LEATHER,
  hair: '#2E2824', hairHi: '#6A5A4C', hairStyle: 'curls', cheek: null,
};

const STAND = {
  hipL: [-6.4, -48], kneeL: [-7.4, -27.5], ankL: [-5.7, -8.4], footAL: 0,
  hipR: [6.4, -48], kneeR: [7.4, -27.5], ankR: [5.7, -8.4], footAR: 0,
  shL: [-12.5, -71.5], elL: [-16.8, -56.5], wrL: [-17.2, -51], handAL: 95,
  shR: [12.5, -71.5], elR: [16.8, -56.5], wrR: [17.2, -51], handAR: -95,
  headC: [0, -88.4], tilt: 0,
};

// generic kit figure with arbitrary joints (author-space 100u, origin at feet)
export function pose(o) {
  const { view = '34', kid = KIDS.nono, h = 300, x = 0, y = 0, mouth = 'smile',
          tilt = 0, wob = true, ts = 0 } = o; // ts = torso shift (seated)
  const K = typeof kid === 'string' ? KIDS[kid] : kid;
  const nm = typeof kid === 'string' ? kid : (kid === KIDS.nono ? 'nono' : 'other');
  const stripes = o.stripes !== undefined ? o.stripes : nm === 'nono';
  const J = { ...STAND, ...o.J };
  const s = h / 100, px = { o: 2.5 * 100 / h, f: 2.0 * 100 / h, d: 1.5 * 100 / h };
  const T = n => [J[n][0], J[n][1] + ts]; // torso-space point
  const S = inner => ts ? `<g transform="translate(0 ${f(ts)})">${inner}</g>` : inner; // seated shift
  const oA = [`<g transform="translate(${f(x)} ${f(y)}) scale(${f(s)})">`, wob ? '<g filter="url(#wob)">' : '<g>'];
  const foot = view === 'side' ? 'side' : (view === 'back' ? 'back' : 'front');
  if (view === '34') oA.push(S(arm({ sh: T('shL'), el: T('elL'), wr: T('wrL'), handA: J.handAL, s, px, k: K })));
  oA.push(leg({ hip: J.hipL, knee: J.kneeL, ank: J.ankL, footA: J.footAL, s, px, stripes, foot, k: K }));
  oA.push(leg({ hip: J.hipR, knee: J.kneeR, ank: J.ankR, footA: J.footAR, s, px, stripes, foot, k: K }));
  const vw = view === '34' ? 'front' : view;
  oA.push(S(shortsFn(vw, s, px, K)));
  oA.push(S(torso(view === '34' ? '34' : vw, s, px, K)));
  if (view === 'front' || view === 'back') {
    oA.push(S(arm({ sh: T('shL'), el: T('elL'), wr: T('wrL'), handA: J.handAL, s, px, k: K })));
    oA.push(S(arm({ sh: T('shR'), el: T('elR'), wr: T('wrR'), handA: J.handAR, s, px, k: K })));
  } else { // 34 & side: near arm only (R), far arm already behind for 34
    oA.push(S(arm({ sh: T('shR'), el: T('elR'), wr: T('wrR'), handA: J.handAR, s, px, k: K })));
  }
  oA.push(S(`<path d="M-3.4,-77.4 L3.4,-77.4 L3.1,-72.6 L-3.1,-72.6 Z" fill="${K.skin}" stroke="${INK}" stroke-width="${f(px.o)}"/>`));
  const hc = view === 'side' ? [1.5, J.headC[1]] : J.headC;
  oA.push(S(head(hc, view, { mouth, s, px, k: K, tilt })));
  oA.push('</g></g>');
  return oA.join('\n');
}

// ---------- shadows / light ----------
const contact = (x, y, rx = 34, ry = 7, op = 0.32, col = VIOLET, blur = true) =>
  `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${col}" opacity="${op}"${blur ? ' filter="url(#blur3)"' : ''}/>`;
// raking cast: sun up-RIGHT → shadow to LEFT (dir=-1). len = long-axis px.
const cast = (x, y, len = 120, ry = 9, op = 0.3, col = SHAD) =>
  `<ellipse cx="${f(x + len / 2 * -1)}" cy="${f(y + ry * 0.9)}" rx="${f(len / 2)}" ry="${ry}" fill="${col}" opacity="${op}" transform="rotate(-2.5 ${f(x + len / 2 * -1)} ${f(y)})" filter="url(#blur3)"/>`;
const figShadow = (x, y, h, op = 0.3, col = SHAD) =>
  contact(x, y, h * 0.16, h * 0.03, op, col, false) + cast(x, y, h * 0.62, h * 0.028, op * 0.85, col);

// ---------- ball (port of sf01 ball, parameterized) ----------
function ball(x, y, r = 25, rot = 0) {
  const k = r / 25;
  return `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${f(k)})">
<circle cx="0" cy="0" r="25" fill="${CHALK}" stroke="${INK}" stroke-width="2.5"/>
<path d="M0,-10 L8,-4 L5,5 L-5,5 L-8,-4 Z" fill="${INK}"/>
<path d="M16,-8 L22,-2 L19,5 L12,3 Z" fill="${INK}" opacity="0.85"/>
<path d="M-18,-6 L-20,2 L-13,6 L-10,-1 Z" fill="${INK}" opacity="0.85"/>
<path d="M-4,12 L4,14 L2,21 L-6,19 Z" fill="${INK}" opacity="0.85"/>
<path d="M-21,-10 Q-24,4 -16,16 Q-20,2 -17,-8 Z" fill="#C9C2B4"/>
<path d="M-18,12 Q-10,22 2,23 Q-10,24 -18,12 Z" fill="#C9C2B4" opacity="0.8"/>
<path d="M16,-18 Q22,-12 23,-4" fill="none" stroke="${OCHRE}" stroke-width="3.5" stroke-linecap="round"/>
</g>`;
}
// rolling dashes behind a ball moving right→ (trail to the left)
const rollTrail = (x, y, n = 4, sp = 26) => {
  let s = `<g stroke="${CHALK}" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.5">`;
  for (let i = 0; i < n; i++) s += `<path d="M${x - 40 - i * sp},${y + 6} q${sp * 0.5},-7 ${sp},0"/>`;
  return s + '</g>';
};

// ---------- props ----------
function radio(x, y, k = 1, arcs = 2, col = '#5C6B78') {
  let s = `<g transform="translate(${x} ${y}) scale(${k})">
<path d="M-34,-18 L34,-18 L36,16 L-32,16 Z" fill="${col}" stroke="${INK}" stroke-width="2.4"/>
<path d="M-34,-18 L34,-18 L33,-12 L-33,-12 Z" fill="#4A5763" opacity="0.7"/>
<rect x="-24" y="-8" width="26" height="18" rx="2" fill="#3A4650" stroke="${INK}" stroke-width="1.4"/>
<path d="M-20,-5 L-2,-5 M-20,1 L-2,1 M-20,7 L-6,7" stroke="${CHALK}" stroke-width="1.2" opacity="0.5"/>
<circle cx="18" cy="-1" r="5" fill="${CREAM}" stroke="${INK}" stroke-width="1.6"/>
<circle cx="18" cy="-1" r="1.6" fill="${INK}"/>
<path d="M28,-18 L40,-40" stroke="${INK}" stroke-width="2.2" stroke-linecap="round"/>
</g>`;
  if (arcs > 0) s += `<g stroke="${CHALK}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity="0.6">
<path d="M${x + 44 * k},${y - 30 * k} q${10 * k},${-8 * k} ${6 * k},${-20 * k}"/>
${arcs > 1 ? `<path d="M${x + 54 * k},${y - 22 * k} q${16 * k},${-12 * k} ${10 * k},${-30 * k}"/>` : ''}</g>`;
  return s;
}
function coinStack(x, y, n, r = 13) {
  let s = `<g stroke="${INK}" stroke-width="1.6">`;
  for (let i = 0; i < n; i++) s += `<ellipse cx="${x}" cy="${y - i * 6}" rx="${r}" ry="${r * 0.38}" fill="${i ? '#C89B4A' : '#E3B23C'}"/>`;
  s += `<path d="M${x - r * 0.5},${y - (n - 1) * 6 - 2} q${r * 0.5},${-4} ${r},${0}" stroke="#F2D9A8" stroke-width="2" fill="none"/></g>`;
  return s;
}
const coin = (x, y, r = 11) => `<g transform="translate(${x} ${y})"><ellipse cx="0" cy="0" rx="${r}" ry="${r * 0.42}" fill="#E3B23C" stroke="${INK}" stroke-width="1.7"/><path d="M${-r * 0.55},${-r * 0.12} q${r * 0.55},${-4} ${r * 1.1},0" stroke="#F7E3B2" stroke-width="1.8" fill="none"/></g>`;
function tin(x, y, w = 92, h = 52) {
  return `<g transform="translate(${x} ${y})">
<path d="M${-w / 2},${-h / 2} L${w / 2},${-h / 2} L${w / 2},${h / 2} L${-w / 2},${h / 2} Z" fill="#A9AEB0" stroke="${INK}" stroke-width="2.4"/>
<path d="M${-w / 2},${-h / 2} L${-w / 2 + 14},${-h / 2} L${-w / 2 + 14},${h / 2} L${-w / 2},${h / 2} Z" fill="#92989B" opacity="0.9"/>
<path d="M${-w / 2 + 6},${-h / 2 + 8} L${w / 2 - 6},${-h / 2 + 8} L${w / 2 - 6},${h / 2 - 6} L${-w / 2 + 6},${h / 2 - 6} Z" fill="#8E9497" opacity="0.7"/>
<ellipse cx="0" cy="${-h / 2 + 2}" rx="${w / 2}" ry="7" fill="#B8BDBB" stroke="${INK}" stroke-width="2.2"/>
${coin(-12, -8, 10)}${coin(8, -4, 10)}${coin(-2, -14, 9)}
<path d="M${w / 2 - 4},${-h / 2 - 6} q6,-14 -2,-26" stroke="${INK}" stroke-width="2" fill="none" opacity="0.6"/>
</g>`;
}
const saucerBills = (x, y, k = 1) => `<g transform="translate(${x} ${y}) scale(${k})">
<path d="M-80,-30 L20,-40 L78,-16 L64,26 L-58,34 Z" fill="#EADFC2" stroke="${INK}" stroke-width="1.8" opacity="0.95"/>
<path d="M-52,-14 L-8,-24 L44,-14 L30,16 L-40,20 Z" fill="#F5EFE0" stroke="${INK}" stroke-width="1.2" opacity="0.9"/>
<path d="M-36,-10 L24,-16 M-34,0 L26,-6 M-32,10 L20,5" stroke="#C9B896" stroke-width="2.6" stroke-linecap="round" opacity="0.9"/>
<ellipse cx="4" cy="2" rx="58" ry="20" fill="#D9CDB2" stroke="${INK}" stroke-width="2.4"/>
<ellipse cx="4" cy="0" rx="44" ry="13" fill="#EFE6CF" stroke="${INK}" stroke-width="1.4" opacity="0.8"/>
</g>`;
function sack(x, y, w = 70, h = 92, tilt = -4) {
  return `<g transform="translate(${x} ${y}) rotate(${tilt})">
<path d="M${-w / 2},${h} Q${-w / 2 - 8},${h * 0.35} ${-w * 0.22},${h * 0.16} L${-w * 0.16},0 L${w * 0.16},0 L${w * 0.22},${h * 0.16} Q${w / 2 + 8},${h * 0.35} ${w / 2},${h} Z" fill="#C8B58E" stroke="${INK}" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M${-w * 0.16},0 L${w * 0.16},0 L${w * 0.1},${-16} Q0,${-22} ${-w * 0.1},${-16} Z" fill="#B8A47C" stroke="${INK}" stroke-width="2.2"/>
<path d="M${-w * 0.1},${-16} q${w * 0.1},${6} ${w * 0.2},0" stroke="${INK}" stroke-width="2" fill="none"/>
<path d="M${-w / 2 + 10},${h * 0.55} q${w * 0.2},${10} ${w * 0.45},${2}" stroke="${INK}" stroke-width="1.4" fill="none" opacity="0.45"/>
<path d="M${-w / 2 + 14},${h * 0.3} q${w * 0.12},${6} ${w * 0.3},${3}" stroke="${INK}" stroke-width="1.2" fill="none" opacity="0.35"/>
<path d="M${w / 2 - 16},${h * 0.7} q${-w * 0.1},${12} ${-w * 0.24},${10}" stroke="${INK}" stroke-width="1.2" fill="none" opacity="0.3"/>
</g>`;
}
function toolbox(x, y, k = 1) {
  return `<g transform="translate(${x} ${y}) scale(${k})">
<path d="M-46,-14 L46,-14 L46,18 L-46,18 Z" fill="#8A4A34" stroke="${INK}" stroke-width="2.6"/>
<path d="M-46,-14 L-46,-22 Q-46,-26 -40,-26 L40,-26 Q46,-26 46,-22 L46,-14 Z" fill="#9A5A40" stroke="${INK}" stroke-width="2.6"/>
<path d="M-12,-26 Q0,-40 12,-26" fill="none" stroke="${INK}" stroke-width="3"/>
<rect x="-8" y="-16" width="16" height="8" rx="2" fill="${TIN}" stroke="${INK}" stroke-width="1.8"/>
<path d="M-46,2 L46,2" stroke="${INK}" stroke-width="1.2" opacity="0.4"/>
</g>`;
}
function canItem(x, y, k = 1, rot = 0) {
  return `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${k})">
<rect x="-9" y="-14" width="18" height="28" rx="4" fill="${TIN}" stroke="${INK}" stroke-width="2.2"/>
<path d="M-9,-8 L9,-8" stroke="${INK}" stroke-width="1.2" opacity="0.5"/>
<ellipse cx="0" cy="-14" rx="9" ry="3" fill="#CDD2CF" stroke="${INK}" stroke-width="1.8"/>
<path d="M6,-12 L9,-2" stroke="#F5F0E4" stroke-width="2" stroke-linecap="round" opacity="0.8"/>
</g>`;
}
function crate(x, y, k = 1) {
  let s = `<g transform="translate(${x} ${y}) scale(${k})">`;
  const bx = [[-40, '#3F6B4F'], [-16, '#4A7A5C'], [8, '#365C44'], [30, '#44684F']];
  for (const [dx, c] of bx) s += `<path d="M${dx},-34 q5,-8 10,0 l-2,30 q-3,4 -6,0 Z" fill="${c}" stroke="${INK}" stroke-width="2"/>`;
  s += `<path d="M-52,-6 L52,-6 L48,22 L-48,22 Z" fill="#A8834F" stroke="${INK}" stroke-width="2.6"/>
<path d="M-52,-6 L52,-6" stroke="${INK}" stroke-width="1.2" opacity="0.5"/>
<path d="M-44,2 L44,2 M-42,10 L42,10" stroke="${INK}" stroke-width="1.4" opacity="0.45"/></g>`;
  return s;
}
// worn leather pair (the loved pair) + cheap canvas pair — side profile shoes
function shoeLeather(x, y, k = 1, flip = 1) {
  return `<g transform="translate(${x} ${y}) scale(${flip * k},${k})">
<path d="M-34,10 Q-38,2 -30,-2 L-12,-12 Q6,-18 20,-10 Q34,-4 36,4 L34,10 Z" fill="#7A4A30" stroke="${INK}" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M-36,10 L36,10 L34,16 Q0,20 -34,16 Z" fill="#5A3624" stroke="${INK}" stroke-width="2.4"/>
<path d="M-16,-11 L-2,-4 M-8,-14 L4,-8 M0,-16 L10,-11" stroke="${CHALK}" stroke-width="2" stroke-linecap="round" opacity="0.9"/>
<path d="M22,-10 q6,2 8,6" stroke="#9A6A48" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<path d="M-30,4 q10,-3 22,0" stroke="${INK}" stroke-width="1.2" opacity="0.4" fill="none"/>
</g>`;
}
function shoeCheap(x, y, k = 1, flip = 1) {
  return `<g transform="translate(${x} ${y}) scale(${flip * k},${k})">
<path d="M-32,10 Q-34,0 -24,-4 L-10,-10 Q4,-14 14,-8 Q26,-2 28,6 L26,10 Z" fill="${CREAM}" stroke="${INK}" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M-34,10 L28,10 L26,16 Q-4,18 -32,15 Z" fill="#8F8B80" stroke="${INK}" stroke-width="2.4"/>
<path d="M-24,-4 L-24,8 M-10,-10 L-10,7 M4,-12 L4,8" stroke="#C9BCA4" stroke-width="1.6" opacity="0.9"/>
<path d="M-20,-8 L-8,-12" stroke="${INK}" stroke-width="1.4" opacity="0.4"/>
</g>`;
}
const tag = (x, y, rot = 8, k = 1) => `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${k})"><rect x="-14" y="-9" width="28" height="18" rx="2" fill="#F5EFE0" stroke="${INK}" stroke-width="1.8"/><circle cx="-8" cy="0" r="2" fill="none" stroke="${INK}" stroke-width="1.2"/></g>`;
const tagDots = (x, y, rot = 8, k = 1, n = 1) => `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${k})"><rect x="-14" y="-9" width="28" height="18" rx="2" fill="#F5EFE0" stroke="${INK}" stroke-width="1.8"/>${Array.from({length:n},(_,n2)=>`<circle cx="${-8 + n2*7}" cy="0" r="2" fill="none" stroke="${INK}" stroke-width="1.2"/>`).join('')}</g>`;

// explicit keeper cap (readable at mid-shot scale): green dome + brim over the head
function capOn(x, y, h, dir = 1) {
  const s = h / 100, hy = y - 88.4 * s;
  const rx = 12.6 * s, ry = 7.4 * s, sw = Math.max(1.6, 2.4 * s);
  return `<g transform="translate(${x} ${hy}) scale(${dir} 1)">
<path d="M${-rx},${-1} Q${-rx},${-ry} 0,${-ry} Q${rx * 0.85},${-ry} ${rx * 0.92},${-2} Q${rx * 0.5},${2.4} 0,${1.6} Q${-rx * 0.6},${2.2} ${-rx},${-1} Z" fill="#3F6B4F" stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round"/>
<path d="M${rx * 0.55},${-3.4} Q${rx * 1.6},${-5} ${rx * 1.7},${-0.8} Q${rx * 1.35},${3} ${rx * 0.5},${2} Z" fill="#35563F" stroke="${INK}" stroke-width="${sw * 0.85}" stroke-linejoin="round"/>
<circle cx="0" cy="${-ry * 0.62}" r="${Math.max(1.6, 2.1 * s)}" fill="#35563F" stroke="${INK}" stroke-width="${Math.max(1, 1.1 * s)}"/></g>`;
}

function chalkStub(x, y, a = -40, k = 1) {
  return `<g transform="translate(${x} ${y}) rotate(${a}) scale(${k})"><rect x="-16" y="-5" width="32" height="10" rx="4" fill="${CHALK}" stroke="${INK}" stroke-width="2"/><path d="M-16,-2 L-16,3" stroke="#D9CDB2" stroke-width="2.4" stroke-linecap="round"/></g>`;
}
function bulb(x, y, glowR = 120) {
  return `<line x1="${x}" y1="0" x2="${x}" y2="${y}" stroke="${INK}" stroke-width="3"/>
<ellipse cx="${x}" cy="${y + 26}" rx="${glowR}" ry="${glowR * 0.8}" fill="#F2C46A" opacity="0.28" filter="url(#blur14)"/>
<ellipse cx="${x}" cy="${y + 22}" rx="${glowR * 0.55}" ry="${glowR * 0.45}" fill="#F7DFA6" opacity="0.4" filter="url(#blur8)"/>
<circle cx="${x}" cy="${y + 10}" r="11" fill="#F7E3B2" stroke="${INK}" stroke-width="2.4"/>
<path d="M${x - 7},${y + 19} Q${x},${y + 26} ${x + 7},${y + 19}" fill="none" stroke="${INK}" stroke-width="2"/>
<rect x="${x - 6}" y="${y - 2}" width="12" height="6" rx="2" fill="#8F8B80" stroke="${INK}" stroke-width="1.6"/>`;
}
const soundArc = (x, y, k = 1, flip = 1, op = 0.5) => `<g stroke="${CHALK}" fill="none" stroke-linecap="round" opacity="${op}" stroke-width="2.6">
<path d="M${x},${y} q${8 * k * flip},${-7 * k} ${5 * k * flip},${-17 * k}"/>
<path d="M${x + 10 * k * flip},${y + 4 * k} q${13 * k * flip},${-11 * k} ${8 * k * flip},${-27 * k}"/></g>`;

// ---------- defs (per-mode gradients) ----------
function defs(L) {
  return `<defs>
<filter id="wob" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="1" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.4" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="wobLite" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="1" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.5" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="wobBg" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="1" seed="11" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.1" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="blur3" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="blur5" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="blur8" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="blur14" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="blur26" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="26"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="2" seed="15" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0.23  0 0 0 0 0.18  0 0 0 0 0.12  0.62 0.62 0.62 0 0"/></filter>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">${L.sky.map(s => `<stop offset="${s[0]}" stop-color="${s[1]}"/>`).join('')}</linearGradient>
<radialGradient id="sunHalo" cx="0.5" cy="0.5" r="0.5"><stop offset="0%" stop-color="${L.halo}" stop-opacity="0.95"/><stop offset="55%" stop-color="${L.halo}" stop-opacity="0.55"/><stop offset="100%" stop-color="${L.halo}" stop-opacity="0"/></radialGradient>
<linearGradient id="wall" x1="0" y1="0" x2="1" y2="0">${L.wall.map(s => `<stop offset="${s[0]}" stop-color="${s[1]}"/>`).join('')}</linearGradient>
<linearGradient id="court" x1="0" y1="0" x2="1" y2="0">${L.court.map(s => `<stop offset="${s[0]}" stop-color="${s[1]}"/>`).join('')}</linearGradient>
<linearGradient id="sunWash" x1="1" y1="0" x2="0" y2="0"><stop offset="0%" stop-color="${L.wash}" stop-opacity="${L.washOp}"/><stop offset="45%" stop-color="${L.wash}" stop-opacity="${L.washOp * 0.33}"/><stop offset="100%" stop-color="${L.wash}" stop-opacity="0"/></linearGradient>
<linearGradient id="courtDepth" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="${L.depth}" stop-opacity="0.5"/><stop offset="35%" stop-color="${L.depth}" stop-opacity="0.12"/><stop offset="100%" stop-color="${L.depthDark}" stop-opacity="0.28"/></linearGradient>
<radialGradient id="vig" cx="0.5" cy="0.46" r="0.75"><stop offset="0%" stop-color="${L.vig}" stop-opacity="0"/><stop offset="78%" stop-color="${L.vig}" stop-opacity="0"/><stop offset="100%" stop-color="${L.vig}" stop-opacity="${L.vigOp}"/></radialGradient>
</defs>`;
}

// ---------- court environment (ported from sf01_court_golden_v2) ----------
function courtEnv(L) {
  const o = [];
  o.push(`<rect x="0" y="0" width="1920" height="700" fill="url(#sky)"/>`);
  if (L.sun) {
    o.push(`<ellipse cx="${L.sun[0]}" cy="${L.sun[1]}" rx="${L.sunR}" ry="${L.sunR}" fill="url(#sunHalo)"/>`);
    o.push(`<ellipse cx="${L.sun[0]}" cy="${L.sun[1]}" rx="${L.sunR * 1.45}" ry="${L.sunR * 1.45}" fill="url(#sunHalo)" opacity="0.5"/>`);
    o.push(`<circle cx="${L.sun[0]}" cy="${L.sun[1]}" r="${L.sunCore}" fill="${L.sunFill}"/>`);
    o.push(`<circle cx="${L.sun[0]}" cy="${L.sun[1]}" r="${L.sunCore}" fill="#FDF3DC" opacity="0.6"/>`);
    o.push(`<circle cx="${L.sun[0]}" cy="${L.sun[1]}" r="${L.sunCore * 1.06}" fill="none" stroke="#FDF3DC" stroke-width="3" opacity="0.3"/>`);
  }
  o.push(`<path d="M392,302 Q401,295 410,302 Q419,295 428,302 M452,282 Q459,276 466,282 Q473,276 480,282" fill="none" stroke="${INK}" stroke-width="1.5" opacity="0.45" stroke-linecap="round" filter="url(#wobBg)"/>`);
  // rooftops
  o.push(`<g filter="url(#wobBg)">
<g stroke="${INK}" stroke-opacity="0.15" stroke-width="0.8" fill="${L.roofFar}"><path d="M0,470 L0,452 L70,442 L150,454 L150,470 Z M150,470 L150,455 L230,445 L315,456 L315,470 Z M315,470 L315,454 L400,443 L490,456 L490,470 Z M490,470 L490,455 L580,444 L675,456 L675,470 Z M675,470 L675,453 L770,442 L870,455 L870,470 Z M870,470 L870,455 L960,444 L1055,456 L1055,470 Z M1055,470 L1055,453 L1150,442 L1250,455 L1250,470 Z M1250,470 L1250,455 L1345,444 L1440,456 L1440,470 Z M1440,470 L1440,454 L1535,443 L1630,455 L1630,470 Z M1630,470 L1630,455 L1725,444 L1820,456 L1820,470 Z M1820,470 L1820,454 L1876,445 L1920,452 L1920,470 Z"/></g>
<g stroke="${INK}" stroke-opacity="0.25" stroke-width="0.9">
<path d="M0,540 L0,468 L60,455 L130,470 L130,540 Z" fill="${L.roofA}"/><path d="M130,540 L130,478 L195,462 L262,476 L262,540 Z" fill="${L.roofB}"/><path d="M262,540 L262,472 L330,458 L400,474 L400,540 Z" fill="${L.roofC}"/><path d="M400,540 L400,480 L468,468 L540,482 L540,540 Z" fill="${L.roofB}"/><path d="M540,540 L540,470 L610,452 L688,470 L688,540 Z" fill="${L.roofD}"/><path d="M688,540 L688,478 L758,464 L826,478 L826,540 Z" fill="${L.roofC}"/><path d="M826,540 L826,468 L898,452 L966,470 L966,540 Z" fill="${L.roofA}"/><path d="M966,540 L966,480 L1032,468 L1104,480 L1104,540 Z" fill="${L.roofB}"/><path d="M1104,540 L1104,472 L1174,456 L1244,472 L1244,540 Z" fill="${L.roofC}"/><path d="M1244,540 L1244,476 L1312,462 L1382,476 L1382,540 Z" fill="${L.roofD}"/><path d="M1382,540 L1382,470 L1452,454 L1522,472 L1522,540 Z" fill="${L.roofA}"/><path d="M1522,540 L1522,478 L1592,464 L1662,478 L1662,540 Z" fill="${L.roofB}"/><path d="M1662,540 L1662,468 L1732,458 L1796,474 L1796,540 Z" fill="${L.roofC}"/><path d="M1802,540 L1802,480 L1862,472 L1920,482 L1920,540 Z" fill="${L.roofA}"/></g>
<g stroke="${INK}" stroke-opacity="0.3" stroke-width="0.9" fill="${L.roofProp}"><rect x="70" y="432" width="34" height="26" rx="2"/><rect x="620" y="426" width="30" height="24" rx="2"/><rect x="1130" y="430" width="34" height="26" rx="2"/><rect x="1700" y="428" width="30" height="24" rx="2"/><path d="M220,462 L220,438 M212,442 L228,442 M580,468 L580,444 M574,448 L586,448 M1500,462 L1500,438 M1494,442 L1506,442" fill="none"/></g></g>`);
  if (L.windows) o.push(`<g fill="${L.winCol}" opacity="0.85">${L.windows.map(w => `<rect x="${w[0]}" y="${w[1]}" width="16" height="11" rx="1"/>`).join('')}</g>`);
  o.push(`<rect x="0" y="400" width="1920" height="148" fill="${L.hazeCol}" opacity="${L.hazeOp}"/>`);
  o.push(`<rect x="0" y="470" width="1920" height="72" fill="${L.hazeCol}" opacity="${L.hazeOp * 0.6}"/>`);
  // wall
  o.push(`<rect x="0" y="540" width="1920" height="108" fill="url(#wall)"/>`);
  o.push(`<g filter="url(#wobLite)"><path d="M0,542 L1920,542" stroke="${INK}" stroke-width="1.4" opacity="0.5"/>
<path d="M1200,544 L1920,544" stroke="${L.copeCol}" stroke-width="2.4" opacity="${L.copeOp}"/>
<path d="M180,560 Q205,540 230,562 Q242,574 226,586 Q204,598 188,584 Q174,570 180,560 Z" fill="none" stroke="${CHALK}" stroke-width="3" opacity="0.5"/>
<path d="M268,588 L268,556 L292,580 L292,552" fill="none" stroke="${INK}" stroke-width="1.6" opacity="0.3"/>
<path d="M470,566 L520,562 L518,616 L472,620 Z" fill="${L.repairA}" opacity="0.35"/>
<path d="M1520,570 L1568,566 L1566,618 L1522,622 Z" fill="${L.repairB}" opacity="0.35"/>
<path d="M840,556 L866,566 L858,592 L880,606" fill="none" stroke="${INK}" stroke-width="1" opacity="0.2"/>
<path d="M1690,552 L1712,564 L1704,590" fill="none" stroke="${INK}" stroke-width="1" opacity="0.2"/>
<ellipse cx="920" cy="582" rx="125" ry="18" fill="${L.treeShad}" opacity="0.3" filter="url(#blur5)"/></g>`);
  // tree
  o.push(`<ellipse cx="880" cy="522" rx="125" ry="9" fill="${L.treeShad}" opacity="0.32" filter="url(#blur3)"/>`);
  o.push(`<g filter="url(#wobLite)">
<path d="M986,505 C984,490 983,477 980,460 L1010,458 C1006,476 1006,491 1010,505 Z" fill="${LEATHER}" stroke="${INK}" stroke-width="1.5" stroke-opacity="0.85" stroke-linejoin="round"/>
<path d="M982,505 Q986,499 992,497" stroke="${LEATHER}" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M988,474 Q972,464 964,450 M1000,470 Q1012,458 1018,446" stroke="${LEATHER}" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M928,470 Q916,442 936,420 Q928,396 954,386 Q958,362 984,362 Q1002,348 1024,362 Q1048,354 1060,374 Q1082,378 1086,402 Q1102,416 1092,438 Q1104,458 1086,470 Q1092,488 1070,494 Q1048,502 1028,494 Q1004,504 984,494 Q962,500 946,488 Q926,486 928,470 Z" fill="${GREEN}" stroke="${INK}" stroke-width="1.5" stroke-opacity="0.8" stroke-linejoin="round"/>
<path d="M962,388 Q956,410 964,428 M1014,366 Q1020,388 1010,406 M1066,404 Q1054,420 1058,438" fill="none" stroke="${INK}" stroke-width="1" opacity="0.5" stroke-linecap="round"/>
<path d="M934,452 Q928,466 942,476 Q930,480 922,470 Q918,456 934,452 Z" fill="${L.leafShad}"/>
<path d="M952,472 Q966,482 986,478 Q972,488 952,482 Z" fill="${L.leafShad}" opacity="0.85"/>
<path d="M1026,364 Q1046,358 1058,376 M1064,382 Q1080,386 1084,402" fill="none" stroke="${L.leafRim}" stroke-width="3" opacity="0.7" stroke-linecap="round"/>
<ellipse cx="946" cy="482" rx="4" ry="3.4" fill="#7A6B3A" stroke="${INK}" stroke-width="1"/><ellipse cx="958" cy="487" rx="3.4" ry="2.9" fill="#6E5F35" stroke="${INK}" stroke-width="1"/><ellipse cx="952" cy="474" rx="2.8" ry="2.4" fill="#7A6B3A" stroke="${INK}" stroke-width="1"/><ellipse cx="940" cy="488" rx="2.6" ry="2.2" fill="#6E5F35" stroke="${INK}" stroke-width="1"/></g>`);
  // hedge
  o.push(`<g filter="url(#wobLite)"><path d="M0,652 Q30,624 62,640 Q92,618 124,638 Q156,620 188,640 Q220,622 252,640 Q284,620 316,638 Q348,622 380,640 Q412,620 444,638 Q476,622 508,640 Q540,620 572,638 Q604,622 636,640 Q668,620 700,638 Q732,622 764,640 Q796,620 828,638 Q860,622 892,640 Q924,620 956,638 Q988,622 1020,640 Q1052,620 1084,638 Q1116,622 1148,640 Q1180,620 1212,638 Q1244,622 1276,640 Q1308,620 1340,638 Q1372,622 1404,640 Q1436,620 1468,638 Q1500,622 1532,640 Q1564,620 1596,638 Q1628,622 1660,640 Q1692,620 1724,638 Q1756,622 1788,640 Q1820,620 1852,638 Q1884,622 1920,640 L1920,652 L0,652 Z" fill="${L.hedge}"/>
<path d="M0,640 Q30,624 62,640 Q92,618 124,638 Q156,620 188,640 Q220,622 252,640 Q284,620 316,638 Q348,622 380,640 Q412,620 444,638 Q476,622 508,640 Q540,620 572,638 Q604,622 636,640 Q668,620 700,638 Q732,622 764,640 Q796,620 828,638 Q860,622 892,640 Q924,620 956,638 Q988,622 1020,640 Q1052,620 1084,638 Q1116,622 1148,640 Q1180,620 1212,638 Q1244,622 1276,640 Q1308,620 1340,638 Q1372,622 1404,640 Q1436,620 1468,638 Q1500,622 1532,640 Q1564,620 1596,638 Q1628,622 1660,640 Q1692,620 1724,638 Q1756,622 1788,640 Q1820,620 1852,638 Q1884,622 1920,640" fill="none" stroke="${L.hedgeHi}" stroke-width="2" opacity="0.5"/></g>`);
  // court
  o.push(`<rect x="0" y="628" width="1920" height="20" fill="${L.courtEdge}" opacity="0.18"/>`);
  o.push(`<rect x="0" y="648" width="1920" height="432" fill="url(#court)"/>`);
  o.push(`<rect x="0" y="648" width="1920" height="432" fill="url(#courtDepth)"/>`);
  o.push(`<path d="M120,760 Q240,748 380,756 Q540,766 700,758 Q880,748 1040,756 Q1200,764 1360,756 Q1520,748 1680,756 Q1800,762 1900,756" fill="none" stroke="${L.courtLine}" stroke-width="1.2" opacity="0.35"/>
<path d="M80,930 Q200,918 320,926 Q480,936 640,928 Q820,918 1000,926 Q1180,934 1360,926 Q1560,916 1780,928" fill="none" stroke="${L.courtLine}" stroke-width="1.4" opacity="0.3"/>`);
  o.push(`<rect x="0" y="648" width="1920" height="432" fill="url(#sunWash)"/>`);
  o.push(`<rect x="0" y="648" width="1920" height="16" fill="${VIOLET}" opacity="0.16"/>`);
  o.push(`<g filter="url(#wobLite)" fill="${L.wearCol}" opacity="0.55"><ellipse cx="500" cy="945" rx="150" ry="22"/><ellipse cx="1280" cy="860" rx="105" ry="16"/><ellipse cx="760" cy="1025" rx="185" ry="26"/><ellipse cx="1650" cy="1000" rx="130" ry="20"/></g>`);
  o.push(`<g filter="url(#wobLite)" stroke="${INK}" stroke-width="1.2" opacity="0.25" fill="none" stroke-linecap="round"><path d="M250,930 L280,942 L272,958 L300,968"/><path d="M1440,1010 L1470,1000 L1490,1016"/><path d="M640,1000 L660,1012 L652,1030"/></g>`);
  // markings
  o.push(`<g filter="url(#wob)" stroke="${CHALK}" fill="none" stroke-linecap="round" opacity="${L.markOp}">
<path d="M40,800 Q850,790 1760,796" stroke-width="7"/><path d="M40,800 L-40,1080" stroke-width="8"/><path d="M1760,796 L2050,1080" stroke-width="9"/>
<path d="M172,798 L112,880" stroke-width="6"/><path d="M468,802 L586,892" stroke-width="6"/><path d="M112,880 L586,892" stroke-width="6"/>
<path d="M40,976 Q980,964 1900,976" stroke-width="7"/><ellipse cx="980" cy="975" rx="330" ry="60" stroke-width="7"/><ellipse cx="980" cy="975" rx="10" ry="4" stroke-width="5"/></g>`);
  // goal
  o.push(`<path d="M170,800 L476,806 L392,862 L64,856 Z" fill="${L.shadCol}" opacity="${L.goalShadOp}" filter="url(#blur3)"/>`);
  o.push(`<g><g stroke="${CHALK}" stroke-width="1.2" opacity="0.35" fill="none">
<path d="M210,556 L216,660 L222,790 M290,552 L293,660 L295,792 M370,550 L372,660 L373,794 M436,552 L437,660 L438,796"/>
<path d="M200,620 Q320,650 444,616 M202,686 Q320,718 444,688 M210,752 Q320,776 442,750"/></g>
<path d="M214,790 L438,796" stroke="#8F938F" stroke-width="7" stroke-linecap="round"/>
<path d="M168,545 L172,798" stroke="${TIN}" stroke-width="15" stroke-linecap="round"/><path d="M472,556 L468,802" stroke="${TIN}" stroke-width="15" stroke-linecap="round"/>
<path d="M173,560 L176,780" stroke="#8F938F" stroke-width="3.5" stroke-linecap="round" opacity="0.9"/><path d="M477,572 L474,780" stroke="#8F938F" stroke-width="3.5" stroke-linecap="round" opacity="0.9"/>
<path d="M158,548 L482,559" stroke="${TIN}" stroke-width="16" stroke-linecap="round"/><path d="M160,554 L480,564" stroke="#8F938F" stroke-width="4.5" stroke-linecap="round" opacity="0.9"/>
<g stroke="${INK}" stroke-width="2" fill="none" opacity="0.8"><path d="M168,545 L172,798 M472,556 L468,802"/><path d="M158,548 L482,559"/></g>
<path d="M462,560 L468,558" stroke="${L.glint}" stroke-width="3" stroke-linecap="round" opacity="0.9"/>
<path d="M158,798 L196,798 L192,780 L160,780 Z" fill="${CONC}" stroke="${INK}" stroke-width="2" opacity="0.95"/>
<path d="M452,802 L490,802 L488,784 L454,784 Z" fill="${CONC}" stroke="${INK}" stroke-width="2" opacity="0.95"/></g>`);
  // laundry + wires (kept for wide shots; L.laundry=false to drop)
  if (L.laundry !== false) o.push(`<g filter="url(#wobLite)">
<path d="M252,300 L256,505" stroke="${INK}" stroke-width="7" opacity="0.85" stroke-linecap="round"/>
<path d="M238,318 L272,318 M242,338 L268,338" stroke="${INK}" stroke-width="4" opacity="0.85" stroke-linecap="round"/>
<path d="M0,262 Q480,288 1100,256 Q1520,240 1960,288" stroke="${INK}" stroke-width="2.5" opacity="0.55" fill="none"/>
<path d="M0,318 Q420,338 1010,306 Q1500,284 1960,340" stroke="${INK}" stroke-width="2" opacity="0.45" fill="none"/>
<path d="M254,332 Q320,356 420,364 Q620,372 820,362 Q940,356 1012,348" stroke="${INK}" stroke-width="3" opacity="0.85" fill="none"/>
<path d="M1012,338 L1014,504" stroke="${INK}" stroke-width="5" opacity="0.85" stroke-linecap="round"/>
<circle cx="1013" cy="344" r="3" fill="${INK}" opacity="0.9"/>
<path d="M300,362 L348,366 L344,432 L298,428 Z" fill="${L.clothA}" stroke="${INK}" stroke-width="2" opacity="0.92"/><path d="M300,362 L318,364 L315,430 L298,428 Z" fill="${L.clothAShad}" opacity="0.9"/><path d="M344,366 L348,366 L344,432 L340,432 Z" fill="${L.clothALit}" opacity="0.9"/>
<path d="M560,370 L610,374 L606,440 L560,436 Z" fill="${L.clothB}" stroke="${INK}" stroke-width="2" opacity="0.92"/><path d="M560,370 L580,372 L577,438 L560,436 Z" fill="${L.clothBShad}" opacity="0.85"/><path d="M606,374 L610,374 L606,440 L602,440 Z" fill="${L.clothBLit}" opacity="0.9"/>
<path d="M806,361 L854,363 L852,429 L806,427 Z" fill="${L.clothC}" stroke="${INK}" stroke-width="2" opacity="0.92"/><path d="M806,361 L824,362 L822,428 L806,427 Z" fill="${L.clothCShad}" opacity="0.85"/><path d="M848,363 L854,363 L852,429 L846,429 Z" fill="${L.clothCLit}" opacity="0.9"/></g>`);
  o.push(`<g filter="url(#blur5)" fill="${L.dustCol}"><circle cx="330" cy="905" r="8" opacity="0.4"/><circle cx="560" cy="980" r="5" opacity="0.35"/><circle cx="220" cy="1030" r="6" opacity="0.3"/><circle cx="740" cy="1040" r="7" opacity="0.3"/><circle cx="470" cy="870" r="4" opacity="0.25"/></g>`);
  return o.join('\n');
}

// ---------- light presets (W2 table) ----------
const LIGHT = {
  golden: { // A s01/s03/s05 — low golden sun upper-right
    sky: [['0%', '#E2B578'], ['55%', '#EFCB90'], ['100%', '#F5E3BE']], halo: '#FBE8BC',
    sun: [1545, 240], sunR: 230, sunCore: 96, sunFill: '#F9E7BC',
    wall: [['0%', '#A75B3C'], ['55%', '#B85C38'], ['100%', '#CD7A4E']], copeCol: '#F2D9A8', copeOp: 0.4,
    court: [['0%', '#8A877C'], ['60%', '#9B978C'], ['100%', '#AFA78F']], depth: '#C9BCA4', depthDark: '#5E574C',
    wash: '#F2D9A8', washOp: 0.30, vig: '#C87A3A', vigOp: 0.16, roofFar: '#EADFC2',
    roofA: '#E3C79B', roofB: '#DFC08F', roofC: '#E8DCC0', roofD: '#E0B98C', roofProp: '#D9C4A0',
    hazeCol: '#F5E3BE', hazeOp: 0.34, repairA: '#A7552F', repairB: '#C97A50', treeShad: '#7A3F24',
    leafShad: '#35563F', leafRim: '#D89A4A', hedge: '#46634C', hedgeHi: '#5E8A6C', courtEdge: '#6E3A20',
    courtLine: '#7E786C', wearCol: '#85817A', markOp: 0.88, shadCol: VIOLET, goalShadOp: 0.20,
    glint: '#F7E3B2', clothA: CHALK, clothAShad: '#D9CDB2', clothALit: '#F5E3BE',
    clothB: TERRA, clothBShad: '#9E4A28', clothBLit: '#E8A25E',
    clothC: OCHRE, clothCShad: '#C08034', clothCLit: '#F2D9A8', dustCol: '#F5E3BE',
    grade: '#F7DFA6', gradeOp: 0.08, shad: SHAD, shadOp: 0.3,
  },
  sinking: { // D s26 — sun sinking upper-right, warm fading
    ...null, sky: [['0%', '#D9A470'], ['55%', '#E7C08C'], ['100%', '#F0D8B0']], halo: '#F5D9A0',
    sun: [1600, 350], sunR: 200, sunCore: 84, sunFill: '#F3DCA8',
    wall: [['0%', '#9E5236'], ['55%', '#AC5B3A'], ['100%', '#BE6C46']], copeCol: '#EBCB96', copeOp: 0.35,
    court: [['0%', '#837E72'], ['60%', '#938E82'], ['100%', '#A29A82']], depth: '#C0B098', depthDark: '#4E4A42',
    wash: '#EBCE9C', washOp: 0.24, vig: '#8A6A5A', vigOp: 0.18, roofFar: '#E2D4B8',
    roofA: '#D8BC90', roofB: '#D2B284', roofC: '#DFD2B4', roofD: '#D4AC7E', roofProp: '#CDB896',
    hazeCol: '#EAD8B4', hazeOp: 0.3, repairA: '#9E4E2C', repairB: '#B87048', treeShad: '#6E3A20',
    leafShad: '#2F4E3A', leafRim: '#C8903E', hedge: '#3E5844', hedgeHi: '#527C62', courtEdge: '#63361C',
    courtLine: '#767064', wearCol: '#7C7870', markOp: 0.8, shadCol: VIOLET, goalShadOp: 0.24,
    glint: '#EBCB96', clothA: '#E8DCC0', clothAShad: '#C9BCA0', clothALit: '#F0DFC0',
    clothB: '#A85434', clothBShad: '#8A4228', clothBLit: '#D8925A',
    clothC: '#C68A42', clothCShad: '#A87030', clothCLit: '#EBCB96', dustCol: '#EAD8B4',
    grade: '#EFCB96', gradeOp: 0.07, shad: SHAD, shadOp: 0.34,
  },
  dusk: { // D s30 — blue-violet overtakes, windows lit
    sky: [['0%', '#5E5F82'], ['50%', '#8A7684'], ['100%', '#C99B82']], halo: '#E8B088',
    sun: [1740, 440], sunR: 150, sunCore: 60, sunFill: '#EFC49A',
    wall: [['0%', '#6E4A3C'], ['55%', '#7E5240'], ['100%', '#8E5E48']], copeCol: '#D9B088', copeOp: 0.3,
    court: [['0%', '#6E6A64'], ['60%', '#7C7770'], ['100%', '#8C8378']], depth: '#8E8A96', depthDark: '#3A3640',
    wash: '#D9A87C', washOp: 0.14, vig: '#2E3450', vigOp: 0.28, roofFar: '#B0A08E',
    roofA: '#A08A6E', roofB: '#9A8266', roofC: '#B2A290', roofD: '#9A7C5E', roofProp: '#8E7A60',
    hazeCol: '#B8A08E', hazeOp: 0.26, repairA: '#7E4024', repairB: '#8E5A40', treeShad: '#4A3226',
    leafShad: '#2A4034', leafRim: '#B8863C', hedge: '#33463A', hedgeHi: '#48644E', courtEdge: '#4E3826',
    courtLine: '#6E665C', wearCol: '#6E6A62', markOp: 0.55, shadCol: '#2A3050', goalShadOp: 0.3,
    glint: '#D9B088', clothA: '#C0B4A0', clothAShad: '#A09484', clothALit: '#D9C4A8',
    clothB: '#8A4A34', clothBShad: '#6E3A28', clothBLit: '#B8805A',
    clothC: '#A87A3C', clothCShad: '#8A602C', clothCLit: '#CFA45E', dustCol: '#C9B49A',
    windows: [[86, 500], [156, 502], [356, 498], [556, 500], [760, 498], [950, 500], [1150, 498], [1350, 500], [1550, 498], [1750, 500]],
    winCol: '#E8B05E', grade: '#3E4C6B', gradeOp: 0.12, shad: '#2A3050', shadOp: 0.4,
  },
  peach: { // F s45 — cleanup dusk, sun low right, long horizontal light
    sky: [['0%', '#C97A5A'], ['45%', '#E8A05E'], ['100%', '#F2C98A']], halo: '#F7C98A',
    sun: [1800, 470], sunR: 260, sunCore: 108, sunFill: '#F7D9A0',
    wall: [['0%', '#9A4E36'], ['55%', '#AC5E3C'], ['100%', '#C8764C']], copeCol: '#F2C488', copeOp: 0.45,
    court: [['0%', '#8A7E6E'], ['60%', '#9C8E7A'], ['100%', '#B09C80']], depth: '#D9B48C', depthDark: '#5E4A3A',
    wash: '#F2B878', washOp: 0.34, vig: '#B85C38', vigOp: 0.2, roofFar: '#E0BE94',
    roofA: '#D8A878', roofB: '#D0A070', roofC: '#E4C898', roofD: '#D8A268', roofProp: '#CCAA78',
    hazeCol: '#F2C98A', hazeOp: 0.3, repairA: '#94482C', repairB: '#B87048', treeShad: '#6E3620',
    leafShad: '#3A5038', leafRim: '#E8B05E', hedge: '#46583C', hedgeHi: '#5E7C52', courtEdge: '#6E3E20',
    courtLine: '#8A7E6C', wearCol: '#8A7C68', markOp: 0.78, shadCol: '#4A3050', goalShadOp: 0.24,
    glint: '#F2C488', clothA: '#F2E4C8', clothAShad: '#D9C4A0', clothALit: '#FBE8BC',
    clothB: '#B85C38', clothBShad: '#94482C', clothBLit: '#E8A05E',
    clothC: '#D89A4A', clothCShad: '#B87830', clothCLit: '#F7C98A', dustCol: '#F2C98A',
    windows: [[106, 502], [386, 498], [766, 500], [1166, 498], [1566, 500]], winCol: '#F2C46A',
    grade: '#E8905E', gradeOp: 0.1, shad: '#4A3050', shadOp: 0.38,
  },
  soft: { // G s53 — ordinary warm daylight, higher softer sun
    sky: [['0%', '#C9D2C0'], ['40%', '#E5D8AE'], ['100%', '#F2E4BE']], halo: '#F7E8C0',
    sun: [1500, 190], sunR: 190, sunCore: 80, sunFill: '#F7ECC8',
    wall: [['0%', '#A86242'], ['55%', '#BC7048'], ['100%', '#D0845A']], copeCol: '#F5E0B0', copeOp: 0.4,
    court: [['0%', '#8E8A7E'], ['60%', '#9E988C'], ['100%', '#B2A892']], depth: '#CCC0A8', depthDark: '#625A4E',
    wash: '#F2E0B0', washOp: 0.26, vig: '#B8865A', vigOp: 0.14, roofFar: '#E8DCC4',
    roofA: '#E0C49A', roofB: '#DABC90', roofC: '#E8DCC4', roofD: '#D8B088', roofProp: '#D2C0A0',
    hazeCol: '#F2E4BE', hazeOp: 0.3, repairA: '#A45A34', repairB: '#C87C52', treeShad: '#7A4628',
    leafShad: '#3A5C44', leafRim: '#E0AC5E', hedge: '#4C6850', hedgeHi: '#648C70', courtEdge: '#74421E',
    courtLine: '#807A6E', wearCol: '#8A857C', markOp: 0.85, shadCol: VIOLET, goalShadOp: 0.2,
    glint: '#F5E0B0', clothA: CHALK, clothAShad: '#D9CDB2', clothALit: '#F5E3BE',
    clothB: TERRA, clothBShad: '#9E4A28', clothBLit: '#E8A25E',
    clothC: OCHRE, clothCShad: '#C08034', clothCLit: '#F2D9A8', dustCol: '#F2E4BE',
    grade: '#F7E8C8', gradeOp: 0.06, shad: SHAD, shadOp: 0.28,
  },
};
// D26 wants no windows default; strip it
delete LIGHT.sinking.windows;

const finish = L => `<rect x="0" y="0" width="1920" height="1080" fill="${L.grade}" opacity="${L.gradeOp}"/>
<rect x="0" y="0" width="1920" height="1080" fill="url(#vig)"/>
<rect x="0" y="0" width="1920" height="1080" filter="url(#grain)" opacity="0.26"/>`;

const svgDoc = (inner, defsS) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">${defsS}${inner}</svg>`;

// dust puff (kicked up)
const puff = (x, y, k = 1, op = 0.5) => `<g fill="${CHALK}" filter="url(#blur5)" opacity="${op}"><circle cx="${x}" cy="${y}" r="${10 * k}"/><circle cx="${x + 16 * k}" cy="${y - 8 * k}" r="${7 * k}"/><circle cx="${x - 14 * k}" cy="${y - 5 * k}" r="${6 * k}"/><circle cx="${x + 4 * k}" cy="${y - 16 * k}" r="${5 * k}" opacity="0.7"/></g>`;
// motion arc (chalk double-dash)
const arc = (x, y, w = 60, a = -12, flip = 1, op = 0.65) => `<g transform="translate(${x} ${y}) rotate(${a})" stroke="${CHALK}" fill="none" stroke-linecap="round" opacity="${op}"><path d="M${-w / 2 * flip},0 Q0,${-w * 0.22} ${w / 2 * flip},0" stroke-width="4"/><path d="M${-w / 2 * flip},${9} Q0,${-w * 0.22 + 9} ${w / 2 * flip},${9}" stroke-width="3" opacity="0.7"/></g>`;

// ================= FRAMES =================
const frames = {};

// ---- fam_A_s01 — wide bairro golden-hour establishing, kids small, radio on sill
frames.fam_A_s01 = () => {
  const L = LIGHT.golden;
  let s = courtEnv(L);
  // radio on a sill (right of wall) — radio thread note, no text
  s += `<rect x="1418" y="536" width="122" height="8" fill="#8F938F" stroke="${INK}" stroke-width="1.6" opacity="0.9"/>`;
  s += radio(1478, 528, 0.72, 2);
  // keeper in goal (small)
  s += figShadow(310, 799, 150, 0.26);
  s += pose({ view: '34', kid: 'ze', h: 150, x: 310, y: 799, J: { shL: [-13.5, -71.5], elL: [-22.6, -64.8], wrL: [-27, -56.4], handAL: 60, shR: [13.5, -71.5], elR: [22.6, -64.8], wrR: [27, -56.4], handAR: -60 }, mouth: 'grin' }) + capOn(310, 799, 150);
  // kids small mid-court: Nono + Duda + Kiko
  s += figShadow(1120, 942, 140, 0.28);
  s += pose({ view: '34', kid: 'nono', h: 140, x: 1120, y: 942, mouth: 'grin' });
  s += figShadow(1258, 930, 122, 0.26);
  s += pose({ view: '34', kid: 'duda', h: 122, x: 1258, y: 930, mouth: 'smile' });
  s += figShadow(1392, 920, 108, 0.24);
  s += pose({ view: 'front', kid: 'kiko', h: 108, x: 1392, y: 920, mouth: 'laugh' });
  s += ball(1072, 938, 17) + contact(1072, 960, 20, 4.5, 0.28, VIOLET, false);
  s += finish(L);
  return svgDoc(s, defs(L));
};

// ---- fam_A_s03 — team call: friends waving, Nono barefoot quick
frames.fam_A_s03 = () => {
  const L = LIGHT.golden;
  let s = '';
  // low-close framing: wall+sky compressed at top, court fills frame
  s += `<rect x="0" y="0" width="1920" height="430" fill="url(#sky)"/>`;
  s += `<ellipse cx="1560" cy="80" rx="240" ry="240" fill="url(#sunHalo)"/><ellipse cx="1560" cy="80" rx="340" ry="340" fill="url(#sunHalo)" opacity="0.45"/><circle cx="1560" cy="80" r="88" fill="#F9E7BC"/>`;
  s += `<g filter="url(#wobBg)"><g stroke="${INK}" stroke-opacity="0.2" stroke-width="0.9" fill="${L.roofA}">
<path d="M0,300 L0,262 L90,244 L180,264 L180,300 Z M180,300 L180,266 L280,246 L380,266 L380,300 Z M380,300 L380,264 L480,244 L590,266 L590,300 Z M590,300 L590,268 L690,248 L800,268 L800,300 Z M800,300 L800,266 L910,246 L1020,268 L1020,300 Z M1020,300 L1020,268 L1130,250 L1240,270 L1240,300 Z M1240,300 L1240,266 L1350,248 L1460,268 L1460,300 Z M1460,300 L1460,268 L1570,250 L1680,270 L1680,300 Z M1680,300 L1680,266 L1790,248 L1920,266 L1920,300 Z"/></g></g>`;
  s += `<rect x="0" y="290" width="1920" height="140" fill="url(#wall)"/>`;
  s += `<g filter="url(#wobLite)"><path d="M0,292 L1920,292" stroke="${INK}" stroke-width="1.6" opacity="0.5"/><path d="M1150,296 L1920,296" stroke="${L.copeCol}" stroke-width="3" opacity="0.4"/>
<ellipse cx="880" cy="330" rx="150" ry="20" fill="${L.treeShad}" opacity="0.28" filter="url(#blur5)"/>
<path d="M940,292 C938,270 936,252 932,230 L976,228 C970,254 970,272 976,292 Z" fill="${LEATHER}" stroke="${INK}" stroke-width="2" stroke-opacity="0.85"/>
<path d="M872,230 Q856,214 846,196 M866,262 Q848,248 838,232" stroke="${LEATHER}" stroke-width="9" fill="none" stroke-linecap="round"/>
<path d="M806,268 Q790,236 816,210 Q808,180 842,170 Q846,142 878,142 Q900,126 928,142 Q958,134 972,158 Q998,164 1004,192 Q1022,210 1010,236 Q1024,260 1002,268 Q1008,290 980,296 Q952,306 926,296 Q896,308 872,296 Q846,294 848,268 Z" fill="${GREEN}" stroke="${INK}" stroke-width="2" stroke-opacity="0.8" stroke-linejoin="round"/>
<path d="M826,244 Q818,262 836,276 Q820,282 810,268 Q806,250 826,244 Z" fill="${L.leafShad}"/>
<path d="M948,168 Q972,162 986,182" fill="none" stroke="${L.leafRim}" stroke-width="4" opacity="0.7" stroke-linecap="round"/></g>`;
  s += `<g filter="url(#wobLite)"><path d="M0,432 Q40,396 84,420 Q124,388 168,418 Q212,388 256,420 Q300,388 344,418 Q388,388 432,420 Q476,388 520,418 Q564,388 608,420 Q652,388 696,418 Q740,388 784,420 Q828,388 872,418 Q916,388 960,420 Q1004,388 1048,418 Q1092,388 1136,420 Q1180,388 1224,418 Q1268,388 1312,420 Q1356,388 1400,418 Q1444,388 1488,420 Q1532,388 1576,418 Q1620,388 1664,420 Q1708,388 1752,418 Q1796,388 1840,420 Q1884,396 1920,418 L1920,432 L0,432 Z" fill="${L.hedge}"/>
<path d="M0,418 Q40,396 84,420 Q124,388 168,418 Q212,388 256,420 Q300,388 344,418 Q388,388 432,420 Q476,388 520,418 Q564,388 608,420 Q652,388 696,418 Q740,388 784,420 Q828,388 872,418 Q916,388 960,420 Q1004,388 1048,418 Q1092,388 1136,420 Q1180,388 1224,418 Q1268,388 1312,420 Q1356,388 1400,418 Q1444,388 1488,420 Q1532,388 1576,418 Q1620,388 1664,420 Q1708,388 1752,418 Q1796,388 1840,420 Q1884,396 1920,418" fill="none" stroke="${L.hedgeHi}" stroke-width="2.5" opacity="0.5"/></g>`;
  s += `<rect x="0" y="410" width="1920" height="670" fill="url(#court)"/><rect x="0" y="410" width="1920" height="670" fill="url(#courtDepth)"/>`;
  s += `<rect x="0" y="410" width="1920" height="670" fill="url(#sunWash)"/>`;
  s += `<g filter="url(#wobLite)" fill="${L.wearCol}" opacity="0.55"><ellipse cx="420" cy="700" rx="240" ry="38"/><ellipse cx="1500" cy="620" rx="180" ry="28"/><ellipse cx="980" cy="1000" rx="300" ry="46"/></g>`;
  s += `<g filter="url(#wob)" stroke="${CHALK}" fill="none" stroke-linecap="round" opacity="0.8"><path d="M60,470 Q900,452 1880,466" stroke-width="9"/><path d="M240,470 L120,1080" stroke-width="11"/><path d="M1720,468 L1980,1080" stroke-width="12"/></g>`;
  // friends waving (LAUGH eyes-shut) — custom wave joints
  const wave = {
    hipL: [-6.4, -48], kneeL: [-9, -27.5], ankL: [-7, -8.4], footAL: 8,
    hipR: [6.4, -48], kneeR: [9.4, -27.5], ankR: [8.7, -8.4], footAR: -6,
    shL: [-12.5, -71.5], elL: [-21, -79], wrL: [-25, -88], handAL: 148,
    shR: [12.5, -71.5], elR: [21, -80], wrR: [26, -89], handAR: -148,
  };
  s += figShadow(660, 962, 300, 0.3) + cast(660, 962, 210, 9, 0.26);
  s += pose({ view: '34', kid: 'duda', h: 300, x: 660, y: 962, J: wave, mouth: 'laugh', tilt: -4 });
  s += figShadow(985, 940, 268, 0.28) + cast(985, 940, 190, 8, 0.24);
  s += pose({ view: 'front', kid: 'kiko', h: 268, x: 985, y: 940, J: { ...wave, shL: [-12.5, -71.5], elL: [-20, -78], wrL: [-23.5, -87], handAL: 150, shR: [12.5, -71.5], elR: [20.5, -79], wrR: [25, -88], handAR: -150 }, mouth: 'laugh', tilt: 3 });
  // Nono barefoot quick (dribble run) + dust
  s += figShadow(1400, 1000, 340, 0.32) + cast(1400, 1000, 240, 10, 0.28);
  s += pose({ view: '34', kid: 'nono', h: 340, x: 1400, y: 1000, mouth: 'grin', tilt: 5 });
  s += puff(1268, 968, 1.6, 0.55) + puff(1220, 1000, 1.1, 0.4);
  s += arc(1250, 930, 90, -18, 1, 0.6);
  s += ball(1290, 990, 26) + contact(1290, 1016, 24, 5, 0.28, VIOLET, false);
  s += `<g filter="url(#blur5)" fill="${L.dustCol}"><circle cx="330" cy="700" r="8" opacity="0.4"/><circle cx="560" cy="820" r="5" opacity="0.35"/><circle cx="1800" cy="760" r="6" opacity="0.3"/></g>`;
  s += finish(L);
  return svgDoc(s, defs(L));
};

// ---- fam_A_s05 — HERO MACRO: hands drawing two chalk stripes per foot
frames.fam_A_s05 = () => {
  const L = LIGHT.golden;
  let s = '';
  // cracked concrete close
  s += `<rect x="0" y="0" width="1920" height="1080" fill="url(#court)"/><rect x="0" y="0" width="1920" height="1080" fill="url(#courtDepth)"/>`;
  s += `<rect x="0" y="0" width="1920" height="1080" fill="url(#sunWash)" opacity="0.8"/>`;
  s += `<g filter="url(#wobLite)" fill="${L.wearCol}" opacity="0.5"><ellipse cx="380" cy="240" rx="330" ry="60"/><ellipse cx="1560" cy="820" rx="360" ry="70"/><ellipse cx="900" cy="1020" rx="420" ry="60"/></g>`;
  s += `<g filter="url(#wobLite)" stroke="${INK}" stroke-width="2.4" opacity="0.28" fill="none" stroke-linecap="round">
<path d="M160,760 L260,800 L240,880 L360,920"/><path d="M1560,180 L1660,220 L1640,290"/><path d="M1180,960 L1260,1000"/></g>`;
  s += `<g fill="${CHALK}" opacity="0.3" filter="url(#blur5)"><ellipse cx="700" cy="980" rx="90" ry="16"/><ellipse cx="1210" cy="760" rx="60" ry="12"/><ellipse cx="420" cy="620" rx="70" ry="12"/></g>`;

  const SK = KIDS.nono.skin, SKD = KIDS.nono.shade, KSW = 5.2;
  // bare foot seen from above-outside: heel left, 5 toes at the right edge, chalk stripes
  const bigFoot = (x, y, rot, flip, state) => {
    let g = `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${flip} 1)">`;
    // tapered shin entering from the top edge behind the foot
    g += `<path d="M-96,-210 Q-64,-120 -52,-40 L16,-34 Q6,-120 32,-210 Z" fill="${SK}" stroke="${INK}" stroke-width="${KSW}"/>`;
    // foot body
    g += `<path d="M-150,-26 Q-178,-20 -182,8 Q-186,36 -154,46 Q-118,56 -74,50 Q-14,60 46,46 Q96,36 126,12 Q144,-2 134,-24 Q122,-48 88,-56 Q34,-68 -28,-60 Q-96,-56 -132,-46 Q-152,-40 -150,-26 Z" fill="${SK}" stroke="${INK}" stroke-width="${KSW}" stroke-linejoin="round"/>`;
    g += `<path d="M-150,-26 Q-178,-20 -182,8 Q-186,36 -154,46 Q-120,54 -80,50 Q-120,26 -128,-6 Q-132,-32 -110,-46" fill="${SKD}" opacity="0.5" stroke="none"/>`;
    g += `<path d="M-118,-44 Q-86,-16 -78,42" fill="none" stroke="${INK}" stroke-width="2.6" opacity="0.4"/>`;
    // toes: big toe bottom → pinky top
    const toes = [[150, 24, 28, 22], [164, -4, 22, 18], [162, -28, 19, 15], [152, -48, 16, 13], [134, -64, 14, 11]];
    for (const [tx, ty, rx, ry] of toes) {
      g += `<ellipse cx="${tx}" cy="${ty}" rx="${rx}" ry="${ry}" fill="${SK}" stroke="${INK}" stroke-width="${KSW * 0.8}"/>`;
      g += `<ellipse cx="${tx + 3}" cy="${ty - 3}" rx="${rx * 0.32}" ry="${ry * 0.3}" fill="#F0C9A8" opacity="0.8" stroke="none"/>`;
    }
    if (state === 'done') {
      g += `<path d="M-64,-52 Q-58,-18 -66,14 Q-70,34 -62,50" fill="none" stroke="${CHALK}" stroke-width="15" stroke-linecap="round" opacity="0.96"/>
<path d="M-28,-56 Q-22,-20 -30,12 Q-34,32 -26,48" fill="none" stroke="${CHALK}" stroke-width="15" stroke-linecap="round" opacity="0.96"/>`;
    } else {
      g += `<path d="M-64,-52 Q-58,-18 -66,10" fill="none" stroke="${CHALK}" stroke-width="15" stroke-linecap="round" opacity="0.96"/>
<path d="M-28,-56 Q-24,-34 -26,-14" fill="none" stroke="${CHALK}" stroke-width="15" stroke-linecap="round" opacity="0.9"/>`;
      g += `<g fill="${CHALK}" opacity="0.85" filter="url(#blur3)"><circle cx="-30" cy="-18" r="13"/><circle cx="-12" cy="-30" r="8"/><circle cx="-44" cy="-6" r="6"/></g>`;
    }
    g += '</g>';
    return g;
  };

  // LEFT: resting foot, both stripes finished
  s += `<ellipse cx="620" cy="880" rx="230" ry="34" fill="${SHAD}" opacity="0.24" filter="url(#blur8)"/>`;
  s += bigFoot(640, 800, -6, 1, 'done');

  // RIGHT: foot turned, being striped now
  s += `<ellipse cx="1330" cy="900" rx="240" ry="36" fill="${SHAD}" opacity="0.24" filter="url(#blur8)"/>`;
  s += bigFoot(1350, 820, 14, -1, 'mid');

  // chalk stub on the ground between the feet
  s += chalkStub(980, 1010, 84, 2.6);

  // hand + chalk at the end of the stroke being drawn (arm enters from lower right)
  s += `<path d="M1780,1080 L1580,950" stroke="${INK}" stroke-width="74" stroke-linecap="round"/>
<path d="M1780,1080 L1580,950" stroke="${SK}" stroke-width="64" stroke-linecap="round"/>
<g transform="translate(1530 892) rotate(-138)">
<path d="M-34,18 Q-44,-8 -16,-20 Q14,-32 30,-10 Q46,8 32,24 Q14,40 -12,34 Z" fill="${SK}" stroke="${INK}" stroke-width="4.2"/>
<path d="M-20,-14 Q6,-26 24,-8" stroke="${INK}" stroke-width="2.8" fill="none" opacity="0.6"/>
<path d="M-12,14 L-14,28 M4,16 L4,30" stroke="${INK}" stroke-width="2.6" stroke-linecap="round"/>
</g>`;
  s += chalkStub(1462, 830, -38, 1.8);
  s += `<g fill="${CHALK}" filter="url(#blur3)" opacity="0.9"><circle cx="1392" cy="842" r="9"/><circle cx="1420" cy="820" r="6"/><circle cx="1370" cy="814" r="4.5"/></g>`;
  s += `<g fill="${CHALK}" opacity="0.55"><circle cx="1300" cy="960" r="3.4"/><circle cx="1324" cy="982" r="2.6"/><circle cx="1278" cy="978" r="2.2"/></g>`;
  s += finish(L);
  return svgDoc(s, defs(L));
};

// ---- fam_A_s07 — DREAM FLASH #1: court becomes stadium
frames.fam_A_s07 = () => {
  const L = LIGHT.golden;
  let s = '';
  s += `<rect x="0" y="0" width="1920" height="640" fill="url(#sky)"/>`;
  s += `<ellipse cx="960" cy="150" rx="620" ry="420" fill="url(#sunHalo)" opacity="0.75"/>`;
  s += `<ellipse cx="960" cy="120" rx="380" ry="300" fill="url(#sunHalo)"/>`;
  s += `<circle cx="960" cy="120" r="90" fill="#F9E7BC"/>`;
  // fieldlight masts
  s += `<g stroke="${INK}" opacity="0.75"><path d="M120,640 L124,180 M1800,640 L1796,180" stroke-width="10" stroke-linecap="round"/></g>`;
  s += `<g fill="#8F8B80" stroke="${INK}" stroke-width="2"><circle cx="104" cy="168" r="16"/><circle cx="136" cy="168" r="16"/><circle cx="120" cy="140" r="14"/><circle cx="1784" cy="168" r="16"/><circle cx="1816" cy="168" r="16"/><circle cx="1800" cy="140" r="14"/></g>`;
  s += `<g fill="#F7E3B2" opacity="0.5" filter="url(#blur8)"><circle cx="120" cy="158" r="26"/><circle cx="1800" cy="158" r="26"/></g>`;
  // back grandstand: tiered bands of neighbor-silhouette heads
  s += `<path d="M60,560 L120,330 L1800,330 L1860,560 Z" fill="#A8834F" stroke="${INK}" stroke-width="3" opacity="0.95"/>`;
  const crowdCols = ['#8C5B42', '#6E4330', '#B58664', '#A67555', '#946343', '#7A5A42'];
  let crowd = `<g opacity="0.92" filter="url(#wobBg)">`;
  // tier step lines between crowd rows
  for (let row = 0; row < 5; row++) {
    const y = 386 + row * 40;
    crowd += `<path d="M${118 + row * 20},${y + 16} L${1802 - row * 20},${y + 16}" stroke="${INK}" stroke-width="2" opacity="0.35"/>`;
  }
  for (let row = 0; row < 5; row++) {
    const y = 368 + row * 40, x0 = 148 + row * 26, x1 = 1772 - row * 26, n = 40;
    crowd += `<g stroke="${INK}" stroke-width="0.9" opacity="${0.85 - row * 0.05}">`;
    for (let i = 0; i < n; i++) {
      const x = x0 + (i / (n - 1)) * (x1 - x0);
      const c = crowdCols[(i * 7 + row * 3) % crowdCols.length];
      crowd += `<ellipse cx="${f(x)}" cy="${f(y)}" rx="9.5" ry="10" fill="${c}"/>`;
      crowd += `<path d="M${f(x - 13)},${f(y + 14)} q13,-10 26,0" fill="${crowdCols[(i * 5 + row) % crowdCols.length]}" stroke="${INK}" stroke-width="0.9"/>`;
    }
    crowd += '</g>';
  }
  s += crowd + '</g>';
  // hoarding barrier under the grandstand (closes the empty band)
  s += `<path d="M60,560 L120,560 L1800,560 L1860,560 L1880,618 L40,618 Z" fill="#8A6A44" stroke="${INK}" stroke-width="3"/>
<path d="M80,584 L1840,584" stroke="${INK}" stroke-width="1.8" opacity="0.35"/>
<g stroke="${CHALK}" stroke-width="3" fill="none" opacity="0.4"><path d="M420,596 q40,-10 90,-4 M1240,598 q50,-8 100,-2"/></g>`;
  // side stands (trapezoids with sparse heads)
  s += `<path d="M0,700 L40,380 L280,430 L340,720 Z" fill="#9A7644" stroke="${INK}" stroke-width="3"/>`;
  s += `<path d="M1920,700 L1880,380 L1640,430 L1580,720 Z" fill="#9A7644" stroke="${INK}" stroke-width="3"/>`;
  for (const side of [[70, 420], [1850, -70]]) {
    for (let i = 0; i < 7; i++) {
      const x = side[0] + i * 24, y = 440 + i * 30;
      s += `<g opacity="0.8"><ellipse cx="${x}" cy="${y}" rx="8" ry="9" fill="${crowdCols[i % 6]}"/><path d="M${x - 11},${y + 14} q11,-9 22,0" fill="${crowdCols[(i + 2) % 6]}"/></g>`;
    }
  }
  // yellow cloth flags row
  const flags = [[200, 300], [460, 268], [720, 300], [980, 262], [1240, 300], [1500, 268], [1720, 300]];
  s += `<g filter="url(#wobLite)">` + flags.map(([fx, fy], i) =>
    `<path d="M${fx},${fy} L${fx},${fy + 96}" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>
<path d="M${fx},${fy + 6} Q${fx + (i % 2 ? 74 : -74)},${fy - 2} ${fx + (i % 2 ? 86 : -86)},${fy + 22} Q${fx + (i % 2 ? 66 : -66)},${fy + 30} ${fx},${fy + 40} Z" fill="${OCHRE}" stroke="${INK}" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M${fx},${fy + 6} Q${fx + (i % 2 ? 34 : -34)},${fy + 2} ${fx + (i % 2 ? 44 : -44)},${fy + 12} L${fx},${fy + 18} Z" fill="#F2C98A" opacity="0.8"/>`).join('') + '</g>';
  // pitch, simplified + glow wash
  s += `<rect x="0" y="620" width="1920" height="460" fill="url(#court)"/><rect x="0" y="620" width="1920" height="460" fill="url(#courtDepth)"/>`;
  s += `<g filter="url(#wob)" stroke="${CHALK}" fill="none" stroke-linecap="round" opacity="0.75"><path d="M40,700 Q940,688 1880,700" stroke-width="7"/><path d="M60,700 L-20,1080" stroke-width="8"/><path d="M1860,700 L1990,1080" stroke-width="8"/><path d="M60,900 Q960,886 1860,900" stroke-width="6"/><ellipse cx="960" cy="898" rx="300" ry="52" stroke-width="6"/></g>`;
  s += `<ellipse cx="960" cy="820" rx="900" ry="360" fill="#F7D9A0" opacity="0.16" filter="url(#blur26)"/>`;
  // Nono small in the glow, ball at feet
  s += figShadow(880, 958, 230, 0.24, SHAD);
  s += pose({ view: '34', kid: 'nono', h: 230, x: 880, y: 958, mouth: 'grin', tilt: 3 });
  s += ball(826, 960, 21) + contact(826, 980, 17, 4, 0.24, VIOLET, false);
  s += arc(794, 922, 66, -14, 1, 0.6);
  s += `<g filter="url(#blur5)" fill="#FBE8BC" opacity="0.6"><circle cx="700" cy="700" r="6"/><circle cx="1240" cy="660" r="5"/><circle cx="480" cy="760" r="4"/><circle cx="1500" cy="720" r="5"/></g>`;
  s += finish({ ...L, grade: '#F2C98A', gradeOp: 0.1, vig: '#B87A3A', vigOp: 0.18 });
  return svgDoc(s, defs(L));
};

// ---- home interior builder (B/C beats) ----
function homeEnv(L) {
  let s = '';
  s += `<rect x="0" y="0" width="1920" height="1080" fill="#8A5A3E"/>`;
  s += `<rect x="0" y="0" width="1920" height="860" fill="url(#wall)"/>`;
  // blue-violet edges
  s += `<rect x="0" y="0" width="380" height="1080" fill="${VIOLET}" opacity="0.2" filter="url(#blur26)"/>`;
  s += `<rect x="1540" y="0" width="380" height="1080" fill="${VIOLET}" opacity="0.2" filter="url(#blur26)"/>`;
  s += `<rect x="0" y="0" width="1920" height="220" fill="${VIOLET}" opacity="0.16" filter="url(#blur26)"/>`;
  // floor line
  s += `<rect x="0" y="860" width="1920" height="220" fill="#5E4230"/>`;
  s += `<path d="M0,860 L1920,860" stroke="${INK}" stroke-width="2" opacity="0.5"/>`;
  // window (left): blue-violet night street
  s += `<rect x="150" y="180" width="420" height="380" fill="#3A4468" stroke="#5E3E28" stroke-width="14"/>
<path d="M360,180 L360,560 M150,370 L570,370" stroke="#5E3E28" stroke-width="10"/>
<path d="M180,540 Q280,420 380,470 Q480,380 540,460 L540,540 Z" fill="#2E3852" opacity="0.9"/>
<g fill="#E8B05E"><rect x="200" y="300" width="14" height="10"/><rect x="300" y="290" width="14" height="10"/><rect x="470" y="310" width="14" height="10"/></g>
<path d="M120,170 L580,158 L586,566 L116,576 Z" fill="none" stroke="#4A3020" stroke-width="6" opacity="0.6"/>`;
  // door (right) + toolbox by it
  s += `<rect x="1560" y="200" width="260" height="660" fill="#6E4630" stroke="#4A3020" stroke-width="8"/>
<rect x="1596" y="238" width="188" height="584" fill="#7A503A" stroke="#4A3020" stroke-width="4" opacity="0.8"/>
<circle cx="1590" cy="520" r="7" fill="#C8A050" stroke="${INK}" stroke-width="2"/>`;
  // toolbox by the door (floor strip visible right of the table)
  s += toolbox(1862, 878, 0.9);
  // shelf with jars (top left-center)
  s += `<rect x="740" y="240" width="360" height="14" fill="#5E3E28" stroke="${INK}" stroke-width="2"/>
<path d="M770,240 L770,190 Q770,180 782,180 L810,180 Q820,180 820,190 L820,240" fill="#B8A47C" stroke="${INK}" stroke-width="2"/>
<path d="M880,240 L880,206 L920,206 L920,240" fill="#3F6B4F" stroke="${INK}" stroke-width="2"/>
<path d="M960,240 L960,196 Q960,186 972,186 L998,186 Q1008,186 1008,196 L1008,240" fill="#C87A3A" stroke="${INK}" stroke-width="2"/>`;
  return s;
}
// wall clock
const clock = (x, y, r = 34) => `<g transform="translate(${x} ${y})"><circle cx="0" cy="0" r="${r}" fill="#EFE6CF" stroke="${INK}" stroke-width="3"/><path d="M0,${-r * 0.55} L0,${-6} M0,-6 L${r * 0.4},-14" stroke="${INK}" stroke-width="3" stroke-linecap="round"/><circle cx="0" cy="0" r="3" fill="${INK}"/></g>`;

frames.fam_B_s13 = () => {
  const L = LIGHT.golden; // interior preset not needed; use custom defs base
  let s = homeEnv();
  s += clock(1160, 190, 36);
  // bulb pool
  s += bulb(960, 120, 200);
  s += `<ellipse cx="960" cy="560" rx="560" ry="300" fill="#F2C46A" opacity="0.1" filter="url(#blur26)"/>`;
  // father seated behind the table (drawn first — table front occludes his legs)
  s += `<path d="M1214,846 L1374,846 L1374,862 L1214,862 Z" fill="#5E3E28" stroke="${INK}" stroke-width="2.6"/>`;
  s += `<path d="M1232,862 L1226,942 M1356,862 L1362,942" stroke="${INK}" stroke-width="7" stroke-linecap="round"/>`;
  s += figShadow(1294, 940, 450, 0.3, '#2A2030');
  s += pose({
    view: 'front', kid: PAULO, h: 450, x: 1294, y: 940, mouth: 'sad', tilt: 3, ts: 26,
    J: { hipL: [-9, -22], kneeL: [7, -15], ankL: [8, 0], footAL: 0, hipR: [9, -22], kneeR: [21, -17], ankR: [22, 0], footAR: 0, shL: [-12.5, -71.5], elL: [-18, -60], wrL: [-13, -49], handAL: 100, shR: [12.5, -71.5], elR: [18, -60], wrR: [13, -49], handAR: -100 },
  });
  // table (in front of father)
  s += `<path d="M180,880 L1800,880 L1830,1080 L150,1080 Z" fill="#6B4630" stroke="${INK}" stroke-width="3"/>`;
  s += `<path d="M180,880 L1800,880 L1806,916 L176,916 Z" fill="#7A5238" stroke="${INK}" stroke-width="2.4"/>`;
  s += `<g stroke="${INK}" opacity="0.35" stroke-width="1.6"><path d="M300,960 L1720,956 M340,1010 L1700,1012 M280,930 L1740,928"/></g>`;
  // bulb pool on table
  s += `<ellipse cx="960" cy="930" rx="420" ry="90" fill="#F2C46A" opacity="0.16" filter="url(#blur14)"/>`;
  // bills under saucer + radio + coins on table
  s += saucerBills(880, 950, 1.5);
  s += coinStack(1080, 962, 4);
  s += coin(1000, 966, 12) + coin(1180, 940, 11);
  s += radio(760, 935, 1.1, 2);
  // Nono at the table end (in front), miming the plan (palm out toward father)
  s += figShadow(560, 1014, 300, 0.32, '#2A2030');
  s += pose({
    view: '34', kid: 'nono', h: 300, x: 560, y: 1014, mouth: 'grin', tilt: -4,
    J: { shL: [-12.5, -71.5], elL: [-18, -62], wrL: [-15, -52], handAL: 100, shR: [12.5, -71.5], elR: [22, -64], wrR: [30, -62], handAR: -140 },
  });
  s += sack(492, 1018, 62, 84, -6);
  s += finish({ grade: '#C87A3A', gradeOp: 0.1, vig: '#3E4C6B', vigOp: 0.3 });
  return svgDoc(s, defs({ ...LIGHT.golden, vig: '#3E4C6B', vigOp: 0.3, grade: '#C87A3A', gradeOp: 0.1 }));
};

frames.fam_B_s14 = () => {
  let s = homeEnv();
  s += bulb(880, 120, 170);
  s += `<ellipse cx="880" cy="560" rx="540" ry="300" fill="#F2C46A" opacity="0.1" filter="url(#blur26)"/>`;
  // floor
  s += `<rect x="0" y="900" width="1920" height="180" fill="#5E4230"/><path d="M0,900 L1920,900" stroke="${INK}" stroke-width="2" opacity="0.5"/>`;
  // father seated on stool (large, left-center)
  s += `<rect x="540" y="920" width="170" height="18" fill="#5E3E28" stroke="${INK}" stroke-width="2.6"/>
<path d="M562,938 L554,1060 M690,938 L698,1060" stroke="${INK}" stroke-width="8" stroke-linecap="round"/>`;
  s += figShadow(620, 1052, 470, 0.34, '#2A2030');
  s += pose({
    view: '34', kid: PAULO, h: 470, x: 620, y: 1052, mouth: 'smile', tilt: 4, ts: 28,
    J: { hipL: [-10, -20], kneeL: [13, -20], ankL: [14, 0], footAL: 0, hipR: [10, -20], kneeR: [28, -22], ankR: [28, 0], footAR: 0, shL: [-12.5, -71.5], elL: [-17, -57], wrL: [-6, -49], handAL: 112, shR: [12.5, -71.5], elR: [24, -57], wrR: [33, -49], handAR: -112 },
  });
  // sack on a low crate in front of his knees + needle/thread work
  s += `<rect x="700" y="998" width="120" height="54" fill="#8A6A48" stroke="${INK}" stroke-width="2.6"/>`;
  s += `<path d="M706,1006 L814,1006 M706,1024 L814,1024" stroke="${INK}" stroke-width="1.6" opacity="0.4"/>`;
  s += sack(766, 1004, 104, 128, -2);
  // needle in his right mitt + thread through the cloth
  s += `<path d="M846,886 L882,862" stroke="${INK}" stroke-width="3" stroke-linecap="round"/>`;
  s += `<path d="M882,862 Q940,872 948,906" stroke="${CHALK}" stroke-width="2.8" fill="none" opacity="0.9"/>`;
  s += `<path d="M812,930 L846,912 M818,948 L852,930" stroke="${CHALK}" stroke-width="2.4" stroke-linecap="round" opacity="0.9"/>`;
  // mended patch on the sack
  s += `<path d="M726,952 L760,942 L766,970 L732,980 Z" fill="#A89066" stroke="${INK}" stroke-width="2"/>`;
  s += `<path d="M730,950 L760,970 M732,964 L762,946" stroke="${CHALK}" stroke-width="1.8" opacity="0.9"/>`;
  // Nono close at his right; father's arm around to his head
  s += figShadow(1040, 1060, 300, 0.32, '#2A2030');
  s += pose({ view: '34', kid: 'nono', h: 300, x: 1040, y: 1060, mouth: 'smile', tilt: 3 });
  // sleeve tube (ink under, shirt over) from father's shoulder to Nono's head
  s += `<path d="M690,848 Q820,786 930,796" stroke="${INK}" stroke-width="34" fill="none" stroke-linecap="round"/>
<path d="M690,848 Q820,786 930,796" stroke="${PAULO.shirt}" stroke-width="26" fill="none" stroke-linecap="round"/>`;
  // father's mitt resting on Nono's head
  s += `<g transform="translate(1006 776) rotate(-10)"><path d="M-18,12 Q-23,-5 -9,-12 Q5,-19 14,-9 Q25,-1 20,10 Q11,19 -3,18 Z" fill="${PAULO.skin}" stroke="${INK}" stroke-width="3.2"/>
<path d="M-11,-9 Q1,-16 12,-9" stroke="${INK}" stroke-width="2.2" fill="none" opacity="0.6"/>
<path d="M-6,8 L-7,15 M5,9 L5,16" stroke="${INK}" stroke-width="2" stroke-linecap="round"/></g>`;
  s += finish({ grade: '#C87A3A', gradeOp: 0.1, vig: '#3E4C6B', vigOp: 0.3 });
  return svgDoc(s, defs({ ...LIGHT.golden, vig: '#3E4C6B', vigOp: 0.3, grade: '#C87A3A', gradeOp: 0.1 }));
};

frames.fam_C_s21 = () => {
  // tabletop close: bulb above, two stacks, father nodding over the table at the tin, Nono's hand dropping a coin
  let s = '';
  s += `<rect x="0" y="0" width="1920" height="1080" fill="#3A2A22"/>`;
  s += `<rect x="0" y="0" width="1920" height="620" fill="#4A362A"/>`;
  s += `<rect x="0" y="0" width="420" height="1080" fill="${VIOLET}" opacity="0.2" filter="url(#blur26)"/>`;
  s += `<rect x="1560" y="0" width="360" height="1080" fill="${VIOLET}" opacity="0.2" filter="url(#blur26)"/>`;
  // Nono behind the table (drawn first — table occludes his body; only head above the edge)
  s += pose({
    view: '34', kid: 'nono', h: 540, x: 80, y: 980, mouth: 'smile', tilt: 6,
    J: { shL: [-12.5, -71.5], elL: [-20, -58], wrL: [-14, -44], handAL: 112, shR: [12.5, -71.5], elR: [22, -58], wrR: [30, -44], handAR: -122 },
  });
  // father behind the table from the right, nodding toward the tin
  s += pose({
    view: '34', kid: PAULO, h: 700, x: 1870, y: 1240, mouth: 'smile', tilt: -10,
    J: { shL: [-12.5, -71.5], elL: [-21, -57], wrL: [-15, -43], handAL: 112, shR: [12.5, -71.5], elR: [22, -57], wrR: [29, -43], handAR: -112 },
  });
  // table: high-angle slab, top edge slanted (higher left) — drawn after both, they lean over it
  s += `<path d="M0,560 L1920,640 L1920,1080 L0,1080 Z" fill="#5E4530" stroke="${INK}" stroke-width="3"/>`;
  s += `<path d="M0,560 L1920,640 L1920,676 L0,596 Z" fill="#6E5238" stroke="${INK}" stroke-width="2.4"/>`;
  s += `<g stroke="${INK}" opacity="0.28" stroke-width="1.8"><path d="M60,640 L1900,716 M40,740 L1880,816 M20,850 L1860,926 M10,960 L1850,1034"/></g>`;
  s += `<g stroke="${INK}" opacity="0.2" stroke-width="1.2" fill="none"><path d="M480,600 q50,22 14,44 M1360,700 q56,24 16,46 M900,930 q50,20 14,42"/></g>`;
  // bulb pool on the table
  s += `<ellipse cx="900" cy="800" rx="660" ry="260" fill="#F2C46A" opacity="0.2" filter="url(#blur26)"/>`;
  // bulb above
  s += bulb(900, 60, 200);
  // quiet radio far top-right on a shelf (radio thread motif)
  s += `<rect x="1560" y="180" width="330" height="12" fill="#4A3628" stroke="${INK}" stroke-width="2"/>`;
  s += radio(1730, 160, 0.62, 0);
  // bills card (abstract line marks, no text) + father's big spread hand resting beside it
  s += `<g transform="translate(330 740) rotate(-8)"><rect x="-70" y="-52" width="140" height="104" rx="4" fill="#EADFC2" stroke="${INK}" stroke-width="3"/>
<path d="M-46,-24 L40,-28 M-46,-2 L40,-6 M-46,20 L16,17" stroke="#B8A47C" stroke-width="3.4" stroke-linecap="round"/></g>`;
  // father's left mitt, spread fingers, entering from off-frame right
  s += `<path d="M1920,1050 L1560,920" stroke="${INK}" stroke-width="66" stroke-linecap="round"/>
<path d="M1920,1050 L1560,920" stroke="${PAULO.skin}" stroke-width="56" stroke-linecap="round"/>
<g transform="translate(1516 900) rotate(-24)"><path d="M-64,10 Q-74,-26 -40,-42 Q-2,-58 30,-38 Q62,-20 52,14 Q38,44 -8,44 Q-48,44 -64,10 Z" fill="${PAULO.skin}" stroke="${INK}" stroke-width="4"/>
<path d="M-38,-40 L-58,-72 M-10,-48 L-16,-84 M18,-44 L36,-74 M44,-28 L70,-46" stroke="${INK}" stroke-width="17" stroke-linecap="round"/>
<path d="M-38,-40 L-58,-72 M-10,-48 L-16,-84 M18,-44 L36,-74 M44,-28 L70,-46" stroke="${PAULO.skin}" stroke-width="12" stroke-linecap="round"/>
<path d="M-60,8 Q-70,-14 -52,-34" stroke="${INK}" stroke-width="2.6" fill="none" opacity="0.5"/></g>`;
  // household stack on its saucer (left-center)
  s += saucerBills(560, 906, 1.4);
  s += coinStack(560, 886, 6, 17);
  // his small mitt dropping a coin onto the tin stack (forearm from bottom edge)
  s += `<path d="M660,1080 L1000,838" stroke="${INK}" stroke-width="44" fill="none" stroke-linecap="round"/>
<path d="M660,1080 L1000,838" stroke="${KIDS.nono.skin}" stroke-width="36" fill="none" stroke-linecap="round"/>
<g transform="translate(1032 806) rotate(-30)"><path d="M-34,8 Q-40,-14 -18,-24 Q4,-32 20,-18 Q36,-4 28,12 Q18,28 -6,26 Q-24,24 -34,8 Z" fill="${KIDS.nono.skin}" stroke="${INK}" stroke-width="3.2"/>
<path d="M-20,-20 L-30,-40 M-2,-24 L0,-44 M16,-18 L28,-34" stroke="${INK}" stroke-width="11" stroke-linecap="round"/>
<path d="M-20,-20 L-30,-40 M-2,-24 L0,-44 M16,-18 L28,-34" stroke="${KIDS.nono.skin}" stroke-width="7" stroke-linecap="round"/></g>`;
  s += coin(1068, 862, 15);
  s += `<g stroke="${CHALK}" stroke-width="3.4" fill="none" stroke-linecap="round" opacity="0.65"><path d="M1040,828 L1028,798"/><path d="M1092,828 L1106,798"/></g>`;
  // shoe tin (right-center) with coins inside + small stack — the father nods at THIS
  s += tin(1240, 960, 170, 92);
  s += coinStack(1080, 900, 4, 15);
  // warm hair-top highlights from the bulb
  s += `<ellipse cx="140" cy="500" rx="76" ry="20" fill="#F2C46A" opacity="0.15" filter="url(#blur8)"/>`;
  s += `<ellipse cx="1870" cy="610" rx="76" ry="20" fill="#F2C46A" opacity="0.15" filter="url(#blur8)"/>`;
  s += finish({ grade: '#C87A3A', gradeOp: 0.12, vig: '#3E4C6B', vigOp: 0.32 });
  return svgDoc(s, defs({ ...LIGHT.golden, vig: '#3E4C6B', vigOp: 0.32, grade: '#C87A3A', gradeOp: 0.12 }));
};

frames.fam_D_s26 = () => {
  const L = LIGHT.sinking;
  let s = courtEnv(L);
  // gate on the right wall (metal gate, slightly open)
  s += `<g filter="url(#wobLite)"><rect x="1600" y="548" width="150" height="94" fill="#7A8288" stroke="${INK}" stroke-width="3" opacity="0.95"/>
<path d="M1610,566 L1740,564 M1610,588 L1740,586 M1610,610 L1740,608 M1610,630 L1740,628" stroke="${INK}" stroke-width="2" opacity="0.6"/>
<path d="M1740,560 L1774,556 L1774,644 L1740,640 Z" fill="#6A7278" stroke="${INK}" stroke-width="2.4"/>
<circle cx="1762" cy="596" r="4" fill="${INK}" opacity="0.8"/></g>`;
  // friends sagging: Zé keeper dejected in goal; Duda+Kiko slumped mid-court
  s += figShadow(310, 799, 170, 0.3);
  s += pose({
    view: 'front', kid: 'ze', h: 170, x: 310, y: 799, mouth: 'sad', tilt: 7,
    J: { shL: [-12.5, -71.5], elL: [-15, -58], wrL: [-13, -44], handAL: 70, shR: [12.5, -71.5], elR: [15, -58], wrR: [13, -44], handAR: -70 },
  });
  s += capOn(310, 799, 170);
  s += figShadow(1010, 902, 240, 0.34) + cast(1010, 902, 190, 8, 0.3);
  s += pose({
    view: '34', kid: 'duda', h: 240, x: 1010, y: 902, mouth: 'sad', tilt: 8,
    J: { hipL: [-6.4, -48], kneeL: [-9.4, -27.5], ankL: [-8, -8.4], footAL: 12, hipR: [6.4, -48], kneeR: [8, -27.5], ankR: [7, -8.4], footAR: -10, shL: [-12.5, -71.5], elL: [-15.5, -55], wrL: [-13, -40], handAL: 60, shR: [12.5, -71.5], elR: [15.5, -55], wrR: [13, -40], handAR: -60 },
  });
  s += figShadow(1230, 888, 215, 0.3) + cast(1230, 888, 170, 7, 0.26);
  s += pose({
    view: 'front', kid: 'kiko', h: 215, x: 1230, y: 888, mouth: 'sad', tilt: 6,
    J: { shL: [-12.5, -71.5], elL: [-15, -56], wrL: [-12.5, -42], handAL: 55, shR: [12.5, -71.5], elR: [15, -56], wrR: [12.5, -42], handAR: -55 },
  });
  // ball rolled between them and the EMPTY spot (negative space center-right)
  s += ball(870, 940, 22) + contact(870, 962, 20, 4.5, 0.3, VIOLET, false);
  s += rollTrail(940, 952, 3, 30);
  // empty spot: faint worn chalk circle where Nono usually plays
  s += `<g filter="url(#wobLite)" stroke="${CHALK}" fill="none" opacity="0.28"><ellipse cx="1420" cy="960" rx="120" ry="26" stroke-width="5" stroke-dasharray="18 14"/></g>`;
  s += finish(L);
  return svgDoc(s, defs(L));
};

frames.fam_D_s30 = () => {
  const L = LIGHT.dusk;
  let s = courtEnv(L);
  // Nono small near the goal, still, looking at the ball rolling away
  s += figShadow(348, 812, 150, 0.36, '#2A3050');
  s += pose({
    view: '34', kid: 'nono', h: 150, x: 348, y: 812, mouth: 'sad', tilt: 6,
    J: { shL: [-12.5, -71.5], elL: [-15, -57], wrL: [-12.5, -43], handAL: 60, shR: [12.5, -71.5], elR: [15, -57], wrR: [12.5, -43], handAR: -60 },
  });
  // ball rolling away to the right, long trail
  s += ball(1010, 948, 21, 12) + contact(1010, 968, 19, 4, 0.34, '#2A3050', false);
  s += rollTrail(1090, 958, 6, 34);
  // long dusk shadows across concrete
  s += `<path d="M330,812 L120,828 L60,846 L300,842 Z" fill="#2A3050" opacity="0.24" filter="url(#blur5)"/>`;
  s += `<path d="M170,800 L476,806 L330,872 L40,862 Z" fill="#2A3050" opacity="0.26" filter="url(#blur3)"/>`;
  s += finish(L);
  return svgDoc(s, defs(L));
};

frames.fam_E_s35 = () => {
  // stall daylight: worn blue tarp, wooden back board, counter, two pairs + tags
  let s = '';
  s += `<rect x="0" y="0" width="1920" height="1080" fill="#C9B28E"/>`; // street wall warm neutral
  s += `<rect x="0" y="0" width="1920" height="300" fill="#B8A080"/>`;
  s += `<rect x="1500" y="0" width="420" height="300" fill="#E8C89A" opacity="0.35" filter="url(#blur26)"/>`; // sun patch right
  // back board
  s += `<path d="M120,180 L1800,150 L1820,640 L140,660 Z" fill="#5E4630" stroke="${INK}" stroke-width="3.4"/>`;
  s += `<g stroke="${INK}" opacity="0.3" stroke-width="2"><path d="M160,260 L1780,238 M170,340 L1790,320 M180,430 L1800,412 M190,520 L1810,504"/></g>`;
  // shelf junk: boxes, folded cloths (no text)
  s += `<g><rect x="300" y="300" width="120" height="64" fill="#8A6A48" stroke="${INK}" stroke-width="2.6"/><rect x="330" y="270" width="90" height="34" fill="#A8865E" stroke="${INK}" stroke-width="2.2"/>
<path d="M560,340 q30,-40 90,-20 q40,-30 80,0 q50,-24 70,14 l-4,26 l-236,4 Z" fill="#7A8A96" stroke="${INK}" stroke-width="2.4" opacity="0.9"/>
<rect x="1240" y="310" width="140" height="56" fill="#8A6A48" stroke="${INK}" stroke-width="2.6"/>
<path d="M1450,330 q20,-26 60,-14 l0,40 l-70,4 Z" fill="#B89868" stroke="${INK}" stroke-width="2.2"/></g>`;
  // blue tarp top
  s += `<path d="M0,0 L1920,0 L1920,120 Q1700,168 1480,128 Q1240,180 1000,136 Q760,188 520,140 Q280,182 60,132 L0,140 Z" fill="#44699B" stroke="${INK}" stroke-width="3.4" opacity="0.96"/>`;
  s += `<path d="M0,0 L1920,0 L1918,54 Q1700,96 1470,58 Q1230,104 990,64 Q750,112 510,68 Q270,110 40,62 L0,68 Z" fill="#54789E" opacity="0.85"/>`;
  s += `<g stroke="${INK}" opacity="0.25" stroke-width="1.6"><path d="M240,20 L256,112 M640,16 L656,104 M1040,18 L1056,108 M1440,14 L1456,102 M1800,20 L1814,96"/></g>`;
  s += `<path d="M60,132 Q280,182 520,140 Q760,188 1000,136 Q1240,180 1480,128 Q1700,168 1920,120" fill="none" stroke="#2E4A6E" stroke-width="6" opacity="0.7"/>`;
  // hanging bulb (small, off) + tarp shadow dappling
  s += `<line x1="1620" y1="128" x2="1620" y2="250" stroke="${INK}" stroke-width="2.6"/><circle cx="1620" cy="262" r="10" fill="#E8DCC0" stroke="${INK}" stroke-width="2"/>`;
  // counter
  s += `<path d="M60,660 L1860,640 L1880,760 L40,780 Z" fill="#A8834F" stroke="${INK}" stroke-width="3.4"/>`;
  s += `<path d="M60,660 L1860,640 L1864,676 L56,696 Z" fill="#BC9A62" stroke="${INK}" stroke-width="2.4"/>`;
  s += `<g stroke="${INK}" opacity="0.3" stroke-width="1.8"><path d="M120,730 L1840,712 M160,700 L1840,684"/></g>`;
  // dappled sun on counter (upper-right sun per W2 E)
  s += `<ellipse cx="1560" cy="680" rx="240" ry="40" fill="#F2D9A8" opacity="0.28" filter="url(#blur14)"/>`;
  s += `<ellipse cx="480" cy="700" rx="160" ry="26" fill="#F2D9A8" opacity="0.18" filter="url(#blur14)"/>`;
  // cheap pair on counter left, with tag
  s += `<ellipse cx="520" cy="746" rx="120" ry="12" fill="#5E4630" opacity="0.3" filter="url(#blur3)"/>`;
  // CHEAP pair (declined): pale bulky canvas sneakers, 1-dot tag
  s += `<ellipse cx="470" cy="742" rx="190" ry="14" fill="#5E4630" opacity="0.28" filter="url(#blur3)"/>`;
  s += shoeCheap(340, 716, 1.9, 1) + shoeCheap(500, 700, 1.75, -1) + tagDots(640, 690, 10, 1.4, 1);
  // held pair's cloth + tag on the right (the pair now in Nono's arms came from here)
  s += `<path d="M1240,706 L1610,696 L1636,760 L1224,770 Z" fill="#C8B58E" stroke="${INK}" stroke-width="2.4"/>`;
  // HELD pair (the loved ones): dark worn leather boots with studs, 3-dot tag
  s += `<ellipse cx="1420" cy="748" rx="200" ry="14" fill="#5E4630" opacity="0.3" filter="url(#blur3)"/>`;
  s += shoeLeather(1300, 700, 1.9, 1) + shoeLeather(1462, 686, 1.75, -1) + tagDots(1600, 700, -6, 1.4, 3);
  // small radio on the counter far right
  s += radio(1760, 600, 0.7, 0);
  // Nono center behind counter: holding the leather pair close to chest, head turned to cheap pair, gentle head-shake
  // (drawn first — the counter front face below occludes his legs)
  s += pose({
    view: 'front', kid: 'nono', h: 430, x: 960, y: 920, mouth: 'sad', tilt: 6,
    J: { hipL: [-6.4, -48], kneeL: [-7.4, -27.5], ankL: [-5.7, -8.4], footAL: 0, hipR: [6.4, -48], kneeR: [7.4, -27.5], ankR: [5.7, -8.4], footAR: 0, shL: [-12.5, -71.5], elL: [-19, -58], wrL: [-11, -46], handAL: 105, shR: [12.5, -71.5], elR: [19, -58], wrR: [11, -46], handAR: -105 },
  });
  // Seu Manoel (shopkeeper) behind counter right: grey curls + apron = distinct from Sr. Paulo
  const MANOEL = { ...PAULO, skin: '#A9744F', shade: '#8A5B3C', shirt: '#8A8F7E', shirtShade: '#6E7364', core: '#7A8072', hair: '#8A8578', hairHi: '#B8B2A4' };
  s += pose({ view: 'front', kid: MANOEL, h: 470, x: 1700, y: 950, mouth: 'smile', tilt: -3,
    J: { shL: [-12.5, -71.5], elL: [-16, -58], wrL: [-14, -46], handAL: 85, shR: [12.5, -71.5], elR: [16, -58], wrR: [14, -46], handAR: -85 } });
  s += `<path d="M1640,880 L1760,876 L1768,1000 L1634,1004 Z" fill="#D8CCB0" stroke="${INK}" stroke-width="2.6"/>
<path d="M1646,884 L1662,930 M1752,880 L1740,930" stroke="${INK}" stroke-width="2" opacity="0.5"/>
<rect x="1676" y="936" width="56" height="34" fill="${'#C4B894'}" stroke="${INK}" stroke-width="2"/>`;
  // counter front face (over his legs): warm worn wood
  s += `<path d="M40,760 L1880,740 L1900,1080 L20,1080 Z" fill="#8A6A44" stroke="${INK}" stroke-width="3.4"/>`;
  s += `<path d="M40,760 L1880,740 L1884,772 L36,792 Z" fill="#9C7A50" stroke="${INK}" stroke-width="2.4"/>`;
  s += `<g stroke="${INK}" opacity="0.28" stroke-width="1.8"><path d="M120,840 L1840,824 M160,920 L1820,908 M220,1010 L1780,1000"/></g>`;
  // the held pair cradled at his chest (drawn over torso): two shoes nested + his mitts
  s += shoeLeather(906, 688, 0.78, 1) + shoeLeather(1010, 684, 0.7, -1);
  s += `<g transform="translate(872 672) rotate(16)"><path d="M-14,9 Q-18,-4 -8,-10 Q3,-14 11,-6 Q18,0 13,8 Q5,14 -5,13 Z" fill="${KIDS.nono.skin}" stroke="${INK}" stroke-width="2.8"/></g>`;
  s += `<g transform="translate(1046 670) rotate(-14)"><path d="M-14,9 Q-18,-4 -8,-10 Q3,-14 11,-6 Q18,0 13,8 Q5,14 -5,13 Z" fill="${KIDS.nono.skin}" stroke="${INK}" stroke-width="2.8"/></g>`;
  // his chalked feet peek below counter edge? counter occludes — skip
  s += `<g filter="url(#blur5)" fill="#F5E3BE"><circle cx="300" cy="880" r="6" opacity="0.3"/><circle cx="1700" cy="840" r="5" opacity="0.3"/></g>`;
  s += finish({ ...LIGHT.golden, grade: '#E8D0A0', gradeOp: 0.07, vig: '#8A6A4A', vigOp: 0.16 });
  return svgDoc(s, defs({ ...LIGHT.golden, vig: '#8A6A4A', vigOp: 0.16, grade: '#E8D0A0', gradeOp: 0.07 }));
};

frames.fam_F_s45 = () => {
  const L = LIGHT.peach;
  let s = courtEnv(L);
  // cleanup line: cans passed hand-to-hand left→right, sun LOW RIGHT → long shadows LEFT
  const lineY = 985;
  // sack of cans far left
  s += sack(150, 980, 84, 110, -4);
  s += canItem(150, 866, 1, -10) + canItem(180, 850, 0.9, 14);
  // Nono left of center: passing arm out
  s += figShadow(520, lineY, 320, 0.36) + `<ellipse cx="392" cy="${lineY + 8}" rx="200" ry="12" fill="${L.shadCol}" opacity="0.3" filter="url(#blur5)"/>`;
  s += pose({
    view: '34', kid: 'nono', h: 320, x: 520, y: lineY, mouth: 'grin', tilt: 2,
    J: { shL: [-12.5, -71.5], elL: [-20, -62], wrL: [-24, -52], handAL: 125, shR: [12.5, -71.5], elR: [21, -60], wrR: [28, -50], handAR: -125 },
  });
  // Duda center: laughing, catching
  s += figShadow(900, 966, 300, 0.34) + `<ellipse cx="770" cy="974" rx="190" ry="11" fill="${L.shadCol}" opacity="0.28" filter="url(#blur5)"/>`;
  s += pose({
    view: '34', kid: 'duda', h: 300, x: 900, y: 966, mouth: 'laugh', tilt: -3,
    J: { shL: [-12.5, -71.5], elL: [-21, -62], wrL: [-26, -51], handAL: 128, shR: [12.5, -71.5], elR: [20, -59], wrR: [27, -49], handAR: -128 },
  });
  // Kiko right-center: passing on
  s += figShadow(1290, 952, 275, 0.32) + `<ellipse cx="1160" cy="960" rx="175" ry="10" fill="${L.shadCol}" opacity="0.26" filter="url(#blur5)"/>`;
  s += pose({
    view: 'front', kid: 'kiko', h: 275, x: 1290, y: 952, mouth: 'laugh', tilt: 3,
    J: { shL: [-12.5, -71.5], elL: [-21, -61], wrL: [-26, -50], handAL: 126, shR: [12.5, -71.5], elR: [20, -58], wrR: [27, -48], handAR: -126 },
  });
  // Zé far right beside the crate
  s += figShadow(1660, 946, 260, 0.3) + `<ellipse cx="1530" cy="954" rx="165" ry="10" fill="${L.shadCol}" opacity="0.24" filter="url(#blur5)"/>`;
  s += pose({
    view: '34', kid: 'ze', h: 260, x: 1660, y: 946, mouth: 'grin', tilt: -2,
    J: { shL: [-12.5, -71.5], elL: [-21, -62], wrL: [-25, -51], handAL: 127, shR: [12.5, -71.5], elR: [20, -59], wrR: [27, -49], handAR: -127 },
  });
  s += crate(1830, 990, 0.95);
  // cans mid-pass with arcs
  s += arc(680, 880, 92, -10, 1, 0.7) + canItem(690, 874, 1.05, -18);
  s += arc(1090, 868, 86, -8, 1, 0.65) + canItem(1100, 862, 1.0, 12);
  s += arc(1470, 858, 80, -6, 1, 0.6) + canItem(1480, 852, 0.95, -14);
  s += finish(L);
  return svgDoc(s, defs(L));
};

frames.fam_G_s53 = () => {
  const L = LIGHT.soft;
  let s = courtEnv(L);
  // radio-swell energy: faint chalk arcs top-left (radio thread motif, no text)
  s += soundArc(210, 300, 1.4, 1, 0.4) + soundArc(290, 340, 1.1, 1, 0.3);
  // Kiko far left running (partial)
  s += figShadow(240, 920, 250, 0.28) + cast(240, 920, 190, 8, 0.24);
  s += pose({
    view: '34', kid: 'kiko', h: 250, x: 240, y: 920, mouth: 'grin', tilt: 6,
    J: { hipL: [-6.4, -48], kneeL: [-15, -34], ankL: [-20, -9], footAL: 30, hipR: [6.4, -48], kneeR: [13, -33], ankR: [16, -8.4], footAR: -30, shL: [-12.5, -71.5], elL: [-19, -60], wrL: [-19, -48], handAL: 110, shR: [12.5, -71.5], elR: [19, -60], wrR: [19, -48], handAR: -110 },
  });
  s += puff(180, 950, 1.2, 0.4);
  // Nono mid-play: receiving, turning with the ball (rhythm)
  s += figShadow(860, 1010, 340, 0.3) + cast(860, 1010, 250, 10, 0.26);
  s += pose({
    view: '34', kid: 'nono', h: 340, x: 860, y: 1010, mouth: 'grin', tilt: 4,
    J: { hipL: [-6.4, -48], kneeL: [-14, -30], ankL: [-18, -8.4], footAL: 24, hipR: [6.4, -48], kneeR: [15, -32], ankR: [20, -8.4], footAR: -28, shL: [-12.5, -71.5], elL: [-22, -62], wrL: [-26, -50], handAL: 130, shR: [12.5, -71.5], elR: [22, -62], wrR: [27, -50], handAR: -130 },
  });
  // THE HELD BOOTS (earned, dark leather + 2 chalk stripes on their sides) on Nono's feet
  // ankL=(-18,-8.4) ankR=(20,-8.4) at s=3.4 -> (798.8, 981.4) / (928, 981.4)
  s += shoeLeather(800, 978, 1.25, 1) + shoeLeather(930, 980, 1.25, -1);
  s += `<g stroke="${CHALK}" stroke-width="3.4" stroke-linecap="round" opacity="0.95">
<path d="M784,970 L812,962 M788,980 L816,972"/><path d="M916,972 L944,964 M920,982 L948,974"/></g>`;
  // motion arcs (rhythm read)
  s += arc(760, 870, 100, -20, 1, 0.6) + arc(960, 850, 90, -16, 1, 0.5);
  s += arc(700, 960, 80, -8, 1, 0.45);
  // ball just off the instep with dashes
  s += ball(962, 1000, 26, 8) + contact(962, 1026, 23, 5, 0.28, VIOLET, false);
  s += `<g stroke="${CHALK}" stroke-width="3.4" fill="none" stroke-linecap="round" opacity="0.55"><path d="M900,1006 q-30,-4 -52,4"/><path d="M906,1014 q-26,2 -44,10"/></g>`;
  // defender Duda lunging from right
  s += figShadow(1330, 986, 300, 0.3) + cast(1330, 986, 220, 9, 0.26);
  s += pose({
    view: '34', kid: 'duda', h: 300, x: 1330, y: 986, mouth: 'effort', tilt: 8,
    J: { hipL: [-6.4, -48], kneeL: [-10, -30], ankL: [-10, -8.4], footAL: 14, hipR: [6.4, -48], kneeR: [16, -34], ankR: [24, -8.4], footAR: -40, shL: [-12.5, -71.5], elL: [-20, -62], wrL: [-24, -52], handAL: 122, shR: [12.5, -71.5], elR: [20, -60], wrR: [26, -50], handAR: -122 },
  });
  s += puff(1420, 1010, 1.3, 0.4);
  s += finish(L);
  return svgDoc(s, defs(L));
};

// ---- emit ----
const OUT = '/home/wizz/youtube-monetize/projects/NONO/pilot/art/styleframes/family';
import { mkdirSync, writeFileSync } from 'fs';
mkdirSync(OUT, { recursive: true });
for (const [name, fn] of Object.entries(frames)) {
  const svg = fn();
  writeFileSync(`${OUT}/${name}.svg`, svg, 'utf-8');
  console.log('wrote', name, (svg.length / 1024).toFixed(0) + 'kb');
}
