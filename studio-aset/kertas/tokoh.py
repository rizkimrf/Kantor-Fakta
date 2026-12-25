"""TOKOH BADAN UTUH gaya kertas (24 Des sore, catatan Bos: tangan seperti boneka, punggung tangan bengkak, leher terlalu panjang).
Proporsi diukur dari 60 bingkai video teratas niche: kepala langsung di atas bahu, badan 3,5-4 kepala, lengan satu bentuk melengkung TANPA sendi/paku, tangan kecil sederhana.
Satuan lokal = ukuran kepala asli (lebar +-330 px). Pangkal leher di (540,300). Pakai: h = orang(im, cam, 'n', (x, y), s, t, kiri=(x,y), kanan=(x,y), kepala=dict(...)); xy = dagu di dunia; hasil: letak kedua tangan."""
from pemeran import *
import inspect
import tangan as _TG
NX, NY = 540, 300
# ukuran: pinggul, bahu(x,y), panjang lengan atas/bawah, tinggi kaki
UK = dict(n=dict(hip=430, bahu=(104, 66), L=(196, 188), kulit=KN), r=dict(hip=330, bahu=(84, 60), L=(142, 136), kulit=KR), pm=dict(hip=446, bahu=(112, 68), L=(204, 196), kulit='#a87955'), om=dict(hip=446, bahu=(112, 68), L=(204, 196), kulit='#a2714f'), bp=dict(hip=446, bahu=(112, 68), L=(204, 196), kulit='#b08262'), kk=dict(hip=440, bahu=(108, 68), L=(200, 194), kulit='#a57a5e'), gk=dict(hip=440, bahu=(108, 68), L=(200, 200), kulit='#b3aa96'))
X = lambda v: NX + v
Y = lambda v: NY + v
def _leher(K, kulit, v=58): K.lapis(P(('M', X(-46), Y(-60)), ('L', X(46), Y(-60)), ('L', X(50), Y(24)), ('L', X(0), Y(v)), ('L', X(-50), Y(24)), ('Z',)), kertas(kulit), by=0, ba=0, tepi=0, dalam=.1)
def _sandal(K, xs, y, kulit, w=44):
    for x in xs: K.lapis(E(X(x), Y(y), w, 17), kertas('#2b1c14', .06), by=7, bl=8, ba=.6); K.lapis(P(('M', X(x - w * .74), Y(y - 4)), ('C', X(x - w * .8), Y(y - 34), X(x + w * .8), Y(y - 34), X(x + w * .74), Y(y - 4)), ('Z',)), kertas(kulit), by=2, bl=3, ba=.4, dalam=.15); K.datar(banyak(G(7, (X(x - w * .5), Y(y - 9)), (X(x), Y(y - 25)), (X(x + w * .5), Y(y - 9)))), kertas('#2b1c14'))
def _redup(h, k): c = warna(h) * k; return '#%02x%02x%02x' % tuple(int(255 * min(1, q)) for q in c[::-1])
def _badan(n):
    """atasan (torso) tiap tokoh"""
    K = Sprite()
    if n == 'n':
        K.lapis(P(('M', X(-132), Y(74)), ('C', X(-126), Y(30), X(-86), Y(16), X(-48), Y(12)), ('L', X(48), Y(12)), ('C', X(86), Y(16), X(126), Y(30), X(132), Y(74)), ('C', X(124), Y(200), X(120), Y(290), X(140), Y(470)), ('C', X(70), Y(484), X(-70), Y(484), X(-140), Y(470)), ('C', X(-120), Y(290), X(-124), Y(200), X(-132), Y(74)), ('Z',)), pola(parang(58), '#5c2430', '#93594a'), by=14, bl=16); _leher(K, '#8f6248', 96)
        for s in (-1, 1): K.lapis(P(('M', X(s * 46), Y(4)), ('L', X(s * 70), Y(16)), ('L', X(s * 12), Y(200)), ('L', X(0), Y(178)), ('L', X(s * 2), Y(118)), ('Z',)), kertas('#c9ab74', .05), by=4, bl=5)
        K.datar(G(4, (X(2), Y(190)), (X(4), Y(476))), kertas('#2e1118'), alpha=.6); K.lapis(banyak(*[E(X(3), Y(y), 7, 7) for y in (236, 306, 376)]), kertas('#c9ab74'), by=3, bl=3)
    elif n == 'r':
        K.lapis(P(('M', X(-108), Y(66)), ('C', X(-102), Y(26), X(-70), Y(16), X(-44), Y(12)), ('L', X(44), Y(12)), ('C', X(70), Y(16), X(102), Y(26), X(108), Y(66)), ('C', X(100), Y(150), X(98), Y(190), X(104), Y(220)), ('C', X(130), Y(300), X(158), Y(380), X(172), Y(450)), ('C', X(90), Y(474), X(-90), Y(474), X(-172), Y(450)), ('C', X(-158), Y(380), X(-130), Y(300), X(-104), Y(220)), ('C', X(-98), Y(190), X(-100), Y(150), X(-108), Y(66)), ('Z',)), pola(kawung(58), '#b98a3a', '#8a6428'), by=13, bl=15); _leher(K, '#a87553', 40)
        for s in (-1, 1): K.lapis(P(('M', X(s * 60), Y(6)), ('C', X(s * 40), Y(44), X(s * 18), Y(48), X(0), Y(44)), ('L', X(s * 22), Y(86)), ('C', X(s * 62), Y(80), X(s * 86), Y(50), X(s * 88), Y(20)), ('Z',)), kertas('#e0d0aa'), by=5, bl=6)
        K.lapis(P(('M', X(-104), Y(208)), ('C', X(-40), Y(222), X(40), Y(222), X(104), Y(208)), ('L', X(107), Y(238)), ('C', X(40), Y(252), X(-40), Y(252), X(-107), Y(238)), ('Z',)), kertas('#8a5a2a'), by=3, bl=4, ba=.5)
        for a in (-96, -32, 36, 98): K.datar(G(4, (X(a * .72), Y(250)), (X(a), Y(380)), (X(a * 1.2), Y(452))), kertas('#5f4118'), alpha=.4)
    else:
        tx, kr = {'pm': (pola(lurik(30, .4), '#5a4c40', '#352c27'), '#6b5c4e'), 'om': (pola(parang(56), '#2f2f35', '#5e574e'), '#3f3d40'), 'bp': (pola(kawung(52), '#33434a', '#54666a'), '#3d4e55'), 'kk': (pola(lurik(38, .3), '#7a6f5c', '#55493c'), '#8a7e6c'), 'gk': (pola(lurik(38, .3), '#8b8374', '#645d51'), '#9c9484')}[n]; b = 138 if n != 'kk' and n != 'gk' else 128
        K.lapis(P(('M', X(-b), Y(78)), ('C', X(-b + 6), Y(30), X(-90), Y(16), X(-52), Y(12)), ('L', X(52), Y(12)), ('C', X(90), Y(16), X(b - 6), Y(30), X(b), Y(78)), ('C', X(b - 6), Y(220), X(b - 6), Y(340), X(b), Y(480)), ('C', X(70), Y(492), X(-70), Y(492), X(-b), Y(480)), ('C', X(-b + 6), Y(340), X(-b + 6), Y(220), X(-b), Y(78)), ('Z',)), tx, by=14, bl=16); _leher(K, _redup(UK[n]['kulit'], .82), 78)
        K.datar(G(4, (X(0), Y(90)), (X(0), Y(486))), kertas('#1d1713'), alpha=.55); K.lapis(banyak(*[E(X(0), Y(y), 6.5, 6.5) for y in (150, 230, 310, 390)]), kertas('#b9ab8c' if n != 'gk' else '#bfb7a4'), by=3, bl=3)
        for s in (-1, 1): K.lapis(P(('M', X(s * 50), Y(2)), ('L', X(0), Y(82)), ('L', X(s * 34), Y(122)), ('L', X(s * 92), Y(30)), ('Z',)), kertas(kr, .06), by=5, bl=6)
    return dict([(f'tb_{n}', K.jadi((NX, NY + UK[n]['hip'])))])
def _bawah(n):
    """kain/celana + kaki, berdiri; duduk = dipipihkan saat ditempel (poros pinggul)"""
    K = Sprite(); h = UK[n]['hip']
    if n in ('n', 'kk', 'gk'):
        _sandal(K, (-50, 50), h + 498, UK[n]['kulit']); tx = {'n': pola(kawung(66), '#4b3224', '#a5845a'), 'kk': pola(banyak(lurik(64, .30, 0), lambda c: [(c.set_line_width(20), c.move_to(-9, y), c.line_to(W + 9, y), c.stroke()) for y in range(0, H, 64)]), '#40566a', '#26343f'), 'gk': pola(banyak(lurik(64, .30, 0), lambda c: [(c.set_line_width(20), c.move_to(-9, y), c.line_to(W + 9, y), c.stroke()) for y in range(0, H, 64)]), '#857e70', '#615b50')}[n]
        K.lapis(P(('M', X(-122), Y(h - 30)), ('L', X(122), Y(h - 30)), ('C', X(134), Y(h + 180), X(118), Y(h + 360), X(106), Y(h + 476)), ('C', X(40), Y(h + 488), X(-40), Y(h + 488), X(-106), Y(h + 476)), ('C', X(-118), Y(h + 360), X(-134), Y(h + 180), X(-122), Y(h - 30)), ('Z',)), tx, by=12, bl=14); K.datar(G(4, (X(34), Y(h + 20)), (X(46), Y(h + 250)), (X(30), Y(h + 478))), kertas('#1a120d'), alpha=.45)
    elif n == 'r':
        for s in (-1, 1): K.lapis(P(('M', X(s * 48 - 27), Y(h + 60)), ('L', X(s * 48 + 27), Y(h + 60)), ('L', X(s * 46 + 23), Y(h + 330)), ('L', X(s * 46 - 23), Y(h + 330)), ('Z',)), kertas('#b17f5c'), by=8, bl=9)
        _sandal(K, (-47, 47), h + 338, '#b17f5c', 38)
    else:
        w_ = {'pm': '#33373c', 'om': '#3b352f', 'bp': '#2d343a'}[n]; _sandal(K, (-62, 62), h + 498, UK[n]['kulit'])
        for s in (-1, 1): K.lapis(P(('M', X(s * 60 - 60), Y(h - 20)), ('L', X(s * 60 + 60), Y(h - 20)), ('L', X(s * 62 + 45), Y(h + 480)), ('L', X(s * 62 - 45), Y(h + 480)), ('Z',)), kertas(w_, .08, .05), by=9, bl=10)
    return dict([(f'tk_{n}', K.jadi((NX, NY + h)))])
def _lengan(n, naik=None, kulit=True):
    """lengan lurus (sumbu x=540, mulai y=300) yang nanti dilengkungkan oleh lentur()"""
    K = Sprite(); L = sum(UK[n]['L']); k = UK[n]['kulit']; a, b = {'r': (31, 21)}.get(n, (38, 25)); lg = naik * L if naik else {'n': .96, 'r': .36, 'pm': .66, 'om': .95, 'bp': .60, 'kk': .72, 'gk': .72}[n] * L
    tx = {'n': lambda: pola(parang(58), '#5c2430', '#93594a'), 'r': lambda: pola(kawung(58), '#b98a3a', '#8a6428'), 'pm': lambda: pola(lurik(30, .4), '#5a4c40', '#352c27'), 'om': lambda: pola(parang(56), '#2f2f35', '#5e574e'), 'bp': lambda: pola(kawung(52), '#33434a', '#54666a'), 'kk': lambda: pola(lurik(38, .3), '#7a6f5c', '#55493c'), 'gk': lambda: pola(lurik(38, .3), '#8b8374', '#645d51')}[n]()
    if kulit: K.lapis(P(('M', X(-b - 5), Y(lg - 40)), ('L', X(b + 5), Y(lg - 40)), ('C', X(b + 3), Y(L * .8), X(b), Y(L * .9), X(b - 2), Y(L + 16)), ('L', X(-b + 2), Y(L + 16)), ('C', X(-b), Y(L * .9), X(-b - 3), Y(L * .8), X(-b - 5), Y(lg - 40)), ('Z',)), kertas(k, .06, .03), by=9, bl=10, dalam=.28)
    q = a - (a - b - 5) * min(1, lg / L); K.lapis(P(('M', X(-a), Y(6)), ('C', X(-a), Y(-26), X(a), Y(-26), X(a), Y(6)), ('L', X(q + 3), Y(lg)), ('C', X(q * .4), Y(lg + 7), X(-q * .4), Y(lg + 7), X(-q - 3), Y(lg)), ('Z',)), tx, by=9, bl=10, dalam=.28)
    if n != 'r': K.lapis(P(('M', X(-q - 5), Y(lg - 13)), ('L', X(q + 5), Y(lg - 13)), ('L', X(q + 4), Y(lg + 5)), ('L', X(-q - 4), Y(lg + 5)), ('Z',)), kertas({'n': '#c9ab74', 'pm': '#6b5c4e', 'om': '#3f3d40', 'bp': '#3d4e55', 'kk': '#8a7e6c', 'gk': '#9c9484'}[n]), by=3, bl=4, ba=.5)
    return dict([(f'tl_{n}' + ('_naik' if naik else '') + ('' if kulit else '_polos'), K.jadi((NX, NY)))])   # naik = lengan baju melorot saat tangan diangkat
def _tgn(n):
    """tangan kecil sederhana, pergelangan di (540,300), jari ke bawah (arah lengan): bulat = menggenggam santai, buka = telapak terbuka, pegang = menjepit benda"""
    k = UK[n]['kulit']; g = _redup(k, .60); tr = _redup(k, 1.13); u = .80 if n == 'r' else 1.0; o = {}; XX_ = lambda v: X(v * u); YY_ = lambda v: Y(v * u)
    K = Sprite(); K.lapis(P(('M', XX_(-24), YY_(-10)), ('L', XX_(24), YY_(-10)), ('C', XX_(46), YY_(10), XX_(50), YY_(44), XX_(38), YY_(70)), ('C', XX_(24), YY_(92), XX_(-22), YY_(94), XX_(-36), YY_(72)), ('C', XX_(-50), YY_(44), XX_(-44), YY_(10), XX_(-24), YY_(-10)), ('Z',)), kertas(k, .06, .03), by=7, bl=8, dalam=.26); K.lapis(P(('M', XX_(-34), YY_(8)), ('C', XX_(-58), YY_(22), XX_(-56), YY_(56), XX_(-36), YY_(58)), ('C', XX_(-24), YY_(56), XX_(-22), YY_(38), XX_(-24), YY_(24)), ('Z',)), kertas(k, .06, .03), by=4, bl=5, ba=.45, dalam=.2); K.datar(banyak(*[G(3, (XX_(x), YY_(58)), (XX_(x + 1), YY_(82))) for x in (-10, 6, 21)]), kertas(g), alpha=.5); o[f'tt_{n}_bulat'] = K.jadi((NX, NY))
    K = Sprite(); jr = [(-25, 62, -.16, 44), (-9, 70, -.05, 52), (9, 70, .06, 50), (25, 60, .19, 40)]
    K.lapis(banyak(P(('M', XX_(-24), YY_(-10)), ('L', XX_(24), YY_(-10)), ('C', XX_(42), YY_(12), XX_(44), YY_(44), XX_(36), YY_(70)), ('L', XX_(-36), YY_(70)), ('C', XX_(-46), YY_(44), XX_(-42), YY_(12), XX_(-24), YY_(-10)), ('Z',)), *[G(17.5 * u, (XX_(x), YY_(y - 12)), (XX_(x + pj * math.sin(a)), YY_(y + pj * math.cos(a)))) for x, y, a, pj in jr], G(19 * u, (XX_(-32), YY_(26)), (XX_(-56), YY_(44)), (XX_(-64), YY_(66)))), kertas(tr, .06, .03), by=7, bl=8, dalam=.24)
    K.datar(banyak(*[G(2.6, (XX_(a), YY_(64)), (XX_(a + (-2 if a < 0 else 2)), YY_(86))) for a in (-17, 0, 17)], G(3, (XX_(-26), YY_(30)), (XX_(-8), YY_(44), XX_(10), YY_(42), XX_(28), YY_(34))), G(3, (XX_(-20), YY_(14)), (XX_(-14), YY_(34), XX_(-14), YY_(48), XX_(-22), YY_(60)))), kertas(g), alpha=.55); o[f'tt_{n}_buka'] = K.jadi((NX, NY)); return o
def _daftar(n):
    um = ''.join(inspect.getsource(q) for q in (_leher, _sandal, _redup)) + str(UK[n])
    for nm, f, isi in (('tb', _badan, (f'tb_{n}',)), ('tk', _bawah, (f'tk_{n}',)), ('tl', _lengan, (f'tl_{n}',)), ('tt', _tgn, (f'tt_{n}_bulat', f'tt_{n}_buka'))):
        def g(f=f): return f(n)
        g.kunci, g.sumber = f'{nm}_{n}', inspect.getsource(f) + um; sprite(*isi)(g)
for _n in UK: _daftar(_n)
def _naik_om(): return _lengan('om', .56)
_naik_om.kunci, _naik_om.sumber = 'tl_om_naik', inspect.getsource(_lengan) + str(UK['om']) + '.56'; sprite('tl_om_naik')(_naik_om)
def _polos_n(): return _lengan('n', kulit=False)
_polos_n.kunci, _polos_n.sumber = 'tl_n_polos', inspect.getsource(_lengan) + str(UK['n']) + 'polos'; sprite('tl_n_polos')(_polos_n)
def lentur(sp, pts, g=4, skala=1.0):
    """lengkungkan sprite lengan lurus mengikuti jalur titik (koordinat lokal) — satu bentuk utuh, motif kain ikut melengkung"""
    p = np.asarray(pts, np.float32); d = np.diff(p, axis=0); L = np.hypot(d[:, 0], d[:, 1]) + 1e-6; e = d / L[:, None]; cum = np.concatenate([[0], np.cumsum(L)]); x0, y0 = np.floor(p.min(0)).astype(int) - 64; x1, y1 = np.ceil(p.max(0)).astype(int) + 64; w, h = (x1 - x0) // g + 2, (y1 - y0) // g + 2; lo = np.zeros(len(L), np.float32); hi = L.copy(); lo[0] = -60; hi[-1] += 60
    def peta(xy):
        q = xy.reshape(-1, 1, 2) - p[None, :-1]; pc = np.clip((q * e[None]).sum(-1), lo[None], hi[None]); r = q - pc[..., None] * e[None]; k = (r ** 2).sum(-1).argmin(1); i = np.arange(len(k)); u = cum[k] + pc[i, k]; v = -(e[k, 0] * q[i, k, 1] - e[k, 1] * q[i, k, 0]); return (NX + v - sp['x']).astype(np.float32), (NY + u * skala - sp['y']).astype(np.float32)
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32) * g + x0, np.arange(h, dtype=np.float32) * g + y0); kx, ky = (q.reshape(h, w) for q in peta(np.stack([gx, gy], -1))); W_, H_ = w * g, h * g; A = np.float32([[g, 0, 0], [0, g, 0]]); mx, my = (cv2.warpAffine(q, A, (W_, H_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for q in (kx, ky))
    lebar = lambda a: np.maximum.reduce([a[:-1, :-1], a[1:, :-1], a[:-1, 1:], a[1:, 1:]]) - np.minimum.reduce([a[:-1, :-1], a[1:, :-1], a[:-1, 1:], a[1:, 1:]]); lk = np.argwhere((lebar(kx) > 2.5 * g) | (lebar(ky) > 2.5 * g * max(1.0, skala)))   # 25 Des: petak yang dibelah garis lipatan (petanya melompat dari lengan atas ke lengan bawah) dihitung per piksel; dulu diinterpolasi dan jadi coretan merah di samping lengan Nenek
    if len(lk): oy, ox = (q.ravel()[None] for q in np.mgrid[0:g, 0:g]); Y_, X_ = (lk[:, :1] * g + oy).ravel(), (lk[:, 1:] * g + ox).ravel(); mx[Y_, X_], my[Y_, X_] = peta(np.stack([X_ + x0, Y_ + y0], -1).astype(np.float32))
    return dict(im=cv2.remap(sp['im'], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)), x=int(x0), y=int(y0), p=(NX, NY))
def _jalur(S_, W_, L1, L2, siku, sisi=1):
    """siku None = manusia: dari dua kemungkinan tekukan dipilih siku yang ke LUAR & ke BAWAH (catatan Bos 24 Des 15.47); +1/-1 = dipaksa (hanya untuk hantu)"""
    S_, W_ = np.array(S_, float), np.array(W_, float); v = W_ - S_; d = np.hypot(*v) + 1e-6; dm = min(d, (L1 + L2) * .992); W2 = S_ + v / d * dm; a = (L1 ** 2 - L2 ** 2 + dm ** 2) / (2 * dm); hh = math.sqrt(max(0, L1 ** 2 - a ** 2)); n = np.array([-v[1], v[0]]) / d
    if siku is None:                                        # lengan manusia yang turun tampak lurus dari depan (siku menekuk ke belakang), tidak berkacak pinggang
        siku = max(-1.0, min(1.0, (sisi * n[0] + .75 * n[1]) / .28)) or 1e-6; hh = min(hh, float(np.interp(W2[1], (170, 260), (104, 46))))   # 26 Des: arah siku dan besar tekukannya berubah halus, tidak lagi berbalik dalam satu gambar
    E_ = S_ + v / d * a + n * hh * siku; A_, B_ = S_ + (E_ - S_) * .58, E_ + (W2 - E_) * .42; u = np.linspace(0, 1, 13)[:, None]; bz = (1 - u) ** 2 * A_ + 2 * u * (1 - u) * E_ + u ** 2 * B_
    q = np.vstack([np.linspace(S_, A_, 4)[:-1], bz, np.linspace(B_, W2, 5)[1:]]); return q, W2, min(4.0 if siku == 0 else 1.75, (L1 + L2) / max(1.0, float(np.hypot(*np.diff(q, axis=0).T).sum())))   # siku 0 = lengan lurus ke arah penonton (memendek karena perspektif)
@sprite('tk_n_lutut')
def _lutut():
    K = Sprite(); h = UK['n']['hip']; K.lapis(P(('M', X(-124), Y(h - 34)), ('L', X(124), Y(h - 34)), ('C', X(150), Y(h + 6), X(206), Y(h + 40), X(222), Y(h + 104)), ('C', X(230), Y(h + 150), X(196), Y(h + 168), X(120), Y(h + 170)), ('L', X(-120), Y(h + 170)), ('C', X(-196), Y(h + 168), X(-230), Y(h + 150), X(-222), Y(h + 104)), ('C', X(-206), Y(h + 40), X(-150), Y(h + 6), X(-124), Y(h - 34)), ('Z',)), pola(kawung(66), '#4b3224', '#a5845a'), by=14, bl=16)
    K.datar(banyak(G(5, (X(-8), Y(h + 30)), (X(-4), Y(h + 100), X(2), Y(h + 130), X(0), Y(h + 166))), G(4, (X(-150), Y(h + 60)), (X(-190), Y(h + 90), X(-196), Y(h + 120), X(-180), Y(h + 150))), G(4, (X(150), Y(h + 60)), (X(190), Y(h + 90), X(196), Y(h + 120), X(180), Y(h + 150)))), kertas('#1a120d'), alpha=.5); return dict(tk_n_lutut=K.jadi((NX, NY + h)))
def _duduk(n):
    """kain saat duduk: pangkuan melebar & maju, betis menggantung di bawah lutut (bukan berdiri di depan dipan)"""
    K = Sprite(); h = UK[n]['hip']; garis2 = lambda c: [(c.set_line_width(20), c.move_to(-9, y), c.line_to(W + 9, y), c.stroke()) for y in range(0, H, 64)]; tx = (lambda k: pola(kawung(66), *k)) if n == 'n' else (lambda k: pola(banyak(lurik(64, .30, 0), garis2), *k)); w1, w2 = {'n': (('#3f2a1e', '#8d7049'), ('#4b3224', '#a5845a')), 'kk': (('#36485a', '#202c35'), ('#40566a', '#26343f')), 'gk': (('#736c60', '#565045'), ('#857e70', '#615b50'))}[n]
    _sandal(K, (-50, 50), h + 398, UK[n]['kulit']); K.lapis(P(('M', X(-112), Y(h + 90)), ('L', X(112), Y(h + 90)), ('L', X(99), Y(h + 374)), ('C', X(40), Y(h + 386), X(-40), Y(h + 386), X(-99), Y(h + 374)), ('Z',)), tx(w1), by=10, bl=12)
    K.lapis(P(('M', X(-126), Y(h - 34)), ('L', X(126), Y(h - 34)), ('C', X(156), Y(h + 6), X(178), Y(h + 58), X(170), Y(h + 108)), ('C', X(150), Y(h + 148), X(62), Y(h + 156), X(0), Y(h + 142)), ('C', X(-62), Y(h + 156), X(-150), Y(h + 148), X(-170), Y(h + 108)), ('C', X(-178), Y(h + 58), X(-156), Y(h + 6), X(-126), Y(h - 34)), ('Z',)), tx(w2), by=20, bl=20, ba=.8)
    K.datar(banyak(G(4.5, (X(0), Y(h + 20)), (X(4), Y(h + 70), X(-3), Y(h + 110), X(0), Y(h + 142))), G(4, (X(30), Y(h + 160)), (X(36), Y(h + 260)), (X(28), Y(h + 374)))), kertas('#1a120d'), alpha=.5); return dict([(f'tk_{n}_duduk', K.jadi((NX, NY + h)))])
for _n in ('n', 'kk', 'gk'):
    def _g(n=_n): return _duduk(n)
    _g.kunci, _g.sumber = f'tkd_{_n}', inspect.getsource(_duduk) + inspect.getsource(_sandal) + str(UK[_n]); sprite(f'tk_{_n}_duduk')(_g)
KEPALA = dict(n=lambda *a, **k: nenek(*a, **k), r=lambda *a, **k: rara(*a, **k))
def orang(im, cam, n, xy, s=.62, t=0, kiri=(-120, 420), kanan=(120, 420), siku=(None, None), tkiri='bulat', tkanan='bulat', depan=('kanan', 'kiri'), kaki='berdiri', condong=0.0, putar=(0, 0), kepala=None, alpha=1.0, balik=(1, 1), hantu=None, tanpa=(), ayun=0.0, gl=None, badan=True):
    """kiri/kanan = letak pergelangan relatif pangkal leher (satuan kepala); siku = arah lipat; depan = lengan yang digambar di depan badan; kaki: berdiri/duduk/None. Balikan: {'kiri': (x, y, rot), 'kanan': ..., 'kepala': (x, y)} di dunia."""
    U = UK[n]; hip = U['hip']; nf = 1 + .005 * math.sin(t * 1.9 + len(n)); th = condong + .008 * halus(t, .9, 2); c, sn = math.cos(th), math.sin(th); hx, hy = xy[0], xy[1] + hip * s; T = lambda x, y: (hx + s * (c * x - sn * (y - hip)), hy + s * (sn * x + c * (y - hip))); kw = dict(dx=hx - NX, dy=hy - (NY + hip), rot=th, sx=s, cam=cam, p=(NX, NY + hip), alpha=alpha); o = {}
    if kaki == 'lutut': tempel(im, S['tk_n_lutut'], **{**kw, 'rot': th * .1})
    elif kaki == 'duduk' and n in ('n', 'kk', 'gk'): tempel(im, S[f'tk_{n}_duduk'], **{**kw, 'rot': th * .1 + ayun})
    elif kaki: tempel(im, S[f'tk_{n}'], **{**kw, 'rot': th * .25 + ayun, 'sy': s * (1 if kaki == 'berdiri' else .74 if kaki == 'duduk' else kaki)})
    def lg(sisi):
        k = 0 if sisi == 'kiri' else 1; sg_ = -1 if k == 0 else 1; tg = (kiri, kanan)[k]; g = (3 * halus(t, 1.3, 7 + k), 3 * halus(t, 1.1, 11 + k)); pt, w_, sk = _jalur((sg_ * U['bahu'][0], U['bahu'][1] - (nf - 1) * 300), (tg[0] + g[0], tg[1] + g[1]), *U['L'], siku[k], sg_); sp = lentur(S[(gl or {}).get(sisi, f'tl_{n}')], pt + (NX, NY), skala=sk); tempel(im, sp, **kw); a = pt[-1] - pt[-3]; r = math.atan2(-a[0], a[1]) + putar[k]; wx, wy = T(*w_); jn = (tkiri, tkanan)[k]; o[sisi] = (wx, wy, th + r)
        if jn: tempel(im, S[f'tt_{n}_{jn}'], dx=wx - NX, dy=wy - NY, rot=th + r, sx=s * balik[k] * (-1 if k else 1), sy=s, cam=cam, alpha=alpha)
    for q in ('kiri', 'kanan'):
        if q not in depan and q not in tanpa: lg(q)
    if badan: tempel(im, S[f'tb_{n}'], **{**kw, 'sy': s * nf})
    kx, ky = T(0, -10 - (nf - 1) * 300); o['kepala'] = (kx, ky); kp = dict(kepala if isinstance(kepala, dict) else {}); r0 = kp.pop('rot', 0)
    if kepala == 'kosong': pass                              # kepala digambar sendiri oleh pemanggil (wajah hantu)
    elif hantu is not None: hantu_kakek(im, cam, (kx, ky), s, t, badan=False, alpha=alpha, **hantu)
    elif n in ('n', 'r'): KEPALA[n](im, cam, (kx, ky), s, t, badan=False, rot=th * .6 + r0, **kp)
    else: pria(im, cam, n, (kx, ky), s, t, badan=False, rot=th * .6 + r0, **kp)
    for q in depan:
        if q not in tanpa: lg(q)
    return o

def orang_lengan(im, cam, n, xy, s, t, sisi, tg, **k):
    """satu lengan saja (untuk menaruh benda di antara badan dan tangan)"""
    return orang(im, cam, n, xy, s, t, **{sisi: tg}, tanpa=('kanan' if sisi == 'kiri' else 'kiri',), depan=(sisi,), kaki=None, kepala='kosong', badan=False, **k)
