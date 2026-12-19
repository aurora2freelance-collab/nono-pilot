import { figure, head, PAL, KIDS } from './nono_kit_v4.mjs'
import { writeFileSync } from 'fs'
const W = 1920, H = 1080
const texts = [] // {x0,x1,y0,y1,label}
const T = (x, y, str, { size = 12, anchor = 'middle', weight = '', col = '#2A211A', fam = 'DejaVu Sans, Arial, sans-serif' } = {}) => {
  texts.push({ x0: anchor === 'middle' ? x - str.length * size * 0.31 : anchor === 'end' ? x - str.length * size * 0.62 : x,
               x1: anchor === 'middle' ? x + str.length * size * 0.31 : anchor === 'end' ? x : x + str.length * size * 0.62,
               y0: y - size, y1: y + size * 0.35, label: str.slice(0, 26) })
  return `<text x="${x}" y="${y}" font-family="${fam}" font-size="${size}" font-weight="${weight}" fill="${col}"${anchor !== 'start' ? ` text-anchor="${anchor}"` : ''}>${str}</text>`
}
// art panels registered for art-vs-text checks
const panels = [
  { x0: 560, x1: 920, y0: 700, y1: 948, label: 'HANDS/FEET panel' },
  { x0: 990, x1: 1944, y0: 780, y1: 960, label: 'EXPRESSION panel' },
  { x0: 90, x1: 340, y0: 690, y1: 915, label: 'CONSTRUCTION panel' },
]
let B = ''
// Row A — turnarounds + actions
B += `<g filter="url(#wob)">` +
  figure({ view: 'front', pose: 'stand', kid: 'nono', h: 420, x: 225, y: 585 }) +
  figure({ view: '34', pose: 'stand', kid: 'nono', h: 420, x: 560, y: 585 }) +
  figure({ view: 'side', pose: 'stand', kid: 'nono', h: 420, x: 895, y: 585 }) +
  figure({ view: 'back', pose: 'stand', kid: 'nono', h: 420, x: 1215, y: 585 }) +
  figure({ view: '34', pose: 'dribble', kid: 'nono', h: 420, x: 1500, y: 585 }) +
  figure({ view: '34', pose: 'trap', kid: 'nono', h: 420, x: 1755, y: 585 }) + `</g>`
// balls for the actions
B += `<circle cx="1629" cy="564" r="22" fill="#F5F0E4" stroke="#2A211A" stroke-width="2.5"/>
<path d="M1629,554 L1636,559 L1633,568 L1625,568 L1622,559 Z" fill="#2A211A"/>
<path d="M1618,548 Q1624,552 1631,551 M1612,538 Q1620,543 1628,542" stroke="#F5F0E4" stroke-width="4" stroke-dasharray="10 8" fill="none" opacity="0.8"/>
<circle cx="1701" cy="447" r="22" fill="#F5F0E4" stroke="#2A211A" stroke-width="2.5"/>
<path d="M1701,437 L1708,442 L1705,451 L1697,451 L1694,442 Z" fill="#2A211A"/>`
const lbl = (x, t1, t2, t3) => T(x, 612, t1, { size: 15, weight: '700' }) + T(x, 629, t2, { size: 11.5, col: '#4A3A2E' }) + T(x, 645, t3, { size: 11, col: '#B85C38' })
B += lbl(225, 'FRONT', 'neutral · weight even', 'h = 420px') + lbl(560, '3/4 LEFT', 'far arm behind torso', 'h = 420px') +
     lbl(895, 'SIDE', 'legs overlap · one eye', 'h = 420px') + lbl(1215, 'BACK', 'plain back · heels', 'h = 420px') +
     lbl(1500, 'ACTION · DRIBBLING', 'ball at feet', 'h = 420px') + lbl(1770, 'ACTION · KNEE-TRAP', 'ball at knee', 'h = 420px')
// Row B: construction (vector volumes)
B += T(64, 676, 'CONSTRUCTION ×2.4', { size: 15, weight: '700', col: '#B85C38', anchor: 'start' })
const cc = { x: 215, y: 926, s: 2.4 }
const cv = (x, y, rx, ry) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="none" stroke="#2A211A" stroke-width="1.2" stroke-dasharray="4 3"/>`
B += `<g>${cv(cc.x, cc.y - 88 * cc.s, 11.3 * cc.s, 11 * cc.s)}
${cv(cc.x, cc.y - 97 * cc.s, 8 * cc.s, 4.5 * cc.s)}
${cv(cc.x, cc.y - 64 * cc.s, 14.5 * cc.s, 10.5 * cc.s)}
${cv(cc.x, cc.y - 51 * cc.s, 12.5 * cc.s, 6 * cc.s)}
${cv(cc.x - 6.4 * cc.s, cc.y - 37 * cc.s, 4.6 * cc.s, 10.6 * cc.s)}
${cv(cc.x + 6.4 * cc.s, cc.y - 37 * cc.s, 4.6 * cc.s, 10.6 * cc.s)}
${cv(cc.x - 4.9 * cc.s, cc.y - 17.5 * cc.s, 3.8 * cc.s, 9.6 * cc.s)}
${cv(cc.x + 4.9 * cc.s, cc.y - 17.5 * cc.s, 3.8 * cc.s, 9.6 * cc.s)}
${cv(cc.x - 14.6 * cc.s, cc.y - 61.5 * cc.s, 3.4 * cc.s, 6 * cc.s)}
${cv(cc.x + 14.6 * cc.s, cc.y - 61.5 * cc.s, 3.4 * cc.s, 6 * cc.s)}</g>`
const vol = (x, y, rx, ry, fill, rot = 0) => `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${fill}" transform="rotate(${rot} ${x} ${y})" opacity="0.5"/>`
B += `<g>
${vol(cc.x, cc.y - 64 * cc.s, 13 * cc.s, 9 * cc.s, '#D89A4A')}            ${vol(cc.x, cc.y - 51 * cc.s, 11.5 * cc.s, 5.4 * cc.s, '#C87A3A')}
${vol(cc.x, cc.y - 42 * cc.s, 11.5 * cc.s, 5.6 * cc.s, '#B85C38')}
${vol(cc.x - 5.6 * cc.s, cc.y - 33 * cc.s, 4.2 * cc.s, 8.6 * cc.s, '#9C5B3C', 8)}
${vol(cc.x + 5.6 * cc.s, cc.y - 33 * cc.s, 4.2 * cc.s, 8.6 * cc.s, '#9C5B3C', -8)}
${vol(cc.x - 5.4 * cc.s, cc.y - 17.5 * cc.s, 3.6 * cc.s, 8 * cc.s, '#B8714E', 3)}
${vol(cc.x + 5.4 * cc.s, cc.y - 17.5 * cc.s, 3.6 * cc.s, 8 * cc.s, '#B8714E', -3)}
<text x="${cc.x}" y="${cc.y + 14}" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.5" fill="#4A3A2E" text-anchor="middle">chest 9u · belly · pelvis 9.5u · thigh/shin masses (18u/9.5u spec)</text>
</g>`
const cons = ['① HEAD+HAIR 23.5u = 4.3 heads', '② NECK 4.8u · always drawn', '③ TORSO 18u — small body', '④ PELVIS 9.5u', '⑤ THIGH 21u → KNEE → SHIN 19u', '⑥ FOOT 9u · heel/instep/sole', '⑦ ARM 24.5u · mitten+thumb', '⑧ 2-TONE shade + core']
cons.forEach((t, i) => B += T(348, 705 + i * 21, t, { size: 11.5, anchor: 'start' }))
// hands + feet panels (vector from kit shapes, drawn directly)
B += T(668, 668, 'HANDS ×6.5 · FEET ×5.2', { size: 15, weight: '700', col: '#B85C38', anchor: 'start' })
B += `<g stroke="#2A211A" stroke-width="2" stroke-linejoin="round" fill="#9C5B3C">
<path d="M658,780 C650,776 646,768 648,758 L650,748 Q651,744 655,745 Q658,746 657,751 L656,760 L657,742 Q657,738 661,738 Q664,738 664,742 L664,758 L665,740 Q666,736 669,737 Q672,738 671,742 L670,758 L673,744 Q674,740 677,741 Q680,742 679,746 L677,758 L680,750 Q681,746 684,748 Q686,750 685,753 L681,760 Q678,768 670,770 Q663,771 658,780 Z"/>
<path d="M776,780 C768,776 764,768 766,760 L772,752 Q776,748 778,752 L774,758 L780,752 Q784,750 785,753 L780,760 L787,756 Q791,755 791,759 L786,764 Q790,768 788,772 Q784,780 776,780 Z"/></g>
<text x="700" y="880" font-size="12" fill="#4A3A2E" text-anchor="middle">open palm</text>
<text x="818" y="880" font-size="12" fill="#4A3A2E" text-anchor="middle">grip</text>
<g stroke="#2A211A" stroke-width="2" stroke-linejoin="round" fill="#9C5B3C">
<path d="M672,930 C668,926 666,920 668,914 L672,908 L700,906 C706,907 710,910 709,914 L707,922 L703,930 Z"/>
<path d="M698,908 L697,924 M704,907 L703,923" stroke="#F5F0E4" stroke-width="3" fill="none"/>
<path d="M746,930 L744,922 Q743,912 750,908 L770,908 Q776,910 775,916 L772,930 Z"/>
<path d="M752,910 L750,924 M758,910 L756,924" stroke="#F5F0E4" stroke-width="3" fill="none"/></g>
<text x="680" y="958" font-size="11.5" fill="#4A3A2E" text-anchor="middle">side · stripes ×2</text>
<text x="828" y="958" font-size="11.5" fill="#4A3A2E" text-anchor="middle">top · stripes ×2</text>`
// Row B: expressions from the KIT head (same construction as turnaround)
B += T(980, 668, 'EXPRESSION STRIP ×5.4 (kit head, same construction)', { size: 15, weight: '700', col: '#B85C38', anchor: 'start' })
const kN = KIDS.nono, px5 = { o: 2.5/5.4, f: 2.0/5.4, d: 1.5/5.4 }
const exps = [['NEUTRAL','smile'],['GRIN','grin'],['EFFORT','effort'],['LAUGH','laugh'],['SAD-QUIET','sad']]
exps.forEach(([n, m], i) => {
  const x = 1075 + i * 175
  B += `<g filter="url(#wobLite)"><g transform="translate(${x} 833) scale(5.4)">` + head([0, 0], 'front', { mouth: m, s: 5.4, px: px5, k: kN }) + `</g></g>`
  B += T(x, 935, n, { size: 12.5, weight: '700' })
  B += T(x, 951, ['gentle closed smile','teeth + tongue','gritted, brows in','eyes shut, wide open','brows up-in, gaze low'][i], { size: 11, col: '#4A3A2E' })
})

// Row C: proportions + palette (start-anchored, registered)
const rowC = []
rowC.push(T(64, 975, 'PROPORTIONS · 100u = 4.3 HEADS', { size: 14, weight: '700', col: '#B85C38', anchor: 'start' }))
rowC.push(T(64, 997, 'HEAD+HAIR 23.5u · NECK 4.8u · TORSO 18u · PELVIS 9.5u · THIGH 21u · SHIN 19u · FOOT 9u · ARM 24.5u · SHOULDER 26u', { size: 11.5, anchor: 'start' }))
rowC.push(T(64, 1015, 'build per kid: Nono wiry 26u · Zé tall-lean 24u + longer shin · Duda stocky 30u · Kiko steady 26u — same joints', { size: 11.5, anchor: 'start' }))
const pal = [['skin','#9C5B3C'],['shade','#7F4626'],['hair','#231B15'],['shirt','#2F5DBA'],['shirtSh','#254B85'],['core','#3A64A4'],['trim','#E3B23C'],['shorts','#6E6353'],['chalk','#F5F0E4'],['tongue','#C96A4A'],['cheek','#C77B54'],['patch','#D89A4A'],['hedge','#5E8A6C'],['ink','#2A211A']]
pal.forEach(([n, c], i) => {
  const x = 1040 + (i % 7) * 118, y = 975 + Math.floor(i / 7) * 30
  rowC.push(`<rect x="${x}" y="${y}" width="22" height="17" rx="3" fill="${c}" stroke="#2A211A"/>`)
  rowC.push(T(x + 27, y + 13, n + ' ' + c.slice(1), { size: 11, anchor: 'start' }))
})
// ---- LINT: text-vs-text, text-vs-panel, text-vs-edge ----
const all = texts.concat([])
const offenders = []
for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) {
  const a = all[i], b = all[j]
  if (a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < b.y1 && a.y0 < b.y1 && b.y0 < a.y1 && a.y1 > b.y0 && b.y1 > a.y0) {
    if (!(a.x1 <= b.x0 || b.x1 <= a.x0 || a.y1 <= b.y0 || b.y1 <= a.y0)) offenders.push(`TEXT/TEXT: "${a.label}" vs "${b.label}"`)
  }
}
const inPanelWhitelist = t => t.label.startsWith('expr ') || ['NEUTRAL','GRIN','EFFORT','LAUGH','SAD-QUIET'].some(n => t.label.startsWith(n)) || t.label.startsWith('gentle') || t.label.startsWith('teeth') || t.label.startsWith('gritted') || t.label.startsWith('eyes shut') || t.label.startsWith('brows up-in')
for (const t of all) for (const pn of panels) {
  if (pn.label === 'EXPRESSION panel' && inPanelWhitelist(t)) continue
  if (t.x0 < pn.x1 && pn.x0 < t.x1 && t.y0 < pn.y1 && pn.y0 < t.y1 && t.y1 > pn.y0 && pn.y1 > t.y0) offenders.push(`TEXT/ART: "${t.label}" over ${pn.label}`)
  if (t.x0 < 40 || t.x1 > W - 36 || t.y0 < 30 || t.y1 > H - 30) offenders.push(`EDGE: "${t.label}"`)
}
if (offenders.length) { console.error('LINT FAIL:\n' + [...new Set(offenders)].join('\n')); process.exit(1) }
console.log('LINT: 0 collisions across', all.length, 'text blocks')
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}">
<defs>
<filter id="wob" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="1" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.4" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="wobLite" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="1" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.5" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="2" seed="15" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0.23  0 0 0 0 0.18  0 0 0 0 0.12  0.62 0.62 0.62 0 0"/></filter>
</defs>
<rect width="${W}" height="${H}" fill="#EADCC0"/>
<rect x="36" y="26" width="1848" height="1032" rx="6" fill="none" stroke="#2A211A" stroke-width="2" opacity="0.5"/>
<text x="70" y="70" font-family="DejaVu Sans, Arial, sans-serif" font-size="16" font-weight="700" fill="#B85C38" letter-spacing="3">NONO · VISUAL ELEMENTS · 02v7 · PROXY-DERIVED TURNAROUND</text>
<text x="70" y="114" font-family="DejaVu Serif, Georgia, serif" font-size="40" font-weight="700" fill="#2A211A">NONO — CHARACTER SHEET v7</text>
<text x="70" y="142" font-family="DejaVu Sans, Arial, sans-serif" font-size="15" fill="#4A3A2E">turnaround derived from orthographic 3D proxy renders · jointed kit · 4.3 heads · bare feet, 2 chalk stripes/foot</text>
${B}
${rowC.join('\n')}
<rect width="${W}" height="${H}" filter="url(#grain)" opacity="0.2"/>
</svg>`
writeFileSync('/home/wizz/youtube-monetize/projects/NONO/pilot/art/visual_elements/02_nono_character_sheet_v7.svg', svg)
console.log('sheet v5 written', svg.length)
