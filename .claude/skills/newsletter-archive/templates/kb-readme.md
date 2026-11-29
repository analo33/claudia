# Base de conocimiento: newsletters

Lo que cuentan las newsletters a las que está suscrita la persona dueña del proyecto, ordenado por fuente y por tema. Se actualiza con la skill `newsletter-archive` (configuración en `projects/<slug>/skills/newsletter-archive.md`).

Para qué sirve: antes de escribir sobre un tema, mirar `temas/<tema>.md`. Son resúmenes para aprender y sacar ideas, no material para copiar. Antes de publicar un dato, comprobarlo en el estudio original.

## Cómo está organizado

| Archivo | Qué es |
|---|---|
| `<fuente>.md` | Ficha de cada newsletter: una entrada por correo, con las ideas ya resumidas y etiquetadas por tema. |
| `temas/<tema>.md` | Las ideas de todas las fuentes agrupadas por tema. Se generan con el script; no se editan a mano. |
| `temas/README.md` | Índice: ideas por tema y hasta qué fecha está procesada cada fuente. |
| `novedades.md` | Resumen de cada actualización: lo nuevo, las contradicciones y las ideas de contenido. |

Para rehacer los temas: `python3 skills/newsletter-archive/scripts/build_topics.py <carpeta>`.

## Fiabilidad de cada fuente

| Fuente | Ficha | Fiabilidad |
|---|---|---|
| (nombre) | `<fuente>.md` | Alta / media / baja, y por qué. |

## Formato de cada entrada (en las fichas)

```
## AAAA-MM-DD · Asunto del correo
[Gmail](https://mail.google.com/mail/u/0/#all/<id del hilo>)
- [tema, otro-tema] Idea clave resumida con palabras propias, con el estudio si lo cita.
- [negocio] Observación sobre formato, captación o modelo de negocio.
```

Reglas: una entrada por correo, en orden de fecha; cada idea en una viñeta con al menos una etiqueta de la lista; los correos que solo venden algo llevan una viñeta `[negocio]` o `Sin contenido útil.`; si un dato choca con otra fuente, se añade `⚠️ Contradice a <fuente, fecha>`.

## Temas (etiquetas)

Lista cerrada. Una línea por tema con este formato exacto (el script la lee): `` - `slug` — Título: qué entra. ``

- `negocio` — Modelo de negocio y formatos: captación, regalos para suscribirse, cursos, comunidades, patrocinios, herramientas de envío, tono.
