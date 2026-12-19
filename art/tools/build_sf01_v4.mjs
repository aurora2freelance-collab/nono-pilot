import { figure } from './nono_kit_v4.mjs'
import { readFileSync, writeFileSync } from 'fs'
const p = '/home/wizz/youtube-monetize/projects/NONO/pilot/art/styleframes/sf01_court_golden_v2.svg'
let s = readFileSync(p, 'utf8')
const iF = s.indexOf('<g transform="translate(1220 905) scale(3)">');
const start = s.lastIndexOf('<!--', iF);
const end = s.indexOf('</defs>')
const svgEnd = s.indexOf('</svg>'); if (svgEnd >= 0) s = s.slice(0, svgEnd + 6)
const cast =
  figure({ view: '34', pose: 'trap', kid: 'nono', h: 300, x: 1220, y: 905 }).replace('<g id="nono">', '<g id="nono">') + '\n' +
  figure({ view: '34', pose: 'dribble', kid: 'duda', h: 215, x: 880, y: 880 }).replace('id="nono"', 'id="friendB"') + '\n' +
  figure({ view: '34', pose: 'braced', kid: 'kiko', h: 185, x: 670, y: 856 }).replace('id="nono"', 'id="friendC"') + '\n' +
  figure({ view: 'front', pose: 'keeper', kid: 'ze', h: 215, x: 300, y: 800 }).replace('id="nono"', 'id="keeper"')
s = s.slice(0, start) + cast + '\n' + s.slice(end + 9)
// sanitize: single svg/defs, drop leftover junk casts/opens beyond the body
const firstSvgEnd = s.indexOf('</svg>'); s = s.slice(0, firstSvgEnd + 6)
s = s.replace(/<\/defs>[\s\S]*?<g transform="translate\(1220 905/g, '<g transform="translate(1220 905')
s = s.replace(/<\/svg>[\s\S]*$/, '</svg>')
s = s.replace(/<\/svg>[\s\S]*$/, '</svg>')
writeFileSync(p, s, 'utf-8')
console.log('sf01 cast rebuilt from kit')
