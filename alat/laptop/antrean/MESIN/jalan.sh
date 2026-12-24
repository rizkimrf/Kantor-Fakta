#!/bin/bash
# Dipanggil ANTREAN.bat / ARSIP.bat (Ubuntu 24.04 di WSL 2, sebagai root). $1 = antrean | arsip
set -euo pipefail
SINI="$(cd "$(dirname "$0")" && pwd)"; LUAR="$(dirname "$SINI")"; export RUMAH="${RUMAH:-/opt/radio-kentongan}"
trap 'echo; echo "Berhenti di baris $LINENO. Foto layar ini lalu kirim ke Ken."' ERR
. /etc/os-release; [ "${VERSION_ID:-}" = "24.04" ] || { echo "Ini bukan Ubuntu 24.04 (terbaca: ${VERSION_ID:-?})."; exit 1; }
mkdir -p "$RUMAH"; export DEBIAN_FRONTEND=noninteractive PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
if [ ! -f "$RUMAH/.alat_v1" ]; then
  echo "Memasang alat gambar dan video (sekali saja, butuh internet) ..."
  apt-get update -q=2; apt-get install -y -q=2 --no-install-recommends python3 python3-venv ffmpeg libcairo2 fonts-dejavu-core libglib2.0-0t64 ca-certificates >/dev/null
  python3 -m venv "$RUMAH/py"; "$RUMAH/py/bin/pip" install -q --disable-pip-version-check -r "$SINI/versi.txt"; touch "$RUMAH/.alat_v1"
fi
trap - ERR; exec "$RUMAH/py/bin/python" "$SINI/$1.py" "$LUAR"
