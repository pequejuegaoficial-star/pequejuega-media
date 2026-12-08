#!/usr/bin/env node
/* Rotación de reels de venta (Jorge, 8-dic-2026: "orden aleatorio de los libros publicados").
   node tools/animado/rotacion.js libro AAAA-MM-DD            → elige libro y cta, y lo apunta
   node tools/animado/rotacion.js afiliado AAAA-MM-DD CATEGORIA → elige cta, y lo apunta
   Añade --prueba para ver la elección sin apuntarla. Estado en rotacion.json (hacer commit).
   Libros: bolsa barajada al azar con todos los libros en temporada; no se repite uno hasta que salen todos.
   cta: alterna con el último del mismo tipo (libro: amazon ↔ libro; afiliado: perfil ↔ palabra).
   Si toca "amazon" y la búsqueda del libro no está comprobada, sale "libro" y amazon queda para el siguiente.
   Un libro de temporada a 10 días o menos del final de su ventana sale antes que el resto.
   Si toca "palabra" y la categoría no tiene automatización en Elev8or, sale "perfil". */
const fs = require('fs'), path = require('path');
const L = JSON.parse(fs.readFileSync(path.join(__dirname, 'libros.json'), 'utf8'));
const F = path.join(__dirname, 'rotacion.json');
const R = fs.existsSync(F) ? JSON.parse(fs.readFileSync(F, 'utf8')) : { bolsa: [], historial: [] };
const PALABRAS = ['RINCON', 'LETRAS', 'PINTAR', 'REGALOS', 'LLUVIA'];
const [tipo, fecha, cat] = process.argv.slice(2).filter(a => !a.startsWith('--'));
const prueba = process.argv.includes('--prueba');
if (!['libro', 'afiliado'].includes(tipo) || !/^\d{4}-\d\d-\d\d$/.test(fecha || '')) {
  console.error('Uso: rotacion.js libro AAAA-MM-DD | afiliado AAAA-MM-DD CATEGORIA [--prueba]'); process.exit(1);
}
const enTemporada = (k, f) => {
  const t = L[k].temporada; if (!t) return true;
  const md = f.slice(5), [a, b] = t;
  return a <= b ? md >= a && md <= b : md >= a || md <= b;   // ventana que cruza el año (Reyes)
};
const ultimo = t => [...R.historial].reverse().find(h => h.tipo === t);
const barajar = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
let out;
if (tipo === 'libro') {
  const libros = Object.keys(L).filter(k => k[0] !== '_' && enTemporada(k, fecha));
  let bolsa = R.bolsa.filter(k => libros.includes(k));
  if (!bolsa.length) {
    bolsa = barajar([...libros]);
    const u = ultimo('libro');                                   // que no se repita el último al rellenar
    if (u && bolsa.length > 1 && bolsa[0] === u.clave) bolsa.push(bolsa.shift());
  }
  // libro de temporada a ≤ 10 días de acabar su ventana y aún en la bolsa → sale primero (Navidad antes del 21-dic, Reyes antes del 5-ene)
  const diasHastaFin = k => { const t = L[k].temporada; if (!t) return 999; let fin = new Date(fecha.slice(0, 4) + '-' + t[1]); if (fin < new Date(fecha)) fin.setFullYear(fin.getFullYear() + 1); return (fin - new Date(fecha)) / 864e5; };
  const urg = bolsa.find(k => diasHastaFin(k) <= 10);
  if (urg) bolsa = [urg, ...bolsa.filter(k => k !== urg)];
  const clave = bolsa.shift();
  const u = ultimo('libro'), toca = !u ? 'amazon' : u.cta === 'amazon' ? 'libro' : 'amazon';
  const cta = toca === 'amazon' && !L[clave].comprobado ? 'libro' : toca;
  out = { fecha, tipo, clave, cta, cta_tocaba: toca, portada: 'portada:' + clave, titulo: L[clave].titulo, busqueda: L[clave].busqueda };
  if (!prueba) R.bolsa = bolsa;
} else {
  if (!cat) { console.error('Falta la CATEGORIA del afiliado'); process.exit(1); }
  const u = ultimo('afiliado'), toca = !u ? 'perfil' : u.cta === 'perfil' ? 'palabra' : 'perfil';
  const cta = toca === 'palabra' && !PALABRAS.includes(cat) ? 'perfil' : toca;
  out = { fecha, tipo, clave: cat, cta, cta_tocaba: toca };
}
if (!prueba) { R.historial.push(out); fs.writeFileSync(F, JSON.stringify(R, null, 1) + '\n'); }
console.log(JSON.stringify(out));
