# Viabilidad técnica y económica de ZitsPriorArt
30-12-2026 · [[Antecedentes de patentes en PATROLL]] · [[Segunda prueba de ZitsPriorArt]] · [[Contraste de premios por investigador]]

**Decisión. Descartar H44 para los 800 € mensuales y cerrar el desarrollo.** Encontramos una mejora de recuperación con sistemas externos y dos adjudicaciones que un proveedor atribuye a automatización. Falta demostrar que la ventaja se puede reproducir frente a otros concursantes y que el dinero llega con la frecuencia necesaria. No se repitieron los cuarenta casos anteriores. Esta revisión externa no constituye una tercera versión.

## Qué mejora realmente
En la segunda fase, 0 de 20 consultas recuperaron un documento ganador entre los cien primeros por título. En la variante asistida, de veinte documentos anteriores identificados en el índice, ocho no compartían términos, once quedaron demasiado abajo y uno se excluyó por cita conocida. Documentos y casos son denominadores distintos.

En [Chikkamath et al., World Patent Information, tablas 1 y 7](https://uu.diva-portal.org/smash/get/diva2:2066893/FULLTEXT01.pdf), con consultas e índice de reivindicaciones de 512 tokens, Stella recuperó un 36,55 % de las referencias entre las cien primeras, frente a 16,65 % de BM25. El estudio usa CLEF-IP y un corpus reducido. Esa fracción media de referencias difiere de la proporción de consultas con algún acierto.

### Recuento propio sobre listas archivadas
[Patent Mechanics Prior-Art Bench v1](https://huggingface.co/datasets/patentmechanics/prior-art-bench-v1/tree/856ada40cd3db8b32ce35a5f9900d79d6b12f6ca) incluye reivindicaciones, descripciones y listas de resultados. Recalculamos las listas del proveedor, sin ejecutar modelos ni consultar PATROLL. Se usaron 4.837 consultas de prueba con al menos una familia relevante elegible. El corte restringido tiene 6.161 listas antes de excluir consultas sin referencia válida. Replicados ocho controles publicados de recuperación media a 10 y 100, a tres decimales. Ver [[RecontarListas.py]], [[AciertosExternos.csv]] y [[OrigenListas.csv]].

Para acercarnos a impugnaciones, separamos 2.469 procedimientos PTAB con 1.298 familias objetivo. Acierto significa que aparece al menos una familia pertinente entre las primeras k. La última columna mide la fracción media de las familias relevantes recuperadas por consulta.

| Colección y sistema | Casos con acierto en 5 | En 100 | Recuperación media en 100 |
|---|---:|---:|---:|
| 250.367 familias, BM25 | 940 (38,1 %) | 1.819 (73,7 %) | 61,2 % |
| Misma colección, Anticipate | 1.547 (62,7 %) | 2.226 (90,2 %) | 83,1 % |
| Misma colección, Anticipate + pasajes + CPC + BM25 | 1.560 (63,2 %) | 2.258 (91,5 %) | 84,5 % |
| 9,44 millones de familias, Anticipate | 570 (23,1 %) | 1.550 (62,8 %) | 48,2 % |

En la colección completa, dando idéntico peso a cada familia objetivo, el acierto en cinco es 23,13 %. El tamaño y la composición de la colección importan. Falta la misma referencia BM25 a esa escala. No atribuir el cambio a una sola variable.

### Intento de refutación
El archivo incluye además una lista denominada `full-system.all-us.test` para un subconjunto de 1.212 consultas. Se verificaron sus identificadores, las fechas de publicación de los primeros cien resultados de ambas listas y la exclusión de la familia objetivo. No se presume que el subconjunto sea aleatorio ni que la composición del sistema coincida con la variante de la tabla anterior.

En los 624 casos PTAB comunes, Anticipate obtuvo 149 aciertos en cinco (23,9 %) y el otro sistema 207 (33,2 %). Ambos acertaron 128, hubo 79 mejoras y 21 pérdidas, y ambos fallaron 396. En cien, 398 frente a 449. [[ComparacionPareada.csv]] incluye también los 588 expedientes de examen. Esta señal merece conservarse. Las listas son del mismo proveedor, los expedientes pueden compartir patentes, se excluyen casos sin referencia válida y se admiten familias relevantes en procedimientos estadounidenses que podrían estar ya citadas o no optar al premio. No se midió una ventaja propia frente a Pearl más investigación manual, coste de operar el índice ni ahorro humano. No equiparar acierto con victoria.

## La mejor prueba favorable de explotación
[PatentPlusAI atribuye a AutoPat](https://patentplus.ai/news/autopat-wins-unified-patents-contests/) dos victorias sobre patentes de Proxense. Unified confirma a Jake Winter como uno de tres ganadores de [2.000 USD compartidos el 22-09-2025](https://www.unifiedpatents.com/insights/2025/9/22/2000-awarded-for-proxense-authentication-patent-prior-art) y adjudicatario de [3.000 USD el 30-09-2025](https://www.unifiedpatents.com/insights/2025/9/25/3000-awarded-for-cloud-native-heroes-challenge-prior-art-found-on-proxense-640). Mismo mes y titular, fuera de nuestra ventana. El pagador acredita las adjudicaciones. La atribución al programa es comercial. Sin reparto exacto, justificantes, horas ni denominador de intentos. No sumar al periodo siguiente.

[Unified permite asistencia previa](https://support.unifiedpatents.com/hc/en-us/articles/115002498773-How-to-submit-a-PATROLL-Contest-response) y exige Pearl para el cuadro. También pesan el cumplimiento de los requisitos, la precisión de las correspondencias y la [calidad del análisis](https://support.unifiedpatents.com/hc/en-us/articles/115002498733-Evaluation-Guidelines-for-Contest-Submissions). La [adjudicación es discrecional](https://support.unifiedpatents.com/hc/en-us/articles/46150191586839-How-to-Win-Prizes-with-PATROLL). Cualquier mejora disponible para todos reduce la certeza de que nos dé una ventaja diferencial.

## Prueba económica
[[ContrastarIngresos.py]] aplica los tres requisitos de [[Contraste de premios por investigador]] a los veinte nombres de [[MesesPremios.csv]]. Diciembre de 2025 a noviembre de 2026, 18 anuncios distintos con 51.000 USD, reparto hipotético y cambio efectivo supuesto de 0,873 €/USD. Se anula el premio del mejor mes manteniendo los doce meses de gasto. [[UmbralesPatroll.csv]] detalla la sensibilidad.

| Objetivo | Fijos mensuales | Adjudicación anual mínima en USD enteros | Cumplen media | Cumplen mediana | Cumplen media sin mejor mes | Cumplen las tres |
|---|---:|---:|---:|---:|---:|---:|
| 800 € | 0 € | 10.997 | 1 | 0 | 1 | 0 |
| 800 € | 30 € | 11.409 | 1 | 0 | 0 | 0 |
| 800 € | 118,64 € | 12.628 | 1 | 0 | 0 | 0 |
| 100 € | 30 € | 1.787 | 9 | 1 | 2 | 1 |

A 30 € se necesitaría el 22,37 % de los importes observados. No confundir 18 anuncios con 18 oportunidades, pues hay agrupaciones y desconocemos convocatorias sin adjudicación visible. El mejor caso simulado pasó seis meses sin anuncio y dio 1.134 € de media, 406,50 € de mediana y 770,25 € de media sin el mejor mes. Contar dos veces Gaea mejoraría esta última cifra, pero no aumentaría el número de meses con mención. El complemento de 100 € tiene un precedente modelado sin prueba de replicabilidad. Las cifras no son abonos ni describen a quienes nunca ganaron. Otros repartos, anuncios omitidos o remesas fraccionadas podrían cambiar el resultado.

Sin premio y con 30 € fijos, el quinto mes rebasa 125 € de caída para 1.250 € y el séptimo rebasa 200 € para 2.000 €. Sin gasto fijo no existe esa erosión. La capacidad de retirar, las horas, los costes por fallo, los peores periodos y el riesgo de reversión reales siguen sin medirse. No usar la banca para financiar infraestructura. Gasto incremental directo, capital expuesto y cobros propios de esta revisión, 0 €.

## Condición de reapertura
Solo reconsiderar si confluyen dos historiales independientes de doce meses con intentos, rechazos, horas, costes y liquidaciones que sostengan el objetivo bajo los límites de tiempo y pérdida, junto con evidencia de ventaja reproducible sobre Pearl más búsqueda manual en casos comparables y anteriores al corte. No hay control periódico ni desarrollo pendiente. El usuario pidió retirar el prototipo. Se conservan las conclusiones de investigación y sus evidencias.
