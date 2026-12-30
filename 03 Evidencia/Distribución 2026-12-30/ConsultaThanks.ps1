# Desde esta carpeta, PowerShell 7.6. Solo lectura pública, sin autenticación.
$ErrorActionPreference='Stop'
$query='query {account(slug:"thanks-dev"){transactions(type:DEBIT,limit:100,offset:0,dateFrom:"2025-12-01T00:00:00Z",dateTo:"2026-11-30T23:59:59Z"){totalCount nodes{legacyId createdAt kind amount{valueInCents currency} oppositeAccount{slug}}}}}'
$result=Invoke-RestMethod -Uri 'https://api.opencollective.com/graphql/v2' -Method Post -Body (@{query=$query}|ConvertTo-Json) -ContentType 'application/json' -TimeoutSec 20

if ($result.errors) {throw ($result.errors.message -join ' ')}
$transactions=$result.data.account.transactions
if (!$transactions.totalCount -or $transactions.nodes.Count -ne $transactions.totalCount) {throw 'Faltan páginas, revisar antes de usar'}
$rows=foreach($node in $transactions.nodes){
 [pscustomobject]@{id=$node.legacyId;utc=([datetimeoffset]$node.createdAt).UtcDateTime.ToString("yyyy-MM-ddTHH:mm:ssZ");tipo=$node.kind;centimos=$node.amount.valueInCents;divisa=$node.amount.currency;destino=$node.oppositeAccount.slug}
}
$rows | ConvertTo-Csv | Out-File -Encoding utf8 -NoClobber -FilePath (Join-Path $PSScriptRoot "NuevaConsultaThanks.csv")
