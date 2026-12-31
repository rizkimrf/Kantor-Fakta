"""Kemiripan gambar pertama dengan semua pembuka yang pernah dipakai (evaluasi 1 Jan 2027: 5 cerita dengan kemiripan >= 0,70 semuanya sepi di luar YouTube).
python3 alat/pembuka.py cek <gambar|video> [kode]      lulus kalau < 0,70 terhadap semua pembuka lain
python3 alat/pembuka.py simpan <kode> <gambar|video>   catat pembuka baru (sesudah paketnya dikirim)"""
import sys
from pathlib import Path
import cv2, numpy as np
D = Path(__file__).resolve().parents[1] / 'data/pembuka'; BATAS = .70
def kecil(p):
    g = cv2.VideoCapture(str(p)).read()[1] if str(p).endswith('.mp4') else cv2.imread(str(p))
    return cv2.resize(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), (36, 64), interpolation=cv2.INTER_AREA)
def pola(g): g = g.astype(float)[4:46]; return (g - g.mean()) / g.std()   # bagian atas saja: teks di bawah tidak dihitung
def terdekat(p, kode=None):
    a = pola(kecil(p)); return sorted(((float((a * pola(cv2.imread(str(q), 0))).mean()), q.stem) for q in D.glob('*.png') if q.stem != kode), reverse=True)
if __name__ == '__main__':
    if sys.argv[1] == 'simpan': D.mkdir(exist_ok=True); cv2.imwrite(str(D / f'{sys.argv[2]}.png'), kecil(sys.argv[3])); sys.exit(print('dicatat', sys.argv[2]))
    t = terdekat(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None); print('LULUS' if t[0][0] < BATAS else 'TIDAK LULUS', '· paling mirip:', ', '.join(f'{k} {v:.2f}' for v, k in t[:3])); sys.exit(t[0][0] >= BATAS)
