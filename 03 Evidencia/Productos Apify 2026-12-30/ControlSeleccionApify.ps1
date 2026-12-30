# PowerShell 7. Control de selección por búsquedas independientes del catálogo.
$ErrorActionPreference = 'Stop'
$terms = 'merchant feed', 'gtin validator', 'gtfs', 'sec edgar', 'xbrl'
$records = foreach ($term in $terms) {
    $url = 'https://api.apify.com/v2/store?search=' + [uri]::EscapeDataString($term) + '&limit=50'
    $stamp = [DateTime]::UtcNow.ToString('o')
    try {
        $r = (Invoke-RestMethod -Uri $url -TimeoutSec 20 -MaximumRedirection 0).data
        $items = @($r.items | Select-Object id,url,@{n='users30';e={$_.stats.totalUsers30Days}})
        [PSCustomObject]@{query=$term;utc=$stamp;url=$url;items=$items}
    } catch {
        [PSCustomObject]@{query=$term;utc=$stamp;url=$url;error=$_.Exception.Message}
    }
    Start-Sleep -Milliseconds 500
}
$file = Join-Path $PSScriptRoot ('BusquedasApify-' + [DateTime]::UtcNow.ToString('yyyyMMddHHmmss') + '.json')
$records | ConvertTo-Json -Depth 7 | Set-Content -Encoding utf8 -NoNewline -Path $file
foreach ($r in $records) {
    "$($r.query) $($r.items.Count) $($r.error)"
    $r.items | Where-Object { $_.url.Split('/')[-1] -match 'gtin|feed|gtfs|edgar|xbrl' } |
        Sort-Object -Property users30 -Descending | Select-Object -First 5 url,users30
}
