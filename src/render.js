// Рендер HTML -> PDF с закладками (outline) и нумерацией страниц
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [, , htmlPath, pdfPath] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(htmlPath), { waitUntil: 'load', timeout: 120000 });
  await page.pdf({
    path: pdfPath, format: 'A4', printBackground: true, outline: true, tagged: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: `<div style="width:100%;font-family:Inter,DejaVu Sans,sans-serif;font-size:7.5pt;color:#5b6675;padding:0 15mm;display:flex;justify-content:space-between">
      <span>Amazon FBA Masterclass: UAE &amp; USA · обновлено 26.11.2026</span><span>стр. <span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
    margin: { top: '16mm', bottom: '18mm', left: '15mm', right: '15mm' },
    preferCSSPageSize: false,
  });
  await browser.close();
})();
