// Carrusel "Así es por dentro" de un libro (IG+FB) 1080x1350. Uso: node carruseles/por-dentro.js <clave> <carpeta-salida>
// Páginas en carruseles/paginas/ (pdftoppm -r 110 de final/Interior-*.pdf de pequejuega-libros); textos en por-dentro.json.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [clave, out] = process.argv.slice(2);
const L = JSON.parse(fs.readFileSync('carruseles/por-dentro.json', 'utf8'))[clave];
const R = p => 'file://' + path.resolve(p);
const N = L.paginas.length + 2;
const css = `
@font-face{font-family:F;src:url(${R('carruseles/Fredoka-Bold.ttf')});font-weight:700}
@font-face{font-family:F;src:url(${R('carruseles/Fredoka-SemiBold.ttf')});font-weight:600}
@font-face{font-family:F;src:url(${R('carruseles/Fredoka-Medium.ttf')});font-weight:500}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:F;color:#2B2D42;overflow:hidden;position:relative;background:${L.bg}}
.logo{position:absolute;right:48px;bottom:36px;width:140px}.num{position:absolute;left:56px;bottom:50px;font-weight:600;font-size:30px;opacity:.55}
.pill{display:inline-block;padding:14px 34px;border-radius:60px;color:#fff;font-weight:700;font-size:44px;background:${L.ac}}
.cov{border-radius:18px;box-shadow:0 18px 40px rgba(43,45,66,.28);border:6px solid #fff}
.chip{display:inline-block;margin:0 8px;padding:12px 26px;border-radius:40px;background:#fff;font-weight:600;font-size:36px}`;
const pie = i => `<img class="logo" src="${R('marca/logo-pequejuega-transparente.png')}"><div class="num">${i}/${N}</div>`;
const portada = `<div style="position:absolute;top:80px;left:0;right:0;text-align:center"><div class="pill">ASÍ ES POR DENTRO</div>
 <div style="font-weight:700;font-size:84px;line-height:1.05;margin:36px 60px 0">${L.gancho}</div></div>
 <img class="cov" src="${R('tools/animado/portadas/libro-' + clave + '.jpg')}" style="position:absolute;width:560px;left:260px;top:420px;transform:rotate(-3deg)">
 <div style="position:absolute;top:1170px;left:0;right:0;text-align:center;font-weight:500;font-size:38px;opacity:.75">Desliza →</div>${pie(1)}`;
const pagina = ([img, txt], i) => `<div style="position:absolute;top:60px;left:0;right:0;text-align:center"><div class="pill" style="font-size:48px">${txt}</div></div>
 <img class="cov" src="${R('carruseles/paginas/' + img + '.jpg')}" style="position:absolute;width:820px;left:130px;top:190px">${pie(i + 2)}`;
const cierre = `<div style="position:absolute;top:100px;left:0;right:0;text-align:center">
 <div class="pill">${L.edad}</div><div style="font-weight:700;font-size:80px;margin-top:34px">${L.titulo}</div>
 <div style="margin-top:30px">${L.chips.map(c => `<span class="chip">${c}</span>`).join('')}</div></div>
 <img class="cov" src="${R('tools/animado/portadas/libro-' + clave + '.jpg')}" style="position:absolute;width:380px;left:350px;top:470px">
 <div style="position:absolute;top:1010px;left:90px;right:90px;background:#2B2D42;color:#fff;border-radius:36px;padding:30px;font-weight:700;font-size:50px;text-align:center;line-height:1.2">Comenta <span style="color:#FFD23F">LIBRO</span> 👇<br><span style="font-weight:500;font-size:36px">y te mando el enlace · o en el enlace del perfil</span></div>${pie(N)}`;
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  const f = path.resolve('carruseles/_tmp.html');
  const pags = [portada, ...L.paginas.map(pagina), cierre];
  for (let i = 0; i < pags.length; i++) {
    fs.writeFileSync(f, `<html><head><meta charset="utf-8"><style>${css}</style></head><body>${pags[i]}</body></html>`);
    await p.goto('file://' + f, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(out, `${String(i + 1).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 90 });
  }
  await b.close(); fs.unlinkSync(f);
})();
