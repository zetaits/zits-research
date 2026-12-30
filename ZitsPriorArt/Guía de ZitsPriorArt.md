# Guía de ZitsPriorArt
**Desarrollo cerrado para el objetivo actual.** Ver [[Viabilidad técnica y económica de ZitsPriorArt]] y [[Segunda prueba de ZitsPriorArt]]. El segundo índice mejoró la cobertura, sin recuperar referencias premiadas entre los cien primeros. No repetir sin evidencia que cambie la decisión. Las órdenes siguientes solo reproducen las pruebas.
Prototipo local de búsqueda documental para [[Antecedentes de patentes en PATROLL]]. Estado del 30-12-2026 en [[Validación retrospectiva de ZitsPriorArt]]. Sin cuentas, descargas automáticas, comunicaciones ni servicios en segundo plano. No genera ni presenta propuestas. No determina la admisibilidad de un documento.

## Repetir el corte congelado
Desde la raíz, Python 3.10+ estándar. La carpeta de resultados es nueva e independiente de las fuentes. Para un equipo compartido, trabajar en un clon temporal y borrarlo tras verificar la entrega.

```sh
python -B ZitsPriorArt/zpa.py consultas --caso Z07
python -B ZitsPriorArt/zpa.py buscar
python -B ZitsPriorArt/zpa.py ver --caso Z07
python -B ZitsPriorArt/evaluar.py
python -B -m unittest discover -s ZitsPriorArt -v
```

Por defecto lee de `03 Evidencia/ZitsPriorArt 2026-12-30` y escribe en `resultado-zpa`. Se puede fijar otra carpeta con `--salida` en buscar, ver y evaluar. Los comandos de cálculo sustituyen sus salidas. Las pruebas comparan las cinco tablas derivadas con la captura conservada y comprueban que se rechaza un orden truncado.

## Otro expediente
1. Preparar una carpeta nueva, por ejemplo `lote`, con un `ObjetivosZPA.csv` como el de evidencia. Un caso por fila. Usar código de publicación, corte conservador documentado, fecha de publicación del objetivo, título y dos consultas en inglés, sin consultar adjudicaciones. Fechas ISO. Solo casos ordinarios autorizados.
2. Generar enlaces con `python -B ZitsPriorArt/zpa.py consultas --datos lote`. Consultar manualmente las fuentes permitidas. Estos enlaces proponen una búsqueda nativa por fecha, distinta del buscador web usado en diciembre. Conservar su orden y verificar las fechas y citas en origen. Anotar los fallos y los segundos reales por tarea.
3. Preparar `CandidatosZPA.csv` con el esquema del corte o importar archivos locales CSV UTF-8 separados por comas. Para importar, cada archivo ha de contener como mínimo las columnas `id,title,publication date`, por ejemplo `US-123456-A,Example,1999-02-01`. Se admiten dos líneas preliminares. La fecha es de publicación y puede quedar vacía si se desconoce. Indicar los archivos de confianza en `lote/EntradasZPA.csv` siguiendo este ejemplo.

```csv
caso,via,archivo,puente
A01,web,primera.csv,
A01,alternativa,segunda.csv,
A01,citada,citas.csv,
A01,similar,similares.csv,
A01,salto,referencias.csv,US123456A
```

Una fila por vía y puente. Quitar las filas no disponibles. Registrar las citas directas conocidas del objetivo como `citada` para excluirlas. `externa` admite una lista adicional identificada en el protocolo. No usar datos de respuestas para el buscador.

```sh
python -B ZitsPriorArt/importar.py --datos lote
python -B ZitsPriorArt/zpa.py buscar --datos lote --salida revision
python -B ZitsPriorArt/zpa.py ver --salida revision --caso A01
```

El importador conserva una captura preexistente y se detiene si ya hay candidatos. El buscador solo necesita objetivos y candidatos. Agrupa por país y número, descarta ambigüedades de versión o fecha y ordena títulos. Los términos ausentes ayudan a revisar, sin inferir que falten en el documento. Revisar la fuente, reivindicaciones y reglas aplicables antes de considerar cualquier resultado útil.

## Evaluar sin contaminar
Guardar protocolo, entradas y salidas en un commit antes de abrir respuestas. Un evaluador independiente añade después `RespuestasZPA.csv` y `MetadatosPremiosZPA.csv` con los encabezados del corte y una fila por referencia para los metadatos, incluso cuando se desconoce la fecha. Ejecutar `python -B ZitsPriorArt/evaluar.py --datos lote --salida revision`. Se recalcula y coteja el orden antes de leer las respuestas. El control web se renumera sobre los supervivientes de la consulta principal. Las columnas `diag_` contienen respuestas introducidas deliberadamente para probar la clasificación. Nunca contarlas como recuperaciones. Los umbrales de 4 aciertos y 2 de ventaja son específicos del protocolo de 20 casos.

Ver [[ProtocoloPrevio]], [[ConsultasZPA.txt]] y [[Catálogo de evidencia]]. Sin permisos para iniciar actividad económica.

## Repetir la fase II sin descargas
Desde la raíz, Python 3.11+ con SQLite FTS5. La ejecución original usó Python 3.12 y SQLite 3.53.1. No requiere DuckDB para comprobar las tablas publicadas. Elige un destino nuevo, porque el modo de reproducción copia las entradas archivadas y reemplaza salidas.

```sh
python -B ZitsPriorArt/contraste_ii.py --salida revision-ii
python -B -m unittest discover -s ZitsPriorArt -v
```

Comprueba 40 búsquedas completas con 400 candidatos brutos y 100 conservados, fecha, orden, número y métricas exactas y con solicitud vinculada. Las pruebas comparan también las tablas publicadas con las calculadas. Ningún acceso de red.

## Reconstrucción opcional del índice
En un espacio temporal con varios GB libres, descargar los once archivos públicos de [[ArchivosII.csv]] en una carpeta llamada corpus conservando los nombres relativos. Verificar los SHA-256. No subir la carpeta a Git. Usar Python 3.12 con DuckDB 1.4.4 en un entorno desechable y SQLite con FTS5. Los módulos de Python no descargan dependencias. Los archivos de origen y licencias están atribuidos en [[Segunda prueba de ZitsPriorArt]]. Si hubo una interrupción trabajar sobre una copia nueva.

```sh
python -B ZitsPriorArt/indice.py corpus
python -B ZitsPriorArt/buscar_ii.py corpus --salida reconstruccion-ii
python -B ZitsPriorArt/contraste_ii.py --corpus corpus --salida reconstruccion-ii
python -B ZitsPriorArt/diagnostico_ii.py corpus --salida reconstruccion-ii
```

El primer paso comprueba los MD5 del depositante, extrae las tres tablas y deja titulos.sqlite en corpus. El segundo genera OrdenII y TiemposII sin acceder a la clave. El tercero lee las soluciones y las cruza con los TSV, genera CoberturaII y las métricas. El último solo sirve para diagnóstico posterior. Comparar identificadores, puntuaciones y métricas, no esperar los mismos segundos. Una coincidencia de familia no confiere puntos. La clave numérica de SQLite codifica fecha de publicación por 100.000.000.000 más el número. Aplica exclusivamente a la selección US del protocolo. No usar estos scripts sobre otro esquema sin revisar límites, claves y formato. Los archivos de diagnóstico, clave y cobertura nunca deben alimentar consultas.
