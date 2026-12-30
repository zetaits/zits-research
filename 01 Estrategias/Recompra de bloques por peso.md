---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
fase: Descartada
via: Operativa
competencia: Exclusiva por lote de entrada y aceptación condicionada a la salida
capacidad: Sin acceso profesional acreditado ni volumen recurrente de lotes rentables
aliases: [BrickRevive, Stellar Bricks, KiSebA, LEGO a granel por kilo]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: La tarifa española exige vender como particular y solo un lote deja margen antes de portes. A 8 €/kg con el porte ensayado hacia Alemania ninguno lo deja
reabrir: Recompra profesional y recepción delegada autorizadas, con pesadas aceptadas y suficientes lotes en otro periodo después de portes y rechazos
---
# Recompra de bloques por peso
[[Mapa de estrategias]] · [[Método de selección]] · [[Segmentos, competencia y capacidad]] · H55

## Hipótesis y acceso
¿Puede un tercero recoger, inspeccionar y reenviar lotes de piezas sueltas a un comprador por peso? Contrasta con [[Ventas registradas de bloques]], que estudiaba sets concretos. La oportunidad surgiría donde el lote tiene poco atractivo por piezas, pero mucho peso aceptable. Comparar precio total por kg neto evitaría lecturas manuales. No se desarrolló un buscador.

[BrickRevive](https://www.brickrevive.com/es/) ofrece en península y Baleares 7 €/kg, 9 con al menos doce minifiguras por kilo y 3 en DUPLO. La etiqueta de salida es gratuita desde 3 kg. Sus [condiciones publicadas como borrador](https://www.brickrevive.com/es/terms) requieren propiedad y venta como particular. Sin autorización para un intermediario profesional, la ruta ordinaria no queda abierta. No se presupone que baste con cambiar la dirección del envío.

## Segmentos y capacidad
En la entrada cada lote se agota con un adjudicatario. En la salida el mismo tarifario podría servir a muchos vendedores. No hay información sobre cupos ni kilos aceptados por mes. Una estimación aprobada dura 14 días. Se anuncian tres días laborables de revisión y transferencia en uno tras aceptación. Añadir tránsito, recepción, clasificación y posibles devoluciones. El borrador permite reducir automáticamente hasta un 10 % el importe. Más del 10 % de imitaciones implica devolución. Faltan condiciones de custodia y rescate.

## Prueba y evidencia
Corte exploratorio del 30-12-2026. [[LotesPorPeso.csv]], [[ConsultasPorPeso.txt]], [[MedirBloques.py]] y [[MargenPorPeso.csv]]. Muestra dirigida de 25 lotes. Se aplicó la [tarifa de compra de Catawiki](https://www.catawiki.com/es/help/fees/how-does-the-buyer-protection-fee-work) del 9 % más 3 €. En Wallapop se usaron precios pedidos sin protección. Se supuso peso aceptado completo, sin portes de entrada, trabajo, IVA de actividad ni gastos de rechazo. Resultados parciales por lote al precio ordinario de 7 € o DUPLO de 3 €.

| Entrada y segmento | Lotes | Mediana | Mejor caso |
|---|---:|---:|---:|
| Remates mixtos | 15 | −45,24 € | −1,10 € |
| Bionicle y Technic | 2 | −63,95 € | −56,05 € |
| Piezas de vehículos y ruedas | 1 | +14,22 € | +14,22 € |
| Anuncios mixtos | 4 | −13,75 € | −2 € |
| Anuncios DUPLO | 3 | −44 € | −33,50 € |

Los percentiles 10 y 90 de remates mixtos son −80,03 y −10,59 €. Un [lote de 9 kg](https://www.catawiki.com/es/l/106285544-lego-piezas-bulk) incluía 6,1 kg de ruedas y neumáticos. Los 42 € de remate indexado más 6,78 € de tarifa dejarían 14,22 € solo si se admite todo a 7 €/kg. No consta que el destino lo acepte como mezcla. El caso se aisló tras observar el resultado. Una búsqueda adicional por ruedas volvió a mostrar ese lote sin confirmar repetición. Con la prima hipotética española cinco lotes serían positivos antes de portes, sin prueba de alcanzar las doce figuras por kg. El precio visible también puede engañar. Un [anuncio a 1 €](https://es.wallapop.com/item/lote-de-mas-de-8kg-de-piezas-lego-1338171878) exigía ofertas a partir de 180 €.

## Operadores y alternativa
[KiSebA](https://kiseba.com/buyback) publica en Alemania 2, 4, 8 y hasta 13 €/kg según categoría. Desde España el remitente paga el transporte. Anuncia transferencia o PayPal en cinco días laborables. Con [porte domiciliario de InPost](https://www.inpost.es/envia-con-nosotros/envios-internacionales/alemania) a 8 €/kg ningún lote dejaría margen. Si todos admitiesen 13 €/kg darían margen cuatro. Esta tarifa exige determinados temas, despiece, clasificación y figuras con accesorios. No se verificó un lote que cumpliera todo. El transporte local en Alemania o negociado por volumen sería otra hipótesis. Las calculadoras de ambos compradores son de consulta pública. Otros canales como BSL Bricks y CrocoBricks tasan por fotos. No se obtuvieron series de tarifas aceptadas, cobros y horas para nuevos vendedores ni operadores veteranos.

## Resultados después de costes
Prueba adversa sobre el único remate favorable. Si duplicar competidores no cambia el precio ni nuestra adjudicación, el margen no cambia. Si otro gana la puja perdemos toda la oportunidad. Si para superar a otro comprador hubiese que pagar 5 € adicionales, el coste subiría otros 5,45 € con comisión. Son escenarios alternativos. No hay estimación del efecto causal del número de participantes.

| Supuesto de coste adicional por lote | Anticipo | Margen | Lotes/mes para 100 y 800 € sin fijos | Máximo simultáneo con pérdida total, 1.250 / 2.000 € |
|---|---:|---:|---:|---:|
| Sin otros costes | 48,78 € | 14,22 € | 8 y 57 | 2 / 4 |
| 10 € de transporte y delegación hipotéticos | 58,78 € | 4,22 € | 24 y 190 | 2 / 3 |
| Igual y 5 € más de puja | 64,23 € | −1,23 € | Inviable | 1 / 3 |

## Riesgo y trabajo
A 4,22 € y 190 lotes harían falta 1.710 kg mensuales. Con dos o tres anticipos expuestos, completar 190 en 30 días exigiría liberar cada plaza en unas 7,6 u 11,4 horas incluso sin esperas entre lotes. Una rebaja del 10 % sobre 63 € dejaría −2,08 € tras aquellos 10 €. Los límites de pérdida simultánea de 125 y 200 € se modelan sin rescate y sin otros compromisos. No son resultados observados. Duración de anuncios, volumen anual, neto mensual, impagos, peor periodo, horas, caída real, tiempo de recuperación y reinversión ND.

## Decisión y criterio de reapertura
Descartar las rutas tarifadas ensayadas para ambas bancas. El acceso español falla antes de programar y el control alemán no acredita un segmento ejecutable. El valor extremo justifica conservar la hipótesis, sin extrapolar frecuencia. Solo si hay salida profesional y logística delegada autorizadas, medir en un mes nuevo remates únicos de componentes pesados frente a surtidos, con portes reales, hora de admisión, tiempo de inspección y rechazos. Cerrar si el volumen capturable después de retrasos, costes y riesgo ni siquiera admite 100 €. No pedir ofertas ni pujar sin autorización.

## Registro
- 30-12-2026 · Simulación puntual cerrada, sin gastos, contratos, capital expuesto ni cobros propios.
