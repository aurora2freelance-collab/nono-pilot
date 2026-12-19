import { figure } from './nono_kit_v4.mjs'
import { readFileSync, writeFileSync } from 'fs'
const p = '/home/wizz/youtube-monetize/projects/NONO/pilot/art/styleframes/sf01_court_golden_v2.svg'
let s = readFileSync(p, 'utf8')
const start = s.indexOf('  <!-- ======== CAST v4')
const end = s.indexOf('</defs>')
const cast =
  figure({ view: '34', pose: 'trap', kid: 'nono', h: 300, x: 1220, y: 905 }).replace('<g id="nono">', '<g id="nono">') + '\n' +
  figure({ view: '34', pose: 'dribble', kid: 'duda', h: 215, x: 880, y: 880 }).replace('id="nono"', 'id="friendB"') + '\n' +
  figure({ view: '34', pose: 'braced', kid: 'kiko', h: 185, x: 670, y: 856 }).replace('id="nono"', 'id="friendC"') + '\n' +
  figure({ view: 'front', pose: 'keeper', kid: 'ze', h: 215, x: 300, y: 800 }).replace('id="nono"', 'id="keeper"')
s = s.slice(0, start) + cast + '\n' + s.slice(end)
writeFileSync(p, s, 'utf-8')
console.log('sf01 cast rebuilt from kit')
