// Elige el estilo de música de un reel según lo que enseña (Jorge, 16-dic-2026: «cruzarla con lo que enseñemos»).
// Uso: node tools/animado/musica-estilo.js <ficha.json> [--prueba]  → escribe "musica" en la ficha (reel.js lo hace solo).
// El tema sale de los textos de la ficha; dentro del tema se usa el estilo que lleva más tiempo sin salir,
// y nunca el mismo que el reel anterior. Si la ficha ya trae "musica", se respeta.
const fs = require('fs'), path = require('path');
const DIR = path.join(__dirname, 'fichas');
const TEMAS = [ // [tema, palabras, estilos que le van]; si empatan, gana el primero
  ['calma', /calma|dormir|tranquil|relaj|silencio|bajar el ritmo|algod[oó]n|purpurina|cuento|leer|abrazo/g, ['piano', 'caja']],
  ['fiestas', /navidad|nochebuena|reyes|adorno|[aá]rbol|guirnalda|corona|villancico/g, ['festiva', 'caja']],
  ['cocina', /cocina|fruta|galleta|receta|cocinar|mesa/g, ['marimba', 'palmas']],
  ['movimiento', /saltar|correr|torre|pelota|vasos|bolos|parque|circuito|encestar|cinta|baile|carrera|reto/g, ['palmas', 'ukelele', 'marimba']],
  ['manualidades', /recort|tijera|pegar|manualidad|papel|cart[oó]n|rollo|construir|plastilina/g, ['pizzicato', 'marimba', 'ukelele']],
  ['aprender', /trazo|l[aá]piz|letra|n[uú]mero|contar|escuela|vocal|garabato|aprend|emocion/g, ['lofi', 'pizzicato', 'piano']],
  ['colorear', /color|pint|dibuj|crayon|crayones|marcador|nevera/g, ['ukelele', 'lofi', 'marimba']],
];
const PESO_LIBRO = { trazos: 'aprender', numeros: 'aprender', recortar: 'manualidades', 100: 'colorear', 50: 'colorear', navidad: 'fiestas', reyes: 'fiestas' };
const ESTILOS = ['ukelele', 'marimba', 'palmas', 'pizzicato', 'lofi', 'piano', 'caja', 'festiva'];

function tema(ficha) {
  const esc = ficha.escenas || [], txt = e => [e.titulo, e.sub, e.frase].filter(Boolean).join(' ').toLowerCase().replace(/\*/g, '');
  const gancho = (ficha.slug || '').replace(/-/g, ' ') + ' ' + txt(esc[0] || {}), resto = esc.slice(1).map(txt).join(' ');
  const pts = TEMAS.map(([t, re]) => [t, 3 * (gancho.match(re) || []).length + (resto.match(re) || []).length + (PESO_LIBRO[ficha.libro] === t ? 3 : 0)]);
  const [t, p] = pts.reduce((a, b) => b[1] > a[1] ? b : a);
  return p ? t : null;
}
function elegir(ficha) {
  const t = tema(ficha), cand = t ? TEMAS.find(x => x[0] === t)[2] : ESTILOS.slice(0, 5);
  const usados = fs.readdirSync(DIR).filter(f => /^\d{4}-/.test(f)).map(f => JSON.parse(fs.readFileSync(path.join(DIR, f), 'utf8')))
    .filter(f => f.musica && f.fecha < ficha.fecha).sort((a, b) => a.fecha < b.fecha ? 1 : -1).map(f => f.musica);
  const hace = e => { const i = usados.indexOf(e); return i < 0 ? 999 : i; };   // 0 = el reel anterior
  let mejor = cand.reduce((a, b) => hace(b) > hace(a) ? b : a);
  if (hace(mejor) === 0) mejor = ESTILOS.filter(e => e !== 'festiva').reduce((a, b) => hace(b) > hace(a) ? b : a);
  return { tema: t || 'general', musica: mejor };
}
function asignar(archivo, guardar = true) {
  const s = fs.readFileSync(archivo, 'utf8'), ficha = JSON.parse(s);
  if (ficha.musica) return { tema: tema(ficha) || 'general', musica: ficha.musica };
  const r = elegir(ficha);
  if (guardar) fs.writeFileSync(archivo, s.replace(/^\s*\{/, m => `${m}\n  "musica": "${r.musica}",`));
  return r;
}
module.exports = { asignar, ESTILOS };
if (require.main === module) { const r = asignar(process.argv[2], !process.argv.includes('--prueba')); console.log(`${path.basename(process.argv[2])}: ${r.tema} → ${r.musica}`); }
