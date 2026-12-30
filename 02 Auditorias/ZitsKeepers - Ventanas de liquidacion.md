---
fecha: 2026-12-28
estado: simulacion-retrospectiva
tags: [liquity, zitskeepers, competencia]
---
# ZitsKeepers · ¿Qué habríamos cobrado?
[[00 Inicio]] · [[Liquity V2]] · [[Liquity - Auditoria del operador]] · [[Método y comprobaciones]] · [[Simulador.html]]

> [!important] Decisión
> Pausar el desarrollo como fuente de 800 €/mes. No aceptar los 5.000 € para esta vía. Mantener como complemento experimental. El resultado propio histórico es desconocido. Se midió el tiempo para detectar y simular. La inclusión por delante de rivales sigue sin validarse.

## Las 27 ejecuciones, junio de 2025 a junio de 2026
El tercero recibió el equivalente de 7.305,75 € después del gas en 27 transacciones. Repetimos las condiciones históricas de sus 31 posiciones una por una. Para cada lote buscamos el primer cierre de bloque de la última ventana continua en que se podían liquidar todas. Se usaron posiciones que ya habían ganado en el pasado, de modo que esta prueba estima plazos y márgenes de esos casos, no una cartera autónoma.

| Demora después de la señal | Antes | Empate | Tarde | Margen de las anteriores si se ganan todas |
|---|---:|---:|---:|---:|
| Un bloque | 19 | 8 | 0 | 2.549,25 € |
| Dos bloques | 15 | 4 | 8 | 1.773,91 € |

Las ocho disputas del primer bloque explican 4.248,31 € de los pagos históricos, el 58,1 %. No se asume que las habríamos ganado ni que se habrían perdido necesariamente. En la tabla aportan cero. Las 19 restantes produjeron 3.057,44 € al tercero. Nuestra valoración usa el precio anterior a su ejecución y otros costes. Un bloque suele durar 12 segundos, pero hubo un intervalo omitido. Se comparan alturas, no solo el reloj.

## Corrección de la lectura anterior
El desfase ETH/USD difería de la ventana del lote en cinco de los 24 casos de 2026. En el [pago de unos 1.996 €](https://etherscan.io/tx/0xbf95e4b8971d37f544c664f7b79e27c279c1790198078b9f1b26fa93b24f9600), el precio relevante era el de wstETH. El ratio de cobertura pasó del 120,15 % al 118,85 %, por debajo del mínimo del 120 %. Al cierre del bloque 24.394.087 fallaba, en el 24.394.088 funcionaba y al terminar el 24.394.089 la posición ya estaba cerrada. La distancia real fue de un bloque frente a siete desde el precio ETH/USD. La de 1.023 € también se disputaba en el primer bloque.

En un lote con dos posiciones del 6 de febrero, una ya admitía liquidación 12 bloques antes, la otra solo seis. Se valora el lote desde la segunda, sin adjudicarnos dos veces una recompensa. En 28 ejecuciones de otras direcciones de 2026, cinco no admitieron ninguna liquidación del conjunto al cierre anterior y once mostraron solo un bloque de margen para al menos una posición. Es una comparación de competencia, no se suman esas oportunidades.

## Cronómetro de esta sesión
Sondeo desde este equipo, tres ramas, 179 posiciones por ciclo. Tras excluir el primer arranque se observaron 30 alturas consecutivas. Se completaron 29 ciclos y falló uno por cabecera no disponible. No hubo liquidaciones nuevas en estos ciclos. Se añadió una simulación histórica conocida como control de coste temporal.

| Medición desde la marca del bloque | Resultado |
|---|---:|
| Mediana hasta completar los cálculos y el control | 4,138 s |
| Percentil 95 por rango más próximo | 5,634 s |
| Máximo de los ciclos completos | 5,703 s |
| Solo escaneo de posiciones, mediana | 0,306 s |

El cronómetro incluye publicación, proveedor, sondeo, reloj local y consultas. No incluye una firma real, el envío, la cola de un constructor, el orden final, ni una consulta en vivo de intercambio para cada activo. La prueba duró unos seis minutos, sin estrés. El tiempo añadido es una hipótesis.

## Escenarios según la latencia
Al añadir cinco segundos a cada muestra válida, las 29 completan el presupuesto de 12 segundos. Se cuenta el ciclo fallido como ingreso cero. Con ocho segundos añadidos, 13 caben en un bloque, 16 en dos. Se aplican estos pesos por igual a todos los eventos. Es un ejercicio de sensibilidad, sin evidencia de que los bloques volátiles se comporten igual.

| Demora adicional | 27 casos, todo el margen adelantado | Solo 2026 | Solo 2026, capturando la mitad |
|---|---:|---:|---:|
| 2 o 5 s | 2.464,27 € | 2.274,74 € | 1.137,37 € |
| 8 s | 2.050,76 € | 1.965,80 € | 982,90 € |

En 2026, con cinco segundos añadidos, capturar el 50 % del margen y pagar 30 €/mes de infraestructura dejaría **777,37 € en el periodo o 64,78 €/mes** antes de impuestos. Con el 100 % quedarían 159,56 €/mes. Al 0 % se perderían los costes fijos y cualquier gasto fallido. El 50 % es ilustrativo, no una estimación de probabilidad. Para los 27 casos completos el mismo ejemplo da 1.232,14 € antes de costes fijos. No mezclar los tres pagos de 2025 con la media anual.

## Meses que superan la prueba
Sin fallos de lectura y ganando todas las operaciones estrictamente anteriores, con pago del 25 %, gas y conversión, antes de servidor:

| Mes | Un bloque | Dos bloques |
|---|---:|---:|
| Junio de 2025 | 196,07 € | 0 € |
| Octubre de 2025 | 0 € | 0 € |
| Enero de 2026 | 1.309,23 € | 807,32 € |
| Febrero de 2026 | 941,82 € | 865,00 € |
| Junio de 2026 | 102,13 € | 101,59 € |
| Otros meses observados | 0 € | 0 € |

2026 se corta el 28 de diciembre. Los dos escenarios usan una fracción del 25 % de la recompensa para inclusión, 1.000.000 de unidades de gas al precio base del bloque de entrada y un 0,5 % de conversión sobre el resto. Cambiar al 10 % o al 50 % ofrece 3.080,20 € o 1.664 € aproximadamente en las 27, si se ganan todas las anteriores a un bloque. Pagar menos podría reducir la probabilidad de entrar.

## Banca y riesgo
La partida máxima de gas modelada fue de 23,43 € por llamada. Los resultados son iguales simulando 1.250, 2.000, 6.250 y 7.000 € porque el incentivo financia la inclusión en este modelo. No se ha estimado la reserva necesaria para el conjunto de un negocio. Un ejemplo de 20 fallos con 4 € de gas cada uno restaría 80 € adicionales. Las transacciones perdedoras del mundo real podrían revertir o no publicarse. No se ha supuesto un porcentaje de fallos inventado.

## Próxima condición de reapertura
Registrar señales nuevas con criterios fijados antes de conocerse el ganador. Medir el tiempo hasta que una simulación habría estado lista para entregarse al constructor y contrastarlo con el bloque real. Incluir días sin señales, competencia, errores y posibles cambios de cuota. Solo reabrir el desarrollo completo si se demuestra suficiente flujo adicional o un método medido de ganar disputas del primer bloque. No se autorizó ni hizo envío real.
