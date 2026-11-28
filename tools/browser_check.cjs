// SPDX-License-Identifier: MIT
// Optional development check, never imported by the entry runtime.
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const assert = require('node:assert/strict');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');

(async () => {
  const image = path.resolve(process.argv[2]);
  const target = path.resolve(process.argv[3]);
  fs.mkdirSync(target, { recursive: true });
  const server = http.createServer((req, res) => {
    if (req.url === '/image.png') {
      res.writeHead(200, { 'Content-Type': 'image/png' });
      res.end(fs.readFileSync(image));
    } else {
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
      res.end('<!doctype html><html><head><style>html,body{margin:0;background:#f4f0e5}img{display:block;width:100vw;height:auto}</style></head><body><img src="/image.png" alt="World Ledger: news for 27 November 2026"></body></html>');
    }
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    for (const size of [1024, 600, 300]) {
      const page = await browser.newPage({ viewport: { width: size, height: size }, deviceScaleFactor: 1 });
      const errors = [];
      page.on('pageerror', e => errors.push(String(e)));
      await page.goto(`http://127.0.0.1:${server.address().port}/`, { waitUntil: 'networkidle' });
      const metrics = await page.locator('img').evaluate(async img => {
        await img.decode();
        const r = img.getBoundingClientRect();
        return { natural: [img.naturalWidth, img.naturalHeight], display: [r.width, r.height], complete: img.complete };
      });
      assert.deepEqual(metrics.natural, [1024, 1024]);
      assert.deepEqual(metrics.display, [size, size]);
      assert.equal(metrics.complete, true);
      assert.equal(errors.length, 0);
      await page.screenshot({ path: path.join(target, `browser-${size}.png`), fullPage: true });
      console.log(JSON.stringify({ size, ...metrics, errors }));
      await page.close();
    }
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
})().catch(e => { console.error(e); process.exitCode = 1; });
