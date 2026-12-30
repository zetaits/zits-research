---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
fase: Descartada
via: Capacidad suficiente
competencia: Bolsa proporcional al crédito reciente de cada proyecto
capacidad: En dos cortes hubo siete ofertas de una GPU con plazo inicial de treinta días y ninguna rentabilidad acreditada
aliases: [Gridcoin, GRC, BOINC con GPU alquilada, Crédito de investigación]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: Con el precio de cierre y alquileres de 30 días ni repetir el mejor equipo observado en el mejor segmento cubre 100 € de margen conjunto en la muestra
reabrir: Evidencia de equipos individuales con crédito sostenido, trabajo autorizado, alquiler firme más barato y liquidación realizable tras comisiones y presión adicional
---
# Cómputo científico remunerado
[[Mapa de estrategias]] · [[Método de selección]] · H60 · [[ConsultasCómputo.txt]]

## Hipótesis y acceso
Gridcoin remunera el crédito reciente por trabajo en proyectos BOINC seleccionados. Se estudiaría alquilar capacidad para aportar resultados a proyectos con menos competencia efectiva. En [[Alquiler de GPU]] se ofrecía hardware a terceros. Aquí el pagador es el protocolo y la venta posterior del activo determina el efectivo disponible. Faltan autorización específica de cada servicio y proyecto, condiciones desde España y salida a euros verificable.

## Reparto y segmentos
El [reparto por proyecto](https://gridcoin.us/wiki/magnitude.html) es proporcional al crédito reciente dentro de cada bolsa. El [parámetro de red](https://www.gridcoinstats.eu/protocol) pasó de 0,25 a 1,0305 GRC diarios por unidad de magnitud en junio. Hay [14 proyectos remunerados](https://www.gridcoinstats.eu/project) en el corte del 29-12-2026. La wiki aún usa parámetros antiguos. La [red emitió](https://www.gridcoinstats.eu/stats/rewards) 9.964.744 GRC por investigación en los 90 días acabados el 28-12. De los 1.199 identificadores de ese día, el primero tenía el 4,7 % y los diez mayores el 31 %. Pueden ser agrupaciones. Sin facturas individuales, uso de hardware ni retiradas conciliadas.

El [comparador público](https://www.gridcoinstats.eu/hardware?q=RTX+3060) estima la magnitud de un equipo nuevo con RTX 3060 a partir de equipos reales. Se cruzaron dos proyectos de astronomía con el segmento más favorable de los siete mostrados. A 0,00384 USD/GRC del 29-12, cambio supuesto de 0,90 €/USD y actividad equivalente estable durante 30 días, [[Magnitud3060.csv]] y [[RendimientosGRC.csv]] dan lo siguiente.

| Proyecto | Equipos | Magnitud mediana | Bruto mediano | Bruto del máximo |
|---|---:|---:|---:|---:|
| Einstein@Home | 118 | 1,7 | 0,18 € | 30,32 € |
| Asteroids@home | 183 | 2,6 | 0,28 € | 7,00 € |
| Minecraft@Home | 19 | 31,0 | 3,31 € | 44,81 € |

Hay una diferencia de 18,2 veces entre medianas. No implica ganar la carrera por una tarea. Varios usuarios trabajan a la vez y el crédito adicional diluye la bolsa de cada uno. Con B = 115.000 / 14 y m la magnitud incremental estimada de un equipo, n copias idénticas obtendrían en conjunto B × n × m / (p × (B − m) + n × m), donde p multiplica el crédito ajeno. El ajuste tarda semanas. No sumar rendimientos de distintos proyectos en un mismo equipo.

La objeción decisiva al mejor segmento es la continuidad. [Minecraft@Home](https://www.gridcoinstats.eu/project/minecraft%40home) no sumó crédito en 17 de 20 cortes y se mantenía remunerado por excepción. El [servidor del proyecto](https://minecraftathome.com/minecrafthome/server_status.php) sí tenía trabajo el 30-12. El máximo de un equipo puede incorporar varias tarjetas. Ni la cola ni el recuento de equipos prueban que un nuevo participante replique el máximo.

## Arranque desde cero y revisión independiente
El [método del comparador](https://www.gridcoinstats.eu/project/asteroids%40home?tab=hardware) atribuye un equipo con varias tarjetas a la primera de la lista. Suponer que una sola tarjeta iguala el mejor equipo favorece al proyecto. El [crédito reciente de BOINC](https://boinc.berkeley.edu/boinc_papers/credit/text.php) tiene semivida semanal. Con aportación constante desde cero, x = 1 − 2^(−día/7) aproxima la fracción del ritmo estable. [[ArranqueGRC.csv]] suma el devengo estimado de los días 1 a 30 a precio constante.

Si el original sigue compitiendo e interpretamos m como su peso actual, un nuevo equipo añade m × x / (1 + m × x / B). En el máximo de Minecraft resultan 30,00 € brutos frente a 31,28 € de alquiler. Si la cifra del comparador ya era la aportación marginal de un nuevo equipo, el denominador de crédito previo equivalente es B − m. Así se obtienen 31,55 € brutos, 0,28 € de margen al redondear la diferencia antes de los costes de cobro. Con dos equipos, 57,80 o 60,67 € frente a 65,39 €. El crédito podría seguir decayendo y devengando después del alquiler. Se muestran cortes posteriores sin añadir la cola al mes ni tratarla como cobro. Esto acota la caja inicial y no demuestra una pérdida permanente.

## Caja y refutación
Dos cortes de [Clore](https://docs.clore.ai/guides/getting-started/pricing) a las 18:07:46 y 18:08:16 UTC detectaron 101 servidores RTX 3060 exactos entre 3.093 y 3.092. Había 56 y 57 libres. De ellos, 55 repetían disponibilidad y precio positivo en USD. Siete tenían una tarjeta y duración máxima de al menos 720 h. El mínimo diario de esos siete, 1,10 USD, más [5 % y 0,10 USD por pedido](https://docs.clore.ai/for-renters/fee-structure), da 31,28 € por 30 días. Los dos cortes permiten medir persistencia corta de la oferta, sin acreditar reserva continua.

- A rendimiento mediano del mejor segmento se pierden 27,96 € antes del cobro. La tarifa sin gastos tendría que bajar a 0,123 USD/día para quedar a cero. Incluso el cuartil superior produce 9,31 € brutos. El máximo teórico de un equipo deja 13,53 € antes de cobrar o 5,17 € tras la [comisión manual aproximada](https://gridcoin.us/wiki/faq.html) de 5,6 días sobre 30. Faltan anuncio, transacciones, conversión, impuestos operativos aplicables e incidencias. Nunca se cuentan como caja propia.
- Aun concediendo ese máximo a cada alquiler, el mejor margen previo a la retirada entre los siete pedidos posibles son 19,88 € con dos equipos. Duplicar el crédito ajeno hace que la mejor decisión sea cero equipos. Replicar ilimitadamente la oferta más barata de toda la muestra, 0,75 USD/día por tarjeta en un servidor de dos limitado a 72 h, sin comisiones ni interrupciones, daría 104,52 € con diez tarjetas y 202,50 € de gasto. Ese gasto supera ambos límites si el mes no genera saldo realizable.
- [[PreciosGRC.csv]] tiene 86 observaciones diarias y siete ausencias. A la mediana de 0,00557 USD el margen optimista con contratos largos llega a 93,65 €. Al máximo pasado de 0,02151 USD llegaría a 1.077,88 € con siete equipos y 267,12 € expuestos. Es un cruce hipotético de condiciones de fechas diferentes. La caída al último precio fue del 82,1 %. No se justifica depender de una apreciación.

| Banca | Contratos de 30 días dentro del 10 % si se pierde todo el gasto | Gasto con dos | Margen optimista con dos antes de retirada | Resultado |
|---|---:|---:|---:|---|
| 1.250 € | 3 | 65,39 € | 19,88 € | Sin ruta a 100 ni 800 € |
| 2.000 € | 5 | 65,39 € | 19,88 € | Sin ruta a 100 ni 800 € |

## Decisión y registro
30-12-2026 · Descartar en el segmento de alquiler a 30 días medido. No extender a otras tarjetas, capacidad ociosa ya pagada o incentivos nuevos. El primer cobro manual requiere 14 días. Sin serie propia de pagos, peores periodos, recuperación, rotación, horas o riesgo de custodia. No justificar un optimizador cuando ya existe un comparador y falla el margen al trasladarlo a precios reales. [[CalcularGRC.py]] y [[DilucionGRC.csv]] conservan los escenarios. Captura cerrada. Sin altas, trabajo ejecutado, desembolso o cobro.
