@echo off
rem Mencari blender.exe: PATH dulu, lalu folder pemasangan bawaan (versi terbaru menang).
set "BLENDER="
for /f "delims=" %%B in ('where blender 2^>nul') do if not defined BLENDER set "BLENDER=%%B"
if not defined BLENDER for /d %%D in ("%ProgramFiles%\Blender Foundation\Blender*") do if exist "%%D\blender.exe" set "BLENDER=%%D\blender.exe"
if not defined BLENDER for /d %%D in ("%LOCALAPPDATA%\Programs\Blender Foundation\Blender*") do if exist "%%D\blender.exe" set "BLENDER=%%D\blender.exe"
if not defined BLENDER (
  echo Blender belum terpasang. Pasang dulu: winget install BlenderFoundation.Blender
  echo atau unduh versi LTS di https://www.blender.org/download/lts/
  pause & exit /b 1
)
