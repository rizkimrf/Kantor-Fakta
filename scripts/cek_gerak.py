"""PEMERIKSA GERAK TANPA MENGGAMBAR (26 Des 2026): menjalankan semua bingkai adegan.py, tetapi hanya mencatat letak tiap potongan kertas. Menemukan lengan berbalik, badan jatuh, benda melompat SEBELUM paket dikirim ke laptop.
python scripts/cek_gerak.py <folder cerita> [--batas 26] [--adegan buka,deret] [--tiap 2 = tiap bingkai ke-2, untuk video panjang]
Butuh _kerja/rencana.json (mesin.py <folder> --cek 0). Kelas LOMPAT = satu potongan berpindah jauh dalam satu bingkai padahal sebelum dan sesudahnya pelan. Keluar 1 bila ada."""
import importlib.util, json, math, re, multiprocessing as mp, sys
from pathlib import Path
import numpy as np
F = Path(sys.argv[1]).resolve(); LK = int(sys.argv[sys.argv.index('--tiap') + 1]) if '--tiap' in sys.argv else 1; BATAS = (float(sys.argv[sys.argv.index('--batas') + 1]) if '--batas' in sys.argv else 26) * (1 + .25 * (LK - 1)); REN = json.loads((F / '_kerja/rencana.json').read_text()); FPS, NF, SEG = REN['fps'], REN['nf'], REN['seg']; W_, H_ = REN.get('ukuran', [1080, 1920])
_s = importlib.util.spec_from_file_location('adegan', F / 'adegan.py'); AD = importlib.util.module_from_spec(_s); _s.loader.exec_module(AD)
REK = []; NAMA = {}; PILIH = sys.argv[sys.argv.index('--adegan') + 1].split(',') if '--adegan' in sys.argv else []
def nama(sp):
    if '_nm' in sp: return sp['_nm']
    k = id(sp)
    if k not in NAMA:
        import kertas
        NAMA.update({id(v): n for n, v in dict.items(kertas.S)})
    return NAMA.get(k, f'?{sp["im"].shape[1]}x{sp["im"].shape[0]}')
def tempel(dst, sp, dx=0, dy=0, rot=0, sx=1, sy=None, cam=(1, 540, 960, 540, 960), alpha=1.0, p=None):
    if alpha <= .25: return
    sy = sx if sy is None else sy; px, py = p or sp['p']; z, cx, cy, ox, oy = cam; c, s = math.cos(rot), math.sin(rot)
    def T(x, y): a, b = (x - px) * sx, (y - py) * sy; X, Y = px + dx + c * a - s * b, py + dy + s * a + c * b; return ox + z * (X - cx), oy + z * (Y - cy)
    if 'tt' in sp: q = [T(*t) for t in sp['tt']]
    else: h, w = sp['im'].shape[:2]; q = [T(sp['x'] + w * a, sp['y'] + h * b) for a, b in ((.5, .5), (.1, .1), (.9, .9))]
    REK.append((nama(sp), q if -60 < q[0][0] < W_ + 60 and -60 < q[0][1] < H_ + 60 else None))   # yang di luar layar tetap dihitung urutannya
def lentur(sp, pts, g=4, skala=1.0): P = np.asarray(pts, float); return dict(im=np.zeros((1, 1, 4), np.uint8), x=0, y=0, p=(540, 300), tt=[tuple(P[8]), tuple(P[4]), tuple(P[-1])], _nm='lengan:' + nama(sp))
def rupa(*a, **k): return dict(im=np.zeros((2, 2, 4), np.uint8), x=540, y=900, p=(540, 1200), tt=[(540, 1000), (440, 1000), (540, 1200)], _nm='tangan:' + str(a[0]))
for m in list(sys.modules.values()):
    if getattr(m, '__file__', None) and ('studio-aset/kertas' in m.__file__ or m is AD) or m is AD:
        for n, f in (('tempel', tempel), ('lentur', lentur), ('rupa', rupa)): n in vars(m) and setattr(m, n, f)
        for n in ('cahaya', 'cahayaL'): n in vars(m) and setattr(m, n, lambda im, *a, **k: im)
        for n in ('hujan', 'hujanL', 'silau', '_uap'): n in vars(m) and setattr(m, n, lambda im, *a, **k: im)
for n in ('tempel',): setattr(AD, n, tempel)
MUL = REN['mulut']
class Konteks:
    def __init__(s, f): s.f, s.t = f, f / FPS
    def m(s, siapa): q = MUL[min(NF - 1, max(0, s.f))]; return min(1, max(0, (q.get('a', 0) - .16) * 1.25)) if q['s'] == siapa else 0
def satu(i):
    s = SEG[i]; a, b = int(math.ceil(s['a'] * FPS - 1e-6)), min(NF, int(math.ceil(s['b'] * FPS - 1e-6))); o = []; L = []
    for f in range(a, b, LK):
        REK.clear(); AD.ADEGAN[s['n']](f / FPS - s['a'], s['b'] - s['a'], s.get('p', {}), Konteks(f)); d, c = {}, {}
        for n, q in REK: c[n] = c.get(n, 0) + 1; q is None or d.__setitem__((n, c[n]), np.array(q))
        L.append(d)
    kunci = {k for k in (set().union(*L) if L else ()) if k[0] not in ('n_air', 'tetes21', 'uap22', 'riak21') and not re.search(r'_m\d$', k[0])}; LJ = {}
    for k in kunci:
        v = [float(np.hypot(*(L[j][k] - L[j - 1][k]).T).max()) if k in L[j] and k in L[j - 1] else 0 for j in range(1, len(L))]
        for j, x in enumerate(v):
            tt = [v[z] for z in range(max(0, j - 4), min(len(v), j + 5)) if z != j]
            if x > BATAS and x > 2.6 * (max(tt) if tt else 0) + 4: LJ.setdefault(j, []).append((a + (j + 1) * LK, s['n'], k[0], round(x)))
    for j, q in LJ.items(): o += q if len(q) < .5 * len(L[j]) and not any(re.search(r'(latar|langit|dekat|warung|kayu)$', z[2]) for z in q) else []   # hampir semuanya pindah bersamaan = potongan kamera di dalam adegan, disengaja
    print(f'{i + 1}/{len(SEG)} {s["n"]}' + (f': {len(o)} lompatan' if o else ''), flush=True, file=sys.stderr); return o
if __name__ == '__main__':
    with mp.get_context('fork').Pool(2) as P: R = sorted(sum(P.map(satu, [i for i in range(len(SEG)) if not PILIH or SEG[i]['n'] in PILIH], 1), []))
    for f, n, k, x in R: print(f'LOMPAT detik {f / FPS:.2f} (bingkai {f}) adegan {n}: {k} berpindah {x} titik')
    print(f'{NF} bingkai, {len(SEG)} bidikan dibaca: ' + ('tidak ada yang melompat' if not R else f'{len(R)} lompatan')); sys.exit(1 if R else 0)
