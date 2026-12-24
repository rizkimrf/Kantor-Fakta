#!/bin/bash
# Pemasang & uji mesin video Radio Kentongan di laptop (Ubuntu 24.04 di WSL 2, dijalankan sebagai root oleh berkas .bat).
# Aman diulang: yang sudah terpasang dilewati. Tidak memakai Claude, tidak membuat suara baru, tidak butuh kunci apa pun.
set -euo pipefail
SINI="$(cd "$(dirname "$0")" && pwd)"; LUAR="$(dirname "$SINI")"; HASIL="$LUAR/HASIL"; RUMAH="${RUMAH:-/opt/radio-kentongan}"
trap 'echo; echo "BERHENTI di baris $LINENO. Foto layar ini lalu kirim ke Ken."' ERR
. /etc/os-release; [ "${VERSION_ID:-}" = "24.04" ] || { echo "Ini bukan Ubuntu 24.04 (terbaca: ${VERSION_ID:-?})."; exit 1; }
mkdir -p "$RUMAH" "$HASIL"; export DEBIAN_FRONTEND=noninteractive
if [ ! -f "$RUMAH/.alat_v1" ]; then
  echo "[1/4] Memasang alat gambar dan video (sekali saja, butuh internet) ..."
  apt-get update -q=2
  apt-get install -y -q=2 --no-install-recommends python3 python3-venv ffmpeg libcairo2 fonts-dejavu-core libglib2.0-0t64 ca-certificates >/dev/null
  python3 -m venv "$RUMAH/py"
  "$RUMAH/py/bin/pip" install -q --disable-pip-version-check -r "$SINI/versi.txt"
  touch "$RUMAH/.alat_v1"
else echo "[1/4] Alat sudah terpasang."; fi
echo "[2/4] Menyalin mesin dan bahan K07 ..."
rm -rf "$RUMAH/kantor"; mkdir -p "$RUMAH/kantor"; tar -xzf "$SINI/mesin.tgz" -C "$RUMAH/kantor"
INTI=$(nproc); RAM=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)   # tiap pekerja memakai sampai 0,75 GB
N=$(( INTI > 3 ? INTI - 2 : INTI )); M=$(( (RAM - 900) / 800 )); [ "$M" -lt 1 ] && M=1; [ "$N" -gt "$M" ] && N=$M; [ "$N" -gt 8 ] && N=8
RUANG=$(df -Pm /tmp | awk 'NR==2{print $4}'); [ "$RUANG" -gt 4000 ] || { echo "Ruang kosong kurang dari 4 GB."; exit 1; }
export PYTHONUNBUFFERED=1 KERTAS_PEKERJA=$N KERTAS_CACHE="$RUMAH/gudang"; mkdir -p "$KERTAS_CACHE"
echo "[3/4] Menggambar dan merakit K07 dengan $N pekerja. Biarkan laptop menyala dan tercolok listrik."
echo "      Dua sampai tiga menit pertama belum ada angka yang bergerak, itu wajar."
V=laporan/2026-12-24/kerja/v5/k07; cd "$RUMAH/kantor"; MULAI=$(date +%s)
"$RUMAH/py/bin/python" studio-aset/cetakan-horor/mesin.py "$V"
LAMA=$(( $(date +%s) - MULAI ))
echo "[4/4] Mencocokkan dengan gambar asli ..."
cp "$V/final.mp4" "$HASIL/K07 dari laptop.mp4"
"$RUMAH/py/bin/python" "$SINI/cocokkan.py" "$SINI/acuan" /tmp/bingkai_kertas/v5_k07 "$V/final.mp4" "$HASIL/laporan.txt" "$LAMA" "$N" "$INTI" "$RAM" || true
rm -rf /tmp/bingkai_kertas/v5_k07
echo; cat "$HASIL/laporan.txt"
