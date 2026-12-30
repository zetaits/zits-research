# PowerShell 7. Lectura pública de metadatos de Actores. No llama a ningún Actor.
param([switch]$Ampliar, [switch]$Fecha)
$ErrorActionPreference = 'Stop'
$groups = [ordered]@{
  comercio = @('muhzuhaib/google-shopping-feed-validator','aladzhov/merchant-feedguard',
    'opendatatools/ean-upc-validator','comall-agency/barcode-checkdigit-validator',
    'b2b_data_tools/eu-display-energy-label-matcher')
  transporte = @('datamule/gtfs-feed-extractor','scrapnel/gtfs-transit-feed-finder')
  informes = @('webdata_labs/sec-financials-api','northpine-studio/sec-edgar-financials',
    'parselab/sec-edgar-financials-scraper','plainapi/sec-edgar-filings-xbrl-financials',
    'sam_i_am_not/sec-edgar-scraper','crawlerbros/sec-edgar-filings-scraper')
}
if ($Ampliar) {
    $groups = [ordered]@{
        transporte = @('l3digital/gtfs-service-date-report','afkdigital/gtfs-service-change-diff',
            'thirdwatch/gtfs-service-change-auditor')
        informes = @('constructive_calm/sec-edgar-scraper','mrotis/sec-edgar-filings-scraper',
            'autofacts/sec-edgar-scraper','zinin/sec-industry-financial-frames')
    }
}
if ($Fecha) {
    $groups = [ordered]@{
        informes = @('helicto/sec-point-in-time-fundamentals','datacrate/sec-xbrl-financials-feed')
    }
}
$rows = foreach ($group in $groups.GetEnumerator()) {
    foreach ($name in $group.Value) {
        $url = 'https://api.apify.com/v2/acts/' + $name.Replace('/', '~')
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
            [PSCustomObject]@{group=$group.Key; name=$name; url=$url; utc=$utc.ToString('o')
                id=$r.id; listedAt=$r.listedAt; isListed=$r.isListed; notice=$r.notice
                users30=$r.stats.totalUsers30Days; reviews=$r.stats.actorReviewCount
                runs30=$r.stats.publicActorRunStats30Days; defaultMB=$r.defaultRunOptions.memoryMbytes
                effective=$price.startedAt; model=$price.pricingModel; events=@($events)}
        } catch {
            [PSCustomObject]@{group=$group.Key; name=$name; url=$url; utc=$utc.ToString('o')
                error=$_.Exception.Message}
        }
        Start-Sleep -Milliseconds 500
    }
}
$prefix = if ($Ampliar) { 'ContramuestraApify-' } else { 'CorteProductosApify-' }
if ($Fecha) { $prefix = 'FechaContableApify-' }
$file = Join-Path $PSScriptRoot ($prefix + [DateTime]::UtcNow.ToString('yyyyMMddHHmmss') + '.json')
$rows | ConvertTo-Json -Depth 10 | Set-Content -Encoding utf8 -NoNewline -Path $file
$rows | Select-Object name,users30,@{n='runs';e={$_.runs30.TOTAL}},error | Format-Table -AutoSize
