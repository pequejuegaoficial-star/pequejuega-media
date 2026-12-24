# Reels animados de Peque Juega
> **Antes de nada lee `GUIA-REELS.md`** (reglas de contenido, estilo, orden, rotación aleatoria de libros y prueba A/B del cierre; manda sobre este README).

Cada reel sale de una **ficha** (JSON) con los textos y el nombre de un dibujo por escena. El motor pone el movimiento, la música original (6 estilos, ver «Música») con los cortes a compás y guarda el vídeo en `reels/`.

```
node tools/animado/reel.js tools/animado/fichas/AAAA-MM-DD-tema.json --fotos tira.jpg   # revisar antes de renderizar
node tools/animado/reel.js tools/animado/fichas/AAAA-MM-DD-tema.json                    # → reels/AAAA-MM-DD-tema.mp4
node tools/animado/reel.js --catalogo                                                   # → tools/animado/catalogo.jpg
```
Si `require('playwright')` falla: `export NODE_PATH=$(npm root -g)`.

No depende de nada instalado aparte de Playwright y ffmpeg: la fuente Poppins va en `fuentes/` (licencia OFL) y la música en `music/`.

Para comprobar la página de enlaces sin internet: `node tools/comprobar-pagina.js ig` (lista cada producto con su botón y su enlace, y falla si un enlace no lleva a amazon.es con el tag de la red). GitHub Pages no es accesible desde las sesiones en la nube y la página se dibuja con JavaScript, así que esta es la forma de verificarla.

## Ficha
```json
{ "fecha": "2026-11-18", "slug": "pintar-con-agua", "escenas": [
  { "tipo": "gancho", "etiqueta": "IDEA SIN PANTALLAS", "titulo": "Pintar *sin manchar* nada", "sub": "Solo necesitas agua", "dibujo": "brocha" },
  { "tipo": "idea", "n": 1, "titulo": "Un vaso de agua y una brocha", "dibujo": "vaso-agua", "sub": "Ni pintura, ni babero" },
  { "tipo": "cierre", "frase": "Guárdalo para la próxima tarde en casa" } ] }
```
- `gancho` (3 s): el titular está completo en el fotograma 0 (portada). `*así*` resalta una frase corta.
- `idea` (4 s con 3 ideas; 3,5 s con 4; 5 s con 2): número, título, dibujo y una línea.
- `cierre` (3 s): logo (imagen `tools/animado/logo.png`, logo C2 de bloques desde el 24-dic), frase y botón "Guárdalo y síguenos @pequejuega.oficial" (`boton` lo cambia; `dibujo` es opcional).
- **Retención (desde el 23-nov-2026, obligatorio)**: poner en la ficha `"ganchoSinEntrada": true` (titular, resaltado y dibujo del gancho ya completos y en movimiento en el fotograma 0; el sub entra a 0,9 s y el titular late a 1,8 s) y `"ritmoRapido": true` (en las ideas la línea de apoyo entra a 1,6 s y el número late 1 s antes del corte: ningún tramo de más de 1,5 s sin cambio). Comprobar con `--fotos` que la primera foto ya tiene el titular.
- Si `boton` pasa de 40 caracteres (p. ej. "Comenta LAMINA 👇 y te mando 4 láminas gratis"), la píldora se dibuja más pequeña para que no se salga.
- `gancho_tipo` (desde dic-2026): tipo de gancho psicológico que se prueba (lista y reglas en `embudo/GANCHOS.md`). El motor no lo usa; sirve para medir. En reels que no son de venta, "GRATIS" va en la `etiqueta`.
- `fondo` (color) y `dur` (segundos) son opcionales en cualquier escena. `musica` fija la pista (normalmente no se pone: la elige el motor, ver «Música»); `semilla` ya no se usa.

## Reels de venta de un libro (desde el 8-dic-2026)
Para que se reconozca el libro y se sepa dónde comprarlo. En la ficha:
- `"libro": "trazos"` (clave de `libros.json`: 100, 50, navidad, trazos, recortar, reyes) → las escenas toman los colores de su portada.
- Escena `{ "tipo": "paginas" }` (4 s, antes del cierre): "ASÍ ES POR DENTRO" con 3 páginas reales (`paginas/libro-<clave>-1..3.jpg`, sacadas del PDF de KDP; las mismas que el A+) y 3 píldoras (`chips` de libros.json, o `"chips": [...]` en la escena).
- `"cta"`, **prueba A/B, alternar en cada reel de libro**:
  - `"amazon"`: cierre de 4 s con portada, "Está en Amazon", buscador con `busqueda` de libros.json y "o enlace directo en nuestro perfil".
  - `"libro"`: cierre de siempre (Comenta LIBRO).
- Descripción: añadir al final el bloque de `node tools/animado/texto-libro.js <clave> <cta> [tiktok|ig]` (sin precios: Amazon los cambia con el IVA). Poner también `"cta"` en la entrada de `tools/tiktok-semana.json` para poder comparar.
- Búsquedas comprobadas por Jorge en amazon.es (el libro sale 1.º en orgánico): trazos, recortar. El resto (`"comprobado": false`) hay que mirarlo antes de usar la variante amazon. Ojo: encima salen anuncios patrocinados de la competencia.
- Ejemplos: `fichas/prueba-trazos-amazon.json` y `fichas/prueba-trazos-libro.json`.

## Reels de afiliado: prueba A/B del cierre (desde el 8-dic-2026)
- En la ficha: `"afiliado": "LETRAS"` (clave de CATEGORIAS de docs/index.html) y `"cta"`, **alternando de un reel de afiliado al siguiente**:
  - `"perfil"`: cierre de 4 s con `frase`, un botón "Enlace del perfil → <categoría>" e "Instagram @pequejuega.oficial".
  - `"palabra"`: cierre de siempre con `"boton": "Comenta LETRAS 👇 y te mando los enlaces"` (solo RINCON, LETRAS, PINTAR, REGALOS, LLUVIA tienen automatización en Elev8or; con otra categoría, usar "perfil").
- NUNCA "busca en Amazon" en afiliados: una compra sin nuestro enlace no da comisión.
- Descripción: `node tools/animado/texto-libro.js LETRAS perfil|palabra [ig|tiktok]` (+ "Publi" al principio, como siempre). En TikTok no hay enlace en el perfil: el texto manda a Instagram.
- Ejemplos: `fichas/prueba-letras-perfil.json` y `fichas/prueba-letras-palabra.json`.

## Música (desde el 16-dic-2026)
Jorge: música distinta y cruzada con lo que enseña el reel. 36 pistas propias de 30 s en `music/` (6 estilos × 6), a −18 LUFS y con compases de 2 s. Melodías propias (`tools/musica.py`) tocadas con MuseScore_General, un banco de instrumentos grabados libre (MIT/CC0, sin atribución).
| Tema del reel | Estilos |
|---|---|
| Calma, dormir, cuentos | piano, lofi |
| Navidad, Reyes | piano, guitarra, ukelele |
| Cocina | bossa, marimba |
| Movimiento y juegos | marimba, ukelele, bossa |
| Recortar, papel, manualidades | marimba, guitarra, ukelele |
| Trazos, letras, números | lofi, piano, guitarra |
| Colorear, pintar | ukelele, lofi, bossa |
- DESCARTADOS por Jorge (16-dic, «muy artificiales»): palmas, pizzicato, caja de música y festiva. No usarlos.
- La elige `musica-estilo.js` al renderizar y la apunta en la ficha (`"musica": "marimba-2"`): dentro del tema, el estilo que lleva más tiempo sin salir y nunca el del reel anterior. Hacer commit de la ficha.
- Ver qué saldría sin apuntar: `node tools/animado/musica-estilo.js <ficha> --prueba`.
- Cambiar solo la música de un reel ya renderizado: `node tools/animado/cambiar-musica.js <ficha> <entrada.mp4> <salida.mp4>`.
- Las pistas ya están hechas: para un reel NO hace falta instalar nada. Para componer más, ver la cabecera de `tools/musica.py`.

## Dibujos
- **Estilo (Jorge, 8-dic-2026): fondo de un color liso y lo de delante colorido.** Nada de dibujos casi blancos o del mismo tono que el fondo: rellenos vivos, sombra oscura desplazada y contorno grueso. Los iconos `icono:` salen sobre un círculo de color vivo distinto del fondo, con sombra, y sus piezas rellenas de un tono suave que combina (tabla RELLENO en pagina.html). Color sí, pero sin saturar: pasteles vivos, nunca neón; el relleno contrasta con el círculo (p. ej. camión azul en círculo naranja).
- **Orden (Jorge, 8-dic-2026):** si el reel incluye uno de nuestros cuadernos (`portada:`), va en la **idea 1**, nunca al final: la retención media en TikTok es de 1–3 s y la idea 1 empieza a los 3 s.
- **Propios** (`dibujos.js`, ver `catalogo.jpg`): cada pieza lleva su animación en `data-a`. Las instrucciones para añadir uno nuevo están al principio del archivo.
- **Iconos libres**: `"dibujo": "icono:nombre"` usa un icono de Tabler Icons (licencia MIT, sin atribución obligatoria; copia de la licencia en `iconos/`). Se dibuja trazo a trazo sobre un círculo blanco. Hay una selección en `iconos/`; para otro, `npm i @tabler/icons` y copiar `icons/outline/nombre.svg`.
- **Portada real de los libros** (reels de venta): `"dibujo": "portada:100"` (100 dibujos para aprender, B0HR9HHNVJ) o `"dibujo": "portada:50"` (¡Para colgar en la nevera!, B0HR9GYJBP) o `"dibujo": "portada:navidad"` (Mi primer libro de Navidad, B0HRXCPXFQ; obligatoria en todo reel de venta o de actividades de Navidad, decisión de Jorge 18-nov). Imágenes en `portadas/`, sacadas de las cubiertas finales de KDP. En los reels de venta usar SIEMPRE la portada real (gancho y cierre) en vez del dibujo genérico `libro-colorear`.
- No usar bancos con licencia CC BY o CC BY-SA (OpenMoji, Twemoji…) sin poner la atribución que exigen, ni nada sin licencia clara. Nunca personajes ni marcas de terceros.

## Antes de publicar
Mirar la tira de `--fotos`: texto sin cortar ni solapar y dibujo correcto. Después del render, comprobar duración y que el archivo tiene audio.

## Vídeo largo mensual para YouTube (desde nov-2026)
`node tools/video-mensual.js AAAA-MM` une los reels del mes en `reels/largos/AAAA-MM-recopilacion.mp4` y escribe al lado un `.txt` con título, descripción (con capítulos, "Publi", enlace a la página con `?r=yt` y aviso de afiliado) y ajustes. `--lista` solo enseña qué entraría. Tiene que durar más de 3 min 5 s (si no, YouTube lo trata como Short y los enlaces no son clicables): el script avisa. Se publica SOLO en YouTube, como vídeo normal y NO creado para niños; cuenta como 1 publicación de Metricool.

## Página de enlaces (rediseñada el 16-nov-2026: cuadrícula y categorías)
`docs/index.html`, todo se edita en el bloque CONFIGURACIÓN:
- `PRODUCTOS`: libros propios (con `img` en `docs/img/`), la lámina gratis (`descarga: 'laminas/…pdf'`) y 30 productos de afiliado (`grupo` + `clave`).
- `CATEGORIAS`: clave → [nombre corto, icono de reserva]. El botón muestra la foto `docs/img/cat-<clave en minúsculas>.jpg` (4:3, 400×300; fotos de Pexels, lista y autores en `docs/img/CREDITOS.md`; sin caras de niños ni personajes o marcas); si falta la foto, sale el icono. Cada categoría es un botón con ancla en minúsculas: `…/pequejuega-media/?r=ig#regalos`, `#rincon`, `#pintar`, `#letras`, `#lluvia`, `#bici`, `#circuito`, `#orden`, `#dormir`, `#torre`, `#mochila`. Al entrar con el ancla se abre esa categoría.
- `ICONO_POR_ASIN` e `ICONOS`: dibujo de cada producto (Tabler Icons, MIT, copiados de `tools/animado/iconos/`). NO usar fotos de producto de Amazon: sus políticas solo las permiten a través de su API.
- Láminas gratis: `docs/laminas/laminas-gratis-peque-juega.pdf` (4 láminas + 1 página con la dirección de la web; sin enlaces de afiliado dentro). Enlace directo para DM: `https://pequejuegaoficial-star.github.io/pequejuega-media/laminas/laminas-gratis-peque-juega.pdf`. Ancla en la página: `#laminas`.
- Ordenador: 4 por fila; móvil: 2 por fila. Tras tocar la página: `node tools/comprobar-pagina.js ig` (y `yt`, `fb`).

## TikTok a mano (desde el 16-nov-2026)
TikTok ya NO se programa en Metricool (los vídeos publicados por API en la cuenta nueva se quedaban a 0 visualizaciones). Jorge los sube desde la app.
- `tools/tiktok-semana.json`: lista de la semana `[{fecha, hora, archivo, titulo, texto, venta}]` (texto propio para TikTok: en los reels de venta, "Escríbenos LIBRO por Instagram", no "comenta LIBRO").
- `node tools/pagina-tiktok.js` copia los vídeos a `docs/tiktok/` (borra los anteriores) y escribe `docs/tiktok.html`: página sin indexar ni enlazar, con "Descargar vídeo" y "Copiar texto" → https://pequejuegaoficial-star.github.io/pequejuega-media/tiktok.html
- En Metricool, los proveedores de cada publicación son solo facebook, instagram y youtube.
