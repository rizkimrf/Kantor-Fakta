@echo off
title Buat gambar (Stable Diffusion, gratis) - Radio Kentongan
cd /d "%~dp0"
if "%~1"=="" (
  echo Seret folder video ^(antrean\...^) yang berisi gambar.json ke file ini.
  pause & exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  echo Pemasangan pertama ^(sekali saja, unduh +-3 GB alat + 7 GB model saat pertama membuat gambar^)...
  python -m venv .venv || (echo Python belum terpasang: winget install Python.Python.3.12 & pause & exit /b 1)
  .venv\Scripts\python -m pip install --upgrade pip
  .venv\Scripts\python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
  .venv\Scripts\python -m pip install diffusers==0.31.0 transformers==4.46.3 peft==0.13.2 huggingface_hub<1.0 accelerate safetensors rembg onnxruntime
)
echo Membuat gambar di prosesor: +-1-3 menit per gambar. Boleh ditinggal; kalau terputus, jalankan lagi (yang sudah jadi dilewati).
.venv\Scripts\python buat_gambar.py "%~1\gambar.json" "%~1\gambar"
echo.
echo Selesai. Klik kirim-gambar.bat lalu seret folder video yang sama, supaya kantor bisa menyusun paketnya.
pause
