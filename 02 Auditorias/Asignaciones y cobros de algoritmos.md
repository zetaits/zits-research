# Asignaciones y cobros de algoritmos
30-12-2026 · [[Asignaciones por concurso en Quantiacs]] · [[Suscripción a DarwinIA Silver]] · [[ComprobarAsignaciones.py]] · [[ConsultasAsignaciones.txt]]

**Conservar solo la comprobación gratuita de Quantiacs.** Las dos plataformas pagan en función de resultados posteriores y pueden arrojar meses sin giro. La evidencia distingue cuatro momentos distintos. Entrar, recibir un nominal, generar derecho a honorarios y recibir dinero en cuenta.

## Quantiacs, qué ocurrió en Q23
La [tabla de septiembre a diciembre de 2025](https://quantiacs.com/leaderboard/23) corresponde a estrategias largas y cortas sobre acciones del S&P 500. Los extractos públicos indexados se solapaban. Se conciliaron por posición 1–200 en [[PosicionesQ23.csv]]. Hay 32 alias y siete asignaciones visibles a cuentas distintas. La suma coincide con los dos millones USD nominales. No hay prueba de que los 200 sean todas las propuestas ni de correspondencia uno a uno entre alias y personas. No atribuir una probabilidad de ganar de 7/32 o 7/200.

| Puesto | Alias | Sharpe del concurso | Asignación visible USD |
|---:|---|---:|---:|
| 2 | trader_wesley | 4,07 | 1.000.000 |
| 5 | nydoctor | 3,30 | 500.000 |
| 6 | emaX.quant | 3,28 | 250.000 |
| 10 | Svyable | 3,09 | 100.000 |
| 11 | blue_warrior | 2,98 | 50.000 |
| 16 | Zorta98 | 2,76 | 50.000 |
| 18 | kyoto.momo91 | 2,62 | 50.000 |

Las cuentas adjudicatarias aportan 39 filas, dos de ellas 15 cada una. La primera fila del ranking por Sharpe del concurso no tiene importe visible. Posición y derecho a cobro son variables diferentes. No adjudicar motivos individuales de exclusión. Hay 73 filas con Sharpe de concurso negativo y 87 con Sharpe fuera de muestra negativo. Las ventanas de la tabla pueden extenderse más allá de la fecha de decisión.

### Prueba de selección adversa
Hipótesis exploratoria, formulada después de obtener la tabla. Si el Sharpe del entrenamiento fuera una buena forma de elegir, ordenar por la columna IS debería conservar muchas filas adjudicatarias. La mediana IS es 1,09 en todo el corte y 0,97 en las siete asignadas. La correlación de Spearman entre IS y el Sharpe de concurso vale −0,208 con rangos medios en empates. Las veinte mayores IS corresponden a seis cuentas y no retienen ninguna asignación. Al incluir las primeras cincuenta y todos los empates, solo una entre 52.

Un segundo contraste evita dar más elecciones a quien envió más programas. Conservar la mayor IS de cada alias recupera tres filas adjudicatarias, también en el extremo desfavorable de empates. Elegir una fila uniformemente por alias daría 3,47 en esperanza, calculado como suma de la proporción adjudicada dentro de cada alias. [[SeleccionQ23.csv]]. Se mantiene el reparto realmente observado, sin simular cómo habría cambiado la clasificación al retirar competidores. Los participantes con una sola fila conservan el resultado mecánicamente. No es una evaluación prospectiva ni una recomendación de invertir el indicador.

### Reconstrucción del incentivo de Q25
Las [bases de Q25](https://quantiacs.com/contest/25) se refieren a otro universo y otro periodo. La clasificación de cuatro meses da opción a un año de cálculo posterior, no a retirar el nominal. Un único premio por participante y tipo, sujeto a filtros y documentación. La organización puede reducir o eliminar la asignación si cae el indicador acumulado frente al cierre. Soporte [distingue adjudicación y desembolso](https://quantiacs.com/community/user/support/posts). Las cifras de la [FAQ](https://quantiacs.com/faq) y de las bases de la edición tienen preferencia sobre respuestas de foro sin edición clara.

La organización fija al cierre del concurso coeficientes para normalizar a 10 % de volatilidad anualizada tanto el sistema como la referencia. A fin de mes se divide el valor escalado de la estrategia por el mayor entre el de la referencia y 1. Si la estrategia pierde en términos absolutos no genera incentivo. Por cada aumento de la marca máxima sobre 1 se obtiene el 10 % de ese aumento multiplicado por el nominal. Acumulación mensual, liquidación trimestral. Se supone rendimiento ya neto de negociación.

| Nominal USD | Incremento de puntuación para 100 €/mes | Para 800 €/mes |
|---:|---:|---:|
| 1.000.000 | 1,73 % | 11,07 % |
| 500.000 | 3,47 % | 22,13 % |
| 250.000 | 6,93 % | 44,27 % |
| 100.000 | 17,33 % | 110,67 % |
| 50.000 | 34,67 % | 221,33 % |

Escenario con doce meses, 30 € fijos y 0,90 €/USD. En 17 meses incluyendo selección y transición, incluso el primer nominal exige 15,68 % para sostener la media de 800 €. [[ExigenciaQ25.csv]] incluye gastos cero y 118,64 € con coste empresarial incremental condicional. No atribuir al organizador estos gastos. [[EjemploMarcaQ25.csv]] parte de dos series ficticias ya escaladas y supone que los trimestres coinciden con los bloques de tres meses. No reproduce las series de Q23 o Q25.

El [testimonio de Tim Bai](https://tim.bai.uno/quantiacs-discontinue-paying-out/) se refiere a Q22. El autor describe una espera desde finales de septiembre, una solicitud de datos bancarios el 17 de octubre y confirmación de pago el 10 de noviembre de 2025. Sin extracto verificable, fecha bancaria exacta ni serie completa. No aplicar retrospectivamente la fórmula de Q25.

### Efecto de la espera
[[CajaAmpliadaQ25.csv]] añade cinco meses previos sin cobro a los doce del ejemplo de 100.000 USD. Se carga el coste antes de recibir pagos. Con 30 € mensuales hay 14 meses sin giro, media de 31,45 €, mediana de −30 €, peor trimestre de −90 € y cero meses desde 800 €. La banca inicial se recuperaría en el mes ocho, después de rebasar el límite de caída en el quinto mes con 1.250 € y en el séptimo con 2.000 €. Caídas simuladas del 19,2 % y 12 %. Sin coste incremental la media sería 61,45 € y la mediana cero. Con 118,64 € hay insuficiencia de saldo al inicio del mes 17 con la banca pequeña y se omiten los resultados finales. Es un estrés que deja continuar después del primer exceso para mostrar el riesgo, no permiso para gastar ni predicción. Sin dato verificable de peor día o semana reales.

## DarwinIA, el coste de esperar
[[RondasSilver.csv]] resume once rondas localizadas en una ventana de doce meses. 102.332 participaciones mensuales y 15.402 asignaciones, un 15,05 % ponderado. Entre 9,35 % y 23,98 % mensuales, mediana 14,01 %. Los 534.825.000 € nominales dan 34.724,39 € de media por asignación. Una misma estrategia puede repetir y acumular varias. El texto pasa de asignaciones en el mes de debut a primeras asignaciones históricas. No agregar esos contadores como conversión de principiantes. Las medianas de rentabilidad de receptores se conocen después de seleccionar a los que han obtenido asignación. No son el rendimiento futuro de la asignación recién concedida.

La organización publica ejemplos de honorarios. [[AnunciosComisiones.csv]] contiene cinco menciones y cuatro alias. LSP aparece dos veces en quince días, con 11.441,99 y 12.410,75 USD indicados por el promotor. No hay historial individual completo ni separación de todas las fuentes de capital. No sumar los anuncios como flujo recurrente de un debutante. Ver las contradicciones de tarifa, suplemento y riesgo en [[Suscripción a DarwinIA Silver]].
