// verify-roadmap: measured checks for a roadmap page built from this skill's example.
// Serve the page's folder, then run from any folder where playwright is installed:
//   node verify-roadmap.mjs http://127.0.0.1:8765/roadmap.html [out-dir]
// Uses the installed Google Chrome (channel "chrome"); set PW_CHANNEL="" to use Playwright's own browser.
//
// It checks, and exits 1 on any failure:
//   1. the page's own data check passed (no .alert, an #audit line), zero console errors;
//   2. no horizontal overflow from 320 to 1440 px (16 px steps), light theme;
//   3. contrast, faint buttons and line length at 375, 768, 1024 and 1440 px, light and dark,
//      with craft-ui's ui-check.js; touch targets and input size in mobile emulation;
//   4. keyboard: every control is reached by Tab with a visible focus ring, and Enter on a
//      timeline bar opens its step and moves focus to it;
//   5. filters and views: aria-pressed follows the state, the step count follows each filter,
//      and one dependency arrow is drawn per visible dependency.
// It also saves full-page captures (4 widths x 2 themes) to out-dir: look at every one.
import { createRequire } from 'node:module'
import { readFileSync, mkdirSync } from 'node:fs'
import { pathToFileURL, fileURLToPath } from 'node:url'

const require = createRequire(pathToFileURL(process.cwd() + '/').href)
const { chromium } = require('playwright')
const URL_ = process.argv[2]
const OUT = process.argv[3] ?? 'roadmap-captures'
if (!URL_) { console.error('usage: node verify-roadmap.mjs <url> [out-dir]'); process.exit(2) }
mkdirSync(OUT, { recursive: true })
const uiCheck = readFileSync(fileURLToPath(new URL('../../craft-ui/scripts/ui-check.js', import.meta.url)), 'utf8')
const channel = process.env.PW_CHANNEL ?? 'chrome'
const browser = await chromium.launch(channel ? { channel } : {})
const failures = []
const fail = (what) => failures.push(what)

async function open(opts = {}) {
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, ...opts })
  const page = await ctx.newPage()
  const errors = []
  page.on('console', (m) => m.type() === 'error' && errors.push(m.text()))
  page.on('pageerror', (e) => errors.push(e.message))
  await page.goto(URL_, { waitUntil: 'load' })
  return { ctx, page, errors }
}

// 1. Data check, console, captures.
for (const colorScheme of ['light', 'dark']) {
  for (const width of [375, 768, 1024, 1440]) {
    const { ctx, page, errors } = await open({ viewport: { width, height: 900 }, colorScheme })
    const r = await page.evaluate(() => ({
      alert: document.querySelector('.alert')?.innerText ?? null,
      audit: document.getElementById('audit')?.textContent ?? '',
      overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
    }))
    if (r.alert) fail(`${colorScheme} ${width}: data check failed: ${r.alert}`)
    if (!r.audit) fail(`${colorScheme} ${width}: no #audit line`)
    if (r.overflow > 0) fail(`${colorScheme} ${width}: horizontal overflow ${r.overflow}px`)
    if (errors.length) fail(`${colorScheme} ${width}: console errors: ${errors.join(' | ')}`)
    await page.screenshot({ path: `${OUT}/${colorScheme}-${width}.png`, fullPage: true })
    await ctx.close()
  }
}

// States a reader reaches by clicking: the lot view with every step open.
for (const width of [375, 1440]) {
  const { ctx, page } = await open({ viewport: { width, height: 900 } })
  await page.click('[data-view="lot"]')
  await page.click('#expand')
  await page.screenshot({ path: `${OUT}/lot-view-expanded-${width}.png`, fullPage: true })
  await ctx.close()
}

// 2. Overflow sweep.
{
  const { ctx, page } = await open()
  for (let w = 320; w <= 1440; w += 16) {
    await page.setViewportSize({ width: w, height: 800 })
    const o = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)
    if (o > 0) fail(`overflow at ${w}px: ${o}px`)
  }
  await ctx.close()
}

// 3. Contrast, faint buttons, line length (desktop pointer), then targets and inputs (touch).
for (const touch of [false, true]) {
  const { ctx, page } = await open(touch ? { viewport: { width: 375, height: 812 }, isMobile: true, hasTouch: true } : {})
  const path = new URL(URL_).pathname
  const res = await page.evaluate(`${uiCheck}; uiCheck({ pages: [${JSON.stringify(path)}]${touch ? ', widths: [375]' : ''} })`)
  for (const f of res.failures) {
    const keys = ['contrast', 'faintButtons', 'longLines', 'targets', 'inputs'].filter((k) => Array.isArray(f[k]) && f[k].length)
    for (const k of keys) fail(`ui-check ${f.theme} ${f.width}${touch ? ' touch' : ''} ${k}: ${f[k].join('; ')}`)
    if (f.overflowX > 0) fail(`ui-check ${f.theme} ${f.width}: overflow ${f.overflowX}`)
  }
  await ctx.close()
}

// 4. Keyboard.
{
  const { ctx, page } = await open()
  const seen = []
  for (let i = 0; i < 120; i++) {
    await page.keyboard.press('Tab')
    const f = await page.evaluate(() => {
      const el = document.activeElement
      if (!el || el === document.body) return null
      const cs = getComputedStyle(el)
      const ring = (cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) >= 2) || cs.boxShadow !== 'none'
      const key = el.dataset.view ? `view:${el.dataset.view}` : el.dataset.lot ? `lot:${el.dataset.lot}` : el.id ? `#${el.id}`
        : el.classList.contains('g-bar') ? `bar:${el.dataset.open}` : el.tagName === 'SUMMARY' ? `summary:${el.parentElement.dataset.id}` : `${el.tagName.toLowerCase()}`
      return { key, ring }
    })
    if (!f) break
    if (seen.some((s) => s.key === f.key) && f.key.startsWith('summary')) break
    seen.push(f)
  }
  const keys = seen.map((s) => s.key)
  const must = await page.evaluate(() => [
    ...[...document.querySelectorAll('[data-view]')].map((b) => `view:${b.dataset.view}`),
    ...[...document.querySelectorAll('[data-lot]')].map((b) => `lot:${b.dataset.lot}`),
    '#actor', '#expand',
    ...[...document.querySelectorAll('.g-bar')].map((b) => `bar:${b.dataset.open}`),
  ])
  for (const k of must) if (!keys.includes(k)) fail(`keyboard: ${k} never reached by Tab`)
  for (const s of seen) if (!s.ring) fail(`keyboard: no visible focus ring on ${s.key}`)
  await page.focus('.g-bar')
  const id = await page.evaluate(() => document.activeElement.dataset.open)
  await page.keyboard.press('Enter')
  const opened = await page.evaluate((id) => ({ open: document.getElementById(`step-${id}`)?.open, focus: document.activeElement.tagName }), id)
  if (!opened.open || opened.focus !== 'SUMMARY') fail(`keyboard: Enter on bar ${id} gave ${JSON.stringify(opened)}`)
  await ctx.close()
}

// 5. Filters, views, dependency arrows.
{
  const { ctx, page } = await open()
  const arrows = () => page.evaluate(() => {
    const drawn = document.querySelectorAll('#gantt path.link').length
    const bars = new Set([...document.querySelectorAll('.g-bar')].map((b) => b.dataset.open))
    const expected = ROADMAP.steps.filter((s) => bars.has(s.id)).reduce((n, s) => n + (s.dependsOn || []).filter((d) => bars.has(d)).length, 0)
    return { drawn, expected }
  })
  const count = () => page.textContent('#count')
  const a0 = await arrows()
  if (a0.drawn !== a0.expected) fail(`arrows: ${a0.drawn} drawn, ${a0.expected} expected`)
  await page.click('[data-view="lot"]')
  if ((await page.getAttribute('[data-view="lot"]', 'aria-pressed')) !== 'true') fail('view toggle: aria-pressed not set')
  if (!page.url().includes('view=lot')) fail('view toggle: URL not updated')
  const all = await count()
  for (const lot of await page.$$eval('[data-lot]', (b) => b.map((x) => x.dataset.lot))) {
    await page.click(`[data-lot="${lot}"]`)
    if ((await page.getAttribute(`[data-lot="${lot}"]`, 'aria-pressed')) !== 'false') fail(`lot ${lot}: aria-pressed not false`)
    if ((await count()) === all) fail(`lot ${lot}: count unchanged when hidden`)
    const a = await arrows()
    if (a.drawn !== a.expected) fail(`lot ${lot} hidden: ${a.drawn} arrows, ${a.expected} expected`)
    await page.click(`[data-lot="${lot}"]`)
  }
  for (const actor of await page.$$eval('#actor option', (o) => o.map((x) => x.value).filter(Boolean))) {
    await page.selectOption('#actor', actor)
    const shown = await page.$$eval('details.step', (d) => d.length)
    const expected = await page.evaluate((a) => ROADMAP.steps.filter((s) => (s.actors || []).includes(a)).length, actor)
    if (shown !== expected) fail(`actor ${actor}: ${shown} steps shown, ${expected} expected`)
  }
  await ctx.close()
}

await browser.close()
console.log(failures.length ? `FAIL (${failures.length})\n- ${failures.join('\n- ')}` : `PASS: data check, console, overflow 320-1440, contrast light and dark, touch targets, keyboard, filters. Captures in ${OUT}/: look at each one.`)
process.exit(failures.length ? 1 : 0)
