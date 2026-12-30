# PowerShell 7. Solo lectura de fichas públicas. Cada ejecución conserva una muestra separada.
$ErrorActionPreference='Stop'
$target = Join-Path $PSScriptRoot ('Jira-' + (Get-Date -Format yyyyMMddHHmmss) + '.csv')
Get-Content -LiteralPath (Join-Path $PSScriptRoot 'ListaJira.txt') | ForEach-Object {
  if ($_ -notmatch '^https://marketplace\.atlassian\.com/apps/[0-9]+/[a-z0-9-]+$') {throw 'URL inesperada'}
  $row = [ordered]@{url=$_;utc=[DateTime]::UtcNow.ToString('o');instalaciones='';modalidad='';error=''}
  try {
    $r=Invoke-WebRequest -Uri $_ -TimeoutSec 20
    $s=[Net.WebUtility]::HtmlDecode((($r.Content -replace '(?si)<(script|style).*?</\1>',' ') -replace '<[^>]*>',' ')) -replace '\s+',' '
    $row.instalaciones=[regex]::Match($s,'(?i)INSTALLS\s*([0-9,]+)\s+SUPPORT').Groups[1].Value.Replace(',','')
    $row.modalidad=[regex]::Match($s,'(?i)(Free app|Try it free|Buy it now|Get it now)\s+More actions').Groups[1].Value
    if (!$row.instalaciones -or !$row.modalidad) {$row.error='Revisar ficha'}
  } catch { $row.error=$_.Exception.Message }
  [PSCustomObject]$row
  Start-Sleep -Milliseconds 850
} | Export-Csv -Encoding utf8 -Delimiter ';' -LiteralPath $target
Get-Content -LiteralPath $target
