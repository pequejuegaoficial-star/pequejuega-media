# Guía de reels de Peque Juega (manda sobre cualquier instrucción anterior)

Versión del 8-dic-2026, aprobada por Jorge en el chat del 8-dic. La sigue la tarea semanal y cualquier chat que haga reels. Detalle técnico del motor: `README.md` (esta misma carpeta).

## 1. Reglas de siempre (no cambian)
- Para PADRES, nunca para niños. YouTube madeForKids = false. Sin caras de niños reales. Sin cifras ni datos inventados. Sin precios ni "€" en pantalla.
- Español neutro (lista de vocabulario del documento de estado). Música original del motor, de un estilo distinto según lo que enseña el reel (Jorge, 16-dic): la elige sola `musica-estilo.js`; no repetir el estilo del reel anterior.
- Retención: `"ganchoSinEntrada": true` y `"ritmoRapido": true`; titular del gancho visible en el fotograma 0, máx. 7 palabras, 2–3 palabras resaltadas; un cambio visual cada 1,5 s como máximo; 16–20 s (23 s los de libro con escena de páginas).
- Gancho + 3 ideas + cierre. `gancho_tipo` según el calendario del test de ganchos.
- Revisión obligatoria con `--fotos` antes de renderizar, mirando la tira.

## 1b. Música según lo que enseña (Jorge, 25-dic: «qué pega mejor según la psicología para vender más»)
La energía de la música va con la del contenido. Lo elige solo `musica-estilo.js`; si un reel no encaja en ningún tema, se elige el estilo que lleva más tiempo sin salir.
| Contenido | Estilos | Por qué |
|---|---|---|
| Juegos movidos (saltar, correr, pelota, nieve, retos) | ukelele, marimba | Tempo rápido y brillante: más activación, invita a jugar ya |
| Fiestas, cumpleaños, regalos y juguetes | ukelele, marimba, guitarra | Alegría y celebración; la música alegre acompaña el gasto en regalos |
| Manualidades, recortar, cocina | marimba, bossa, guitarra | Activación media y cálida: curiosidad sin prisa |
| Colorear (1–3 años) | guitarra, bossa, ukelele | Cálido y tierno, tiempo en familia |
| Trazos, letras, números, fichas (concentración) | piano, lofi | Tempo lento: asociado a estudio y calma; deja leer el texto y mirar las páginas |
| Calma, dormir, rutinas | lofi, piano | Baja activación |
| Carruseles en vídeo (páginas del libro) | piano o lofi (libros de concentración); bossa o guitarra (colorear y todos los libros) | Música lenta = más tiempo mirando |
Base: los estudios clásicos de música en tiendas (con música lenta la gente se queda más tiempo y compra más) y de música que encaja con el producto (la música que encaja empuja la compra). Son de tiendas y anuncios, no de reels: se comprueba con nuestros datos (tiempo medio por estilo con n ≥ 4 por estilo, en la medición de los lunes) y, si un estilo va ≥ 20 % peor dentro del mismo tipo de reel, sale de su tema.

## 2. Estilo visual (Jorge, 8-dic)
- **Fondo de un color liso y lo de delante colorido**, con pasteles vivos (nunca neón ni fosforito) y que contraste con el fondo.
- Dibujos con relleno de color, contorno oscuro grueso y sombra oscura desplazada. Nada casi blanco ni del mismo tono que el fondo.
- Los `icono:` ya salen solos sobre un círculo de color con sombra y con las piezas rellenas de un tono que contrasta (p. ej. camión azul en círculo naranja). No hay que hacer nada.
- Dibujos nuevos: seguir este estilo. Al usar uno de los apagados (nube-lluvia, barco-papel, avion-papel, reloj, dados, cuento, pompas, bolas-papel, pelota), darle color primero.

## 3. Orden de las escenas (Jorge, 8-dic)
- Si el reel incluye uno de nuestros cuadernos (`portada:`), **va en la idea 1**, nunca al final. La retención media en TikTok es de 1–3 s.
- En los reels de venta de libro, la portada va también en el gancho (salvo "venta suave").

## 4. Qué libro sale: orden aleatorio
- Nunca elegir el libro a mano. Para cada reel de venta de libro:
  `node tools/animado/rotacion.js libro AAAA-MM-DD`
  Devuelve `clave`, `cta`, `portada` y `busqueda`, y lo apunta en `rotacion.json` (hacer commit).
- Funciona como una bolsa barajada: salen todos los libros publicados antes de repetir ninguno.
  - Respeta la temporada: Navidad hasta el 21-dic y Reyes del 1-dic al 5-ene.
  - Un libro de temporada a 10 días o menos de acabar sale antes que el resto.
- Libros: `100`, `50`, `navidad`, `trazos`, `recortar`, `reyes`, `numeros` (datos en `libros.json`). `letras` tiene ya portada y páginas; falta su alta en `libros.json` cuando tenga ASIN. Para añadir uno nuevo:
  1. Ponerlo en `libros.json`, con colores de su portada, chips, búsqueda y temporada.
  2. Añadir `portadas/libro-<clave>.jpg`.
  3. Añadir 3 páginas en `paginas/libro-<clave>-1..3.jpg`: las del A+, sacadas del PDF con `pdftoppm -r 100`.
- Para probar sin apuntar: `--prueba`. Si un reel se cancela, borrar su línea de `historial`.

## 4b. Mezcla de contenidos con 1 libro nuevo por semana (Jorge, 24 y 25-dic)
Desde el lote del 11-ene-2027. **1 de cada 2 reels lleva un libro propio** (libro → otro → libro → otro). Sustituye al máximo anterior de 2 de venta por semana. Los demás: gratis (LAMINA) y como máximo 1 de afiliado por semana.

De los reels con libro (3 en una semana de 6):
- **2 de "actividad del libro"** (`"tipo": "actividad-libro"` en `tools/cola-publicacion.json`): enseñan a jugar y el libro sale como material. En las 4 redes.
- **1 de venta directa** (punto 5): en las 4 redes, igual que todo (Jorge, 25-dic: «vamos a hacerlo igual en todas las plataformas»). Ese día sale también un carrusel a las 13:00.

### Semana tipo (aprobada por Jorge el 25-dic)
| Día | Reel (10/16/20 rotando) | Carrusel 13:00 |
|---|---|---|
| Lun | gratis | — |
| Mar | actividad del libro | «Así es por dentro» |
| Mié | gratis | — |
| Jue | venta directa | «¿Qué cuaderno?» o «Así es por dentro» |
| Vie | actividad del libro | — |
| Sáb | afiliado (máx. 1/semana) o gratis | — |
| Dom | gratis | — |
Todo en Instagram, Facebook, TikTok y YouTube. Los días pueden moverse si el calendario del documento lo pide, manteniendo 2 de actividad, 1 de venta y 2 carruseles por semana.

### Cómo es un reel de "actividad del libro"
- El libro lo elige `rotacion.js libro AAAA-MM-DD` (punto 4). Cuenta como reel de libro.
- Gancho: una actividad gratis que se hace en casa sin comprar nada, del tema del libro. Ejemplos: Letras, "3 juegos con la letra A"; Recortar, "¿Primeras tijeras? Empieza por aquí"; Números, "Cuenta del 1 al 5 con pinzas". Etiqueta "GRATIS · ...", dibujo de la actividad, NO la portada.
- Idea 1: la actividad con el libro como material (`portada:<clave>` y sub "Con una ficha de nuestro cuaderno"). Ideas 2 y 3: la misma habilidad sin libro.
- Escena `paginas` antes del cierre solo si no pasa de 23 s.
- Cierre en Instagram y Facebook: `"boton": "Comenta LAMINA 👇 y te mando 4 láminas gratis"`. En TikTok y YouTube, el mismo vídeo; el texto manda a Instagram.
- **Transparencia (obligatorio)**: decir siempre que es nuestro ("nuestro cuaderno") en pantalla y en el texto. En TikTok, "Avisar sobre el contenido → Tu marca". Nunca presentarlo como recomendación de otra persona.
- Texto: actividad primero y, al final, "📘 La ficha es de nuestro cuaderno «<título>»." Sin precio.

### Carruseles (Jorge, 25-dic: «ve subiendo desde esta semana que entra»; le gustan los tonos pastel)
- **2 por semana** desde el 28-dic. En Instagram y Facebook como carrusel de fotos (1080×1350) y, el mismo día, en TikTok y YouTube como vídeo vertical con las mismas imágenes (`python3 carruseles/video.py <carpeta> <música> reels/carruseles/<carpeta>.mp4`, unos 21 s). Hora distinta de la del reel del día (13:00 por defecto). Con el reel, son 2 publicaciones ese día por red (el máximo).
- Tipos, alternando: (a) **«¿Qué cuaderno para tu peque?»** con todos los libros por edad (`carruseles/generar.js`), 1 cada 2–3 semanas con los libros que haya; (b) **«Así es por dentro»** de un libro (`node carruseles/por-dentro.js <clave> <carpeta>`): portada, 6 páginas reales con un texto corto que diga lo que hay en la página y cierre con edad, chips y «Comenta LIBRO». Libro por `rotacion.js libro` o el más nuevo; textos y páginas en `carruseles/por-dentro.json`. Las páginas salen de `final/Interior-*.pdf` de pequejuega-libros (`pdftoppm -r 110 -jpeg -f N -l N -singlefile`) a `carruseles/paginas/`. Si un libro aún no tiene páginas allí y la tarea no tiene ese repo, usar otro libro.
- Sin precios, para padres, sin datos inventados; los textos de las páginas describen lo que se ve en ellas (mirarlas antes). Revisar con una hoja de contacto antes de dar por bueno.
- Carpeta `carruseles/AAAA-MM-DD-tema/` (01.jpg…) + entrada en la cola con `"tipo": "carrusel"`, `"imagenes"` (lista en orden), `"archivo"` (el vídeo) y las 3 redes en `pendiente`. TikTok: aviso «Tu marca»; texto que manda a Instagram (LIBRO).
- Se mide como un tipo más (IG: visualizaciones/alcance, guardados y compartidos; TikTok/YouTube: como reels). Con n ≥ 4, se compara con los reels de venta y los de actividad del libro.

### Prueba del 11 al 24 de enero (se mide el 28-ene)
- 2 reels de actividad del libro por semana = 4.
- Sigue si su mediana en Instagram llega al menos a la MITAD de la mediana de los reels gratis de las mismas fechas y con los mismos días publicados. Referencia a 24-dic: gratis 53 (n 16), venta 3,5 (n 10) → umbral orientativo 27 (con los datos del 15-dic era 41).
- Si no llega: en Instagram, los libros solo en carruseles y mensajes. Se mide igual la venta directa en Instagram (ahora también se publica allí).
- TikTok y YouTube: comparar visualizaciones y tiempo medio con la venta directa (24-dic: TikTok venta 248 y 1,62 s, gratis 231 y 2,50 s; YouTube venta 208,5, gratis 220).

## 5. Reel de venta directa de LIBRO propio
En la ficha:
```json
"libro": "<clave>", "cta": "<cta de rotacion.js>",
"escenas": [ gancho con "dibujo": "portada:<clave>", idea 1, idea 2, idea 3, { "tipo": "paginas" }, cierre ]
```
- El color de fondo de cada escena sale solo de la portada del libro.
- Escena `paginas` ("Así es por dentro"): 3 páginas reales y 3 píldoras. Va siempre justo antes del cierre.
- El cierre depende de `cta`. Lo dice `rotacion.js`, no se elige a mano:
  - `amazon`: "Está en Amazon" + buscador con la búsqueda + "o enlace directo en Instagram @pequejuega.oficial". Solo para libros con `"comprobado": true`; `rotacion.js` ya lo respeta.
  - `libro`: `"boton": "Comenta LIBRO 👇 y te lo mando"`.
- Descripción: líneas para padres + `node tools/animado/texto-libro.js <clave> <cta> ig` (o `tiktok`) + hashtags. Sin precio.
- TikTok: "Avisar sobre el contenido → Tu marca".

## 6. Reel de AFILIADO (ideas para jugar y regalar)
- Máx. 1 por semana. Producto real de `claude/afiliados-*.md`, ya presente en la página de enlaces (comprobar con `node tools/comprobar-pagina.js ig`).
- `node tools/animado/rotacion.js afiliado AAAA-MM-DD <CATEGORIA>` → `cta`.
- En la ficha: `"afiliado": "<CATEGORIA>", "cta": "<cta>"`, `"etiqueta": "PUBLICIDAD"` en el gancho.
  - `perfil`: cierre con `frase`, sin `boton`. Sale un botón "Enlace del perfil → <categoría>".
  - `palabra`: `"boton": "Comenta <CATEGORIA> 👇 y te mando los enlaces"`. Solo RINCON, LETRAS, PINTAR, REGALOS y LLUVIA tienen automatización; `rotacion.js` ya lo respeta.
- **Nunca "busca en Amazon" en afiliados**: una compra sin nuestro enlace no da comisión.
- Si el reel menciona uno de nuestros cuadernos, va en la idea 1 (punto 3).
- Descripción: empieza por "Publicidad ·", luego `texto-libro.js <CATEGORIA> <cta> ig|tiktok`, y termina con "Como Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables."
- TikTok: "Contenido de marca" o "contenido comercial de terceros".

## 7. Reel gratis (LAMINA)
- Como hasta ahora: "GRATIS" en la etiqueta, cierre "Comenta LAMINA 👇 y te mando 4 láminas gratis".
- Estilo y orden de los puntos 2 y 3. Si sale un cuaderno ("venta suave"), el libro lo elige `rotacion.js` y va en la idea 1.

## 8. TikTok: no hay enlace en el perfil
- En TikTok el enlace siempre se manda a Instagram: "Enlace directo en nuestro Instagram @pequejuega.oficial" (lo pone `texto-libro.js ... tiktok`).
- Nunca una URL en la descripción.

## 9. Medir la prueba A/B
- Anotar `cta` en cada entrada de `tools/tiktok-semana.json` y en la tabla del documento de estado.
- Comparar solo con 4 o más reels de cada variante. Hasta entonces, no se decide nada.
- Qué comparar:
  - Libros: ventas KDP de ese libro en los 3 días siguientes, clics en la página de enlaces y DM de LIBRO (Elev8or).
  - Afiliados: clics y pedidos por tag (pequejuega-ig-21, -tt-21…) y DM de la palabra.
  - En los dos: tiempo medio y abandono antes de 3 s.
