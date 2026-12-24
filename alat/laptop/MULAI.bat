@echo off
chcp 65001 >nul
title Radio Kentongan - uji laptop
cd /d "%~dp0"
if exist "isi\pasang.sh" goto cek
echo Berkas ini masih di dalam zip.
echo Klik kanan zip-nya, pilih Extract All, lalu buka lagi dari folder hasilnya.
pause
exit /b
:cek
wsl -d Ubuntu-24.04 -u root -- true >nul 2>&1
if not "%errorlevel%"=="0" goto pasang
echo Mulai. Jendela ini jangan ditutup sampai ada tulisan SELESAI.
echo.
wsl -d Ubuntu-24.04 -u root --cd "%~dp0." -- bash isi/pasang.sh
if not "%errorlevel%"=="0" goto gagal
echo.
echo SELESAI. Videonya ada di folder HASIL.
explorer "%~dp0HASIL"
pause
exit /b
:gagal
echo.
echo BELUM BERHASIL. Foto jendela ini lalu kirim ke Ken.
pause
exit /b
:pasang
echo Ubuntu belum ada di laptop ini, jadi dipasang dulu.
echo Windows akan minta izin. Pilih Yes.
echo.
pause
powershell -NoProfile -Command "Start-Process cmd -Verb RunAs -ArgumentList '/k wsl --install -d Ubuntu-24.04'"
echo.
echo Setelah jendela satunya selesai:
echo 1. Restart laptop.
echo 2. Kalau muncul jendela Ubuntu yang minta nama dan kata sandi, isi bebas lalu tutup.
echo 3. Klik dua kali berkas MULAI ini sekali lagi.
pause
