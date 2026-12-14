@echo off
title Render video panjang - Radio Kentongan
cd /d "%~dp0"
if "%~1"=="" (
  echo Seret folder video ^(antrean\...\paket^) ke file ini, atau jalankan: render-panjang.bat "C:\...\paket"
  pause & exit /b 1
)
call _cari_blender.bat || exit /b 1
echo Memakai: %BLENDER%
echo 1/2 Gambar uji (detik 5, 60, 300) ...
"%BLENDER%" -b -P bangun_video.py -- "%~1" --cek 5 60 300
echo 2/2 Render penuh. Laptop boleh dipakai ringan; jangan ditutup / sleep.
"%BLENDER%" -b -P bangun_video.py -- "%~1"
echo.
echo Selesai: final_panjang.mp4 ada di folder paket. Unggah bersama sampul.jpg dan subtitle.srt.
pause
