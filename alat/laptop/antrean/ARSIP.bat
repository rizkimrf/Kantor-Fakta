@echo off
chcp 65001 >nul
title Radio Kentongan - ARSIP
cd /d "%~dp0"
if exist "MESIN\jalan.sh" goto cek
echo Berkas ini masih di dalam zip, atau folder MESIN tidak ada.
echo Ekstrak zip-nya ke drive D dulu, lalu klik dari folder D:\Radio Kentongan.
pause
exit /b
:cek
wsl -d Ubuntu-24.04 -u root -- true >nul 2>&1
if not "%errorlevel%"=="0" goto belum
wsl -d Ubuntu-24.04 -u root --cd "%~dp0." -- bash MESIN/jalan.sh arsip
echo.
pause
exit /b
:belum
echo Ubuntu belum ada di laptop ini. Klik ANTREAN.bat dulu.
pause
