---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
aliases: [Mobypark, Parclick, Cupos de aparcamiento]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: Actuar en nombre propio expone a compensaciones de hasta 250 € en Mobypark sin contrato de cobertura ni atención delegada
reabrir: Titular español que ofrezca cupos sin mínimo y asuma acceso, consultas, sustitución y responsabilidad con liquidaciones verificables al intermediario
---
# Aparcamiento por franjas
[[Mapa de estrategias]] · [[Método de selección]] · [[Banco de hipótesis]]

## Hipótesis y acceso
H46 · Distribuir por horas o días el excedente de un aparcamiento ya atendido. El titular asignaría capacidad sin renta mínima, operaría la barrera y resolvería incidencias. El conductor reservaría a través de un canal existente. Al intermediario le correspondería parte del ingreso confirmado. No comprar ni reasignar reservas de usuarios.

- [Parclick](https://parclick.es/partnership/parking) ofrece promoción y atención 365 días al dueño del aparcamiento. Su [opción para agencias](https://parclick.es/partnership/travel) parte de los viajeros de la propia agencia. Ninguna página aporta un contrato de suministro de cupos para una empresa sin clientes ni recinto.
- [Mobypark](https://www.mobypark.com/es/preguntas-frecuentes/es-legal-subarrendar-mi-garaje) pide autorización previa al inquilino particular y remite empresas y gestoras a otro proceso. Sus [condiciones](https://www.mobypark.com/es/condicionles-legales) exigen a quien oferta en nombre propio garantizar disponibilidad y permisos, honrar reservas y resolver consultas. El contrato del conductor es personal. La plataforma puede exigir reembolsos o compensaciones de hasta 250 € en disputas. Este importe no limita necesariamente toda responsabilidad.
- Para un aparcamiento mercantil comprendido en la [Ley 40/2002](https://www.boe.es/buscar/act.php?id=BOE-A-2002-22187), hay que determinar quién asume la custodia y la disponibilidad de la plaza reservada. En rotación no prefijada, se factura por minutos efectivamente usados. No extrapolar sin más el régimen de un garaje particular.

## Prueba y evidencia
[[CondicionesSalidas.csv]] · Los ingresos de Aena en aparcamientos en 2025 ascendieron a 221,787 millones de euros. Son ventas de otro operador. [Mobypark para hoteles](https://www.mobypark.com/en/business/hotel-parking) anuncia hasta 100.000 € anuales por establecimiento. No incluye una serie de cobros de un intermediario español. En la oferta histórica 4261 de Barcelona se anunciaban 30 € por día y 80 € por semana, mínimo de un día y entrega de mando. No prueba disponibilidad actual, transacciones ni acceso autónomo.

## Resultados después de costes
[Pago de Mobypark](https://www.mobypark.com/es/preguntas-frecuentes/como-recibo-el-pago-de-la-reserva) · La empresa soporta el 30 % de comisión sin IVA y el proceso de pago bancario se inicia el día 5 del mes siguiente. El 20 % y el pago semanal corresponden a particulares. Ni plazo bancario efectivo ni admisión individual confirmados.

[[UmbralesSalidas.py]] · [[ContrastesSalidas.csv]] · Para identificar la escala se despeja la base de reservas cobradas necesaria para cubrir el objetivo y 30 € mensuales supuestos de fijos. Si el distribuidor retuviera un 20 % del remanente tras comisión, recibiría el 14 % de esa base. El reparto es hipotético. No incluye costes de acceso, seguros, liquidación fiscal indirecta ni otros gastos empresariales. Sin permiso, atención delegada ni ausencia documentada de mínimo, no se ha simulado ocupación.

| Banca | Base mensual para 100 / 800 € | Estrés de una compensación de 250 € | Cobertura mínima de ese evento | Media, mediana, peor mes y frecuencia reales | Caja en espera |
|---|---|---:|---:|---|---|
| 1.250 € | 928,58 / 5.928,58 € | 20 % | 125 € | ND | ND |
| 2.000 € | 928,58 / 5.928,58 € | 12,5 % | 50 € | ND | ND |

## Riesgo y trabajo
Una incidencia ya podría exceder el límite inicial. No es una penalización automática. Una avería de barrera podría afectar a varias reservas y exigir intervención inmediata. Faltan caídas históricas, tiempo de recuperación y horas de guardia. [ParkBee](https://business.parkbee.com/en/pricing) ya ofrece precios dinámicos, disponibilidad, acceso remoto y distribución multicanal. La lista territorial consultada no incluye España. Para defender una ventaja local habría que medir cobros incrementales frente a cupo fijo tras canibalización, anulaciones y costes de atención.

## Decisión y criterio de reapertura
Descartar actuar como titular sin cobertura. Volver solo con autorización expresa para distribuir cupos de un operador español sin mínimo, que este conserve atención, acceso y responsabilidad y existan liquidaciones por franja. Sin estos elementos no se justifica desarrollar un sistema.

## Registro
- 30-12-2026 · [[ConsultasSalidas.txt]] · Sin altas, reservas ni contactos. El margen del intermediario queda sin acreditar.
