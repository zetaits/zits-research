# Concentración de premios PATROLL
30-12-2026 · [[Antecedentes de patentes en PATROLL]] · [[Contraste de premios por investigador]]

**Una sola persona de la muestra cruzaría 800 € de media y quedaría por debajo al perder su mejor mes.** El pagador publica adjudicaciones repetidas. La falta de remesas, horas y reparto individual impide estimar una renta propia.

## Qué se ha medido
Lectura de la sección de [noticias de Unified Patents](https://www.unifiedpatents.com/insights?category=PATROLL) mediante páginas sucesivas hasta rebasar el 01-12-2025. [[PaginasPremios.csv]] conserva las 12 direcciones, cinco entradas por página. La primera es móvil. Ventana de anuncios completos diciembre de 2025 a noviembre de 2026. Se excluyen aperturas, publicaciones sin importe asignado, temas de seguridad y fechas fuera de ventana. Ejemplo negativo, Paypulz publica hallazgos sin una cifra adjudicada identificada el 23 de octubre. No se ha consultado una base privada ni automatizado la extracción de PATROLL.

[[PremiosPublicados.csv]] conserva 19 anuncios con importe. En [junio](https://www.unifiedpatents.com/insights/2026/6/25/2000-awarded-for-gaea-data-storage-patent-prior-art) y [julio](https://www.unifiedpatents.com/insights/2026/7/17/2000-awarded-for-gaea-data-storage-patent-prior-art) se repiten la patente 12.265.715, las referencias 9.069.703 y 10.289.547 y Umesh Kumar junto a Josh o Joshua Beck. La convocatoria colectiva del 24 de abril ofrecía 8.000 USD y el 16 de junio se habían adjudicado 6.000 en otros tres expedientes. Se imputa una sola vez el resto de 2.000 en la primera fecha. Si realmente fueran dos, la media del primero subiría de 1.134 a 1.206,75 € y la media sin el mejor mes de 770,25 a 843 €. El supuesto cambia la decisión. No se fusionan Adrei y Andrei Gilya sin confirmación. Un nombre no acredita identidad única.

## Simulación y objeciones
[[MedirPremios.py]] divide cada anuncio por igual entre grupos y después entre integrantes. La barra en el CSV separa grupos y el signo + separa firmantes. No hay constancia del reparto exacto. Los 18 anuncios deduplicados suman 51.000 USD, con 16 de 25 grupos compartidos. [[MesesPremios.csv]] incluye los meses sin anuncio dentro de la muestra como cero adjudicado en este canal. La falta de publicación no prueba que nadie cobrase. El archivo conserva solo nombres ya públicos. Faltan todos los participantes que nunca aparecen.

| Nombre | USD asignados en el modelo | Meses con mención | Media mensual parcial | Media anulando el mejor mes |
|---|---:|---:|---:|---:|
| Umesh Kumar | 16.000 | 6 | 1.134 € | 770,25 € |
| Ekta Aswal | 5.500 | 2 | 370,12 € | 6,38 € |
| Pankaj Kumar | 4.000 | 2 | 261 € | 42,75 € |

Divisor de doce meses incluso al retirar un éxito. Para Umesh, abril y mayo suman 10.000 de los 16.000 USD. Suponer que no se obtiene parte de ningún premio compartido reduce su volumen a 8.000 USD. En la variante central, necesitaría 11.410 USD anuales aproximadamente para promediar 800 €. La selección retrospectiva del ganador y la falta de meses comparables de otro investigador limitan el resultado.

[PayPal España Business](https://www.paypal.com/es/business/paypal-business-fees) indica 3 % sobre tipo base en determinadas conversiones y retirada estándar local sin tarifa cuando no hay conversión. Se aproxima como recorte del 3 % sobre 0,90 €/USD. Faltan tipo de pago, tarifa por recepción, retenciones, gastos de actividad, búsquedas, dedicación y cambio efectivo. [[CajaPremios.csv]] separa dos supuestos de saldo realizable al cierre, sin reinvertir, sin retiradas y antes de impuestos personales. Con dos meses hipotéticos de demora y 30 € fijos, la caja del primer participante caería 180 € hasta mayo. Si el derecho ya fuese enteramente cobrable la caída patrimonial sería 120 €. Hay hasta 8.730 € pendientes. Una reversión de 873 € supera ambos límites iniciales. Sin premio, cuatro meses con 118,64 € de gastos condicionales consumen 474,56 €. Ver [[Revisión anticipada de licencias]].

## Duración y ventaja
Contra las páginas 3, 4 y 6 del archivo, los plazos publicados de Flash Uplink, Near Field y Transparent terminaban el 07-11, 05-09 y 18-07 de 2026. Hasta el anuncio pasaron 22, 85 y 66 días respectivamente. No usar esos retrasos como tiempo de pago. ContactWave tiene anuncio de ganador el 12-05 anterior al cierre anunciado del 16-05. Excluirlo del cálculo de duración. No imponer una latencia universal.

Las [condiciones](https://patroll.unifiedpatents.com/terms-of-use) impiden minería del sitio y limitan contactos. Hay que aclarar la divergencia entre su licencia exclusiva y la no exclusiva del [acuerdo del investigador](https://patroll.unifiedpatents.com/researcher-agreement) antes de reutilizar resultados. El acuerdo contempla verificación y eventual devolución del premio. Pearl ya genera cuadros y los anuncios citan hasta 30 mensuales por investigador. La ventaja a comprobar sería reducir lecturas irrelevantes y falsas coincidencias con índices de fecha y terminología sobre material externo permitido. No hay prueba de ahorro frente a Pearl más búsqueda manual. Sin envíos, contactos, cuentas ni gasto.
