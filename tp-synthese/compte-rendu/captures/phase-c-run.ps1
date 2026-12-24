$Host.UI.RawUI.WindowTitle = "TP-C-RUN-$env:COMPUTERNAME"
Set-Location -LiteralPath $env:TP_PROJET
try {
  $raw = $Host.UI.RawUI
  $raw.BufferSize = New-Object System.Management.Automation.Host.Size 150, 400
  $raw.WindowSize = New-Object System.Management.Automation.Host.Size 130, 36
} catch {}
Write-Host "machine=$env:COMPUTERNAME user=$env:USERNAME"
Write-Host 'PS> $env:MLFLOW_TRACKING_URI = "http://127.0.0.1:5000"'
$env:MLFLOW_TRACKING_URI = "http://127.0.0.1:5000"
Write-Host "PS> mlflow run . --env-manager local"
& $env:TP_PY -m mlflow run . --env-manager local
Write-Host "EXIT=$LASTEXITCODE"
Write-Host "FIN-CAPTURE-C-RUN"
Set-Content -LiteralPath (Join-Path $env:TP_ROOT "compte-rendu\captures\flags\c-run.ok") "ok"
