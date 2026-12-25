"""Pemeriksaan akhir SATU video. Berkas yang sama dipakai di Claude Code dan di laptop Bos (ANTREAN.bat membawanya di dalam bahan cerita),
jadi ukurannya tidak mungkin berbeda (Bos 24 Des 23.47 & 23.49: hasil dan QC di laptop harus sama dengan di Claude).
python scripts/periksa_akhir.py <folder video> --bingkai <folder bingkai> --sampul <sampul.jpg> [--buat-acuan | --acuan-sampul | --hanya-sampul]
--buat-acuan: hanya di Claude, sesudah render final dengan gudang sprite kosong; menyimpan contoh gambar, suara, sampul ke <folder>/acuan.
--acuan-sampul: hanya di Claude, sampul diganti tetapi videonya tidak; contoh sampulnya saja yang diperbarui.
--hanya-sampul: di laptop, sampul diganti sedangkan videonya sudah jadi dan sudah lulus (sidik videonya dicocokkan antrean.py).
Keluar 0 = semua lulus. 1 = ada yang tidak lulus: videonya tidak boleh diunggah."""
import json, subprocess, sys
from pathlib import Path
import cv2, numpy as np
AKAR = Path(__file__).resolve().parent; F = Path(sys.argv[1]).resolve(); arg = lambda n: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else None
BINGKAI, SAMPUL, AC, V = Path(arg('--bingkai') or '.'), Path(arg('--sampul')), F / 'acuan', F / 'final.mp4'; HANYA = '--hanya-sampul' in sys.argv; BATAS = .05   # persen titik yang boleh berbeda (derau kompresi)
def kecil(p):
    i = cv2.imread(str(p)); assert i is not None, f'{p} tidak terbaca'; return cv2.resize(i, (540, 960) if i.shape[0] > i.shape[1] else (960, 540), interpolation=cv2.INTER_AREA)
def simpan(p, i): cv2.imwrite(str(p), i, [cv2.IMWRITE_JPEG_QUALITY, 92, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])   # warna penuh: motif kain yang rapat tidak dianggap berbeda karena kompresi
def beda(a, b): d = cv2.absdiff(cv2.blur(a, (3, 3)), cv2.blur(b, (3, 3))).max(axis=2); return float((d > 12).mean() * 100)
def pilih(R):                                                   # dua gambar per adegan (seperempat dan tiga perempat), plus gambar pertama dan terakhir
    return sorted({0, R['nf'] - 1, *(min(R['nf'] - 1, int((s['a'] + q * (s['b'] - s['a'])) * R['fps'])) for s in R['seg'] for q in (.25, .75))})
def gelombang():
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(V), '-ac', '1', '-ar', '44100', '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768; return x
def keras(x, d): n = int(d * 44100); k = len(x) // n; return 20 * np.log10(np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1)) + 1e-4)
def putus(x):
    """suara yang tiba-tiba hilang: > 22 dB di bawah rata-rata selama >= 80 ms, di luar setengah detik terakhir"""
    r = keras(x, .02); m = float(np.median(r)); i = 0; o = []
    h = F / '_kerja/linimasa_hasil.json'; hening = [q["t"] for q in json.loads(h.read_text()).get("sfx", []) if q.get("jenis") == "jeda"] if h.exists() else []   # hening yang memang ditulis di naskah ("hening total dua detik")
    while i < len(r):
        if r[i] < m - 22:
            j = i
            while j < len(r) and r[j] < m - 18: j += 1
            if j - i >= 4 and i * .02 < len(x) / 44100 - .5 and not any(t - .3 <= i * .02 and j * .02 <= t + 2.6 for t in hening): o.append(f'{i * .02:.1f}')
            i = j
        i += 1
    return o
def sampul_terpotong():
    """Petak profil Instagram memotong sampul 1080x1920 jadi 3:4 dari tengah: 240 titik di atas dan 240 di bawah hilang (diukur di profil kita 25 Des 2026; petak TikTok juga 3:4).
    Wajah harus utuh di dalamnya. Tulisan juga harus masuk potongan 4:5 dan tidak duduk di bawah, tempat angka tayangan. Letaknya dicatat gambar.py --sampul."""
    p = SAMPUL.with_suffix('.letak.json')
    if not p.exists(): return ['letak wajah dan tulisan tidak tercatat']
    L = json.loads(p.read_text())
    if L.get('lebar'): return [f'tulisan {t}' for t, a, b, c, d in L['teks'] if a < 60 or b < 40 or c > 1860 or d > 1040 or (c > 1560 and d > 920)] + ([] if L['teks'] else ['tulisan tidak ada'])   # sampul 16:9: pojok kanan bawah tertutup tulisan durasi YouTube
    return [f'tulisan {t}' for t, a, b, c, d in L['teks'] if a < 40 or b < 285 or c > 1040 or d > 1600] + sorted({f'wajah {n.split("_")[0]}' for n, a, b, c, d in L['wajah'] if a < 10 or b < 250 or c > 1070 or d > 1670}) + ([] if L['teks'] else ['tulisan tidak ada'])
def periksa_sampul():
    q = beda(cv2.imread(str(AC / 'sampul.jpg')), kecil(SAMPUL)); cek('COCOK', q <= BATAS, 'sampul sama dengan contoh dari Claude')
    t = sampul_terpotong(); cek('LULUS', not t, 'wajah dan tulisan sampul utuh di petak profil' if not t else 'sampul akan terpotong atau tertutup: ' + ', '.join(t)); return q
H = []
def cek(jenis, ok, t): H.append(ok); print(f'{jenis if ok else ("BERBEDA" if jenis == "COCOK" else "TIDAK LULUS")}: {t}'.replace('.', ',') if jenis == 'COCOK' else f'{jenis if ok else "TIDAK LULUS"}: {t}', flush=True)
if '--acuan-sampul' in sys.argv: simpan(AC / 'sampul.jpg', kecil(SAMPUL))
if HANYA: periksa_sampul(); sys.exit(0 if all(H) else 1)
R = json.loads((F / '_kerja/rencana.json').read_text()); x = gelombang()
if '--buat-acuan' in sys.argv:
    AC.mkdir(exist_ok=True); [p.unlink() for p in AC.glob('*')]
    for f in pilih(R): simpan(AC / f'f{f:05d}.jpg', kecil(BINGKAI / f'f{f:05d}.jpg'))
    simpan(AC / 'sampul.jpg', kecil(SAMPUL)); (AC / 'suara.json').write_text(json.dumps([round(float(q), 1) for q in keras(x, .1)]))
# 1. sama dengan contoh dari Claude
g = sorted(AC.glob('f*.jpg')); assert g, 'contoh gambar (acuan) tidak ada'
d = {p.stem: beda(cv2.imread(str(p)), kecil(BINGKAI / p.name)) for p in g}; bk = [k for k, q in d.items() if q > BATAS]
cek('COCOK', not bk, f'gambar {len(g) - len(bk)} dari {len(g)} sama dengan contoh dari Claude' + (f' (berbeda di detik {", ".join(str(round(int(k[1:]) / R["fps"], 1)) for k in bk[:6])})' if bk else ''))
a, b = np.array(json.loads((AC / 'suara.json').read_text())), keras(x, .1); n = min(len(a), len(b)); s = np.abs(a[:n] - b[:n])[np.maximum(a[:n], b[:n]) > -50]; ds = float(np.percentile(s, 99))
cek('COCOK', abs(len(a) - len(b)) <= 2 and ds <= 1.0, f'suara sama dengan contoh dari Claude (selisih {ds:.1f} dB)')
q = periksa_sampul()
# 2. gerbang mutu yang sama dengan di Claude
p = putus(x); cek('LULUS', not p, 'suara tidak terputus' if not p else f'suara hilang di detik {", ".join(p[:6])}')
for nm, skrip, tanda in (('gerak halus, tidak ada gambar hilang atau layar kosong', 'cek_mulus.py', ' - '), ('DNA dan gaya kertas', 'cek_kertas.py', '[X '), ('aturan monetisasi', 'cek_monetisasi.py', 'GAGAL ')):
    r = subprocess.run([sys.executable, str(AKAR / skrip), str(F)], capture_output=True, text=True); ok = r.returncode == 0
    salah = [t.strip() for t in r.stdout.splitlines() if tanda in t][:4] or r.stderr.strip().splitlines()[-2:]
    cek('LULUS', ok, nm if ok else f'{nm}: ' + ' | '.join(salah))
(F / '_kerja/periksa.json').write_text(json.dumps(dict(lulus=all(H), beda=d, suara=ds, sampul=q)))
sys.exit(0 if all(H) else 1)
