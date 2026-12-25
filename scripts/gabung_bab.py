"""Satukan suara per bab video panjang jadi satu folder cerita (tanpa rekam ulang, tanpa kredit).
python scripts/gabung_bab.py <folder induk berisi bab01..babNN> [nama folder hasil, bawaan: jadi]
Hasil: <induk>/<jadi>/naskah_suara.txt, audio/narasi.mp3, audio/waktu_kata.json; status.json memuat baris pertama tiap bab."""
import json, subprocess, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve(); J = R / (sys.argv[2] if len(sys.argv) > 2 else 'jadi'); (J / 'audio').mkdir(parents=True, exist_ok=True); SR = 44100; naskah, kata, pcm, bab, t = [], [], [], [], 0.0
for b in sorted(R.glob('bab[0-9][0-9]')):
    bab.append(len(naskah)); naskah += [q.strip() for q in (b / 'naskah_suara.txt').read_text().splitlines() if q.strip()]
    x = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(b / 'audio/narasi.mp3'), '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout; pcm.append(x); d = json.loads((b / 'audio/waktu_kata.json').read_text())
    kata += [{**w, 'mulai': round(w['mulai'] + t, 3), 'selesai': round(w['selesai'] + t, 3)} for w in d['kata']]; t += len(x) / 2 / SR
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '192k', str(J / 'audio/narasi.mp3')], input=b''.join(pcm), check=True)
(J / 'naskah_suara.txt').write_text('\n'.join(naskah) + '\n'); (J / 'audio/waktu_kata.json').write_text(json.dumps(dict(kata=kata), ensure_ascii=False)); s = J / 'status.json'; o = json.loads(s.read_text()) if s.exists() else {}; o.update(playlist='satu-kasus', bab=bab); s.write_text(json.dumps(o, ensure_ascii=False, indent=1)); print(len(naskah), 'baris', len(kata), 'kata', round(t, 1), 'detik; bab mulai di baris', bab)
