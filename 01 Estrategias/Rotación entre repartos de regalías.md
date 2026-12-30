---
estado: Pendiente
revision: 2026-12-30
tags: [estrategia]
fase: Bloqueada
via: Operativa
competencia: Libro de órdenes limitado en entrada y salida con reparto proporcional durante la tenencia
capacidad: Sin profundidad ni fecha vinculante para completar ciclos antes de otra distribución
aliases: [ANote Music, Calendario de derechos de cobro, Rotación de catálogos musicales]
confianza: baja
filtro_1250: pendiente
filtro_2000: pendiente
---
# Rotación entre repartos de regalías
[[Mapa de estrategias]] · [[Método de selección]] · H62 · [[FuentesCalendario.txt]]

## Hipótesis
[[CribaExterior.txt]] revisó la rentabilidad media de mantener participaciones. Otra hipótesis sería reutilizar la misma caja al pasar de catálogos que distribuyen en fechas distintas. Solo entra el derecho económico previsto en el contrato. No se adquiere licencia para explotar obras. Una herramienta tendría que coordinar fechas y efectivo mejor que el calendario y libro nativos. Sin capacidad de vender a tiempo no hay ventaja.

## Acceso, demanda y competencia
[ANote](https://support.anotemusic.com/what-are-the-accepted-and-restricted-countries) identifica a Mangopay como encargado de pagos y verificación. España no figura en las restricciones consultadas. Admisión personal, costes de retirada y acceso automatizado ND. Los [pagos](https://support.anotemusic.com/how-will-i-receive-royalties) se acreditan al saldo disponible en proporción a los títulos. Mínimo de retirada de 10 €. La [comisión](https://support.anotemusic.com/what-are-your-fees) es del 4 % en primario y 8 % en secundario, con máximo por reparto del 0,5 % de la capitalización del catálogo en ese momento.

El operador declara [más de siete millones de euros negociados en secundario en 2025](https://www.anotemusic.com/news/articles/anote-music-2025-performance-report-royalties-distributed-and-trading-volumes). Tras la compra, la entrada de otro titular mediante transmisión no diluye el derecho pactado por participación. Sí puede consumir la [contrapartida](https://support.anotemusic.com/what-is-the-order-book) que necesitamos al entrar o salir. Duplicar participantes podría mejorar ambos lados o vaciar uno. Ejemplo simulado con 133 títulos de demanda y 200 ofertados. Un comprador previo de 50 deja 150, dos dejan 100. El segundo escenario obliga a reducir la posición aunque el importe por título siga igual.

## Recuento exploratorio
[[DistribucionesMes.csv]] suma los pagos que el operador atribuye a sus participantes. Sin retiradas individuales verificadas ni rentabilidad por usuario.

| Mes | Catálogos | Total comunicado por filas | Mínimo, mediana y máximo por título |
|---|---:|---:|---|
| [Octubre de 2026](https://www.anotemusic.com/news/articles/royalty-payouts-october-2026) | 16 | 115.290,15 € | 0,03 / 0,455 / 1,10 € |
| [Noviembre de 2026](https://www.anotemusic.com/news/articles/royalty-payouts-november-2026) | 10 | 91.377,00 € | 0,10 / 0,59 / 1,44 € |

Un solo nombre se repite, Allison Kaplan. Los meses de devengo y los distribuidores difieren. Un mayor importe por título no equivale a mayor rentabilidad. No sumar los 26 importes como operaciones realizables.

## Prueba de costes y salida
[[ContrasteCalendario.py]] y [[EscenariosCalendario.csv]] calculan compras individuales hipotéticas a 5, 15 y 30 €, venta con descuento de 0, 5, 10 o 20 % y comisión de secundario con tope prorrateado. Sin garantías de entrada, salida, plazo o precio. Con 15 € de precio y 1,44 € de distribución, quedan 1,365 € por título si la venta recupera todo el precio. Se necesitan 74 títulos para 100 € y 587 para 800 € por evento. Con descuento del 5 % quedarían 0,615 €, exigiendo 163 y 1.301 respectivamente.

| Banca | Títulos a 15 € | Saldo del mejor reparto a precio constante | Con descuento de salida del 5 % | Con descuento del 10 % |
|---|---:|---:|---:|---:|
| 1.250 € | 83 | 113,30 € | 51,04 € | −11,20 € |
| 2.000 € | 133 | 181,54 € | 81,80 € | −17,96 € |

Con 2.000 € y precio supuesto de 15 €, cinco repartos superarían 100 € con salida plana, ninguno al perder 5 % en la salida. En el escenario de 5 € y salida plana el mejor dejaría 566 €. No hay precio ejecutable documentado ni techo universal. Una caída del 20 % sin reparto a 15 € perdería 249 o 399 €, sobre ambos filtros. Rachas, tiempo, caja inmovilizada, días a cero y caída histórica ND.

## Registro y decisión
- 30-12-2026 · Bloqueada. Las [fechas son estimadas](https://support.anotemusic.com/estimated-royalty-payout-date). El revisor tampoco encontró hora contractual de corte y detectó [órdenes pendientes o rechazadas](https://support.anotemusic.com/why-doesnt-my-trading-order-get-executed). Una bajada de precio tras reconocer el derecho puede absorberlo. Solo reconsiderar con reglas del contrato y datos autorizados de profundidad, precios y horarios antes y después del pago. Probar cronológicamente con fecha conocida de antemano, una sola caja y meses sin rotación. Si la salida o el cobro no se pueden reconstruir, parar. Sin programación de producto ni inversión.
