# Criba de productos AWS
30-12-2026 · H25 · [[Licencias de datos empresariales]] · [[Productos para AWS DaaS]] · [[Control de licencias DaaS]] · [[Catálogo de evidencia]]

**Ninguna de las doce variantes justifica construir ahora.** La mejor prueba técnica detectó diferencias entre cuándo se asigna un contingente de acero y cuándo el archivo público lo muestra agotado. El posible producto sería un historial para auditoría. Sigue por detrás de la conciliación de prórrogas británicas, donde ya hay un usuario identificado de alertas. Mantener el control manual del 01-03-2027. Gasto y cobro propios de esta prueba, 0 €.

[[DoceVariantesAWS.csv]] · [[EscaparateDaaS.csv]] · [[ConsultasCribaAWS.txt]] · [[CribarDatosAWS.py]] · [[CohorteDBT.csv]] · [[TransicionesDBT.csv]]

## Qué permite observar el canal

Revisión de los 17 enlaces a productos del [escaparate oficial DaaS](https://aws.amazon.com/marketplace/solutions/data-as-a-service/) por ficha. Diez vendedores distintos. Ocho fichas gratuitas, seis de oferta privada y tres con precio público. En las 17 aparecen cero reseñas. Es una selección promocional con cinco fichas de Reuters y cuatro de Uber. Su composición impide estimar la tasa de venta del catálogo.

- [Aigen](https://aws.amazon.com/marketplace/pp/prodview-7gizqc5u6zalk) muestra 5 millones USD por 12 meses y una dimensión de 1 USD marcada como no disponible. [Crunchbase](https://aws.amazon.com/marketplace/pp/prodview-qbh23qidbvoze) muestra paquetes de 35.000 a 175.000 USD por 12 meses. Sin número de contratos públicos observable.
- Solo [Shovels](https://aws.amazon.com/marketplace/pp/prodview-acu5gjcotmk4c) muestra un mes entre las 17 fichas, a 599 o 999 USD. Ya se conocía. Weatherbit y O-mega, de [[Revisión anticipada de licencias]], quedan fuera de esta selección. Tampoco se encontró una serie de ventas atribuibles a la oferta pública de esos tres operadores ni a un editor pequeño comparable.
- La búsqueda incluyó fundadores, primeras ventas, renovaciones, liquidaciones y resultados negativos. Se separaron ADX, escritorios virtuales, herramientas de agentes y ventas negociadas. Los meses a cero, los importes vendidos y los abonos siguen **ND**. El [panel de cobros](https://docs.aws.amazon.com/marketplace/latest/userguide/collections-disbursement-dashboard.html) permitiría contrastar producto, visibilidad, acuerdo, ajustes y fecha con el depósito de un operador que lo documente públicamente. Aun así, una oferta pública puede canalizar una relación previa. Habría que acreditar también el origen del comprador.

## Cómo se eligieron las dos finalistas

La lista parte de decisiones que podrían repetirse sin trabajo a medida. Se priorizó la posibilidad de distinguir el valor incremental con versiones públicas o con una compra documentada. Cada fila del CSV aporta un dato que permite frenar antes de implementar. Los clientes son hipótesis salvo donde se identifica un pedido o uso concreto.

| Variantes | Qué las frena |
|---|---|
| Q3, sucesores de empresas por LEI | GLEIF ya distribuye diferencias. La resolución manual de entidades ambiguas comprometería la dedicación. |
| Q4–Q6, OCR japonés, mosaicos de Iowa y alias de cine | Generador disponible, etiquetas sin validar o derechos incompatibles. Difícil probar necesidad mensual de otro lote. |
| Q7–Q9, salidas de Chicago, cruces de Laredo y barcazas de St Louis | Las series públicas cubren el agregado. El dato que resolvería turnos, colas o precios adelantados exige otra fuente. |
| Q10–Q12, refinerías del Golfo, cortes eléctricos y mareas en Galveston | El promedio regional, el corte anual o una estación mareográfica dejan sin resolver la pregunta local. |

### Q1. Qué podía saber un comprador de acero en cada fecha

El [DBT británico](https://www.data.gov.uk/dataset/4a478c7e-16c7-4c28-ab9b-967bb79342e9/uk-trade-quotas) ofrece archivos históricos y advierte expresamente que los saldos pueden ir días por detrás de las asignaciones de HMRC. Excluye tomar decisiones operativas de disponibilidad con ellos. El producto ensayado sería una tabla por orden y periodo con saldo publicado, fecha de la versión, última asignación declarada y primera aparición del nuevo estado.

Se descargaron cinco versiones consecutivas de julio, con 9.564 filas cada una. Se eligió una apertura de trimestre para observar cambios tempranos, sin extrapolar frecuencia a otros meses. Entre el [2 de julio](https://data.api.trade.gov.uk/v1/datasets/uk-trade-quotas/versions/v1.0.929/metadata?format=html) y el [9 de julio](https://data.api.trade.gov.uk/v1/datasets/uk-trade-quotas/versions/v1.0.933/metadata?format=html) coinciden las 151 definiciones con inicio el 1 de julio por identificador estable. Bajan 63 saldos, 85 se mantienen y tres carecen de cifra comparable. En el subconjunto de 75 cuya primera partida comienza por 72 o 73 bajan 56 y dos pasan de abiertas a agotadas. Es un filtro de capítulos, sin clasificar jurídicamente cada producto ni sumar cantidades.

| Orden | Última versión abierta observada | Primera agotada observada | Última asignación declarada al aparecer agotada |
|---|---|---|---|
| 058649 | 03-07 | 05-07 | 01-07 |
| 058633 | 06-07 | 09-07 | 03-07 |

Las diferencias de cuatro y seis días entre la fecha declarada y la primera versión agotada incluyen los intervalos entre publicaciones. No miden la demora exacta de HMRC. Reconstruir una alerta histórica usando solo la última asignación introduciría información futura. El archivo debe conservar lo que decía cada versión.

**Refutación comercial.** [Barrett Steel](https://www.barrettsteel.com/uk-steel-quota-tracker/) ofrece un buscador público y dirige al visitante a comprar existencias. [True North](https://truenorth-engineering.co.uk/services/free-steel-quota-tracker-terms.html) ofrece seguimiento gratuito. [Taric Support](https://www.taricsupport.com/platform/) anuncia para 2027 una aplicación aduanera amplia por 87,85 € al mes por usuario. El valor puede estar en vender acero o resolver trámites completos. Falta un comprador que pague por conservar las revisiones, disponibles también en el archivo oficial. Reabrir únicamente si aparece esa compra y se supera el control del canal. Entonces contrastar el ahorro al reconstruir otro trimestre frente a descargar directamente las versiones. Detener si exige interpretar casos uno a uno.

Contains public sector information licensed under the Open Government Licence v3.0. Extractos adaptados de Department for Business and Trade, UK trade quotas. [Licencia y exclusiones](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Sin respaldo oficial.

### Q2. Rayos junto a plantas solares de Texas

**Preferencia revelada en otro mercado.** [SpendQuery](https://spendquery.com/award?id=CONT_AWD_1305M222FNWWG0018_1330_GS07F030DA_4732) recoge cuatro opciones anuales ejercidas por NOAA entre 2023 y 2026 para datos de descargas a tierra y GLD360 de Vaisala. Aproximadamente 2,01 millones USD comprometidos, incluidos 508.900 USD en febrero de 2026. Fuente secundaria con corte del 09-12. La consulta directa a la API de [USAspending](https://www.usaspending.gov/award/CONT_AWD_1305M222FNWWG0018_1330_GS07F030DA_4732/) agotó el tiempo. [Vaisala](https://www.vaisala.com/en/press-releases/2017-04/noaa-selects-vaisala-help-support-severe-and-extreme-weather-forecasts-and-research) documenta un contrato anterior en 2017. Son compras institucionales de observación de alta precisión, sin evidencia de remesa AWS, vendedor pequeño o demanda de la versión para siniestros.

El [sensor GLM de NOAA](https://www.ncei.noaa.gov/products/goes-terrestrial-weather-abi-glm) mide actividad total, incluidas descargas en nubes, a unos 10 km de resolución. Por sí solo no permite asignar un impacto a tierra junto a una planta. [Xweather](https://aws.amazon.com/marketplace/pp/prodview-rotty2t3u3b7y) ofrece gratuitamente Texas 2025 en AWS con una red propia. Faltan autorización para redistribuir y precio de actualización. [Weatherbit](https://aws.amazon.com/marketplace/pp/prodview-b4roj37iprvsq) incluye rayos en un paquete de 249 USD mensuales con muchos otros servicios. Tampoco acredita licencia para este derivado. Cerrar antes de invertir en la integración.

## Caja común y criterio de parada

Escenarios hipotéticos para una licencia mensual pública. Margen unitario en euros igual al precio en USD por 0,90 por 0,97 según el supuesto de cambio y la [comisión estándar del 3 %](https://docs.aws.amazon.com/marketplace/latest/userguide/listing-fees.html). Redondear al alza el objetivo más gastos dividido por ese margen. En cada pareja se comparan 30 €/mes de fijos supuestos frente a 118,64 €/mes si además se devengaran 88,64 € incrementales de actividad según el escenario previo. Ni el coste real ni la elegibilidad están validados. Escenario favorable sin recargos regionales, licencias adicionales, reembolsos, mora ni coste variable.

| Precio supuesto USD/mes | Clientes para 100 € | Para 800 € | Para 800 € si el margen cae 20 % | Neto tras perder un cliente desde el mínimo de 800 € |
|---|---|---|---|---|
| 49 | 4 / 6 | 20 / 22 | 25 / 27 | 782,76 / 779,68 € |
| 99 | 2 / 3 | 10 / 11 | 13 / 14 | 747,84 / 745,63 € |
| 249 | 1 / 2 | 4 / 5 | 5 / 6 | 622,13 / 750,87 € |

Con 99 USD y 30 € de fijos, perder una cuenta reduce el neto en 86,43 €. Dos meses sin entradas consumen 60 € o 237,28 € según el escenario. El segundo supera tanto 125 € sobre 1.250 € como 200 € sobre 2.000 €. Una devolución completa de 249 USD equivaldría a 224,10 € brutos antes de ajustes. La exposición conjunta, el plazo real de cobro, la recuperación, el soporte y las horas de mantenimiento siguen sin medir. Sin base para reinvertir ni contar ingresos en cartera.

Conservar [[Cobros y continuidad en AWS]] para acceso desde España, verificación, fiscalidad y cuenta de cobro. Verificar [derechos y requisitos de publicación](https://docs.aws.amazon.com/marketplace/latest/userguide/daas-publishing-requirements.html) antes de cualquier comercialización. El [lanzamiento de noviembre](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-marketplace-data-as-a-service/) impide observar ya tres meses naturales completos. El control exige dos operadores pequeños independientes con al menos 100 € netos cada mes durante tres meses y compradores del catálogo sin captación. Si aparecen, priorizar las 50 prórrogas de [[Productos para AWS DaaS]]. Sin esa señal conviene dedicar el tiempo a otras familias. Prueba retrospectiva cerrada, sin monitor activo.
