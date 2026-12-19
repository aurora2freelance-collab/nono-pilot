// nono_kit_v4.mjs — NONO joint-construction kit (round 7, D021)
// Port of illustration-flat-kit construction math into NONO's look:
// outline-cartoon ink tiers (2.5/2/1.5 px @300px figure), flat fill +
// one shade tone + body-core, riso grain applied by the caller.
// All parts derive from JOINT POINTS (hip/knee/ankle, shoulder/elbow/wrist).
// Palette: style-bible tokens. Figures: feet at (0,0), height = h units (100u base).
import { f, poly, P, open, smooth, tube, add, sub, mul, norm, perp, lerp } from '../../../../../.agents/skills/illustration-flat/scripts/flat-kit.mjs';

export const INK = '#2A211A';
export const PAL = {
  skin: '#9C5B3C', skinShade: '#7F4626', hair: '#231B15', hairHi: '#4A3A2E',
  shirt: '#2F5DBA', shirtShade: '#254B85', core: '#3A64A4', trim: '#E3B23C',
  shorts: '#6E6353', shortsShade: '#5A5147', patch: '#D89A4A', chalk: '#F5F0E4',
  cheek: '#C77B54', tongue: '#C96A4A', patchBlue: '#44699B',
  zeSkin: '#6E4330', zeShade: '#52331F', zeShirt: '#3F6B4F', zeShade2: '#2F5540', zeCore: '#35604A',
  dudaSkin: '#A8623A', dudaShade: '#8A4E2C', dudaShirt: '#B85C38', dudaShade2: '#9E4A28', dudaCore: '#C97A50',
  kikoSkin: '#B8714E', kikoShade: '#9A5E3E', kikoShirt: '#E8DCC0', kikoShade2: '#C9B896', kikoCore: '#D5C6A2',
  fringeHi: '#5E8A6C', capShade: '#35563F',
};
export const KIDS = {
  nono: { skin: PAL.skin, shade: PAL.skinShade, shirt: PAL.shirt, shirtShade: PAL.shirtShade, core: PAL.core, trim: PAL.trim, shorts: PAL.shorts, shortsShade: PAL.shortsShade, patch: PAL.patch, patchC: PAL.patchBlue, hair: PAL.hair, hairHi: PAL.hairHi, hairStyle: 'curls', cheek: PAL.cheek },
  ze:   { skin: PAL.zeSkin, shade: PAL.zeShade, shirt: PAL.zeShirt, shirtShade: PAL.zeShade2, core: PAL.zeCore, trim: PAL.zeCore, shorts: '#6B4630', shortsShade: '#52331F', patch: '#6B4630', patchC: '#52331F', hair: PAL.zeShirt, hairHi: PAL.fringeHi, hairStyle: 'cap', cheek: null },
  duda: { skin: PAL.dudaSkin, shade: PAL.dudaShade, shirt: PAL.dudaShirt, shirtShade: PAL.dudaShade2, core: PAL.dudaCore, trim: PAL.dudaCore, shorts: '#6B4630', shortsShade: '#52331F', patch: PAL.patch, patchC: PAL.patch, hair: PAL.hair, hairHi: PAL.hairHi, hairStyle: 'puff', cheek: PAL.cheek },
  kiko: { skin: PAL.kikoSkin, shade: PAL.kikoShade, shirt: PAL.kikoShirt, shirtShade: PAL.kikoShade2, core: PAL.kikoCore, trim: PAL.kikoShade2, shorts: PAL.shorts, shortsShade: PAL.shortsShade, patch: PAL.kikoShade2, patchC: PAL.kikoCore, hair: PAL.hair, hairHi: PAL.hairHi, hairStyle: 'fringe', cheek: PAL.cheek },
};

// ---------- prims (px-normalized strokes: caller passes px per tier) ----------
const S = (pts, fill, px, extra = '') => `<path d="${poly(pts)}" fill="${fill}" stroke="${INK}" stroke-width="${f(px)}" stroke-linejoin="round" ${extra}/>`;
const SO = (pts, px, col = INK, op = null) => `<path d="${open(pts)}" fill="none" stroke="${col}" stroke-width="${f(px)}" stroke-linecap="round"${op !== null ? ` opacity="${op}"` : ''}/>`;
const tubeS = (pts, fill, px) => `<path d="${tube(pts)}" fill="${fill}" stroke="${INK}" stroke-width="${f(px)}" stroke-linejoin="round"/>`;
const crease = (a, b, px, col = INK, op = 0.55) => `<path d="M${f(a[0])} ${f(a[1])} Q${f((a[0]+b[0])/2 + (b[1]-a[1])*0.08)} ${f((a[1]+b[1])/2 - (b[0]-a[0])*0.08)} ${f(b[0])} ${f(b[1])}" fill="none" stroke="${col}" stroke-width="${f(px)}" stroke-linecap="round" opacity="${op}"/>`;
const ln = (a, b, px, col = INK, op = 1) => `<path d="M${f(a[0])} ${f(a[1])} L${f(b[0])} ${f(b[1])}" fill="none" stroke="${col}" stroke-width="${f(px)}" stroke-linecap="round" opacity="${op}"/>`;

// ---------- LEG: thigh+shin as overlapping jointed capsules, shin first ----------
// hip/knee/ank: scene pts. footA: foot direction (deg). stripes=true (Nono only).
export function leg({ hip, knee, ank, footA = 0, s = 1, px, stripes = false, foot = 'front', k, skin = '#9C5B3C' }) {
  const o = [];
  const thigh = [[hip[0], hip[1], 7.4], [(hip[0]+knee[0])/2, (hip[1]+knee[1])/2, 6.5], [knee[0], knee[1], 5.6]];
  const shin = [[knee[0], knee[1], 5.3], [(knee[0]+ank[0])/2, (knee[1]+ank[1])/2, 4.7], [ank[0], ank[1], 4.1]];
  o.push(tubeS(shin, skin, px.o));
  o.push(tubeS(thigh, skin, px.o));
  const kd = norm(sub(ank, hip)), kn1 = perp(kd);
  o.push(crease([knee[0] - kn1[0]*2.2*s, knee[1] - kn1[1]*2.2*s], [knee[0] + kn1[0]*2.2*s, knee[1] + kn1[1]*2.2*s], px.d));
  // bare foot: heel/instep/sole + toes + 2 chalk stripes on the instep
  const fa = footA * Math.PI / 180, ca = Math.cos(fa), sa = Math.sin(fa);
  const fp = (x, y) => [ank[0] + x * ca - y * sa, ank[1] + x * sa + y * ca];
  if (foot === 'none') return o.join('\n');
  if (foot === 'back') { // heels/soles from behind: no instep stripes
    o.push(S([fp(-2.4,-8), fp(-7.5,-7.8), fp(-10.8,-5.6), fp(-10.4,-2.4), fp(-6,-0.6), fp(-1.4,-0.4), fp(1.6,-0.3), fp(2.2,-3), fp(1.6,-7.6)], skin, px.o));
    o.push(SO([fp(-9.6,-1.6), fp(-1.4,-1.8)], px.d, INK, 0.4)); // sole hint
  } else if (foot === 'front') {
    const dir = 1;
    o.push(S([fp(dir*-2.2,-8.2), fp(dir*-9.4,-7.6), fp(dir*-12.6,-5.2), fp(dir*-12.2,-2.4), fp(dir*-8.6,-0.9), fp(dir*-3.4,-0.2), fp(dir*1.2,-0.1), fp(dir*2.6,-0.4), fp(dir*2.1,-3.4), fp(dir*1.2,-7.9)], skin, px.o));
    o.push(SO([fp(dir*-10.6,-3.4), fp(dir*-8.2,-2.4)], px.d));
    if (stripes) { o.push(ln(fp(dir*-7.6,-6.4), fp(dir*-8,-2.6), px.f, PAL.chalk)); o.push(ln(fp(dir*-4.9,-6.9), fp(dir*-5.2,-2.9), px.f, PAL.chalk)); }
  } else { // side/profile foot pointing along footA
    o.push(S([fp(-1.4,-8.2), fp(-5.6,-8.6), fp(-10.4,-7.4), fp(-13.6,-5.8), fp(-13,-3), fp(-11,-1.2), fp(-6.6,-0.7), fp(-1.6,-0.2), fp(1.8,-0.1), fp(1.4,-3.2), fp(0.9,-7.6)], skin, px.o));
    o.push(SO([fp(-11.4,-3.2), fp(-8.6,-2.4)], px.d));
    if (stripes) { o.push(ln(fp(-7.4,-6.6), fp(-8,-2.9), px.f, PAL.chalk)); o.push(ln(fp(-4.4,-7.1), fp(-4.9,-3.3), px.f, PAL.chalk)); }
  }
  return o.join('\n');
}

// ---------- ARM: sleeve + upper + forearm overlap, mitt hand w/ thumb ----------
export function arm({ sh, el, wr, handA = 0, s = 1, px, k, hand = 'open' }) {
  const o = [];
  const upper = [[sh[0], sh[1], 6.6], [(sh[0]+el[0])/2, (sh[1]+el[1])/2, 6.0], [el[0], el[1], 5.2]];
  const fore = [[el[0], el[1], 4.9], [(el[0]+wr[0])/2, (el[1]+wr[1])/2, 4.4], [wr[0], wr[1], 3.9]];
  o.push(tubeS(fore, k.skin, px.o));
  o.push(tubeS(upper, k.skin, px.o));
  // short sleeve over the upper arm
  const d1 = norm(sub(el, sh));
  o.push(tubeS([[sh[0] - d1[1]*0.2, sh[1] + d1[0]*0.2, 7.6], [(sh[0]+el[0])/2, (sh[1]+el[1])/2, 7.2], [add(el, mul(d1, -1))[0], add(el, mul(d1, -1))[1], 6.6]], k.shirt, px.o));
  o.push(SO([[sh[0] - d1[1]*1.2, sh[1] + d1[0]*1.2], [add(el, mul(d1, -1.4))[0] - d1[1]*6.2, add(el, mul(d1, -1.4))[1] + d1[0]*6.2]], px.o, k.shirt));
  o.push(crease([el[0] - 1.2*s, el[1] - 1.2*s], [el[0] + 1.6*s, el[1] + 0.4*s], px.d));
  // mitten hand + thumb + 2 finger splits
  const ha = handA * Math.PI / 180, ca = Math.cos(ha), sa = Math.sin(ha);
  const d2 = norm(sub(wr, el));
  const hc = [wr[0] + d2[0] * 2.2, wr[1] + d2[1] * 2.2];
  const hp = (x, y) => [hc[0] + x * ca - y * sa, hc[1] + x * sa + y * ca];
  o.push(S([hp(-3.4,-2.8), hp(-4.9,0.4), hp(-4.4,3.2), hp(-2.6,4.6), hp(-0.4,4.9), hp(1.8,4.3), hp(3,2.6), hp(3.2,-0.4), hp(2,-3), hp(0.4,-4.2)], k.skin, px.o));
  o.push(S([hp(-2.2,-3.4), hp(-4.1,-4.6), hp(-4.7,-3.2), hp(-3.4,-1.8)], k.skin, px.o)); // thumb
  o.push(ln(hp(-1.2,4.2), hp(-1.5,1.2), px.d)); o.push(ln(hp(0.9,4.4), hp(0.7,1.4), px.d)); // finger splits
  o.push(crease(hp(-3.3,-2.6), hp(-2.2,-3.6), px.d)); // thumb crease
  return o.join('\n');
}

// ---------- TORSO: sleeved shirt, mustard V-trim, hem, patch, shades ----------
export function torso(view, s, px, k, lean = 0) {
  const w = view === 'side' ? 0.56 : 1;
  const o = [];
  const pts = [[-14.5*w, -73], [-8*w, -76.2], [0, -76.8], [8*w, -76.2], [14.5*w, -73], [17.4*w, -70.8], [18.6*w, -66.5], [17.2*w, -63], [13.8*w, -63.4], [15.2*w, -56.2], [8*w, -53.6], [0, -53.2], [-8*w, -53.6], [-15.2*w, -56.2], [-13.8*w, -63.4], [-17.2*w, -63], [-18.6*w, -66.5], [-17.4*w, -70.8]];
  o.push(S(pts, k.shirt, px.o));
  if (view === 'back') { // PLAIN back: no placket/V/pocket/core; patch mirrored to the far side
    o.push(S([[6.5, -68], [2, -66.5], [3, -61.5], [6.5, -60.8], [8, -64.5]].map(p => [p[0]*w, p[1]]), k.patchC, px.o, 'opacity="0.55"'));
  } else {
    o.push(S([[-14.5, -56], [-7, -58.4], [-2, -58.4], [-2, -55.6], [-9, -55.3], [-14.2, -56]].map(p => [p[0]*w, p[1]]), k.shirtShade, px.o, 'opacity="0.9"'));
    o.push(S([[-3.5, -71.5], [0, -72.8], [3.5, -71.5], [3.9, -60], [0, -59.2], [-3.9, -59.6]].map(p => [p[0]*w, p[1]]), k.core, px.o, 'opacity="0.75"'));
    o.push(S([[-3.9, -71], [3.5, -71.6], [4.3, -61], [3.6, -60.4]].map(p => [p[0]*w, p[1]]), '#4B77C9', px.o, 'opacity="0.55"')); // sunlit-side tone
    o.push(SO([[-14.2, -56], [0, -52.6], [14.5*w, -56.5]].map(p => [p[0]*w, p[1]]), px.f, k.trim));
    o.push(SO([[-3.2, -72.6], [0, -70.6], [3.2, -72.4]].map(p => [p[0]*w, p[1]]), px.f, k.trim));
    o.push(S([[-6.5, -68], [-2, -66.5], [-3, -61.5], [-6.5, -60.8], [-8, -64.5]].map(p => [p[0]*w, p[1]]), k.patchC, px.o, 'opacity="0.6"'));
  }
  return o.join('\n');
}

// ---------- SHORTS ----------
export function shorts(view, s, px, k) {
  const w = view === 'side' ? 0.56 : 1;
  const o = [S([[-12, -56], [12, -56], [13, -46.5], [0, -44], [-13, -46.5]].map(p => [p[0]*w, p[1]]), k.shorts, px.o)];
  o.push(S([[-12, -56], [-5, -56], [-5.5, -44.6], [-10.2, -45.2], [-12.6, -46.6]].map(p => [p[0]*w, p[1]]), k.shortsShade, px.o, 'opacity="0.9"'));
  o.push(S([[4, -54.5], [11, -54.5], [11, -48.5], [4, -48.5]].map(p => [p[0]*w, p[1]]), k.patch, px.o, 'opacity="0.85"'));
  return o.join('\n');
}

// ---------- HEAD: per-view true turnaround, brows visible, catchlights ----------
export function head(c, view, { mouth = 'smile', s = 1, px, k, tilt = 0 } = {}) {
  const o = [];
  const g = [`<g transform="translate(${f(c[0])} ${f(c[1])}) rotate(${f(tilt)})">`];
  const E = (x, y, rx, ry, pxx, py, pr, hr, hy) => {
    g.push(`<ellipse cx="${f(x)}" cy="${f(y)}" rx="${f(rx)}" ry="${f(ry)}" fill="#FFFFFF" stroke="${INK}" stroke-width="${f(pxx)}"/>`);
    g.push(`<circle cx="${f(x + px_(0.7, rx) * 0 + p_(x, rx))}" cy="${f(y + 1)}" r="${f(pr)}" fill="${INK}"/>`);
    g.push(`<circle cx="${f(x - 0.8)}" cy="${f(y - 2.1)}" r="${f(hr)}" fill="#FFFFFF"/>`);
    g.push(`<circle cx="${f(x + 1.4)}" cy="${f(y + 1.9)}" r="${f(hr * 0.45)}" fill="#FFFFFF" opacity="0.9"/>`);
  };
  const p_ = (x, rx) => (view === '34' ? 1.1 : 0.7);
  const px_ = () => 0;
  if (view === 'back') {
    g.push(`<ellipse cx="0" cy="0" rx="11.3" ry="11" fill="${k.skin}" stroke="${INK}" stroke-width="${f(px.o)}"/>`);
    g.push(S([[-11.6,-1],[-13.8,-1.8],[-13.4,0.8],[-13,3.2],[-11.2,2.4]].map(p=>[p[0],p[1]+0.6]), k.skin, px.f));
    g.push(S([[11.6,-1],[13.8,-1.8],[13.4,0.8],[13,3.2],[11.2,2.4]].map(p=>[p[0],p[1]+0.6]), k.skin, px.f));
    g.push(S([[-11.9,-2.6],[-13.8,-7.2],[-10.4,-9.8],[-8.4,-12.2],[-5,-11],[-2.2,-13.4],[0.8,-11.2],[3.8,-13.4],[6.6,-11],[10,-12.8],[11.2,-9.4],[13.6,-7.4],[12.2,-3.8],[12.2,2.4],[10.4,5.8],[7.6,8],[3,8.4],[-2.6,8.6],[-7.6,7.2],[-11.4,5.4],[-11.9,0.8]], k.hair, px.o));
    g.push(SO([[-8.4,-7.2],[-6,-8.9],[-3.4,-7.8]], px.f, k.hairHi));
    g.push(SO([[2.6,-9.4],[5.4,-10.4],[7.4,-8.2]], px.f, k.hairHi));
    g.push(SO([[-6.4,0.2],[-3,1.8],[1,1],[4.6,1.6],[7.6,3.4]], px.f, k.hairHi));
    g.push(S([[-3.4,8.2],[3.4,8.2],[3,10.4],[-3,10.4]], k.hair, px.o, 'opacity="0.9"'));
  } else if (view === 'side') {
    g.push(S([[-9.4,-2.6],[-10.4,3.4],[-6.4,6.2],[-1,8.2],[5.4,6.6],[10.9,4.4],[10.9,-2.6],[11,-8.4],[6.4,-11.8],[2,-14.8],[-3.4,-13.6],[-9.2,-11.8],[-9.9,-6.2]], k.skin, px.o));
    g.push(S([[-9.8,-2.2],[-12.6,-1.4],[-11.6,0.6],[-10.6,1.2],[-9,-0.4],[-9.2,-1.6]], k.skin, px.f)); // nose
    g.push(`<ellipse cx="2.6" cy="0" rx="2.2" ry="2.6" fill="${k.skin}" stroke="${INK}" stroke-width="${f(px.f)}"/>`); // ear
    g.push(S([[-10,-4],[-11.6,-8.4],[-8.4,-12.2],[-5.8,-15.2],[-2.4,-14.2],[1.6,-15.2],[5,-13.6],[10.2,-11.4],[10.2,-4.4],[6.6,-2.2],[2.2,-3],[-4,-2.6],[-8,-2.8]], k.hair, px.o));
    g.push(SO([[-6.4,-11.6],[-4,-13],[-1.6,-11.8]], px.f, k.hairHi));
    g.push(`<ellipse cx="-4.4" cy="-1.2" rx="3.3" ry="4.3" fill="#FFFFFF" stroke="${INK}" stroke-width="${f(px.f)}"/>`);
    g.push(`<path d="M-7.4,-3.6 Q-4.4,-5.2 -1.3,-3.6" fill="none" stroke="${INK}" stroke-width="${f(px.f*1.3)}" stroke-linecap="round"/>`);
    g.push(`<circle cx="-3.6" cy="0.2" r="1.8" fill="${INK}"/><circle cx="-4.4" cy="-2" r="0.6" fill="#FFFFFF"/><circle cx="-2.8" cy="1.9" r="0.3" fill="#FFFFFF" opacity="0.9"/>`);
    g.push(SO([[-7.9,-7.8],[-4.4,-9.4],[-1,-8.4]], px.f*1.4)); // brow
    g.push(`<path d="M-6.2,7 Q-3.4,7.6 -1,7.2" fill="none" stroke="${INK}" stroke-width="${f(px.f*1.3)}" stroke-linecap="round"/>`);
    g.push(S([[-5.4,-11],[-9.6,-5.4],[-8.6,-2.4]].map(p=>p), 'none', px.d, `opacity="0"`));
  } else {
    // front + 3/4 share layout; 34 shifts features left and shrinks the far eye
    const t = view === '34' ? 1 : 0;
    g.push(`<ellipse cx="0" cy="0" rx="11.3" ry="11" fill="${k.skin}" stroke="${INK}" stroke-width="${f(px.o)}"/>`);
    g.push(`<path d="M-11.6,-1 Q-13.8,-1.8 -13.4,0.8 Q-13,3.2 -11.2,2.4 Z" fill="${k.skin}" stroke="${INK}" stroke-width="${f(px.f)}"/>`);
    g.push(`<path d="M11.6,-1 Q13.8,-1.8 13.4,0.8 Q13,3.2 11.2,2.4 Z" fill="${k.skin}" stroke="${INK}" stroke-width="${f(px.f)}"/>`);
    g.push(`<ellipse cx="${t ? -7.8 : -7.4}" cy="4" rx="2" ry="1.3" fill="${k.cheek}" opacity="0.3"/>`);
    g.push(`<ellipse cx="7.4" cy="4" rx="2" ry="1.3" fill="${k.cheek}" opacity="0.3"/>`);
    // eyes: near big + catchlights; far smaller on 34
    const eL = { x: t ? -5.8 : -4.8, y: -1.2, rx: t ? 3.3 : 3.5, ry: t ? 4.3 : 4.5 };
    const eR = { x: t ? 3.6 : 4.8, y: -1.2, rx: t ? 2.6 : 3.5, ry: t ? 3.5 : 4.5 };
    if (mouth === 'laugh') { // EYES SHUT: closed happy curves only (no whites/pupils)
      g.push(`<path d="M${f(eL.x - eL.rx - 0.2)},${f(eL.y + 0.6)} Q${f(eL.x)},${f(eL.y + 3.4)} ${f(eL.x + eL.rx + 0.2)},${f(eL.y + 0.6)}" fill="none" stroke="${INK}" stroke-width="${f(px.f * 1.4)}" stroke-linecap="round"/>`);
      g.push(`<path d="M${f(eR.x - eR.rx - 0.2)},${f(eR.y + 0.6)} Q${f(eR.x)},${f(eR.y + 3.4)} ${f(eR.x + eR.rx + 0.2)},${f(eR.y + 0.6)}" fill="none" stroke="${INK}" stroke-width="${f(px.f * 1.4)}" stroke-linecap="round"/>`);
    } else for (const [e, near] of [[eL, 1], [eR, 0]]) {
      g.push(`<ellipse cx="${f(e.x)}" cy="${f(e.y)}" rx="${f(e.rx)}" ry="${f(e.ry)}" fill="#FFFFFF" stroke="${INK}" stroke-width="${f(px.f)}"/>`);
      g.push(`<path d="M${f(e.x - e.rx - 0.2)},${f(e.y - e.ry + 0.4)} Q${f(e.x)},${f(e.y - e.ry - 0.9)} ${f(e.x + e.rx + 0.2)},${f(e.y - e.ry + 0.5)}" fill="none" stroke="${INK}" stroke-width="${f(px.f * 1.35)}" stroke-linecap="round"/>`);
      g.push(`<circle cx="${f(e.x - 0.7)}" cy="${f(e.y + 1)}" r="${f(near ? 1.85 : 1.4)}" fill="${INK}"/>`);
      g.push(`<circle cx="${f(e.x - 1.5)}" cy="${f(e.y - 2.2)}" r="${f(near ? 0.62 : 0.5)}" fill="#FFFFFF"/>`);
      g.push(`<circle cx="${f(e.x + 1.1)}" cy="${f(e.y + 2)}" r="${f((near ? 0.62 : 0.5) * 0.5)}" fill="#FFFFFF" opacity="0.9"/>`);
      g.push(`<path d="M${f(e.x - e.rx - 0.6)},${f(e.y - e.ry - 1.6)} Q${f(e.x)},${f(e.y - e.ry - 3.2)} ${f(e.x + e.rx + 0.4)},${f(e.y - e.ry - 1.7)}" fill="none" stroke="${INK}" stroke-width="${f(px.f * 1.8)}" stroke-linecap="round"/>`);
    }
    g.push(SO([[-1.4, 3],[0, 2.6]].map(p=>p), px.f));
    // mouths
    if (mouth === 'smile') g.push(`<path d="M-4.6,7.4 Q0,10.2 4.6,7.4" fill="none" stroke="${INK}" stroke-width="${f(px.f * 1.3)}" stroke-linecap="round"/>`);
    else if (mouth === 'grin') { g.push(`<path d="M-5.4,6.6 Q0,10.6 5.4,6.6 Q3.4,12.6 0,12.6 Q-3.4,12.6 -5.4,6.6 Z" fill="#FFFFFF" stroke="${INK}" stroke-width="${f(px.f*1.2)}" stroke-linejoin="round"/>`); g.push(`<path d="M-3.6,8.4 Q0,7 3.6,8.4" fill="none" stroke="${INK}" stroke-width="${f(px.f)}" stroke-linecap="round"/>`); g.push(`<path d="M-3.4,10.6 Q0,12.4 3.4,10.6 L3,11.8 Q0,13.2 -3,11.8 Z" fill="${PAL.tongue}"/>`); }
    else if (mouth === 'laugh') { g.push(`<path d="M-5.6,6.4 Q0,11.4 5.6,6.4 Q3.6,13.4 0,13.4 Q-3.6,13.4 -5.6,6.4 Z" fill="#FFFFFF" stroke="${INK}" stroke-width="${f(px.f*1.2)}" stroke-linejoin="round"/>`); g.push(`<path d="M-3.6,9.4 Q0,8 3.6,9.4" fill="none" stroke="${INK}" stroke-width="${f(px.f)}" stroke-linecap="round"/>`); g.push(`<path d="M-3.4,10.6 Q0,12.6 3.4,10.6 L3,12 Q0,13.4 -3,12 Z" fill="${PAL.tongue}"/>`); }
    else if (mouth === 'effort') { g.push(`<path d="M-4.6,7 Q0,5.6 4.6,7 L4.2,9.4 Q0,10.6 -4.2,9.4 Z" fill="#FFFFFF" stroke="${INK}" stroke-width="${f(px.f*1.2)}" stroke-linejoin="round"/>`); g.push(`<path d="M-3.2,8.2 L-2,9 M-0.8,8 L0.4,8.8 M1.2,8 L2.4,8.8" stroke="${INK}" stroke-width="${f(px.f)}" stroke-linecap="round"/>`); }
    else if (mouth === 'sad') g.push(`<path d="M-3.8,8.4 Q0,7.2 3.8,8.4" fill="none" stroke="${INK}" stroke-width="${f(px.f * 1.3)}" stroke-linecap="round"/>`);
    // hair per kid + brows AFTER hair so they stay visible
    if (k.hairStyle === 'curls') g.push(S([[-11.9,-3.4],[-13.6,-7.4],[-10.4,-10.2],[-8.6,-12.6],[-5.4,-11.2],[-2.6,-13.4],[0.4,-11.2],[3.4,-13.2],[6.2,-10.8],[9.6,-12.2],[11,-9],[13.4,-7],[12.2,-3.4],[12.9,-1],[11.2,0.2],[7.6,-2],[3.4,-1.4],[-1.4,-0.8],[-5.8,-1.2],[-9.8,-1.4],[-11.9,-3.4]], k.hair, px.o));
    else if (k.hairStyle === 'puff') g.push(S([[-13.4,-2.6],[-15,-7],[-10,-10],[-7.4,-12.6],[-4,-11.2],[-0.6,-13.4],[2.8,-11.4],[6.8,-12.6],[8.4,-9.6],[11.8,-8.2],[12,-4.4],[12.6,-1],[10.8,0.2],[6.8,-2],[2.4,-1.4],[-2.4,-0.8],[-6.8,-1.4],[-11,-1.4],[-13.4,-2.6]], k.hair, px.o));
    else if (k.hairStyle === 'fringe') { g.push(S([[-11.4,-2.4],[-12.4,-7.8],[-7,-10.2],[-2.4,-12.2],[2.6,-10.4],[9.4,-8],[11.2,-2.6],[11.4,1],[6.2,-1.8],[0,-1.8],[-6.4,-1.8],[-11.4,1.2]], k.hair, px.o)); g.push(SO([[-11.4,1.2],[-12.6,6],[-10.8,8.8]], px.f*2.2, k.hair)); }
    else if (k.hairStyle === 'cap') { g.push(S([[-11.6,-2.4],[-12,-8.8],[-6,-11.2],[-0.4,-13.2],[5.4,-10.4],[10.8,-7.8],[11.2,-2.6],[6,-6],[-0.6,-5.4],[-7,-5.2],[-11.6,-2.4]], k.hair, px.o)); g.push(S([[10.6,-5.8],[17.6,-4.2],[17.2,-0.8],[12.6,0.4],[9.4,-1.6]], PAL.capShade, px.o)); g.push(SO([[-8.4,-8.2],[-5.4,-9.4],[2.4,-8]], px.f, k.hairHi)); }
    if (k.hairStyle !== 'cap') { // brows over the hair fringe edge
      g.push(SO([[-8.8,-6.2],[-5.2,-7.6],[-1.8,-6.6]], px.f * 1.7));
      g.push(SO([[1.6,-6.9],[5,-7.7],[8.6,-6.4]], px.f * 1.7));
    } else { g.push(SO([[-8.4,-6.8],[-5,-8.2],[-1.6,-7.2]], px.f * 1.7)); g.push(SO([[1.6,-7.4],[5,-8.2],[8.4,-6.9]], px.f * 1.7)); }
    g.push('</g>');
    return g.join('\n');
  }
  g.push('</g>');
  return g.join('\n');
}

// ---------- FIGURE assembly ----------
const pxs = h => ({ o: 2.5 * 100 / h, f: 2.0 * 100 / h, d: 1.5 * 100 / h });
export function figure({ view = 'front', pose = 'stand', kid = 'nono', h = 300, x = 0, y = 0 }) {
  const k = typeof kid === 'string' ? KIDS[kid] : kid;
  const s = h / 100, px = pxs(h);
  const o = [`<g transform="translate(${f(x)} ${f(y)}) scale(${f(s)})"><g filter="url(#wob)">`];
  const stripes = (typeof kid === 'string' ? kid : 'nono') === 'nono';
  // joint tables per pose/view (100u space)
  let J;
  if (pose === 'dribble') J = { hipL: [-2.4,-48], kneeL: [-13.4,-37.6], ankL: [-21.6,-11.4], footAL: 25, hipR: [3.6,-48], kneeR: [12.6,-38.6], ankR: [17.7,-11.4], footAR: -25, shL: [-9.2,-71], elL: [-14,-62.4], wrL: [-14.6,-52.4], handAL: 130, shR: [10.8,-71.2], elR: [17,-63.4], wrR: [18.6,-52.6], handAR: -40, headC: [0,-88.4], tilt: 4, mouth: 'grin' };
  else if (pose === 'trap') J = { hipL: [-2.6,-48], kneeL: [-16.4,-45.4], ankL: [-14.9,-27.4], footAL: -108, hipR: [7.2,-48], kneeR: [6,-27], ankR: [4.8,-8], footAR: 0, shL: [-11.4,-71.4], elL: [-18.8,-62.4], wrL: [-20.4,-52.4], handAL: 120, shR: [11.4,-71.4], elR: [20,-79], wrR: [22.2,-86.4], handAR: -60, headC: [0,-88.6], tilt: -3, mouth: 'smile' };
  else if (pose === 'keeper') J = { hipL: [-3,-48], kneeL: [-15,-36.5], ankL: [-16.6,-11.4], footAL: -90, hipR: [3,-48], kneeR: [15,-36.5], ankR: [16.6,-11.4], footAR: 90, shL: [-13.5,-71.5], elL: [-22.6,-64.8], wrL: [-27,-56.4], handAL: 60, shR: [13.5,-71.5], elR: [22.6,-64.8], wrR: [27,-56.4], handAR: -60, headC: [0,-88.4], tilt: 0, mouth: 'grin' };
  else if (pose === 'braced') J = { hipL: [-3,-48], kneeL: [-14,-36.5], ankL: [-17.2,-10.4], footAL: -90, hipR: [3,-48], kneeR: [14,-36.5], ankR: [17.2,-10.4], footAR: 90, shL: [-12.5,-71.5], elL: [-17.8,-63.4], wrL: [-18.1,-50.4], handAL: 105, shR: [12.5,-71.5], elR: [17.8,-63.4], wrR: [18.1,-50.4], handAR: -105, headC: [0,-88.4], tilt: 0, mouth: 'smile' };
  else J = { hipL: [-6.4,-48], kneeL: [-7.4,-27.5], ankL: [-5.7,-8.4], footAL: 0, hipR: [6.4,-48], kneeR: [7.4,-27.5], ankR: [5.7,-8.4], footAR: 0, shL: [-12.5,-71.5], elL: [-16.8,-56.5], wrL: [-17.2,-51], handAL: 95, shR: [12.5,-71.5], elR: [16.8,-56.5], wrR: [17.2,-51], handAR: -95, headC: [0,-88.4], tilt: 0, mouth: 'smile' };
  const pt = n => J[n];
  const A = n => (J[n] || 0);
  // z-order
  if (view === '34') { o.push(arm({ sh: pt('shL'), el: pt('elL'), wr: pt('wrL'), handA: A('handAL'), s, px, k, hand: 'open' })); }
  o.push(leg({ hip: pt('hipL'), knee: pt('kneeL'), ank: pt('ankL'), footA: A('footAL'), s, px, stripes, foot: view === 'side' ? 'side' : (view === 'back' ? 'back' : 'front'), k }));
  o.push(leg({ hip: pt('hipR'), knee: pt('kneeR'), ank: pt('ankR'), footA: A('footAR'), s, px, stripes, foot: view === 'side' ? 'side' : (view === 'back' ? 'back' : 'front'), k }));
  o.push(shorts(view, s, px, k));
  o.push(torso(view, s, px, k));
  if (view === 'front' || view === 'back') {
    o.push(arm({ sh: pt('shL'), el: pt('elL'), wr: pt('wrL'), handA: A('handAL'), s, px, k, hand: 'open' }));
    o.push(arm({ sh: pt('shR'), el: pt('elR'), wr: pt('wrR'), handA: A('handAR'), s, px, k, hand: 'open' }));
  } else if (view === '34') {
    o.push(arm({ sh: pt('shR'), el: pt('elR'), wr: pt('wrR'), handA: A('handAR'), s, px, k, hand: 'open' }));
  } else if (view === 'side') {
    o.push(arm({ sh: pt('shR'), el: pt('elR'), wr: pt('wrR'), handA: A('handAR'), s, px, k, hand: 'open' }));
  }
  o.push(S([[-3.4,-77.4],[3.4,-77.4],[3.1,-72.6],[-3.1,-72.6]], k.skin, px.o));
  const hc = view === 'side' ? [1.5, J.headC[1]] : J.headC;
  o.push(head(hc, view, { mouth: J.mouth, s, px, k, tilt: J.tilt }));
  o.push('</g></g>');
  return o.join('\n');
}
export { f };
