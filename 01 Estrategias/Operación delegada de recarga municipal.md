---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
aliases: [Operación remota de puntos municipales de recarga, Concesión de recarga eléctrica, CPO municipal]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: El microlote permite delegación auxiliar pero retiene riesgos superiores al 10 % y carece de consumo pagado y liquidaciones demostradas
reabrir: Lote instalado con solvencia acreditable, doce meses de ventas, atención contratada, liquidación rápida y pérdida cubierta dentro de 125 o 200 €
---
# Operación delegada de recarga municipal
[[Mapa de estrategias]] · [[Método de selección]] · [[00 Inicio]] · [[Banco de hipótesis]]

## Hipótesis y acceso
H50 · Obtener en España el derecho a operar cargadores públicos instalados. El conductor paga por la energía. El concesionario fija el precio, cobra y abona suministro, potencia, plataforma, seguros, canon y asistencia. Automatizar la conciliación de sesiones, contador y factura, con avisos de averías y control del cupo gratuito. La adjudicación da acceso a un emplazamiento. La demanda de pago queda a riesgo del operador.

**Existe un lote pequeño que permite delegar.** [Estivella, expediente 906/2026, pliego único](https://contrataciondelestado.es/FileSystem/servlet/GetDocumentByIdServlet?DocumentIdParam=cX5SLGY9mazusr4%2Fjc996Cni3If6IeYYWPlcvUcgjpX5JmJGpuEMKPMReb%2FZwQvxpIT8EgUCBO6OWWngqKYcVwTBlAGLs9Umt3dqwF0GMmKB0nvVKRzfe4rpHcnlPhSZ&cifrado=QUC1GjXXSiLkydRHJBmbpw%3D%3D), cláusulas 3–9, 17–20 y 25–30. Dos ubicaciones de 44 kW cada una, cuatro conectores en total. Unidad indivisible, cinco años y posible prórroga expresa de otros cinco. [El Vínculo](https://el-vinculo.com/licitacion/concesion-demanial-de-uso-privativo-del-dominio-publico-viario-municipal-destina-5850400) y el extracto de [OpenDataLicit](https://opendatalicit.com/licitaciones/20715621-concesion-demanial-de-uso-privativo-del-dominio-publico-viario-municipal) recogen una única oferta y adjudicación el 10-12-2026 a Sapiens Energia Coop.V. Ambos proceden de PLACSP. Sin acta de inicio verificada. **Los 599 € anuales los paga la operadora al Ayuntamiento.** Los 11.980 € de referencia incluyen una posible ampliación y diez años de canon. No acreditan ventas.

- Se exige acreditar 20.000 € de volumen anual de negocios en el mejor ejercicio de los tres últimos disponibles. Se admite integrar medios de terceros mediante compromiso efectivo. Para empresas de menos de cinco años se pueden documentar medios técnicos en lugar de experiencia previa. Capacidad propia pendiente de acreditar.
- Sin garantía provisional. Definitiva de 270,16 € hasta liquidación, también mediante aval o seguro de caución. Publicación repercutible una vez hasta 200 €. El régimen de autoliquidación, cuando proceda, prorratea el primer canon y da 30 días naturales desde el acta. Los siguientes se ingresan antes del 31 de marzo salvo plazos imperativos.
- La cláusula 25 permite contratar mantenimiento, reparación, comunicaciones, cobros y atención. El operador conserva la responsabilidad, el suministro salvo autorización expresa y la obligación de seguro. La transmisión requiere autorización. El [RD 184/2022, art. 6.4.e](https://www.boe.es/eli/es/rd/2022/03/08/184/con) exige atención en tiempo real. El pliego pide disponibilidad 24/365 con excepciones, actuación inmediata ante riesgos y primera respuesta en 24 horas para el resto. Pago puntual sin contrato de larga duración.
- [Electromaps eManager](https://emanager.electromaps.com/eManager%20T%26Cs_ES_es.pdf#page=12), cláusulas 2.4 y 5.2, documenta autofacturación mensual y atención de lunes a viernes de 10 a 22. Quedan por cubrir noches, fines de semana y asistencia física. Sin plaza confirmada, coste completo, cuenta de liquidación validada ni fecha de transferencia. [Monta Advanced](https://monta.com/en/pricing/) anuncia desde 500 €/mes de plataforma para redes de 200 o más puntos. Ese precio no sirve para presupuestar cuatro conectores.

## Prueba y evidencia
[[FuentesRecarga.txt]] · [[CuentasArgentona.csv]] · [[CalculoRecarga.py]] · Corte 30-12-2026. Se buscaron por separado volúmenes pagados y contratos delegables. No se hallaron ambas pruebas para el mismo microlote.

**Uso real de un activo comparable.** La [memoria de Argentona, pp. 3–5 del PDF](https://argentona.cat/ARXIUS/ordenances/fiscals/2026/aprovacio_inicial_OOFF_i_PP_2026.pdf#page=3) recoge 5.762 recargas y 57.485,6 kWh acumulados del primer punto hasta 2025, unos 9,98 kWh por sesión incluyendo usos municipales. Otros dos puntos se habilitaron el 15-10-2025. En 2022 no se cobraba. El coste energético usa precios de referencia y se omiten horas del Ayuntamiento. Restando directamente las columnas anuales se obtiene lo siguiente.

| Año | Ingreso declarado | Coste con flota | Saldo con flota | Saldo aplicando solo costes atribuidos a clientes |
|---|---:|---:|---:|---:|
| 2022 | 0 € | 5.367,01 € | −5.367,01 € | −5.367,01 € |
| 2023 | 2.378,10 € | 5.513,18 € | −3.135,08 € | 956,79 € |
| 2024 | 3.723,18 € | 4.234,74 € | −511,56 € | 1.438,55 € |
| 2025 | 6.769,93 € | 5.912,22 € | 857,71 € | 2.509,73 € |

En 2025 equivalen a 71,48 o 209,14 €/mes al dividir por doce, sin demostrar regularidad. Los ingresos suman 12.871,21 €, frente a 14.496,39 € en el texto. El saldo conjunto recalculado es −8.155,94 €, frente a −9.105,76 € impresos. Conservar ambas lecturas y evitar proyectarlas. No se puede transferir el escenario sin flota a Estivella, que obliga a suministrar gratuitamente hasta 1.000 kWh al año al conjunto municipal.

**Red instalada a otra escala.** [Cáceres, PCAP de 22-05-2024](https://contrataciondelestado.es/wps/wcm/connect/PLACE_es/Site/area/docAccCmpnt?DocumentIdParam=47fdf599-0db7-41e2-9d11-38fb338c816c&cmpntname=GetDocumentsById&source=library&srv=cmpnt), lotes de 29 y 36 puntos públicos, el segundo con siete internos adicionales. Volumen anual de negocios mínimo de 195.850 y 320.192 €, respectivamente. Solo se delegan accesorios. El canon mínimo de 6 €/mes por punto público implica garantías del 5 % de cinco años equivalentes a 522 y 648 €. [Repsol recibió el lote 2](https://licitaciones.dip-caceres.es/licitacion/descargaAdjuntoPub?idAdjunto=297194#page=1) el 23-07-2024 por 12.960 € sin IVA, coincidente con ese canon total. El [estudio provincial](https://bop.dip-caceres.es/bop/services/FichAnexos/contenidoPdfAnexo?idAnexo=6948#page=4) proyecta 15.213,48 kWh/año por punto y 6.884,79 € de costes con impuestos. A 0,45 €/kWh el redondeo deja −38,72 € por año y punto antes de canon. Es una previsión pública, sin cuentas de Repsol.

## Resultados después de costes
| Banca | Volumen | Costes | Neto medio y mediana | Peor mes | Meses ≥800 € / meses a cero | Caja bloqueada y días |
|---|---|---|---|---|---|---|
| 1.250 € | ND | ND | ND | ND | ND | 270,16 € si garantía en efectivo hasta liquidación, plazo final ND |
| 2.000 € | ND | ND | ND | ND | ND | Igual |

**Sensibilidad para Estivella.** Hipótesis de 0,10 €/kWh de margen después de variables, 0,15 €/kWh de energía ya incluida en el coste variable de las ventas, gastos adicionales de 200 €/mes y uso íntegro del cupo gratuito. Los 200 € son un supuesto agregado de potencia, plataforma, personal externo, seguros y gestión. Faltan ofertas y coste empresarial individual. Redondear al alza el objetivo más 599/12 + 200 + 1.000 × 0,15/12, dividido por margen.

| Margen supuesto | kWh pagados/mes para 100 € | Para 800 € | Caja para 800 € si se anticipan 30 días |
|---|---:|---:|---:|
| 0,05 € | 7.249 | 21.249 | 4.269,01 € |
| 0,10 € | 3.625 | 10.625 | 2.675,41 € |
| 0,15 € | 2.417 | 7.083 | 2.144,11 € |

El caso central exige un 16,77 % de la energía nominal de 88 kW durante 30 días, sin contar usos gratuitos ni averías. Si solo existiera el canon, con el margen de 0,05 € de [[CribaCesiones.txt]] harían falta 16.999 kWh pagados al mes. El margen sigue siendo hipotético. En un ejercicio completo con canon y garantía en efectivo quedan 380,84 o 1.130,84 € antes de operar. El estrés añade un mes de gastos y energía antes de recibir abonos. No presupone anticipos reales ni incluye alta, publicación o desfase de IVA. A 0,10 € harían falta 1.625,41 € incluso para 100 € mensuales.

## Riesgo y trabajo
Ambos filtros quedan fuera. Sin ventas y con costes centrales, la pérdida media modelada es 262,42 €/mes o 787,25 €/trimestre. Una sola penalidad hipotética de 300 € por demora leve consumiría un 24 % o 15 % de banca. El pliego contempla hasta 750 € por incumplimiento leve y hasta 3.000 € por muy grave, daños aparte. La garantía inmovilizada no se trata como pérdida. Una avería común de plataforma puede afectar a ambos sitios y generar gastos de atención simultáneos. Sin cifras de peor día, semana, plazos de recuperación, horas iniciales o mantenimiento real. Sin flujo probado que reinvertir. Fiscalidad personal aparte.

## Decisión y criterio de reapertura
Descartar las modalidades contrastadas. La escasa competencia de un expediente es la mejor objeción, pero la responsabilidad y la caja persisten aun delegando. Confianza baja en la rentabilidad, sin puntuación. Buscar otro lote solo ante doce meses de kWh de pago, tarifa y abono conciliados, solvencia acreditable, cobertura física y de soporte presupuestada, riesgo residual y tesorería dentro del filtro. El informe de Estivella de la cláusula 28 vence antes del 31 de marzo siguiente a cada ejercicio. Si se publica, separar flota, indisponibilidad y sesiones. Presentarlo al consistorio no implica que sea público. Sin seguimiento programado.

**Alternativas cribadas.** [Miraflores](https://contrataciondelestado.es/wps/wcm/connect/PLACE_es/Site/area/docAccCmpnt?DocumentIdParam=2025-9fdef980-470c-4ebc-9637-ed6709bc4ea5&cmpntname=GetDocumentsById&source=library&srv=cmpnt#page=7) exige instalar cinco estaciones. En [Castelló](https://contrataciondelestado.es/wps/wcm/connect/PLACE_es/Site/area/docAccCmpnt?DocumentIdParam=539479cb-fc8d-431b-91bf-fd6d85ec39bb&cmpntname=GetDocumentsById&source=library&srv=cmpnt#page=4) el canon inicial de las áreas de autocaravanas es cero, pero solo el acceso al área existente cuesta 37.290 € sin IVA. [Burgohondo](https://burgohondo.es/wp-content/uploads/2021/05/Pliego-Bascula-Mayo-2021.pdf#page=1) exigía llaves y limpieza para su báscula pública. Queda como pista localizar básculas de autoservicio que sí permitan retener las tarifas con operación física delegada.

## Registro
- 30-12-2026 · H50. Contraste retrospectivo del microlote adjudicado, una red provincial y un balance municipal. Sin operación, gasto o cobro propio.
