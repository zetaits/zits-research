# Premios de mantenimiento
[[Recompensas de software abierto]] · 29-12-2026 · [[BusquedasUI.txt]] y [[ConsultasMantenimiento.tsv]]

## Universo y señales
La búsqueda pública de GitHub dio cero incidencias de la organización tscircuit creadas entre diciembre de 2025 y noviembre de 2026 que conservasen la etiqueta exacta 💰 Rewarded. Se eligió esta organización por su historial visible de mejoras de interfaces. Son doce meses sin altas identificadas bajo ese filtro. Ignoramos etiquetas retiradas, repositorios privados, propinas, otras vías y fechas de cobro. No se afirma que la organización dejara de pagar.

El control histórico en tscircuit/3d-viewer sin filtro temporal devolvió 27 incidencias con esa misma etiqueta, creadas del 25-10-2024 al 22-10-2025. [[EtiquetasMRG1.csv]] guarda URL, alta y cierre UTC, título y etiquetas. [[PremiosUI.csv]] conserva estado HTTP, enlaces únicos de reclamación y mensaje de adjudicación. Las 27 suman 1.001 USD adjudicados a 11 alias. Tres concentran 804 USD, el 80,3 %. Mediana de 20 USD por adjudicación. La mediana de 54,1 horas entre apertura y cierre incluye esperas. No mide dedicación, pago ni retorno. La selección por adjudicación omite abandonos y trabajo perdido.

## Contraste con la plataforma
Se cotejaron todas las reclamaciones enlazadas en las cuatro incidencias creadas en octubre de 2025, el último mes con altas de la muestra. [[ContrasteUI.csv]] conserva las siete respuestas resumidas del registro de Algora. Las fechas son de presentación y actualización. No indican cuándo se recibió dinero.

| Incidencia | Adjudicación GitHub | Total pagado registrado por Algora |
|---|---|---|
| [535, menú contextual](https://github.com/tscircuit/3d-viewer/issues/535) | 60 USD | [60 USD](https://algora.io/claims/wExYYeu3ead9ZgFd), dos alternativas pendientes con cero |
| [523, capas visibles](https://github.com/tscircuit/3d-viewer/issues/523) | 75 USD | [75 USD](https://algora.io/claims/tccZBhDiZvKnbSTp) al mismo alias que 535, otra pendiente con cero |
| [512, recorte](https://github.com/tscircuit/3d-viewer/issues/512) | 75 USD | [Pendiente, cero](https://algora.io/claims/2RvEEKqnnsX3QLs3) pese al anuncio. Podría existir otra liquidación o desactualización. |
| [507, iluminación](https://github.com/tscircuit/3d-viewer/issues/507) | 40 USD | [40 USD](https://algora.io/claims/z4ccFSa7ath4Er4A) |

Resultado de terceros de 175 USD registrados pagados frente a 250 USD adjudicados. No deducir una tasa de impago ni de éxito. La propia [incidencia sobre retrasos](https://github.com/algora-io/algora/issues/262) es un testimonio sin conciliación. Ninguna transferencia bancaria comprobada.

## Acceso y límites
En 535 se pedía comentar el plan, enviar una propuesta de código con reclamación y aportar vídeo para interfaz. No se reservaba el trabajo por llegar antes. El bot anunciaba el 100 % a los 2–5 días tras premio. A la fecha de consulta [el tablón](https://algora.io/bounties) y [las condiciones de países](https://algora.io/docs/payments) respondieron 404. La [portada](https://algora.io/) anuncia selección de personal. Los [términos de 2021](https://algora.io/terms) no acreditan nueva alta ni liquidación desde España. El archivo de reclamaciones aún funciona, por lo que un cierre total no está confirmado. [Opire](https://docs.opire.dev/es/rewards/pricing) encarga el pago directamente a las partes y aconseja acordarlo antes. Falta liquidación mecánica y exige coordinación caso por caso.

## Reproducción
Desde esta carpeta ejecutar python BalanceUI.py sin red. [[BalanceUI.py]] y [[ResumenUI.txt]]. Para nuevo corte copiar [[CapturaPremios.py]] y [[ContrasteUI.py]] a carpeta vacía y ejecutar en ese orden con Python 3.12, requests y beautifulsoup4. Primera salida EtiquetasMRG0.csv vacía según consulta. La captura terminó. No se enviaron propuestas.
