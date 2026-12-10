# Chay accoreconsole ngam: .\chay_accore.ps1 -Dwg <ban sao.dwg> -Scr <script.scr>
# Luon chay tu PowerShell (Bash lam hong tham so /s). Ngay viet: 10/12/2026
param([Parameter(Mandatory)]$Dwg, [Parameter(Mandatory)]$Scr)
$acc = "C:\Program Files\Autodesk\AutoCAD 2023\accoreconsole.exe"
Start-Process $acc -ArgumentList "/i `"$Dwg`" /s `"$Scr`" /l en-US" -NoNewWindow -Wait -RedirectStandardOutput "$Scr.log"
