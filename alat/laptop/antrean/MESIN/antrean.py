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
def adegan(ren, nf):                                            # [(bingkai awal, bingkai akhir)] tiap adegan
    fps = ren['fps']; aw = [next((f for f in range(max(0, int(s['a'] * fps) - 1), nf) if f / fps >= s['a'] - 1e-6), nf) for s in ren['seg']]
    return [(x, y) for x, y in zip(aw, aw[1:] + [nf]) if y > x]
def jalankan(perintah, env, log, bingkai=None, nf=0, rencana=None):
    ada = lambda: {int(p.name[1:6]) for p in bingkai.glob('f*.jpg')}
    n0 = len(ada()) if bingkai else 0; t1 = t2 = time.time(); tahap = ''; ad = None; i = 0
    with open(log, 'a') as f:
        p = subprocess.Popen(perintah, env=env, stdout=f, stderr=f); hidup = True
        while hidup:
            hidup = p.poll() is None; time.sleep(.5 if hidup else 0)
            if not bingkai or p.returncode: continue
            q = ada(); n = len(q); s = tahap if not hidup else 'siap' if n <= n0 and n < nf else 'gambar' if n < nf else 'rakit'
            if ad is None and n > n0 or ad is None and n >= nf: ad = adegan(baca(rencana), nf); lewat = sum(all(k in q for k in range(x, y)) for x, y in ad) if n0 else 0
            if s == 'siap' and tahap != s: print('   Menyiapkan suara dan ruangan (beberapa menit, layar diam itu wajar) ...')
            if s != 'siap' and tahap in ('', 'siap'):
                t1 = t2 = time.time(); print(f'   Menggambar {len(ad)} adegan, {nf} gambar:')
            while ad and i < len(ad) and all(k in q for k in range(*ad[i])):
                x, y = ad[i]; i += 1; kini_ = time.time(); d = max(1, round((y - x) / k_fps)); t = f'{i:02d}/{len(ad):02d} - {d} detik - '
                if n0 and i <= lewat: t += 'sudah ada dari sebelumnya'
                else:
                    t += f'selesai dalam {lama(kini_ - t2)}'; t2 = kini_
                    if i < len(ad) and n - n0 > 60: t += f'  ({n * 100 // nf}%, kira-kira {max(1, round((nf - n) * (kini_ - t1) / (n - n0) / 60))} menit lagi)'
                tulis_riwayat(t)
            if s == 'rakit' and tahap != s: tulis_riwayat(f'Semua gambar selesai dalam {lama(time.time() - t1)}'); print('   Merakit video ...'); t2 = time.time()
            tahap = s
    if p.returncode: raise RuntimeError('mesin berhenti:\n      ' + '\n      '.join(Path(log).read_text(errors='replace').strip().splitlines()[-6:]))
    if bingkai: tulis_riwayat(f'Video selesai dirakit dalam {lama(time.time() - t2)}')
k_fps = 60
def kerjakan(d, k):
    judul, sd = k['judul'], k['sidik']; w = KERJA / sd[:12]; mulai = time.time(); log = MESIN / 'log.txt'
    if shutil.disk_usage(KERJA).free < 5e9: raise RuntimeError('ruang kosong di drive C kurang dari 5 GB')
    if shutil.disk_usage(AKAR).free < 1e9: raise RuntimeError('ruang kosong di drive ini kurang dari 1 GB')
    if not (w / '.siap').exists():
        shutil.rmtree(w, ignore_errors=True); w.mkdir(parents=True)
        with tarfile.open(d / 'bahan.tgz') as t: t.extractall(w, filter='data')
        (w / '.siap').touch()
    else: print('   Melanjutkan pekerjaan yang terputus.')
    n = pekerja(); env = dict(os.environ, KERTAS_LANJUT='1', KERTAS_PEKERJA=str(n), KERTAS_CACHE=str(w / 'gudang'), KERTAS_BINGKAI=str(w / 'bingkai')); (w / 'gudang').mkdir(exist_ok=True); py, mesin = sys.executable, w / 'kantor/studio-aset'; c = w / 'cerita'; b = w / 'bingkai' / f'{w.name}_cerita'; b.mkdir(parents=True, exist_ok=True)
    log.write_text(f'{judul} {kini()} {n} pekerja\n')
    nf = min(k['bingkai'], int(os.environ.get('KERTAS_UJI', 10 ** 9)))
    if not (w / 'video.ok').exists(): globals().update(k_fps=k['fps']); tulis_riwayat(f'{judul} - mulai {kini()} - {n} pekerja'); jalankan([py, str(mesin / 'cetakan-horor/mesin.py'), str(c)], env, log, b, nf, c / '_kerja/rencana.json'); periksa(c / 'final.mp4', k); (w / 'video.ok').touch()
    print('   Membuat sampul ...'); jalankan([py, str(mesin / 'kertas/gambar.py'), str(c), str(c / '_kerja/rencana.json'), str(w), '--sampul', str(w / 'sampul.jpg')], env, log)
    h = HASIL / judul; h.mkdir(exist_ok=True); salin(c / 'final.mp4', h / f'{judul}.mp4'); salin(w / 'sampul.jpg', h / f'{judul} sampul.jpg')
    salin(d / 'bahan.tgz', BAHAN / f'{sd[:12]}.tgz'); tulis(BAHAN / f'{sd[:12]}.json', dict(k, caption=(d / 'caption.txt').read_text(encoding='utf-8') if (d / 'caption.txt').exists() else ''))
    catat(sd, judul=judul, status='selesai', waktu=kini(), video=sidik(h / f'{judul}.mp4'), sampul=sidik(h / f'{judul} sampul.jpg')); shutil.rmtree(w, ignore_errors=True)
    tulis_riwayat(f'SELESAI: {judul} dalam {lama(time.time() - mulai)}'); tulis_riwayat('')
daftar = []
for d in sorted(p for p in CERITA.iterdir() if p.is_dir()):
    k = baca(d / 'keterangan.json')
    if k and (d / 'bahan.tgz').exists(): daftar.append((d, k))
    else: print(f'DILEWATI  {d.name}: berkas ceritanya tidak lengkap.')
if not daftar: print('Belum ada cerita di folder CERITA.'); sys.exit(0)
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
print(f'\nBaru dibuat: {jadi}. Gagal: {len(gagal)}.' + (' Klik ANTREAN.bat sekali lagi. Kalau tetap gagal, foto layar ini lalu kirim ke Ken.' if gagal else '')); sys.exit(2 if gagal else 0)
