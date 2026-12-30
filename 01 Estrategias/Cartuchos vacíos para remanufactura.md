---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
aliases: [Cartuchito, BTR Sostenible, Agrupación de cartuchos vacíos]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: Ninguna de 1.023 agrupaciones deja margen a tarifa ordinaria en el escenario de logística delegada
reabrir: Lotes recurrentes con precio de origen inferior y circuito autorizado que incluya inspección y rechazo sin intervención física
---
# Cartuchos vacíos para remanufactura
[[Mapa de estrategias]] · [[Método de selección]] · [[Banco de hipótesis]]

## Hipótesis y acceso
H51 · Agrupar cartuchos de tinta de varias procedencias para alcanzar el importe de transporte gratuito de un remanufacturador. Un almacén habilitado recibe, comprueba referencias, embala, entrega al transportista y asume físicamente los rechazos.

- [Cartuchito](https://www.cartuchito.es/content/3-condiciones-generales-recoleccion) admite particulares y empresas. La tarifa publicada el día de envío puede cambiar sin previo aviso. Cuenta su clasificación en destino. La etiqueta cuesta 5 € por debajo de 20 € y es gratuita desde ese importe. Transferencia con IBAN y BIC en hasta 48 h tras recepción, con posible demora navideña. Las [preguntas frecuentes](https://www.cartuchito.es/faqs/) también indican PayPal y máximo de 30 kg por paquete. Los dañados no se pagan. Si superan el 10 %, se guardan ocho días para posible devolución a cargo del vendedor.
- [BTR](https://btrsostenible.es/cartuchos-vacios/) declara más de 100.000 cartuchos y tóner recogidos y más de 150.000 € pagados al año en España. Sin conciliación ni desglose por proveedor. Ofrece [recogida gratuita desde diez unidades](https://btrsostenible.es/preguntas-frecuentes-sobre-cartuchos-vacios/), transferencia en hasta tres días desde recepción y revisión, y reciclaje gratuito del descarte. Su [red local](https://btrsostenible.es/red-local/) remunera a comercios o recogedores con 5 % extra en el primer envío y 10 % desde el segundo. Alta, identificación fiscal y factura de empresa o autónomo por importe validado. Sin constancia de admisión remota con almacén ajeno.

El [MITECO, apartado 3.8](https://www.miteco.gob.es/content/dam/miteco/es/calidad-y-evaluacion-ambiental/temas/prevencion-y-gestion-residuos/faqsraeev5_tcm30-430277.pdf#page=18) diferencia cartuchos con partes eléctricas necesarias para funcionar de simples depósitos. Antes de comprar, determinar por lote su condición de producto o residuo y régimen aplicable. Si se negocian residuos incluso sin posesión, comprobar comunicación previa, valor positivo y tratamiento documentado según [Ley 7/2022, arts. 2, 23 y 35](https://www.boe.es/buscar/act.php?id=BOE-A-2022-5809). Para traslados entre comunidades, verificar operador, contrato y documentación según [RD 553/2020](https://www.boe.es/eli/es/rd/2020/06/02/553/con). Destino de etiqueta, habilitación de terceros y permisos internacionales si proceden, sin comprobar.

## Prueba y evidencia
[[LotesVacios.csv]] · Diez anuncios con 68 unidades por 187 €, seis lotes HP y cuatro Canon. Precios solicitados, sin compra acreditada. [[TarifaVacios.csv]] recoge de la [tabla de diciembre](https://www.cartuchito.es/themes/cartouche-vide/assets/img/grille_tarif_cartouchevide-es.pdf) las referencias ordinarias y el superprecio que vence el 30-12. Asumir todas originales, convencionales y aceptadas favorece la hipótesis. No adquirir unidades de suscripción sin acreditar titularidad.

- Los [17 HP 305 de Madrid](https://es.wallapop.com/item/17-cartuchos-vacios-hp-305-1337549260) cuestan 45 € y generarían 34 €. La única oferta con margen individual ordinario antes de entrada y preparación es C, [ocho HP 302 y 305](https://es.wallapop.com/item/cartuchos-de-tinta-hp-302-y-305-vacios-1338364103) por 8 €. A 2,10 y 2 €/unidad, respectivamente, descontando etiqueta, deja 3,10–3,70 € según reparto.
- Juntarla con F, [cinco HP 301 por 10 €](https://es.wallapop.com/item/5-cartuchos-hp-301-vacios-1328574757), ahorra los dos descuentos de 5 €. C y F juntos se valoran en 26,60–27,20 €. Una hoja que pruebe añadir el lote de cinco más barato ya identifica esta combinación.
- Contraste con [precios de BTR](https://btrsostenible.es/cartuchos-vacios-hp/). Para D, E y F, once negros y hasta once de color si se asigna el precio más alto a las nueve unidades de color incierto. A 2,34 y 2,46 €, respectivamente, hasta 52,80 €. Con incentivo recurrente del 10 %, 58,08 € frente a 59 € de compra, antes de logística. Sin valoración comprobada para los 305 ordinarios de C en la página abierta.

## Resultados después de costes
[[ContrasteVacios.py]] · [[MargenesVacios.csv]]. Se ensayaron los siete repartos posibles de C con ambos modelos presentes y las 1.023 selecciones no vacías en un envío. Si la entrada y preparación fueran gratuitas, el mejor margen ordinario sería 8,60–9,20 € con C y F. Todo el material reunido perdería 61,90–62,50 €.

Con porte supuesto de 2,65 € por origen, [recepción de caja a 1,75 € y preparación de paquete pequeño a 1,25 €](https://thefbaprep.com/es/Fulfilment-spain), el mejor par cuesta 28,05 € y pierde **0,85–1,45 €**. No hay agrupación ordinaria positiva con estos costes. Se omiten IVA, inspección, almacenamiento, costes empresariales y [protección obligatoria](https://about.wallapop.com/condiciones-especificas-del-servicio-de-envio-de-wallapop/). La promoción sí arroja 3,95–9,95 € para el par, sin tiempo acreditado para recibir, agrupar y expedir antes del cierre ni continuidad verificada.

### Intento de refutación con entrada y preparación gratuitas
Con 9,20 € por par y 30 € fijos supuestos se necesitan 15 / 91 pares para 100 / 800 € mensuales, 195 / 1.183 cartuchos. Solo se observó un par. Simulación de 30 días con tres ciclos sucesivos de diez días sin solapes, reposición íntegra e idéntica, sin retiradas y reservando los fijos dentro del límite de pérdida. El plazo abarca tránsito, revisión y pago, sin medición real.

| Banca | Pares por ciclo | Compra retenida | Caja tras fijos y primera compra | Caja al primer cobro | Neto en tres ciclos | Media, mediana, peor mes y frecuencia reales |
|---|---:|---:|---:|---:|---:|---|
| 1.250 € | 5 | 90 € | 1.130 € | 1.266 € | 108 € | ND |
| 2.000 € | 9 | 162 € | 1.808 € | 2.052,80 € | 218,40 € | ND |

## Riesgo y trabajo
El rechazo total del par con logística dejaría 28,05 € sin recuperar antes de otros gastos. Comprar los diez lotes y agruparlos costaría 232,25 €. Perder esa remesa superaría ambas tolerancias en un día. En la tabla favorable, perder la primera remesa más fijos costaría 120 / 192 €. Parar después de esa pérdida. El deterioro puede afectar a toda una caja. Las 48 h de disputa por disconformidad en [Wallapop](https://about.wallapop.com/condiciones-de-uso/) pueden vencer antes de la revisión del comprador final. Sin datos reales diarios, semanales, trimestrales, rachas, recuperación, rotación, horas iniciales ni mantenimiento.

## Decisión y criterio de reapertura
Descartar los anuncios con la logística ensayada. Solo reabrir con tarifas ordinarias que cubran toda la cadena, suministro repetido de proveedores acreditados, titularidad y rechazo documentados y liquidaciones por lote. No automatizar la extracción del portal, restringida por sus condiciones. Comparar con hoja y calculadora del comprador sobre listas autorizadas. No se justifica financiar desarrollo.

## Registro
- 30-12-2026 · [[ConsultasVacios.txt]] y [[CribaContrapartida.txt]]. Sin cotizaciones solicitadas, gasto ni cobro propios.
