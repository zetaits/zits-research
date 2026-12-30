---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
fase: Descartada
via: Capacidad suficiente
competencia: Asignación de inventario entre propietarios con tipos variables
capacidad: Desconocemos la parte efectivamente prestada. Ni el máximo de la muestra a plena asignación sostiene la meta en el escenario ensayado
aliases: [SYEP, Stock Yield Enhancement, Préstamo de títulos difíciles de tomar prestados]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: Comprar para prestar concentra la banca en activos con pérdidas observables superiores al filtro. En la muestra ni el tipo extremo cubre 800 € a reparto del 50 %
reabrir: Liquidaciones continuadas, cobertura de precio con pérdida contractual acotada y margen suficiente tras su coste
---
# Préstamo remunerado de acciones escasas
[[Mapa de estrategias]] · [[Método de selección]] · H61 · [[FuentesPrestamo.txt]]

## Hipótesis y acceso
¿Puede el propietario cobrar por ceder temporalmente títulos escasos mediante un intermediario y sin buscar prestatarios? La prueba evalúa comprar para prestar, sin apalancamiento, en ambas bancas. Separar el eventual ingreso adicional de quien ya posee una cartera por motivos independientes. No se abre cuenta ni se opera.

[DEGIRO España](https://www.degiro.es/invertir/prestamo-de-valores) publicó ejemplos entre 10 y 27 % anual en noviembre de 2026, ofrecidos a al menos cien clientes. Entre ellos, Oryzon al 20 % y Nueva Expresión Textil al 15 %. El [documento de costes](https://www.degiro.es/data/pdf/es/SecuritiesLending_ExAnte.pdf) establece reparto por mitades una vez descontados costes externos y base real/360. La remuneración es mensual. El proveedor elige los préstamos. [Las condiciones](https://www.degiro.es/data/pdf/es/Condiciones_del_Prestamo_de_Valores.pdf) dejan la caída de precio a cargo del cliente. El control independiente comprobó que [Trading 212 asigna España a EU GmbH](https://helpcentre.trading212.com/hc/en-us/articles/12933782261917-What-are-the-supported-countries) y [excluye esa entidad](https://helpcentre.trading212.com/hc/en-us/articles/11014383832861-Get-interest-on-shares) en nuevas cuentas.

## Segmentos y capacidad
En lugar de extrapolar los tipos habituales, se eligieron cuatro valores de máximos previos de coste de préstamo y un control líquido. [[VentanasCTB.csv]] registra 75 cambios publicados por ChartExchange sobre datos de Interactive Brokers. [[ContrastePrestamo.py]] calcula medianas por actualización, sin ponderarlas por duración. Selección retrospectiva. Las columnas de cantidad representan oferta para quien pide prestado, no demanda contratada por el propietario.

| Acción | Mediana anual de coste | Horas entre extremos del corte | Mínimo y máximo de títulos ofertados |
|---|---:|---:|---:|
| IBKR | 0,28 % | 31,56 | 3,7–7,1 millones |
| BIAF | 94,73 % | 35,49 | 400–55.000 |
| OMSW | 265,86 % | 7,06 | 4,1–5,7 millones |
| JZ | 485,35 % | 37,32 | 85.000–100.000 |
| EZGO | 857,37 % | 25,58 | 400–5.000 |

El acceso puede continuar para muchos propietarios a la vez. A demanda fija, una duplicación de oferta idéntica en un reparto estrictamente proporcional podría reducir la asignación del 100 al 50 %. Con demanda excedente podría no cambiar. No se conoce el algoritmo para estas posiciones. Las tablas públicas existentes bastan para detectar excepciones. El cuello de botella es conocer el reparto individual y la tarifa del prestamista. Un [usuario de DEGIRO](https://www.reddit.com/r/DEGIRO/comments/1oiz76d) declaró cerca del 3 % de cartera prestado y 23,6 % anual en Avantium, aún esperando el importe final. No es una serie de cobros.

## Simulación y límites
[[SensibilidadPrestamo.csv]] combina de forma deliberadamente favorable el coste externo observado con una participación hipotética del 50 %, sin comisiones externas, divisa, impuestos, horquillas ni cobertura. No es una oferta cruzable ni se afirma que DEGIRO admita esos títulos concretos. Nocional constante durante 30 días.

| Banca | Tipo bruto anual necesario para 100 / 800 € | EZGO mediano, 100 % asignado | Asignación del 50 % | Pérdida de precio al caer 15 % con toda la banca |
|---|---:|---:|---:|---:|
| 1.250 € | 192 / 1.536 % | 446,55 € | 223,27 € | 187,50 € |
| 2.000 € | 120 / 960 % | 714,48 € | 357,24 € | 300 € |

El [máximo observado](https://chartexchange.com/symbol/nasdaq-ezgo/borrow-fee/) fue 877,44 %. Aun manteniéndolo un mes entero a plena asignación, 2.000 € aportarían 731,20 € antes de gastos. Limitando el nocional al 10 % por riesgo de pérdida íntegra, el resultado sería 73,12 €. No es un techo universal. Entre cierres de [24 y 28 de diciembre](https://chartexchange.com/symbol/nasdaq-ezgo/historical/) el precio cayó 14,97 %. Es un periodo distinto al muestreo de tasas y basta para cuestionar el estrés de banca completa. Peor trimestre, costes efectivos, retiro, horas y recuperación reales ND.

## Registro
- 30-12-2026 · Descartar la compra concentrada para prestar. Las posiciones preexistentes y una cobertura verificable exigirían una prueba diferente. Sin desarrollo, gastos ni ingresos.
