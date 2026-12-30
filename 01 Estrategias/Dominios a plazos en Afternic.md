---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
aliases: [Afternic Lease to Own, Afternic LTO, Dominios genéricos a plazos]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: Los lotes de .com ordinarios requieren una proporción de ventas sin respaldo y una renovación sin salida rebasa ambas pérdidas admisibles
reabrir: Dos carteras pequeñas con inventario completo y doce meses de abonos tras bajas y renovaciones dentro del riesgo
---
# Dominios a plazos en Afternic
[[Mapa de estrategias]] · [[Método de selección]] · [[Banco de hipótesis]]

## Hipótesis y acceso
H39 · Registrar nombres .com genéricos libres de conflictos de marca. El comprador encuentra el dominio en GoDaddy o la página de venta, paga mensualmente y controla los DNS. [Afternic](https://help.afternic.com/s/article/Lease-to-Own-FAQ) exige una extensión admitida y precio de 495 a 5.000.000 USD. Tras transferirlo libera el primer pago. Los giros siguen el calendario del 7, 14, 21 o 28. El comprador puede cancelar y el vendedor conserva lo cobrado y recupera el dominio. Los pagos pendientes se pierden.

El registro .com no exige residencia específica. [GoDaddy](https://www.godaddy.com/es-es/help/what-is-list-for-sale-27761?help-origin=25&lc=en-US) advierte del bloqueo inicial de 60 días entre registradores. Su tabla general incluye España, pero falta verificar método, tarifa y perfil personal de beneficiario en Afternic. [[ConsultasAfternic.txt]] recoge fuentes, restricciones y fallos de acceso.

## Prueba y evidencia
[[OperadoresAfternic.csv]] · Declaraciones de terceros sin conciliación bancaria al 30-12-2026.

- DataCube comunica el cobro de la última de 12 cuotas de una venta de 36.000 USD. Cush relata en julio un impago a la tercera de 24. Su anuncio de abril y el de julio difieren en 100 USD. No se pueden emparejar con certeza.
- [NameBio](https://www.thedomains.com/2026/06/01/michael-sumner-gives-a-detailed-breakdown-of-290-lto-deals-at-afternic-news-you-can-use/) registra 78 cancelaciones en 290 acuerdos de Afternic, 28 después de una cuota. El 26,9 % incluye contratos activos en el denominador. Entre los resueltos, aproximadamente el 41 % se canceló. Las bajas tempranas pueden sesgar este segundo porcentaje.
- [4L.com](https://www.namepros.com/threads/exploring-optimal-prices-for-4l-com-domains.1336296/page-11) declara cero ventas de 20.864 nombres en septiembre a 10.000 USD con opción de 24 meses. En octubre firmó tres acuerdos, dos a plazos. Incluso computando el nominal completo declara −12.221,13 USD conjuntos con renovaciones estimadas. Cambió precio y financiación a la vez. Es otro inventario y no aísla el efecto del fraccionamiento.
- [Bob Hawkes](https://www.namepros.com/blog/my-2026-in-domain-names-conducting-a-year-end-assessment.1408165/) declara 33 ventas minoristas en unos 2.370 nombres de media a 14 de diciembre, nueve por Afternic. Conservó los vendidos de 67 a 2.577 días. En su mejor año declara 23,68 USD cobrados por nombre tras comisiones multicanal, incluidos solo los plazos recibidos. Tras restar 11,81 USD por registro y repartir entre doce meses, replicar ese ingreso daría 9,79 / 16,02 € al mes en los lotes siguientes. Alcanzar 100 / 800 € a ese cociente exigiría 113 / 899 nombres por 1.201 / 9.555 € en riesgo. Esta comparación favorable mezcla extensiones y vías de venta.

## Resultados después de costes
[[PruebaAfternic.py]] · [[CajaAfternic.csv]] · 2.400 USD a 24 meses sin entrada, según el anuncio de abril de Cush. [Basic con servidores de Afternic](https://www.afternic.com/sell-domains) y [descuento de cinco puntos](https://www.afternic.com/lease-to-own) dejan 90 USD por cuota o 81 € a 0,90 €/USD. [Porkbun](https://porkbun.com/products/domains/com) publica 11,81 USD al año por .com ordinario. Sin prima, fijos, cambio bancario, giro ni obligaciones empresariales. Umbrales tras prorratear el alta de todo el lote. La tabla simula la caja del año 1 de alcanzar los contratos para 800 € desde el mes 3, sin bajas.

| Banca | Contratos para 100 / 800 € | Alta y exposición inicial | Media / mediana | Peor mes | Meses ≥800 € / sin ingreso |
|---|---|---|---|---|---|
| 1.250 € | 2 / 10 de 11 | 116,92 € | 665,26 / 810 € | −116,92 € | 10 / 2 |
| 2.000 € | 2 / 11 de 18 | 191,32 € | 726,56 / 891 € | −191,32 € | 10 / 2 |

## Riesgo y trabajo
Estas ventas simultáneas son una condición exigente, sin evidencia a esta escala. Con una baja tras tres cuotas la media de caja inicial baja a 618,01 / 679,31 €. Con solo un contrato que paga tres cuotas, a 10,51 / 4,31 €. Sin sustitutos, en el mes 27 ya no ingresa nada ni la variante más favorable.

Si no hay comprador ni salida residual, se arriesgan 10,63 € por nombre. El alta conjunta concentra la caída del día, semana y trimestre en 9,35 / 9,57 %. Renovar el lote completo al año sin venta elevaría la pérdida a 233,84 / 382,64 €, sin recuperación en el horizonte simulado. En cambio, al forzar las ventas de la tabla se recuperaría el desembolso en el mes 3. Caída histórica, horas iniciales y mantenimiento reales ND. Un mismo cambio de demanda, canal o precio de renovación afecta a toda la cartera.

## Decisión y criterio de reapertura
Descartar la adquisición estudiada en ambas bancas. La [API](https://blog.afternic.com/portfolio-api/) permite automatizar inventario y precios. Los filtros de nombres caducados y la gestión masiva ya existen. No se acreditó que seleccionar nombres por código supere esas herramientas en cobros por nombre registrado. El [ensayo de entrada inicial](https://blog.afternic.com/whats-new-in-the-portfolio-api/) afecta a precios superiores a 10.000 USD. Reabrir solo con dos carteras pequeñas comparables, doce meses completos de abonos y costes por todo el inventario, sin prospección y con una salida compatible con las dos bancas.

## Registro
- 30-12-2026 · Cerrada H39 para registros ordinarios. Fraccionar la venta no resuelve la rotación previa. Sin dominios adquiridos ni ingresos propios.
