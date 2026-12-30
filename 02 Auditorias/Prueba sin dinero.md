# Prueba sin dinero
[[Liquity V2]] · [[Capital propio y socio]] · [[Mapa de estrategias]]

**Pregunta pendiente** ¿Podría nuestro observador detectar posiciones liquidables antes que el ganador y conservar margen después de pagar la inclusión?

1. Usar histórico con estados de Ethereum anteriores a las liquidaciones. Incluir todos los eventos, los de terceros y periodos sin eventos. Reconstruir el universo de posiciones con información disponible en cada instante. Usar únicamente los IDs ganadores introduce sesgo.
2. Para cada posición, determinar el primer bloque donde una simulación con estado público anterior da éxito y estimar la salida real a ETH. Comprobar deuda, intereses, oráculos, liquidez y condiciones del protocolo. Si solo se dispone del estado final del bloque, anotar esa limitación.
3. Separar coincidencia con el bloque de actualización, margen de uno, dos o más bloques y casos indeterminados. Registrar detección local, retraso de datos, simulación, disponibilidad de inclusión y resultado observado. No contar como ganada una oportunidad por haberla visto.
4. Valorar recompensa, deslizamiento, gas, pago de inclusión, fallos y gastos fijos. Probar qué cambia con distintas demoras y costes de competir. No atribuir automáticamente al ganador la totalidad del valor de una transacción con varias operaciones.
5. Congelar los criterios antes de observar el siguiente periodo. Probar sin cartera ni firmas. Registrar también días sin cobros y comparar las bancas de 1.250, 2.000, 6.250 y 7.000 € con el mismo conjunto de señales.

**Regla de decisión propuesta.** Si la repetición sin información futura no alcanza 800 € mensuales después de costes en una ventana representativa, clasificar como complemento. Exigir evidencia fuera de muestra antes de invertir. Si solo se ven pocas liquidaciones, mantener el estado de incertidumbre. No deducir una tasa anual de una caída brusca. Por ahora no hay pruebas de dinero perdido por falta de saldo.

## Registro para la próxima sesión
| Bloque | Posición | Precio y hora | Primera elegibilidad | Ganador | Margen | Coste | ¿Llegábamos? | Motivo |
|---|---|---|---|---|---:|---:|---|---|

## Actualización posterior del 28 de diciembre
[[ZitsKeepers - Ventanas de liquidacion]] ya reconstruyó la elegibilidad histórica. Consultar esa nota para la decisión vigente y [[Método y comprobaciones]] para los límites. La inclusión real sigue sin medir.
