// Render an SVG to PNG with resvg-js (the documented toolchain for filtered SVG).
// Usage: node render.mjs <in.svg> <out.png> [width]
import { createRequire } from 'module';
const require = createRequire('/tmp/opencode/famrender/');
const { Resvg } = require('@resvg/resvg-js');
import fs from 'fs';

const [, , inp, outp, width] = process.argv;
const svg = fs.readFileSync(inp, 'utf8');
const opts = width ? { fitTo: { mode: 'width', value: +width } } : {};
const resvg = new Resvg(svg, opts);
fs.writeFileSync(outp, resvg.render().asPng());
console.log('rendered', outp);
