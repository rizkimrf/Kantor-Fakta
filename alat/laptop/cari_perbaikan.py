"""Cari bingkai yang berubah antara render lama (yang sudah ada di laptop Bos) dan render baru, supaya laptop hanya menggambar ulang bagian itu.
python alat/laptop/cari_perbaikan.py "Cerita 8 - Sebentar" laporan/.../c08 <folder bingkai lama> <folder bingkai baru>
Hasil: <folder>/_kerja/perbaikan.json {dari: sidik paket lama, rentang: [[bingkai awal, bingkai akhir], ...]}; ikut dibungkus oleh bungkus_cerita.py. Panjang video harus sama."""
import sys, json, cv2
from pathlib import Path
from multiprocessing import Pool
R = Path(__file__).resolve().parents[2]; judul, F, A, B = sys.argv[1], (R / sys.argv[2]).resolve(), Path(sys.argv[3]), Path(sys.argv[4])
def beda(n):
    if (A / n).stat().st_ino == (B / n).stat().st_ino: return 0.0
    d = cv2.absdiff(cv2.blur(cv2.imread(str(A / n)), (3, 3)), cv2.blur(cv2.imread(str(B / n)), (3, 3))).max(axis=2); return float((d > 8).mean() * 100)
if __name__ == '__main__':
    N = sorted(p.name for p in B.glob('f*.jpg')); assert N == sorted(p.name for p in A.glob('f*.jpg')), 'panjang videonya berubah: kirim sebagai cerita utuh'
    with Pool(2) as P: q = P.map(beda, N, 32)
    ubah = [i for i, x in enumerate(q) if x > .004]; rt = []
    for i in ubah:
        if rt and i - rt[-1][1] <= 12: rt[-1][1] = i
        else: rt.append([i, i])
    rt = [[max(0, a - 2), min(len(N) - 1, z + 2)] for a, z in rt]; riw = json.loads((R / 'alat/laptop/riwayat_bungkus.json').read_text()).get(judul, [])
    (F / '_kerja/perbaikan.json').write_text(json.dumps(dict(dari=[k['sidik'] for k in riw][::-1], rentang=rt))); print(f'{sum(z - a + 1 for a, z in rt)} dari {len(N)} bingkai berubah:', ', '.join(f'{a / 60:.1f}-{z / 60:.1f}' for a, z in rt))
