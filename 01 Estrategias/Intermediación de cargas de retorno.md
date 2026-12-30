---
estado: Pendiente
revision: 2026-12-30
tags: [estrategia]
fase: Bloqueada
via: Operativa
competencia: Ventana temporal
capacidad: En nueve anuncios quedaban 35 plazas de contacto pero solo nueve posibles encargos y ninguna adjudicación comprobada
aliases: [Bolsa de cargas de retorno, Grupaje de mudanzas, CompartiCarga, TIMOCOM, Wtransnet]
confianza: baja
filtro_1250: pendiente
filtro_2000: pendiente
---
# Intermediación de cargas de retorno
[[Mapa de estrategias]] · [[Método de selección]] · [[Segmentos, competencia y capacidad]] · H59 · [[FuentesRetornos.txt]]

## Hipótesis y acceso
Agrupar pequeños portes publicados en el mismo corredor y contratar a un transportista que vuelve vacío. El cargador paga el servicio. El margen surge al repartir el coste del retorno, después de recogidas, seguros, incidencias y gestión. Un programa podría buscar coincidencias de fecha, ruta y espacio. La hipótesis falla si no hay forma autorizada de aceptar los portes o si los desvíos consumen el margen.

En España, la [LOTT, art. 119](https://www.boe.es/buscar/act.php?id=BOE-A-1987-17803#a119) exige autorización de operador para intermediar y contratación en nombre propio con ambas partes. Las excepciones para transportistas habilitados y comercialización de servicios de socios no acreditan acceso a un entrante sin flota. El [ROTT, arts. 160 y 121](https://www.boe.es/buscar/act.php?id=BOE-A-1990-24442#a160) exige capacidad financiera de 60.000 €, además de establecimiento, competencia profesional y honorabilidad. Las bancas propias no cubren la cifra.

Hay una alternativa documental. [Cataluña](https://web.gencat.cat/es/seu-electronica/tramitacio/8918-autoritzacio-d-operador-de-transport--ot-/mod/1) contempla también certificados de garantía solidaria o acceso a crédito por la cuantía requerida para empresarios individuales y personas jurídicas. Sin acreditación, precio, condiciones de recurso ni domicilio confirmado. No computar ese crédito como capital propio.

## Segmentos y capacidad
- **Carga pesada.** El [Observatorio de Transportes, diciembre de 2025, pág. 7](https://publicaciones.transportes.gob.es/downloadcustom/sample/4051#page=7) sitúa los kilómetros vacíos de servicio público alrededor del 10 % en internacional, 17–20 % en interregional y 43–45 % en intrarregional. Podría haber más oferta local, pero hay que encontrar carga compatible, espacio y tiempo de parada.
- **Grupaje de particulares.** En el [listado de CompartiCarga](https://comparticarga.es/cargas) del corte del 30-12-2026 había nueve anuncios en ocho rutas dirigidas. Sin fechas fijas ni volumen informado. Madrid → Valencia se repetía dos veces. Ningún par era exactamente inverso. Se necesita un transportista con retorno disponible incluso para esas dos cargas.
- **Competencia por etapas.** Seis anuncios de hasta 400 km retenían 23 de 24 plazas de contacto y tres más largos, las doce. El corte por distancia es exploratorio. Ocho particulares no tenían ninguna empresa con acceso al contacto, uno tenía una. Duplicar el consumo observado de plazas dejaría 34 de 36 y acceso potencial a los nueve anuncios por cupo. Es una sensibilidad aritmética. Otros transportistas pueden adjudicarse cada porte fuera de la web. El número mensual de cierres y su sensibilidad a duplicar participantes son desconocidos.
- **Persistencia.** Las confirmaciones visibles iban de siete horas a cinco días. El portal revisa la vigencia cada cuatro días, por lo que un anuncio visible puede estar ya resuelto. Otra página mostraba once cargas y una ficha discrepaba en antigüedad. No estimar renovación ni supervivencia con cortes distintos. Ver [[CorteRetornos.csv]] y [[CuposRetornos.csv]].

## Operadores y alternativa
[DSV Road, informe 2025, pág. 29](https://investor.dsv.com/static-files/473ce9ab-291b-42fc-90d0-bff4ee07e4f6#page=29) declara margen bruto del 21,3 % y operativo antes de partidas especiales del 3,5 %. Indica mayor margen bruto del grupaje frente a carga completa o parcial. Sin desglose para este canal, recién llegados o abandonos. No aplicar sus márgenes al proyecto.

[TIMOCOM](https://www.timocom.es/servicios/ordenes-de-carga) permite integrar órdenes y declara que alrededor del 82 % de sus clientes adjudican en menos de quince minutos. Se refiere a clientes de esa bolsa, no a duración de anuncios de mudanzas. [Wtransnet](https://www.wtransnet.com/es-es/operadores/operador-logistico/) ya permite publicar y buscar transportistas simultáneamente. Sin acceso ni precio de operador confirmados. Comparar primero las herramientas nativas con una agenda manual de rutas.

[CompartiCarga](https://comparticarga.es/legal/terminos) exige licencia y seguro al transportista y prohíbe revender o ceder contactos. No consta que acepte a un operador sin vehículos que encargue la ejecución a un tercero. La variante de reventa de contactos queda excluida. La [afiliación de Eurosender](https://www.eurosender.com/es/programa-afiliacion) exige generar compradores, fuera del encargo.

## Prueba y resultados después de costes
[[MedirRetornos.py]] y [[UmbralesRetornos.csv]] separan contactos y cierres. Escenario favorable con 60 € por cierre tras costes variables salvo contacto, cuatro contactos por cierre y sin otros fijos. [Tarifas anunciadas](https://comparticarga.es/bolsa-de-cargas/precios) de 49,90 €/mes con dos horas de adelanto en avisos o 9,90 € por contacto, IVA incluido. No contar promociones iniciales.

| Plan hipotético | Para 100 €/mes | Para 800 €/mes |
|---|---|---|
| Cuota | 3 cierres de 12 contactos | 15 de 60 |
| Por contacto | 5 cierres de 20 contactos | 40 de 160 |

Con ocho contactos por cierre la compra individual pierde 19,20 € por encargo. En el caso extremo de cerrar las nueve solicitudes del corte a 60 € quedarían 490,10 € tras una cuota, sin horizonte mensual. No es un techo de ingresos. Margen real, percentiles, plazos de cobro, horas e incidencias ND.

## Riesgo y decisión
Escenario de coste con la tasa catalana de 65,90 € y la cuota, sin cobros ni otras cargas. Con 1.250 € se rebasa la pérdida de 125 € en el mes dos y con 2.000 €, la de 200 € en el tercero. Con anticipos hipotéticos de 250 € caben cuatro y siete portes simultáneos después de tasa y primera cuota. Un anticipo impagado y sin recuperación ya supera ambos límites. Los anticipos recuperables solo inmovilizan caja. Sin serie para estimar la caída real, peor periodo o recuperación.

**Bloqueada.** Para reconsiderarla exigir modalidad admitida expresamente, garantía y responsabilidad documentadas, cobro protegido y atención delegada. Solo entonces medir durante un periodo nuevo los cierres por corredor, minutos hasta la adjudicación, horas y liquidaciones. Abandonar si ni el escenario favorable de margen comprobado permite 100 € de complemento o el estrés supera los límites. Sin comprar contactos ni desarrollar un sistema.

## Registro
- 30-12-2026 · Criba y simulación terminadas. Sin gasto, acceso privado, ejecución o ingresos.
