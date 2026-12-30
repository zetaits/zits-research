---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
aliases: [Saldos transferibles de europalets, Buono pallet, PAKi e-Voucher]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: La devolución ordinaria es en especie y la espera de seis meses para un pago condicionado no alcanza 100 € en la simulación favorable con riesgo limitado
reabrir: Precios firmes simultáneos de cesión y recompra por el mismo emisor y grado con admisión desde España y retirada íntegramente delegada
---
# Vales de europalets
[[Mapa de estrategias]] · [[Método de selección]] · [[Banco de hipótesis]]

## Hipótesis y acceso
H48 · Comprar saldos a transportistas y cederlos por dinero a un recuperador con rutas locales. [PAKi](https://www.paki-logistics.com/es/soluciones/e-voucher/) permite reenviar el vale a un tercero con cuenta y canjearlo por palets. No se halló conversión directa a euros ni admisión expresa de un operador español sin mercancía propia. [Ilzhöfer](https://ilzhoefer-paletten.de/ankaufpalsch.htm) consulta precios por albaranes y estado del palet en Alemania. No consta que acepte ese producto de PAKi.

## Prueba y evidencia
Italia aporta un mecanismo distinto. El [art. 2 de la Ley 182/2025](https://www.gazzettaufficiale.it/eli/gu/2025/12/03/281/sg/pdf#page=6) modifica el art. 17-ter, apartados 1 a 9. Si no se realiza el intercambio inmediato, el obligado emite un vale cedible a terceros. [CLP](https://www.clpsrl.it/buoni-pallet) anuncia compra de vales y recuperación con medios propios en Italia. Competidor y posible comprador, sin tarifa abierta por emisor, grado o lugar, ni constancia de aceptación transfronteriza, primera compra a descuento o liquidación bancaria. No se extiende esa ley al saldo PAKi por analogía.

Para un vale italiano completo procede normalmente la devolución física. Si no se devuelve en seis meses desde emisión y se pidió la recuperación por correo con antelación adecuada durante ese plazo, nace la obligación monetaria. Sin esa solicitud procede pedir la recuperación y dar otros 30 días. El original se devuelve al recibir palets o dinero. Los supuestos especiales de omisión de datos no justifican contar con efectivo inmediato.

## Resultados después de costes
[[PreciosEPAL.csv]] · [Conlegno y Università Cattolica](https://sistemaepal.conlegno.eu/ContentsFiles/1155-26%20_Calcolo%20Valore%20Medio%20Pallet_15092026.pdf) publicaron 8,88 / 8,74 / 10,97 € por palet apto para intercambio en enero, mayo y septiembre de 2026. Son valores medios de referencia, sin precio ejecutable del vale.

[[ContrasteCesiones.py]] · [[ResultadosCesiones.csv]]. Supuesto deliberadamente favorable de comprar vales recién emitidos a 8 €/unidad y recibir 10,97 € a seis meses por todos, sin recogida, gastos, mora ni impuestos indirectos. Se limita la compra total a lo que se podría perder sin recuperar nada.

| Banca | Palets simultáneos | Expuesto seis meses | Neto simulado por ciclo | Media mensual simulada | Media, mediana, peor mes y frecuencia reales |
|---|---:|---:|---:|---:|---|
| 1.250 € | 15 | 120 € | 44,55 € | 7,43 € | ND |
| 2.000 € | 25 | 200 € | 74,25 € | 12,38 € | ND |

Con un solo lote se modelan cinco meses sin entrada y uno con cobro. A 8,74 € de salida la media cae a 1,85 / 3,08 €. Para sostener 100 / 800 € mensuales con la referencia alta serían necesarios 34 / 270 palets nuevos al mes y seis cohortes de igual tamaño, 1.632 / 12.960 € expuestos. Comprar títulos próximos a vencer acortaría plazos solo si ya consta solicitud válida, queda poco tiempo y existe oferta a descuento.

## Riesgo y trabajo
En una operación o día, pérdida del desembolso por duplicado, impago conjunto del emisor o entrega física sin receptor. Cualquier coste de recogida, disputa, clasificación o devolución recorta el límite de unidades. No hay serie semanal, trimestral, recuperación, días sin ofertas, horas de arranque o mantenimiento medidos. Faltan requisitos de actividad, titularidad transfronteriza y fiscalidad. Sin canal confirmado para vender por dinero desde España.

## Decisión y criterio de reapertura
Cerrar la espera de efectivo. Reexaminar la cesión inmediata si se publican ambos precios para el mismo título, emisor, antigüedad, calidad y ubicación, con cobro y recogida delegada garantizados. Validar identificador, titular, firma, fecha y estado de cancelación antes de comparar agrupación de rutas con una hoja. Sin acceso autorizado al registro del emisor no se puede descartar doble venta.

## Registro
- 30-12-2026 · [[ConsultasCesiones.txt]] · Hay comprador profesional en Italia, sin margen verificable. Sin cuentas, contacto ni operaciones propias.
