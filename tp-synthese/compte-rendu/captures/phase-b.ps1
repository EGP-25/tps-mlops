$Host.UI.RawUI.WindowTitle = "TP-B-$env:COMPUTERNAME"
Set-Location -LiteralPath $env:TP_PROJET
try {
  $raw = $Host.UI.RawUI
  $raw.BufferSize = New-Object System.Management.Automation.Host.Size 140, 200
  $raw.WindowSize = New-Object System.Management.Automation.Host.Size 120, 35
} catch {}
Write-Host "machine=$env:COMPUTERNAME user=$env:USERNAME"
Write-Host "PS> python src/comparer.py"
$env:MLFLOW_TRACKING_URI = "http://127.0.0.1:5000"
& $env:TP_PY src\comparer.py
Write-Host "EXIT=$LASTEXITCODE"
Write-Host "FIN-CAPTURE-B"
Set-Content -LiteralPath (Join-Path $env:TP_ROOT "compte-rendu\captures\flags\b.ok") "ok"
