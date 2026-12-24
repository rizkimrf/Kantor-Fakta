"""Bandingkan gambar buatan laptop dengan gambar asli K07, lalu tulis laporan singkat."""
import sys, json, subprocess
from pathlib import Path
import cv2, numpy as np
acu, buat, vid, lap, lama, n, inti, ram = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4]), int(sys.argv[5]), *sys.argv[6:9]
buruk, jml = [], 0
for f in sorted(acu.glob('f*.jpg')):
    a, b = cv2.imread(str(f)), cv2.imread(str(buat / f.name)); jml += 1
    if b is None or a.shape != b.shape: buruk.append((f.name, 'tidak ada / ukuran beda')); continue
    p = float((cv2.absdiff(a, b).max(2) > 12).mean() * 100)
    if p > .2: buruk.append((f.name, f'{p:.2f}% titik berbeda'))
q = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration', '-of', 'json', vid], capture_output=True, text=True).stdout)
v = next(s for s in q['streams'] if s['codec_type'] == 'video'); suara = any(s['codec_type'] == 'audio' for s in q['streams'])
dasar = json.loads((acu / 'video.json').read_text()); dur = float(q['format']['duration']); sama_v = [v['width'], v['height'], v['r_frame_rate']] == dasar['bentuk'] and abs(dur - dasar['durasi']) < .1 and suara
ok = jml > 0 and not buruk and sama_v
t = ['HASIL: ' + ('SAMA dengan yang asli' if ok else 'ADA YANG BERBEDA'), f'Gambar dicocokkan: {jml}, berbeda: {len(buruk)}', f'Video: {v["width"]}x{v["height"]}, {v["r_frame_rate"]} gambar per detik, {dur:.1f} detik, suara {"ada" if suara else "TIDAK ADA"}',
     f'Lama membuat: {lama // 60} menit {lama % 60} detik', f'Laptop: {inti} inti terbaca, {ram} MB RAM bebas, {n} pekerja']
t += [f'- {a}: {b}' for a, b in buruk]; lap.write_text('\r\n'.join(t) + '\r\n', encoding='utf-8'); sys.exit(0 if ok else 3)
