"""Perender bingkai gaya kertas. Dipanggil mesin.py (gaya_visual "kertas") sesudah waktu, suara, dan teks bawah dihitung.
python gambar.py <folder video> <rencana.json> <folder keluaran bingkai> [--cek 1.2 5 ...] [--sampul berkas.png]"""
import sys, json, importlib.util, multiprocessing as mp
from pathlib import Path
from kertas import *
FOLDER, REN, KELUAR = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3])
_s = importlib.util.spec_from_file_location('adegan', FOLDER / 'adegan.py'); AD = importlib.util.module_from_spec(_s); _s.loader.exec_module(AD)
FPS, NF, SEG, CAP, MULUT = 30, REN['nf'], REN['seg'], REN['cap'], REN['mulut']
class Konteks:
    def __init__(s, f): s.f = f; s.t = f / FPS
    def m(s, siapa):                                            # bukaan mulut tokoh, dihaluskan 3 bingkai
        a = 0
        for d, w in ((-1, .25), (0, .5), (1, .25)):
            q = MULUT[min(NF - 1, max(0, s.f + d))]; a += w * (min(1, max(0, (q.get('a', 0) - .16) * 1.25)) if q['s'] == siapa else 0)
        return a
WS = {'tamu_anak': '#FFE9A8', 'tamu_tua': '#FFD6C2', 'tamu_pria': '#CFE6F2', 'ratih': '#FFF6E2'}
_ck = {}
def _teks(c):                                                   # kotak teks bawah: huruf tebal krem, garis tepi gelap, tanpa latar
    k = c['a']
    if k not in _ck:
        u = 58; F = huruf('Poppins-Bold.ttf', u); kata = c['kata']; brs, cur = [], ''
        for w in kata:
            if cur and F.getlength(cur + ' ' + w) > 850: brs.append(cur); cur = w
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
def _label():                                                   # secarik kertas kecil: frekuensi, kota, tahun
    if 'L' not in _ck:
        F = huruf('Poppins-Bold.ttf', 30); tx = REN['label']; w = int(F.getlength(tx)) + 56; K = Sprite(); K.lapis(poli((70, 236), (70 + w, 230), (74 + w, 288), (66, 292)), kertas('#e2d6b8', .06, .04), by=6, bl=7, ba=.55, tepi=.5, dalam=.1); K.datar(tulis(tx, 70 + w / 2, 261, 30, putar=.4), kertas('#3a2a22'), kasar=.3); s = K.jadi((70, 260)); s['im'][:, :, :3] = np.minimum(255, s['im'][:, :, :3].astype(np.float32) * 1.35).astype(np.uint8); s['im'][:, :, :3] = np.minimum(s['im'][:, :, :3], s['im'][:, :, 3:]); _ck['L'] = s
    return _ck['L']
def bingkai(f, polos=False):
    t = f / FPS; s = next((q for q in reversed(SEG) if t >= q['a'] - 1e-6), SEG[0]); im = AD.ADEGAN[s['n']](t - s['a'], s['b'] - s['a'], s.get('p', {}), Konteks(f))
    if polos: return im
    lm = REN.get('label_mulai', 12); la = eio((t - lm) / .5) * (1 - eio((t - REN.get('label_akhir', REN['dur'] - 4.2)) / .4))
    if REN.get('label') and la > .01: tempel(im, _label(), dx=-60 * (1 - la), alpha=la)
    for c in CAP:
        if c['a'] <= t < c['b']:
            w, a, h = _teks(c); al = min(1, (t - c['a']) / .10) if c['a'] >= 0 else 1; y = int(c.get('y', 1236) - h / 2); r = im[y:y + h].astype(np.float32); im[y:y + h] = np.clip(r * (1 - a * al) + w * al, 0, 255).astype(np.uint8); break
    return im
if __name__ == '__main__':
    KELUAR.mkdir(parents=True, exist_ok=True)
    if '--cek' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--cek') + 1:] if not x.startswith('--')]
        for q in ts: cv2.imwrite(str(KELUAR / f'cek_{q:05.2f}.jpg'), bingkai(min(NF - 1, int(q * FPS))), [1, 88])
        sys.exit()
    awal = [bingkai(min(NF - 1, int((s['a'] + .4 * (s['b'] - s['a'])) * FPS))) for s in SEG]   # isi gudang sprite sebelum fork
    def kerja(k, n):
        for f in range(k, NF, n):
            cv2.imwrite(str(KELUAR / f'f{f:05d}.jpg'), bingkai(f), [1, 93])
            if f % 300 == k: print(f'bingkai {f}/{NF}', flush=True)
    n = 2; ps = [mp.get_context('fork').Process(target=kerja, args=(k, n)) for k in range(n)]; [q.start() for q in ps]; [q.join() for q in ps]; assert all(q.exitcode == 0 for q in ps), 'render gagal'
