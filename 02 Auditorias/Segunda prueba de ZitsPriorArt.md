# Segunda prueba de ZitsPriorArt
30-12-2026 · H44 · [[Antecedentes de patentes en PATROLL]] · [[Viabilidad técnica y económica de ZitsPriorArt]] · [[Catálogo de evidencia]]

**Pausar el proyecto.** Con 16.168.194 títulos estadounidenses, ni la consulta nativa ni la asistida recuperaron una publicación ganadora en los cien primeros puestos de los veinte casos nuevos. El mismo resultado se mantiene al aceptar otra publicación anterior de la misma solicitud. El buscador técnico no superó el mínimo de 4/20 en cinco y dos casos de ventaja. Se conservaron los datos de evaluación. Tras la revisión final se retiró el prototipo. No comprar un índice, ajustar sobre estos ejemplos ni participar.

## Qué cambió
La [[Validación retrospectiva de ZitsPriorArt]] partía de resultados web incompletos. Esta segunda fase usa el archivo de diciembre de 2024 de [PatentsView, USPTO](https://doi.org/10.5281/zenodo.15783125), con títulos, fechas, identificadores y correspondencias, y los ocho fragmentos family-members de [Prior-Art Bench v1 de Patent Mechanics](https://huggingface.co/datasets/patentmechanics/prior-art-bench-v1/tree/856ada40cd3db8b32ce35a5f9900d79d6b12f6ca/family-members). Ambos bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Se han seleccionado y normalizado registros, unido tablas y calculado grupos, fechas, puntuaciones y posiciones. Sin distribuir los archivos completos. [[ArchivosII.csv]] fija las versiones con suma y tamaño.

La primera criba antigua encontró 13 casos utilizando el filtro utility en las dos tablas. Las solicitudes tempranas usan también otros tipos, por ejemplo new. Tras incluir las A1 del archivo, se comprueba por identificador que 12 de los 20 casos antiguos tienen al menos un número estadounidense premiado publicado antes del corte, 15 contando la misma solicitud. Es un techo por disponibilidad en el archivo, previo a exclusiones, sin ordenar ni revalidar el primer ensayo. En la serie anterior solo una de veinte búsquedas tenía un acierto dentro de la lista filtrada.

## Prueba independiente
[Protocolo y consultas antes de buscar](https://github.com/zetaits/zits-research/commit/08b1db5e956ba9f358b655a2f98383087f46c3d6) · [Clasificación antes de abrir la clave](https://github.com/zetaits/zits-research/commit/315f5b717b978985a60c94f28c1a7c66788a5e4d). [[ProtocoloII]] y [[FuentesClaveII.txt]]. La separación es de procedimiento. Se examinaron títulos y formato de enlaces de anuncios públicos. Un agente extrajo las respuestas por separado y otro revisó el código sin consultar la clave. Esta estaba fuera de las entradas. Ni el índice ni el buscador leen los resultados de adjudicación. Las dos ramas se alternaron en orden de ejecución por caso.

- Veinte objetivos nuevos de noticias de Unified del 21-02 al 03-11 de 2024. 54 referencias a patentes y una publicación no patente en P12. La clave conserva nueve referencias JP, WO o EP y la reedición estadounidense fuera de cobertura, además del documento sin número. De las 44 restantes, 34 no cumplen la fecha. Las diez anteriores se reparten entre ocho casos. El cruce oficial aporta otras diez publicaciones, lo que amplía el conjunto a doce casos. Conservar todos los casos en el denominador.
- Se usó el campo Prior art date de cada objetivo en Google Patents, con fecha de publicación de candidato estrictamente anterior. Las [orientaciones de Unified](https://support.unifiedpatents.com/hc/en-us/articles/115002498733-Evaluation-Guidelines-for-Contest-Submissions) remiten al plazo exigido en cada concurso. Las bases individuales no se reconstruyeron. Se compara recuperación bibliográfica, sin dictamen de admisibilidad. La prioridad o la fecha de solicitud anterior por sí solas nunca bastan en este ensayo.
- Control nativo FTS5 sobre palabras del título y variante asistida con descriptores manuales del título y palabras clave. BM25 y Porter en ambos. Se eliminaron la familia del objetivo y las familias de 668 citas US visibles en las tablas de citas y familia, además de filtrar temas sensibles. Solo la asistida agrupa también los resultados repetidos por familia. No se separa el efecto de la consulta del de la agrupación.
- Los 40 brazos devolvieron 400 filas cada uno y conservaron 100 por lista. Sin interrupciones ni casos vacíos. 13.059 de 13.069 identificadores solicitados obtuvieron grupo único. Para el resto se usa el propio número. Los 4.000 puestos conservan sus identificadores y fechas. Los primeros cinco de cada lista llevan título. El presupuesto de cinco es una regla de evaluación, sin afirmar revisión humana de cada propuesta.

| Comparación en la segunda serie | Casos en 1 | En 5 | En 10 | En 100 | Rango recíproco medio hasta 100 |
|---|---:|---:|---:|---:|---:|
| Control por título | 0 | 0 | 0 | 0 | 0 |
| Consulta asistida | 0 | 0 | 0 | 0 | 0 |
| Control incluyendo la solicitud vinculada | 0 | 0 | 0 | 0 | 0 |
| Asistida incluyendo la solicitud vinculada | 0 | 0 | 0 | 0 | 0 |

## Por qué falló
[[DiagnosticoII.csv]] se creó después de congelar el resultado. Se comprobó **cada uno de los veinte números anteriores** directamente por fecha e identificador en el índice. Se repitió la expresión FTS con la fila restringida a ese documento. La puntuación se contrasta con la del puesto cien de su propia lista. En FTS5 una puntuación menor es mejor.

| Diagnóstico por documento, incluidos cruces | Control | Asistida |
|---|---:|---:|
| Excluido por cita conocida, US6879994 en P04 | 1 | 1 |
| Ningún término coincidente | 9 | 8 |
| Puntuación peor que el puesto cien | 10 | 11 |

Entre los diez números exactos la asistida pierde uno por cita, tres sin términos y seis por orden. Por ejemplo, la [solicitud de P01](https://patents.google.com/patent/US20080049630A1/en) figura en el índice con −8,17 en la consulta asistida frente a −13,37 del puesto 100. Se resolvió parte del problema de disponibilidad y se pudo aislar el fallo léxico. No se deduce que los documentos no premiados sean irrelevantes. El criterio de coincidencia exacta es incompleto y los veinte casos no son una muestra aleatoria. Las estadísticas globales de términos, las familias y las citas provienen de archivos posteriores al corte individual. No se simula la información exacta disponible en la fecha del concurso.

## Costes y decisión
Construcción local medida en 517,33 s, incluidas extracción y comprobación de las tablas comprimidas de USPTO, sin contar la descarga ni preparación de casos. [[TiemposII.csv]] registra 19,306 s para las cuarenta consultas, 9,8675 de control y 9,4385 de asistida. Máximo conjunto por expediente 3,1838 s. Agrupación y selección posterior 7,101 s. Las diferencias de milisegundos no acreditan ahorro frente a un investigador. Horas por lectura, redacción con Pearl, fallos y cobro ND. No se obtuvo una muestra humana comparable ni prueba de ingresos repetibles.

Para 1.250 y 2.000 €, ninguna operación, capital expuesto, remesa ni desembolso incremental directo. Sin estimación de coste de horas o electricidad. No se puede inferir caída, recuperación ni 800 € mensuales con un resultado técnico. Mantener [[Contraste de premios por investigador]] solo ante evidencia nueva. Reabrir desarrollo únicamente con resultados independientes que acrediten mejora en búsqueda por reivindicaciones o textos completos frente a una herramienta existente y una vía económica documentada con horas, intentos y abonos. No hay tercera ronda programada.
