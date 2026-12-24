"""Simpan video, sampul, dan bahan tiap cerita yang sudah jadi ke folder ARSIP, lalu cocokkan salinannya. Tidak menghapus apa pun di HASIL."""
from umum import *
_k = kunci_tunggal(); cat, ars = baca(CATATAN, {}), terarsip(); aman, belum = [], []
for h in sorted(p for p in HASIL.iterdir() if p.is_dir() and any(p.iterdir())):
    j = h.name; v, s = h / f'{j}.mp4', h / f'{j} sampul.jpg'; calon = [(sd, c) for sd, c in cat.items() if c.get('judul') == j and c.get('status') == 'selesai' and v.exists() and c['video'] == sidik(v)]
    if not calon or not s.exists(): belum.append((j, 'belum selesai dibuat, atau berkasnya diubah')); continue
    sd, c = calon[-1]
    if sd in ars: aman.append(j); continue
    b, ket = BAHAN / f'{sd[:12]}.tgz', baca(BAHAN / f'{sd[:12]}.json')
    try:
        if not ket or not b.exists() or sidik(b) != sd: raise OSError('bahan ceritanya tidak ditemukan')
        nama = j; n = 2
        while (ARSIP / nama).exists(): nama = f'{j} v{n}'; n += 1
        t = ARSIP / f'{nama}.sebagian'; shutil.rmtree(t, ignore_errors=True); t.mkdir(); salin(v, t / f'{j}.mp4'); salin(s, t / f'{j} sampul.jpg'); salin(b, t / 'bahan.tgz'); cap = ket.pop('caption', '')
        if cap: (t / 'caption.txt').write_text(cap, encoding='utf-8')
        tulis(t / 'keterangan.json', dict(ket, diarsip=kini(), video=c['video'])); os.replace(t, ARSIP / nama); b.unlink(); (BAHAN / f'{sd[:12]}.json').unlink(); aman.append(j); print(f'Diarsipkan: {nama}')
    except OSError as e: belum.append((j, str(e)))
b = [k for p in sorted(ARSIP.glob('*/keterangan.json')) if (k := baca(p))]
(ARSIP / 'DAFTAR.txt').write_text(f'{len(b)} cerita di arsip\r\n' + ''.join(f'{k["judul"]} | {k["durasi"]:.0f} detik | diarsipkan {k.get("diarsip", "-")}\r\n' for k in b), encoding='utf-8')
print(); print('BOLEH DIHAPUS dari folder HASIL:' if aman else 'Belum ada yang boleh dihapus dari folder HASIL.'); [print('  - ' + j) for j in aman]
if belum: print('\nJANGAN DIHAPUS DULU:'); [print(f'  - {j}: {a}') for j, a in belum]
sys.exit(2 if belum else 0)
