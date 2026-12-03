const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

async function main() {
  const browser = await chromium.launch({ executablePath: process.env.DEMO_CHROME });
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(path.resolve(__dirname, '../docs/demo.html')).href);
    const build = page.getByRole('button', { name: 'Build final follow-up' });
    const panel = page.locator('#package');
    const custom = page.locator('[name=regressionText]');
    const regression = page.locator('[name=regression]');
    const status = page.locator('#status');

    await build.click();
    assert.equal(await panel.isVisible(), false);
    await regression.selectOption('other');
    await page.locator('[name=api]').selectOption('limited');
    await page.locator('[name=access]').selectOption('open');
    await custom.fill('   ');
    await build.click();
    assert.equal(await panel.isVisible(), false);
    await custom.fill('Check with QA first');
    await build.click();
    assert.match(await panel.innerText(), /Needs confirmation.*Check with QA first/);
    await regression.selectOption('no');
    assert.equal(await panel.isVisible(), false);
    await build.click();
    await page.getByRole('button', { name: 'Run simulated actions' }).click();
    assert.match(await status.innerText(), /Partial success/);
    await page.getByRole('button', { name: 'Retry missing comment' }).click();
    assert.match(await status.innerText(), /existing issue was reused/);
    await page.getByRole('button', { name: 'Replay the same transcript' }).click();
    assert.match(await status.innerText(), /No duplicate/);
    assert.equal(await page.locator('#records li').filter({ hasText: 'DEMO-18' }).count(), 1);
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
