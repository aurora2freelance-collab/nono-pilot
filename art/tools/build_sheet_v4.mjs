import { figure, PAL } from './nono_kit_v4.mjs'
import { readFileSync, writeFileSync } from 'fs'
const v3 = readFileSync('/home/wizz/youtube-monetize/projects/NONO/pilot/art/visual_elements/02_nono_character_sheet_v3.svg', 'utf8')
// carry over expression + hand/foot defs from v3 (judged keepers)
const grab = id => { const m = v3.match(new RegExp(`  <g id="${id}">[\\s\\S]*?\\n  </g>`)); return m ? m[0] : '' }
const exprs = ['eNeutral','eGrin','eEffort','eLaugh','eSad'].map(grab).join('\n')
const parts = ['handOpen','handGrip','footSide','footTop'].map(grab).join('\n')
// construction figure: kit output with translucent volume fills + dashed ink
let cons = figure({ view: 'front', pose: 'stand', kid: 'nono', h: 250, x: 0, y: 0 })
cons = cons.replace(/fill="(#[0-9A-Fa-f]{6})"/g, (m, c) => {
  const map = { '#9C5B3C': '#D89A4A', '#B8714E': '#B8714E', '#6E6353': '#C87A3A', '#2F5DBA': '#D89A4A', '#231B15': '#EADCC0', '#FFFFFF': '#EADCC0', '#C77B54': '#EADCC0', '#44699B': '#D89A4A' }
  return `fill="${map[c] || c}"`
})
cons = cons.replace(/opacity="[\d.]+"/g, '')
cons = cons.replace(/stroke-width="([\d.]+)"/g, 'stroke-width="1" stroke-dasharray="3 2.4"')
cons = cons.replace('<g transform="translate(0 0) scale(2.5)">', '<g transform="translate(175,914) scale(2.4)" opacity="0.9">')

const F = (v, p, x, y, h, label, note) =>
  figure({ view: v, pose: p, kid: 'nono', h, x, y }) +
  `<text x="${x}" y="${y + 26}" font-family="DejaVu Sans, Arial, sans-serif" font-size="15" font-weight="700" fill="#2A211A" text-anchor="middle">${label}</text>` +
  `<text x="${x}" y="${y + 43}" font-family="DejaVu Sans, Arial, sans-serif" font-size="11.5" fill="#4A3A2E" text-anchor="middle">${note}</text>` +
  `<text x="${x}" y="${y + 58}" font-family="DejaVu Sans, Arial, sans-serif" font-size="11" fill="#B85C38" text-anchor="middle">h = ${h}px</text>`

const body = `
<rect width="1920" height="1080" fill="#EADCC0"/>
<rect x="36" y="26" width="1848" height="1032" rx="6" fill="none" stroke="#2A211A" stroke-width="2" opacity="0.5"/>
<text x="70" y="70" font-family="DejaVu Sans, Arial, sans-serif" font-size="16" font-weight="700" fill="#B85C38" letter-spacing="3">NONO · VISUAL ELEMENTS · 02v4 · JOINT-KIT CONSTRUCTION + 3D PROXY</text>
<text x="70" y="114" font-family="DejaVu Serif, Georgia, serif" font-size="40" font-weight="700" fill="#2A211A">NONO — CHARACTER SHEET v4</text>
<text x="70" y="142" font-family="DejaVu Sans, Arial, sans-serif" font-size="15.5" fill="#4A3A2E">4.3 heads · jointed construction (hip→knee→ankle, shoulder→elbow→wrist) · big highlighted eyes · thick brows · bare feet, 2 chalk stripes/foot · ink 2.5/2/1.5</text>
<g filter="url(#wob)">
${F('front','stand',225,585,420,'FRONT','neutral · weight even')}
${F('34','stand',560,585,420,'3/4 LEFT','gaze toward play · far arm behind torso')}
${F('side','stand',895,585,420,'SIDE','profile · one eye · arm silhouette')}
${F('back','stand',1215,585,420,'BACK','curl mass + nape · heel of feet')}
</g>
<g filter="url(#wob)">
${F('34','dribble',1520,585,420,'ACTION · DRIBBLING','off-balance run · toe-off · ball at feet')}
${F('34','trap',1770,585,420,'ACTION · KNEE-TRAP','thigh trap · arms balance')}
</g>
<text x="64" y="668" font-family="DejaVu Sans, Arial, sans-serif" font-size="15" font-weight="700" fill="#B85C38" letter-spacing="2">CONSTRUCTION ×2.4</text>
${cons}
<g font-family="DejaVu Sans, Arial, sans-serif" font-size="12.5" fill="#2A211A">
  <text x="330" y="705">① HEAD+HAIR 23.5u = 4.3 heads</text>
  <text x="330" y="727">② NECK 4.8u · always drawn</text>
  <text x="330" y="749">③ TORSO 18u — small body, big head</text>
  <text x="330" y="771">④ PELVIS 9.5u</text>
  <text x="330" y="793">⑤ THIGH 21u → KNEE → SHIN 19u</text>
  <text x="330" y="815">⑥ FOOT 9u · heel/instep/sole · 2 chalk stripes</text>
  <text x="330" y="837">⑦ ARM 24.5u · shoulder→elbow→wrist · mitten+thumb</text>
  <text x="330" y="859">⑧ 2-TONE: side shade + body-core · ochre rim</text>
</g>
<text x="666" y="668" font-family="DejaVu Sans, Arial, sans-serif" font-size="15" font-weight="700" fill="#B85C38" letter-spacing="2">HANDS ×6.5 · FEET ×5.2</text>
<g filter="url(#wob)">
  <use href="#handOpen" transform="translate(700,790) scale(6.5)"/>
  <use href="#handGrip" transform="translate(818,790) scale(6.5)"/>
  <use href="#footSide" transform="translate(696,912) scale(5.2)"/>
  <use href="#footTop" transform="translate(816,912) scale(5.2)"/>
</g>
<g font-family="DejaVu Sans, Arial, sans-serif" font-size="12" fill="#4A3A2E" text-anchor="middle">
  <text x="700" y="872">open palm</text><text x="818" y="872">grip</text>
  <text x="666" y="976">side view</text><text x="800" y="976">top view</text>
</g>
<text x="1000" y="668" font-family="DejaVu Sans, Arial, sans-serif" font-size="15" font-weight="700" fill="#B85C38" letter-spacing="2">EXPRESSION STRIP ×5.4 (same head, real range)</text>
<g filter="url(#wobLite)">
  <use href="#eNeutral" transform="translate(1085,1322) scale(5.4)"/>
  <use href="#eGrin" transform="translate(1265,1322) scale(5.4)"/>
  <use href="#eEffort" transform="translate(1445,1322) scale(5.4)"/>
  <use href="#eLaugh" transform="translate(1625,1322) scale(5.4)"/>
  <use href="#eSad" transform="translate(1805,1322) scale(5.4)"/>
</g>
<g font-family="DejaVu Sans, Arial, sans-serif" font-size="12.5" font-weight="700" fill="#2A211A" text-anchor="middle">
  <text x="1085" y="925">NEUTRAL</text><text x="1265" y="925">GRIN</text><text x="1445" y="925">EFFORT</text><text x="1625" y="925">LAUGH</text><text x="1805" y="925">SAD-QUIET</text>
</g>
<g font-family="DejaVu Sans, Arial, sans-serif" font-size="11" fill="#4A3A2E" text-anchor="middle">
  <text x="1085" y="940">gentle closed smile</text><text x="1265" y="940">teeth + tongue</text><text x="1445" y="940">gritted, brows in</text><text x="1625" y="940">eyes shut, wide open</text><text x="1805" y="940">brows up-in, gaze low</text>
</g>
<g transform="translate(64,975)">
  <text x="0" y="0" font-family="DejaVu Sans, Arial, sans-serif" font-size="14" font-weight="700" fill="#B85C38" letter-spacing="2">PROPORTIONS · 100u = 4.3 HEADS</text>
  <g font-family="DejaVu Sans, Arial, sans-serif" font-size="12" fill="#2A211A">
    <text x="0" y="22">HEAD+HAIR 23.5u · NECK 4.8u · TORSO 18u · PELVIS 9.5u · THIGH 21u · SHIN 19u · FOOT 9u · ARM 24.5u · SHOULDER 26u</text>
    <text x="0" y="40">build per kid: Nono wiry 26u shoulders · Zé tall-lean 24u, longer shin · Duda stocky 30u · Kiko steady 26u — same joints, different mass</text>
  </g>
</g>
<g transform="translate(1050,975)">
  <text x="0" y="0" font-family="DejaVu Sans, Arial, sans-serif" font-size="14" font-weight="700" fill="#B85C38" letter-spacing="2">PALETTE</text>
  <g font-family="DejaVu Sans, Arial, sans-serif" font-size="11" fill="#2A211A">
    <rect x="0" y="10" width="22" height="17" rx="3" fill="#9C5B3C" stroke="#2A211A"/><text x="27" y="23">skin 9C5B3C</text>
    <rect x="102" y="10" width="22" height="17" rx="3" fill="#7F4626" stroke="#2A211A"/><text x="129" y="23">shade 7F4626</text>
    <rect x="218" y="10" width="22" height="17" rx="3" fill="#231B15" stroke="#2A211A"/><text x="245" y="23">hair 231B15</text>
    <rect x="322" y="10" width="22" height="17" rx="3" fill="#2F5DBA" stroke="#2A211A"/><text x="349" y="23">shirt 2F5DBA</text>
    <rect x="430" y="10" width="22" height="17" rx="3" fill="#254B85" stroke="#2A211A"/><text x="457" y="23">shade 254B85</text>
    <rect x="542" y="10" width="22" height="17" rx="3" fill="#3A64A4" stroke="#2A211A"/><text x="569" y="23">core 3A64A4</text>
    <rect x="654" y="10" width="22" height="17" rx="3" fill="#E3B23C" stroke="#2A211A"/><text x="681" y="23">trim E3B23C</text>
    <rect x="0" y="34" width="22" height="17" rx="3" fill="#6E6353" stroke="#2A211A"/><text x="27" y="47">shorts 6E6353</text>
    <rect x="102" y="34" width="22" height="17" rx="3" fill="#F5F0E4" stroke="#2A211A"/><text x="129" y="47">chalk F5F0E4</text>
    <rect x="218" y="34" width="22" height="17" rx="3" fill="#C96A4A" stroke="#2A211A"/><text x="245" y="47">tongue C96A4A</text>
    <rect x="322" y="34" width="22" height="17" rx="3" fill="#C77B54" stroke="#2A211A"/><text x="349" y="47">cheek C77B54</text>
    <rect x="430" y="34" width="22" height="17" rx="3" fill="#D89A4A" stroke="#2A211A"/><text x="457" y="47">patch D89A4A</text>
    <rect x="542" y="34" width="22" height="17" rx="3" fill="#5E8A6C" stroke="#2A211A"/><text x="569" y="47">hedge 5E8A6C</text>
  </g>
</g>`

const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">
<defs>
<filter id="wob" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="1" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.4" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="wobLite" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="1" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.5" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="2" seed="15" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0.23  0 0 0 0 0.18  0 0 0 0 0.12  0.62 0.62 0.62 0 0"/></filter>
${exprs}
${parts}
</defs>
${body}
<rect width="1920" height="1080" filter="url(#grain)" opacity="0.2"/>
</svg>`
writeFileSync('/home/wizz/youtube-monetize/projects/NONO/pilot/art/visual_elements/02_nono_character_sheet_v4.svg', svg)
console.log('sheet v4 written', svg.length)
