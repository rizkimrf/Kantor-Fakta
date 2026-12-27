"""BERSIHKAN.bat (Bos 27 Des 18.45): hapus sisa kerja di dalam Ubuntu supaya drive C lega. Hanya menyentuh berkas buatan program ini dan unduhan pemasangan. CERITA, HASIL, ARSIP, histori, dan bahan tidak disentuh."""
import subprocess
from umum import *
_k = kunci_tunggal(); cat = baca(CATATAN, {}); selesai = lambda s: cat.get(s, {}).get('status') == 'selesai'
def besar(p):
    if not p.exists(): return 0
    r = subprocess.run(['du', '-sxB1', str(p)], capture_output=True, text=True); return int(r.stdout.split()[0]) if r.stdout.strip() else 0
gb = lambda n: f'{n / 1e9:.2f}'.replace('.', ',') + ' GB'
# cerita yang belum jadi masih butuh gambarnya: jangan dihapus
simpan = {}
for p in CERITA.glob('*/keterangan.json'):
    k = baca(p) or {}
    if k.get('sidik') and not selesai(k['sidik']): simpan.update({s[:12]: k.get('judul', p.parent.name) for s in (k['sidik'], *k.get('video_sama', []))})
SISA = [(p, 'sisa kerja render') for p in sorted(KERJA.iterdir()) if p.name not in simpan] + [(RUMAH / 'kantor', 'program percobaan pertama'), (RUMAH / 'gudang', 'gambar percobaan pertama'), (Path('/tmp/bingkai_kertas'), 'gambar percobaan pertama'), (Path('/tmp/kertas_cache'), 'gambar percobaan pertama'), (Path('/root/.cache/pip'), 'unduhan pemasangan'), (Path('/var/cache/apt/archives'), 'unduhan pemasangan')]
SISA = [(p, n, b) for p, n in SISA if (b := besar(p)) > 1e6]; total = sum(b for *_, b in SISA)
print(f'Isi Ubuntu seluruhnya: {gb(besar(Path("/")))}\n')
for q in sorted(KERJA.iterdir()):
    if q.name in simpan: print(f'DISIMPAN  {gb(besar(q)):>9}  {simpan[q.name]} (belum selesai)')
for p, n, b in SISA: print(f'DIHAPUS   {gb(b):>9}  {n}: {p}')
if not SISA: print('Tidak ada sisa yang perlu dihapus.')
for p, n, _ in SISA:
    if p == Path('/var/cache/apt/archives'): subprocess.run(['apt-get', 'clean'], check=False)
    else: shutil.rmtree(p, ignore_errors=True) if p.is_dir() else p.unlink(missing_ok=True)
sisa = sum(besar(p) for p, *_ in SISA); print(f'\nTerhapus di Ubuntu: {gb(total - sisa)}. Isi Ubuntu sekarang: {gb(besar(Path("/")))}')
subprocess.run(['sync']); subprocess.run(['fstrim', '/'], capture_output=True)
