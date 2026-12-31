# Publicar sin Metricool (Instagram + Facebook + YouTube) desde el Chrome de Jorge

Decisión de Jorge (15-dic-2026): probar con 1 reel y pasar todos a publicación nativa. Primera prueba: reel del 24-dic (Trazos), programado el 15-dic. Metricool deja de usarse para publicar (sus 20/mes no limitan). TikTok sigue igual (TikTok Studio).

## 1. Instagram + Facebook — Meta Business Suite
1. Abrir `https://business.facebook.com/latest/reels_composer?asset_id=1403321696203780&business_id=1113812634837147`. Cerrar el aviso "Administrador de anuncios" (botón Cerrar) antes de nada: tapa los botones.
2. "Publicar en" ya trae **Peque Juega y pequejuega.oficial** (FB + IG). No tocar.
3. Subir el vídeo SIN abrir el selector de archivos:
   - Antes de pulsar "Añadir vídeo", ejecutar en la página:
     ```js
     const oc=HTMLInputElement.prototype.click; HTMLInputElement.prototype.click=function(){ if(this.type==='file'){ this.setAttribute('aria-label','subida-video'); this.style.cssText='display:block;position:fixed;top:0;left:0;z-index:99999'; if(!this.isConnected) document.body.appendChild(this); window.__fi=this; return;} return oc.call(this)};
     ```
   - Pulsar "Añadir vídeo" → aparece el input `subida-video` → `file_upload` con `reels/AAAA-MM-DD-tema.mp4` (máx. 3,8 MB).
4. Texto: clic en el cuadro, escribir el texto de Instagram (mismo bloque que en Metricool: `texto-libro.js <clave> <cta> ig`). Hashtags uno a uno con Escape tras cada uno; al final, clic fuera para cerrar sugerencias.
5. Siguiente → (Editar) Siguiente → en "Opciones de programación" elegir **Programar** (¡NO pulsar "Compartir" abajo: publica al momento!).
6. Fecha: clic en la fecha de Facebook → día en el calendario. Hora: clic en las HORAS y escribir solo "10" (los minutos ya son 00; si se escribe "1000" se queda en 00). Repetir para Instagram. Zona Europe/Vienna = hora de Madrid.
7. Comprobar las dos filas con zoom y pulsar **Programar** → aviso "Se ha programado el reel".

## 2. YouTube — YouTube Studio
1. Abrir `https://studio.youtube.com/channel/UC6-jpTvC-F6GhxGQD021jIg/videos/upload?d=ud` → `find` "file input" (ya existe, oculto) → `file_upload`.
2. **NUNCA pulsar Escape en este diálogo**: lo cierra y guarda el vídeo como borrador (se recupera en Contenido → Shorts → "Editar borrador").
3. Título: clic en el título (por `ref`, no por coordenadas), ctrl+a, Supr, escribir "… #shorts" (≤ 100 caracteres).
4. Descripción: clic por `ref`, ctrl+Home, escribir el texto del reel + línea en blanco (la descripción por defecto del canal, con el aviso de afiliados, queda debajo).
5. Audiencia: **"No, no está creado para niños"** (comprobar `checked`).
6. Siguiente ×3 → Visibilidad → desplegar **Programar** → fecha en el calendario (columnas L M X J V S D; comprobar el texto del campo después) → hora escribiendo "10:00" y clic fuera → Zona horaria "Hora local (GMT +0100)" → **Programar** → aviso "Se ha programado la publicación del vídeo".

## 3. TikTok — TikTok Studio
Igual que hasta ahora (documento de estado → "TIKTOK" y claude/sesion-7dic.md): `https://www.tiktok.com/tiktokstudio/upload`, file_upload, descripción `texto_tiktok` por párrafos (Escape tras @ y cada hashtag), "Programación" con fecha y hora GMT+1 (comprobar los .Picker__value antes de "Programar"), "Todo el mundo", venta de cuaderno "Avisar sobre el contenido → Tu marca", afiliado "Contenido de marca". Comprobar que aparece en Publicaciones.

## 4. Cola de publicación (desde el 15-dic)
- `tools/cola-publicacion.json` es la lista de TODO lo que hay que programar. Una entrada por reel: fecha, hora, archivo, texto_ig (IG, FB y descripción de YouTube), youtube_titulo, texto_tiktok, aviso_tiktok y `redes` = {meta, youtube, tiktok} con estado `pendiente` / `programado` / `metricool` (ya programado allí) / `caducado` (la hora pasó sin programar).
- La tarea semanal (en la nube) AÑADE entradas en `pendiente`. La tarea manual "programar publicaciones" (la lanza Jorge con su PC encendido) programa todo lo `pendiente` con fecha futura y lo marca `programado` (con id de YouTube), commit y push tras cada reel.
- `tools/publicacion-nativa.json` queda como registro histórico de la primera prueba.

## 5. Después
- Medir a las 48 h y 7 días en Meta Business Suite → Insights → Contenido y YouTube Studio, y comparar con los reels del mismo tipo publicados por Metricool (n ≥ 4 por tipo antes de concluir).

## 6. Lecciones de la ejecución del 15-dic (27 programaciones, sin errores de fecha)
- **Meta**: la fecha se puede ESCRIBIR (triple clic en la fecha, ctrl+a, `25/12/2026`, Tab) y la hora también (clic en horas → `16`, clic en minutos → `00`); los minutos NO vienen siempre en 00. El texto completo se escribe de una vez, con un espacio al final (cierra las sugerencias). Tras el 2.º "Siguiente" el botón de abajo pasa a ser "Compartir" en el mismo sitio: no volver a pulsarlo hasta elegir "Programar" arriba. Cerrar el aviso "Se ha programado el reel" antes de abrir el siguiente.
- **YouTube**: en la descripción NO escribir delante del texto por defecto (el último hashtag o la primera palabra se mezclan): ctrl+a, Supr y escribir todo, incluido el texto fijo del canal. La fecha se escribe en el calendario (`25 dic 2026` + Enter). Comprobar la hora: una vez se quedó en 0:00. Puede salir "Aún estamos comprobando tu contenido" → "Entendido" y entonces sí se programa.
- **TikTok**: el calendario llega a 30 días. La lista de Publicaciones puede tardar unos segundos en mostrar el último programado: recargar antes de repetir (evita duplicados).
- Medición: `python3 tools/analisis-nativo.py AAAA-MM-DD` cruza palabras × rendimiento desde `data/nativo-AAAA-MM-DD-videos.csv`.

## 7. Vídeos de más de 10 MB (vídeo largo mensual) — truco del 24-dic
La subida de archivos de Claude en Chrome admite como máximo ~10 MB por llamada. Para el largo (61 MB):
1. `split -b 9000000 -d reels/largos/AAAA-MM-recopilacion.mp4 partes-largo/p` (en el directorio de trabajo; no subir al repo).
2. En YouTube Studio → Contenido (sin `?d=ud`), crear con JS 7 `<input type=file class=pj-parte>` visibles, `file_upload` de cada parte en su input, **una llamada por parte**.
3. JS: `new File([new Blob(partes,{type:'video/mp4'})], 'nombre.mp4', {type:'video/mp4'})` y comprobar el SHA-256 con `crypto.subtle.digest` frente a `sha256sum`.
4. Crear → Subir vídeos (sin recargar la página) → al input del diálogo: `DataTransfer` con el File + evento `change`. Después, igual que el punto 2 (título, descripción, no creado para niños, Programar).

## 8. Carruseles (desde el 29-dic; entradas con `"tipo": "carrusel"` en la cola)
- **Instagram + Facebook**: en Meta Business Suite, **Crear publicación** (NO el compositor de reels). «Publicar en» Peque Juega + pequejuega.oficial. «Añadir foto» → subir las imágenes de `imagenes` EN ORDEN (01, 02…; mismo truco del input del punto 1.3; file_upload admite varias rutas, ~10 MB por llamada y cada imagen pesa ~0,1 MB). Comprobar que la vista previa de Instagram sale como carrusel con todas. Texto `texto_ig`. Programar (NUNCA «Publicar» ni «Compartir»), fecha y hora en las dos filas.
- **YouTube y TikTok**: el vídeo de `archivo` (reels/carruseles/…) igual que un reel (puntos 2 y 3). YouTube: no creado para niños. TikTok: «Tu marca».
- La primera vez es una prueba: si Meta Business Suite no deja hacer carrusel con varias fotos en Instagram, programar la parte que sí funcione, dejar esa red en `pendiente` y anotar qué pasó aquí.

### Lecciones del 25-dic (primeros carruseles, 4 × 3 redes, sin errores finales)
- **Meta, carrusel**: `business.facebook.com/latest/composer?asset_id=…&business_id=…` (Crear publicación). Mismo truco del input → «Añadir foto o vídeo» → `file_upload` con las 8 rutas en una llamada (entran en orden). Texto en el cuadro «Texto» por `ref`. Programar = interruptor «Definir fecha y hora» (abajo) → fecha escrita `29/12/2026` + Tab y hora en dos clics (horas, minutos) en las filas de Facebook e Instagram → botón «Programar» → «Quizá más tarde» en el aviso de promocionar. Se comprueba en el Planificador (13:00 Facebook + 13:00 Instagram).
- **YouTube**: pulsar «Siguiente» de uno en uno por JS (`ytcp-uploads-dialog #next-button`) con 2 s entre clics; en «Visibilidad» el botón de abajo pasa a «Guardar» (guarda como privado). Fecha: abrir el desplegable y escribir en «Introduce la fecha» (`2 ene 2027` + Enter); hora: ctrl+a, `13:00`, Enter; zona «Hora local ((GMT +0100))»; `#done-button` → «Entendido» → aviso con el enlace del Short. Si se guardó como privado: Detalles del vídeo → Visibilidad → Programar → Hecho → Guardar.
- **TikTok**: el calendario empieza en el mes actual; para enero, flecha «>» del calendario y clic en el día. Hora y minutos por JS (`.TimePicker__column`) y comprobar `.Picker__value`. «Mostrar más» → «Avisar sobre el contenido» → «Tu marca».

### Lecciones del 31-dic (lote 11–17 ene, 27 programaciones, sin errores)
- **YouTube**: título y descripción por JS (`document.execCommand('selectAll'/'delete'/'insertText'/'insertLineBreak')` en los `#textbox` del diálogo) y comprobar `innerText`. «No creado para niños»: `tp-yt-paper-radio-button[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]`. Siguiente ×3 por JS, `#second-container-expand-button` para abrir «Programar», `#datepicker-trigger`, luego foco por JS en el input de fecha (`12 ene 2027` + Enter) y en el de hora (`20:00` + Enter). El aviso final puede decir «Se ha programado», «Se ha publicado el vídeo» o «se configurará como público el…»: en los tres casos quedó PROGRAMADO (comprobar en Contenido). A veces sale «Aún estamos comprobando tu contenido» → «Entendido».
- **TikTok**: descripción con foco por JS en `.public-DraftEditor-content` + ctrl+a, Supr y escribir por partes (Escape tras @ y cada hashtag). Aviso: «Mostrar más» → interruptor «Avisar sobre el contenido de la publicación» → marcar la casilla `input[type=checkbox]` de la fila «Tu marca» / «Contenido de marca» (clic en el texto NO la marca). Con «Contenido de marca» tarda más en volver a Publicaciones.
- **Meta, reels**: tras Siguiente ×2 (esperar a que deje de estar deshabilitado), pulsar la opción «Programar» por JS SOLO si hay exactamente un botón «Programar» en pantalla (el de abajo dice «Compartir»). Fechas en (210, 301/377), horas en (361/385, 301/377) con la ventana de 1123×492. La fecha se comprueba en el `value` del input («12 de enero de 2027»).
