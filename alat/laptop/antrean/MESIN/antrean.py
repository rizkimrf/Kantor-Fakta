"""Kerjakan semua cerita di folder CERITA satu per satu. Aman dihentikan kapan saja: klik lagi, yang sudah jadi dilewati, yang terputus dilanjutkan."""
import subprocess, tarfile, time
from umum import *
_k = kunci_tunggal(); subprocess.run(['pkill', '-9', '-f', str(KERJA) + '/'], check=False)   # sisa proses dari jendela yang ditutup
def pekerja():
    inti = os.cpu_count(); ram = int(next(l for l in open('/proc/meminfo') if l.startswith('MemAvailable')).split()[1]) // 1024
    return max(1, min(inti - 2 if inti > 3 else inti, (ram - 900) // 800, 8))
def periksa(v, k):
    q = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration', '-of', 'json', str(v)], capture_output=True, text=True).stdout or '{}')
    g = next((s for s in q.get('streams', []) if s['codec_type'] == 'video'), None); uji = os.environ.get('KERTAS_UJI'); d = int(uji) / k['fps'] if uji else k['durasi']
    if not g: raise RuntimeError('video tidak terbaca')
    if [g['width'], g['height']] != k['ukuran'] or abs(float(q['format']['duration']) - d) > .15: raise RuntimeError(f'ukuran atau panjang video salah ({g["width"]}x{g["height"]}, {q["format"]["duration"]} detik)')
    if not any(s['codec_type'] == 'audio' for s in q['streams']): raise RuntimeError('video tidak bersuara')
RIWAYAT = AKAR / 'RIWAYAT.txt'
def lama(d): d = int(round(d)); return (f'{d // 3600} jam ' if d >= 3600 else '') + (f'{d % 3600 // 60} menit ' if d >= 60 else '') + f'{d % 60} detik'
def tulis_riwayat(t):                                           # tampil di jendela dan tersimpan di RIWAYAT.txt
    print('   ' + t)
    try:
        with open(RIWAYAT, 'a', encoding='utf-8', newline='') as f: f.write(t + '\r\n')
    except OSError: pass
JEDA = 5                                                         # detik antara dua baris riwayat
def jalankan(perintah, env, log, bingkai=None, nf=0):
    """Baris riwayat (permintaan Bos 24 Des): 0350/4818 - 0,12 detik per gambar - selesai dalam 9 menit 40 detik (perkiraan sampai ceritanya jadi)."""
    hitung = lambda: sum(1 for _ in bingkai.glob('f*.jpg'))
    n0 = na = hitung() if bingkai else 0; mulai = ta = time.time(); tahap = ''; lj = baca(CATATAN, {}).get('laju', {}); rakit = lj.get('rakit', .02) + lj.get('periksa', .02)   # perkiraan ikut menghitung perakitan dan pemeriksaan
    with open(log, 'a') as f:
        p = subprocess.Popen(perintah, env=env, stdout=f, stderr=f); hidup = True
        while hidup:
            hidup = p.poll() is None; time.sleep(.5 if hidup else 0)
            if not bingkai or p.returncode: continue
            n = hitung(); t = time.time(); s = tahap if not hidup else 'siap' if n <= n0 and n < nf else 'gambar' if n < nf else 'rakit'
            if s == 'siap' and tahap != s: print('   Menyiapkan suara dan ruangan (beberapa menit, layar diam itu wajar) ...')
            if s != 'siap' and tahap in ('', 'siap'): mulai = ta = t; na = n; print(f'   Menggambar {nf} gambar' + (f', {n0} sudah ada dari sebelumnya:' if n0 else ':'))
            if s != 'siap' and n > na and (t - ta >= JEDA or n >= nf):
                rata = (t - mulai) / max(1, n - n0); laju = (t - ta) / (n - na) if n - na >= 10 else rata; sisa = (nf - n) * (rata if n - n0 > 60 else laju) + nf * rakit
                print(f'   {n:0{len(str(nf))}d}/{nf} - {laju:.2f} detik per gambar - selesai dalam {lama(sisa)}'.replace('.', ',')); na, ta = n, t
            if s == 'rakit' and tahap != s: tulis_riwayat(f'Semua gambar selesai dalam {lama(t - mulai)}'); print('   Merakit video ...'); ta = t; tr = t
            tahap = s
    if p.returncode: raise RuntimeError('mesin berhenti:\n      ' + '\n      '.join(Path(log).read_text(errors='replace').strip().splitlines()[-6:]))
    if bingkai: d = time.time() - tr; tulis_riwayat(f'Video selesai dirakit dalam {lama(d)}'); catat('laju', rakit=round(d / nf, 5))
def mutu(w, c, b, env, k, sampul_saja=False):
    """pemeriksaan yang sama persis dengan di Claude Code: scripts/periksa_akhir.py ikut di dalam bahan cerita. Tidak lulus = tidak masuk HASIL."""
    print('   Memeriksa sampul ...' if sampul_saja else '   Memeriksa mutu, sama dengan di Claude (1-3 menit) ...'); t0 = time.time(); p = subprocess.run([sys.executable, str(w / 'kantor/scripts/periksa_akhir.py'), str(c), '--bingkai', str(b), '--sampul', str(w / 'sampul.jpg')] + ['--hanya-sampul'] * sampul_saja, env=env, capture_output=True, text=True)
    [tulis_riwayat(t) for t in p.stdout.strip().splitlines()]; sampul_saja or catat('laju', periksa=round((time.time() - t0) / k['bingkai'], 5))
    if p.returncode:
        [tulis_riwayat(t) for t in p.stderr.strip().splitlines()[-3:]]
        if sampul_saja: shutil.rmtree(w, ignore_errors=True); raise RuntimeError('sampul baru tidak lulus pemeriksaan, jadi sampul lama tidak diganti.')
        g = MESIN / 'gagal'; g.mkdir(exist_ok=True); salin(c / 'final.mp4', g / f'{k["judul"]}.mp4'); (w / 'sampul.jpg').exists() and salin(w / 'sampul.jpg', g / f'{k["judul"]} sampul.jpg'); shutil.rmtree(w, ignore_errors=True); raise RuntimeError('tidak lulus pemeriksaan, jadi videonya tidak dimasukkan ke HASIL. Videonya tersimpan di MESIN\\gagal. Foto layar ini lalu kirim ke Ken SEBELUM klik ANTREAN lagi.')
def periksa_bingkai(w, c, b, env, k, log, nf):
    """Bos 26 Des 00.50: laptop memeriksa sendiri SEMUA gambar dan SEMUA bingkai video (hilang, rusak, kosong, nyasar, membeku, tersendat). Yang salah digambar atau dirakit ulang sendiri satu kali; kalau tetap salah, videonya tidak masuk HASIL."""
    skrip = w / 'kantor/scripts/cek_bingkai.py'; skrip = skrip if skrip.exists() else MESIN / 'cek_bingkai.py'   # cerita lama belum membawa pemeriksanya
    if not skrip.exists() or os.environ.get('KERTAS_UJI'): return
    for coba in (1, 2):
        print(f'   Memeriksa {nf} gambar dan video satu per satu ...'); p = subprocess.run([sys.executable, str(skrip), str(c), '--bingkai', str(b), '--lembar', str(w / 'periksa.jpg')], env=env, capture_output=True, text=True); [tulis_riwayat(t) for t in p.stdout.strip().splitlines()]
        if p.returncode == 0: return
        q = baca(c / '_kerja/bingkai.json', {}); r = q.get('rusak', [])
        if coba == 2 or not q: break
        [(b / f'f{f:05d}.jpg').unlink(missing_ok=True) for f in r]; (c / '_kerja/bingkai.json').unlink(missing_ok=True); tulis_riwayat(f'Diperbaiki sendiri: {len(r)} gambar digambar ulang, video dirakit ulang'); jalankan([sys.executable, str(w / 'kantor/studio-aset/cetakan-horor/mesin.py'), str(c)], env, log, b, nf); periksa(c / 'final.mp4', k)
    if p.stderr.strip() and not p.stdout.strip(): [tulis_riwayat(t) for t in p.stderr.strip().splitlines()[-3:]]
    g = MESIN / 'gagal'; g.mkdir(exist_ok=True); salin(c / 'final.mp4', g / f'{k["judul"]}.mp4'); (w / 'periksa.jpg').exists() and salin(w / 'periksa.jpg', g / f'{k["judul"]} periksa.jpg'); shutil.rmtree(w, ignore_errors=True); raise RuntimeError('tetap salah sesudah diperbaiki sendiri, jadi videonya tidak dimasukkan ke HASIL. Foto layar ini lalu kirim ke Ken.')
def video_jadi(k):
    """cerita yang hanya berganti sampul: sidik bahan lamanya kalau videonya masih ada di HASIL dan sama persis dengan yang dulu lulus"""
    c, v = baca(CATATAN, {}), HASIL / k['judul'] / f'{k["judul"]}.mp4'; return next((s for s in k.get('video_sama', []) if v.exists() and c.get(s, {}).get('status') == 'selesai' and c[s].get('video') == sidik(v)), None)
HISTORI, SIMPAN = MESIN / 'histori', 6                            # gambar per bingkai dari cerita yang sudah jadi: 1 berkas (±1,3 GB) per cerita, 6 terbaru
def simpan_histori(sd, k, b, c):
    """Bos 25 Des 12.17: "frame by frame nya ada di laptop, jadi kalau ada yang salah tinggal render yang salah". Gagal menyimpan tidak menggagalkan ceritanya."""
    try:
        HISTORI.mkdir(exist_ok=True); perlu = sum(p.stat().st_size for p in b.glob('f*.jpg')); lama_ = sorted(HISTORI.glob('*.tar'), key=lambda p: p.stat().st_mtime)
        for p in HISTORI.glob('*.sebagian'): p.unlink()
        while lama_ and (len(lama_) >= SIMPAN or shutil.disk_usage(AKAR).free < perlu + 6e9): lama_.pop(0).unlink()
        if shutil.disk_usage(AKAR).free < perlu + 3e9: tulis_riwayat('Histori gambar tidak disimpan: ruang kosong di drive ini kurang.'); return
        print('   Menyimpan histori gambar ...'); t = HISTORI / f'{sd[:12]}.sebagian'
        with tarfile.open(t, 'w', bufsize=1 << 20) as z: [z.add(p, p.name) for p in sorted(b.glob('f*.jpg'))]; z.add(c / '_kerja/rencana.json', 'rencana.json')
        os.replace(t, HISTORI / f'{sd[:12]}.tar'); catat(sd, histori=k['bingkai'])
        for q in (k.get('perbaikan') or {}).get('dari', []): (HISTORI / f'{q[:12]}.tar').unlink(missing_ok=True)   # versi lamanya sudah diganti yang baru
    except OSError as e: tulis_riwayat(f'Histori gambar tidak tersimpan ({e}). Ceritanya tetap jadi.')
def pasang_histori(k, w, b):
    """paket perbaikan: ambil gambar versi lama dari histori, buang hanya detik yang salah; sisanya tidak digambar lagi. (Mengambil dari video jadi pernah dicoba 25 Des: gambarnya sudah dikompres, bedanya melewati batas pemeriksaan.)"""
    pb, tanda = k.get('perbaikan'), w / '.histori'
    if not pb or tanda.exists(): return
    nf = k['bingkai']; utuh = lambda: sum(1 for _ in b.glob('f*.jpg')) == nf
    for sd in pb['dari']:
        t = HISTORI / f'{sd[:12]}.tar'
        if t.exists():
            print('   Mengambil histori gambar ...')
            try:
                with tarfile.open(t) as z: z.extractall(b, filter='data'); (b / 'rencana.json').unlink(missing_ok=True)
            except (OSError, tarfile.TarError): pass
        if utuh(): break
        shutil.rmtree(b); b.mkdir()
    else: tulis_riwayat('Histori gambarnya tidak ada, jadi semuanya digambar dari awal.'); tanda.touch(); return
    for a, z in pb['rentang']: [(b / f'f{f:05d}.jpg').unlink(missing_ok=True) for f in range(a, z + 1)]
    tanda.touch(); tulis_riwayat(f'Perbaikan: hanya {sum(z - a + 1 for a, z in pb["rentang"])} dari {nf} gambar yang digambar ulang')
def kerjakan(d, k):
    judul, sd = k['judul'], k['sidik']; w = KERJA / sd[:12]; mulai = time.time(); log = MESIN / 'log.txt'
    perlu = max(5e9, k['bingkai'] * 5.2e5 + 2e9)                  # video panjang: 30 ribu gambar
    if not (w / 'video.ok').exists() and shutil.disk_usage(KERJA).free + sum(p.stat().st_size for p in (w / 'bingkai').rglob('f*.jpg')) < perlu: raise RuntimeError(f'ruang kosong di drive C kurang dari {perlu / 1e9:.0f} GB')
    if shutil.disk_usage(AKAR).free < 1e9: raise RuntimeError('ruang kosong di drive ini kurang dari 1 GB')
    if not (w / '.siap').exists():
        shutil.rmtree(w, ignore_errors=True); w.mkdir(parents=True)
        with tarfile.open(d / 'bahan.tgz') as t: t.extractall(w, filter='data')
        (w / '.siap').touch()
    else: print('   Melanjutkan pekerjaan yang terputus.')
    n = pekerja(); env = dict(os.environ, KERTAS_LANJUT='1', KERTAS_PEKERJA=str(n), KERTAS_CACHE=str(w / 'gudang'), KERTAS_BINGKAI=str(w / 'bingkai')); (w / 'gudang').mkdir(exist_ok=True); py, mesin = sys.executable, w / 'kantor/studio-aset'; c = w / 'cerita'; b = w / 'bingkai' / f'{w.name}_cerita'; b.mkdir(parents=True, exist_ok=True)
    log.write_text(f'{judul} {kini()} {n} pekerja\n')
    nf = min(k['bingkai'], int(os.environ.get('KERTAS_UJI', 10 ** 9))); lama_ = video_jadi(k)
    if lama_: tulis_riwayat(f'{judul} - sampul baru {kini()}'); print('   Videonya sudah jadi dan tidak berubah. Hanya sampulnya yang dibuat ulang (kurang dari 2 menit).'); (c / '_kerja').mkdir(exist_ok=True); tulis(c / '_kerja/rencana.json', dict(fps=k['fps'], nf=1, seg=[], cap=[], mulut=[]))
    elif not (w / 'video.ok').exists(): tulis_riwayat(f'{judul} - mulai {kini()} - {n} pekerja'); pasang_histori(k, w, b); jalankan([py, str(mesin / 'cetakan-horor/mesin.py'), str(c)], env, log, b, nf); periksa(c / 'final.mp4', k); (w / 'video.ok').touch()
    lama_ or periksa_bingkai(w, c, b, env, k, log, nf)
    print('   Membuat sampul ...'); jalankan([py, str(mesin / 'kertas/gambar.py'), str(c), str(c / '_kerja/rencana.json'), str(w), '--sampul', str(w / 'sampul.jpg')], env, log)
    if lama_ or not os.environ.get('KERTAS_UJI'): mutu(w, c, b, env, k, bool(lama_))
    h = HASIL / judul; h.mkdir(exist_ok=True); lama_ or salin(c / 'final.mp4', h / f'{judul}.mp4'); salin(w / 'sampul.jpg', h / f'{judul} sampul.jpg'); (w / 'periksa.jpg').exists() and salin(w / 'periksa.jpg', h / f'{judul} periksa.jpg')
    (d / 'subtitle.srt').exists() and salin(d / 'subtitle.srt', h / f'{judul} subtitle.srt')
    salin(d / 'bahan.tgz', BAHAN / f'{sd[:12]}.tgz'); tulis(BAHAN / f'{sd[:12]}.json', dict(k, caption=(d / 'caption.txt').read_text(encoding='utf-8') if (d / 'caption.txt').exists() else ''))
    catat(sd, judul=judul, status='selesai', waktu=kini(), video=sidik(h / f'{judul}.mp4'), sampul=sidik(h / f'{judul} sampul.jpg')); lama_ or os.environ.get('KERTAS_UJI') or simpan_histori(sd, k, b, c); shutil.rmtree(w, ignore_errors=True)
    if lama_: catat(lama_, status='sampul diganti'); [(BAHAN / f'{lama_[:12]}{e}').unlink(missing_ok=True) for e in ('.tgz', '.json')]
    tulis_riwayat(f'SELESAI: {judul} dalam {lama(time.time() - mulai)}'); tulis_riwayat('')
daftar = []
for d in sorted(p for p in CERITA.iterdir() if p.is_dir()):
    k = baca(d / 'keterangan.json')
    if k and not k.get('periksa'): print(f'DILEWATI  {d.name}: cerita lama, sudah selesai.')
    elif k and (d / 'bahan.tgz').exists(): daftar.append((d, k))
    else: print(f'DILEWATI  {d.name}: berkas ceritanya tidak lengkap.')
if not daftar: print('Belum ada cerita baru di folder CERITA.'); sys.exit(0)
print(f'Ada {len(daftar)} cerita di antrean.\n'); ars = terarsip(); gagal, jadi = [], 0
for i, (d, k) in enumerate(daftar, 1):
    print(f'[{i}/{len(daftar)}] {k["judul"]}'); h = HASIL / k['judul']; c = baca(CATATAN, {}).get(k['sidik'], {})
    try:
        if k['sidik'] in ars: print('   Sudah ada di ARSIP, dilewati.'); continue
        if c.get('status') == 'selesai' and (h / f'{k["judul"]}.mp4').exists() and (h / f'{k["judul"]} sampul.jpg').exists(): print('   Sudah jadi, dilewati.'); continue
        if sidik(d / 'bahan.tgz') != k['sidik']: raise RuntimeError('berkas cerita rusak. Unduh ulang zip-nya.')
        kerjakan(d, k); jadi += 1
    except KeyboardInterrupt: print('\nDihentikan. Klik ANTREAN.bat untuk melanjutkan.'); sys.exit(4)
    except Exception as e: gagal.append(k['judul']); print(f'   GAGAL: {e}')
print(f'\nBaru dibuat: {jadi}. Gagal: {len(gagal)}.' + (' Baca pesan GAGAL di atas, foto layar ini, lalu kirim ke Ken.' if gagal else '')); sys.exit(2 if gagal else 0)
