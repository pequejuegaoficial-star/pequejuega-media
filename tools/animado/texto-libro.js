#!/usr/bin/env node
/* Bloque final de la descripción de un reel de venta de libro (8-dic-2026).
   node tools/animado/texto-libro.js trazos amazon [tiktok|ig]
   - cta "amazon": dice cómo encontrarlo en Amazon (búsqueda de libros.json) + enlace del perfil.
   - cta "libro":  embudo de siempre (comenta / escríbenos LIBRO).
   Sin precios: Amazon los cambia (IVA 4 % ↔ 21 %). La variante debe coincidir con "cta" de la ficha. */
const fs = require('fs'), path = require('path');
const L = JSON.parse(fs.readFileSync(path.join(__dirname, 'libros.json'), 'utf8'));

function textoLibro(clave, cta, red = 'tiktok') {
  const b = L[clave];
  if (!b || clave[0] === '_') throw new Error('Libro desconocido: ' + clave);
  if (cta === 'amazon') return `📘 «${b.titulo}» de Peque Juega\n🛒 En Amazon: busca «${b.busqueda}»\n🔗 Enlace directo en nuestro perfil`;
  if (cta === 'libro') return red === 'tiktok'
    ? `📘 Es nuestro cuaderno «${b.titulo}». Escríbenos LIBRO por Instagram (@pequejuega.oficial) y te mandamos el enlace.`
    : `📘 Es nuestro cuaderno «${b.titulo}». Comenta LIBRO y te mando el enlace.`;
  throw new Error('cta debe ser amazon o libro');
}
module.exports = { textoLibro };
if (require.main === module) {
  const [clave, cta, red] = process.argv.slice(2);
  console.log(textoLibro(clave, cta, red));
}
