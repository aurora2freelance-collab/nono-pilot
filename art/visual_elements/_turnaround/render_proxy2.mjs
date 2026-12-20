import http from 'http'
import { readFile } from 'fs/promises'
import { join, dirname, extname } from 'path'
import { fileURLToPath } from 'url'
import { createRequire } from 'module'
const require = createRequire(import.meta.url)
const { chromium } = require('/home/wizz/youtube-monetize/external_tools/explainer-video/node_modules/playwright-core')
const here = dirname(fileURLToPath(import.meta.url))
const NB = '/home/wizz/youtube-monetize/faceless-shorts/remotion/node_modules/three/build/'
const types = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png' }
const srv = http.createServer(async (req, res) => {
  const u = new URL(req.url, 'http://x')
  let p = u.pathname === '/three.module.js' ? NB + 'three.module.js' : u.pathname === '/three.core.js' ? NB + 'three.core.js' : join(here, u.pathname)
  try { const d = await readFile(p); res.writeHead(200, { 'content-type': types[extname(p)] || 'text/plain' }); res.end(d) }
  catch { res.writeHead(404); res.end('nf') }
})
await new Promise(r => srv.listen(8941, r))
const browser = await chromium.launch({ executablePath: '/home/wizz/.cache/ms-playwright/chromium-1217/chrome-linux64/chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox'] })
const page = await browser.newPage({ viewport: { width: 1000, height: 1500 } })
const shots = []
for (const v of ['front','three_quarter','side','back']) {
  await page.goto(`http://127.0.0.1:8941/mannequin.html?view=${v}&pose=stand&shirt=1&ortho=1&w=1000&h=1500`)
  await page.waitForFunction('window.__done === true', null, { timeout: 20000 })
  await page.waitForTimeout(200)
  await page.screenshot({ path: `v5_${v}_shirt.png` }); shots.push(`v5_${v}_shirt.png`)
}
for (const v of ['front','side','back']) {
  await page.goto(`http://127.0.0.1:8941/mannequin.html?view=${v}&pose=stand&shirt=0&ortho=1&w=1000&h=1500`)
  await page.waitForFunction('window.__done === true', null, { timeout: 20000 })
  await page.waitForTimeout(200)
  await page.screenshot({ path: `v5_${v}_bare.png` }); shots.push(`v5_${v}_bare.png`)
}
await browser.close(); srv.close()
console.log(shots.join(' '))
