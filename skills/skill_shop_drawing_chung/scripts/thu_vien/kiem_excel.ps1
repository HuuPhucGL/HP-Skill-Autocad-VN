# Mo Excel AN (khong hien), tinh lai cong thuc, doc gia tri, so voi gia tri mong doi. Ngay viet: 10/12/2026
$G = Split-Path -Parent $MyInvocation.MyCommand.Path
$m = Get-Content "$G\ban_ve_thu\excel_mong_doi.json" -Raw -Encoding UTF8 | ConvertFrom-Json
$xl = New-Object -ComObject Excel.Application; $xl.Visible = $false; $xl.DisplayAlerts = $false
$loi = 0
foreach ($p in $m.PSObject.Properties) {
  $wb = $xl.Workbooks.Open($p.Name, 0, $true); $xl.CalculateFull()
  foreach ($c in $p.Value.PSObject.Properties) {
    $sh, $addr = $c.Name.Split('!'); $v = $wb.Worksheets.Item($sh).Range($addr).Value2; $e = [double]$c.Value
    $ok = ([math]::Abs([double]$v - $e) -lt 0.006); if (-not $ok) { $loi++ }
    "{0} {1}!{2} excel={3} mong_doi={4}" -f ($(if($ok){"DAT"}else{"LOI"})), (Split-Path $p.Name -Leaf), $c.Name, $v, $e
  }
  $wb.Close($false)
}
$xl.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($xl)
"TONG LOI: $loi"
