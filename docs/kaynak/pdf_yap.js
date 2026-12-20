// HTML belgesini A4 PDF'e çevirir.
// Kullanım: node pdf_yap.js <giris.html> <cikis.pdf> "<alt bilgi yazısı>"
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [, , giris, cikis, alt] = process.argv;
  const tarayici = await chromium.launch();
  const sayfa = await tarayici.newPage();
  await sayfa.goto('file://' + path.resolve(giris));
  await sayfa.pdf({
    path: cikis, format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<div></div>',
    footerTemplate: `<div style="font-size:8px;width:100%;text-align:center;color:#666;font-family:DejaVu Sans,Arial">${alt || ''} · <span class="pageNumber"></span>/<span class="totalPages"></span></div>`,
  });
  await tarayici.close();
})();
