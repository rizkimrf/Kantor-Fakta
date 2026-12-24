"""Bungkus pemasang laptop menjadi satu zip: python alat/laptop/bungkus.py <zip keluaran> <folder bingkai acuan K07>  (gambar acuan dengan KERTAS_CACHE kosong: gudang sprite lama bisa menyimpan bentuk dari kode sebelumnya)"""
import sys, json, shutil, tarfile, tempfile, zipfile
from pathlib import Path
R = Path(__file__).resolve().parents[2]; S = Path(__file__).resolve().parent; V = 'laporan/2026-12-24/kerja/v5/k07'; NAMA = 'Radio Kentongan Uji Laptop'
isi = [R / 'data/suara_tokoh.json', R / 'scripts/suasana.py', R / 'studio-aset/tokoh-kentongan.js', R / 'studio-aset/tokoh-kentongan-alt.js', *sorted((R / 'aset/font').glob('*')), *sorted((R / 'studio-aset/kertas').glob('*.py')),
       *[R / 'studio-aset/cetakan-horor' / n for n in ('mesin.py', 'cetakan.html', 'noir.js', 'rumah.js')], *[R / V / n for n in ('adegan.py', 'linimasa.json', 'naskah_suara.txt', 'status.json', 'audio/narasi.mp3', 'audio/waktu_kata.json')]]
with tempfile.TemporaryDirectory() as t:
    D = Path(t) / NAMA; shutil.copytree(S / 'isi', D / 'isi'); [shutil.copy(S / n, D / n) for n in ('MULAI.bat', 'BACA DULU.txt')]
    with tarfile.open(D / 'isi/mesin.tgz', 'w:gz') as z: [z.add(p, p.relative_to(R)) for p in isi]
    A = D / 'isi/acuan'; A.mkdir(); ren = json.loads((R / V / '_kerja/rencana.json').read_text())
    for s in ren['seg']: f = f"f{int((s['a'] + .4 * (min(s['b'], ren['dur']) - s['a'])) * ren['fps']):05d}.jpg"; shutil.copy(Path(sys.argv[2]) / f, A / f)
    (A / 'video.json').write_text(json.dumps({'bentuk': [1080, 1920, f"{ren['fps']}/1"], 'durasi': ren['dur']}))
    with zipfile.ZipFile(sys.argv[1], 'w', zipfile.ZIP_DEFLATED) as z: [z.write(p, p.relative_to(t)) for p in sorted(D.rglob('*')) if p.is_file()]
