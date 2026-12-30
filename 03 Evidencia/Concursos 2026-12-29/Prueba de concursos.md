# Prueba de concursos
[[Concursos de optimización]] · 29-12-2026 · [[consultas_concursos.txt]]

## AtCoder
[[SerieAHC.csv]] recoge URL oficial, fechas JST y términos detectados en el HTML público. [[CapturaAHC.py]] usa Python, requests y bs4. Repetir en carpeta nueva para conservar el corte. Se recorrieron números contiguos y se excluyeron los anteriores a diciembre de 2025 y posteriores a noviembre de 2026 por cierre. Relectura manual en japonés de los diez positivos de los 18 casos dentro de ventana.

| AHC | Restricción comprobada |
|---|---|
| [060](https://atcoder.jp/contests/ahc060?lang=en) y [069](https://atcoder.jp/contests/ahc069?lang=en) | Remesa digital, residencia en Japón para optar al premio. |
| [058](https://atcoder.jp/contests/ahc058?lang=en), [061](https://atcoder.jp/contests/ahc061?lang=en), [064](https://atcoder.jp/contests/ahc064?lang=en), [068](https://atcoder.jp/contests/ahc068?lang=en), [070](https://atcoder.jp/contests/ahc070?lang=en), [072](https://atcoder.jp/contests/ahc072?lang=en), [074](https://atcoder.jp/contests/ahc074?lang=en) | Residencia en Japón. Se anuncian tarjetas Amazon entre los incentivos. |
| [062](https://atcoder.jp/contests/ahc062?lang=en) | Tarjetas Amazon, sin salida monetaria acreditada. |
| 059, 063, 065, 066, 067, 071, 073, 075 | Sin indicio en el texto rastreado. Imágenes, premios externos y enlaces secundarios podrían escapar al filtro. |

No se incluyen finales, puntos clasificatorios ni premios fuera de estas portadas. Participar no implica poder cobrar.

## Kaggle Santa
[[SantaPremios.csv]] transcribe [Santa 2025](https://www.kaggle.com/competitions/santa-2025/overview) y [Santa 2026](https://www.kaggle.com/competitions/santa-2026/overview/description). Un cierre el 30 de enero de 2026. La siguiente edición termina el 28 de enero de 2027, fuera del corte. Ambas requieren publicar una explicación detallada en el foro en 14 días para ganar. Sin publicación propia. Bases específicas no legibles, acceso desde España, forma de cobro, plazos y autorizaciones de envío automático pendientes.

La bolsa de 50.000 USD se descompone en 12.000, 10.000, 10.000 y 8.000 por puesto más 10.000 por duración del liderazgo. Este último podría coincidir con uno de los anteriores. Bajo adjudicación ordinaria sin empates, hasta cinco equipos distintos entre 3.357, como máximo 0,149 %. Al menos 3.352 sin esos premios y mediana por equipo cero. El reparto uniforme ficticio sería 14,89 USD por equipo en toda la edición. Ninguna de estas medidas estima la probabilidad individual. Sin conversión histórica ni gastos imputados. La bolsa publicada no acredita pagos.

[Solución del primero](https://www.kaggle.com/competitions/santa-2025/writeups/1st-place-genetic-algorithm-and-gpu-relaxation) con algoritmo genético y GPU. [Kha Vo, 04-02-2026](https://khavo.ai/kaggle/2026/02/04/santa25.html), equipo tercero, declara dos meses de esfuerzo con procesos continuos y pérdida del liderato cerca del cierre. Cita 3.395 equipos. Se adopta el corte visible de Kaggle de 3.357. No consta conciliación del premio, horas personales o gasto energético. No confundir tiempo de máquina con horas humanas.

## Reproducción
Ejecutar python CalcularConcursos.py en esta carpeta. [[CalcularConcursos.py]] genera [[CierresConcursos.csv]] a partir de ambas tablas. Los ceros de Santa son meses sin cierre, no meses sin cobro verificados. [Topcoder](https://help.topcoder.com/hc/en-us/articles/24954728938011-Marathon-Matches-MM) diferencia prácticas y problemas para clientes. Su consulta de histórico falló. Queda fuera del recuento.
