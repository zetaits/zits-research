# Reparto diario y autores recientes
[[Recompensas de Modrinth]] · Corte 29-12-2026 · [[ConsultasMR.txt]]

## Qué reparte el operador
La [explicación del programa](https://modrinth.com/legal/cmp-info) de febrero de 2025 describe un fondo diario del 75 % del ingreso publicitario. Cada visita válida a la página y descarga desde la aplicación con sesión suma un punto, incluidas las descargas que acompañan paquetes. Se descartan interacciones no legítimas y un equipo puede dividir derechos. El [contrato](https://modrinth.com/legal/cmp) no garantiza mínimos. El cliente descarga gratis. No hay que comprar publicidad ni gestionar pedidos.

El [anuncio de retiros](https://modrinth.com/news/article/creator-withdrawals-overhaul/) del 27-10-2025 corregido el 04-11 incorpora España expresamente. Es más reciente que la lista abreviada del FAQ. Transferencia EUR estimada por la plataforma en 1,6 % y 1 € por giro incluyendo cambio. El anuncio indica formulario W-8 o W-9 según situación para desbloquear retiros por encima del umbral anual de 600 USD. Exigir comprobación del panel, titularidad, requisitos fiscales, límites y comisiones actuales. Sin cuenta verificada. La espera publicada es de 60 días tras fin de mes antes de solicitar, más tránsito.

## Serie completa
[API del periodo](https://api.modrinth.com/v3/payout/platform_revenue?start=2025-12-01T00:00:00Z&end=2026-11-30T23:59:59Z) y [código del operador](https://github.com/modrinth/code/blob/40db6f53103793ff08b8b725e09094a7091bba91/apps/labrinth/src/routes/v3/payouts.rs). La función platform_revenue suma asignaciones diarias en creator_revenue. La columna revenue es la parte de plataforma calculada aparte. No aplicar el 75 % de nuevo. [[03 Evidencia/Modrinth 2026-12-29/RepartoMR.json|RepartoMR.json]] contiene 365 fechas únicas UTC consecutivas y 1.678.425,15 USD asignados en conjunto. No consta qué parte llegó a bancos. El primer intento con start_date y end_date solo devolvió la ventana por defecto. Se contrastó el intervalo corregido dos veces con idéntico SHA-256.

Simulación de un creador que conserva la misma fracción diaria del fondo ya distribuido, sin socios. Cambio fijo supuesto 0,90 €/USD. Un giro por mensualidad devengada. Neto antes de otros costes = fondo × fracción × 0,90 × 0,984 − 1. [[MesesMR.csv]] y [[LimitesMR.csv]].

| Magnitud | Resultado |
|---|---:|
| Julio, menor fondo | 74.397,45 USD |
| Octubre, mayor fondo | 191.327,58 USD |
| Cuota mensual requerida para 100 € | 0,05961–0,15329 % |
| Cuota mensual requerida para 800 € | 0,47273–1,21573 % |
| Media / mediana a 0,65 % supuesto | 804,14 / 801,89 € |
| Peor / mejor mes simulado | 427,26 / 1.100,36 € |
| Meses desde 800 € / meses a cero devengados | 6 / 0 |
| Peor trimestre móvil de meses completos | 1.769,36 € |
| Mínimo diario / siete días móviles antes de comisiones | 8,21 / 80,61 € |

El 0,65 % se eligió para aproximar el objetivo medio. No es una cuota observada ni una previsión. Con 30 € mensuales adicionales la media baja a 774,14 €. A 0,10 % se habrían generado entre 64,89 y 168,44 € al mes. En julio, incluso dedicando íntegramente el reparto a perceptores con el mismo cambio y costes, cabrían como máximo 82 de 800 € o 652 de 100 €. Este límite condicional no informa de cuántos cobraron ni de la probabilidad individual.

## Calendario y exposición
[[DisponibilidadMR1250f0.csv]] y [[DisponibilidadMR2000f0.csv]] parten sin ingresos previos, con versiones f30 para 30 € de costes al mes. El primer mes simulado es diciembre de 2025. Hasta marzo no se liberaría nada. Si se retirasen 800 € desde diciembre, a fin de febrero faltarían 1.150 / 400 €. Los saldos negativos indican financiación faltante. No se suponen créditos. Dos mensualidades devengadas se liberarían en abril. A noviembre se habrían liberado 7.559,13 € tras las comisiones supuestas. El pico pendiente a cierre de mes sería de 2.550,30 € brutos. Diferir ingresos no equivale a perder el capital. Un impago total del saldo si ya se hubiese reconocido como patrimonio realizable rompería ambos filtros. No existe serie propia de pérdidas ni recuperación. No usar la banca para presentar retiradas de principal como beneficios.

## Quién consigue visibilidad
[Buscador público](https://docs.modrinth.com/api/operations/searchprojects/), [proyectos](https://docs.modrinth.com/api/operations/getprojects/) y [usuarios](https://docs.modrinth.com/api/operations/getuser/). Filtrar tipo mod, fecha de creación noviembre de 2026 UTC, 28 páginas. Captura a 29 de diciembre, por lo que las antigüedades son diferentes. 2.790 proyectos únicos de 2.204 identificadores de autor, todos aprobados. Se omiten rechazados, ocultos y retirados. No representa todos los intentos. Diez concentran el 51,95 % de 7.865.346 descargas. Mediana 192. En la segunda consulta 2.590 figuran monetizados, 199 desmonetizados y uno forzosamente excluido. El estado no demuestra que se haya retirado dinero.

[[CohorteMR.csv]] y [[ResumenMR.csv]]. De los monetizados, 2.410 sin organización visible, que aún pueden ser de equipos. Se consideró reciente una cuenta creada entre cero y treinta días antes del proyecto. Se excluyeron del contraste de edades tres registros con fechas invertidas en toda la muestra, dos de ellos monetizados sin organización. El autor mostrado actualmente puede haber cambiado.

- 28 proyectos recientes de 23 identificadores. Mediana de 325 descargas acumuladas y seis versiones por proyecto. [DecorationX Christmas](https://modrinth.com/project/7COzXwtc) aporta 34.742 de 54.042, un 64,29 %, con 40 versiones. Varias versiones pueden corresponder a compatibilidad y no a incidencias.
- Sin esa cuenta quedan 24 proyectos de 22 identificadores, mediana 279 y máximo 4.838. Tomando solo el primer proyecto observado por cuenta reciente, incluidos todos los autores, mediana 295 frente a 177 para cuentas anteriores. Diferencia descriptiva, sin inferencia causal. La fecha de alta no revela experiencia ni audiencia.
- La revisión independiente confirmó concentración y serie económica. El buscador no incluye puntos elegibles ni visitas. La consulta adicional de estado elimina proyectos no monetizados, pero sigue faltando el denominador diario de puntos. Multiplicar descargas por una tarifa fija sería injustificado.

## Reproducción
Desde la carpeta del corte ejecutar python CalculoMR.py sin conexión. [[CalculoMR.py]] valida cobertura y cruces. En una carpeta nueva las lecturas públicas se pueden reproducir con python CapturarMR.py Nuevo, python EstadoProyectosMR.py Nuevo y python AntiguedadMR.py Nuevo. [[CapturarMR.py]], [[EstadoProyectosMR.py]] y [[AntiguedadMR.py]] guardan consultas y hechos públicos. Para recalcular otro corte usar una copia separada del cálculo y ajustar las rutas Noviembre y RepartoMR.json. No mezclar fechas. No se recogen credenciales ni datos de pago. Fuentes locales ReglasMR.txt, PuntosMR.txt y RetiroMR.txt. La descarga de ayuda sobre autoría devolvió bloqueo, documentado sin reintento. Los procesos locales terminaron.
