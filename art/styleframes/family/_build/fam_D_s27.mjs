// fam_D_s27.mjs — NONO full shot s27 (Seq D, wide, ~5s, cutout_anim): "Next afternoon
// only two friends wait; the ball just sits by the gate; Nono passes at a distance with
// the sack and doesn't stop."
// Built with the staged drawing method (references/drawing-method): read sentences ->
// gesture -> block-in/envelope -> construction (kit joints, 3 volumes) -> masses ->
// contour/ink (3 tiers) -> fill/shade. Construction layers are emitted into a separate
// QA render (fam_D_s27_construction.svg), never into the final frame.
//
// Lineage: cast + drawing system = tools/nono_kit_v4.mjs (D021 kit); court env, defs,
// LIGHT.sinking, ball, sack, capOn are COPIED from tools/build_family.mjs (same family
// look, same court geometry). This file is self-contained and writes only its own frame.
// Run: node _build/fam_D_s27.mjs && node _build/render_s27.cjs
import { leg, arm, head, torso, shorts as shortsFn, INK, PAL, KIDS, f } from '../../../tools/nono_kit_v4.mjs';
import { mkdirSync, writeFileSync } from 'fs';

const W = 1920, H = 1080;
const CHALK = '#F5F0E4', VIOLET = '#3E4C6B', SHAD = '#33395C', OCHRE = '#D89A4A',
      TERRA = '#B85C38', LEATHER = '#6B4630', CONC = '#9B978C', CREAM = '#E8DCC0',
      TIN = '#B9BDBA', GREEN = '#3F6B4F', AMBER = '#C87A3A';

const f1 = n => Math.round(n * 10) / 10;
const poly = (pts, close = true) => 'M' + pts.map(([x, y]) => `${f1(x)} ${f1(y)}`).join(' L') + (close ? ' Z' : '');

// ---------- ground contact (copied from tools/build_family.mjs) ----------
const contact = (x, y, rx = 34, ry = 7, op = 0.32, col = VIOLET, blur = true) =>
  `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${col}" opacity="${op}"${blur ? ' filter="url(#blur3)"' : ''}/>`;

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
// explicit keeper cap (readable at mid-shot scale): green dome + brim over the head
// keeper cap: green dome seated ABOVE the brow line, short brim (sits on the skull, not over the eyes)
function capOn(x, y, h, dir = 1) {
  const s = h / 100, hy = y - 88.4 * s - 4.8 * s;
  const rx = 12.0 * s, ry = 7.0 * s, sw = Math.max(1.6, 2.2 * s);
  return `<g transform="translate(${x} ${hy}) scale(${dir} 1)">
<path d="M${-rx},${-0.6} Q${-rx},${-ry} 0,${-ry} Q${rx * 0.85},${-ry} ${rx * 0.92},${-1.6} Q${rx * 0.5},${2.6} 0,${1.8} Q${-rx * 0.6},${2.4} ${-rx},${-0.6} Z" fill="#3F6B4F" stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round"/>
<path d="M${rx * 0.5},${-3.2} Q${rx * 1.14},${-4.4} ${rx * 1.2},${-1.0} Q${rx * 1.0},${2.2} ${rx * 0.46},${1.6} Z" fill="#35563F" stroke="${INK}" stroke-width="${sw * 0.85}" stroke-linejoin="round"/>

<circle cx="0" cy="${-ry * 0.7}" r="${Math.max(1.6, 2.0 * s)}" fill="#35563F" stroke="${INK}" stroke-width="${Math.max(1, 1.0 * s)}"/></g>`;
}

// ---------- defs (copied) ----------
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

// ---------- court environment (copied from sf01 lineage) ----------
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

// ---------- light preset (W2 table, Seq D = sinking sun) ----------
const LIGHT = {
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
};

// ---------- finish / doc (copied) ----------
const finish = L => `<rect x="0" y="0" width="1920" height="1080" fill="${L.grade}" opacity="${L.gradeOp}"/>
<rect x="0" y="0" width="1920" height="1080" fill="url(#vig)"/>
<rect x="0" y="0" width="1920" height="1080" filter="url(#grain)" opacity="0.26"/>`;

const svgDoc = (inner, defsS) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">${defsS}${inner}</svg>`;

// ---------- cast assembly (pose(): copied from tools/build_family.mjs) ----------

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


// =====================================================================
//  SCENE s27 — read first (staging in sentences)
//  ---------------------------------------------------------------------
//  Wide hold on the court in late afternoon. Down the right side, by the
//  steel gate in the boundary wall, two friends wait: Zé the keeper
//  (tall, deep skin, bottle-green kit, keeper cap) and Kiko (dusty
//  striped shirt, khaki shorts). Both stand still, heads low, arms
//  hanging, dejected but not crying. The ball sits untouched in front of
//  the gate. Far off across the background, small, Nono crosses left to
//  right with the mended sack riding on his shoulder, back to us, and
//  does not stop. Long raking shadows run down-left from one sinking sun.
// =====================================================================
const L = LIGHT.sinking;
const SUN = { kx: 1.15, ky: 0.18 }; // ground projection of a point at height 1: left + slightly down
let uid = 0;

const layer = { env: [], shadow: [], art: [], detail: [], fx: [], gesture: [], blockin: [], construction: [] };
const push = (k, s) => { if (s) layer[k].push(s); };

// ---------- local -> screen ----------
const pt = (X, Y, s) => p => [X + p[0] * s, Y + p[1] * s];
const lerp2 = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];

// ---------- pose-shaped cast shadow (projected skeleton capsules) ----------
function shadowGroup(J, X, Y, s, op = 0.3, capShift = [0, 0]) {
  const pr = p => [X + p[0] * s - (-p[1]) * s * SUN.kx, Y + (-p[1]) * s * SUN.ky];
  const cap = (a, b, w) => {
    const A = pr(a), B = pr(b);
    return `<path d="M${f1(A[0])} ${f1(A[1])} L${f1(B[0])} ${f1(B[1])}" fill="none" stroke-width="${f1(Math.max(1.2, w * s))}"/>`;
  };
  let d = '';
  d += cap(J.hipL, J.kneeL, 10.5) + cap(J.kneeL, J.ankL, 7);
  d += cap(J.hipR, J.kneeR, 10.5) + cap(J.kneeR, J.ankR, 7);
  const hipMid = [(J.hipL[0] + J.hipR[0]) / 2, (J.hipL[1] + J.hipR[1]) / 2];
  d += cap(hipMid, [0, -68], 22);                                   // pelvis -> chest
  d += cap(J.shL, J.elL, 8.5) + cap(J.elL, J.wrL, 6.5);              // far arm
  d += cap(J.shR, J.elR, 8.5) + cap(J.elR, J.wrR, 6.5);              // near arm
  d += cap(J.shL, J.shR, 11);                                       // shoulder bar
  const hc = pr(J.headC);
  d += `<ellipse cx="${f1(hc[0])}" cy="${f1(hc[1])}" rx="${f1(12.6 * s)}" ry="${f1(9.6 * s)}" transform="rotate(-10 ${f1(hc[0])} ${f1(hc[1])})"/>`;
  const fl = pr(J.ankL), fr = pr(J.ankR);
  d += `<ellipse cx="${f1(fl[0] - 3 * s)}" cy="${f1(fl[1])}" rx="${f1(7 * s)}" ry="${f1(3.2 * s)}"/>`;
  d += `<ellipse cx="${f1(fr[0] - 3 * s)}" cy="${f1(fr[1])}" rx="${f1(7 * s)}" ry="${f1(3.2 * s)}"/>`;
  if (capShift[0]) d += `<ellipse cx="${f1(hc[0] + capShift[0] * s)}" cy="${f1(hc[1] - 2 * s)}" rx="${f1(9 * s)}" ry="${f1(3.4 * s)}"/>`;
  return d;
}
const shadowUnion = (shapes, op) => `<g fill="${SHAD}" stroke="${SHAD}" stroke-linecap="round" opacity="${op}" filter="url(#blur2)">${shapes.join('')}</g>`;
const SH_NONO = [], SH_NEAR = [];
const contactFoot = (x, y, h, op = 0.36) =>
  `<ellipse cx="${x}" cy="${y + 3}" rx="${f1(h * 0.11)}" ry="${f1(h * 0.02)}" fill="#2A211A" opacity="${op}" filter="url(#blur3)"/>`;

// ---------- construction sketch (QA render only) ----------
const CSK = { joint: '#1B7FBF', bone: '#1B7FBF', rib: '#C8641E', pelvis: '#8A4FC8', head: '#C8641E', gesture: '#D81B7A', env: '#1B7FBF' };
function constructionSketch({ X, Y, h, J, view, ribA = -6, pelA = 4, headTilt = 0 }) {
  const s = h / 100, p = pt(X, Y, s);
  const dot = (q, r = 3.2, c = CSK.joint) => `<circle cx="${f1(q[0])}" cy="${f1(q[1])}" r="${r}" fill="${c}" opacity="0.92"/>`;
  const bone = (a, b, c = CSK.bone) => `<path d="M${f1(a[0])} ${f1(a[1])} L${f1(b[0])} ${f1(b[1])}" stroke="${c}" stroke-width="1.3" opacity="0.85"/>`;
  let o = '<g>';
  // joints + bones (the kit's joint points, unchanged)
  for (const j of ['hipL', 'kneeL', 'ankL', 'hipR', 'kneeR', 'ankR', 'shL', 'elL', 'wrL', 'shR', 'elR', 'wrR', 'headC']) o += dot(p(J[j]));
  o += bone(p(J.hipL), p(J.kneeL)) + bone(p(J.kneeL), p(J.ankL)) + bone(p(J.hipR), p(J.kneeR)) + bone(p(J.kneeR), p(J.ankR));
  o += bone(p(J.shL), p(J.elL)) + bone(p(J.elL), p(J.wrL)) + bone(p(J.shR), p(J.elR)) + bone(p(J.elR), p(J.wrR));
  o += bone(p(J.shL), p(J.shR)) + bone(p([(J.hipL[0] + J.hipR[0]) / 2, (J.hipL[1] + J.hipR[1]) / 2]), p([0, -66]), '#8A4FC8');
  // three volumes: ribcage, pelvis, head
  const rib = p([0, -66]), pel = p([0, -49]), hd = p([J.headC[0], J.headC[1]]);
  o += `<ellipse cx="${f1(rib[0])}" cy="${f1(rib[1])}" rx="${f1(16 * s)}" ry="${f1(11.5 * s)}" transform="rotate(${ribA} ${f1(rib[0])} ${f1(rib[1])})" fill="none" stroke="${CSK.rib}" stroke-width="1.4" stroke-dasharray="6 4" opacity="0.95"/>`;
  o += `<rect x="${f1(pel[0] - 12 * s)}" y="${f1(pel[1] - 6.5 * s)}" width="${f1(24 * s)}" height="${f1(13 * s)}" transform="rotate(${pelA} ${f1(pel[0])} ${f1(pel[1])})" fill="none" stroke="${CSK.pelvis}" stroke-width="1.4" stroke-dasharray="6 4" opacity="0.95"/>`;
  o += `<circle cx="${f1(hd[0])}" cy="${f1(hd[1])}" r="${f1(11.3 * s)}" fill="none" stroke="${CSK.head}" stroke-width="1.4" stroke-dasharray="6 4" opacity="0.95"/>`;
  // centre-front line of the head, wrapped (salt: the turn shows here)
  o += `<path d="M${f1(hd[0])} ${f1(hd[1] - 11.3 * s)} Q${f1(hd[0] + (view === '34' ? 3.5 : 0) * s)} ${f1(hd[1])} ${f1(hd[0])} ${f1(hd[1] + 10.6 * s)}" fill="none" stroke="${CSK.head}" stroke-width="1" opacity="0.7" transform="rotate(${headTilt} ${f1(hd[0])} ${f1(hd[1])})"/>`;
  o += '</g>';
  return o;
}
function gestureSketch({ X, Y, h, lean = 0, arm = null }) {
  const s = h / 100;
  const yb = Y, yh = Y - h * 0.98;
  let o = `<path d="M${f1(X)} ${f1(yb)} C${f1(X - 4 * s)} ${f1(yb - h * 0.3)} ${f1(X + (2 + lean) * s)} ${f1(yb - h * 0.62)} ${f1(X + lean * s)} ${f1(yh)}" fill="none" stroke="${CSK.gesture}" stroke-width="2.2" stroke-linecap="round" opacity="0.85"/>`;
  if (arm) o += `<path d="M${f1(X + arm[0][0] * s)} ${f1(Y + arm[0][1] * s)} C${f1(X + arm[1][0] * s)} ${f1(Y + arm[1][1] * s)} ${f1(X + arm[2][0] * s)} ${f1(Y + arm[2][1] * s)} ${f1(X + arm[3][0] * s)} ${f1(Y + arm[3][1] * s)}" fill="none" stroke="${CSK.gesture}" stroke-width="1.6" stroke-linecap="round" opacity="0.7"/>`;
  return o;
}
function envelopeSketch({ X, Y, h, wl = 0.3, wr = 0.32 }) {
  const top = Y - h, L0 = X - h * wl, R0 = X + h * wr;
  const pts = [[L0, Y], [X - h * 0.2, top + h * 0.18], [X - h * 0.02, top], [X + h * 0.16, top + h * 0.1], [R0, Y - h * 0.28], [X + h * 0.22, Y]];
  return `<path d="${poly(pts)}" fill="none" stroke="${CSK.env}" stroke-width="1.3" stroke-dasharray="10 6" opacity="0.8"/>`;
}

// ---------- stylised shading passes (inside the locked system) ----------
const SHADE_OP = 0.5, CORE_OP = 0.3;
// crescent along the shadow-side edge of a limb volume: outer edge follows the capsule
// radius, the inner edge tapers to nothing at both ends (a shade, not a tramline)
function shadeCrescent(a, b, ra, rb, X, Y, s, col, inset = 2.4, op = SHADE_OP) {
  const A = [X + a[0] * s, Y + a[1] * s], B = [X + b[0] * s, Y + b[1] * s];
  let dx = B[0] - A[0], dy = B[1] - A[1];
  const len = Math.hypot(dx, dy) || 1; dx /= len; dy /= len;
  const p = [-dy, dx]; // shadow side: left of travel (sun upper-right)
  const n = 6, outer = [], inner = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n;
    const c = [A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t];
    const r = ra + (rb - ra) * t;
    const taper = Math.sin(Math.PI * t);
    outer.push([c[0] + p[0] * r * 0.94, c[1] + p[1] * r * 0.94]);
    const ri = Math.max(0.15, r - inset * taper);
    inner.push([c[0] + p[0] * ri, c[1] + p[1] * ri]);
  }
  return `<path d="${poly(outer.concat(inner.reverse()))}" fill="${col}" opacity="${op}"/>`;
}
const TORSO_PTS = [[-14.5, -73], [-8, -76.2], [0, -76.8], [8, -76.2], [14.5, -73], [17.4, -70.8], [18.6, -66.5], [17.2, -63], [13.8, -63.4], [15.2, -56.2], [8, -53.6], [0, -53.2], [-8, -53.6], [-15.2, -56.2], [-13.8, -63.4], [-17.2, -63], [-18.6, -66.5], [-17.4, -70.8]];
function shadeTorso(X, Y, s, K) {
  const id = 'tsh' + (++uid);
  const leftEdge = [[-14.5, -73], [-17.4, -70.8], [-18.6, -66.5], [-17.2, -63], [-15.2, -56.2], [-9, -54]];
  return `<g transform="translate(${X} ${Y}) scale(${s})">
<clipPath id="${id}" clipPathUnits="userSpaceOnUse"><path d="${poly(TORSO_PTS)}"/></clipPath>
<g clip-path="url(#${id})">
<path d="${poly(leftEdge, false)}" fill="none" stroke="${K.shirtShade}" stroke-width="6.4" opacity="0.62" stroke-linecap="round"/>
<path d="${poly(leftEdge.map(q => [q[0] + 3.2, q[1] + 0.3]), false)}" fill="none" stroke="${K.core}" stroke-width="1.7" opacity="0.42" stroke-linecap="round"/>
<path d="M10,-75 L12.2,-63 L11,-54.4" fill="none" stroke="${K.shirtShade}" stroke-width="2.6" opacity="0.4" stroke-linecap="round"/>
</g></g>`;
}
function shadeHead(hc, X, Y, s, K, tilt = 0, view = 'front') {
  const hx = X + hc[0] * s, hy = Y + hc[1] * s;
  return `<g transform="translate(${f1(hx)} ${f1(hy)}) rotate(${tilt}) scale(${s})">
<clipPath id="hsh${++uid}" clipPathUnits="userSpaceOnUse"><ellipse cx="0" cy="0" rx="11.3" ry="11"/></clipPath>
<g clip-path="url(#hsh${uid})">
<path d="M-11.4,-6 Q-12.6,2 -8.6,8.2 Q-4,11.6 1.4,9.8" fill="none" stroke="${K.shade}" stroke-width="5.4" opacity="0.55" stroke-linecap="round"/>
<path d="M-10.6,-3.4 Q-11.4,2.4 -8,7" fill="none" stroke="${K.shade}" stroke-width="2" opacity="0.4" stroke-linecap="round"/>
</g></g>`;
}
function rimLight(hc, X, Y, s, tilt = 0, col = '#F7DFA6', op = 0.8, w = 1.6) {
  const hx = X + hc[0] * s, hy = Y + hc[1] * s;
  // on the skin's own silhouette (right cheek -> jaw), below the hair line
  return `<path d="M${f1(hx + 10.3 * s)} ${f1(hy + 0.6 * s)} Q${f1(hx + 10.9 * s)} ${f1(hy + 5.2 * s)} ${f1(hx + 6.6 * s)} ${f1(hy + 8.6 * s)}" transform="rotate(${tilt} ${f1(hx)} ${f1(hy)})" fill="none" stroke="${col}" stroke-width="${f1(w * s)}" stroke-linecap="round" opacity="${op}"/>`;
}
function rimSeg(a, b, X, Y, s, col = '#F7DFA6', op = 0.7, w = 1.4) {
  const A = [X + a[0] * s, Y + a[1] * s], B = [X + b[0] * s, Y + b[1] * s];
  return `<path d="M${f1(A[0])} ${f1(A[1])} L${f1(B[0])} ${f1(B[1])}" stroke="${col}" stroke-width="${f1(w * s)}" stroke-linecap="round" opacity="${op}"/>`;
}

// ---------- gate in the boundary wall (same steel gate as s26; opening + threshold) ----------
function gate(x0, x1, yb) {
  const yt = yb - 126, w = x1 - x0;
  const steel = '#7A8288', steelD = '#5E666C', steelL = '#98A0A6';
  let o = `<g filter="url(#wobLite)">`;
  // the street beyond reads as a dark warm opening between the posts
  o += `<rect x="${x0 + 10}" y="${yt + 10}" width="${w - 20}" height="${yb - yt - 10}" fill="#3E2A20" opacity="0.82"/>`;
  o += `<rect x="${x0 + 10}" y="${yt + 10}" width="${w - 20}" height="22" fill="#8A5E3C" opacity="0.55"/>`;
  // ground shadow: the gate's bars raking left on the court strip
  o += `<g stroke="${SHAD}" opacity="0.22" stroke-linecap="round" filter="url(#blur3)">`;
  for (let i = 0; i <= 10; i++) o += `<path d="M${x0 + 12 + i * (w - 24) / 10},${yb - 4} L${x0 - 70 + i * (w - 24) / 10},${yb + 16}"/>`;
  o += `<path d="M${x0 + 6},${yb - 4} L${x0 - 76},${yb + 16}" stroke-width="8"/><path d="M${x1 - 6},${yb - 4} L${x1 - 88},${yb + 16}" stroke-width="8"/></g>`;
  // threshold step
  o += `<path d="M${x0 - 6},${yb} L${x1 + 6},${yb} L${x1 + 2},${yb + 12} L${x0 - 2},${yb + 12} Z" fill="${CONC}" stroke="${INK}" stroke-width="2" opacity="0.95"/>`;
  o += `<path d="M${x0 - 6},${yb} L${x1 + 6},${yb}" stroke="${INK}" stroke-width="1.4" opacity="0.5"/>`;
  // posts
  for (const px of [x0, x1 - 12]) {
    o += `<rect x="${px}" y="${yt - 8}" width="12" height="${126 + 14}" fill="${steel}" stroke="${INK}" stroke-width="2.2"/>
<rect x="${px + 1.5}" y="${yt - 12}" width="9" height="6" fill="${steelL}" stroke="${INK}" stroke-width="1.6"/>
<path d="M${px + 8},${yt - 4} L${px + 8},${yb + 6}" stroke="${steelD}" stroke-width="2" opacity="0.8"/>`;
  }
  // leaves: two panels of bars over the dark opening
  const in0 = x0 + 12, in1 = x1 - 12, mid = (in0 + in1) / 2;
  for (const [a, b] of [[in0, mid - 1], [mid + 1, in1]]) {
    o += `<path d="M${a},${yt} L${b},${yt} L${b},${yb - 2} L${a},${yb - 2} Z" fill="none" stroke="${steelD}" stroke-width="3"/>`;
    o += `<path d="M${a},${yt + 2} L${b},${yt + 2} M${a},${yt + 44} L${b},${yt + 44} M${a},${yb - 4} L${b},${yb - 4}" stroke="${steelD}" stroke-width="2.2" opacity="0.9"/>`;
    for (let x = a + 9; x < b - 4; x += 13) o += `<path d="M${x},${yt + 3} L${x},${yb - 5}" stroke="${steel}" stroke-width="2.6" opacity="0.95"/>`;
    o += `<path d="M${a + 2},${yt + 46} L${b - 2},${yb - 7}" stroke="${steel}" stroke-width="2" opacity="0.55"/>`;
  }
  // latch + hinges
  o += `<circle cx="${mid + 8}" cy="${yb - 62}" r="4.2" fill="${steelL}" stroke="${INK}" stroke-width="1.6"/>
<rect x="${in0 - 2}" y="${yt + 18}" width="7" height="12" fill="${steelD}" stroke="${INK}" stroke-width="1.4"/>
<rect x="${in1 - 5}" y="${yb - 40}" width="7" height="12" fill="${steelD}" stroke="${INK}" stroke-width="1.4"/>`;
  // rust + sun-side rim
  o += `<g fill="${L.repairA}" opacity="0.5"><ellipse cx="${in0 + 24}" cy="${yb - 16}" rx="9" ry="4"/><ellipse cx="${in1 - 30}" cy="${yt + 30}" rx="7" ry="3.4"/><ellipse cx="${mid}" cy="${yb - 9}" rx="11" ry="4"/></g>`;
  o += `<path d="M${x1 - 14},${yt - 10} L${x1 - 14},${yb}" stroke="${L.glint}" stroke-width="1.6" opacity="0.6"/><path d="M${in0},${yt} L${in1},${yt}" stroke="${L.glint}" stroke-width="1.6" opacity="0.6"/>`;
  o += `</g>`;
  return o;
}

// ---------- the two friends ----------
const ZE_X = 1440, ZE_Y = 952, ZE_H = 232;
const KIKO_X = 1556, KIKO_Y = 936, KIKO_H = 214;
const NONO_X = 690, NONO_Y = 706, NONO_H = 104;

const ZE_J = {
  hipL: [-7.0, -48], kneeL: [-8.6, -27.6], ankL: [-6.2, -8.4], footAL: 6,
  hipR: [6.2, -48], kneeR: [7.8, -27.0], ankR: [6.6, -8.4], footAR: -6,
  shL: [-11.2, -70.2], elL: [-14.4, -55.6], wrL: [-13.4, -44.4], handAL: 84,
  shR: [10.8, -70.6], elR: [14.0, -55.8], wrR: [13.0, -44.6], handAR: -84,
  headC: [0, -88.4], tilt: 5,
};
const KIKO_J = {
  hipL: [-6.4, -48], kneeL: [-9.2, -27.4], ankL: [-8.2, -8.4], footAL: 10,
  hipR: [6.4, -48], kneeR: [5.4, -26.4], ankR: [3.8, -8.4], footAR: -5,
  shL: [-12.5, -71.0], elL: [-16.2, -56.4], wrL: [-16.8, -46.2], handAL: 96,
  shR: [12.5, -71.0], elR: [14.6, -57.2], wrR: [5.6, -53.4], handAR: -120,
  headC: [-0.6, -88.0], tilt: -5,
};
const NONO_J = {
  hipL: [-6.4, -48], kneeL: [-10.6, -31.4], ankL: [-13.0, -6.2], footAL: 0,
  hipR: [6.4, -48], kneeR: [10.6, -31.6], ankR: [9.0, -8.6], footAR: 0,
  shL: [-12.5, -71.5], elL: [-15.6, -60.4], wrL: [-12.4, -50.8], handAL: 92,
  shR: [12.5, -71.5], elR: [18.0, -76.2], wrR: [15.6, -73.2], handAR: -96,
  headC: [0.8, -88.4], tilt: -2,
};

function figureBlock({ X, Y, H, kid, view, J, mouth = 'smile', tilt = 0, cap = 0, stripes = false, shade = true, rim = true, shadowOp = 0.3, sackOn = false }) {
  const s = H / 100, K = KIDS[kid];
  const lit = { nono: '#4B77C9', ze: '#5E8A62', kiko: '#F5EFE0', duda: '#D8925E' }[kid] || '#4B77C9';
  let art = pose({ view, kid, h: H, x: X, y: Y, J, mouth, tilt });
  art = art.replaceAll('#4B77C9', lit);
  // Kiko's dusty stripes, clipped to his own torso outline
  if (stripes) {
    const id = 'kstr' + (++uid);
    let st = `<g transform="translate(${X} ${Y}) scale(${s})"><clipPath id="${id}" clipPathUnits="userSpaceOnUse"><path d="${poly(TORSO_PTS)}"/></clipPath><g clip-path="url(#${id})" fill="none" stroke="#2F5DBA" stroke-width="2.7" opacity="0.5">`;
    for (let i = 0; i < 4; i++) st += `<path d="M-11,${-67.8 + i * 4.3} Q0,${-66.2 + i * 4.3} 11,${-67.8 + i * 4.3}"/>`;
    st += '</g></g>';
    art += st;
  }
  // keeper cap, rotated with the head's tilt about the head centre
  if (cap) {
    const s2 = H / 100, hx = X + J.headC[0] * s2, hy = Y + J.headC[1] * s2;
    art += `<g transform="rotate(${tilt} ${f1(hx)} ${f1(hy)})">${capOn(X, Y, H, cap)}</g>`;
  }
  // sack riding the shoulder (drawn over the back, tied neck under the grip hand)
  if (sackOn) {
    const sx = X + 14 * s, sy = Y - 54 * s;
    art += sack(sx, sy, 24 * s, 36 * s, -12);
    art += `<path d="M${f1(sx + 5 * s)},${f1(sy + 12 * s)} L${f1(sx + 13 * s)},${f1(sy + 7 * s)} L${f1(sx + 16 * s)},${f1(sy + 16 * s)} L${f1(sx + 8 * s)},${f1(sy + 21 * s)} Z" fill="#A89066" stroke="${INK}" stroke-width="${f1(1.1 * s)}"/>`;
    art += `<path d="M${f1(sx + 6 * s)},${f1(sy + 13 * s)} L${f1(sx + 14 * s)},${f1(sy + 19 * s)} M${f1(sx + 13 * s)},${f1(sy + 8 * s)} L${f1(sx + 9 * s)},${f1(sy + 20 * s)}" stroke="${CHALK}" stroke-width="${f1(0.8 * s)}" opacity="0.9"/>`;
    // grip mitt over the tied neck
    const gx = sx + 1.2 * s, gy = sy - 20.5 * s;
    art += `<g transform="translate(${f1(gx)} ${f1(gy)}) rotate(-16)"><path d="M${-2.6 * s},${1.6 * s} q${-1 * s},${-2.6 * s} ${1.4 * s},${-3.2 * s} q${2.6 * s},${-0.6 * s} ${3 * s},${1.8 * s} q${0.4 * s},${2.4 * s} ${-1.8 * s},${2.9 * s} q${-2.2 * s},${0.4 * s} ${-2.6 * s},${-1.5 * s} Z" fill="${KIDS.nono.skin}" stroke="${INK}" stroke-width="${f1(1.3 * s)}"/><path d="M${-1.4 * s},${0.2 * s} q${1.6 * s},${-0.8 * s} ${2.9 * s},${0.2 * s}" stroke="${INK}" stroke-width="${f1(0.7 * s)}" fill="none" opacity="0.6"/></g>`;
  }
  // shade + core + rim
  let sh = '';
  if (shade) {
    sh += shadeHead(J.headC, X, Y, s, K, tilt, view);
    sh += shadeTorso(X, Y, s, K);
    sh += shadeCrescent(J.kneeL, J.ankL, 5.2, 4.0, X, Y, s, K.shade, 2.3);
    sh += shadeCrescent(J.kneeR, J.ankR, 5.2, 4.0, X, Y, s, K.shade, 2.3);
    sh += shadeCrescent(lerp2(J.hipL, J.kneeL, 0.55), J.kneeL, 6.4, 5.6, X, Y, s, K.shade, 2.2);
    sh += shadeCrescent(J.elL, J.wrL, 4.8, 3.8, X, Y, s, K.shade, 1.9);
    sh += shadeCrescent(J.elR, J.wrR, 4.8, 3.8, X, Y, s, K.shade, 1.9);
  }
  let rl = '';
  if (rim) {
    rl += rimSeg([10.5, -72], [16.5, -68.5], X, Y, s, '#F7DFA6', 0.65, 2.2);   // near shoulder
    rl += rimSeg([9.5, -50], [8.2, -40], X, Y, s, '#F7DFA6', 0.4, 1.6);      // near hip
    rl += rimSeg([J.kneeR[0] + 1.5, J.kneeR[1]], [J.ankR[0] + 1.5, J.ankR[1]], X, Y, s, '#F7DFA6', 0.4, 1.2);
  }
  // construction (QA only)
  push('gesture', gestureSketch({ X, Y, h: H, lean: view === '34' ? 1.5 : 0, arm: [J.shR, J.elR, J.wrR, [J.wrR[0] + 1, J.wrR[1] + 6]] }));
  push('blockin', envelopeSketch({ X, Y, h: H }));
  push('construction', constructionSketch({ X, Y, h: H, J, view, ribA: kid === 'ze' ? -7 : -4, pelA: kid === 'ze' ? 5 : 2, headTilt: tilt }));
  push('shadow', contactFoot(X, Y, H));
  (H < 150 ? SH_NONO : SH_NEAR).push(shadowGroup(J, X, Y, s, shadowOp, cap ? [6, 0] : [0, 0]));
  push('art', art + sh + rl);
  return { art, sh, rl };
}

// gate + wall cast first (it is the furthest plane), then the far figure, then the near pair, then the ball.
push('env', courtEnv(L));
push('env', gate(1600, 1774, 648));
figureBlock({ X: NONO_X, Y: NONO_Y, H: NONO_H, kid: 'nono', view: 'back', J: NONO_J, mouth: 'smile', tilt: -2, shadowOp: 0.28, sackOn: true });
figureBlock({ X: ZE_X, Y: ZE_Y, H: ZE_H, kid: 'ze', view: '34', J: ZE_J, mouth: 'sad', tilt: 5, cap: 1, shadowOp: 0.36 });
figureBlock({ X: KIKO_X, Y: KIKO_Y, H: KIKO_H, kid: 'kiko', view: 'front', J: KIKO_J, mouth: 'sad', tilt: -5, stripes: true, shadowOp: 0.36 });
push('shadow', shadowUnion(SH_NONO, 0.26) + shadowUnion(SH_NEAR, 0.34));
// the ball, still, by the gate
const BALL = { x: 1690, y: 700, r: 14 };
push('art', ball(BALL.x, BALL.y, BALL.r, -12));
push('shadow', `<g fill="${SHAD}" opacity="0.34" filter="url(#blur2)"><ellipse cx="${BALL.x - BALL.r * 2.4}" cy="${BALL.y + BALL.r * 1.02}" rx="${BALL.r * 1.45}" ry="${BALL.r * 0.26}"/></g><ellipse cx="${BALL.x - 1}" cy="${BALL.y + BALL.r * 0.9}" rx="${BALL.r * 0.98}" ry="${BALL.r * 0.26}" fill="${SHAD}" opacity="0.38" filter="url(#blur2)"/><ellipse cx="${BALL.x - 1}" cy="${BALL.y + BALL.r * 0.93}" rx="${BALL.r * 0.7}" ry="${BALL.r * 0.15}" fill="#2A211A" opacity="0.45"/>`);
// wind: a couple of leaves and dust, nothing moved on the court
push('fx', `<g filter="url(#wobLite)" fill="${L.leafShad}" opacity="0.75"><path d="M795,668 q10,-5 16,2 q-10,7 -16,-2 Z"/><path d="M860,702 q8,-4 13,1 q-8,6 -13,-1 Z" opacity="0.6"/></g>`);
push('fx', `<g fill="${L.dustCol}" filter="url(#blur5)" opacity="0.5"><circle cx="470" cy="820" r="4"/><circle cx="980" cy="760" r="3"/><circle cx="1720" cy="880" r="4"/></g>`);

// ---------- scale tags (QA render only) ----------
const TAGS = [
  { x: NONO_X, y: NONO_Y + 26, t: `Nono ${NONO_H}px back 3/4` },
  { x: ZE_X, y: ZE_Y + 48, t: `Zé ${ZE_H}px 3/4 + cap` },
  { x: KIKO_X, y: KIKO_Y + 26, t: `Kiko ${KIKO_H}px front` },
  { x: BALL.x, y: BALL.y + 44, t: `ball r${BALL.r}` },
];
const scaleTags = () => `<g font-family="ui-monospace,Menlo,monospace" font-size="15" fill="#1B2A4A" paint-order="stroke" stroke="#F5F0E4" stroke-width="4" stroke-linejoin="round">${TAGS.map(t => `<text x="${t.x}" y="${t.y}" text-anchor="middle">${t.t}</text>`).join('')}</g>`;

// ---------- frame assembly ----------
function frameSvg({ construction = false } = {}) {
  let s = '';
  for (const k of ['env', 'shadow', 'art', 'detail', 'fx']) s += layer[k].join('\n') + '\n';
  s += finish(L);
  if (construction) s += `<g>${layer.gesture.join('')}${layer.blockin.join('')}${layer.construction.join('')}</g>` + scaleTags();
  return svgDoc(s, defs(L) + `<defs><filter id="blur2" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2"/></filter></defs>`);
}

const FAM = new URL('..', import.meta.url).pathname;
const OUT = '/home/wizz/youtube-monetize/projects/NONO/pilot/art/styleframes/family';
mkdirSync(`${OUT}/_qa`, { recursive: true });
writeFileSync(`${OUT}/fam_D_s27.svg`, frameSvg());
writeFileSync(`${OUT}/_qa/fam_D_s27_construction.svg`, frameSvg({ construction: true }));
console.log('wrote fam_D_s27.svg + _qa/fam_D_s27_construction.svg');
