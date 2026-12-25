"""CEK.bat: periksa ulang semua video yang ada di HASIL, bingkai demi bingkai, tanpa membuat ulang (Bos 26 Des 00.50). Tidak mengubah videonya."""
import subprocess, tarfile
from umum import *
_k = kunci_tunggal(); cat = baca(CATATAN, {}); benar, salah = [], []
bahan = {p.stem: p for p in BAHAN.glob('*.tgz')}
for p in ARSIP.glob('*/keterangan.json'):
    if (k := baca(p)) and k.get('sidik'): bahan.setdefault(k['sidik'][:12], p.with_name('bahan.tgz'))
for h in sorted(p for p in HASIL.iterdir() if p.is_dir() and (p / f'{p.name}.mp4').exists()):
    j, v = h.name, h / f'{h.name}.mp4'; print(f'\n{j}')
    s = next((sd for sd, c in reversed(list(cat.items())) if isinstance(c, dict) and c.get('judul') == j and c.get('video') and c['video'] == sidik(v)), None)
    if not s: salah.append(f'{j}: berkas videonya bukan yang dulu lulus (terpotong, tertimpa, atau diubah)'); print('   TIDAK LULUS: berkas videonya berbeda dari yang dulu lulus. Klik ANTREAN.bat.'); continue
    t, w = MESIN / 'histori' / f'{s[:12]}.tar', KERJA / f'cek_{s[:12]}'; shutil.rmtree(w, ignore_errors=True)
    if not t.exists() or s[:12] not in bahan: benar.append(j); print('   LULUS: berkasnya masih sama persis dengan yang dulu lulus. (Gambar per bingkainya sudah tidak disimpan, jadi tidak dibandingkan lagi.)'); continue
    try:
        w.mkdir(parents=True); print('   Mengambil gambar dari histori ...')
        with tarfile.open(bahan[s[:12]]) as z: z.extractall(w, filter='data')
        b, c = w / 'b', w / 'cerita'; b.mkdir()
        with tarfile.open(t) as z: z.extractall(b, filter='data')
        shutil.copyfile(v, c / 'final.mp4'); (c / '_kerja').mkdir(exist_ok=True); env = dict(os.environ, KERTAS_CACHE=str(w / 'gudang')); (w / 'gudang').mkdir()
        if (b / 'rencana.json').exists(): shutil.move(b / 'rencana.json', c / '_kerja/rencana.json')
        else: print('   Menyiapkan daftar adegan ...'); subprocess.run([sys.executable, str(w / 'kantor/studio-aset/cetakan-horor/mesin.py'), str(c), '--cek', '0'], env=env, check=True, capture_output=True)
        print('   Memeriksa satu per satu ...'); q = w / 'kantor/scripts/cek_bingkai.py'; p = subprocess.run([sys.executable, str(q if q.exists() else MESIN / 'cek_bingkai.py'), str(c), '--bingkai', str(b), '--lembar', str(w / 'periksa.jpg')], env=env, capture_output=True, text=True); [print('   ' + x) for x in (p.stdout.strip() or p.stderr.strip()[-300:]).splitlines()]
        (w / 'periksa.jpg').exists() and salin(w / 'periksa.jpg', h / f'{j} periksa.jpg'); (benar if p.returncode == 0 else salah).append(j)
    except (OSError, subprocess.CalledProcessError, tarfile.TarError) as e: salah.append(f'{j}: {str(e)[:120]}'); print(f'   GAGAL DIPERIKSA: {str(e)[:120]}')
    shutil.rmtree(w, ignore_errors=True)
print(f'\nAMAN: {len(benar)}. BERMASALAH: {len(salah)}.'); [print('  - ' + x) for x in salah]
if salah: print('Foto layar ini lalu kirim ke Ken.')
sys.exit(2 if salah else 0)
