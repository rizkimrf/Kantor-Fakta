"""PRA-KONTEN tanpa render penuh (Bos 26 Des 00.50: "tidak usah produksi render di sini juga, cukup menyiapkan pra kontennya saja, proses produksi ada di laptop saya").
python scripts/pra_konten.py <folder cerita> [--animatik keluar.mp4]
Hanya menggambar ±2 gambar per detik, bukan 60: contoh untuk dicocokkan laptop (acuan/), lembar untuk Dimas, sampul, campuran suara, dan animatik (gambar diam + suara asli) untuk Bos. Render penuh dan pemeriksaan tiap bingkai terjadi di laptop."""
import hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
import cv2, numpy as np
R_ = Path(__file__).resolve().parents[1]; F = Path(sys.argv[1]).resolve(); AN = sys.argv[sys.argv.index('--animatik') + 1] if '--animatik' in sys.argv else None
T = Path('/tmp/pra') / f'{F.parent.parent.name}_{F.name}'; TETAP = '--gambar-tetap' in sys.argv and (T / 'gambar.json').exists(); TETAP or shutil.rmtree(T, ignore_errors=True); T.mkdir(parents=True, exist_ok=True); env = dict(os.environ, KERTAS_CACHE=str(T / 'gudang')); (T / 'gudang').mkdir(exist_ok=True)   # gudang kosong: sama dengan laptop yang baru pertama menggambar
py, mesin, gambar = sys.executable, str(R_ / 'studio-aset/cetakan-horor/mesin.py'), str(R_ / 'studio-aset/kertas/gambar.py')
def jalan(*a): subprocess.run([py, *map(str, a)], check=True, env=env, stdout=subprocess.DEVNULL)
jalan(mesin, F, '--cek', 0); [p.unlink() for p in (F / '_kerja').glob('cek_*.jpg')]; jalan(mesin, F, '--suara-ke', T / 'suara.wav', '--audio-saja')
R = json.loads((F / '_kerja/rencana.json').read_text()); nf, fps = R['nf'], R['fps']; LEBAR = R.get('ukuran', [1080, 1920])[0] > 1080; j = lambda f: min(nf - 1, max(0, int(f)))
acuan = sorted({0, nf - 1, *(j((s['a'] + q * (s['b'] - s['a'])) * fps) for s in R['seg'] for q in ((.15, .5, .85) if LEBAR else (.1, .3, .5, .7, .9)))}); semua = sorted(set(acuan) | set(range(0, nf, fps if LEBAR else fps // 2)))
kunci = hashlib.sha1(json.dumps({k: v for k, v in R.items() if k != 'mulut'}, sort_keys=True).encode() + (F / 'adegan.py').read_bytes() + b''.join(q.read_bytes() for q in sorted((R_ / 'studio-aset/kertas').glob('*.py')))).hexdigest(); mulut = {str(f): R['mulut'][min(f, len(R['mulut']) - 1)] for f in semua}
lama = json.loads((T / 'gambar.json').read_text()) if TETAP else {}; beda = lambda a, b: a['s'] != b['s'] or a.get('v') != b.get('v') or abs(a.get('a', 0) - b.get('a', 0)) > .02
ulang = [f for f in semua if lama.get('kunci') != kunci or str(f) not in lama['mulut'] or beda(lama['mulut'][str(f)], mulut[str(f)])]      # --gambar-tetap (31 Des): hanya suara yang berubah, gambar yang sama tidak digambar ulang
if ulang: jalan(gambar, F, F / '_kerja/rencana.json', T / 'b', '--rentang', ','.join(f'{(f + .5) / fps:.5f}-{(f + .5) / fps:.5f}' for f in ulang))
if lama.get('kunci') != kunci: jalan(gambar, F, F / '_kerja/rencana.json', T / 'b', '--sampul', F / 'thumbnail.png')
(T / 'gambar.json').write_text(json.dumps(dict(kunci=kunci, mulut=mulut))); print(len(ulang), 'gambar digambar')
kecil = lambda p: (lambda i: cv2.resize(i, (540, 960) if i.shape[0] > i.shape[1] else (960, 540), interpolation=cv2.INTER_AREA))(cv2.imread(str(p))); O = [cv2.IMWRITE_JPEG_QUALITY, 92, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]
A = F / 'acuan'; A.mkdir(exist_ok=True); [p.unlink() for p in A.glob('*')]; [cv2.imwrite(str(A / f'f{f:05d}.jpg'), kecil(T / f'b/f{f:05d}.jpg'), O) for f in acuan]; cv2.imwrite(str(A / 'sampul.jpg'), kecil(F / 'thumbnail.png'), O)
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(T / 'suara.wav'), '-ac', '1', '-ar', '44100', '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768; n = 4410; k = len(x) // n
(A / 'suara.json').write_text(json.dumps([round(float(q), 1) for q in 20 * np.log10(np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1)) + 1e-4)])); (F / 'final.mp4').unlink(missing_ok=True)
L = [cv2.resize(cv2.imread(str(T / f'b/f{f:05d}.jpg')), (360, 640) if not LEBAR else (640, 360), interpolation=cv2.INTER_AREA) for f in semua]; [cv2.putText(i, f'{f / fps:.1f}', (8, 28), 0, .8, (90, 255, 255), 2) for i, f in zip(L, semua)]; K = 3 if LEBAR else 6; L += [L[0] * 0] * (-len(L) % K)
for z in range(0, len(L), 18): cv2.imwrite(str(T / f'lembar_{z // 18 + 1:02d}.jpg'), np.vstack([np.hstack(L[i:i + K]) for i in range(z, min(z + 18, len(L)), K)]), [1, 86])
if AN:
    d = [(b - a) / fps for a, b in zip(semua, semua[1:] + [nf])]; (T / 'd.txt').write_text(''.join(f"file '{T}/b/f{f:05d}.jpg'\nduration {q:.5f}\n" for f, q in zip(semua, d)) + f"file '{T}/b/f{semua[-1]:05d}.jpg'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(T / 'd.txt'), '-i', str(T / 'suara.wav'), '-vf', 'scale=1280:-2,fps=24' if LEBAR else 'scale=540:-2,fps=24', '-c:v', 'libx264', '-preset', 'fast', '-crf', '27', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', AN], check=True)
print(f'{len(semua)} gambar dari {nf} · contoh {len(acuan)} · lembar {T}/lembar_*.jpg · suara {k / 10:.1f} dtk')
# gerbang sebelum paket boleh dibungkus (26 Des): yang bisa diketahui tanpa video jadi. Pemeriksaan tiap bingkai tetap di laptop (cek_bingkai, periksa_akhir).
terang = [float(cv2.cvtColor(cv2.resize(cv2.imread(str(T / f'b/f{f:05d}.jpg')), (192, 108) if LEBAR else (108, 192), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2LAB)[:, :, 0].mean()) / 2.55 for f in semua]; awal = [q for q, f in zip(terang, semua) if f < 3 * fps]
H = [('terang: rata-rata >= 28, 3 detik pertama >= 30, tergelap >= 14', np.mean(terang) >= 28 and np.mean(awal) >= 30 and min(terang) >= 14, f'{np.mean(terang):.0f}, {np.mean(awal):.0f}, {min(terang):.0f} di detik {semua[int(np.argmin(terang))] / fps:.1f}')]
for n_, s_ in (('DNA dan gaya kertas', 'cek_kertas.py'), ('aturan monetisasi', 'cek_monetisasi.py')):
    r_ = subprocess.run([py, str(R_ / 'scripts' / s_), str(F)], capture_output=True, text=True); H.append((n_, r_.returncode == 0, ' | '.join(t.strip() for t in r_.stdout.splitlines() if '[X ' in t or 'GAGAL ' in t) or r_.stderr[-200:]))
# yang dulu baru ketahuan sesudah Bos merender (26 Des, Cerita 11 & Tujuh Piring): sampul terpotong dan suara
Lt = Path(tempfile.mkdtemp()); (Lt / '_kerja').mkdir(); shutil.copy(F / '_kerja/linimasa_hasil.json', Lt / '_kerja/'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f"color=gray:s={'320x180' if LEBAR else '180x320'}:r=30", '-i', str(T / 'suara.wav'), '-shortest', '-c:v', 'libx264', '-preset', 'ultrafast', '-c:a', 'aac', '-b:a', '192k', str(Lt / 'final.mp4')], check=True)
r_ = subprocess.run([py, str(R_ / 'scripts/cek_mulus.py'), str(Lt)], capture_output=True, text=True).stdout; q_ = [t.strip(' -') for t in r_.splitlines() if 'audio terpotong' in t]
s_ = (R_ / 'scripts/periksa_akhir.py').read_text(); g_ = dict(np=np, subprocess=subprocess, json=json, F=Lt, V=Lt / 'final.mp4', SAMPUL=F / 'thumbnail.png'); exec(s_[s_.index('def gelombang'):s_.index('def periksa_sampul')], g_)
q_ += [f'suara hilang di detik {t}' for t in g_['putus'](g_['gelombang']())]; H.append(('suara tidak terpotong', not q_, '; '.join(q_[:4]))); q_ = g_['sampul_terpotong'](); H.append(('sampul utuh di petak profil', not q_, ', '.join(q_))); shutil.rmtree(Lt)
if not LEBAR:   # evaluasi 1 Jan: pembuka yang mirip pembuka lama sepi di luar YouTube
    sys.path.insert(0, str(R_ / 'alat')); import pembuka; q_ = pembuka.terdekat(T / 'b/f00000.jpg', F.name); H.append(('gambar pertama beda dari semua pembuka lama (< 0,70)', q_[0][0] < pembuka.BATAS, f'{q_[0][1]} {q_[0][0]:.2f}'))
for a_, ok, b_ in H: print(f"{'LULUS' if ok else 'TIDAK LULUS'}: {a_} — {b_}")
(F / '_kerja/periksa.json').write_text(json.dumps(dict(lulus=bool(all(q[1] for q in H)), pra=True))); sys.exit(0 if all(q[1] for q in H) else 1)
