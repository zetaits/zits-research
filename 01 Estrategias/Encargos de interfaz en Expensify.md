---
estado: Fuera de foco
revision: 2026-12-29
tags: [estrategia]
aliases: [Expensify App, MelvinBot, Expensify Help Wanted]
confianza: media
filtro_1250: fuera
filtro_2000: fuera
---
# Encargos de interfaz en Expensify
[[Recompensas de software abierto]] · [[Método de selección]] · [[Mapa de estrategias]]

## Hipótesis y acceso
El operador publica fallos de interfaz y contrata por incidencia. Hay demanda y una tarifa pública. La [guía](https://github.com/Expensify/App/blob/main/contributingGuides/CONTRIBUTING.md) distingue encargo directo de 175 USD y convocatoria Help Wanted de 250 USD si la etiqueta precede a la asignación. Un recién llegado necesita propuesta aceptada y contrato Upwork. Solo puede llevar su primera tarea hasta integración antes de proponer otra. [MelvinBot](https://github.com/Expensify/App/blob/main/contributingGuides/HOW_TO_WORK_WITH_MELVINBOT.md) tiene prioridad de revisión. Pago como pronto siete días después de producción, con trabajo correctivo generalmente sin pago adicional, reinicio de espera y posible reducción del 50 % por regresión. Vía alternativa tras 18 meses sujeta a aprobación.

## Prueba y evidencia
[[ControlEncargos.txt]] · [[ComentariosUI.json]] · [[EventosEncargos.py]] · [[EtiquetasEncargos.csv]]. Muestra dirigida de doce incidencias cerradas de botones con precio en título, septiembre a noviembre de 2026. Solo [101152](https://github.com/Expensify/App/issues/101152) registró Help Wanted en el historial consultado, durante unas 24 h 38 min. De 34 comentarios con encabezado de propuesta, siete del bot, sin inferir cuántos fueron válidos. Diez incidencias incluyen apuntes de revisor o Contributor+. No aplicar retroactivamente la guía actual para atribuir importes. La muestra condicionada al cierre no estima oportunidades diarias.

Control fuera de muestra. En [106940](https://github.com/Expensify/App/issues/106940#issuecomment-7928581332), creada el 15 de noviembre, Expensify marca el 21 de diciembre 250 USD pagados al colaborador por Upwork. El importe del revisor está pendiente en ese comentario. Se distinguieron ambos papeles tras crítica independiente. Es una declaración del pagador, sin conciliación de banco ni prueba de que sea un debutante.

## Resultados y costes
[Comisión Upwork](https://support.upwork.com/hc/en-us/articles/211062538-Learn-about-the-Freelancer-Service-Fee) 0–15 % según contrato. [Banco español en EUR](https://support.upwork.com/hc/en-us/articles/211063888-How-to-withdraw-earnings-with-Direct-to-Local-Bank) y [0,99 USD por giro](https://support.upwork.com/hc/en-us/articles/211060578-What-are-the-fees-limits-and-timing-of-Direct-to-Local-Bank-payments). Identificación y disponibilidad personal pendientes. Simulación a 0,90 €/USD, una retirada al mes, sin otros fijos ni gastos profesionales. Ejecutar python ResumenEncargos.py en la carpeta de [[ResumenEncargos.py]] para regenerar [[EconomiaEncargos.csv]].

| Banca | Trabajos para 100 / 800 € al 15 % | Con una penalización por trabajo | Media histórica, mediana, peores intervalos y meses vacíos |
|---|---:|---:|---|
| 1.250 € | 1 / 5 | 2 / 9 | ND |
| 2.000 € | 1 / 5 | 2 / 9 | ND |

## Riesgo y trabajo
Cinco encargos permiten menos de 12 h por éxito si el presupuesto conjunto es inferior a 60 h/mes, incluyendo propuestas rechazadas y soporte. Aprendizaje, horas por entrega y recurrencia sin medir. Sin inventario. Dos penalizaciones reducen el ingreso esperado en 191,25 € al 15 %, tres en 286,88 €. No constituyen por sí mismas pérdida de principal. Impago o bloqueo conjunto de cinco trabajos superaría ambos límites si el saldo ya fuese realizable. Caída y recuperación sin medir.

## Decisión y registro
- 29-12-2026 · Fuera del foco por contratación competitiva y revisión individual recurrente. Reconsiderar solo con acceso repetido por regla objetiva, horas completas y pagos de novatos. No se postuló ni accedió a cuentas.

### Comprobación de recurrencia del 29-12-2026
[[SeguimientoEncargos.json]] conserva las tres consultas y los comentarios seleccionados. Entre incidencias creadas desde el 01-12-2025 hasta el corte solo apareció la 106940 asignada a danlopes18-ctrl. Al cruzar tres casos por menciones y catorce por interfaz, las dos menciones de pago al colaborador remiten a esa misma entrega. No queda acreditado un segundo mes. El límite de búsqueda y el filtro de texto pueden omitir pagos. No se puede estimar una tasa de éxito.
