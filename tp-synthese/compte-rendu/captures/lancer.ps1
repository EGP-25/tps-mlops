$ErrorActionPreference = "Stop"
$root = (Get-ChildItem "C:\Users\fdfdx\Desktop\EMSI\5eme annee\S1\deploiement*\tp-synthese" | Select-Object -First 1).FullName
$proj = Join-Path $root "projet-medicaments"
$py = Join-Path $proj ".venv\Scripts\python.exe"
$out = Join-Path $root "compte-rendu\figures\captures"
$flags = Join-Path $root "compte-rendu\captures\flags"
New-Item -ItemType Directory -Force -Path $out, $flags | Out-Null
Get-ChildItem $flags -ErrorAction SilentlyContinue | Remove-Item -Force
$env:TP_ROOT = $root
$env:TP_PROJET = $proj
$env:TP_PY = $py

Add-Type @"
using System;
using System.Runtime.InteropServices;
public class NativeWin {
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT lpRect);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
  [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr hWnd, int X, int Y, int nWidth, int nHeight, bool bRepaint);
  public struct RECT { public int Left; public int Top; public int Right; public int Bottom; }
}
"@
Add-Type -AssemblyName System.Drawing

function Shot([string]$titleLike, [string]$file) {
  $p = $null
  for ($i = 0; $i -lt 30; $i++) {
    $p = Get-Process powershell -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -like $titleLike -and $_.MainWindowHandle -ne 0 } | Select-Object -First 1
    if ($p) { break }
    Start-Sleep -Milliseconds 400
  }
  if (-not $p) { Write-Output "NOWINDOW $titleLike"; return }
  [NativeWin]::ShowWindow($p.MainWindowHandle, 9) | Out-Null
  [NativeWin]::MoveWindow($p.MainWindowHandle, 30, 30, 1180, 780, $true) | Out-Null
  [NativeWin]::SetForegroundWindow($p.MainWindowHandle) | Out-Null
  Start-Sleep -Milliseconds 900
  $r = New-Object NativeWin+RECT
  [NativeWin]::GetWindowRect($p.MainWindowHandle, [ref]$r) | Out-Null
  $w = [Math]::Max(1, $r.Right - $r.Left)
  $h = [Math]::Max(1, $r.Bottom - $r.Top)
  $bmp = New-Object System.Drawing.Bitmap $w, $h
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.CopyFromScreen($r.Left, $r.Top, 0, 0, (New-Object System.Drawing.Size($w, $h)))
  $dest = Join-Path $out $file
  $bmp.Save($dest, [System.Drawing.Imaging.ImageFormat]::Png)
  $g.Dispose(); $bmp.Dispose()
  Write-Output "SAVED $file ${w}x${h}"
}

function Start-Phase([string]$script) {
  $path = Join-Path $root "compte-rendu\captures\$script"
  Start-Process -FilePath "powershell.exe" -ArgumentList @("-NoExit", "-ExecutionPolicy", "Bypass", "-File", $path) | Out-Null
}

function Wait-Flag([string]$name, [int]$seconds) {
  $path = Join-Path $flags $name
  $deadline = (Get-Date).AddSeconds($seconds)
  while ((Get-Date) -lt $deadline) {
    if (Test-Path -LiteralPath $path) { Write-Output "FLAG $name"; return }
    Start-Sleep -Seconds 2
  }
  Write-Output "TIMEOUT $name"
}

function Wait-Port([int]$port, [int]$seconds) {
  $deadline = (Get-Date).AddSeconds($seconds)
  while ((Get-Date) -lt $deadline) {
    try {
      $c = New-Object System.Net.Sockets.TcpClient
      $c.Connect("127.0.0.1", $port)
      $c.Close()
      Write-Output "PORT $port"
      return
    } catch {
      Start-Sleep -Seconds 2
    }
  }
  Write-Output "TIMEOUT PORT $port"
}

Write-Output "DEBUT"
Start-Phase "phase-a.ps1"
Wait-Flag "a.ok" 90
Shot "TP-A-*" "a-terminal.png"

Start-Phase "phase-serveur.ps1"
Start-Sleep -Seconds 8
Shot "TP-SERVEUR-*" "b-terminal-serveur.png"
Wait-Port 5000 90

& $py (Join-Path $root "compte-rendu\captures\set_algo.py") "hist_gradient_boosting"
Start-Phase "phase-b.ps1"
Wait-Flag "b.ok" 240
Shot "TP-B-*" "b-terminal-comparer.png"

Start-Phase "phase-c-accepte.ps1"
Wait-Flag "c-ok.ok" 240
Shot "TP-C-OK-*" "c-terminal-accepte.png"

& $py (Join-Path $root "compte-rendu\captures\set_algo.py") "regression_logistique"
Start-Phase "phase-c-refuse.ps1"
Wait-Flag "c-refus.ok" 120
Shot "TP-C-REFUS-*" "c-terminal-refuse.png"

& $py (Join-Path $root "compte-rendu\captures\set_algo.py") "boosting_simple"
Start-Phase "phase-c-run.ps1"
Wait-Flag "c-run.ok" 180
Shot "TP-C-RUN-*" "c-terminal-mlflow-run.png"

& $py (Join-Path $root "compte-rendu\captures\set_algo.py") "hist_gradient_boosting"
Start-Phase "phase-d-registre.ps1"
Wait-Flag "d-registre.ok" 90
Shot "TP-D-REGISTRE-*" "d-terminal-registre.png"

Start-Phase "phase-d-serve.ps1"
Wait-Port 8000 120
Start-Sleep -Seconds 3
Shot "TP-D-SERVE-*" "d-terminal-serve.png"
Start-Phase "phase-d-http.ps1"
Wait-Flag "d-http.ok" 60
Shot "TP-D-HTTP-*" "d-terminal-http.png"
Write-Output "FIN-ORCHESTRE"
