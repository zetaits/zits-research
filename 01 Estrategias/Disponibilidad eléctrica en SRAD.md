---
estado: Descartado para el objetivo
revision: 2026-12-30
tags: [estrategia]
aliases: [Respuesta activa de la demanda, SRAD, Flexibilidad eléctrica agregada]
confianza: baja
filtro_1250: fuera
filtro_2000: fuera
motivo: Subasta ya adjudicada y sin carga elegible ni reparto monetario acreditados para el escenario actual
reabrir: Capacidad ya disponible con agregación, reparto en efectivo y penalizaciones medidas dentro del límite
---
# Disponibilidad eléctrica en SRAD
[[Mapa de estrategias]] · [[Método de selección]] · [[Premios y capital inmovilizado]]

## Hipótesis y acceso
H41 · Red Eléctrica remunera a proveedores por poder reducir demanda peninsular. [Subasta para enero–junio de 2027](https://www.ree.es/es/nota-de-prensa/2026/11/subasta-srad-asigna-2068-mw-potencia-primer-semestre-2027) ya cerrada. Se asignaron 2.068 de 2.405 MW a 53 €/MW por hora de disponibilidad. Mínimo de oferta de 1 MW individual o agregado. La mayoría acudió mediante comercializadora. El [P.O. 7.5](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-22853) contempla conjuntos de pequeñas instalaciones que sumen al menos 0,1 MW como unidad física, distintos de la oferta mínima. Ver también [modificación de mayo](https://boe.es/buscar/doc.php?id=BOE-A-2026-10602).

## Prueba y resultados
[Especificaciones del operador](https://api.esios.ree.es/documents/4443/download?locale=en) · 2.586 periodos horarios en seis meses. Atribuir íntegramente el precio mayorista a cada kW realmente disponible daría 53 × 2.586 / 6.000 = 22,843 €/kW al mes en media semestral. Solo disponibilidad, sin energía de activación ni costes de desplazar producción. [[ConsultasDisponibilidad.txt]].

| Banca | kW medios contratados para 100 / 800 € brutos | Escenario de 3 kW | Neto, peor mes, meses a cero o ≥800 € | Giro |
|---|---|---|---|---|
| 1.250 € | 4,38 / 35,03 | 68,53 €/mes | ND | ND |
| 2.000 € | 4,38 / 35,03 | 68,53 €/mes | ND | ND |

## Riesgo y trabajo
No hay instalación, curva reducible ni contrato de reparto acreditados. No confundir potencia contratada con consumo real interrumpible. Aviso de 12,5 minutos, hasta dos horas por activación. La automatización de respuesta y telemedida no crea consumo elegible. El operador estimó unas 25 órdenes sin compromiso. Costes, disponibilidad, fallos simultáneos, penalizaciones, plazo y horas de guardia ND. Una única pérdida de 201 € rebasaría ambos umbrales, sin estimar probabilidad. El programa doméstico de [Octopus](https://octopusenergy.es/blog/las-saving-sessions-estan-de-vuelta-) ofrece puntos canjeables en factura o tienda. No computar como dinero retirable.

## Decisión y registro
- 30-12-2026 · Descartar en el escenario sin activos previos. No contratar equipos ni captar titulares. Reabrir con agregador que ya aporte la carga y permita gestión totalmente remota con pagos y penalizaciones observables.
