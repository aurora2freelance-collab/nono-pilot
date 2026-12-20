// render_s27.cjs — render only s27's own SVGs to PNG via resvg-js (local, /tmp/opencode/famrender).
// Never touches the other family frames.
const { createRequire } = require('module');
const req = createRequire('/tmp/opencode/famrender/index.js');
const { Resvg } = req('@resvg/resvg-js');
const fs = require('fs');
const path = require('path');
const DIR = path.resolve(__dirname, '..');
const files = [
  [path.join(DIR, 'fam_D_s27.svg'), path.join(DIR, 'fam_D_s27.png')],
  [path.join(DIR, '_qa/fam_D_s27_construction.svg'), path.join(DIR, '_qa/fam_D_s27_construction.png')],
];
for (const [svgP, pngP] of files) {
  const svg = fs.readFileSync(svgP, 'utf8');
  const png = new Resvg(svg, { fitTo: { mode: 'width', value: 1920 } }).render().asPng();
  fs.writeFileSync(pngP, png);
  console.log('rendered', path.basename(pngP), (png.length / 1024).toFixed(0) + 'kb');
}
