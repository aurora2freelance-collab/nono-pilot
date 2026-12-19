import { figure, PAL } from './nono_kit_v4.mjs'
import { writeFileSync } from 'fs'
const figs = [
  ['front','stand','nono',330,300], ['34','stand','nono',640,300], ['side','stand','nono',940,300], ['back','stand','nono',1230,300],
  ['34','dribble','nono',1530,330], ['34','trap','nono',1780,330],
]
let body = ''
for (const [v,p,k,x,y] of figs) body += figure({ view: v, pose: p, kid: k, h: 300, x, y }) + '\n'
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 420" width="1920" height="420"><rect width="1920" height="420" fill="#EADCC0"/><defs><filter id="wob" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="1" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.4" xChannelSelector="R" yChannelSelector="G"/></filter></defs>${body}</svg>`
writeFileSync('/tmp/demo.svg', svg)
console.log('demo written')
