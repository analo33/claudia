# Base de conocimiento: newsletters

Lo que cuentan las newsletters a las que Ana está suscrita, ordenado por fuente y por tema. Se actualiza cada semana con la skill `newsletter-archive` (configuración en `projects/longevidad/skills/newsletter-archive.md`).

Para qué sirve: antes de escribir sobre un tema, mirar `temas/<tema>.md` para ver qué dicen las fuentes, con fecha y enlace al correo. No es material para copiar: el material de pago y las newsletters son para aprender y sacar ideas, y lo que se publica es siempre de Ana (decisión del 2026-11-12). Antes de publicar un dato, comprobarlo en el estudio original (PubMed).

## Cómo está organizado

| Archivo | Qué es |
|---|---|
| `<fuente>.md` | Ficha de cada newsletter: una entrada por correo, con las ideas clave ya resumidas en español y etiquetadas por tema. Es lo que se escribe a mano. |
| `temas/<tema>.md` | Las ideas de todas las fuentes agrupadas por tema, de la más reciente a la más antigua. Se generan con el script; no se editan a mano. |
| `temas/README.md` | Índice: cuántas ideas hay de cada tema y hasta qué fecha está procesada cada fuente. |
| `novedades.md` | Resumen de cada actualización semanal: lo nuevo, lo que contradice lo que ya había e ideas de contenido. |

Para rehacer los temas después de tocar una ficha:

```
python3 skills/newsletter-archive/scripts/build_topics.py projects/longevidad/fuentes/newsletters
```

## Fiabilidad de cada fuente

| Fuente | Ficha | Fiabilidad |
|---|---|---|
| Peter Attia, M.D. | `peter-attia.md` | Alta. Médico, revisa estudios con detalle. Tiene sus sesgos (muy pro-fármacos y pro-pruebas). |
| Examine | `examine.md` | Alta. Independiente, sin venta de suplementos. Resúmenes de estudios con su calidad. |
| FISSAC | `fissac.md` | Alta. Fisiólogos del ejercicio, en español. Mucho rendimiento deportivo. |
| Dra. Vonda Wright | `vonda-wright.md` | Media. Médica (traumatóloga), pero vende su propio suplemento y sus cursos. |
| Doc Lyss | `doc-lyss.md` | Media. Doctora (PhD) en fisiología del ejercicio, no médica; entrenadora. Contenido sobre todo de entrenamiento y motivación. |
| Longevity Daily | `longevity-daily.md` | Baja. Parece hecha con IA y no firma ningún sanitario. Útil como referencia de formato y de modelo de negocio, no como fuente de datos. |

## Formato de cada entrada (en las fichas)

```
## AAAA-MM-DD · Asunto del correo
[Gmail](https://mail.google.com/mail/u/0/#all/<id del hilo>)
- [tema, otro-tema] Idea clave resumida con palabras propias, con el estudio si lo cita (autor año o nombre del ensayo).
- [negocio] Observación sobre formato, captación o modelo de negocio.
```

Reglas:

- Una entrada por correo, en orden de fecha (la más antigua arriba, las nuevas al final).
- Cada idea en una viñeta con al menos una etiqueta de la lista de abajo. Ideas cortas y con palabras propias, nunca párrafos copiados.
- Los correos que solo venden algo llevan una sola viñeta `[negocio]` diciendo qué venden y cómo, o `Sin contenido útil.` si no aporta nada.
- Si un dato choca con lo que dice otra fuente, se añade al final de la viñeta: `⚠️ Contradice a <fuente, fecha>`.

## Temas (etiquetas)

Lista cerrada. Si hace falta un tema nuevo, se añade aquí antes de usarlo.

- `fuerza-musculo` — Fuerza y músculo: entrenamiento de fuerza, potencia, masa muscular, sarcopenia.
- `ejercicio-aerobico` — Ejercicio aeróbico: zona 2, VO2max, HIIT, zonas de entrenamiento, pasos.
- `equilibrio-movilidad` — Equilibrio, movilidad y caídas: estabilidad, flexibilidad, prevención de caídas.
- `proteina` — Proteína: cuánta, cuándo, fuentes, restricción proteica.
- `nutricion` — Nutrición: patrones de dieta, ultraprocesados, fibra, alcohol, ayuno, alimentos concretos.
- `creatina` — Creatina: músculo, cerebro, hueso, ánimo, dosis.
- `suplementos` — Suplementos (salvo creatina): vitamina D, omega-3, magnesio, colágeno, calidad y regulación.
- `hueso` — Hueso: densidad ósea, osteoporosis, fracturas, impacto.
- `menopausia` — Menopausia y salud de la mujer: perimenopausia, terapia hormonal, ciclo, embarazo, suelo pélvico, piel, sexualidad.
- `sueno` — Sueño: duración, horarios, calidad, recuperación.
- `cardiovascular` — Cardiovascular: colesterol, ApoB, tensión arterial, calcio coronario.
- `metabolismo` — Metabolismo y peso: glucosa, insulina, grasa, composición corporal, GLP-1 para perder peso.
- `cerebro` — Cerebro y demencia: Alzheimer, cognición, vista y oído.
- `salud-mental` — Salud mental: depresión, ansiedad, estrés, emociones, propósito.
- `cancer` — Cáncer: prevención, detección precoz, tratamiento.
- `analiticas-cribados` — Analíticas, pruebas y cribados: qué medir, qué pruebas valen la pena.
- `farmacos-longevidad` — Fármacos y terapias contra el envejecimiento: rapamicina, metformina, NMN, péptidos, plasma, células madre.
- `calor-frio` — Calor, frío y otras terapias: sauna, frío, luz roja, respiración.
- `envejecimiento` — Envejecimiento en general: biología, mitocondrias, centenarios, cómo priorizar intervenciones.
- `habitos` — Hábitos y constancia: motivación, adherencia, cómo empezar y no abandonar.
- `rendimiento` — Rendimiento deportivo: fisiología del deporte, deportistas, competición (menos prioritario para el proyecto).
- `negocio` — Modelo de negocio y formatos: captación, regalos para suscribirse, calculadoras, cursos, comunidades, patrocinios, herramientas de envío, tono.
