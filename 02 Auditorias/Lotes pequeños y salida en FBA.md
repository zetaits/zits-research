# Lotes pequeños y salida en FBA
[[Amazon FBA mayorista]] · [[Caja y ventaja en Amazon FBA]] · España peninsular · EUR · 30-12-2026

**Cerrar esta muestra.** Hay proveedores y preparación externa. En los seis productos ligeros comparables, igualar otras tiendas deja como máximo 2,31 € por unidad para pagar la logística de Amazon y todo lo demás. Incluso sin ese coste, el volumen compatible con una pérdida íntegra del lote no alcanza 100 €/mes a esos precios. Se desconoce cuánto pagarían los clientes en Amazon. Ninguna compra aprobada.

## Qué se ha resuelto
- [PixelQuality, v1.2 de 26 de diciembre](https://pixelquality.pt/condicoes-gerais-de-venda-b2b.html) exige IVA válido en VIES para España. Permite pedidos de 100 € sin IVA o recarga desde 100 € con compras unitarias. Distinguir saldo sin consumir, reembolsable, de inventario. La devolución voluntaria requiere solicitarla en 14 días desde la recepción, sin abrir. Se abona en crédito tras deducir transportes de ida y vuelta y hasta el 10 % por almacén. El riesgo se transfiere al entregar al transportista. El pago a 30 días desde el segundo pedido elegible, hasta 500 € y con reserva de propiedad, vence antes de los 45 días simulados. Sin financiar compras con ese plazo. [Reventa en Amazon](https://pixelquality.pt/es/vendedores-amazon.html) y [portes](https://pixelquality.pt/es/condiciones.html). Validar factura, referencia, envase, requisitos legales y derechos de venta por cuenta. Sin bonificación inicial en el modelo.
- [Puckator](https://www.puckator.es/amazon-fulfilment-es) prepara y envía directamente. Sin devolución garantizada de excedente FBA. [Pedido mínimo](https://www.puckator.es/entregas-envios) de 150 € más 15 € si todo se etiqueta al mínimo y 12,95 € de transporte general supuesto, 177,95 € sin IVA. Con solo dos cuotas de 39 €, perder ese lote costaría 255,95 €. [Qogita](https://help.qogita.com/selling-items-purchased-via-qogita-on-3rd-party-marketplaces) tampoco cubre rechazo del anuncio. [[CondicionesH01.csv]] conserva matices y fuentes.
- [Territorio FBA](https://territoriofba.com/logistica/) anuncia por expedición individual 1,20 € por unidad hasta 100 y 1 € entre 101 y 500, sin IVA, con preparación, etiqueta, diez días de almacén y envío a Amazon. Sustituye 0,85 + 0,45 del cálculo anterior si el envío al centro es gratis. Recibir e inspeccionar devoluciones cuesta 0,80 € aparte de la retirada de Amazon. Sin compromiso de liquidar, reenviar al proveedor ni recuperar dinero. Los [plazos de retirada](https://sellercentral.amazon.es/gp/help/external/G200685050) y, por sí solo, el vencimiento del derecho de devolución antes de terminar el ciclo impiden presupuestar esa salida.

## De 50 referencias a seis precios con porte
[Muestra gratuita](https://pixelquality.pt/es/fichero-catalogo.html) · [[PixelMuestra.csv]] · [[Aft-20261230135439.csv]] · [[OfertasH01.csv]] · [[ConsultasH01.txt]]

Una referencia sin EAN y otra con dígito incorrecto. De 48 válidas, 15 tienen al menos diez unidades y hasta 200 g declarados. La decena es un filtro exploratorio. Se contrastaron las 15 por EAN y referencia con AFT. Coinciden pesos y códigos, posiblemente de un origen común. Siete exceden al menos una dimensión de 33 × 23 × 2,5 cm incluso al girarlas, una sin dimensiones declara 1 g para un expositor. Quedan siete antes del envoltorio. El pincel ya mide 33 cm. Medir embalado y comprobar la unidad de venta antes de elegir tarifa.

| Referencia | Compra sin IVA | Oferta con envío | Disponible tras compra, comisión y preparación |
|---|---:|---:|---:|
| 09060028 · broca | 2,47 | 5,08 | −0,23 |
| 01050108 · mosquetón | 3,35 | 6,59 | −0,09 |
| 13130560 · tamiz | 2,39 | 4,11 | −0,81 |
| 06200510 · alcayatas | 2,85 | ND | ND |
| 12012675 · pincel | 2,70 | 8,20 | 1,65 |
| 02510885 · estuche de hojas | 6,69 | 15,08 | 2,31 |
| 04020084 · tapón | 2,91 | 8,47 | 1,62 |

Ofertas externas indexadas en fechas distintas, algunas de hasta ocho meses. Precio entregado supuesto dividido por 1,21, menos 15 % del bruto, compra y 1,20 €. Sin sumar al ingreso un segundo porte. El máximo queda por debajo de los 3,3252 € del supuesto de sobre estándar anterior. Puede aplicar una tarifa de bajo precio distinta. Sin ASIN exacto, ventas cerradas, cuota, tarifas 2027, reposición ni cobro. Dos controles adicionales en el CSV fuera del formato, paellera y sartén, dejan −0,32 y 1,60 € antes de logística de Amazon.

## ¿Serviría reducir el lote?
[[PruebasDecision.py]] · [[UmbralesLote.csv]]. En la carpeta de evidencia ejecutar `python PruebasDecision.py`. Las filas «fuera» y «ND» muestran solo el contrafactual de sobre. Para riesgo, simular dos meses completos de fijos y destrucción de todo el lote. Por unidad se pierden compra, 1,20 de preparación, 0,18 de almacén y 0,74 de eliminación. Sin retirada adicional si se elimina. El saldo reembolsable no consumido sigue inmovilizado hasta su devolución. La pérdida de ese saldo por insolvencia, retrasos, posibles costes adicionales y obligaciones de empresa empeorarían la prueba. No se garantiza el 10 %.

Para ventas, una vuelta completa cada 45 días y sin solapes. Al margen anterior restar 3,26 × 1,02 por logística, 0,18 de almacén, 0,60 de incidencias y el cargo individual si aplica. Escalar a 30 días y restar el fijo. [Planes](https://sell.amazon.es/precios) y [bajo precio](https://sell.amazon.es/tarifas-precio-bajo-logistica-de-amazon). El plan individual es una sensibilidad sin herramientas ni costes empresariales, con acceso y visibilidad por confirmar. Las tarifas se deben recalcular por ASIN.

**El menor PVP requerido entre las siete referencias corresponde al tamiz**. La [oferta histórica externa](https://www.carrefour.es/tamiz-nylon-para-anclajes-quimicos-12x-60/8000071911214/p) de 4,11 € queda lejos incluso del caso sin fijos.

| Fijo mensual | Unidades por ciclo 1.250 / 2.000 | PVP para 100 €/mes | PVP para 800 €/mes |
|---|---:|---:|---:|
| 69 € con 30 € supuestos adicionales | 0 / 13 | — / 40,21 | — / 159,61 |
| 39 € profesional | 10 / 27 | 42,20 / 22,80 | 197,43 / 80,29 |
| 0 € y 0,99 € por venta | 27 / 44 | 21,06 / 17,88 | 78,55 / 53,16 |

Prueba favorable adicional para las seis ofertas. Con 2.000 € y sin fijos, como máximo caben 44 unidades por pérdida total, incluso mezclando referencias de este grupo. El mejor margen parcial, 2,31 €, aplicado a las 44 daría unos 68 € al mes antes incluso de gestión de Amazon, incidencias y cargo individual. Con 1.250 €, 27 unidades darían unos 42 €. Es un límite condicionado a igualar esos precios, ese ciclo y ese estrés. No acota otros precios, otros productos o recuperaciones.

## Qué cambiaría la prioridad
Recalculando el caso hipotético de 27 € de venta y 8 € de compra, con 69 €/mes fijos y el nuevo preparador, hacen falta 52 unidades por ciclo para 100 €/mes. Adelanto sin IVA con dos meses fijos de 616,40 €. Ante la salida conjunta, los fijos de 138 € ya superan los 125 € de la primera banca. En la segunda solo quedan 62 € para perder sobre 478,40 €, por lo que la recuperación neta mínima es 416,40 € (87,05 % redondeado hacia arriba) tras todos los gastos de salida. Para 800 €, 253 unidades requieren 2.415 € antes de IVA y una recuperación del 97,28 % con el mismo límite de 200 €. En base 25/9 serían 465 unidades y 4.788 €. Las 253 y 465 usan el tramo de 1 €. Sin precios, crédito o demanda probados. Son cohortes exactas frente al redondeo mensual del estudio anterior.

**Reabrir con otra oferta** si un mismo ASIN aporta precio realizable, evidencia de cuota vendible, condiciones de reposición y una salida de todo el lote dentro del límite, o permite perder el lote entero sin rebasarlo. Medir dos cortes, horas y cobro. Un recorte de plazo o costes también obliga a recalcular. Evitar más escaneos genéricos hasta entonces. No activar desarrollo, capturas periódicas ni compras.
