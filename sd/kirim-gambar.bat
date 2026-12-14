@echo off
title Kirim gambar ke kantor - Radio Kentongan
cd /d "%~dp0\.."
if "%~1"=="" (
  echo Seret folder video ^(antrean\...^) ke file ini.
  pause & exit /b 1
)
git pull --rebase
git add "%~1\gambar"
git commit -m "Gambar SD dari laptop Bos: %~nx1"
git push
echo Terkirim. Kabari Ken di chat: "gambar sudah dikirim".
pause
