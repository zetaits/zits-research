# Productos para AWS DaaS
30-12-2026 · H25 · [[Licencias de datos empresariales]] · [[Control de licencias DaaS]] · [[Catálogo de evidencia]]

**Cerrar la alerta genérica de vencimientos y el catálogo trimestral de baterías.** La primera tiene un problema concreto que merece contraste si se desbloquea el canal. Los datos de contratos pueden dar dos fechas distintas para el mismo acuerdo sin aclarar si se ejerció la prórroga. La segunda tiene un sustituto público que ya contrasta los permisos con actividad real. Ambas compiten por una sola banca.

[[ComprobarProductosAWS.py]] · [[ConsultasProductosAWS.txt]] · [[ComprasDatosUK.csv]] · Dos cortes técnicos cerrados y tres versiones de dos adjudicaciones. Los compradores observados no acreditan captación desde AWS ni cobro por un vendedor pequeño.

## 1. Calendario de renovaciones de contratos públicos británicos
Producto propuesto para analistas y equipos de licitaciones de proveedores. Un archivo diario por organización con fecha de finalización base, fecha máxima, cambios posteriores, evidencia de opción ejercida, fecha de primera observación y enlace de contraste. Mantener la incertidumbre explícita. Empezar por contratos de al menos 100.000 GBP si merece otra prueba.

**Compra real de un producto más amplio.** National Audit Office adjudicó 81.000 GBP a Tussell el 06-06-2024 por datos históricos, cartera de contratos y gasto, con un periodo inicial de tres años. El [registro de agosto de 2024](https://www.contractsfinder.service.gov.uk/Published/Notice/records/ocds-b5fd17-d980a5c5-9346-4296-afe0-678a1e3c11ff.json) indica fin el 30-06-2027. La [versión del 28-10-2026](https://www.contractsfinder.service.gov.uk/Published/Notice/releases/86cb0d28-2b7f-4aa8-a5b7-7c94da249c66.json) muestra 30-06-2028 en el campo estructurado, conserva el importe y sigue describiendo el cuarto año como opcional. Para el calendario, la segunda fecha es un límite candidato. No hay constancia en esos campos de un pago nuevo. [Coventry University](https://www.tussell.com/hubfs/Coventry%20Uni%20Testimonial%20-%202024_03_27.pdf?hsLang=en) declara utilizar avisos de renovación en un testimonio publicado por el vendedor. Ninguna evidencia aísla lo pagado por el aviso.

**Prueba contra una regla simple.** [[VencimientosFTS.csv]] · Primer lunes de noviembre de 2026, [API Find a Tender](https://www.gov.uk/government/publications/open-contracting). De los 439 avisos devueltos en la ventana, 271 llevan la etiqueta contract y fecha del día. Hay 221 contratos marcados activos de 190 avisos, tras distinguir el proceso y el contrato. La comparación pregunta cuánto varía un calendario que toma el primer fin publicado frente a otro que supone todas las opciones ejercidas.

| Cohorte | Activos | Con fin | Con máximo posterior | Fin en los 12 meses siguientes | De estos, fuera si se aplica el máximo |
|---|---:|---:|---:|---:|---:|
| Total | 221 | 163 | 50 | 78 | 8 |
| Al menos 100.000 GBP declaradas | 109 | 68 | 30 | 22 | 4 |

Ocho de 78 señales, un 10,26 %, dependen de la hipótesis. No es una tasa de error observada. En 58 contratos falta el fin explícito en el campo usado. Habría que investigar duración, fecha efectiva, lotes y avisos previos antes de prometer cobertura. El filtro por actualización del API y los cambios de versión impiden reconstruir con certeza lo que veía el comprador ese lunes.

**¿Se conoce el desenlace?** [[ComprobacionCierresFTS.csv]] · De diez finales base hasta el 30-11, seis ya habían llegado o llegaban el propio día del anuncio. Solo se encontró una comunicación posterior para el mismo proceso y contrato hasta el 29-12. El 103847-2026 figura después como terminado en [105383-2026](https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages/105383-2026). Los demás siguen sin clasificar. Otro expediente puede sustituir al anterior sin reutilizar su identificador.

**Competencia y parada.** [TenderTracker](https://tendertracker.co.uk/pricing) ofrece seguimiento y CSV gratuitos con cuenta. [Crawlwren](https://crawlwren.com/alerts/) anuncia resúmenes gratuitos, avisos personalizados con CSV a 59 USD/mes y equipo a 179. [Chancery Ledger](https://chanceryledger.co.uk/pricing) anuncia 39 GBP/mes e indicios de prórroga. Separar fechas no basta. Solo revisar la conciliación si aparecen abonos del canal. Comparar a ciegas 50 contratos con cambios, seleccionados antes de mirar su resolución, con el mejor registro comercial accesible legítimamente y la captura oficial. Medir cobertura correcta, retraso, falsas alarmas, casos irresolubles y minutos por revisión. Parar si la mejora necesita interpretación diaria o si las verdaderas prórrogas siguen sin documentarse. Sin confundir aciertos retrospectivos con ventas.

## 2. Baterías pendientes de obra y riesgo de desactualización
Producto propuesto para consultoras y proveedores de equipamiento. Entregar por trimestre recuentos y MW por fase, antigüedad del registro y horizonte del permiso, con historial de revisiones. Marcar los casos en que conviene verificar si la instalación ya opera. No interpretar la fecha como opinión jurídica.

El departamento británico DESNZ [adjudicó 110.800 GBP a Barbour ABI](https://www.contractsfinder.service.gov.uk/Published/Notice/releases/6d04398f-6eda-404b-b99c-4e424f33abcf.json) el 14-05-2025 por recopilar, administrar y mantener dos bases, REPD y HNPD, hasta mayo de 2026. Esto identifica un comprador de trabajo de actualización. No acredita compras de nuestro derivado. El [extracto oficial gratuito](https://www.gov.uk/government/publications/renewable-energy-planning-database-quarterly-extract) se publica trimestralmente y el umbral histórico de inclusión ha cambiado.

[[BateriasREPD.csv]] · Corte de septiembre publicado el 13-11-2026. De 14.968 filas hay 2.765 de baterías, 594 sin MW utilizables. Entre las 1.400 en espera de construcción, al 30-09-2026 el campo del límite del permiso muestra lo siguiente.

| Fecha consignada | Registros | Con MW | Con al menos 10 MW | Última actualización anterior al 01-10-2025 |
|---|---:|---:|---:|---:|
| Ya alcanzada | 333 | 219 | 157 | 304 |
| Sin fecha | 199 | 143 | 82 | 146 |
| En los doce meses siguientes | 151 | 103 | 81 | 123 |
| Posterior | 717 | 611 | 356 | 346 |

La comparación manual con [Renewable Energy Foundation](https://www.ref.org.uk/energy-data/notes-on-renewable-generation-and-storage-in-planning) refuta el valor de una simple alerta. REF documenta 74 cortes y 39 baterías que considera operativas pese al estado administrativo. Cuatro ejemplos citados por REF, 7160, 7556, 10730 y 11787, siguen en espera en el CSV. La última estaría entre las 81 de al menos 10 MW con fecha próxima. Son ejemplos dirigidos, sin estimar precisión general ni validar nosotros los medidores.

[GridAtlas](https://gridatlas.net/pricing) anuncia mapa gratuito, alertas a 29 GBP/mes y exportación con historial a 99 GBP/mes. Sin precio público de su API. La URL del trimestre precedente redirige al mismo fichero actual. La auditoría conserva un solo corte. Una licencia mensual requeriría señales intermedias de uso comercial permitido y mejor cobertura que REF. Sin evidencia de ambos extremos, archivar.

## Derechos, distribución y caja de ambas variantes
El [catálogo de REPD](https://www.data.gov.uk/dataset/a5b0ed13-c960-49ce-b1f6-3a6bbe0db1b7/repd) y la licencia incluida en los paquetes OCDS remiten a la [Open Government Licence](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), que admite adaptación comercial con atribución y exclusiones como datos personales y derechos de terceros. Los CSV conservan campos seleccionados para la prueba. Antes de vender, comprobar cada insumo y su versión, excluir personas y datos reidentificables, agrupar o suprimir celdas que lo requieran y respetar los [requisitos DaaS](https://docs.aws.amazon.com/marketplace/latest/userguide/daas-publishing-requirements.html). REF y comparadores se usan únicamente para contraste.

Contains public sector information licensed under the Open Government Licence v3.0. Fuentes adaptadas de Cabinet Office y DESNZ. Sin respaldo oficial.

La [oferta pública](https://docs.aws.amazon.com/marketplace/latest/userguide/daas-create-product.html) admite compra autónoma una vez revisada, con URL de activación propia. Mantener [[Cobros y continuidad en AWS]] para acceso desde España, gestión de licencias, soporte y pago después de recaudación. La búsqueda pública no aportó renovaciones ni remesas DaaS atribuibles a estos segmentos. Sigue vigente el control manual del 01-03-2027, sin procesos programados.

[[UmbralesProductosAWS.csv]] · Precios de ensayo por organización y mes. 59 y 179 USD imitan los niveles publicados de Crawlwren. 119 USD es una hipótesis inferior a las 99 GBP de GridAtlas Pro, equivalentes a 126,54 USD con [cambios BCE del 29-12](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261229.pdf). Sin equivalencia demostrada de funciones. Escenario del proyecto a 0,90 €/USD y [3 % de comisión](https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html).

| USD | Clientes para 100 / 800 € con 30 € fijos | Con 118,64 € fijos | Para 800 € con esos 118,64 € y una baja | Para 800 € con esos 118,64 € y precio un 20 % menor, sin baja |
|---:|---:|---:|---:|---:|
| 59 | 3 / 17 | 5 / 18 | 19 | 23 |
| 119 | 2 / 8 | 3 / 9 | 10 | 12 |
| 179 | 1 / 6 | 2 / 6 | 7 | 8 |

Con 18 clientes a 59 USD y gasto de 118,64 € quedarían 808,49 €. Perder una mensualidad reduce ese mes a 756,98 €. Dos meses sin desembolso acumularían hasta 1.854,25 € de derechos antes de fijos si todas esas facturas fueran cobrables. Un retraso afecta a la liquidez. Una anulación simultánea de tres mensualidades ya valoradas afectaría al patrimonio en 154,52 € y cuatro en 206,03 €, por encima respectivamente de 125 y 200 € respecto a las bancas iniciales. Sin frecuencia observada.

Las dos bancas necesitan el mismo número de compradores. Sin ventas, 30 €/mes superarían el límite al quinto mes en 1.250 € y séptimo en 2.000 €. Si correspondiera el incremento de 88,64 € de [[Revisión anticipada de licencias]], el segundo mes ya excedería ambos límites. Los gastos comunes solo se computarían una vez. No se midieron horas de desarrollo o mantenimiento, costes finales, devoluciones, caída histórica ni recuperación. Sin extrapolación a cartera, reinversión o financiación ajena.
