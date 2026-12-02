---
stage: idea
updated: 2026-11-30
owner: Ana
---

# Status

<!-- Rewrite this whole file when the state changes. Finished items leave this file: they go to decisions.md or the daily log. -->

## Now

Proyecto online de longevidad con base médica para mujeres de 45-60 años: fuerza, energía y envejecer con autonomía. El público está concretado y redactado en `audience.md` (propuesta del 2026-11-29; al principio va la versión para usar tal cual, con un «Esto es para ti si…» para la web): mujeres activas pero sin experiencia en fuerza, que notan que pierden fuerza y energía; no es una cuenta de menopausia ni de hormonas. Ejes por orden: músculo y sarcopenia (el principal), nutrición, hueso y osteopenia, energía y autonomía; las hormonas solo como explicación, y el biohacking, con lupa, como tema transversal (decisión del 2026-11-29). Objetivo: 300 €/mes en 12 meses con 3-4 h/semana. Plan en tres fases, una detrás de otra:

1. **Meses 1-3, newsletter + web.** Arranca con la serie de creatina. Un envío cada 2 semanas. Para pasar de fase: 6 envíos y 100 suscriptoras.
2. **Meses 4-6, calculadora gratuita** para captar suscriptoras y añadir la afiliación selectiva (nada de Amazon). Para pasar de fase: 300-500 suscriptoras.
3. **Meses 7-12, guía o minicurso propio**, con el tema que más pidan las lectoras.

Desde el 2026-11-22 la carpeta se llama `longevidad` y está ordenada para ir guardando material: `ideas.md` (banco de ideas), `contenidos/<tema>/` (fuentes y piezas de cada tema) y `fuentes/` (libros, cursos y newsletters).

Material guardado:

- `attia-for-women.md`: el marco de Peter Attia contado en femenino en 9 partes (objetivo, lista de los 80, riesgos, ejercicio, nutrición, sueño, emociones, suplementos y revisiones), con una propuesta de orden para los 6 envíos de la fase 1.
- `competitor-audiences.md`: a quién escribe cada una de las 6 newsletters de referencia, qué temas no coge cada una y el territorio que queda libre (cansancio, equilibrio, creatina, hueso, fuerza desde cero, España y voz propia), y el hueco de público que dejan (mujeres de 45-60, en español, con firma médica, práctico y sin centrarse en hormonas). Sin comprobar aún la competencia en español.
- `contenidos/creatina/`:
  - Para el primer envío: `newsletter-creatina-primer-envio.md` (candidata 1) y `newsletter-creatina-49-mujeres-wang-2024.md` (candidata 2, solo Wang 2024).
  - Otras piezas: el artículo «Creatina sin cuentos» (`articulo-creatina-mitos.md`, sacado del vídeo de Vonda Wright del 26-11-2026) y la newsletter de dosis «Creatina: cuánta, cuándo y cómo» (`newsletter-creatina-dosis-mujer.md`).
  - Fuentes comprobadas: Smith-Ryan 2021 (PDF completo, texto completo en Markdown y ficha; la pagó un fabricante de creatina y se contradice en el hueso) con sus 20 ideas (`ideas-smith-ryan-2021.md`); las 12 dudas de Antonio 2021; la revisión de seguridad en mujeres de 2020; los metaanálisis de 2023-2026; la moda de subir la dosis a 10-20 g (el músculo se llena con 5 g; lo del cerebro es una hipótesis); Wang 2024 (PDF completo, texto completo en Markdown y ficha); y los 5 estudios de PubMed sobre creatina en mujeres de 40-60 (`fuente-pubmed-creatina-mujeres-40-60.md`).
  - Otros: la idea de app de creatina pensada para mujeres (`idea-app-creatrack.md`, con 8 apps de la competencia), el artículo de Attia sobre creatina y depresión y 3 guiones de reel (`reels-creatina-depresion.md`).
- `contenidos/proteina/`: la ficha del vídeo de Vonda Wright sobre proteína y creatina (26-11-2026), con lo que dice frente a 16 fuentes comprobadas, y el artículo «Tu músculo pasa hambre por la mañana» (`articulo-proteina-desayuno.md`). Postura del proyecto: 1,2-1,6 g de proteína por kilo de peso saludable, unos 25-30 g por comida; el desayuno español (unos 10 g) es el punto débil, y el yogur griego de aquí solo lleva 4,2 g por 100 g (OCU, 2026).
- `contenidos/hueso/`: la guía de hueso de la Dra. Vonda Wright, traducida y con notas críticas, y la ficha del estudio LIFTMOR (`fuente-watson-liftmor.md`).
- `contenidos/fuerza/miniarticulos-fuerza-attia.md`: 35 temas de miniartículo para mujeres sacados de la guía premium de fuerza de Attia (29-10-2026). Cada uno lleva el dato, el estudio que hay que comprobar y qué puede hacer la lectora esa semana, y se indica cómo encajan en los 6 primeros envíos. Avisa de lo que choca con la base (proteína, series descendentes) y de que la traducción que pegó Ana es automática y tiene errores.
- `contenidos/hyrox/diario-hyrox.md`: el diario de HYROX de Ana, para contar en primera persona lo que hace y lo que nota sin recomendar HYROX a las lectoras (decisión del 2026-11-29). Primera entrada: su primer HYROX, en Zaragoza el 28-11-2026 (individual, 1:40), con cinco ideas para la lectora y las fuentes sobre rampas y magnesio comprobadas.
- `fuentes/newsletters/`: base de conocimiento con todo lo que han enviado las 6 newsletters de referencia desde la suscripción (315 correos, 1.396 ideas en 22 temas). Antes de escribir sobre un tema, mirar `fuentes/newsletters/temas/<tema>.md`. Se actualiza sola cada lunes a las 9:12 con la tarea programada `newsletter-archive-semanal` (solo si la app de Claude está abierta), y el resumen de cada semana queda en `fuentes/newsletters/novedades.md`.

Lo que la base aporta a los temas del proyecto (detalle y fuentes en `fuentes/newsletters/novedades.md`):

- **Fuerza y hueso en la menopausia:** el hueso necesita cargas altas e impacto, no mancuernas de 1 kg, y levantar peso no obliga a sacrificar el suelo pélvico.
- **Envejecer con autonomía:** la fragilidad se revierte con ejercicio incluso a edades muy avanzadas; la prueba de la silla (30 segundos) y la velocidad al caminar miden la forma física de forma sencilla, útil para la calculadora de la fase 2.
- **Proteína:** en mujeres de 40-77 años que hacían pesas, 0,8 g por kg dio el mismo músculo que 1,6-2,2 g; no dar una cifra alta como indiscutible.
- **Corazón:** la aterosclerosis empieza mucho antes de los 40; la prevención no puede esperar.
- **Creatina (primera serie):** pruebas en músculo y cerebro, pero no mejoró la densidad ósea en posmenopáusicas en 2 años, y las gominolas apenas llevan creatina.

## Next steps

- [ ] Pasar a Brújula las notas o el material del máster Método Cronos (el de Borja) para guardarlo en `fuentes/` y usarlo en los ejes de sarcopenia, nutrición y hueso.
- [ ] Leer el público redactado (al principio de `audience.md`) y corregir lo marcado [supuesto]; después, contrastarla con 5 mujeres de tu entorno (tres preguntas, 15 minutos cada una) y apuntar sus frases tal cual.
- [ ] Elegir la newsletter del primer envío de creatina. La candidata es `newsletter-creatina-primer-envio.md` (repasa los tres metaanálisis, incluido el de después de la menopausia); la alternativa es `newsletter-creatina-49-mujeres-wang-2024.md` (un solo estudio, muy buena para leer cifras). Propuesta: la primera, y la de Wang como segundo envío. Terminarla en una sola sesión, porque dos sesiones sobre el mismo archivo se pisan.
- [ ] Revisar la newsletter de dosis «Creatina: cuánta, cuándo y cómo» (`newsletter-creatina-dosis-mujer.md`), ya pasada por humanizer. Puede ir después del primer envío y de «Creatina sin cuentos».
- [ ] Revisar los dos artículos sacados del vídeo de Vonda Wright (`articulo-proteina-desayuno.md` y `articulo-creatina-mitos.md`, ya pasados por humanizer): completar el hueco con tu desayuno real, confirmar la frase sobre tu experiencia con la creatina y decidir si van a la web o como envíos de la newsletter.
- [ ] Elegir las ideas de creatina que se escriben. Hay 20 de Smith-Ryan (`ideas-smith-ryan-2021.md`) y varias más en `ideas.md`. Propuesta de orden: menopausia y músculo, guía de dosis (ya escrita), artrosis de rodilla y parones (encaja con el diario de HYROX).
- [ ] Revisar la primera entrada del diario de HYROX (`contenidos/hyrox/diario-hyrox.md`): elegir la primera pieza (propuesta: el reel «Mi primer HYROX a los 49»). Brújula convierte el diario en una sección corta de la newsletter, reels y stories (decidido el 2026-11-29).
- [ ] Revisar los 3 reels de creatina y depresión (`contenidos/creatina/reels-creatina-depresion.md`) y grabar el primero.
- [ ] Elegir los primeros miniartículos de fuerza (`contenidos/fuerza/miniarticulos-fuerza-attia.md`; propuesta: el bote que no se abre, la osteopenia y el «día de glúteo») y comprobar sus datos en los estudios originales.
- [ ] Decidir si la newsletter va firmada con su nombre (recomendado) o con un nombre propio. En prueba: «Ana» y debajo «Dra. Ana López» (configuración de `pau-style` en `skills/pau-style.md`).
- [ ] Elegir la herramienta para la newsletter (las fuentes usan Klaviyo, beehiiv, Bento y Flodesk; ver `fuentes/newsletters/novedades.md`).
- [ ] Leer cada lunes `fuentes/newsletters/novedades.md` y pasar a `ideas.md` las ideas de contenido que interesen.
- [ ] Configurar la privacidad de Instagram (@dra.analopeznavarro): quitarlo del Centro de cuentas, poner correo y teléfono propios, no subir contactos y desactivar «Sugerir cuenta a otros».
- [ ] Redirigir dranalopez.com a draanalopez.com (cuando la web esté montada).
- [ ] Pasar a `fuentes/` los capítulos del libro de Peter Attia que están en PDF.
- [ ] Descargar el material adjunto del curso FISSAC "Batería biológica" y pasárselo a Brújula para guardarlo en `fuentes/`.
- [ ] Decidir si se lanza el reto de 30 días de creatina y fuerza (después de los primeros envíos de la newsletter).
- [ ] Aparcado: elegir nombre para la app de creatina (favorito: Créatela) y comprobarlo en la OEPM y la EUIPO. Solo si el reto funciona.

## Active initiatives

<!-- Work with a finish line: name, goal, deadline, state. Delete when done. -->

- **Fase 1, newsletter + web:** 6 envíos y 100 suscriptoras. Estado: borradores de creatina listos para revisar; falta elegir el primer envío, el nombre y la herramienta.
- **Curso FISSAC "Batería biológica":** verlo y extraer notas antes de que caduque el acceso (aprox. septiembre de 2027; confirmar la fecha exacta). Estado: sin empezar.

## Blockers

(none)

## Metrics that matter (optional)

- Suscriptoras de la newsletter.
- Envíos publicados.
- Reels publicados.
