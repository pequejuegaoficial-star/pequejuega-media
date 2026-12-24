# Guía de reels de Peque Juega (manda sobre cualquier instrucción anterior)

Versión del 8-dic-2026, aprobada por Jorge en el chat del 8-dic. La sigue la tarea semanal y cualquier chat que haga reels. Detalle técnico del motor: `README.md` (esta misma carpeta).

## 1. Reglas de siempre (no cambian)
- Para PADRES, nunca para niños. YouTube madeForKids = false. Sin caras de niños reales. Sin cifras ni datos inventados. Sin precios ni "€" en pantalla.
- Español neutro (lista de vocabulario del documento de estado). Música original del motor, de un estilo distinto según lo que enseña el reel (Jorge, 16-dic): la elige sola `musica-estilo.js`; no repetir el estilo del reel anterior.
- Retención: `"ganchoSinEntrada": true` y `"ritmoRapido": true`; titular del gancho visible en el fotograma 0, máx. 7 palabras, 2–3 palabras resaltadas; un cambio visual cada 1,5 s como máximo; 16–20 s (23 s los de libro con escena de páginas).
- Gancho + 3 ideas + cierre. `gancho_tipo` según el calendario del test de ganchos.
- Revisión obligatoria con `--fotos` antes de renderizar, mirando la tira.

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

## 4b. Mezcla de contenidos con 1 libro nuevo por semana (Jorge, 24-dic)
- Desde el lote del 11-ene-2027: **1 de cada 2 reels es de venta de un libro propio** (venta → otro → venta → otro). Sustituye al máximo anterior de 2 de venta por semana.
- Los demás: gratis (LAMINA) y como máximo 1 de afiliado por semana.
- **Publicación o carrusel con todos los libros**, para variar: portadas reales de los libros en venta, sin precios y para padres. En Instagram y Facebook. Se prepara y se enseña a Jorge antes de publicar el primero.
- Medir por tipo (venta / gratis / carrusel). Dato de partida (15-dic, mediana de visualizaciones): Instagram gratis 82, venta 14,5; TikTok gratis 220, venta 248. Con 4 o más piezas de cada tipo, revisar la proporción con datos.

## 5. Reel de venta de LIBRO propio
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
