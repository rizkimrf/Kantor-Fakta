"""Perender bingkai gaya kertas. Dipanggil mesin.py (gaya_visual "kertas") sesudah waktu, suara, dan teks bawah dihitung.
python gambar.py <folder video> <rencana.json> <folder keluaran bingkai> [--cek 1.2 5 ...] [--sampul berkas.png]"""
import os, re, sys, json, importlib.util, multiprocessing as mp
from pathlib import Path
from kertas import *
FOLDER, REN, KELUAR = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3])
_s = importlib.util.spec_from_file_location('adegan', FOLDER / 'adegan.py'); AD = importlib.util.module_from_spec(_s); _s.loader.exec_module(AD)
FPS, NF, SEG, CAP, MULUT = REN.get('fps', 30), REN['nf'], REN['seg'], REN['cap'], REN['mulut']
W, H = REN.get('ukuran', [W, H]); LEBAR = W > H                 # 26 Des: video panjang 16:9 ("ukuran": [1920, 1080] di linimasa); sprite tetap memakai kanvas tegaknya sendiri
class Konteks:
    def __init__(s, f): s.f = f; s.t = f / FPS
    def m(s, siapa):                                            # bukaan mulut tokoh, dihaluskan 3 bingkai
        a = 0
        for d, w in ((-FPS // 30, .25), (0, .5), (FPS // 30, .25)):
            q = MULUT[min(NF - 1, max(0, s.f + d))]; a += w * (min(1, max(0, (q.get('a', 0) - .16) * 1.25)) if q['s'] == siapa else 0)
        return a
WS = {'tamu_anak': '#FFE9A8', 'tamu_tua': '#FFD6C2', 'tamu_pria': '#CFE6F2', 'kakek': '#CFE6F2', 'buyut': '#E6E6E6', 'abang': '#E6E6E6', 'ratih': '#FFF6E2', 'bapak': '#D6E8F0', 'becak': '#F3DDB3'}
_ck = {}
def _teks(c):                                                   # kotak teks bawah: huruf tebal krem, garis tepi gelap, tanpa latar
    k = c['a']
    if k not in _ck:
        u = 58; F = huruf('Poppins-Bold.ttf', u); kata = c['kata']; brs, cur = [], ''
        for w in kata:
            if cur and F.getlength(cur + ' ' + w) > (1320 if LEBAR else 716): brs.append(cur); cur = w
            else: cur = (cur + ' ' + w).strip()
        brs.append(cur)
        if len(brs) == 2:                                       # seimbangkan dua baris
            t = ' '.join(kata); best = min(range(1, len(kata)), key=lambda i: abs(F.getlength(' '.join(kata[:i])) - F.getlength(' '.join(kata[i:])))); brs = [' '.join(kata[:best]), ' '.join(kata[best:])]
        h = 74 * len(brs) + 40; im = Image.new('RGBA', (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); bay = Image.new('L', (W, h), 0); db = ImageDraw.Draw(bay)
        for i, b in enumerate(brs): db.text((W / 2, 20 + 37 + 74 * i), b, font=F, fill=255, anchor='mm', stroke_width=9)
        sh = cv2.GaussianBlur(np.asarray(bay, np.float32), (0, 0), 7) * .75
        for i, b in enumerate(brs): d.text((W / 2, 20 + 37 + 74 * i), b, font=F, fill=WS.get(c['siapa'], WS['ratih']), anchor='mm', stroke_width=6, stroke_fill='#17100D')
        a = np.asarray(im, np.float32); al = a[:, :, 3:] / 255; dasar = sh[..., None] / 255; tot = al + dasar * (1 - al); warna_ = a[:, :, 2::-1] * al + np.array([13, 16, 23], np.float32) * dasar * (1 - al); _ck[k] = (warna_, tot, h)
    return _ck[k]
def _label(tx=None):                                            # secarik kertas kecil: frekuensi, kota, tahun
    k_ = ('L', tx)
    if k_ not in _ck:
        F = huruf('Poppins-Bold.ttf', 30); tx = tx or REN['label']; w = int(F.getlength(tx)) + 56; K = Sprite(); K.lapis(poli((70, 236), (70 + w, 230), (74 + w, 288), (66, 292)), kertas('#e2d6b8', .06, .04), by=6, bl=7, ba=.55, tepi=.5, dalam=.1); K.datar(tulis(tx, 70 + w / 2, 261, 30, putar=.4), kertas('#3a2a22'), kasar=.3); s = K.jadi((70, 260)); s['im'][:, :, :3] = np.minimum(255, s['im'][:, :, :3].astype(np.float32) * 1.35).astype(np.uint8); s['im'][:, :, :3] = np.minimum(s['im'][:, :, :3], s['im'][:, :, 3:]); _ck[k_] = s
    return _ck[k_]
def _adegan(s, t, f): KAM.clear(); im = AD.ADEGAN[s['n']](t - s['a'], s['b'] - s['a'], s.get('p', {}), Konteks(f)); return im if LEBAR else kabur(im, t - s['a'])
def _tepi(k):                                                   # garis sobekan tetap per peralihan (tinggi 2400, simpangan mendatar)
    if ('s', k) not in _ck:
        r = np.random.default_rng(90 + k); n = 2600; q = sum(a * np.interp(np.arange(n), np.arange(0, n + st, st), r.uniform(-1, 1, n // st + 2)[:len(np.arange(0, n + st, st))]) for a, st in ((46, 330), (17, 74), (6, 19), (2.2, 5))); q2 = q + 13 + 7 * np.interp(np.arange(n), np.arange(0, n + 27, 27), r.uniform(-1, 1, n // 27 + 2)[:len(np.arange(0, n + 27, 27))]); _ck[('s', k)] = (q, q2)
    return _ck[('s', k)]
def sobek(lama, baru, u, k):
    """lembar lama ditarik ke kiri, tepi kanannya tersobek; lembar baru sudah menunggu di bawahnya"""
    e = u * u * (3 - 2 * u); q, q2 = _tepi(k); ys = np.arange(H); miring = (ys - H / 2) * .16 * (1 if k % 2 else -1); x = (W + 190) * (1 - e) - 95 - 90 * e + miring; xs = np.arange(W)[None, :]
    a = np.clip((x + q[:H])[:, None] - xs + .5, 0, 1).astype(np.float32); b = np.clip((x + q2[:H])[:, None] - xs + .5, 0, 1).astype(np.float32); sh = np.clip(1 - (xs - (x + q2[:H])[:, None]) / 90, 0, 1).astype(np.float32) ** 2 * .62
    M = np.float32([[1, 0, -150 * e], [0, 1, 0]]); lm = cv2.warpAffine(lama, M, (W, H), borderMode=cv2.BORDER_REPLICATE); o = baru.astype(np.float32) * (1 - sh * (1 - b))[..., None]; ker = np.float32([148, 176, 190]); o = o * (1 - b[..., None]) + ker * b[..., None]; o = o * (1 - a[..., None]) + lm.astype(np.float32) * a[..., None]; return np.clip(o, 0, 255).astype(np.uint8)
def kotak_layar(sp, M):                                        # kotak bagian yang kelihatan (bukan bayangannya) di layar
    ys, xs = np.where(sp['im'][:, :, 3] > 150); q = (M @ np.array([[xs.min(), xs.max(), xs.min(), xs.max()], [ys.min(), ys.min(), ys.max(), ys.max()], [1, 1, 1, 1]]))[:2]; return [int(round(v)) for v in (*q.min(1), *q.max(1))]
KEPALA_ = re.compile(r'(_kepala|_wajah|_rambut)$|^(gh_atas|gh_rahang|gk_kiri|gk_kanan)$')
def letak_wajah(rek):
    nama = {id(v): k for k, v in S.items()}; return [[nama[id(sp)], *kotak_layar(sp, M)] for sp, M, a in rek if a > .3 and KEPALA_.search(nama.get(id(sp), ''))]
def bingkai(f, polos=False):
    t = f / FPS; i = next((i for i in range(len(SEG) - 1, -1, -1) if t >= SEG[i]['a'] - 1e-6), 0); s = SEG[i]; im = _adegan(s, t, f)
    if i and s.get('sobek') and t - s['a'] < s['sobek']: im = sobek(_adegan(SEG[i - 1], t, f), im, (t - s['a'] + 1 / FPS) / (s['sobek'] + 1 / FPS), i)
    if polos: return im
    lm = REN.get('label_mulai', 12); la = eio((t - lm) / .5) * (1 - eio((t - REN.get('label_akhir', REN['dur'] - 4.2)) / .4))
    if REN.get('label') and la > .01: tempel(im, _label(), dx=-60 * (1 - la), alpha=la)
    for tx, a_, b_ in REN.get('labels', []):
        la = eio((t - a_) / .5) * (1 - eio((t - b_) / .4))
        if la > .01: tempel(im, _label(tx), dx=30 - 60 * (1 - la), dy=-150, sx=1.25, alpha=la)
    for c in CAP:
        if c['a'] <= t < c['b']:
            w, a, h = _teks(c); al = min(1, (t - c['a']) / .10) if c['a'] >= 0 else 1; y = int(c.get('y', 972 if LEBAR else 1236) - h / 2); r = im[y:y + h].astype(np.float32); im[y:y + h] = np.clip(r * (1 - a * al) + w * al, 0, 255).astype(np.uint8); break
    return im
if __name__ == '__main__':
    KELUAR.mkdir(parents=True, exist_ok=True)
    if '--sampul' in sys.argv:                                 # sampul: gambar khusus + potongan kertas bertulisan (seperti huruf ditempel)
        import kertas as _kt
        _kt.REKAM = []; im = AD.sampul(); wajah = letak_wajah(_kt.REKAM); _kt.REKAM = []; K = AD.SAMPUL; y = K.get('y', 1420); r = np.random.default_rng(4)
        for i, tx in enumerate(K['teks']):
            uk = K.get('ukuran', 118); F = huruf('Poppins-Bold.ttf', uk); w = F.getlength(tx) + 84; uk = int(uk * min(1, K.get('lebar', 960) / w)); F = huruf('Poppins-Bold.ttf', uk); w = F.getlength(tx) + 84; h = uk * 1.28; cy = y + i * (h + 6); x0 = K.get('x', W / 2) - w / 2 + (-14, 16)[i % 2]; g = (-1.6, 1.3)[i % 2]
            lb_ = __import__('lebar') if LEBAR else None; kr_, tu_ = (lb_.kL, lambda *a: cv2.copyMakeBorder(tulis(*a)[:1080], lb_.OY, lb_.KH - lb_.OY - 1080, lb_.OX, lb_.KW - lb_.OX - 1080, cv2.BORDER_CONSTANT)) if LEBAR else (kertas, tulis); S_ = lb_.Lebar() if LEBAR else Sprite(); S_.lapis(poli((x0 + r.uniform(-8, 6), cy - h / 2 + r.uniform(-5, 5)), (x0 + w + r.uniform(-6, 8), cy - h / 2 + r.uniform(-5, 5)), (x0 + w + r.uniform(-8, 8), cy + h / 2 + r.uniform(-5, 5)), (x0 + r.uniform(-8, 8), cy + h / 2 + r.uniform(-5, 5))), kr_('#efe3c4' if i % 2 == 0 else '#b4322b', .06, .05), by=10, bl=12, ba=.6, tepi=.6, dalam=.08); S_.datar(tu_(tx, x0 + w / 2, cy + uk * .02, uk), kr_('#2a1b14' if i % 2 == 0 else '#fbefd2'), kasar=.3); sp = S_.jadi((int(K.get('x', W // 2)), int(cy))); q_ = sp['im'].astype(np.float32); q_[:, :, :3] *= 1.32; q_[:, :, :3] = np.minimum(q_[:, :, :3], q_[:, :, 3:]); sp['im'] = q_.astype(np.uint8); tempel(im, sp, rot=math.radians(g))
        tuj = Path(sys.argv[sys.argv.index('--sampul') + 1]); cv2.imwrite(str(tuj), im, [1, 95]); tuj.with_suffix('.letak.json').write_text(json.dumps(dict(teks=[[tx, *kotak_layar(sp, M)] for tx, (sp, M, _) in zip(K['teks'], _kt.REKAM)], wajah=wajah, **(dict(lebar=1) if LEBAR else {})), ensure_ascii=False)); sys.exit()
    if '--cek' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--cek') + 1:] if not x.startswith('--')]
        for q in ts: cv2.imwrite(str(KELUAR / f'cek_{q:05.2f}.jpg'), bingkai(min(NF - 1, int(q * FPS))), [1, 88])
        sys.exit()
    awal = [bingkai(min(NF - 1, int((s['a'] + .4 * (s['b'] - s['a'])) * FPS))) for s in SEG]   # isi gudang sprite sebelum fork
    daftar = [f for q in sys.argv[sys.argv.index('--rentang') + 1].split(',') for f in range(max(0, int(float(q.split('-')[0]) * FPS)), min(NF, int(float(q.split('-')[1]) * FPS) + 1))] if '--rentang' in sys.argv else range(NF)
    LANJUT = os.environ.get('KERTAS_LANJUT') == '1'                  # lanjutkan render yang terputus: bingkai yang sudah utuh dilewati
    def utuh(p):
        try:
            with open(p, 'rb') as q: q.seek(-2, 2); return q.read() == b'\xff\xd9'
        except OSError: return False
    def kerja(k, n):
        for j, f in enumerate(list(daftar)[k::n]):
            tuj = KELUAR / f'f{f:05d}.jpg'
            if not (LANJUT and utuh(tuj)): sm = KELUAR / f'_{f:05d}.jpg'; cv2.imwrite(str(sm), bingkai(f), [1, 93]); os.replace(sm, tuj)   # ditulis utuh dulu, supaya aman kalau laptop mati
            if k == 0 and j % max(1, 200 // n) == 0: print(f'bingkai {f}/{NF}', flush=True)   # satu pekerja melapor kira-kira tiap 200 bingkai
    n = max(1, int(os.environ.get('KERTAS_PEKERJA', 2))); ps = [mp.get_context('fork').Process(target=kerja, args=(k, n)) for k in range(n)]; [q.start() for q in ps]; [q.join() for q in ps]; assert all(q.exitcode == 0 for q in ps), 'render gagal'
