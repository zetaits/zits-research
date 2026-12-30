---
estado: Pendiente
revision: 2026-12-30
tags: [estrategia]
aliases: [AWS Marketplace AMI, Amazon Machine Image, AMI de vídeo]
confianza: baja
filtro_1250: pendiente
filtro_2000: pendiente
---
# Licencias AMI por hora
[[Mapa de estrategias]] · [[Método de selección]] · [[Distribución y cobros recurrentes]]

## Hipótesis y acceso
H29 · Ofrecer una imagen de vídeo con licencia propia por hora de instancia. AWS factura al usuario la infraestructura por separado. La UE figura entre las jurisdicciones admitidas. Pendientes condición personal, verificación fiscal, bancaria en USD, soporte y derechos. Distinta de [[Licencias de datos empresariales]].

## Prueba y evidencia
[[ConsultasAMI.txt]] y [[PreciosAMI.csv]] · Tres vendedores, cuatro productos, doce precios. En c5.xlarge, Community 0,12 USD/h según el índice más reciente frente a 0,09 anterior, OvenMediaEngine 0,19 y Ant Enterprise 0,79. La [comisión pública](https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html) es del 20 %. Dos opciones de autoinstalación abierta. Ninguna serie de horas cobradas por vendedor.

## Resultados después de costes
Escala para 100 / 800 € mensuales. Las cifras de volumen son escenarios. ND indica falta de medición propia.

| Banca | Volumen | Costes incluidos | Media y mediana | Peor mes | Meses ≥800 € / a cero | Caja y plazo |
|---|---|---|---|---|---|---|
| 1.250 € | 951 / 6.068 h a 0,19 USD | 20 % y 30 €/mes | ND | ND | ND | ND, tras cobro al cliente |
| 2.000 € | 951 / 6.068 h a 0,19 USD | 20 % y 30 €/mes | ND | ND | ND | ND, tras cobro al cliente |

## Riesgo y trabajo
Nueve instancias continuas durante 30 días dejan 856,46 € simulados. Si cada una usa 14 días gratuitos quedan 442,78 €. Una reversión de 720 h restaría 98,50 € si se devuelve la comisión. Dos restarían 196,99 €. Exposición a soporte simultáneo y actualizaciones obligatorias. Seis meses a 30 € sin venta superan el límite de 1.250 €. Ver [[Contraste de distribución]] para costes pendientes y riesgo por banca.

## Decisión y criterio de reapertura
Parar antes del desarrollo. Exigir dos vendedores pequeños con tres meses de horas tras pruebas, continuidad por comprador, precios, costes, tiempo y abonos conciliables con ventas de la oferta pública. Primero 100 € mensuales con soporte puntual. Detener si exige guardias.

## Registro
- 30-12-2026 · Pendiente en ambas bancas por demanda, coste y riesgo.
