// Cambia solo la música de un reel ya renderizado (el vídeo se copia sin recodificar).
// Uso: node tools/animado/cambiar-musica.js <ficha.json> <entrada.mp4> <salida.mp4>
const { execFileSync: x } = require('child_process'), fs = require('fs'), path = require('path');
const [f, ent, sal] = process.argv.slice(2), { asignar, pista } = require('./musica-estilo.js'), { tema, musica } = asignar(f);
const dur = +x('ffprobe', ['-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of', 'csv=p=0', ent]).toString();
fs.mkdirSync(path.dirname(sal), { recursive: true });
x('ffmpeg', ['-v', 'error', '-y', '-i', ent, '-i', pista(musica), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', `afade=t=out:st=${dur - 1}:d=1`, '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-t', String(dur), sal]);
console.log(`${path.basename(sal)} · ${tema} → ${musica} · ${dur} s · ${(fs.statSync(sal).size / 1e6).toFixed(2)} MB`);
