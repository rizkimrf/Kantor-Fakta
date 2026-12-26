"""Pemeriksaan mandiri di laptop Bos: SEMUA gambar dan SEMUA bingkai video, satu per satu (Bos 26 Des 00.50: "di laptop saya juga bisa cek mandiri ... salah frame, ngefreeze, lag, salah gambar").
python scripts/cek_bingkai.py <folder cerita> --bingkai <folder gambar> [--lembar lembar.jpg]
Kelas A (video ditolak): gambar hilang/rusak/salah ukuran, layar kosong, gambar nyasar, gambar membeku, bingkai video hilang/ganda/tertukar, jarak antar bingkai tidak rata, suara tidak sepanjang gambar.
Kelas B (dilihat mata): sebagian gambar melompat dalam satu bingkai, bukan di potongan adegan. Tersimpan sebagai lembar gambar.
Hasil: <folder>/_kerja/bingkai.json {rusak: [nomor gambar yang perlu digambar ulang], tolak: [...], lihat: [...]}. Keluar 0 = tidak ada kelas A."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2, numpy as np
F = Path(sys.argv[1]).resolve(); arg = lambda n: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else None
B, V, LB = Path(arg('--bingkai')), F / 'final.mp4', arg('--lembar'); R = json.loads((F / '_kerja/rencana.json').read_text()); NF, FPS = R['nf'], R['fps']; LW, LH = R.get('ukuran', [1080, 1920]); w, h = LW // 4, LH // 4
det = lambda k: f'{k / FPS:.2f}'.replace('.', ','); tolak, lihat, rusak = [], [], set()
def gabung(L, jarak=3):
    o = []
    for k in sorted(L):
        if o and k - o[-1][1] <= jarak: o[-1][1] = k
        else: o.append([k, k])
    return o
def sebut(L, n=6): g = gabung(L); return ', '.join(det(a) if a == b else f'{det(a)}-{det(b)}' for a, b in g[:n]) + (f' dan {len(g) - n} tempat lain' if len(g) > n else '')
# 1. tiap berkas gambar: ada, utuh, ukurannya benar
def buka(k):
    p = B / f'f{k:05d}.jpg'
    try:
        with open(p, 'rb') as q:
            if q.read(2) != b'\xff\xd8': return None
            q.seek(-2, 2)
            if q.read() != b'\xff\xd9': return None
    except OSError: return None
    i = cv2.imread(str(p), cv2.IMREAD_REDUCED_GRAYSCALE_4); return i if i is not None and i.shape == (h, w) else None
bw, bh = w // 15, h // 15; petak = lambda a, b: cv2.resize(cv2.absdiff(a, b), (bw, bh), interpolation=cv2.INTER_AREA).astype(np.float32)
# dibaca bertahap 300 gambar sekali ambil (26 Des: video panjang 30 ribu gambar tidak muat di memori laptop kalau dibaca sekaligus); videonya dicocokkan di putaran yang sama
pv = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(V), '-an', '-vf', f'scale={w}:{h}:flags=area,format=gray', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, stderr=subprocess.PIPE); kosong, hilang, nyasar, bedav, P = [], [], [], [], np.zeros((NF, bh, bw), np.float32); habis = False; NOL = np.zeros((h, w), np.uint8)
with ThreadPoolExecutor(4) as ex:
    G = {}
    for a in range(0, NF, 300):
        z = min(NF, a + 300); perlu = [k for k in range(max(0, a - 3), min(NF, z + 3)) if k not in G]; G.update(zip(perlu, ex.map(buka, perlu))); [G.pop(k) for k in list(G) if k < a - 3]
        for k in perlu:
            if G[k] is None: hilang.append(k); G[k] = NOL
            elif G[k].std() < 4 or G[k].mean() < 6: kosong.append(k)
        for k in range(a, z):
            if k: P[k] = petak(G[k - 1], G[k])
        for n in range(a, z):
            if habis: break
            s_ = pv.stdout.read(w * h)
            if len(s_) < w * h: habis = True; break
            v = np.frombuffer(s_, np.uint8).reshape(h, w); d = float(cv2.absdiff(v, G[n]).mean())
            if d > 5: bedav.append(n)
            elif d > 1.2:                                       # lebih mirip gambar dua langkah di sebelahnya = tertukar atau tertinggal
                for o in (-3, -2, 2, 3):
                    if 0 <= n + o < NF and float(cv2.absdiff(v, G[n + o]).mean()) < .6 * d: bedav.append(n); break
        for k in range(max(1, a), min(NF - 1, z)):              # gambar nyasar: k berbeda dari kedua tetangganya, padahal tetangganya mirip
            m0, m1 = float(P[k].mean()), float(petak(G[k], G[k + 1]).mean())
            if m0 > 6 and m1 > 6 and float(petak(G[k - 1], G[k + 1]).mean()) < .35 * min(m0, m1): nyasar.append(k)
while not habis and pv.stdout.read(1 << 20): pass
if hilang: tolak.append(f'gambar hilang atau rusak: {len(hilang)} buah di detik {sebut(hilang)}'); rusak |= set(hilang)
if kosong: tolak.append(f'layar kosong di detik {sebut(kosong)}'); rusak |= set(kosong)
# 2. perubahan antar gambar, per petak
M = P.mean((1, 2))                                              # P[k] = beda gambar k dengan k-1
q = [k for k in nyasar if k not in rusak]
if q: tolak.append(f'gambar nyasar (satu gambar dari adegan lain) di detik {sebut(q)}'); rusak |= set(q)
i, q = 1, []
while i < NF:                                                   # butiran kertas berganti 15 kali per detik dan tokoh selalu bernapas: diam total >= 0,25 detik berarti membeku
    j = i
    while j < NF and M[j] < .06: j += 1
    if j - i >= FPS // 4: q += list(range(i, j))
    i = max(j, i + 1)
if q: tolak.append(f'gambar membeku di detik {sebut(q)}'); rusak |= set(q)
# 3. video jadi: bingkai demi bingkai harus sama dengan gambarnya
J = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'packet=pts_time', '-of', 'json', str(V)], capture_output=True, text=True).stdout or '{}'); pt = np.sort([float(p['pts_time']) for p in J.get('packets', []) if 'pts_time' in p])
if len(pt) != NF: tolak.append(f'jumlah bingkai video {len(pt)}, seharusnya {NF}')
if len(pt) > 1:
    q = [k + 1 for k, d in enumerate(np.diff(pt)) if abs(d - 1 / FPS) > .25 / FPS]
    if q: tolak.append(f'video tersendat (jarak antar bingkai tidak rata) di detik {sebut(q)}')
q = bedav
e = pv.stderr.read().decode(errors='replace').strip(); pv.wait()
if e: tolak.append(f'berkas video rusak: {e.splitlines()[0][:90]}')
if q: tolak.append(f'video tidak sama dengan gambarnya (bingkai hilang, ganda, atau tertukar) di detik {sebut(q)}')
D = [float(x) if x.strip() not in ('', 'N/A') else 0 for x in (subprocess.run(['ffprobe', '-v', 'error', '-select_streams', s, '-show_entries', 'stream=duration', '-of', 'csv=p=0', str(V)], capture_output=True, text=True).stdout for s in ('v:0', 'a:0'))]
if abs(D[0] - D[1]) > .12: tolak.append(f'panjang suara {D[1]:.2f} detik, gambar {D[0]:.2f} detik: suara dan bibir bisa meleset'.replace('.', ','))
# 4. lompatan sebagian gambar dalam satu bingkai (lengan berbalik, badan jatuh), bukan potongan adegan
teks = np.zeros((bh, bw), bool); teks[int(.66 * bh):int(.80 * bh)] = True; LW > LH and teks.__setitem__(slice(int(.80 * bh), None), True); gt = {round(c[x] * FPS) + o for c in R['cap'] for x in ('a', 'b') for o in range(-2, 9)}; sob = [(int(s['a'] * FPS) - 2, int((s['a'] + s['sobek']) * FPS) + 3) for s in R['seg'] if s.get('sobek')]; tk = []
for k in range(4, NF - 4):
    if k in rusak or any(a <= k <= b for a, b in sob): continue
    tt = np.maximum(P[k - 3:k].max(0), P[k + 1:k + 4].max(0)); L = (P[k] > 11) & (P[k] > 2.6 * tt + 2)
    if k in gt: L = L & ~teks
    m, lb, st, _ = cv2.connectedComponentsWithStats(L.astype(np.uint8), connectivity=8); besar = max([st[z, 4] for z in range(1, m)], default=0)
    if besar >= 5 and (P[k] > 8).mean() < .42: tk.append((k, int(besar)))
for a, b in gabung([k for k, _ in tk], 6): lihat.append(dict(bingkai=max((s, k) for k, s in tk if a <= k <= b)[1], detik=det(a)))
# 5. lembar: baris atas = tempat yang perlu dilihat (3 gambar berurutan), bawah = satu gambar tiap adegan
if LB:
    ambil = lambda k: cv2.resize(cv2.imread(str(B / f'f{min(NF - 1, max(0, k)):05d}.jpg')), (w * 200 // max(w, 1) if LH > LW else 400, 356 if LH > LW else 225), interpolation=cv2.INTER_AREA)
    def cap(k, t, merah=False): i = ambil(k); cv2.putText(i, t, (6, 22), 0, .6, (0, 0, 0), 4); cv2.putText(i, t, (6, 22), 0, .6, (80, 80, 255) if merah else (120, 255, 255), 2); return i
    try: L = [cap(z['bingkai'] + o, f'{z["detik"]} {o:+d}', True) for z in lihat[:8] for o in (-1, 0, 1)] + [cap(int((s['a'] + s['b']) / 2 * FPS), det(int((s['a'] + s['b']) / 2 * FPS))) for s in R['seg']]; k = 9; L += [L[0] * 0] * (-len(L) % k); cv2.imwrite(LB, np.vstack([np.hstack(L[i:i + k]) for i in range(0, len(L), k)]), [1, 85])
    except Exception as x: print('lembar tidak dibuat:', x)
(F / '_kerja/bingkai.json').write_text(json.dumps(dict(rusak=sorted(int(k) for k in rusak), tolak=tolak, lihat=lihat)))
for t in tolak: print('TIDAK LULUS: ' + t)
if not tolak: print(f'LULUS: {NF} gambar dan {NF} bingkai video diperiksa satu per satu, tidak ada yang hilang, membeku, tersendat, atau salah')
if lihat: print('LIHAT DULU: ada gerakan melompat di detik ' + ', '.join(z['detik'] for z in lihat[:8]) + (' ...' if len(lihat) > 8 else ''))
sys.exit(1 if tolak else 0)
