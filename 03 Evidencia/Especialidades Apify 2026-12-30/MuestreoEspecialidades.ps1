# PowerShell 7. Solo metadatos de catálogo. Los slugs se filtran antes de solicitar el detalle.
$ErrorActionPreference = 'Stop'
$terms = [ordered]@{
  'website screenshot' = 'screenshot'
  'background remover' = 'background-remov|remov[e-]+background|remove-bg'
  'qr code generator' = 'qr-?code|qr-generator'
}
$cases = foreach ($pair in $terms.GetEnumerator()) {
    $url = 'https://api.apify.com/v2/store?search=' + [uri]::EscapeDataString($pair.Key) + '&limit=50'
    $stamp = [DateTime]::UtcNow.ToString('o')
    try {
        $raw = @((Invoke-RestMethod -Uri $url -TimeoutSec 20 -MaximumRedirection 0).data.items)
        $items = @($raw | Where-Object { $_.url.Split('/')[-1] -match $pair.Value } |
            Select-Object id,url,@{n='users';e={$_.stats.totalUsers30Days}},@{n='model';e={$_.currentPricingInfo.pricingModel}} |
            Sort-Object -Property @{e='users';Descending=$true}, url)
        [PSCustomObject]@{query=$pair.Key; utc=$stamp;url=$url;size=$raw.Count;items=$items}
    } catch { [PSCustomObject]@{query=$pair.Key;utc=$stamp;url=$url;error=$_.Exception.Message} }
    Start-Sleep -Milliseconds 500
}
$file = Join-Path $PSScriptRoot ('SelecEspecialidades-' + [DateTime]::UtcNow.ToString('yyyyMMddHHmmss') + '.json')
$cases | ConvertTo-Json -Depth 7 | Set-Content -Encoding utf8 -NoNewline -Path $file
foreach ($r in $cases) {
    "$($r.query) $($r.size) $($r.items.Count) $($r.error)"
    $r.items | Select-Object -First 12 | Format-Table -AutoSize
}
