$ErrorActionPreference = 'Stop'
$terms = 'pdf to markdown','invoice parser','pdf table','data deduplication','csv to json','pdf to excel','address normalization','pdf merge','image compression','currency conversion','product feed','isbn lookup','ean lookup','vat validation','file conversion','text to speech','video transcription','image to text','json to excel','subtitle generator'
$records = foreach($term in $terms) {
  $url = 'https://api.apify.com/v2/store?search=' + [uri]::EscapeDataString($term) + '&limit=15'
  $stamp = [DateTime]::UtcNow.ToString('o')
  try {
    $data = (Invoke-RestMethod -Uri $url -TimeoutSec 25).data
    $items = @($data.items | Select-Object id,title,url,notice,stats,@{n='model';e={$_.currentPricingInfo.pricingModel}})
    [PSCustomObject]@{query=$term;utc=$stamp;url=$url;total=$data.total;items=$items}
  } catch {
    [PSCustomObject]@{query=$term;utc=$stamp;url=$url;error=$_.Exception.Message}
  }
  Start-Sleep -Milliseconds 400
}
$records | ConvertTo-Json -Depth 8 | Set-Content -Encoding utf8 -Path (Join-Path $PSScriptRoot ('Actores-' + (Get-Date -Format yyyyMMddHHmmss) + '.json'))
