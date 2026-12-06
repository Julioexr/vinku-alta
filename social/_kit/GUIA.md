# Kit de redes de Vinku

Lo usa la tarea semanal «Vinku: posts de la semana» (cada lunes) y cualquiera que prepare posts a mano.

## Formato

- Post: 1080 × 1350 px (4:5). Historia/destacada: 1080 × 1920 px.
- Cada post es un `.html` con un único `<div>` con ancho y alto fijos en su estilo, sin scripts ni imágenes externas. Copia la estructura de `ejemplos/` y cambia textos y datos. Mira el PNG antes de darlo por bueno.
- `python3 render.py <carpeta>` genera los PNG y avisa si algún texto se sale del lienzo (si pasa, acorta el texto; no bajes el tamaño de letra). Una maqueta de móvil que se corta abajo a propósito se marca con `data-bleed`.

## Sistema visual

| Uso | Color |
|---|---|
| Fondo principal (azul petróleo) | `#1E5470` |
| Fondo claro (crema) | `#FBF6EF` · tarjetas `#FFFFFF` con borde `#E6D9C8` |
| Acento (terracota) | `#C4532F` · claro `#E0714B` · rosado sobre azul `#F6DDD2` |
| Texto oscuro / secundario | `#2A211B` / `#6B5E53` |
| Verde «bien» | `#4E6830` · chip neutro `#F1DFC8` |

- Titulares: Fraunces 600, 72–84 px, con la segunda mitad en cursiva 500 y color `#F6DDD2` (sobre azul) o `#C4532F` (sobre crema).
- Texto: DM Sans 400–700. Etiqueta superior en mayúsculas, 26 px, 700, espaciado 3 px.
- **Logo: solo el actual (v2), los dos eslabones que forman una V + «vinku»**, copiado tal cual de `logo/vinku-logo-horizontal.svg` (sobre fondo claro) o `logo/vinku-logo-horizontal-claro.svg` (sobre el azul `#1E5470`), unos 52–64 px de alto, arriba. Está en `ejemplos/01-portada.html`, `02-hoy.html` y `09-caja.html`. **Nunca** los dos círculos/anillos ni «vinku» escrito en Fraunces: es el logo antiguo.
- Si se enseña una pantalla del panel, lleva el chip «Datos de ejemplo» y nombres inventados.

## Voz

- Tú a tú, frases cortas, beneficios concretos de un negocio real (peluquería, restaurante, taller, tienda, almacén, clínica…). Nada de jerga técnica ni «IA» como reclamo vacío.
- Frases que sí: «Funciona con la caja que ya tienes: no tienes que cambiar tu TPV.» · «Te lo dejamos montado con tus datos.» · «Pide una demo en vinku.es» · «Soporte por WhatsApp en 24 h laborables» · «Sin permanencia».
- Nunca: «Hablas siempre con Julio», «hablas conmigo» ni prometer que siempre atiende una persona (vendemos asistentes de IA y de voz), «para los 5 primeros clientes», «compatible con tu TPV», «Castellón», «negocios locales», precios inventados, promesas de resultados («duplica tus ventas»), testimonios o clientes inventados, nombres de clientes reales, «factura» para partes de trabajo.
- Posicionamiento nacional: negocios de toda España.
- Pie: 2–4 frases + llamada a la acción suave + 3 hashtags del nicho + los comunes `#software #pymes #autonomos #negocios #automatizacion #vinku`.

## Formato «anuncio de servicios»

`ejemplos/anuncio-servicios.html`: fondo azul, logo claro, titular grande, 6 tarjetas con icono (lo que hace Vinku), una frase de confianza y un solo botón de acción («Diagnóstico gratis»). Sirve como post fijado, como historia (recolocando a 1080 × 1920) o como base para anuncios cuando se reactiven. Un único botón, nunca años de experiencia ni cifras que no podamos demostrar.

## Ideas de contenido (rotar)

1. Una pantalla del panel por nicho (Hoy, sala del restaurante, agenda de la peluquería, presupuesto del taller, stock de la tienda, picking del almacén, fichaje del equipo).
2. Un problema cotidiano y cómo se resuelve («WhatsApp a las 23:47»).
3. Preguntas frecuentes («¿Tengo que cambiar de caja?», «¿Y si no me sirve?» → «Te lo dejo montado y, si no te sirve, lo dejas»).
4. Cómo trabajamos: visita en persona, montaje con sus datos, soporte por WhatsApp en 24 h laborables.

Ver la serie publicada en `../2026-12-serie-panel/` para no repetir.

## Reel semanal (vídeo 9:16)

- Plantilla: `reel/ejemplo-2347.html` (1080 × 1920, 16 s). Cada elemento animado lleva `data-in` (segundo en que entra), `data-out` (opcional) y `data-anim` (`up`, `fade`, `pop`, `left`); la duración va en `<body data-duration>`. Ábrela en el navegador para verla en movimiento.
- Grabar: `python3 reel/render_reel.py reel/<nombre>.html social/<semana>/reel.mp4` (30 fps, H.264, sin audio; la música se elige en Instagram al aprobarlo si se quiere).
- Guion: gancho en los 2 primeros segundos (una escena real: «Son las 23:47»), la pantalla del panel haciendo el trabajo y cierre con logo, «Pide una demo en vinku.es» y «Te lo dejamos funcionando». 12–20 s.
- Zonas seguras: nada importante en los 250 px de arriba, los 420 px de abajo ni los 140 px de la derecha.
- Si algún vídeo lleva avatar o voz hechos con IA que parezcan una persona real, se marca como contenido de IA (`isAiGenerated: true` en Metricool y «Vídeo hecho con IA» en el texto).

## Historias y Facebook

Metricool no tiene la opción de Meta Business Suite «compartir también en historias»: cada historia es una publicación aparte.

- Cada post va a **Instagram y a la página de Facebook** (providers instagram + facebook, tipo POST en los dos). El reel, tipo REEL en los dos.
- Cada post lleva **su historia a la misma hora** (tipo STORY en Instagram y Facebook, sin texto).
- Formato de historia: 1080×1920, fondo crema, logo v2 arriba, la imagen del post en el centro y «Pide tu demo en vinku.es» abajo. Nada importante en los 250 px de arriba y de abajo (los tapa la app). Modelo: `social/2026-12-serie-panel/historias/`.
