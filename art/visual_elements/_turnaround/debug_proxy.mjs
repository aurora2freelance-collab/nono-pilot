import http from 'http'
import { readFile } from 'fs/promises'
import { join, dirname, extname } from 'path'
import { fileURLToPath } from 'url'
import { createRequire } from 'module'
const require = createRequire(import.meta.url)
const { chromium } = require('/home/wizz/youtube-monetize/external_tools/explainer-video/node_modules/playwright-core')
const here = dirname(fileURLToPath(import.meta.url))
const THREE = '/home/wizz/youtube-monetize/faceless-shorts/remotion/node_modules/three/build/three.module.js'
const srv = http.createServer(async (req, res) => {
  const u = new URL(req.url, 'http://x')
  let p = u.pathname === '/three.module.js' ? THREE : join(here, u.pathname)
  try { const d = await readFile(p); res.writeHead(200, { 'content-type': extname(p) === '.js' ? 'text/javascript' : 'text/html' }); res.end(d) }
  catch (e) { res.writeHead(404); res.end('nf ' + e.message) }
})
await new Promise(r => srv.listen(8932, r))
const browser = await chromium.launch({ executablePath: '/home/wizz/.cache/ms-playwright/chromium-1217/chrome-linux64/chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox'] })
const page = await browser.newPage({ viewport: { width: 800, height: 1200 } })
page.on('console', m => console.log('PAGE:', m.type(), m.text()))
page.on('requestfailed', r => console.log('REQFAIL:', r.url()))
page.on('response', r => { if (r.status() >= 400) console.log('HTTP', r.status(), r.url()) })
page.on('pageerror', e => console.log('ERR:', e.message))
await page.goto('http://127.0.0.1:8932/mannequin.html?view=front&pose=stand')
await page.waitForTimeout(4000)
const has = await page.evaluate(() => ({ done: window.__done, canvases: document.querySelectorAll('canvas').length }))
console.log(JSON.stringify(has))
await page.screenshot({ path: 'front_stand.png' })
await browser.close(); srv.close()
