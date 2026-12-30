---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
aliases: [GEODNET, StableHex, Antenas de referencia GNSS, MobileCM]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: Tres estaciones de precio observado ni siquiera alcanzan 800 € brutos al multiplicador de seis y una pérdida sin rescate supera las dos tolerancias
reabrir: Contrato de alojamiento delegado con coste y rescate garantizados, ubicación elegible y liquidaciones bancarias verificables suficientes
---
# Estaciones GNSS con alojamiento delegado
[[Mapa de estrategias]] · [[Método de selección]] · H54 · [[ConsultasAsignaciones.txt]]

## Hipótesis y acceso
Financiar receptores de posicionamiento de precisión con instalación y atención externas. La red [vende correcciones y servicios](https://support.geodnet.com/how-is-the-geodnet-growing-revenue-with-miners). Los operadores reciben unidades GEOD por calidad y cobertura. Una herramienta podría detectar celdas vacías y calcular si la calidad, coste local y tiempo de entrada compensan, sin captar usuarios de los datos. Hace falta un proveedor de emplazamientos.

El [programa remoto de India](https://docs.geodnet.com/geod-console-advanced/staking-faqs) no admite nuevas solicitudes según su guía. [Magpie3D](https://www.magpie3d.com.au/products/magpie3d-geodnet-base-station-managed-mining) ofrece el caso inverso en Australia, paga trimestralmente a quien aporta el lugar. No acredita que un comprador español pueda contratar ubicación, instalación, permisos, seguro y reposición. Retirada en euros, proveedor admisible, obligaciones de registro y costes de conversión ND. Sin conectar fondos.

## Prueba y evidencia
- [Receptor triple banda](https://store.geodnet.com/products/mobilecm-triple-band-gnss-base-station) a 695 USD antes de otros costes. A 0,90 €/USD son 625,50 €. Por un euro no caben dos en 1.250 €. Escenario ilustrativo, sin afirmar oferta final en España.
- La [ayuda](https://support.geodnet.com/how-often-do-tokens-get-distributed) todavía indica 12 GEOD diarios y transferencia al acumular diez. El [anuncio fechado de GEODNET](https://www.linkedin.com/posts/geodnet_geodnets-annual-halving-takes-effect-july-activity-7477893188075048961-16RG) reduce el máximo base a seis desde el 01-07-2026, también para multiplicadores. Usar seis. La transferencia en unidades no implica retirada bancaria.
- [StableHex](https://console.geodnet.com/stableHex) anuncia niveles 2, 4 y 6. Solo 200 de las 3.200 plazas objetivo corresponden al nivel superior. La primera estación elegible de la zona ha de acreditar al menos 98 % en siete días. Los extras se cierran en ciclos de treinta días con penalizaciones por indisponibilidad. No se ha comprobado una plaza libre. [Calidad y reparto](https://docs.geodnet.com/geod-mining/token-reward-metrics) pueden reducir la producción base.
- [[PrecioEstacion.csv]] · [CoinGecko](https://www.coingecko.com/en/coins/geodnet/eur), referencia del 29-12-2026 de 0,177917 €/GEOD. Siete observaciones y último día parcial. No se ha medido liquidez ejecutable.

## Resultados después de costes
[[TechoEstaciones.csv]] · Treinta días, seis unidades al día, sin caídas de calidad, todas las ubicaciones con multiplicador máximo. Neto hipotético descontando 2 % de conversión, 25 € mensuales por estación alojada y recuperación lineal de compra en 24 meses. Sin impuestos personales. No se localizaron tarifas vinculantes de delegado.

| Banca | Estaciones | Inversión | Bruto sin multiplicador | Bruto a 6 veces | Neto supuesto a 6 veces |
|---|---:|---:|---:|---:|---:|
| 1.250 € | 1 | 625,50 € | 32,03 € | 192,15 € | 137,24 € |
| 2.000 € | 3 | 1.876,50 € | 96,08 € | 576,45 € | 411,73 € |

Con tres y seis veces aún se requieren 0,246914 € por unidad para 800 € brutos. Con solo dos receptores en la banca pequeña tampoco se llegaría al objetivo. Simular tres GEOD diarios reduce el neto de tres estaciones a 129,27 €. No tomar ese supuesto como cambio ya aplicado.

## Riesgo y trabajo
El desembolso inicial no equivale automáticamente a pérdida. Si un receptor se pierde sin cobertura serían 625,50 €. Para respetar el 10 % al liquidar uno haría falta rescatar al menos el 80,02 % o el 68,03 % de su valor según banca. Sin garantía ni serie histórica de rescate. Caída de precio común, pérdida del multiplicador, calendario, tiempo de alojamiento y reparación, peor día y trimestre, recuperación y reinversión ND. Sin operación demostrada desde ordenador.

## Decisión y criterio de reapertura
Descartar a estos precios. No hay motivo para automatizar la búsqueda de ubicaciones si ni el escenario alto sostiene el objetivo y el riesgo de un equipo rebasa los límites. Solo reabrir con alojamiento y rescate cubiertos y datos de liquidación.

## Registro
- 30-12-2026 · [[ComprobarAsignaciones.py]]. Solo lectura pública y simulación.
