# PowerShell 7. Consulta solamente las fichas públicas de las cinco primeras utilidades por grupo.
param([string]$Snapshot='SelecEspecialidades-20261230160114.json')
$ErrorActionPreference = 'Stop'
$groups = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot $Snapshot) | ConvertFrom-Json
$rows = foreach ($group in $groups) {
    foreach ($item in ($group.items | Select-Object -First 5)) {
        if ($item.id -notmatch '^[a-zA-Z0-9]+$') { throw 'ID inesperado' }
        $url = 'https://api.apify.com/v2/acts/' + $item.id
        $utc = [DateTimeOffset]::UtcNow
        try {
            $r = (Invoke-RestMethod -Uri $url -TimeoutSec 20 -MaximumRedirection 0).data
            $price = @($r.pricingInfos | Where-Object { $_.startedAt -and [DateTimeOffset]$_.startedAt -le $utc } |
                Sort-Object { [DateTimeOffset]$_.startedAt } | Select-Object -Last 1)
            $events = foreach ($e in $price.pricingPerEvent.actorChargeEvents.PSObject.Properties) {
                if ($e.Name) {
                    [PSCustomObject]@{code=$e.Name; flat=$e.Value.eventPriceUsd;
                        bronze=$e.Value.eventTieredPricingUsd.BRONZE.tieredEventPriceUsd;
                        silver=$e.Value.eventTieredPricingUsd.SILVER.tieredEventPriceUsd;
                        gold=$e.Value.eventTieredPricingUsd.GOLD.tieredEventPriceUsd;
                        primary=$e.Value.isPrimaryEvent; once=$e.Value.isOneTimeEvent}
                }
            }
            [PSCustomObject]@{query=$group.query; url=$url; listing=$item.url; utc=$utc.ToString('o')
                id=$r.id; listedAt=$r.listedAt; isListed=$r.isListed; notice=$r.notice
                users30=$r.stats.totalUsers30Days; reviews=$r.stats.actorReviewCount
                runs30=$r.stats.publicActorRunStats30Days; defaultMB=$r.defaultRunOptions.memoryMbytes
                effective=$price.startedAt; model=$price.pricingModel; events=@($events)}
        } catch {
            [PSCustomObject]@{query=$group.query;url=$url;listing=$item.url;utc=$utc.ToString('o')
                error=$_.Exception.Message}
        }
        Start-Sleep -Milliseconds 500
    }
}
$file = Join-Path $PSScriptRoot ('CorteEspecialidades-' + [DateTime]::UtcNow.ToString('yyyyMMddHHmmss') + '.json')
$rows | ConvertTo-Json -Depth 10 | Set-Content -Encoding utf8 -NoNewline -Path $file
$rows | Select-Object listing,users30,@{n='runs';e={$_.runs30.TOTAL}},error | Format-Table -AutoSize
