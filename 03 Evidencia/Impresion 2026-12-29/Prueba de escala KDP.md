# Prueba de escala KDP
[[Impresión bajo demanda]] · H03 · 29-12-2026 · EUR · Amazon.es

## Evidencia consultada
[[KDPfuentes.zip]] contiene texto visible por identificador y metadatos de respuesta. Diez respuestas 200. [[ContratoKDP.txt]] conserva aparte el [acuerdo](https://kdp.amazon.com/es_ES/terms-and-conditions) actualizado el 21-10-2026. La primera extracción del acuerdo falló por ausencia de título HTML. Se repitió y corrigió en [[capturarKDP.py]]. Ejecutar solo en carpeta nueva con Python, requests y beautifulsoup4. Evitar guardar parámetros de redirección. Revalidar antes de operar.

Consultas con site:kdp.amazon.com y términos siguientes, limitando las primeras cuatro a /es_ES/help.

- gastos impresión tapa blanda 110 Amazon.es 2,05 → [tamaño normal, negro, 24–110 páginas](https://kdp.amazon.com/es_ES/help/topic/G201834340).
- regalías tapa blanda amazon.es 9,99 → [tramos](https://kdp.amazon.com/es_ES/help/topic/G201834330) y [base sin IVA](https://kdp.amazon.com/es_ES/help/topic/G8BKPU9AGVZSF9QF).
- cobro españa transferencia bancaria 60 días → [calendario](https://kdp.amazon.com/es_ES/help/topic/GK2MKZUL6U3SFBPZ) y [tabla UE](https://kdp.amazon.com/es_ES/help/topic/GJD7DFFX6X88AK46).
- clasificación ventas libros cálculo ventas Amazon → [posición relativa](https://kdp.amazon.com/es_ES/help/topic/G201648140).
- Documentos identificación España DNI pasaporte España → [España](https://kdp.amazon.com/es_ES/help/topic/GPNK6AZSQH5JCL8G).
- cuenta fiscal derechos KDP titular → [cuenta](https://kdp.amazon.com/es_ES/help/topic/G202187760) y [autoría](https://kdp.amazon.com/es_ES/help/topic/G200672400).
- contenido acertijos actividad crucigramas bajo contenido → [rompecabezas generalmente fuera de poco contenido](https://kdp.amazon.com/es_ES/help/topic/GGE5T76TWKA85DJM). Revisar clasificación efectiva.
- Amazon KDP términos condiciones devoluciones regalías servicio cliente → se siguió el enlace oficial al pie de la ayuda. Apartados 5.3.4, 5.4.1 y 5.4.8.

## Cálculo y límites
Ejecutar python EscalaKDP.py aquí. [[EscalaKDP.py]] reproduce [[EscenariosKDP.csv]]. Ejemplares mensuales = techo de (objetivo + fijo) / (regalía × fracción conservada). Sensibilidad continua de devoluciones sobre el volumen esperado. No se asignan probabilidades. Los importes de lista, regalía y saldo están en céntimos. En los tres puntos elegidos el cálculo es exacto a céntimos.

La lista de 10 € mejora la regalía un 34,35 % frente a 9,98 €. Mantendría ingresos con el 74,43 % del volumen anterior. Pasar de 10 a 12 € exige conservar el 76,70 % del volumen para empatar. La elasticidad es desconocida. Las cifras excluyen inversión editorial, obligaciones empresariales sin determinar, publicidad y fiscalidad personal. No existe una serie de ventas ni un techo verificable.
