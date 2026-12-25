// Carrusel "todos los libros" (IG+FB) 1080x1350. Uso: node carruseles/generar.js carruseles/2027-01-libros
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const out = process.argv[2] || 'carruseles/2027-01-libros';
const R = p => 'file://' + path.resolve(p);
const libros = [
  { k:'100', edad:'1–3 años', t:'Mi primer libro para colorear', d:'100 dibujos grandes, de una sola cara, con letras y números para empezar.', bg:'#D6F3FC', ac:'#4CC9F0' },
  { k:'50', edad:'1–3 años', t:'¡Para colgar en la nevera!', d:'50 dibujos de trazo grueso y una sola cara: al terminar, ¡a la nevera!', bg:'#FFE3E3', ac:'#FF6B6B' },
  { k:'trazos', edad:'2–4 años', t:'Mis primeros trazos', d:'100 fichas con punto y flecha para repasar números y vocales.', bg:'#EDE7FF', ac:'#8B6CF0' },
  { k:'recortar', edad:'3–4 años', t:'Aprendo a recortar', d:'50 láminas para recortar y pegar: de rectas a curvas, poco a poco.', bg:'#FFF1C7', ac:'#F4A100' },
  { k:'numeros', edad:'3–5 años', t:'Mis primeros números', d:'100 fichas del 0 al 20 con punto y flecha, en 3 niveles.', bg:'#DDF7E6', ac:'#2FB36B' },
  { k:'letras', edad:'3–5 años', t:'Mis primeras letras', d:'100 fichas con las 27 letras, en mayúscula y minúscula.', bg:'#FFE4EF', ac:'#FF6B9D' },
];
const css = `
@font-face{font-family:F;src:url(${R('carruseles/Fredoka-Bold.ttf')});font-weight:700}
@font-face{font-family:F;src:url(${R('carruseles/Fredoka-SemiBold.ttf')});font-weight:600}
@font-face{font-family:F;src:url(${R('carruseles/Fredoka-Medium.ttf')});font-weight:500}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:F;color:#2B2D42;overflow:hidden;position:relative}
.logo{position:absolute;right:48px;bottom:40px;width:150px}
.num{position:absolute;left:56px;bottom:52px;font-weight:600;font-size:30px;opacity:.55}
.pill{display:inline-block;padding:14px 34px;border-radius:60px;color:#fff;font-weight:700;font-size:44px}
.cov{border-radius:18px;box-shadow:0 18px 40px rgba(43,45,66,.28);border:6px solid #fff}
`;
function portada() {
  const fan = libros.map((l,i)=>{const n=libros.length,a=(i-(n-1)/2)*9,x=(i-(n-1)/2)*118;
    return `<img class="cov" src="${R('tools/animado/portadas/libro-'+l.k+'.jpg')}" style="position:absolute;width:300px;left:${390+x}px;top:${720+Math.abs(i-(n-1)/2)*22}px;transform:rotate(${a}deg)">`}).join('');
  return `<body style="background:#FFF6E0"><div style="position:absolute;top:110px;left:0;right:0;text-align:center">
  <div class="pill" style="background:#FF6B6B">GUÍA PARA PADRES</div>
  <div style="font-weight:700;font-size:96px;line-height:1.05;margin-top:46px">¿Qué cuaderno<br>para <span style="color:#4CC9F0">tu peque</span>?</div>
  <div style="font-weight:600;font-size:54px;margin-top:30px;color:#FF6B9D">Uno para cada edad, de 1 a 5 años</div>
  <div style="font-weight:500;font-size:38px;margin-top:22px;opacity:.75">Desliza →</div></div>${fan}
  <img class="logo" src="${R('marca/logo-pequejuega-transparente.png')}"><div class="num">1/8</div></body>`;
}
function libro(l,i){
  return `<body style="background:${l.bg}">
  <div style="position:absolute;top:80px;left:70px"><div class="pill" style="background:${l.ac}">${l.edad}</div></div>
  <div style="position:absolute;top:200px;left:70px;right:70px;font-weight:700;font-size:76px;line-height:1.05">${l.t}</div>
  <img class="cov" src="${R('tools/animado/portadas/libro-'+l.k+'.jpg')}" style="position:absolute;width:430px;left:90px;top:420px;transform:rotate(-4deg);z-index:2">
  <img class="cov" src="${R('tools/animado/paginas/libro-'+l.k+'-1.jpg')}" style="position:absolute;width:440px;left:550px;top:440px;transform:rotate(4deg)">
  <div style="position:absolute;top:1045px;left:70px;right:70px;font-weight:600;font-size:44px;line-height:1.2">${l.d}</div>
  <img class="logo" src="${R('marca/logo-pequejuega-transparente.png')}"><div class="num">${i+2}/8</div></body>`;
}
function cierre(){
  const filas = libros.map(l=>`<div style="display:flex;align-items:center;gap:26px;margin:14px 0"><div class="pill" style="background:${l.ac};font-size:34px;width:230px;text-align:center;padding:10px 0">${l.edad}</div><div style="font-weight:600;font-size:40px">${l.t}</div></div>`).join('');
  return `<body style="background:#FFF6E0"><div style="position:absolute;top:90px;left:80px;right:80px">
  <div style="font-weight:700;font-size:80px;line-height:1.05">¿Cuál es el de<br><span style="color:#FF6B6B">tu peque</span>?</div>
  <div style="margin-top:44px">${filas}</div>
  <div style="margin-top:50px;background:#2B2D42;color:#fff;border-radius:36px;padding:34px 40px;font-weight:700;font-size:50px;line-height:1.2;text-align:center">Comenta <span style="color:#FFD23F">LIBRO</span> 👇<br><span style="font-weight:500;font-size:38px">y te mando el enlace · o en el enlace del perfil</span></div>
  <div style="margin-top:26px;font-weight:500;font-size:34px;opacity:.7;text-align:center">Guárdalo para cuando cambie de etapa</div></div>
  <img class="logo" src="${R('marca/logo-pequejuega-transparente.png')}"><div class="num">8/8</div></body>`;
}
(async()=>{
  fs.mkdirSync(out,{recursive:true});
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1350}});
  const pags=[portada(),...libros.map(libro),cierre()];
  for (let i=0;i<pags.length;i++){ const f=path.resolve('carruseles/_tmp.html'); fs.writeFileSync(f,`<html><head><meta charset="utf-8"><style>${css}</style></head>${pags[i]}</html>`); await p.goto('file://'+f,{waitUntil:'load'}); await p.evaluate(()=>document.fonts.ready);
    await p.screenshot({path:path.join(out,`${String(i+1).padStart(2,'0')}.jpg`),type:'jpeg',quality:90}); }
  await b.close(); fs.unlinkSync(path.resolve('carruseles/_tmp.html'));
})();
