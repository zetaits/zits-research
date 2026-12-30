# Consulta opcional de 15 fichas de producto públicas. Escribe una captura nueva.
$ErrorActionPreference = 'Stop'
$target = Join-Path $PSScriptRoot ('Aft-' + (Get-Date -Format yyyyMMddHHmmss) + '.csv')
Import-Csv -LiteralPath (Join-Path $PSScriptRoot 'PixelMuestra.csv') -Delimiter ';' | Where-Object {([decimal]$_.peso_kg.Replace(',','.') -le 0.2) -and ([int]$_.stock -ge 10)} | ForEach-Object {
  $url = 'https://www.aftgrupo.com/productos/ref-' + $_.referencia
  $row = [ordered]@{ref=$_.referencia;url=$url;fecha=[DateTime]::UtcNow.ToString('o');error=''}
  try {
    $html = (Invoke-WebRequest -Uri $url -TimeoutSec 14).Content
    $plain = [Net.WebUtility]::HtmlDecode(($html -replace '<[^>]*>',' ')) -replace '\s+',' '
    foreach ($key in 'EAN','Peso','Alto','Ancho','Largo') {
      $row[$key] = [regex]::Match($plain,"(?i)\b$key\s*:\s*([0-9.,]+(?:\s*(?:gr|kg|cm|mm))?)").Groups[1].Value
    }
    if (!$row.EAN) { $row.error='Sin EAN legible' }
  } catch { $row.error=$_.Exception.Message }
  [PSCustomObject]$row
  Start-Sleep -Milliseconds 900
} | Export-Csv -LiteralPath $target -Delimiter ';' -Encoding utf8
Get-Content -LiteralPath $target
