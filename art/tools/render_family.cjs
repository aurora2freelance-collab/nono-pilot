// render_family.cjs — render family SVGs to PNG via resvg-js (local, from /tmp/opencode/famrender)
const { createRequire } = require('module');
const req = createRequire('/tmp/opencode/famrender/index.js');
const { Resvg } = req('@resvg/resvg-js');
const fs = require('fs');
const path = require('path');
const DIR = '/home/wizz/youtube-monetize/projects/NONO/pilot/art/styleframes/family';
for (const f of fs.readdirSync(DIR).filter(f => f.endsWith('.svg'))) {
  const svg = fs.readFileSync(path.join(DIR, f), 'utf8');
  try {
    const png = new Resvg(svg, { fitTo: { mode: 'width', value: 1920 } }).render().asPng();
    fs.writeFileSync(path.join(DIR, f.replace('.svg', '.png')), png);
    console.log('rendered', f, (png.length / 1024).toFixed(0) + 'kb');
  } catch (e) {
    console.error('FAILED', f, e.message.slice(0, 200));
  }
}
