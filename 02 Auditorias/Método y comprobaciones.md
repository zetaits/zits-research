# Método y comprobaciones · 28 de diciembre de 2026
[[ZitsKeepers - Ventanas de liquidacion]] · [[Catálogo de evidencia]]

## Prueba histórica
Usamos los recibos de [[Pagos27.csv]] y [[Rivales52.csv]]. Se consultó el estado final de Ethereum por altura mediante eth_call, sin firma ni envío. Por cada ID del operador se simuló la función pública batchLiquidateTroves en la rama correspondiente desde el bloque real hacia atrás. La dirección simulada era no nula para no provocar rechazos de transferencias ERC20. Se exigió éxito y, en el borde previo, el error NothingToLiquidate. Para las 31 posiciones se obtuvo una ventana continua y el estado posterior de cierre. No se afirma que fuera la primera ventana de toda la vida de la posición.

El lote se considera íntegramente elegible desde la fecha de la última posición en entrar en umbral. La función por lotes puede ignorar posiciones todavía no aptas, por eso se probó cada una por separado. Para las 28 operaciones de terceros solo se midió éxito del lote con al menos una posición. No comparar esos plazos como si fueran idénticos.

Se enumeraron mediante getTroveIdsCount, getTroveFromTroveIdsArray y getLatestTroveData todas las posiciones de las tres ramas en 64 estados distintos, incluyendo 12 controles separados por 224.000 bloques. Se leyeron los mínimos del registro y fetchPrice de cada rama. Hubo 12.531 observaciones, incluidas repeticiones. Las 31 posiciones del operador aparecieron en el filtro de cobertura en su estado de referencia. Los 12 controles no dieron señales. Los bloques de evento están seleccionados a posteriori. No hubo barrido de todos los bloques del año. Si coincidían más posiciones, solo se contabilizó el subconjunto histórico del operador. No se ha simulado cómo cambiarían los bloques posteriores al intervenir.

## Precios, decisiones y costes
El pago fijo es de 0,0375 WETH por posición y la parte variable es el menor entre el 0,5 % del colateral y dos unidades. Para wstETH y rETH se consultó la conversión al importe del lote en el [Quoter V3](https://etherscan.io/address/0xb27308f9F90D607463bb33eA1BeBb41C27CE5AB6), tramo 100, en el bloque de señal. Se congeló esa cotización y se usó el cierre diario ETH/EUR del estudio previo solo para expresar el resultado. Una orden posterior puede obtener otro precio. El gas se valora a la tarifa base histórica del siguiente o segundo bloque. El dato de gas futuro sirve para valorar, no como señal de selección. Si el bloque llega en empate o tarde el pago modelado es cero. No se incluyen beneficios de posibles devoluciones.

Margen = ETH convertido × cierre del día × (1 − pago de inclusión) × 0,995 − coste de gas. Se omiten entradas de margen no positivo. No se conoce el precio de otras ofertas privadas. En una operación tardía la columna de gas del segundo bloque puede repetir la del ganador, pero no se usa para contar ganancias.

Los ciclos se midieron con consultas HTTP a Ethereum PublicNode, deteniendo el sondeo un segundo entre ciclos y añadiendo una llamada histórica de control al proveedor de archivo. Marca de tiempo local menos hora del bloque, sin calibración del desfase del reloj. Se descartó la primera lectura al iniciar. El bloque 26.730.527 no completó la medición. La simulación reutilizada controla el tiempo de consulta, no reproduce una liquidación real en condiciones de congestión. Las muestras se comparan con una ranura nominal de 12 s. No se simula el corte de cada constructor. 

[Reglas de Liquity](https://docs.liquity.org/v2-faq/borrowing-and-liquidations) · [Gestor de posiciones](https://github.com/liquity/bold/blob/main/contracts/src/TroveManager.sol) · [Bloques Ethereum](https://ethereum.org/developers/docs/blocks/) · [Consultas de estado](https://geth.ethereum.org/docs/interacting-with-geth/rpc/ns-eth) · [Competencia por la inclusión](https://docs.flashbots.net/flashbots-auction/advanced/bundle-pricing).

## Archivos de esta repetición
- [[Oportunidades.csv]] y [[Posiciones.csv]] incluyen inicio, ventana, garantía y secuencias de éxito. La primera cifra de la secuencia corresponde al bloque ganador, las siguientes retroceden un bloque cada una.
- [[Otros.csv]] y [[Universo.csv]] separan competencia y controles. [[Latencia.csv]] contiene los ciclos válidos.
- [[Escenarios.csv]], [[Flujo mensual.csv]] y [[Sensibilidad.csv]] contienen las simulaciones económicas. El simulador HTML se abre en el navegador desde el explorador de archivos.
- [[Estados.zip]] reúne resultados normalizados. Los archivos con sufijo -nz contienen simulaciones por distancia, los de prefijo all contienen las posiciones por rama con ID, deuda y garantía en unidades enteras. Los prefijos meta, prior y quote identifican cabeceras, comprobaciones del umbral y cotizaciones. Los índices de caso en los nombres parten de cero.
- [[comprobar.py]] se ejecuta con Python 3 dentro de la carpeta Repeticion y valida los cálculos guardados sin consultar la red. No acredita inclusión ni revalida el estado por consenso.
