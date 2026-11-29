# Decisions · Proyecto digital

Append-only. Decisions that affect only this project. Cross-project decisions go to `decisions/log.md`.

Format: `[YYYY-MM-DD] DECISION: ... | WHY: ... | CONTEXT: ...`

---
[2026-11-12] DECISION: Aplazar Examine Premium y su prueba gratis de 7 días | WHY: primero aprovechar los correos gratuitos y lo ya comprado | CONTEXT: activar la prueba cuando haya idea elegida y una semana para exprimirla
[2026-11-12] DECISION: El material de pago (libros, cursos, zonas premium) se usa solo para aprender y sacar ideas | WHY: derechos de autor y marca propia | CONTEXT: el contenido publicado será siempre de Ana
[2026-11-16] DECISION: El proyecto digital es longevidad con base médica, en tres fases y en este orden: newsletter + web (con afiliación selectiva, nunca una web de afiliación de Amazon) → calculadora gratuita para captar suscriptoras → guía o minicurso propio | WHY: tres piezas de un solo proyecto, que caben en 3-4 h/semana si van una detrás de otra; evita dispersarse | CONTEXT: cada fase empieza solo al cumplir el objetivo de la anterior; la creatina es la primera serie de contenido; sustituye a "elegir una idea entre 3 candidatas"
[2026-11-16] DECISION: Público inicial: mujeres de 45-60 años | WHY: audiencia más definida y cercana a Ana | CONTEXT: no cierra la puerta a ampliar después a adultos de 40-70
[2026-11-16] DECISION: Marca principal "Dra. Ana López": web en draanalopez.com (dranalopez.com redirige) e Instagram @dra.analopeznavarro, separado del perfil personal | WHY: los médicos referentes usan su nombre; la credibilidad médica es el valor diferencial | CONTEXT: una marca con nombre propio se valora en la fase 3 (guía o curso); Longevitum queda como reserva (.com ocupado)
[2026-11-22] DECISION: La carpeta del proyecto pasa de `digital-project` a `longevidad`, con `ideas.md`, `contenidos/<tema>/` y `fuentes/` | WHY: Ana quiere un sitio fijo donde ir guardando información para crear material, contenidos e ideas sobre mujeres, fuerza, energía y longevidad | CONTEXT: la pieza de creatina pasa de `outputs/creatina-mujeres/` a `contenidos/creatina/`; los logs antiguos siguen diciendo digital-project
[2026-11-29] DECISION: Las 6 newsletters de referencia se guardan como base de conocimiento en `fuentes/newsletters/` (una ficha por fuente, ideas por tema y novedades semanales) y se actualizan cada lunes con la skill `newsletter-archive` | WHY: Ana quiere usar lo que envían desde que está suscrita como base para crear contenido, y que se mantenga al día sola | CONTEXT: carga inicial de 315 correos; la tarea programada `newsletter-archive-semanal` corre los lunes a las 9:12 solo si la app está abierta; solo resúmenes con palabras propias, nada copiado (decisión del 2026-11-12)
