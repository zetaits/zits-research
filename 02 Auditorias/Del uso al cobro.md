# Del uso al cobro
[[Regalías y frecuencia de cobro]] · [[Catálogo de evidencia]] · 30-12-2026

**Investigar el desglose de Canva antes de producir.** Es la única vía del corte con una serie reciente de siete meses y una segunda fuente que identifica el número de usos y separa bonos en un mes. Son autores distintos. No hay prueba de que una cartera española de documentos repita ninguno de los resultados.

## Dos maneras de sobrestimar Canva
[[ConsultasCanva.txt]] · [[SeriesCanva.csv]] · [[Validación de regalías de documentos]]

[Digatelier](https://digatelier.nl/how-i-made-51707-in-my-first-month-as-an-official-canva-creator/) publica 517,07 USD en junio parcial de 2024. Las dos recompensas de 250 y 200 explican el 87,03 %. A 0,90 €/USD quedan 60,36 € de regalías antes de otros gastos. El desglose de usos gratuitos y Pro suma 67,06 USD, un céntimo por debajo de lo declarado. Julio contiene otro incentivo sin cuantificar y promoción en Pinterest. Un [segundo autor](https://www.reddit.com/r/canva/comments/1f3lvap/canva_template_creator_pay/) estima 280 USD por 10.000 exportaciones al mes con unas 200 plantillas. Las cifras son testimonios y las composiciones de catálogo pueden diferir.

| Base por uso | Para 100 € con 30 € de gasto | Para 800 € con 30 € de gasto |
|---|---:|---:|
| 67,07 USD / 468 | 1.008 | 6.436 |
| 67,06 USD / 468 | 1.009 | 6.437 |
| 280 USD / 10.000 | 5.159 | 32.937 |

La mezcla de usos cambia el resultado mucho más que el céntimo de diferencia. [Canva](https://www.canva.com/es_es/help/canva-creators-program/) remunera desde un fondo. Los cocientes de 2024 no fijan una tarifa actual. Al ritmo de 50 usos mensuales por plantilla que sugiere el segundo testimonio, harían falta 659 plantillas igualmente productivas para 800 € en el último escenario. Incluso 150 h de arranque dejarían menos de 14 minutos por plantilla para crearlas, revisarlas y gestionar rechazos. La relación puede empeorar al ampliar el catálogo.

[Nekomaru](https://note.com/nekodesign/n/n14e5bcb96360) enumera siete meses pese al título de seis. A 184,09 JPY/EUR de [referencia](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2025/12/20251231.pdf) resultan 251,74 €/mes de media, 135,80 € de mediana y 7,60 € en el peor mes. Solo diciembre llega a 800 €. Ningún mes declarado a cero. Sin diciembre la media baja a 137,07 € antes de gastos. De junio a agosto sumó 154,27 € con redondeo mensual. Tras restar 90 € simulados al trimestre quedarían 64,27 € en total. El autor refiere producción diaria. No se conoce el tiempo ni la proporción imputable a documentos.

## Caja frente a rentabilidad
[[CajaPlantillas.csv]] aplica los siete importes a un escenario hipotético de devengo mensual. Gasto de 30 € al empezar el mes. Pago el 15 del siguiente si el saldo alcanza el equivalente a 25 USD. La [ayuda operativa](https://canva.com/help/article/set-up-payout-details) especifica 25 para wire y 10 para otros medios tras retención. El primer mes queda debajo de ambos umbrales y el acumulado del segundo supera ambos. Enero se utiliza solo para el último abono sin cargar otro mes de producción.

| Banca propia | Caja mínima antes de abono | Caída de caja | Cierre de diciembre | Pendiente | Tras la remesa final hipotética |
|---|---:|---:|---:|---:|---:|
| 1.250 € | 1.160 € | 7,2 % | 1.862,42 € | 939,76 € | 2.802,18 € |
| 2.000 € | 1.910 € | 4,5 % | 2.612,42 € | 939,76 € | 3.552,18 € |

Se recupera la caja inicial en septiembre. El mayor saldo pendiente se concentra en un único pagador. Si la última remesa no llega se conserva la caja de diciembre y desaparece ese cobro previsto. Un retraso por sí solo no reduce el patrimonio en el mismo importe. No se ha observado esa secuencia en una cuenta bancaria. El ejercicio supone que todo el ingreso publicado es devengo transferible y omite impuestos personales, retenciones, gastos de cobro y costes empresariales aún desconocidos. No es una previsión.

## Por qué no se financian las otras cuatro vías
- [[Efectos de interfaz en Pond5]] · 21 licencias a 4 USD generarían 25,20 USD de participación y permitirían cruzar el umbral en el caso favorable. Lograr 800 € con gastos requiere 769. El precio general, las 182 posiciones y los dos relatos de meses sin ventas no permiten estimar ventas por efecto.
- [[Patrones de tejido en Ravelry]] · Con 30 € y una muestra mínima al mes hacen falta 198 ventas a 6 USD. Para facturar esos 1.188 USD, solo 255–263 de 10.059 vendedores con ventas habrían alcanzado el importe en enero de 2019, según los límites de los tramos. La muestra histórica ya excluye a quienes no vendieron. No usar esa fracción como probabilidad de éxito.
- [[Crucigramas para prensa]] · [[FirmasDomingo.csv]] registra 40 firmas en 30 domingos, 26 de formato 21×21. De 31 personas, 25 aparecen una vez, tres dos veces y tres en tres ocasiones. Bajo reparto igual, el máximo son 2,5 equivalentes en siete meses. Valorarlos todos a la tarifa futura de 2.250 USD da 723,21 €/mes antes de gastos. Con 30 € de gasto mensual se requieren cinco dominicales individuales al año para promediar 800 €. El censo parcial no prueba el máximo anual de un colaborador.
- [[Aventuras en PDF en DriveThruRPG]] · A precio sugerido constante de 4,99 USD y 65 %, 25 aventuras vendiendo cuatro copias al mes cada una dejarían 261,92 € tras 30 € de gastos. Este escenario extiende la frecuencia de los éxitos al catálogo completo. A 2 USD efectivos harían falta 710 ventas para 800 €. Sin medir recurrencia no se justifica escribir 72 aventuras ni externalizar ilustraciones.

## Riesgo por banca y reproducción
Ejecutar [[MedirRegalías.py]] con Python 3.10+ para regenerar [[EscalaRegalías.csv]] y la caja. Se comprueban los 61 tramos de Ravelry, las 182 duraciones, nueve observaciones de Canva y continuidad de las fechas dominicales. Las alternativas compiten por una sola banca. Sin reinversión, capital externo ni pruebas activas.

Los 30 € mensuales son una hipótesis de gasto, no una tarifa de las plataformas. Sin ingresos, 90 € de gasto trimestral y 180 € semestrales suponen 7,2 % y 14,4 % de 1.250 €, o 4,5 % y 9 % de 2.000 €. Los límites de 125 y 200 € se cruzan en los meses quinto y séptimo. Con dos gastos independientes de 30 €/mes se cruzan en el tercero y cuarto. Las reclamaciones y la pérdida de distribución afectan a catálogos enteros. Las fichas separan pérdidas por encargo o devolución y saldos retenidos. Peor día, semana, trimestre propio, caída patrimonial, recuperación real, horas iniciales y soporte posterior son ND. No hay base para aprobar los filtros ni para sumar cobros de autores diferentes.
