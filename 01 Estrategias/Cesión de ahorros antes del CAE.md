---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
aliases: [Primera cesión de ahorros energéticos, Intermediación antes del CAE]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: El lote público exige garantía de 1.708,29 € y compite directamente un sujeto delegado sin salida firme para el intermediario
reabrir: Primera cesión de menor importe con pago y rechazo cubiertos por comprador habilitado antes de comprometer fondos
---
# Cesión de ahorros antes del CAE
[[Mapa de estrategias]] · [[Método de selección]] · [[Banco de hipótesis]]

## Hipótesis y acceso
H47 · Comprar a quien ya ejecutó la actuación y transferir el ahorro a un sujeto obligado o delegado con oferta previa. El [MITECO](https://www.miteco.gob.es/es/energia/eficiencia/cae/preguntas-frecuentes.html) admite un solo intermediario para convenios desde el 15-12-2024. Exige establecimiento permanente en España para empresarios y profesionales, cadena documental y contraprestación trazable. Los 30 MWh mínimos para solicitar emisión pueden agregarse. Una vez emitidos los certificados, la compraventa queda reservada a sujetos obligados o delegados. Ver [RD 36/2023](https://www.boe.es/buscar/act.php?id=BOE-A-2023-2027).

## Prueba y evidencia
- [San Esteban del Valle, expediente 394/2026](https://www.sanestebandelvalle.es/pdf/perfil/2026-11-09_adjudicacion_CAE_394-2026.pdf) · Actuaciones de 2025, lote indivisible de 207,05325 MWh estimados. El 09-11-2026 ganó Novargi, presente en el [listado de agentes](https://www.miteco.gob.es/es/energia/eficiencia/cae/agentes.html), por 165,01 €/MWh. Adjudicación provisional en importe, 34.165,86 € sin sujeción a IVA. Diez ofertas de pymes, nueve admitidas, mediana 157,01 y segunda mejor 163 €/MWh. La diferencia respecto del mínimo de 115 €/MWh beneficia al ayuntamiento.
- [Acta, p. 3](https://www.sanestebandelvalle.es/pdf/perfil/7%20Acta%20mesa%20de%20subasta.pdf) · [[OfertasCAE.csv]] permite detectar un fallo real. A 0,15 €/MWh el total declarado es unas mil veces superior al producto correcto. La mesa excluyó la oferta. Un control de unidades en hoja de cálculo detecta el único descuadre. Carecemos de acceso a ofertas rivales antes del cierre.
- [Zaragoza, 13-11-2025, punto 14](https://www.zaragoza.es/sede/servicio/agenda-institucional/attachment/6645) adjudicó 978,207 MWh a Global Factor por 165 €/MWh, 161.404,16 € sin IVA. Otra primera venta. [Sanwa](https://www.sanwa.es/es/servicios/caes/preguntas-frecuentes/precio-pago-fiscalidad) anuncia 110 €/MWh a particulares y precio individualizado para intermediarios. Sin oferta vinculante compatible para el segundo tramo ni cobros finales comprobados.

## Resultados después de costes
[[ContrasteCesiones.py]] · [[ResultadosCesiones.csv]]. Contrafactual a posteriori de un lote completo al mes. Superar la mejor oferta en un céntimo costaría 34.167,93 €. Con 30 € hipotéticos de gestión y todo lo demás gratuito, obtener 100 / 800 € exige vender a 165,65 / 169,03 €/MWh. Si el primer precio se paga íntegro y el receptor solo liquida el 95 % del volumen, sube a 174,37 / 177,93. Es una prueba de desfase contractual, sin atribuir esa asimetría al expediente real.

| Banca | Garantía real del ganador | Saldo si se aporta en efectivo | Pérdida máxima admisible | Neto medio, mediana, peor mes y frecuencia reales | Plazo de cobro |
|---|---:|---:|---:|---|---|
| 1.250 € | 1.708,29 € | Faltan 458,29 € | 125 € | ND | ND |
| 2.000 € | 1.708,29 € | 291,71 € | 200 € | ND | ND |

## Riesgo y trabajo
La garantía del 5 % inmoviliza recursos si se deposita en efectivo. Su pérdida íntegra en estrés por incumplimiento excedería ambos límites en una sola operación, aun con aval si hay recurso contra el avalado. No consta ejecución de garantía. Tampoco se verificaron admisión del intermediario en este pliego, coste de aval, calendario efectivo de pagos, comisiones, fiscalidad de reventa ni cobro por cuenta española. Los tres meses de ejecución no miden liquidación. Una misma carencia documental puede invalidar actuaciones agrupadas. Sin serie diaria, semanal, trimestral ni mensual, recuperación, rachas, horas de arranque o mantenimiento medidos.

## Decisión y criterio de reapertura
Cerrar esta vía de subasta. Antes de programar agregación, localizar una primera cesión pequeña sin captación, una tarifa firme publicada por el receptor habilitado y una liquidación coordinada que limite rechazo y garantías a 125 / 200 € en conjunto. Verificar titularidad y ausencia de doble cesión por actuación. Si falta un extremo, parar.

## Registro
- 30-12-2026 · [[ConsultasCesiones.txt]] · Dos adjudicaciones públicas, ninguna reventa emparejada. Sin pujas ni pagos propios.
