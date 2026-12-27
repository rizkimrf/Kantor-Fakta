# Dipanggil BERSIHKAN.bat. Berkas disk Ubuntu di drive C tidak mengecil sendiri, jadi dirapatkan dengan diskpart (bawaan Windows).
$nama = 'Ubuntu-24.04'
$d = Get-ChildItem 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Lxss' | Get-ItemProperty | Where-Object { $_.DistributionName -eq $nama } | Select-Object -First 1
if (-not $d) { Write-Host 'Letak disk Ubuntu tidak ditemukan. Foto layar ini lalu kirim ke Ken.'; exit 1 }
$berkas = if ($d.VhdFileName) { $d.VhdFileName } else { 'ext4.vhdx' }
$v = Join-Path ($d.BasePath -replace '^\\\\\?\\', '') $berkas
if (-not (Test-Path -LiteralPath $v)) { Write-Host "Berkas disk Ubuntu tidak ada: $v"; exit 1 }
$sebelum = (Get-Item -LiteralPath $v).Length
Write-Host ('Ukuran disk Ubuntu di Windows: {0:N1} GB' -f ($sebelum / 1GB))
Write-Host 'Mematikan Ubuntu sebentar, lalu merapatkan disknya (1-10 menit). Windows akan minta izin: pilih Yes.'
wsl --shutdown
Start-Sleep -Seconds 10
$t = Join-Path $env:TEMP 'kentongan_rapat.txt'
@("select vdisk file=""$v""", 'attach vdisk readonly', 'compact vdisk', 'detach vdisk', 'exit') | Set-Content -LiteralPath $t -Encoding Default
try { Start-Process diskpart -ArgumentList "/s ""$t""" -Verb RunAs -Wait } catch { Write-Host 'Izin Windows ditolak, jadi disknya belum dirapatkan. Klik BERSIHKAN.bat lagi lalu pilih Yes.'; exit 1 }
Remove-Item -LiteralPath $t -ErrorAction SilentlyContinue
$sesudah = (Get-Item -LiteralPath $v).Length
Write-Host ('Disk Ubuntu sekarang: {0:N1} GB. Drive bertambah lega {1:N1} GB.' -f ($sesudah / 1GB), (($sebelum - $sesudah) / 1GB))
if (($sebelum - $sesudah) -lt 100MB) { Write-Host 'Kalau menurut Bos seharusnya lebih banyak, foto layar ini lalu kirim ke Ken.' }
exit 0
