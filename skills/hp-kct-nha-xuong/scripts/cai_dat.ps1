# cai_dat.ps1 - Cai thu vien KCT (chi tiet ket cau thep) cho may hoc vien
# Cach dung:
#   powershell -ExecutionPolicy Bypass -File cai_dat.ps1 -Goi "D:\Tai ve\HP-KCT-THU-VIEN.zip"
# Ket qua: thu muc %USERPROFILE%\HP-KCT gom CHI TIET\*.dwg, KCT-MA.txt, KCTCHEN.lsp, danh muc Excel.
# Ngay viet: 24/12/2026
param([Parameter(Mandatory=$true)][string]$Goi, [string]$Dich = "$env:USERPROFILE\HP-KCT")
$ErrorActionPreference = 'Stop'
if (-not (Test-Path -LiteralPath $Goi)) { Write-Host "Khong thay goi thu vien: $Goi"; exit 1 }
if (Test-Path -LiteralPath (Join-Path $Dich 'KCT-MA.txt')) { Write-Host "Thu muc $Dich da co thu vien, file trung ten se duoc cap nhat." }
New-Item -ItemType Directory -Force -Path $Dich | Out-Null
Add-Type -AssemblyName System.IO.Compression.FileSystem
$z = [IO.Compression.ZipFile]::OpenRead((Resolve-Path -LiteralPath $Goi).Path)
try {
  $goc = [IO.Path]::GetFullPath($Dich) + '\'
  foreach ($e in $z.Entries) {
    if ($e.Name -eq '') { continue }
    $p = [IO.Path]::GetFullPath((Join-Path $Dich $e.FullName))
    if (-not $p.StartsWith($goc)) { throw "Goi hong, duong dan la: $($e.FullName)" }
    New-Item -ItemType Directory -Force -Path (Split-Path $p) | Out-Null
    [IO.Compression.ZipFileExtensions]::ExtractToFile($e, $p, $true)
  }
} finally { $z.Dispose() }
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'KCTCHEN.lsp') -Destination $Dich -Force
$ma = @(Get-Content -LiteralPath (Join-Path $Dich 'KCT-MA.txt') | Where-Object { $_ })
$thieu = @($ma | Where-Object { -not (Test-Path -LiteralPath (Join-Path $Dich "CHI TIET\$_.dwg")) })
Write-Host "Da cai $($ma.Count - $thieu.Count)/$($ma.Count) chi tiet vao $Dich"
if ($thieu.Count) { Write-Host "THIEU: $($thieu[0..4] -join ', ') ..."; exit 1 }
Write-Host "Buoc tiep: trong AutoCAD go APPLOAD, chon $Dich\KCTCHEN.lsp, roi go KCTCHEN."
