$Host.UI.RawUI.WindowTitle = "TP-A-$env:COMPUTERNAME"
Set-Location -LiteralPath $env:TP_PROJET
try {
  $raw = $Host.UI.RawUI
  $raw.BufferSize = New-Object System.Management.Automation.Host.Size 140, 300
  $raw.WindowSize = New-Object System.Management.Automation.Host.Size 120, 45
} catch {}
Write-Host "machine=$env:COMPUTERNAME user=$env:USERNAME"
Write-Host "PS> python -m pip show pandas scikit-learn mlflow"
& $env:TP_PY -m pip show pandas scikit-learn mlflow | Select-String "^Name:|^Version:"
$xlsx = Join-Path $env:TP_PROJET "data\brut\ref-des-medicaments-cnops-2014.xlsx"
Write-Host "PS> Get-Item + Get-FileHash MD5"
Get-Item -LiteralPath $xlsx | Select-Object FullName, Length | Format-List
Get-FileHash -Algorithm MD5 -LiteralPath $xlsx | Format-List
Write-Host "PS> python src/explorer.py"
& $env:TP_PY src\explorer.py
Write-Host "EXIT=$LASTEXITCODE"
Write-Host "FIN-CAPTURE-A"
Set-Content -LiteralPath (Join-Path $env:TP_ROOT "compte-rendu\captures\flags\a.ok") "ok"
