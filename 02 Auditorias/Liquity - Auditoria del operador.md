---
fecha: 2026-12-28
estado: pagos-verificados
tags: [auditoria, ethereum, liquidaciones]
---
# Liquity · Qué hizo el operador y qué podemos replicar
[[00 Inicio]] · [[Liquity V2]] · [[Capital propio y socio]] · [[Prueba sin dinero]]

> [!important] Decisión
> Investigar en simulación. La ruta financiera está comprobada. La información pública no identifica su infraestructura privada, su beneficio empresarial ni nuestra tasa de éxito. **No comprometer los 5.000 € para competir en esta ruta.**

## Resultado comprobado
El contrato aparece en mayo de 2025. De sus 28 transacciones externas observadas, una es el despliegue y 27 son llamadas satisfactorias desde el mismo remitente, con selector 0x35d5d79a. El 20 de junio de 2025 observamos dos pagos menos gas por 243,95 € en total y el 10 de octubre uno por 563,83 €. En 2026 el último fue el 5 de junio. Corte del inventario de operaciones de 2026 en el bloque 26.729.800 del 28 de diciembre, a las 15:45:11 UTC.

| Mes de 2026 | Eventos de todo V2 | Ejecuciones del remitente | Receptor menos gas |
|---|---:|---:|---:|
| Enero | 12 | 10 | 2.090,06 € |
| Febrero | 17 | 12 | 4.277,05 € |
| Marzo y abril | 0 | 0 | 0 € |
| Mayo | 1 | 0 | 0 € |
| Junio | 13 | 2 | 130,87 € |
| Julio a septiembre | 0 | 0 | 0 € |
| Octubre | 1 | 0 | 0 € |
| Noviembre | 1 | 0 | 0 € |
| Diciembre parcial | 7 | 0 | 0 € |
| **Periodo** | **52** | **24** | **6.497,97 €** |

El total se calcula antes de redondear. La investigación anterior contabilizó 55 liquidaciones al sumar tres de V1. La cuota comparable es 24/52, un 46,2 % de los eventos V2. En un evento puede haber varias posiciones. La mediana mensual del flujo fue 0 €. La media de los doce meses, con el último parcial, fue 541,50 €. Tres operaciones explican 3.628,42 €, el 55,8 %. Sin ellas quedarían 2.869,56 € en todo el periodo. La mediana por ejecución fue de 105,86 €.

## Cómo funciona
1. El protocolo permite liquidar posiciones cuyo valor de garantía respecto a la deuda cae bajo el mínimo aplicable. Se necesitan el precio que usa el contrato, la deuda actualizada y las reglas de la rama. El precio de una plataforma externa por sí solo no basta.
2. En los datos de las 24 llamadas de 2026 aparecen la dirección del gestor de posiciones, el activo, un entero con dos campos y una lista de identificadores. Se cotejaron 28 identificadores con los eventos de posición de los recibos. Cuatro llamadas agruparon dos posiciones. La forma de selección y el software del operador siguen sin conocerse.
3. La compensación V2 es de 0,0375 WETH más el menor entre el 0,5 % de la garantía y dos unidades del activo por posición. El protocolo absorbe o redistribuye la deuda. No se observa al ejecutor adelantando el préstamo. Consultar [reglas de Liquity](https://docs.liquity.org/v2-faq/borrowing-and-liquidations) y [código del gestor](https://github.com/liquity/bold/blob/main/contracts/src/TroveManager.sol).
4. En 17 llamadas se recibió WETH. En cuatro se convirtió wstETH y en tres rETH a WETH en la propia transacción. Los recibos muestran los intercambios en los pools [wstETH](https://etherscan.io/address/0x109830a1aaad605bbf02a9dfa7b0b92ec2fb7daa) y [rETH](https://etherscan.io/address/0x553e9c493678d8606d6a5ba284643db2110df823). El coste de ese intercambio ya está en el resultado. No hay que restarlo otra vez.
5. El contrato desenvuelve WETH y reparte ETH en la propia transacción. Los flujos internos de las 27 llamadas cuadran hasta el último wei. En las 24 de 2026 el destinatario del pago adicional coincide con el beneficiario del bloque. El remitente paga gas aparte. Los pagos directos no identifican por sí mismos al proveedor de envío.

## El reparto, reconstruido
El contrato no figuraba con código verificado en la consulta. Esta es una inferencia de los datos de entrada y flujos, no una copia del contrato. Para el tercer entero de la llamada, el resto de dividir por 256 da el porcentaje y el cociente entero da una deducción en wei. El pago al beneficiario coincide en 27 de 27 casos con la parte entera de (ETH liberado en wei − deducción) × porcentaje / 100. El resto llega al receptor. La deducción parece una estimación de costes y difiere del gas real. En 2026 se observan 16 llamadas al 10 % y ocho al 25 %. La propina máxima estándar indicada fue 1 wei por unidad de gas en esas llamadas.

| Flujo de 2026 | Valor orientativo |
|---|---:|
| ETH liberado por el contrato | 8.113,46 € |
| Pagos directos al beneficiario de cada bloque | −1.530,79 € |
| Entrega al receptor recurrente | 6.582,66 € |
| Gas soportado por el remitente | −84,69 € |
| **Receptor menos gas** | **6.497,97 €** |

En los mismos bloques se encontraron pagos posteriores desde esos beneficiarios al remitente por unos 212,66 €. El emparejamiento toma el primero posterior en cada bloque por orden de ejecución. Podrían ser devoluciones o pagos por otra causa. Se excluyen del resultado. No se ha probado que el remitente y el receptor compartan propietario, que los ETH se vendieran por euros ni el coste de infraestructura, de otras carteras o de intentos privados. La búsqueda de un operador destacado introduce sesgo de selección.

## Ejemplo trazable
[6 de febrero, bloque 24.394.089](https://etherscan.io/tx/0xbf95e4b8971d37f544c664f7b79e27c279c1790198078b9f1b26fa93b24f9600). Se recibieron 0,0375 WETH y 1,21377125 wstETH. El intercambio produjo 1,48613469 WETH. De los 1,52363469 ETH resultantes salieron 0,38060022 ETH al beneficiario del bloque y 1,14303447 ETH al receptor. El gas equivalía a 1,70 €. Quedan unos 1.996,33 € al cierre diario. Esto explica por qué la estimación anterior a precio de oráculo difería del pago efectivo.

## Competencia y tiempo
Se vinculó cada evento con la última actualización previa de ETH/USD de Chainlink por bloque e índice de registro. En los 39 eventos de WETH el precio coincide al céntimo. Para las garantías derivadas, ETH/USD es solo una referencia del momento. La distancia al precio no demuestra cuándo se pudo liquidar. No se ha completado una simulación histórica del primer bloque elegible de todas las posiciones.

- Las 24 del operador llegaron entre uno y ocho bloques después de la actualización, con mediana de tres bloques o 36 segundos.
- De las otras 28, siete coincidieron con el bloque de actualización y trece llegaron en el siguiente. Al comparar solo WETH, 16 de las 22 ajenas llegaron en esos dos primeros bloques, frente a cinco de 17 del operador.
- Después del 5 de junio se observaron diez eventos V2 y ninguno del remitente estudiado. Cinco fueron en el mismo bloque y tres en el siguiente. No sabemos si el operador dejó de intentarlo o perdió competitividad.
- Un programa que espere a ver el bloque confirmado ya no podría entrar en el mismo bloque. Una alerta para operar manualmente tendría poco margen. La cuestión a demostrar es la velocidad de inclusión, además de la detección. Véanse [precios de inclusión](https://docs.flashbots.net/flashbots-auction/advanced/bundle-pricing) y [gas de Ethereum](https://ethereum.org/developers/docs/gas/).

## Capital
El historial del remitente se reconstruyó sumando entradas y salidas de 550 transacciones externas y 425 movimientos internos, incluido el gas. El saldo calculado coincidió con el consultado antes del bloque 24.355.458 y al cierre. En 2026 al comenzar los bloques de las 24 operaciones había entre 0,4997 y 0,7552 ETH, unos 718,17–1.259,54 €, con mediana 1.041,70 €. Es una cartera utilizada también para otros fines.

Las 24 llamadas enviaron cero ETH como valor. La reserva de red calculada como límite de gas por precio máximo llegó a 16,11 € por operación. El gasto efectivo más alto fue 12,06 € y el mayor gasto diario en las 24 fue 34,20 €. Los 81 movimientos internos del contrato para sus 27 llamadas cuadran en tres por operación. Las recompensas financiaron los pagos directos. Nada de esto establece el coste total de reproducir el negocio ni obliga a mantener 1.260 € en ETH. El despliegue de 2025 consumió cerca de 0,00086 ETH, fuera de los resultados.

## Evidencia y límites de la comprobación
[Remitente](https://etherscan.io/address/0x0000000008eb6fbf5fa81ce1f058a30437660055) · [Contrato](https://etherscan.io/address/0x94d456a424758162298d3b70be68ed9d18659fb9) · [Receptor](https://etherscan.io/address/0x0012a1543c7b2b8b42c8fdfee40a96acf110e3f5) · [Contratos V2](https://github.com/liquity/bold/blob/main/contracts/addresses/1.json) · [Agregador ETH/USD](https://etherscan.io/address/0x7d4e742018fb52e48b08be73d041c18b21de6fb5)

[[Pagos27.csv]] · [[Rivales52.csv]] · [[Meses.csv]] · [[Extractos.zip]] · [[verificar.py]]. Los CSV usan punto y coma y coma decimal. Fechas UTC, ETH al cierre diario de Kraken. El archivo comprimido incluye las transacciones, los recibos, los movimientos internos seleccionados, eventos de precios y los recibos de otros participantes. El verificador Python funciona sin red y comprueba la contabilidad y la fórmula sobre esos extractos. No comprueba identidad ni rentabilidad futura. En los registros de 2025, −1 en el desfase indica dato no medido.

Fuentes de lectura pública: [Routescan](https://routescan.io/), [Ethereum PublicNode](https://ethereum-rpc.publicnode.com), [Kraken OHLC](https://api.kraken.com/0/public/OHLC?pair=ETHEUR&interval=1440) y una consulta histórica de saldo con dRPC. Las llamadas de comprobación de elegibilidad histórica sufrieron límites de acceso. No se extrapolaron las pocas respuestas disponibles. No se conectó ninguna cartera ni se enviaron operaciones.

## Actualización posterior del 28 de diciembre
[[ZitsKeepers - Ventanas de liquidacion]] ya reconstruyó la elegibilidad histórica. Consultar esa nota para la decisión vigente y [[Método y comprobaciones]] para los límites. La inclusión real sigue sin medir.
