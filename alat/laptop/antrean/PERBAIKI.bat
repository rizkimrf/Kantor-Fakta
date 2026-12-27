@echo off
chcp 65001 >nul
title Radio Kentongan - PERBAIKI
cd /d "%~dp0"
if exist "MESIN\jalan.sh" goto cek
echo Berkas ini masih di dalam zip, atau folder MESIN tidak ada.
echo Ekstrak zip-nya ke drive D dulu, lalu klik dari folder D:\Radio Kentongan.
pause
exit /b
:cek
wsl -d Ubuntu-24.04 -u root -- true >nul 2>&1
if not "%errorlevel%"=="0" goto belum
wsl -d Ubuntu-24.04 -u root --cd "%~dp0." -- test -f MESIN/jalan.sh >nul 2>&1
if "%errorlevel%"=="0" goto siap
rem Flashdisk tidak disambungkan otomatis ke Ubuntu, jadi disambungkan dulu.
set "KD=%~d0"
set "KD=%KD:~0,1%"
wsl -d Ubuntu-24.04 -u root --cd / --exec bash -c "l=$(echo %KD% | tr A-Z a-z); umount -l /mnt/$l 2>/dev/null; mkdir -p /mnt/$l; mount -t drvfs %KD%: /mnt/$l"
:siap
wsl -d Ubuntu-24.04 -u root --cd "%~dp0." -- bash MESIN/jalan.sh perbaiki
if not "%errorlevel%"=="0" goto gagal
echo.
echo SELESAI. Hasilnya ada di folder HASIL.
explorer "%~dp0HASIL"
pause
exit /b
:gagal
echo.
echo ADA YANG BELUM JADI. Baca pesan di atas.
pause
exit /b
:belum
echo Ubuntu belum ada di laptop ini, jadi dipasang dulu.
echo Windows akan minta izin. Pilih Yes.
echo.
pause
powershell -NoProfile -Command "Start-Process cmd -Verb RunAs -ArgumentList '/k wsl --install -d Ubuntu-24.04'"
echo.
echo Setelah jendela satunya selesai, restart laptop, lalu klik PERBAIKI.bat lagi.
pause
