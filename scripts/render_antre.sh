#!/usr/bin/env bash
# Maks 3 render bersamaan (aturan produksi mingguan). Pakai: bash scripts/render_antre.sh <perintah render...>
# contoh: bash scripts/render_antre.sh python3 studio-aset/cetakan-horor/mesin.py antrean/<folder>
D=/tmp/kentongan-render; mkdir -p "$D"
while true; do
  for i in 1 2 3; do
    exec {fd}>"$D/slot$i.lock"
    if flock -n "$fd"; then echo "[render_antre] slot $i"; "$@"; rc=$?; flock -u "$fd"; exit $rc; fi
    exec {fd}>&-
  done
  sleep 10
done
