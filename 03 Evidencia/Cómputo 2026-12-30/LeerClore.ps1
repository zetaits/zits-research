# Captura opcional de lectura pública. PowerShell 7. No sobreescribe el corte original.
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$start = [DateTime]::UtcNow
$all = (Invoke-RestMethod -Uri 'https://clore.ai/webapi/marketplace/servers' -TimeoutSec 30).all_servers
$rows = foreach ($s in $all) {
    if ($s.specs.gpu -notmatch '^(\d+)x NVIDIA GeForce RTX 3060$') { continue }
    [pscustomobject]@{
        utc = $start.ToString('o')
        universo = $all.Count
        servidor = $s.id
        tarjetas = [int]$Matches[1]
        ocupado = [bool]$s.rented
        mrl = $s.mrl
        usd_dia_servidor = ([decimal]$s.price.usd.on_demand_usd).ToString([cultureinfo]::InvariantCulture)
        monedas = ($s.allowed_coins -join '+')
    }
}
$name = 'OfertaClore' + $start.ToString('yyyyMMddHHmmss') + '.csv'
$rows | Export-Csv -LiteralPath (Join-Path $PSScriptRoot $name) -NoTypeInformation -Encoding utf8 -NoClobber
Write-Output $name
$rows | Group-Object ocupado | Select-Object Name,Count
$rows | Where-Object { !$_.ocupado } | Select-Object -First 2 | Format-List
