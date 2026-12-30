# Ventas registradas de bloques
[[Comercio con logística delegada]] · 29-12-2026 · EUR y USD

## Fuente y alcance
[[Guia21058.json]] reúne las 14 consultas, referencias, URLs y datos numéricos. La lectura directa de 9 URL públicas devolvió 403 en todas, ver [[BloquesLecturas.zip]] y [[BloquesConsultas.json]]. [[CapturaBloques.py]] documenta el intento, no repetir mientras dure el bloqueo. Se consultó el índice web público. Sin autenticación, evasión o capturas recurrentes. La guía de la orquídea 10311 no apareció accesible. La tabla de despiece no mide ventas de cajas. El catálogo de 40565-1 exigía JavaScript.

Se amplió la consulta 9 a 35 resultados y 32.000 tokens. Trece guías de sets identificadas. Selección para prueba de método del primer resultado con ambos estados identificados y desglose mensual, [21058-1](https://www.bricklink.com/catalogpg.asp?s=21058-1), copia del día anterior según buscador. Sin muestreo aleatorio ni acceso directo a la tabla completa. La [definición de BrickLink](https://www.bricklink.com/help.asp?helpID=31) del 06-06-2025 separa anuncios y pedidos de seis meses, excluyendo cancelados. Pueden existir impagos, devoluciones o revisiones. Desconocidos país, vendedor, portes, sellado, integridad exacta y tratamiento fiscal. No acredita ingreso bancario.

En el JSON cada grupo de seis valores de agregados indica veces, unidades, mínimo, media, media por unidad y máximo. Primero ventas nuevas y usadas, luego ofertas nuevas y usadas (lotes en vez de veces). En meses se conserva cantidad, marca aproximada del cambio y USD por unidad. Solo aparecen 23 líneas de octubre a diciembre, sin fecha diaria. La última ventana no cubre todo diciembre.

| Estado | Ventas | Unidades | USD ponderado | Lotes ofertados | Uds. ofertadas | USD ponderado anunciado |
|---|---|---|---|---|---|---|
| Nuevo | 40 | 50 | 117,55 | 106 | 321 | 158,71 |
| Usado | 23 | 23 | 72,01 | 28 | 31 | 93,34 |

Octubre 3 uds a 100,70 USD, noviembre 9 a 130,44 y diciembre parcial 18 a 116,83. El script reproduce los tres promedios. El resto de los seis meses no se imputa a cero.

## Entrada y simulación
[LEGO España](https://www.lego.com/es-es/product/great-pyramid-of-giza-21058) indexada como descatalogada. [Castro Electrónica](https://www.castroelectronica.es/es/product/lego-architecture-grande-piramide-de-gize--lego) muestra en copia indexada de hace tres meses 21058, EAN 5702017152349, 151,39 € IVA incluido en línea. El enlace directo no se abrió. Se usa solo como sensibilidad de precio, sin stock, entrega ni pedido en firme. La guía enlaza por set y nombre, sin cotejo del EAN de salida.

Ejecutar python Prueba21058.py aquí. [[Prueba21058.py]] genera [[Salida21058.csv]]. Escenario favorable con cambio supuesto 0,90 €/USD, recuperación íntegra de IVA supuesto al 21 % en compra, sin repercusión de IVA sobre salida y 3 % por pedido individual de hasta 500 USD según [tarifa 23-04-2024](https://www.bricklink.com/help.asp?helpID=38). Se omiten cobro, portes, devoluciones, preparación, almacén, incidencias y fijos para refutar antes de profundizar. No es declaración fiscal ni cotización actual. Columnas de compra máxima neta = precio USD × 0,90 × 0,97 menos objetivo × 6 / 50. Al precio medio incluso capturando las 50 unidades en seis meses, sin otros costes, haría falta comprar por 90,62 € netos para 100 €/mes o 6,62 € para 800 €/mes. No extrapolar a mercado futuro.

A 151,39 € y 8 / 13 unidades la pérdida sería 179,96 / 292,43 € al precio medio o 415,81 / 675,68 € al mínimo, superiores a 125 / 200 €. El máximo observado aplicado a todo el lote apenas daría 97,73 / 158,81 € antes de costes omitidos. La merma íntegra de una caja sin recuperación física cuesta 125,12 € incluso recuperando IVA. Sin recuperación de IVA costaría 151,39 €. Caben 0 / 1 cajas bajo estrés de pérdida completa. Sin medición de capital retenido, plazo real, recuperación o horas.

## Acceso y límites
- [Países, 26-01-2026](https://www.bricklink.com/help.asp?helpID=2687). España no figura en las bajas. [Verificación, 21-08-2026](https://www.bricklink.com/help.asp?helpID=2440). Al menos una valoración positiva neta de vendedor válido, dirección comercial, identidad, inventario acreditado y método de envío. Revisión que puede tardar dos semanas o más. Sin alta personal comprobada.
- [Política de publicación, 08-02-2023](https://www.bricklink.com/help.asp?helpID=103). Se exige posesión física en el país registrado y se prohíbe envío directo desde proveedor. No se acredita que el stock ya adquirido en poder de un almacén español independiente cumpla dicha condición. No confundir ambas modalidades. Falta prueba de recepción, expedición y devoluciones.
- [Cobro, 21-02-2022](https://www.bricklink.com/help.asp?helpID=18). Pago integrado directo a cuenta vinculada PayPal o Stripe. [Proceso, 05-01-2026](https://www.bricklink.com/help.asp?helpID=177). El vendedor sigue gestionando pedidos y excepciones. Sin plazo bancario acreditado ni permiso asumido para automatización.
