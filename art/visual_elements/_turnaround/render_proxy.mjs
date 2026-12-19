import http from 'http'
import { readFile } from 'fs/promises'
import { extname, join, dirname } from 'path'
import { fileURLToPath } from 'url'
import { createRequire } from 'module'
const require = createRequire(import.meta.url)
const { chromium } = require('/home/wizz/youtube-monetize/external_tools/explainer-video/node_modules/playwright-core')
const here = dirname(fileURLToPath(import.meta.url))
const THREE = '/home/wizz/youtube-monetize/faceless-shorts/remotion/node_modules/three/build/three.module.js'
const types = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png' }
const srv = http.createServer(async (req, res) => {
  const u = new URL(req.url, 'http://x')
  let p = u.pathname === '/three.module.js' ? THREE : u.pathname === '/three.core.js' ? '/home/wizz/youtube-monetize/faceless-shorts/remotion/node_modules/three/build/three.core.js' : join(here, u.pathname)
  try { const d = await readFile(p); res.writeHead(200, { 'content-type': types[extname(p)] || 'text/plain' }); res.end(d) }
  catch { res.writeHead(404); res.end('nf') }
})
await new Promise(r => srv.listen(8931, r))
const browser = await chromium.launch({ executablePath: '/home/wizz/.cache/ms-playwright/chromium-1217/chrome-linux64/chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] })
const page = await browser.newPage({ viewport: { width: 800, height: 1200 } })
const views = ['front', 'three_quarter', 'side', 'back']
for (const v of views) {
  for (const pose of ['stand', 'kick']) {
    await page.goto(`http://127.0.0.1:8931/mannequin.html?view=${v}&pose=${pose}`)
    await page.waitForFunction('window.__done === true', null, { timeout: 20000 })
    await page.waitForTimeout(250)
    await page.screenshot({ path: `${v}_${pose}.png` })
    console.log(v, pose, 'ok')
  }
}
await browser.close(); srv.close()
