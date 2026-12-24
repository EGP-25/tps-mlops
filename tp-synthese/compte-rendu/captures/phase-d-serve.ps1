$Host.UI.RawUI.WindowTitle = "TP-D-SERVE-$env:COMPUTERNAME"
Set-Location -LiteralPath $env:TP_PROJET
try {
  $raw = $Host.UI.RawUI
  $raw.BufferSize = New-Object System.Management.Automation.Host.Size 150, 200
  $raw.WindowSize = New-Object System.Management.Automation.Host.Size 130, 28
} catch {}
Write-Host "machine=$env:COMPUTERNAME user=$env:USERNAME"
Write-Host 'PS> mlflow models serve -m "models:/medicament-generique@production" -p 8000 --env-manager local'
$env:MLFLOW_TRACKING_URI = "http://127.0.0.1:5000"
& $env:TP_PY -m mlflow models serve -m "models:/medicament-generique@production" -p 8000 --env-manager local
