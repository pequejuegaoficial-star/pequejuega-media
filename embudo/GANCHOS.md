# Ganchos psicológicos — Peque Juega (test desde dic-2026)

Objetivo (Jorge, 23-nov): "ir probando para conseguir ventas con ganchos psicológicos y viendo lo que más gusta o lo que más se queda la gente".

El gancho es el titular del fotograma 0 (máx. 7 palabras, 2–3 resaltadas). En los reels que no son de venta, la palabra GRATIS va SIEMPRE en la etiqueta de arriba (`"etiqueta": "GRATIS · …"`), así el "gratis" es constante y lo que se prueba es el tipo de gancho. Cada ficha lleva `"gancho_tipo"` con uno de estos valores (y se copia en `data/reels-medicion.csv`).

| Tipo (`gancho_tipo`) | Palanca psicológica | Ejemplos (español neutro) |
|---|---|---|
| gratis (control) | Reciprocidad: recibir algo sin pagar | "3 juegos *gratis* para esta tarde" |
| problema | Identificación: "eso me pasa a mí" | "¿Llueve y tu peque *no para*?" · "¿Pide la tablet *otra vez*?" |
| número/tiempo | Facilidad concreta: poco esfuerzo, resultado claro | "*5 minutos*, 1 caja, 3 juegos" · "Maracas caseras en *5 minutos*" |
| resultado | Aspiración: imaginar el después | "Una tarde *tranquila* sin pantallas" |
| contrario | Romper el patrón: lo inesperado | "*No tires* los rollos de papel" · "Guarda esa caja: *no es basura*" |
| curiosidad | Brecha de información (se resuelve en el vídeo) | "El juego que solo necesita *una cuchara*" · "¿Para qué sirve *una pinza*?" |
| urgencia de calendario | Fecha real que se acerca (nunca escasez inventada) | "Faltan *24 días* para Navidad" · "Plan para *este sábado*" |
| pregunta reto | Participación: invita a comentar | "¿Tu peque aguanta *10 segundos* quieto?" |

## Prohibido (aunque "funcione")
- Prueba social inventada ("miles de padres ya…"), cifras o estudios que no tengamos.
- Escasez o descuentos falsos ("últimas unidades", "solo hoy").
- Miedo o culpa sobre el desarrollo o la salud de los niños ("si no haces esto, tu hijo…"), afirmaciones médicas.
- Clickbait que el vídeo no cumple: la promesa del gancho se entrega en las ideas.
- Hablar a los niños: siempre a los padres.

## Cómo se mide
- Métrica principal del gancho: % que se va antes de 3 s (Instagram IGRE30; cuanto más bajo, mejor) y tiempo medio visto (IGRE24; TikTok tiempo medio).
- Secundaria (lo que vende): comentarios (LAMINA/LIBRO), guardados, compartidos, clics de afiliado.
- Resumen por tipo en `data/test-horas-dias.xlsx` → hoja Resumen → "Por tipo de GANCHO".
- Regla gradual (la aplica la tarea de los lunes): con n ≥ 3 por tipo, el tipo con peor abandono (≥ 5 puntos peor que la mediana del resto) sale de la rotación y entra uno nuevo o una variante del mejor; un solo cambio por semana. Los tipos que ganen con n ≥ 5 pasan a usarse en la mitad de los reels, y la otra mitad sigue probando.
- TikTok acelera el test sin gastar cupo: cada reedición usa un tipo de gancho distinto al del original.

## Punto de partida (Instagram, reels hasta el 22-nov, etiquetados a posteriori)
| Tipo | n | Mediana visualizaciones | Mediana abandono < 3 s |
|---|---|---|---|
| número/tiempo | 4 | 108 | 66,2 % |
| problema | 5 (2 son de venta) | 76 | 74,0 % |
| resultado | 2 | 81 | 79,3 % |
| contrario | 1 | 38 | 69,4 % |
| gratis | 1 | 84 | 65,8 % |
Muestra insuficiente en todos: es solo el punto de partida.

## Resultados (se actualiza cada lunes)
| Fecha | Datos (Instagram, acumulado) | Decisión |
|---|---|---|
| 30-nov | n por tipo: problema 7, número/tiempo 5, resultado 3, gratis 2, contrario 1 (18 reels hasta el 29-nov). Abandono < 3 s (mediana): número/tiempo 67,3 % · problema 68,9 % · resultado 73,3 % · gratis 76,7 % · contrario 69,4 %. Tiempo medio: problema 3,7 s · gratis 3,4 s · número/tiempo 3,2 s · resultado 2,6 s. TikTok (TikTok Studio, 25–28 nov, todos "gratis"): 195–232 visualizaciones, tiempo medio 2–3 s. | SIN CAMBIOS. Resultado es el peor, pero solo 4,4 puntos sobre la mediana del resto (regla: ≥ 5). Número/tiempo tiene el mejor abandono con n = 5 pero peor tiempo medio que problema → no "gana". Ojo: los reels del 24 al 29-nov tienen 1–17 visualizaciones en Instagram y sus % no son fiables. |
| 7-dic | n por tipo (Instagram, 24 reels medibles hasta el 5-dic): problema 8, número/tiempo 6, gratis 4, resultado 3, contrario/curiosidad/urgencia 1. Abandono < 3 s (mediana, todos): número/tiempo 67,0 % · problema 71,5 % · resultado 71,7 % · gratis 82,2 %. Solo reels con ≥ 20 visualizaciones: número/tiempo 66,7 % (n 5) · problema 71,5 % (n 6) · resultado 71,7 % (n 3) · gratis 71,4 % (n 2). Tiempo medio: número/tiempo 3,7 s (4,1 s con ≥ 20 vis.) · problema 3,6 s · gratis 3,0 s · resultado 2,9 s. TikTok (TikTok Studio, tiempo medio en s enteros): gratis 3·2·3 · problema 1·1·2 · número/tiempo 1·2. | CAMBIO: NÚMERO/TIEMPO GANA (n ≥ 5, mejor abandono y mejor tiempo medio en Instagram) → pasa a la mitad de los reels: 10, 14, 21 y 22-dic cambian a número/tiempo (17-dic ya lo era) = 5 de los 12 que quedan en diciembre. La otra mitad sigue probando urgencia, pregunta reto, curiosidad, contrario y gratis (control). Ninguno sale: "gratis" sale 11,6 puntos peor con todos los reels, pero por reels de 1–5 visualizaciones (sin distribución) y es el control; con ≥ 20 visualizaciones solo tiene n = 2. Ojo: en TikTok número/tiempo no destaca (1–2 s). |
