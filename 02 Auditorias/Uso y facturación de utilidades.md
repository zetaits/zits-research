# Uso y facturación de utilidades
[[Utilidades por uso en Apify]] · 30-12-2026 · USD · España como escenario

## Por qué estudiarlo
El pago por ejecuciones de software alojado añade una familia sin inventario ni catálogo comprado. El caso PDF permite contrastar directamente herramientas intercambiables y cuantificar la distancia a 100 y 800 € sin lanzar un servicio.

## Qué se puede cobrar
[Reglas por evento](https://docs.apify.com/actors/monetize/pay-per-event) · [Retirada](https://docs.apify.com/actors/monetize/monthly-payouts) · [Contrato](https://docs.apify.com/legal/store-publishing-terms-and-conditions) §§7, 9 y 10. Aplicar 80 % de los cargos elegibles menos uso de plataforma en el esquema ordinario. La guía excluye cuentas gratuitas. Promociones sujetas a reglas propias. Ingresos mostrados provisionales, posibles descuentos, facturas impagadas y correcciones. El saldo mensual negativo del Actor se limita a cero en el reparto, sin cubrir otros costes propios. Se suspende la remuneración de una herramienta defectuosa.

Identificación obligatoria, factura habitual el día 11 siguiente y emisión del pago entre el 21 y el 25. Mínimo de 20 USD por PayPal o Wise y 100 USD por otras vías según la guía. Transferencias y cambio pueden consumir parte del importe. No se verificó un alta española, una retirada local ni la situación profesional aplicable. Primera caja potencial en semanas, con posible acumulación adicional. Sin fondos conectados.

## Medición
[API del catálogo](https://docs.apify.com/api/v2/store-get) · [[CapturaActores.ps1]] · [[MuestraActores.json]] · [[ConsultasUtilidades.txt]]. 20 búsquedas dirigidas, primeras 15 posiciones por búsqueda, 300 filas y 242 identificadores únicos. Incluyen resultados de otros usos. No tomar 242 como competidores directos. Para comparar, primera consulta «pdf to markdown» y ruta exacta terminada en /pdf-text-extractor. La regla se eligió al inspeccionar la muestra y puede omitir sustitutos. Cifras de la API a la hora UTC de cada consulta.

| Autor | Usuarios de 30 días | Ejecuciones acumuladas |
|---|---:|---:|
| [gochujang](https://apify.com/gochujang/pdf-text-extractor) | 36 | 2.530 |
| [automation-lab](https://apify.com/automation-lab/pdf-text-extractor) | 191 | 10.828 |
| [memo23](https://apify.com/memo23/pdf-text-extractor) | 112 | 30.239 |
| [lergassy](https://apify.com/lergassy/pdf-text-extractor) | 21 | 875 |

La mediana de 74 usuarios mezcla clientes gratuitos y posibles pagadores. No dividir el acumulado por usuarios del mes. [MarkItDown](https://github.com/microsoft/markitdown) ofrece una opción local con licencia MIT. Automation-lab ya extrae texto por página y Markdown. Lergassy añade OCR, tablas y bloques. Una tarea más específica como validar que las tablas conserven sus totales necesitaría demanda pagada antes de programar.

## Prueba de magnitud
[[PruebasDecision.py]] · [[VolumenActores.csv]]. Escenario de automation-lab con una tarifa de inicio de 0,005 USD y 0,003 USD por PDF Bronze, todos de hasta 50 páginas para evitar el suplemento anunciado desde el 31-12. Una salida por documento. Supuesto 0,90 €/USD y todos los eventos elegibles. Sin cargos de cobro, mantenimiento ni infraestructura externa. No extrapolar al autor.

| Documentos por ejecución | Euros para el autor por ejecución antes de costes | Ejecuciones mensuales para 100 / 800 € |
|---|---:|---:|
| 1 | 0,00576 | 17.362 / 138.889 |
| 10 | 0,0252 | 3.969 / 31.747 |
| 100 | 0,2196 | 456 / 3.643 |

Con un solo documento por ejecución ni las 10.828 ejecuciones acumuladas del ejemplo equivaldrían a 100 € al precio simulado. Con cien documentos por ejecución cambia la conclusión. Ninguna métrica pública observada permite saber la distribución de los lotes o su origen orgánico. A mayor volumen, una incidencia común puede afectar a todo el mes.

## Control opcional
Si aparece información de tamaño de lote y pago, comparar a 30 días los mismos ID con los del JSON. El contador de ejecuciones incluye fallos o usos sin ingreso. Si un ID desaparece de la primera página, marcar ND, sin imputar cero. En el caso de 100 documentos y sin recargos, menos de 456 ejecuciones totales en un mes descartaría 100 € bajo esos supuestos. Superar la cifra solo justificaría buscar facturas. Exigir como mínimo dos operadores independientes con tres meses de liquidaciones y soporte medido para seguir, y seis meses para estudiar 800 €. Umbral propuesto. Captura puntual cerrada, sin monitor.
