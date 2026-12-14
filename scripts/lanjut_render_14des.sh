#!/bin/bash
# Ken 14 Des 2026 — lanjutkan render "susun ulang DNA + sampul baru" bila terhenti (kredit/sesi habis, kontainer restart).
# Aman diulang: folder yang sudah selesai dilewati. Pakai: bash scripts/lanjut_render_14des.sh   (2 pekerja paralel, 2 inti CPU)
# Selesai bila tiap folder punya _kerja/susun_log.txt dengan baris "selesai" dan final.mp4 lebih baru dari susun_ulang.json.
cd "$(dirname "$0")/.." || exit 1
SEMUA="2026-12-12_pt-09-laila-di-telepon 2026-12-13_m2-01-siaran-belum-disiarkan 2026-12-14_m2-02-tamu-jam-satu
2026-12-14_m2-03-nomor-seri-sama 2026-12-14_m2-04-siaran-besok 2026-12-15_m2-05-gantungan-kentongan 2026-12-15_m2-06-penyiar-cilik
2026-12-16_m2-07-yang-menggantikan 2026-12-17_m2-08-siaran-tanpa-jeda 2026-12-17_m2-09-pendengar-terakhir"
K=/tmp/lanjut14; mkdir -p $K

render_ok() {  # final.mp4 baru & utuh (bukan render 10 Des, bukan file terpotong)
  local d=antrean/$1
  [ -f $d/_kerja/pecah_ok ] && [ -f $d/final.mp4 ] && [ $d/final.mp4 -nt $d/_kerja/pecah_ok ] || return 1
  local dur; dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $d/final.mp4 2>/dev/null)
  [ -n "$dur" ] && python3 -c "import sys; sys.exit(0 if float('$dur') > 30 else 1)"
}
selesai() { render_ok $1 && grep -q "^selesai v2" antrean/$1/_kerja/susun_log.txt 2>/dev/null; }

kerjakan() {
  local n=$1 d=antrean/$1 L=antrean/$1/_kerja/susun_log.txt
  mkdir -p $d/_kerja
  {
    echo "== $n $(date +%H:%M:%S) lanjut"
    grep -q '"susun_ulang"' $d/linimasa.json || python3 scripts/susun_ulang.py $d
    if ! render_ok $n; then
      if [ ! -f $d/_kerja/pecah_ok ]; then   # putaran 2: bidikan <= 2,5 dtk + cahaya sampul lulus C3/C4/C6, SEBELUM render
        grep -q pecah_bidikan $d/linimasa.json || { python3 studio-aset/cetakan-horor/mesin.py $d --hitung-saja | tail -1; python3 scripts/pecah_bidikan.py $d; }
        python3 scripts/setel_sampul.py $d && touch $d/_kerja/pecah_ok
      fi
      python3 studio-aset/cetakan-horor/mesin.py $d 2>&1 | grep -vE "^frame [0-9]+/"
    fi
    python3 scripts/sampul.py $d
    python3 scripts/cek_standar.py $d --suntingan | tail -14
    python3 scripts/cek_mulus.py $d | tee $K/mulus_$n.txt
    python3 scripts/cek_video.py $d
    render_ok $n && ! grep -q "TIDAK LULUS" $K/mulus_$n.txt && echo "selesai v2 $(date +%H:%M:%S)"
  } >> $L 2>&1
}

pekerja() {
  for n in $SEMUA; do
    selesai $n && continue
    pgrep -f "mesin.py antrean/$n" >/dev/null && continue          # masih dirender proses lain
    mkdir $K/kunci_$n 2>/dev/null || continue
    kerjakan $n
    echo "$n $(selesai $n && echo SELESAI || echo BELUM)" >> $K/ringkas.txt
  done
}

pekerja A & pekerja B & wait
for n in $SEMUA; do printf "%-45s %s\n" $n "$(selesai $n && echo SELESAI || echo BELUM)"; done
