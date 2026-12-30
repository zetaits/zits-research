---
fecha: 2026-12-28
estado: simulacion-retrospectiva
tags: [zitskeepers, liquidaciones, mantenimiento]
---
# ¿Puede ZitsKeepers dar 800 € al mes combinando protocolos?
[[00 Inicio]] · [[Método de la cartera]] · [[ResultadosCombinados.csv]] · [[CalendarioCombinado.csv]]

> [!important] Decisión
> Pasar a otros nichos y mantener esta idea en observación. Hay meses fuertes, pero no se demuestran 800 € mensuales sostenibles. No comprometer los 5.000 € externos para desarrollar un bot con esta evidencia.

## Qué habría cambiado al sumar más protocolos

Se unieron seis protocolos nuevos en Ethereum con el historial de [[Liquity V2]] y [[Compound III]]. Se reserva el mismo saldo durante una hora por ejecución, se elige a posteriori la mejor operación que cabe en cada bloque y se descuentan 30 € mensuales de infraestructura. Se valoran doce periodos de 2026, diciembre hasta el día 28. No hay cobros propios. Son estimaciones en euros antes de impuestos.

**Mantenimiento comprobado** conserva las liquidaciones y compras que pasaron sus filtros e incluye únicamente los pagos de Convex que se simularon con éxito y margen. **Ampliado** añade también Aura y todas las candidatas pequeñas de Convex sin repetir. En los dos casos se concede el 100 % del margen seleccionado salvo donde se indica otra cuota. Las liquidaciones de préstamos solo superaron una condición necesaria de salud. La selección usa ganadores conocidos y precios de referencia.

| Qué damos por ganado | Media con 1.250 € | Media con 2.000 € | Mediana con 2.000 € | Meses ≥ 800 € con 2.000 € |
|---|---:|---:|---:|---:|
| Sin mantenimiento, todo | 308,36 € | 394,74 € | 19,62 € | 2 |
| Mantenimiento comprobado, todo | 383,14 € | 472,44 € | 27,29 € | 2 |
| Ampliado, todo | 877,69 € | 970,24 € | 581,67 € | 4 |
| Ampliado, 50 % | 423,85 € | 470,12 € | 275,83 € | 2 |
| Ampliado, 25 % | 196,92 € | 220,06 € | 122,92 € | 0 |
| Ampliado, 10 % | 60,77 € | 70,02 € | 31,17 € | 0 |

El escenario ampliado exige retener el 82,98 % del valor con 2.000 € o el 91,44 % con 1.250 € para promediar 800 €. Aun reteniéndolo todo, en ocho meses falta margen. Solo con los once meses cerrados las medias ampliadas al 100 % son 911,01 € y 996,94 € por orden de banca creciente. Ambos alcanzan el objetivo en cuatro meses. Con mantenimiento comprobado, las medias de esos once meses bajan a 397,12 € y 479,51 €.

## Calendario compartido en euros

| Mes | Comprobado 1.250 | Comprobado 2.000 | Ampliado 1.250 | Ampliado 2.000 | Ampliado 2.000 al 25 % |
|---|---:|---:|---:|---:|---:|
| Enero | 2.285 | 2.287 | 3.199 | 3.201 | 778 |
| Febrero | 1.624 | 2.184 | 2.238 | 2.836 | 687 |
| Marzo | 2 | 2 | 957 | 957 | 217 |
| Abril | -12 | 53 | 620 | 685 | 149 |
| Mayo | -13 | -13 | 421 | 421 | 83 |
| Junio | 465 | 664 | 834 | 1.033 | 236 |
| Julio | -29 | -29 | 325 | 325 | 59 |
| Agosto | -10 | -10 | 487 | 487 | 99 |
| Septiembre | -30 | -30 | 370 | 370 | 70 |
| Octubre | -28 | -28 | 271 | 271 | 45 |
| Noviembre | 115 | 196 | 301 | 381 | 73 |
| Dic. parcial | 229 | 395 | 511 | 677 | 147 |

De julio a octubre faltan oportunidades con margen. Incluso en el ampliado con 2.000 € al 100 % fueron unos 325 €, 487 €, 370 € y 271 €. Reservar el capital solo 60 segundos en vez de una hora mejora la media ampliada a 1.486 € con 2.000 €, pero la mediana sigue en 585,71 € y solo cinco meses superan el objetivo. Incluso sumar todas las filas que caben individualmente, admitiendo solapes, solo da cinco meses de 800 €. Esta última suma puede duplicar oportunidades y sirve para comprobar la estacionalidad.

La hipótesis favorable incluye 38.324 operaciones con 2.000 €. Si se pide al menos 1 € por operación y se vuelve a seleccionar, quedan 1.648 y la mediana al 100 % es 482,19 €. Un fallo de unos pocos euros puede consumir el margen de numerosas tareas pequeñas. En el escenario con mantenimiento comprobado hay 461 operaciones y el 86,65 % del margen se concentra en los tres mejores meses.

## Liquidaciones y subastas

| Plataforma | Eventos utilizables | Con precio y banca de hasta 2.000 € | Margen filtrado positivo | Salud menor que 1 en B−1 | También en B−2 |
|---|---:|---:|---:|---:|---:|
| [[Aave V3]] | 17.262 | 5.527 | 2.761 | 1.791 | 1.050 |
| [[SparkLend]] | 2.931 | 2.278 | 240 | 150 | 113 |
| [[Morpho Blue]] | 4.822 | 427 | 158 | 58 | 34 |
| Total | 25.015 | 8.232 | 3.159 | 1.999 | 1.197 |

De esas 1.197 filas, 852 cabían también con 1.250 €. Hay 104 direcciones liquidadoras en Aave, 32 en Spark y 14 en Morpho dentro del último filtro. No equivalen al número de operadores. El margen de Aave se acumula en caídas simultáneas. La prueba previa de 4,14 segundos en Liquity no mide la velocidad de este sistema conjunto. Se supone observación al cierre B−2 e inclusión en B−1. Competir por el propio bloque ganador requeriría otra estrategia.

[[Sky - Subastas]] acreditó 22.748,28 DAI en 64 eventos de 42 transacciones. La llamada directa al cierre anterior revirtió en los 64 con Dog/not-unsafe. No se asigna ingreso a esa ruta. Las actualizaciones de oráculo coordinadas en el mismo bloque no se han probado.

## Por qué Convex cambia el resultado

En [[Convex Finance]] se reconstruyeron 108.195 transferencias de referencia en 41.491 transacciones. El incentivo implícito ascendió a unos 74.742 € brutos. Dos direcciones recibieron pagos coincidentes por unos 35.352 € y 14.932 €, el 67,3 % entre ambas. El [reparto publicado](https://docs.convexfinance.com/convexfinance/faq/fees) y el [contrato](https://github.com/convex-eth/platform/blob/main/contracts/contracts/Booster.sol) permiten separar la parte del ejecutor.

1. Se repitieron 1.900 transacciones distintas. La cantidad reconstruida coincidió con la pagada dentro de una millonésima de CRV en todas. Las 1.787 de al menos 5 € de margen sumaban aparentemente 56.244,31 €. Dos bloques antes, solo 20 mantenían margen positivo, unos 930,37 € en todo el periodo. La prueba usa llamadas públicas directas desde Multicall3, sin reproducir instrucciones auxiliares de otros intermediarios.
2. De las diez mayores de cada mes, solo 3 de 120 devolvían al menos el 95 % del pago en B−2 y ninguna en B−25. Las 112 que involucraban un único pool revirtieron en B−1, 110 con crvChange y dos con un error de transferencia. En otras 120 elegidas al azar, diez por mes, 90 conservaban al menos el 95 % en B−2. Al sumar solo márgenes positivos en esa segunda muestra quedaban 2,05 € de 190,56 € aparentes. Contar aciertos sin mirar su valor distorsiona la conclusión.
3. En 47 de las 120 mayores se detectaron 6.769,77 € en transferencias internas directas al beneficiario del bloque sobre 7.281,05 € de margen de esas 47. La mediana de la proporción fue 98,36 %. No se descuenta por segunda vez de operaciones ya excluidas. En [este caso del 28 de septiembre](https://etherscan.io/tx/0x5476cdaa88170dbb0517a99d150b8ea44b6028d37b50b9c529aa045d84d8f902) el margen a precio de referencia era 285,87 € después de gas y recorte. El pago adicional fue 283,53 €. Quedaban 2,34 € por estimación. La llamada anterior fallaba.

[[Aura Finance]] sumó unos 1.336 € brutos implícitos en 3.582 transacciones y 787 € al conservar solo márgenes positivos. El Booster examinado figuraba apagado al inicio de junio. Se deja en la versión ampliada como referencia histórica. No contar con este flujo a futuro.

## Decisión y siguiente investigación

Subir de 1.250 € a 2.000 € añade 89,30 € mensuales en el escenario del 100 % con mantenimiento comprobado. No se estudió el universo de deudas mayores de 2.000 €, por lo que este dato no mide el rendimiento marginal de 5.000 € adicionales.

Si se retoma ZitsKeepers, averiguar si se pueden anticipar las ventanas programadas de Convex con margen después de la competencia. Exigir una señal generada antes del ganador, registro de los fallos, simulación de venta y coste de inclusión. No contabilizar como captura una mera simulación exitosa.

Para diversificar fuera de los protocolos, contrastar primero [[Contrasplits]] y [[Derechos de suscripción]] con avisos oficiales, política del intermediario sobre fracciones y fechas reales de inmovilización. Son hipótesis pendientes. Filtrar por volumen mensual verificable antes de desarrollar. Ver [[Cartera de ZitsKeepers]].
