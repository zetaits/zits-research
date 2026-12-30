# Contraste de distribución
[[Distribución y cobros recurrentes]] · [[Catálogo de evidencia]] · 30-12-2026

**El precio de una licencia permite calcular un mínimo de uso. Para defender ingresos hacen falta liquidaciones por vendedor y continuidad del consumo.** En el único conjunto con doce meses completos observamos transferencias a organizaciones. No hay medición del beneficio de una persona.

## H29 · ¿Bastan nueve clientes?
[[Licencias AMI por hora]] · [Tarifa de OvenMediaEngine](https://aws.amazon.com/marketplace/pp/prodview-66xy6t4xk56xs) · [Pruebas de AWS](https://docs.aws.amazon.com/marketplace/latest/userguide/pricing-ami-products.html)

Modelo parcial de oferta pública de vídeo. Una hora facturada a 0,19 USD deja 0,1368 € al aplicar 20 % de comisión y 0,90 €/USD. Con 30 € fijos, el mínimo para 800 € es el entero superior a 830 / 0,1368. Son 6.068 horas, equivalentes a 152 instancias de 40 horas. Una cuenta puede activar varias instancias. EC2 se factura al cliente aparte.

| Escenario de uso continuo | Horas pagadas | Margen parcial simulado |
|---|---:|---:|
| 9 clientes con una instancia cada uno, mes de 30 días | 6.480 | 856,46 € |
| Los nueve comienzan el día 1 con 14 días gratuitos | 3.456 | 442,78 € |
| 9 sin prueba, 28 días | 6.048 | 797,37 € |
| 8 sin prueba, 30 días | 5.760 | 757,97 € |

La revisión independiente identificó la prueba de una instancia por comprador. Para llegar ya el primer mes de 30 días harían falta 16 clientes con una instancia cada uno bajo esa prueba y sin bajas. Un periodo de facturación corto o una sola baja borra el margen del caso de nueve. En [[PreciosAMI.csv]] hay precios superiores con funciones y servicio distintos. La hipótesis de cobrar 0,79 USD/h reduce el mínimo a 1.460 h pero exige demostrar que se vendería la edición avanzada. La alternativa gratuita limita lo que cabe cobrar por preparar la imagen.

El [panel de uso](https://docs.aws.amazon.com/marketplace/latest/userguide/usage-dashboard.html) estima el consumo. Separar prueba, descuento, factura del día 2 o 3 siguiente, cobro del comprador y envío al banco. En el caso de 6.480 h hay 1.231,20 USD en licencias y 984,96 USD tras comisión antes del cambio. Es saldo potencial pendiente de cobro. [Conciliar con la referencia de pago](https://docs.aws.amazon.com/marketplace/latest/userguide/billed-revenue-dashboard.html) y excluir ofertas privadas o consultoría. Sin dos vendedores comparables no imputamos ni una hora de venta.

## H31 · Qué abonó thanks.dev
[[Aportaciones por dependencias en thanks.dev]] · [Cuenta pública](https://opencollective.com/thanks-dev) · [[ConsultaThanks.ps1]] · [[LibroThanks.csv]] · [[ProyectosThanks.csv]]

Del 01-12-2025 al 30-11-2026 UTC. La consulta devolvió 90 de 90 débitos públicos por 72.517,56 USD. Cada identificación aparece una vez. Agrupamos el valor absoluto por cuenta de destino y mes, antes de redondear. El universo son 38 cuentas que recibieron algo por esta vía durante la ventana. Faltan los proyectos que nunca cobraron, otros medios de pago, los devengos y la fecha desde la que cada destino era elegible. No se puede estimar una probabilidad de éxito al lanzar un paquete.

| Destino | USD en 12 meses | Media mensual € | Mediana € | Sin aporte | Meses ≥100 € | Meses ≥800 € |
|---|---:|---:|---:|---:|---:|---:|
| Sentry | 27.000 | 2.025 | 0 | 11 | 1 | 1 |
| ESLint | 10.359,61 | 776,97 | 0 | 9 | 3 | 1 |
| urllib3 | 3.166,22 | 237,47 | 180,84 | 6 | 6 | 0 |
| Servo | 1.774,44 | 133,08 | 142,53 | 2 | 8 | 0 |

Los tres primeros por volumen concentran el 60,24 %. Veinte destinos aparecen en un único mes. De 456 combinaciones de cuenta y mes, 369 no registran aporte, 62 llegan a 100 € y 7 a 800 €. Ninguna cuenta llega a 800 € dos veces. Un desembolso puede agrupar meses anteriores. Las ausencias miden solo la frecuencia de este flujo de caja.

**Prueba de sensibilidad.** [Sentry](https://opencollective.com/sentry/transactions) registra el crédito de 27.000 USD el 14 de enero y también financia otros proyectos. Retirando esa cuenta quedan 37 destinos y 45.517,56 USD. Ninguna media mensual llega a 800 €, incluso suponiendo que una sola persona pudiera retirar el 100 % sin coste. En Servo, el más frecuente, una cuarta parte serían 33,27 €/mes de media. Comprobar reparto aprobado, gastos y transferencias antes de atribuir ingresos al mantenedor. La contradicción entre tabla y texto de un autor figura en [[FuentesDistribución.txt]].

## Riesgo conjunto y límites de la prueba
[[MedirDistribución.py]] y [[UmbralesDistribución.csv]] · Cambio fijo de comparación de 0,90 €/USD. Antes de impuestos personales. Los 30 €/mes de AMI y Unity son supuestos por canal para medir sensibilidad. No hay cuota observada de ese importe. Siguen pendientes costes profesionales y bancarios, infraestructura de prueba, devoluciones, licencias y soporte. Los casos con entrada cerrada implican cero desembolso hoy.

| Banca propia | Límite inicial | Tres meses sin ventas a 30 €/mes | Seis meses | Primer exceso | Dos canales a 30 € cada uno |
|---|---:|---:|---:|---:|---:|
| 1.250 € | 125 € | 90 € · 7,2 % | 180 € · 14,4 % | mes 5 | mes 3 |
| 2.000 € | 200 € | 90 € · 4,5 % | 180 € · 9 % | mes 7 | mes 4 |

La pérdida se mide desde máximo y se comparte en cartera. No aprobar seis meses de gasto de 30 € con la primera banca. Con la segunda quedarían 20 € para arranque y contingencias. Tampoco se ha acotado la cola de reclamaciones. Una caída de ventas y el dinero por liquidar se registran separados de una pérdida patrimonial. Las fichas recogen la exposición por operación cuando se conoce. Peor día, semana, trimestre real, rachas propias, recuperación y pasivos máximos son ND en las cinco vías. Tampoco se ha medido si caben en 50–150 h de arranque y menos de dos horas diarias en conjunto. Actualizaciones y soporte pueden coincidir. Sin reinversión modelada ni capital externo.

## Qué profundizar
En [[Herramientas de edición en Unity]] el volumen a 10 USD debía llegar a 22 ventas solo para 100 € en el escenario con fijos. Los casos recogidos no respaldan esa frecuencia sin promoción. [[Mapas en Avenza]] y [[Mantenimiento con Tidelift]] fallan antes de asignar presupuesto. Para una prueba futura conservar [[Control de licencias DaaS]]. En AMI una evidencia de horas estimadas sin remesa o de soporte continuo deja la decisión igual.
