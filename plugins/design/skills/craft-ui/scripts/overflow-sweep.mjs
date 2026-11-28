// Responsive sweep: every width from 320 to 1440 px in 8 px steps, plus a
// landscape phone (844x390) and the WCAG reflow floor (320x256). Fails on any
// page-level horizontal overflow and names the elements that stick out.
//
// Why sweep instead of sampling 4 widths: layout bugs live between breakpoints
// (WCAG 1.4.10 Reflow asks for no horizontal scroll at 320 CSS px).
//
// Run it from a project that has playwright
// installed, with the app running:
//   BASE_URL=http://127.0.0.1:5173 node overflow-sweep.mjs / /some/page /other?tab=x
import { chromium } from 'playwright'

const BASE = process.env.BASE_URL ?? 'http://127.0.0.1:5173'
const PAGES = process.argv.slice(2).length ? process.argv.slice(2) : ['/']
const sizes = [...Array.from({ length: (1440 - 320) / 8 + 1 }, (_, i) => [320 + i * 8, 800]), [844, 390], [320, 256]]

// Runs in the page: overflow, and the elements outside the viewport that are
// not inside a scroll container (those are the culprits).
function probe() {
  const doc = document.documentElement
  if (doc.scrollWidth <= doc.clientWidth) return null
  const inScroller = (el) => {
    for (let p = el.parentElement; p; p = p.parentElement) {
      if (/(auto|scroll|hidden|clip)/.test(getComputedStyle(p).overflowX)) return true
    }
    return false
  }
  const culprits = [...document.body.querySelectorAll('*')]
    .filter((el) => {
      const r = el.getBoundingClientRect()
      return r.width > 0 && (r.right > innerWidth + 0.5 || r.left < -0.5) && !inScroller(el)
    })
    .slice(0, 5)
    .map((el) => `${el.tagName.toLowerCase()}.${String(el.className).split(' ').slice(0, 3).join('.')} (${Math.round(el.getBoundingClientRect().width)}px)`)
  return { scrollWidth: doc.scrollWidth, clientWidth: doc.clientWidth, culprits }
}

const browser = await chromium.launch()
const page = await browser.newPage()
const failures = []
for (const path of PAGES) {
  await page.setViewportSize({ width: 1280, height: 800 })
  await page.goto(BASE + path, { waitUntil: 'networkidle' })
  // SWEEP_SELFTEST=1 plants a 2000 px element, to prove the probe catches one.
  if (process.env.SWEEP_SELFTEST) await page.evaluate(() => document.querySelector('main')?.append(Object.assign(document.createElement('div'), { style: 'width:2000px;height:1px', className: 'planted-overflow' })))
  for (const [width, height] of sizes) {
    await page.setViewportSize({ width, height })
    const result = await page.evaluate(probe)
    if (result) failures.push({ path, width, height, ...result })
  }
}
await browser.close()

const checks = PAGES.length * sizes.length
if (failures.length === 0) {
  console.log(`overflow sweep: ${checks} checks (${PAGES.length} pages x ${sizes.length} sizes), no horizontal overflow`)
} else {
  for (const f of failures.slice(0, 20)) console.log(`FAIL ${f.path} at ${f.width}x${f.height}: ${f.scrollWidth} > ${f.clientWidth}; ${f.culprits.join(', ')}`)
  console.log(`overflow sweep: ${failures.length} of ${checks} checks failed`)
  process.exit(1)
}
