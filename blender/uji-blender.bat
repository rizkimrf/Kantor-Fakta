@echo off
title Uji Blender - Radio Kentongan
cd /d "%~dp0"
call _cari_blender.bat || exit /b 1
echo Memakai: %BLENDER%
"%BLENDER%" -b -P bangun_video.py -- --uji
echo.
echo Kalau berhasil: buka blender\_uji\final_panjang.mp4 (12 detik, ada hujan, sosok, kilat, subtitle, suara ketukan).
pause
