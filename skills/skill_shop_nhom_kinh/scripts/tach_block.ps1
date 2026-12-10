# Tach cac block mat cat ra file rieng + in PDF xem truoc
# .\tach_block.ps1 -Dwg <ban sao shop.dwg> -OutDir <thu muc> -Names "CAT T-FIX","CAT FIX-3310-CUA","CAT CHAN CUA","BANG T-CUA","BANG C-K-C"
# Ngay viet: 10/12/2026
param([Parameter(Mandatory)]$Dwg, [Parameter(Mandatory)]$OutDir, [Parameter(Mandatory)][string[]]$Names)
$acc = "C:\Program Files\Autodesk\AutoCAD 2023\accoreconsole.exe"
New-Item -ItemType Directory -Force $OutDir | Out-Null
$l = "(setvar `"FILEDIA`" 0) (setvar `"EXPERT`" 5) "; $i = 0
foreach ($n in $Names) { $i++; $f = ("$OutDir\b$i.dwg").Replace('\','/'); $l += "(command `"_.-WBLOCK`" `"$f`" `"$n`") " }
Set-Content "$OutDir\wb.scr" -Value $l -Encoding ASCII
Start-Process $acc -ArgumentList "/i `"$Dwg`" /s `"$OutDir\wb.scr`" /l en-US" -NoNewWindow -Wait -RedirectStandardOutput "$OutDir\wb.log"
1..$i | ForEach-Object { $d = "$OutDir\b$_.dwg"; $pdf = ("$OutDir\b$_.pdf").Replace('\','/')
  $s = "(setvar `"FILEDIA`" 0)(setvar `"BACKGROUNDPLOT`" 0)(command `"_.ZOOM`" `"_E`")(command `"_.-PLOT`" `"_Y`" `"Model`" `"DWG To PDF.pc3`" `"ISO_full_bleed_A4_(297.00_x_210.00_MM)`" `"_M`" `"_L`" `"_N`" `"_E`" `"_F`" `"_C`" `"_Y`" `"monochrome.ctb`" `"_Y`" `"_A`" `"$pdf`" `"_N`" `"_Y`")"
  Set-Content "$OutDir\p.scr" -Value $s -Encoding ASCII
  Start-Process $acc -ArgumentList "/i `"$d`" /s `"$OutDir\p.scr`" /l en-US" -NoNewWindow -Wait -RedirectStandardOutput "$OutDir\p.log" }
"Xong: $i block -> $OutDir (b1..b$i theo thu tu -Names)"
