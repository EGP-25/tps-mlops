$Host.UI.RawUI.WindowTitle = "TP-D-HTTP-$env:COMPUTERNAME"
Set-Location -LiteralPath $env:TP_PROJET
try {
  $raw = $Host.UI.RawUI
  $raw.BufferSize = New-Object System.Management.Automation.Host.Size 150, 300
  $raw.WindowSize = New-Object System.Management.Automation.Host.Size 130, 40
} catch {}
Write-Host "machine=$env:COMPUTERNAME user=$env:USERNAME"
$corps = Get-Content -LiteralPath (Join-Path $env:TP_ROOT "compte-rendu\logs\requete_valide.json") -Raw
Write-Host "PS> Invoke-RestMethod http://127.0.0.1:8000/invocations  (ZADRYL generique, URO princeps)"
$reponse = Invoke-RestMethod -Uri "http://127.0.0.1:8000/invocations" -Method Post -Body $corps -ContentType "application/json"
$reponse | ConvertTo-Json -Compress
Write-Host "PS> Invoke-RestMethod requete invalide (colonne manquante, entier)"
try {
  Invoke-RestMethod -Uri "http://127.0.0.1:8000/invocations" -Method Post -Body '{"dataframe_split":{"columns":["ppv"],"data":[[12]]}}' -ContentType "application/json"
} catch {
  Write-Host $_.Exception.Message
  if ($_.ErrorDetails.Message) { Write-Host $_.ErrorDetails.Message }
}
Write-Host "FIN-CAPTURE-D-HTTP"
Set-Content -LiteralPath (Join-Path $env:TP_ROOT "compte-rendu\captures\flags\d-http.ok") "ok"
