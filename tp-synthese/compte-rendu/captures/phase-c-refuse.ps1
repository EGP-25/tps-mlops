$Host.UI.RawUI.WindowTitle = "TP-C-REFUS-$env:COMPUTERNAME"
Set-Location -LiteralPath $env:TP_PROJET
try {
  $raw = $Host.UI.RawUI
  $raw.BufferSize = New-Object System.Management.Automation.Host.Size 150, 200
  $raw.WindowSize = New-Object System.Management.Automation.Host.Size 130, 32
} catch {}
Write-Host "machine=$env:COMPUTERNAME user=$env:USERNAME"
Write-Host "PS> python pipeline.py   (algorithme regression_logistique)"
$env:MLFLOW_TRACKING_URI = "http://127.0.0.1:5000"
& $env:TP_PY pipeline.py
Write-Host "EXIT=$LASTEXITCODE"
Write-Host "FIN-CAPTURE-C-REFUS"
Set-Content -LiteralPath (Join-Path $env:TP_ROOT "compte-rendu\captures\flags\c-refus.ok") "ok"
