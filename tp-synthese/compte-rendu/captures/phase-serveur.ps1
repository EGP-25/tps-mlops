$Host.UI.RawUI.WindowTitle = "TP-SERVEUR-$env:COMPUTERNAME"
Set-Location -LiteralPath $env:TP_PROJET
try {
  $raw = $Host.UI.RawUI
  $raw.BufferSize = New-Object System.Management.Automation.Host.Size 140, 200
  $raw.WindowSize = New-Object System.Management.Automation.Host.Size 120, 30
} catch {}
Write-Host "machine=$env:COMPUTERNAME user=$env:USERNAME"
Write-Host 'PS> $env:MLFLOW_TRACKING_URI = "http://127.0.0.1:5000"'
$env:MLFLOW_TRACKING_URI = "http://127.0.0.1:5000"
Write-Host "PS> mlflow server --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5000"
& $env:TP_PY -m mlflow server --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5000
