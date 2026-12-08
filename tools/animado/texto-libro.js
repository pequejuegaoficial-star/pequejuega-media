#!/usr/bin/env node
/* Bloque final de la descripción de los reels de venta (8-dic-2026). Sin precios (Amazon los cambia con el IVA).
   Libro:    node tools/animado/texto-libro.js trazos amazon|libro [ig|tiktok]
   Afiliado: node tools/animado/texto-libro.js LETRAS perfil|palabra [ig|tiktok]
   La variante debe coincidir con "cta" de la ficha. En TikTok no hay enlace en el perfil: se manda a Instagram. */
const fs = require('fs'), path = require('path');
const L = JSON.parse(fs.readFileSync(path.join(__dirname, 'libros.json'), 'utf8'));
const CAT = JSON.parse(fs.readFileSync(path.join(__dirname, '..', '..', 'docs', 'index.html'), 'utf8').match(/const CATEGORIAS = (\{.*?\});/)[1]);

function texto(clave, cta, red = 'ig') {
  const tt = red === 'tiktok';
  const enlace = tt ? 'Enlace directo en nuestro Instagram @pequejuega.oficial' : 'Enlace directo en nuestro perfil';
  if (L[clave] && clave[0] !== '_') {
    const b = L[clave];
    if (cta === 'amazon') return `📘 «${b.titulo}» de Peque Juega\n🛒 En Amazon: busca «${b.busqueda}»\n🔗 ${enlace}`;
    if (cta === 'libro') return tt
      ? `📘 Es nuestro cuaderno «${b.titulo}». Escríbenos LIBRO por Instagram (@pequejuega.oficial) y te mandamos el enlace.`
      : `📘 Es nuestro cuaderno «${b.titulo}». Comenta LIBRO y te mando el enlace.`;
  } else if (CAT[clave]) {
    const n = CAT[clave][0];
    if (cta === 'perfil') return `🔗 ${enlace}, sección «${n}».`;
    if (cta === 'palabra') return tt
      ? `Escríbenos ${clave} por Instagram (@pequejuega.oficial) y te mandamos los enlaces.`
      : `Comenta ${clave} y te mando los enlaces por mensaje.`;
  } else throw new Error('Clave desconocida: ' + clave);
  throw new Error('cta no válida para ' + clave + ': ' + cta);
}
module.exports = { texto, textoLibro: texto };
if (require.main === module) { const [c, cta, red] = process.argv.slice(2); console.log(texto(c, cta, red)); }
