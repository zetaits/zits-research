# Cobros y continuidad en AWS
[[Licencias de datos empresariales]] · [[Método de selección]] · H25 · 30-12-2026

**El canal admite compras sin contacto previo. La demanda para un proveedor pequeño sigue sin demostrarse.** Dos clientes al precio mensual de la referencia dejarían 25,54 € de holgura al mes frente al objetivo bajo supuestos favorables. Con un solo mes sin renovar de uno de ellos, la media anual ya queda por debajo de 800 €. No construir una integración todavía.

## Acceso desde España
1. [Snowflake](https://docs.snowflake.com/en/collaboration/provider-becoming#who-can-provide-paid-listings) enumera 20 países de facturación aptos para ofertar de pago. España no figura en esta lista. Poder comprar o acceder gratuitamente no resuelve la venta. No contar con una mudanza. Las [cifras globales](https://www.snowflake.com/en/blog/snowflake-marketplace-agentic-ai-growth/) mezclan distintos productos y operadores.
2. [AWS Data Exchange](https://aws.amazon.com/data-exchange/) anuncia el cierre de altas después del 15-01-2027 y el fin del soporte el 28-02-2028. Evitar nuevos desarrollos específicos de ADX. La [alternativa DaaS](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace-data-as-a-service/) lleva 41 días en disponibilidad general. Todavía no caben seis meses completos de observación desde ese lanzamiento.
3. [AWS Marketplace](https://docs.aws.amazon.com/marketplace/latest/userguide/seller-eligibility.html) contempla la UE para vendedores de pago, sujeta a ciudadanía, residencia permanente o entidad admisible. Para el escenario español comprobar perfil de Partner Central, plan de pago de AWS, identidad, [registro de IVA](https://docs.aws.amazon.com/marketplace/latest/userguide/provide-tax-information.html), documentación fiscal aplicable, KYC para EMEA y [cuenta bancaria](https://docs.aws.amazon.com/marketplace/latest/userguide/provide-bank-information.html) compatible con USD y SWIFT. La guía general aún remite a requisitos ADX para proveedores de datos. La [guía DaaS](https://docs.aws.amazon.com/marketplace/latest/userguide/daas-getting-started.html) parte del alta de vendedor de pago. Confirmar habilitación específica antes de imputar acceso.
4. La [oferta pública](https://docs.aws.amazon.com/marketplace/latest/userguide/daas-create-product.html) permite compra autónoma una vez revisada. Las solicitudes privadas son opcionales. Hacen falta una URL propia para activar la licencia, integración con ResolveCustomer y Entitlement Service, pruebas, [aprobación](https://docs.aws.amazon.com/marketplace/latest/userguide/daas-make-public.html), entrega, actualización y soporte. [Restricciones de contenido](https://docs.aws.amazon.com/marketplace/latest/userguide/daas-publishing-requirements.html). Preferir cálculos originales sobre datos no personales con permiso comercial trazable. Acceso público a un dato no acredita derecho de redistribución.

## Contraste de oferta y sustitutos
[O-mega en AWS](https://aws.amazon.com/marketplace/pp/prodview-6ax2seacf4qvw) ofrece datos sobre compras de datos para IA. Un mes para una organización cuesta 490 USD. El proveedor declara más de 6.400 registros, 18 tablas, fuentes, normalización, descarga, API y respuesta en un día hábil estadounidense. El conjunto procede de su actividad de intermediación. No hay prueba de que una alternativa nueva pueda cobrar lo mismo o trabajar menos de dos horas diarias.

Su [canal directo](https://aidata.broker/datasets) ofrece el mismo precio mensual y 4.900 USD al año. No hay manera de atribuir un comprador de la empresa a AWS por la existencia de la ficha. [Rightmark](https://rightmark.ai/deal-tracker/?rows=all) muestra 107 acuerdos en el corte, sustituto parcial para localizar operaciones. La ventaja a probar sería mantener comparables las unidades, la procedencia y el historial de revisiones de un sector concreto con costes de actualización bajos. Una simple lista de acuerdos ya está cubierta.

[[PreciosDatos.csv]] añade dos referencias del canal antiguo, ofertas mensuales de empleo a 99 USD y minerales a 125 USD. Con los mismos supuestos exigirían 10 y 8 licencias para 800 €, respectivamente. Sin atribuir a DaaS compradores, tarifas efectivas ni conversiones de ADX.

## Prueba de resistencia
[Comisión pública DaaS](https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html) del 3 %. Hipótesis de 0,90 €/USD y 30 € fijos por mes. A 490 USD quedan 427,77 € por organización antes de fijos. Umbral para dos, 475,38 USD por mes y organización. A 490 USD, el cambio mínimo ronda 0,87313 €/USD. Faltan desarrollo, licencias, actualización, devoluciones, soporte, obligaciones de empresa, costes bancarios y recargos regionales aplicables.

| Escenario | Neto mensual equivalente tras esos supuestos | ¿Alcanza 800 €? |
|---|---:|---|
| Una organización mensual | 397,77 € | No |
| Dos mensuales, doce meses completos | 825,54 € | Sí |
| Dos mensuales y una mensualidad perdida de 24 | 789,89 € | No en media |
| Dos mensuales con precio 3 % menor | 799,87 € | No |
| Una mensual y una anual | 754,25 € | No |
| Dos anuales | 682,95 € | No |
| Tres anuales | 1.039,43 € | Sí |
| Tres mensuales con precio 25 % menor | 932,48 € | Sí |

Para las anuales se simula el descuento directo de dos meses sobre la tarifa de AWS y se reparte el resultado entre doce. El precio exacto anual de AWS no se verificó. La caja real puede ser irregular. Sin renovación durante un mes, el peor mes de la variante de 23 mensualidades deja 397,77 € y la mediana 825,54 €. Once meses superan el objetivo. La cifra media no sustituye al calendario.

## Caja y riesgo
[[CajaDatos.csv]] · [[ContrasteCanales.py]] · [[ConsultasDatos.txt]] · [[CriteriosCanales.txt]]. Un solo canal por escenario, sin deuda, capital externo ni reinversión. [AWS desembolsa tras cobrar](https://docs.aws.amazon.com/marketplace/latest/userguide/managing-disbursements.html). En la simulación con dos meses de demora, los dos primeros meses consumen 60 € de caja y el año termina con 1.711,08 € pendientes. La media de caja neta del primer año es 682,95 €/mes con diez meses ≥800 €, frente a 825,54 € de devengo medio. La coincidencia con dos anuales responde a mecanismos diferentes.

| Banca | Límite | Caja en mes 2 con demora | Pérdida a seis meses sin ventas | Primer mes fuera del filtro sin ventas |
|---|---:|---:|---:|---:|
| 1.250 € | 125 € | 1.190 € | 180 € (14,4 %) | 5 |
| 2.000 € | 200 € | 1.940 € | 180 € (9 %) | 7 |

Un derecho de cobro pendiente no es una pérdida automática. Si uno ya valorado como realizable por 427,77 € se anula íntegramente, supera los dos límites iniciales. Con cuatro derechos simultáneos a dos meses el importe sería 1.711,08 €. Es un escenario de cola, no una frecuencia medida. El CSV separa saldo y patrimonio al cierre bajo cobrabilidad íntegra, sin cubrir caídas intrames. Sin serie real para medir impago, recuperación ni garantía de limitación.

## Prueba que justifica retomar
Guardar cada caso con identificador de ficha, versión, precio real, vía de entrada, mes, anulaciones, horas y abono neto. Buscar dos proveedores pequeños que separen ventas públicas de negociadas, con tres meses completos y al menos 100 € netos recurrentes por proveedor. Comprobar si una actividad con tres organizaciones soportaría un mes de cancelación, el precio anual y el coste real de sustitución. Para incorporar a cartera, exigir seis meses, derechos documentados, coste de incidencias y estrés admisible. No inferir ventas de reseñas ni alta de cliente de un anuncio. Revisión manual propuesta cuando haya tres meses completos desde el lanzamiento o si aparecen antes datos equivalentes de operadores. Sin vigilancia activa.
