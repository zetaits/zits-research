# Catálogo de evidencia
[[00 Inicio]] · [[Liquity - Auditoria del operador]]

## Capacidad disponible · 30-12-2026
[[Capacidad disponible y mercados especializados]] · Cortes cerrados. En las siguientes carpetas de fecha 2026-12-30 ejecutar con Python 3.10+ cada script de cálculo sin argumentos para reproducir los CSV de salida con los datos locales. No se necesitan credenciales ni red.

- Bloques · [[Recompra de bloques por peso]]. [[ConsultasPorPeso.txt]], [[LotesPorPeso.csv]], [[MedirBloques.py]] y [[MargenPorPeso.csv]].
- Retornos · [[Intermediación de cargas de retorno]]. [[FuentesRetornos.txt]], [[CorteRetornos.csv]], [[MedirRetornos.py]], [[CuposRetornos.csv]] y [[UmbralesRetornos.csv]].
- Cómputo · [[Cómputo científico remunerado]]. [[ConsultasCómputo.txt]], [[Magnitud3060.csv]], [[PreciosGRC.csv]], [[OfertaClore20261230180746.csv]] y [[OfertaClore20261230180816.csv]]. [[CalcularGRC.py]] genera [[RendimientosGRC.csv]], [[DilucionGRC.csv]] y [[ArranqueGRC.csv]]. [[LeerClore.ps1]] es la captura de red opcional y no interviene en la reproducción.
- Préstamos · [[Préstamo remunerado de acciones escasas]]. [[FuentesPrestamo.txt]], [[VentanasCTB.csv]], [[ContrastePrestamo.py]] y [[SensibilidadPrestamo.csv]].
- Calendario · [[Rotación entre repartos de regalías]]. [[FuentesCalendario.txt]], [[DistribucionesMes.csv]], [[ContrasteCalendario.py]] y [[EscenariosCalendario.csv]]. [[CribaCapacidad.txt]] conserva también el control de Q26, H57, H58 y las nuevas hipótesis.

## Revisión de viabilidad · 30-12-2026
[[Cierre de ZitsPriorArt y pesaje municipal]] · [[Viabilidad técnica y económica de ZitsPriorArt]]. En `Viabilidad 2026-12-30`, [[ConsultasViabilidad.txt]] explica las fuentes, licencia, ubicación y reproducción de los doce archivos de [[OrigenListas.csv]]. [[RecontarListas.py]] con DuckDB recalcula [[AciertosExternos.csv]] y [[ComparacionPareada.csv]] a partir de listas externas. [[ContrastarIngresos.py]] sin dependencias externas procesa [[PremiosPublicados.csv]] y [[MesesPremios.csv]] para generar [[UmbralesPatroll.csv]]. [[CribaBasculas.txt]] registra el contraste de [[Gestión remota de básculas públicas]].

## Cobro por resultados y demanda cautiva · 30-12-2026
[[Cobro por resultados y demanda cautiva]] · Comprobaciones cerradas. Para reproducir los cálculos sin red, ejecutar cada comando desde la carpeta indicada con Python 3.10 o posterior. Los datos de entrada corresponden a los cortes archivados.

- En `Asignaciones y estaciones 2026-12-30`, ejecutar `python ComprobarAsignaciones.py`. [[Asignaciones y cobros de algoritmos]] y [[Estaciones GNSS con alojamiento delegado]] comparten [[ConsultasAsignaciones.txt]] y [[ComprobarAsignaciones.py]]. Ver [[PosicionesQ23.csv]], [[SeleccionQ23.csv]], [[ExigenciaQ25.csv]], [[EjemploMarcaQ25.csv]], [[CajaAmpliadaQ25.csv]], [[RondasSilver.csv]], [[AnunciosComisiones.csv]], [[UmbralesSilver.csv]], [[PrecioEstacion.csv]] y [[TechoEstaciones.csv]]. Las series de caja de Q25 son hipotéticas.
- En `Revisiones 2026-12-30`, ejecutar `python CalculoRevisiones.py`. [[Revisión estadística en ERROR]] · [[CalculoRevisiones.py]], [[ConsultasRevisiones.txt]], [[MuestraRevisiones.csv]], [[HorasRevisiones.csv]] y [[EscenariosRevisiones.csv]].
- En `Recarga 2026-12-30`, ejecutar `python CalculoRecarga.py` para ver resultados en consola. [[Operación delegada de recarga municipal]] · [[CalculoRecarga.py]], [[CuentasArgentona.csv]] y [[FuentesRecarga.txt]].
- En `Contrapartida 2026-12-30`, ejecutar `python ContrasteVacios.py`. [[Cartuchos vacíos para remanufactura]] · [[ContrasteVacios.py]], [[ConsultasVacios.txt]], [[CribaContrapartida.txt]], [[LotesVacios.csv]], [[TarifaVacios.csv]] y [[MargenesVacios.csv]].

## Segunda fase y cesiones · 30-12-2026
[[Búsqueda en millones de títulos y decisiones de inversión]] · Pruebas puntuales y cerradas.

- [[Segunda prueba de ZitsPriorArt]] · [[ProtocoloII]], [[CohorteII.csv]], [[CitasII.csv]], [[DescriptoresII.csv]], [[ArchivosII.csv]], [[OrdenII.csv]] y [[TiemposII.csv]]. Cotejo posterior en [[ClaveII.csv]], [[FuentesClaveII.txt]], [[CoberturaII.csv]], [[EvaluacionII.csv]], [[MetricasII.csv]] y [[DiagnosticoII.csv]]. Resultados archivados tras retirar el prototipo.
- [[Criba de productos AWS]] · [[CribarDatosAWS.py]], [[EscaparateDaaS.csv]], [[DoceVariantesAWS.csv]], [[CohorteDBT.csv]], [[TransicionesDBT.csv]] y [[ConsultasCribaAWS.txt]]. Sin argumentos se analizan los cinco cortes archivados. No sobrescribir con --obtener.
- [[Utilidades especializadas en Apify]] · [[SelecEspecialidades-20261230160057.json]] conserva el fallo inicial. [[SelecEspecialidades-20261230160114.json]], [[CorteEspecialidades-20261230160159.json]], [[EscalaEspecialidades.py]], [[VolumenEspecialidades.csv]], [[ConsultasEspecialidades.txt]]. Captura pública opcional en [[MuestreoEspecialidades.ps1]] y [[DetalleEspecialidades.ps1]].
- [[Cesión de ahorros antes del CAE]] y [[Vales de europalets]] · [[OfertasCAE.csv]], [[PreciosEPAL.csv]], [[ContrasteCesiones.py]], [[ResultadosCesiones.csv]], [[ConsultasCesiones.txt]] y [[CribaCesiones.txt]]. Ejecutar los tres cálculos económicos con Python sin argumentos desde su carpeta.

## ZitsPriorArt y productos con demanda · 30-12-2026
[[ZitsPriorArt y productos con demanda]] · Cortes cerrados. Python 3.10+ sin red por defecto. Los cálculos de cada carpeta se ejecutan sin argumentos, salvo las instrucciones del prototipo.

- [[Antecedentes de patentes en PATROLL]] · Primera prueba del prototipo retirado. En Evidencia, carpeta ZitsPriorArt 2026-12-30. [[ProtocoloPrevio]], [[ObjetivosZPA.csv]], [[CandidatosZPA.csv]], [[TiemposZPA.csv]], [[OrdenZPA.csv]] y [[FiltrosZPA.csv]] preceden al cotejo. Después [[RespuestasZPA.csv]], [[MetadatosPremiosZPA.csv]], [[RevisionFechasZPA.csv]], [[ConsultasZPA.txt]], [[EvaluacionZPA.csv]] y [[MetricasZPA.csv]]. Límites en [[Validación retrospectiva de ZitsPriorArt]].
- [[Productos para AWS DaaS]] · [[ComprobarProductosAWS.py]], [[ConsultasProductosAWS.txt]], [[ComprasDatosUK.csv]], [[VencimientosFTS.csv]], [[ComprobacionCierresFTS.csv]], [[BateriasREPD.csv]] y [[UmbralesProductosAWS.csv]]. No usar --obtener sobre la captura archivada.
- [[Productos para Apify]] · [[PruebaProductosApify.py]], [[VersionesAppleApify.csv]], [[CajaProductosApify.csv]], [[UmbralesProductosApify.csv]] y [[ConsultasProductosApify.txt]]. Capturas públicas en [[BusquedasApify-20261230151808.json]], [[CorteProductosApify-20261230151700.json]], [[ContramuestraApify-20261230151838.json]] y [[FechaContableApify-20261230151953.json]]. Lectura opcional de red en [[CapturaProductosApify.ps1]] y [[ControlSeleccionApify.ps1]].
- [[Recortes de cartón sin posesión]] y [[Aparcamiento por franjas]] · [[UmbralesSalidas.py]], [[CondicionesSalidas.csv]], [[PreciosRecuperacion.csv]], [[ContrastesSalidas.csv]], [[ConsultasSalidas.txt]] y [[CribaDerechos.txt]]. Ocho pistas adicionales, dos promovidas al banco.

## Premios y capital inmovilizado · 30-12-2026
[[Premios y capital inmovilizado]] · Python 3.10+ desde cada carpeta, sin red salvo la captura opcional. Evidencia por canal sin sumar ingresos.

- `Disponibilidad 2026-12-30` · [[ConsultasDisponibilidad.txt]] · [[CribaExterior.txt]] · [[Caja de contratos pequeños]]. Ejecutar `python ContrasteDisponibilidad.py` con [[MuestraPSCP.csv]] y [[RondasMB.csv]] para generar [[VolumenLotes.csv]] y [[CajaLotes.csv]] y mostrar sensibilidades. [[ContrasteDisponibilidad.py]] · Opcional con red, `python CapturaLotes.py otro.csv` crea una copia independiente. [[CapturaLotes.py]] no sobrescribe la muestra. Si cambian las filas, comprobar cobertura antes de repetir.
- Misma carpeta · [[Concentración de premios PATROLL]] · [[PaginasPremios.csv]] y [[PremiosPublicados.csv]]. Ejecutar `python MedirPremios.py` para regenerar [[MesesPremios.csv]] y [[CajaPremios.csv]] con [[MedirPremios.py]]. [[Contraste de premios por investigador]] pendiente.
- `2026-12-30 Framer` · [[ConsultasFramer.txt]] · [[SeriesFramer.csv]] · [[OfertasBodas.csv]]. Ejecutar `python ContrasteFramer.py` para generar [[CajaFramer.csv]] mediante [[ContrasteFramer.py]].
- `2026-12-30 Afternic` · [[ConsultasAfternic.txt]] · [[OperadoresAfternic.csv]]. Ejecutar `python PruebaAfternic.py` para obtener [[CajaAfternic.csv]] mediante [[PruebaAfternic.py]].
- `2026-12-30 Controles` · [[Revisión anticipada de licencias]] · [[ConsultasControles.txt]] · [[TarifasPublicasDaaS.csv]] · [[TestimoniosPlantillas.csv]]. Ejecutar `python ContrastarCostes.py` para obtener [[SensibilidadLicencias.csv]] con [[ContrastarCostes.py]].

## Regalías y frecuencia de cobro · 30-12-2026
[[Regalías y frecuencia de cobro]] · [[Del uso al cobro]] · Desde `Regalías 2026-12-30` ejecutar `python MedirRegalías.py` sin red. [[MedirRegalías.py]] comprueba las cuatro muestras y genera [[EscalaRegalías.csv]] y [[CajaPlantillas.csv]].

- [[ConsultasPond.txt]] · [[DuracionesPond.csv]] · [[ConsultasCanva.txt]] · [[SeriesCanva.csv]] · [[Validación de regalías de documentos]].
- [[ConsultasPatrones.txt]] · [[DistribucionPatrones.csv]] · [[ConsultasEditoriales.txt]] · [[FirmasDomingo.csv]].

## Distribución y cobros recurrentes · 30-12-2026
[[Distribución y cobros recurrentes]] · [[Contraste de distribución]] · Desde `Distribución 2026-12-30` ejecutar `python MedirDistribución.py` sin red. [[MedirDistribución.py]] verifica los precios y genera [[UmbralesDistribución.csv]] y [[ProyectosThanks.csv]].

- [[ConsultasAvenza.txt]] · [[ConsultasAMI.txt]] · [[PreciosAMI.csv]] · [[ConsultasUnity.txt]] · [[FuentesDistribución.txt]].
- [[LibroThanks.csv]] · [[ConsultaThanks.ps1]] permite repetir el corte con red en PowerShell 7.6. Escribe una captura aparte sin sustituir el original. Si cambia el número de filas, revisar la ventana y la paginación antes de recalcular.

## Canales con demanda propia · 30-12-2026
[[Canales con demanda propia]] · Desde `Canales 2026-12-30` ejecutar `python ContrasteCanales.py` sin red. [[ContrasteCanales.py]] genera [[EscalaCanales.csv]] y [[CajaDatos.csv]] con hipótesis separadas por canal. [[CriteriosCanales.txt]] guarda consultas adicionales, fuentes y limitaciones.

- [[Instalaciones y ventas en Jira]] · [[ConsultasForge.txt]] · [[ListaJira.txt]] · [[Jira-20261230141440.csv]]. [[CapturaJira.ps1]] es opcional, con red y PowerShell 7, crea otro corte sin sobrescribir el original.
- [[Cobros y continuidad en AWS]] · [[ConsultasDatos.txt]] · [[PreciosDatos.csv]] · [[Control de licencias DaaS]].
- [[Juegos web con reparto publicitario]] · [[ConsultasPortales.txt]] · [[CortesJuegos.csv]].
- [[Modelos exclusivos en MakerWorld]] · [[Canjes3D.csv]] · [[Simulacros de certificación en Udemy]] · [[CriteriosCanales.txt]].

## Decisión de cartera · 30-12-2026
[[Explorar o profundizar]] · Carpeta `Decision 2026-12-30`. Desde ella ejecutar `python PruebasDecision.py` y `python FiltroAndroid.py` sin red. Las capturas PowerShell son opcionales, de lectura pública y guardan nuevos cortes, sin programación.

- [[Lotes pequeños y salida en FBA]] · [[CondicionesH01.csv]] · [[ConsultasH01.txt]] · [[PixelMuestra.csv]] · [[CapturaAft.ps1]] · [[Aft-20261230135439.csv]] · [[OfertasH01.csv]] · [[UmbralesLote.csv]].
- [[Compra de aplicaciones Android]] · [[ConsultasAndroid.txt]] · [[OfertasAndroid.csv]] · [[FiltroAndroid.py]].
- [[Recompra de objetivos fotográficos]] · [[ConsultasOptica.txt]] · [[PruebasDecision.py]].
- [[Uso y facturación de utilidades]] · [[ConsultasUtilidades.txt]] · [[CapturaActores.ps1]] · [[MuestraActores.json]] · [[VolumenActores.csv]].

## Liquity
- [[Pagos27.csv]] · Una fila por ejecución del operador, 2025 y 2026.
- [[Meses.csv]] · Actividad, flujo después del gas y devoluciones posibles de 2026.
- [[Rivales52.csv]] · Todos los eventos V2 observados en 2026 y desfases de precio.
- [[Extractos.zip]] · Recibos, acciones, trazas seleccionadas, datos de oráculo y rivales.
- [[verificar.py]] · Comprobación local con Python 3, sin acceso a red. Desde la carpeta Liquity, ejecutar `python verificar.py`.

## Estudios previos
- [[Arbitrajes-digitales-2026.zip]] · Investigación inicial de liquidaciones, garantías, estabilización de moneda, metales y premios. En Liquity, dar prioridad a la auditoría posterior.
- [[Estudio-arbitraje.zip]] · Kraken, Bitstamp y financiación de futuros.
- [[resumen.csv]] · Saldos de ZitsRecompras. [[calendario-5.csv]] · detalle a cinco sesiones. [[Informe.md.txt]] · límites de la simulación.
- [[investigacion-reth-rocket-pool.md.txt]] · Investigación del canje simple.

Las copias de informes externos se guardan como texto para conservar el original sin mezclar sus enlaces relativos con los del vault. Para abrir tipos que Obsidian no muestra, usar el explorador de archivos. Importar CSV en UTF-8 con separador punto y coma.

## Nueva repetición histórica
[[Método y comprobaciones]] · [[Oportunidades.csv]] · [[Latencia.csv]] · [[Estados.zip]] · [[Simulador.html]]

## ZitsKeepers combinado
- [[ZitsKeepers - Cartera de protocolos]] · [[Método de la cartera]] · [[RegistrosEthereum.zip]].
- [[Deudas.csv]] · [[SubastasSky.csv]] · [[Cosechas.csv]] · [[MuestraPagos.csv]] · [[ConvexPrueba.csv]].
- [[Candidatas.csv]] · [[recalcular.py]] · [[CalendarioCombinado.csv]] · [[ResultadosCombinados.csv]] · [[Turnos.csv]].

## Recursos domésticos · 29 de diciembre de 2026
[[Fuentes y cálculo de recursos]] · [[EscenariosStorj.csv]] · [[EscenariosPawns.csv]] · [[Recursos.py]] · [[Disco y tráfico residencial]]

## Canales y operaciones corporativas · 29 de diciembre de 2026
- [[Lote de papelería y recompra]] · [[CribaBic.csv]] · [[VueltaBic.csv]] · [[LotesBic.py]] · [[FuentesCanales.zip]]
- [[Prueba de escala KDP]] · [[EscenariosKDP.csv]] · [[KDPfuentes.zip]]
- [[Fracciones en Nasdaq]] · [[CasosFracciones.csv]] · [[UmbralFracciones.csv]]
- [[Derechos españoles y lotes]] · [[EscenariosEZE.csv]]

## Licencias, concursos y custodia · 29 de diciembre de 2026
- [[Demanda de herramientas 3D]] · [[PanelModelos.csv]] · [[EscalaModelos.csv]] · [[Seguimiento de generadores]]
- [[Subasta y reventa del mismo certificado]] · [[LotesCustodia.csv]] · [[CruceCustodia.py]] · [[CajaCustodia.csv]]
- [[Prueba de concursos]] · [[SerieAHC.csv]] · [[CierresConcursos.csv]]
- [[Demanda y regalías de vectores]] · [[StockLecturas.zip]] · [[EscalaStock.csv]]
- [[Límites de IBKR Irlanda]] · [[PruebaMargenIBKR.csv]] · [[BusquedaCustodia.txt]] · [[ConsultasSalida.txt]]

## Repartos y licencias · 29 de diciembre de 2026
- [[Reparto diario y autores recientes]] · [[03 Evidencia/Modrinth 2026-12-29/RepartoMR.json|Reparto del periodo]] · [[CalculoMR.py]] · [[MesesMR.csv]] · [[LimitesMR.csv]] · [[CohorteMR.csv]] · [[ResumenMR.csv]]
- [[Demanda de tipografías]] · [[TiposObservados.json]] · [[EscalaTipografica.csv]]
- [[Ventas y soporte en IntelliJ]] · [[UmbralesIntelliJ.csv]]
- [[Autores y atribución]] · [[DatosAutores.csv]] · [[SensibilidadAutores.csv]]

## 29-12-2026 · [[Selección y salidas verificables]]
- [[Ofertas industriales bajo inspección]] · [[CompraPLC.csv]] · [[RiesgoPLC.py]] · [[RiesgoPLC.csv]]
- [[Premios de mantenimiento]] · [[PremiosUI.csv]] · [[ContrasteUI.csv]] · [[BalanceUI.py]]
- [[Ventas registradas de bloques]] · [[Guia21058.json]] · [[Prueba21058.py]] · [[Salida21058.csv]]
- [[Encargos de interfaz en Expensify]] · [[ControlEncargos.txt]] · [[ComentariosUI.json]] · [[EventosEncargos.py]] · [[ResumenEncargos.py]] · [[EtiquetasEncargos.csv]] · [[EconomiaEncargos.csv]] · [[SeguimientoEncargos.json]]
- [[Pujas frente a ventas]] · [[MedianasWH.py]] · [[ComparacionesWH.csv]] · [[VentasWH.csv]] · [[ConsultasRemates.txt]] · [[ContrastesAdicionales.txt]]

## 29-12-2026 · [[Amazon FBA y ventaja competitiva]]
- [[Caja y ventaja en Amazon FBA]] · [[ModeloBancaFBA.py]] · [[EscenariosFBA.csv]] · [[CrucesFBA.csv]] · [[ExtractosFBA.txt]]
