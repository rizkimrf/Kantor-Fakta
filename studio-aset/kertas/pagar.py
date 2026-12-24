"""CERITA 5 'Dipanggil Sekali' (Yogyakarta 1994): Ibu (hidup & hantu "foto yang luntur kena hujan"), jendela, pagar, halaman, gudang, koper, kado.
Dunia yang sama untuk semua adegan: jendela berlubang di dinding, pagar dan Ibu di luarnya. Ibu hanya bisa berdiri di balik pagar sampai ada yang menjawab."""
from panggung import *
from tokoh import _leher, _sandal, _redup; from pemeran import _puter; from benda import _papan_dinding
FOTO = (.96, .92, .86)                                          # cahaya hantu: hitam-putih seperti foto lama
BR = (0, 0, W, H)
IB = dict(ib=dict(kulit='#bd8d6b', gelap='#94694f', rambut='#241b1d', baju=('#2f5a5e', '#8fae9a'), bawah=('#294b50', '#7d9a88'), kerah='#d9cfae', mata='#efe8d6', bibir='#8d4a45'), gi=dict(kulit='#bdb6a8', gelap='#8a8377', rambut='#2a2928', baju=('#8d877b', '#6a655b'), bawah=('#7f796e', '#5e594f'), kerah='#b3ac9d', mata='#efece2', bibir='#4d4843'))
for _n in IB: UK[_n] = dict(hip=430, bahu=(100, 66), L=(192, 186), kulit=IB[_n]['kulit'])
def _kaki_polos(K, xs, y, kulit):
    for i, x in enumerate(xs):
        sg = 1 if i else -1; K.lapis(P(('M', X(x - 32), Y(y + 8)), ('C', X(x - 36), Y(y - 20), X(x - 20), Y(y - 40), X(x), Y(y - 42)), ('C', X(x + 20), Y(y - 40), X(x + 36), Y(y - 20), X(x + 32), Y(y + 8)), ('Z',)), kertas(kulit), by=5, bl=6, ba=.6, dalam=.2); K.lapis(banyak(*[E(X(x - sg * 25 + sg * dx), Y(y + 9 + dy), rr, rr * .92) for dx, dy, rr in ((0, 1, 9.5), (15, 4, 7.6), (27.5, 4, 7), (39, 2, 6.4), (49, -2, 5.8))]), kertas(kulit), by=3, bl=4, ba=.5, dalam=.2)
def _ibu_badan(n):
    q = IB[n]; K = Sprite(); K.lapis(P(('M', X(-124), Y(74)), ('C', X(-118), Y(30), X(-82), Y(16), X(-46), Y(12)), ('L', X(46), Y(12)), ('C', X(82), Y(16), X(118), Y(30), X(124), Y(74)), ('C', X(114), Y(200), X(104), Y(260), X(122), Y(470)), ('C', X(60), Y(484), X(-60), Y(484), X(-122), Y(470)), ('C', X(-104), Y(260), X(-114), Y(200), X(-124), Y(74)), ('Z',)), pola(kawung(54), *q['baju']), by=14, bl=16); _leher(K, _redup(q['kulit'], .84), 74)
    for s in (-1, 1): K.lapis(P(('M', X(s * 48), Y(2)), ('L', X(0), Y(92)), ('L', X(s * 26), Y(124)), ('L', X(s * 84), Y(26)), ('Z',)), kertas(q['kerah'], .06), by=5, bl=6)
    K.lapis(banyak(*[E(X(0), Y(y), 6.5, 6.5) for y in (170, 240, 310)]), kertas(q['kerah']), by=3, bl=3); K.lapis(kotak(X(-112), Y(352), 224, 30), kertas(q['bawah'][1], .06), by=4, bl=5, ba=.5)
    o = {f'tb_{n}': K.jadi((NX, NY + 430))}; K = Sprite(); h = 430; (_kaki_polos if n == 'gi' else _sandal)(K, (-48, 48), h + 486, q['kulit'])
    K.lapis(P(('M', X(-112), Y(h - 40)), ('L', X(112), Y(h - 40)), ('C', X(150), Y(h + 120), X(164), Y(h + 300), X(158), Y(h + 432)), ('C', X(60), Y(h + 452), X(-60), Y(h + 452), X(-158), Y(h + 432)), ('C', X(-164), Y(h + 300), X(-150), Y(h + 120), X(-112), Y(h - 40)), ('Z',)), pola(kawung(62), *q['bawah']), by=12, bl=14)
    for a in (-70, -20, 34, 82): K.datar(G(4, (X(a * .8), Y(h)), (X(a * 1.1), Y(h + 200)), (X(a * 1.35), Y(h + 430))), kertas('#15100e'), alpha=.35)
    o[f'tk_{n}'] = K.jadi((NX, NY + h)); K = Sprite(); L = sum(UK[n]['L']); lg = .58 * L; a, b = 36, 23
    K.lapis(P(('M', X(-b - 5), Y(lg - 40)), ('L', X(b + 5), Y(lg - 40)), ('C', X(b + 3), Y(L * .8), X(b), Y(L * .9), X(b - 2), Y(L + 16)), ('L', X(-b + 2), Y(L + 16)), ('C', X(-b), Y(L * .9), X(-b - 3), Y(L * .8), X(-b - 5), Y(lg - 40)), ('Z',)), kertas(q['kulit'], .06, .03), by=9, bl=10, dalam=.28)
    K.lapis(P(('M', X(-a), Y(6)), ('C', X(-a), Y(-26), X(a), Y(-26), X(a), Y(6)), ('L', X(b + 11), Y(lg)), ('C', X(12), Y(lg + 7), X(-12), Y(lg + 7), X(-b - 11), Y(lg)), ('Z',)), pola(kawung(54), *q['baju']), by=9, bl=10, dalam=.28); o[f'tl_{n}'] = K.jadi((NX, NY)); return o
def _tangan_ib(n): import tokoh; return tokoh._tgn(n)
def _ibu_kepala(n):
    """poros dagu (540,1015), lebar wajah sama dengan tokoh dewasa lain"""
    q = IB[n]; h = n == 'gi'; o = {}; rb = kertas(q['rambut'], .12, .18); K = Sprite()
    K.lapis(P(('M', 540, 500), ('C', 356, 494, 322, 640, 330, 800), ('C', 336, 960, 300, 1080, 318, 1230), ('L', 352, 1200), ('L', 374, 1262), ('L', 406, 1206), ('L', 440, 1250), ('L', 470, 1190), ('L', 610, 1190), ('L', 640, 1254), ('L', 676, 1204), ('L', 704, 1266), ('L', 730, 1200), ('L', 764, 1232), ('C', 780, 1080, 744, 960, 750, 800), ('C', 758, 640, 724, 494, 540, 500), ('Z',)), rb, by=12, bl=14); o[n + '_belakang'] = K.jadi((540, 1015))
    K = Sprite(); K.lapis(P(('M', 380, 760), ('C', 374, 620, 446, 556, 540, 556), ('C', 634, 556, 706, 620, 700, 760), ('C', 698, 894, 628, 1000, 540, 1016), ('C', 452, 1000, 382, 894, 380, 760), ('Z',)), kertas(q['kulit'], .06, .03), by=14, bl=16, dalam=.34)
    for cx in (464, 616): K.datar(E(cx, 790, 60, 50), kertas('#7a4f49' if not h else '#6b655c', .05), alpha=.5 if not h else .75); K.lapis(E(cx, 784, 41, 36), kertas(q['mata'], .035), by=5, bl=5, ba=.6, tepi=.25, dalam=.3, kasar=.6)
    K.lapis(P(('M', 532, 796), ('C', 522, 846, 508, 862, 518, 878), ('C', 530, 888, 552, 888, 563, 877), ('C', 571, 862, 556, 846, 548, 796), ('Z',)), kertas(q['gelap']), by=4, bl=5, ba=.5, dalam=.1)
    for s in (-1, 1): K.datar(G(3.5, (540 + s * 54, 880), (540 + s * 76, 900, 540 + s * 80, 918, 540 + s * 74, 936)), kertas(q['gelap']), alpha=.6)
    K.lapis(P(('M', 540, 540), ('C', 470, 560, 410, 640, 392, 770), ('C', 372, 860, 380, 960, 352, 1060), ('C', 332, 1000, 344, 900, 342, 790), ('C', 336, 600, 420, 486, 540, 490), ('C', 660, 486, 744, 600, 738, 790), ('C', 736, 900, 748, 1000, 728, 1060), ('C', 700, 960, 708, 860, 688, 770), ('C', 670, 640, 610, 560, 540, 540), ('Z',)), rb, by=10, bl=11)
    for a in ((530, 500, 440, 560, 398, 700), (536, 512, 476, 580, 424, 680), (550, 500, 640, 560, 682, 700), (544, 512, 604, 580, 656, 680)): K.datar(G(3.5, (a[0], a[1]), (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#51484a' if not h else '#5b5956'), alpha=.8)
    if h:                                                       # rambut basah menempel di wajah
        for a in ((404, 690, 420, 800, 408, 900, 426, 1010), (672, 690, 652, 780, 668, 880, 650, 960)): K.lapis(G(8, a[:2], a[2:]), kertas(q['rambut'], .1), by=3, bl=4, ba=.5, tepi=.1, dalam=0)
    o[n + '_kepala'] = K.jadi((540, 1015))
    for k, cx in (('_pki', 464), ('_pka', 616)): K = Sprite(); r = 12 if not h else 9; K.datar(E(cx, 786, r, r), kertas('#120d10', .03), kasar=.4); o[n + k] = K.jadi((cx, 786))
    for k, cx in (('_kki', 464), ('_kka', 616)): K = Sprite(); K.lapis(P(('M', cx - 46, 740), ('L', cx + 46, 740), ('L', cx + 44, 774), ('C', cx + 22, 784, cx - 22, 784, cx - 44, 774), ('Z',)), kertas(q['gelap'], .06), by=5, bl=5, ba=.5); o[n + k] = K.jadi((cx, 740))
    K = Sprite(); K.lapis(banyak(G(7, (420, 744), (444, 722, 484, 722, 504, 734)), G(7, (576, 734), (596, 722, 636, 722, 660, 744))), kertas(q['rambut']), by=3, bl=3, ba=.3, tepi=0, dalam=0); o[n + '_alis'] = K.jadi((540, 734))
    K = Sprite(); K.lapis(P(('M', 500, 946), ('C', 518, 934, 532, 936, 540, 942), ('C', 548, 936, 562, 934, 580, 946), ('C', 562, 962, 518, 962, 500, 946), ('Z',)), kertas(q['bibir'], .06), by=2, bl=3, ba=.4, tepi=.1, dalam=0, kasar=.5); K.datar(G(3, (504, 947), (530, 951, 550, 951, 576, 947)), kertas('#2a1614' if not h else '#1d1b19')); o[n + '_m0'] = K.jadi((540, 946))
    K = Sprite(); K.lapis(E(540, 948, 35, 25), kertas(q['bibir'], .05), by=3, bl=3, ba=.4, tepi=.2, dalam=0, kasar=.5); K.datar(E(540, 949, 27, 18), kertas('#160a0a')); o[n + '_m1'] = K.jadi((540, 936))
    K = Sprite(); K.datar(G(7, (478, 926), (504, 962, 576, 962, 602, 926)), kertas(q['bibir'])); o[n + '_ms'] = K.jadi((540, 946))
    if h:                                                       # tinta foto yang luntur dari kedua mata (sebab: fotonya kehujanan di dalam koper)
        for k, cx, jl in (('gi_lunturki', 464, ((-26, 120, 7), (-10, 206, 11), (8, 150, 8), (22, 238, 9))), ('gi_lunturka', 616, ((-24, 226, 9), (-6, 140, 8), (10, 214, 11), (25, 110, 6)))):
            K = Sprite(); f = []
            for dx, l, w in jl: f += [G(w, (cx + dx, 816), (cx + dx * 1.05 + 3, 800 + l * .4, cx + dx * 1.1 - 4, 800 + l * .7, cx + dx * 1.12, 800 + l)), E(cx + dx * 1.12, 800 + l, w * .82, w * 1.2)]
            K.datar(banyak(P(('M', cx - 41, 796), ('C', cx - 24, 818, cx + 24, 818, cx + 41, 796), ('C', cx + 30, 832, cx - 30, 832, cx - 41, 796), ('Z',)), *f), kertas('#1b1a19', .08), kasar=1.2, alpha=.93); K.datar(E(cx, 806, 52, 34), kertas('#1b1a19'), kasar=3, alpha=.20); o[k] = K.jadi((cx, 800))
    return o
_pj = lambda n: ['belakang', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1', 'ms'] + (['lunturki', 'lunturka'] if n == 'gi' else [])
for _n in IB:
    _um = str(IB[_n]) + ''.join(inspect.getsource(q) for q in (_leher, _sandal, _redup))
    for _nm, _f, _isi in (('ibb', _ibu_badan, (f'tb_{_n}', f'tk_{_n}', f'tl_{_n}')), ('ibt', _tangan_ib, (f'tt_{_n}_bulat', f'tt_{_n}_buka')), ('ibk', _ibu_kepala, tuple(f'{_n}_{q}' for q in _pj(_n)))):
        def _g(f=_f, n=_n): return f(n)
        _g.kunci, _g.sumber = f'{_nm}_{_n}', inspect.getsource(_f) + _um; sprite(*_isi)(_g)
def ibu(im, cam, n, xy, s=1.0, t=0, lirik=(0, 0), m=0, rot=0, sipit=.45, alis=0, tutup=0.0, senyum=False, luntur=0.0, belakang=False, alpha=1.0):
    """kepala Ibu. belakang=True hanya menggambar rambut belakang (dipanggil sebelum badan). luntur 0..1 = tinta mengalir dari mata"""
    c = di(cam, (540, 1015), xy, s); r = rot + .012 * halus(t, 1.0, 6); k = dict(rot=r, cam=c, p=(540, 1015), alpha=alpha)
    if belakang: tempel(im, S[n + '_belakang'], **k); return
    dy = -4 * m; tempel(im, S[n + '_kepala'], **{**k, 'dy': dy}); b = max(kedip(t, 4, 3.8) if n == 'ib' else 0, tutup); f = dict(cam=c, alpha=alpha)
    for q, cx in (('_pki', 464), ('_pka', 616)): ox, oy = _puter((540, 1015), (cx, 786), r); tempel(im, S[n + q], dx=ox + max(-24, min(24, lirik[0])), dy=oy + dy + max(-15, min(16, lirik[1])), **f)
    for q, cx in (('_kki', 464), ('_kka', 616)): ox, oy = _puter((540, 1015), (cx, 740), r); sipit + b > .02 and tempel(im, S[n + q], rot=r, dx=ox, dy=oy + dy, sx=1, sy=min(1.85, max(.05, sipit) + 1.7 * b), **f)
    if luntur > .01:
        for q, cx in (('gi_lunturki', 464), ('gi_lunturka', 616)): ox, oy = _puter((540, 1015), (cx, 800), r); tempel(im, S[q], rot=r, dx=ox, dy=oy + dy, sx=.9 + .1 * luntur, sy=.12 + .88 * luntur, cam=c, alpha=alpha * min(1, 3 * luntur))
    tempel(im, S[n + '_alis'], **{**k, 'dy': dy - 9 * alis}); ox, oy = _puter((540, 1015), (540, 946), r); q, ks = (('_m1', dict(sx=.7 + .34 * m, sy=.3 + 1.15 * m)) if m > .07 else ('_ms' if senyum else '_m0', {})); tempel(im, S[n + q], rot=r, dx=ox, dy=oy + dy, **ks, **f)
def orang_ibu(im, cam, n, xy, s, t=0, kepala=None, **k):
    """badan utuh + kepala Ibu; xy = pangkal leher"""
    kp = dict(kepala or {}); a = k.get('alpha', 1.0); ibu(im, cam, n, (xy[0], xy[1] - 10 * s), s, t, rot=kp.get('rot', 0), belakang=True, alpha=a); h = orang(im, cam, n, xy, s, t, kepala='kosong', **k); ibu(im, cam, n, h['kepala'], s, t, alpha=a, **kp); return h
# ---------------------------------------------------------------- jendela, dinding, luar rumah
JX = (322, 452, 456, 700)                                       # lubang jendela: x, y, lebar, tinggi
@sprite('dinding_jendela', 'kusen', 'gorden_ki', 'gorden_ka')
def _dinding_jendela():
    x, y, w, h = JX; lb = 1 - topeng(kotak(x, y, w, h), .6); K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#3b4040', .07, .05), ba=0, tepi=0, dalam=0, potong=lb)
    for i in range(9): a = -60 + i * 140; K.lapis(poli((a, -40), (a + 140, -40), (a + 141, 1420), (a + 1, 1420)), kertas(('#66706a', '#5e6862', '#6b756e', '#59635d')[i % 4], .07, .06), by=8, bl=9, ba=.5, tepi=.12, dalam=.12, potong=lb)
    K.lapis(poli((-20, 1396), (1100, 1388), (1100, 1424), (-20, 1430)), kertas('#4b3727', .06, .12), by=8, bl=9)
    for i in range(6): q = 1424 + i * 92; K.lapis(poli((-80, q), (1160, q - 6), (1160, q + 108), (-80, q + 114)), kertas(('#5a4130', '#523a2a', '#5f4633')[i % 3], .08, .16), by=5, bl=6, ba=.5, tepi=.12, dalam=.12)
    o = dict(dinding_jendela=K.jadi((540, 960))); K = Sprite(); g = lambda d, e: (lambda c: (c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), c.rectangle(x - d, y - d, w + 2 * d, h + 2 * d), c.rectangle(x + e, y + e, w - 2 * e, h - 2 * e), c.fill()))
    K.lapis(g(40, -2), kertas('#59402c', .08, .14), by=12, bl=14, ba=.65); K.lapis(poli((x - 62, y + h + 26), (x + w + 62, y + h + 22), (x + w + 68, y + h + 66), (x - 68, y + h + 70)), kertas('#6a4d35', .08, .14), by=12, bl=13); K.lapis(kotak(x, y + 92, w, 14), kertas('#59402c', .08, .1), by=5, bl=6, ba=.5); o['kusen'] = K.jadi((540, 960))
    for nm, x0, s in (('gorden_ki', x - 26, 1), ('gorden_ka', x + w + 26, -1)):
        K = Sprite()
        for i in range(4): a = x0 + s * i * 64; K.lapis(P(('M', a, y - 34), ('L', a + s * 72, y - 34), ('C', a + s * 80, y + h * .4, a + s * 62, y + h * .8, a + s * 74, y + h + 40), ('L', a, y + h + 40), ('Z',)), pola(parang(62), ('#6b4a30', '#745236')[i % 2], '#b8966a'), by=5 * s, bl=7, ba=.5, dalam=.22)
        o[nm] = K.jadi((x0, y))
    return o
@sprite('luar', 'pagar', 'pintu_pagar', 'gudang_luar')
def _luar():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#1c2630', .07, .04), ba=0, tepi=0, dalam=0); K.lapis(P(('M', -60, 960), ('C', 110, 850, 210, 700, 262, 606), ('L', 300, 590), ('L', 336, 600), ('C', 400, 710, 520, 850, 720, 960), ('Z',)), kertas('#151d25', .06), by=4, bl=10, ba=.4, tepi=.03); K.lapis(P(('M', -20, 760), ('L', 90, 700), ('L', 240, 780), ('L', 240, 980), ('L', -20, 980), ('Z',)), kertas('#141b22', .06), by=6, bl=10); K.lapis(P(('M', 800, 800), ('L', 930, 690), ('L', 1110, 780), ('L', 1110, 980), ('L', 800, 980), ('Z',)), kertas('#141b22', .06), by=6, bl=10); K.lapis(banyak(G(15, (884, 960), (872, 780, 858, 640, 838, 566)), *[G(w, (838, 566), (838 + .5 * dx, 566 + dy * .1 - 46, 838 + .85 * dx, 566 + .3 * dy - 20, 838 + dx, 566 + dy)) for w, dx, dy in ((15, -150, 34), (14, -122, 104), (12, -52, 142), (13, 58, 136), (14, 126, 92), (15, 148, 22), (12, -70, -52), (12, 74, -56))]), kertas('#10171c', .10), by=4, bl=8)
    K.lapis(poli((-30, 940), (1110, 936), (1110, 1170), (-30, 1170)), kertas('#12171b', .06, .08), ba=0, tepi=.1); K.lapis(P(('M', -30, 1150), ('C', 300, 1140, 800, 1144, 1110, 1150), ('L', 1110, 1960), ('L', -30, 1960), ('Z',)), kertas('#3a3228', .11, .06), by=-6, bl=12, tepi=.2, dalam=0); K.lapis(P(('M', 470, 1150), ('L', 660, 1150), ('C', 760, 1400, 860, 1700, 940, 1960), ('L', 160, 1960), ('C', 280, 1700, 400, 1400, 470, 1150), ('Z',)), kertas('#4c4234', .11, .05), by=0, ba=0, tepi=.12, dalam=0); o = dict(luar=opak(K))
    def papan(K, xs, w=52, y0=905, y1=1196):
        for y in (968, 1112): K.lapis(kotak(xs[0] - 8, y, xs[-1] + w - xs[0] + 16, 26), kertas('#4d3a29', .08, .13), by=4, bl=5, ba=.5)
        for i, x in enumerate(xs): d = (i * 37) % 13 - 6; K.lapis(P(('M', x, y1), ('L', x, y0 + 26 + d), ('L', x + w / 2, y0 + d), ('L', x + w, y0 + 26 + d), ('L', x + w, y1), ('Z',)), kertas(('#6d5339', '#624a32', '#745a3f')[i % 3], .09, .14), by=7, bl=8, ba=.6, tepi=.35, dalam=.2)
    K = Sprite(); papan(K, [-46 + i * 60 for i in range(8)]); papan(K, [690 + i * 60 for i in range(8)])
    for x in (424, 668): K.lapis(kotak(x, 868, 34, 346, 4), kertas('#513c29', .08, .14), by=9, bl=10)
    o['pagar'] = K.jadi((540, 1200)); K = Sprite(); papan(K, [462 + i * 52 for i in range(4)], 48, 915, 1186); K.lapis(poli((466, 1108), (664, 976), (664, 998), (466, 1132)), kertas('#4d3a29', .08, .13), by=4, bl=5, ba=.5); K.lapis(E(654, 1046, 9, 9), kertas('#a58b55'), by=3, bl=4); o['pintu_pagar'] = K.jadi((460, 1200))
    K = Sprite()
    for i in range(6): a = 742 + i * 66; K.lapis(poli((a, 880), (a + 66, 878), (a + 67, 1640), (a + 1, 1644)), kertas(('#4a3c2f', '#42352a', '#514234')[i % 3], .09, .1), by=7, bl=8, ba=.5, tepi=.2, dalam=.15)
    K.lapis(poli((700, 900), (1120, 800), (1120, 860), (704, 960)), kertas('#3a3230', .1, .1), by=16, bl=16); K.lapis(kotak(806, 1100, 214, 536), kertas('#080706', .05), by=-6, bl=8, tepi=0); K.lapis(poli((806, 1100), (900, 1128), (900, 1672), (806, 1638)), kertas('#5d4731', .09, .14), by=10, bl=12); o['gudang_luar'] = K.jadi((900, 1640)); return o
@sprite('bg_gudang', 'peti', 'koper', 'kado', 'jejak', 'genangan', 'foto_basah')
def _gudang():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#221c17', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, ['#40352a', '#392f25', '#463a2e'], n=9, y1=1420); K.lapis(poli((-20, 560), (1100, 548), (1100, 582), (-20, 596)), kertas('#54402c', .08, .14), by=14, bl=16)
    for x, w, h, c in ((60, 120, 150, '#5a4a39'), (210, 86, 96, '#6b5a44'), (820, 150, 120, '#4c4034'), (330, 64, 130, '#3f4a47')): K.lapis(kotak(x, 556 - h, w, h, 8), kertas(c, .08, .06), by=8, bl=10)
    for i in range(5): q = 1412 + i * 110; K.lapis(poli((-80, q), (1160, q - 6), (1160, q + 128), (-80, q + 134)), kertas(('#3f3226', '#392d22', '#453728')[i % 3], .1, .14), by=5, bl=6, ba=.5, tepi=.12, dalam=.12)
    o = dict(bg_gudang=opak(K)); K = Sprite(); K.lapis(kotak(170, 1330, 740, 330), kertas('#5f4a33', .09, .14), by=16, bl=20)
    for y in (1330, 1436, 1542): K.lapis(kotak(160, y, 760, 92), kertas(('#6b543a', '#614b33', '#6f583d')[(y // 100) % 3], .09, .14), by=6, bl=7, ba=.5, tepi=.25, dalam=.15)
    o['peti'] = K.jadi((540, 1660)); K = Sprite(); K.lapis(P(('M', 470, 962), ('C', 474, 906, 606, 906, 610, 962), ('L', 586, 962), ('C', 580, 932, 500, 932, 494, 962), ('Z',)), kertas('#2d1c14', .08), by=6, bl=7); K.lapis(kotak(230, 956, 620, 376, 26), kertas('#7a4a2c', .08, .08), by=18, bl=22); K.lapis(kotak(230, 1128, 620, 14), kertas('#3c2417', .06), by=3, bl=4, ba=.5, tepi=.1)
    for x in (330, 706): K.lapis(kotak(x, 950, 46, 388), kertas('#5b3520', .08, .08), by=5, bl=6, ba=.5); K.lapis(kotak(x - 6, 1108, 58, 52, 8), kertas('#b0904f', .06), by=5, bl=6)
    for a, b in ((236, 962), (786, 962), (236, 1270), (786, 1270)): K.lapis(kotak(a, b, 58, 56, 10), kertas('#4b2b1a', .08), by=4, bl=5, ba=.5)
    m = topeng(kotak(230, 956, 620, 376, 26)); K.lapis(P(('M', 220, 1210), ('C', 330, 1170, 420, 1240, 540, 1200), ('C', 660, 1170, 740, 1236, 860, 1196), ('L', 860, 1350), ('L', 220, 1350), ('Z',)), kertas('#1f120b', .05), ba=0, tepi=0, dalam=0, kasar=3, alpha=.42, potong=m); o['koper'] = K.jadi((540, 1332))
    K = Sprite(); K.lapis(kotak(414, 780, 252, 178, 6), kertas('#c46a72', .07, .04), by=12, bl=14); K.lapis(kotak(402, 752, 276, 50, 6), kertas('#d07b82', .07, .04), by=8, bl=9); K.lapis(kotak(520, 752, 40, 206), kertas('#ecdcae', .06), by=3, bl=4, ba=.5)
    for s in (-1, 1): K.lapis(P(('M', 540, 752), ('C', 540 + s * 30, 676, 540 + s * 124, 676, 540 + s * 104, 730), ('C', 540 + s * 90, 756, 540 + s * 40, 756, 540, 752), ('Z',)), kertas('#ecdcae', .06), by=6, bl=7)
    K.lapis(E(540, 748, 20, 18), kertas('#dcc88f', .06), by=4, bl=5); K.lapis(poli((566, 838), (716, 822), (722, 892), (572, 908)), kertas('#f0e6cc', .05), by=6, bl=7); K.datar(tulis('RARA', 645, 865, 42, putar=6), kertas('#5a2b2a'), kasar=.4); o['kado'] = K.jadi((540, 958))
    K = Sprite(); K.datar(banyak(P(('M', 498, 912), ('C', 500, 874, 584, 872, 592, 922), ('C', 598, 962, 578, 986, 574, 1016), ('C', 572, 1036, 582, 1056, 574, 1076), ('C', 562, 1104, 522, 1102, 514, 1074), ('C', 506, 1048, 522, 1030, 518, 1002), ('C', 514, 972, 496, 948, 498, 912), ('Z',)), E(508, 848, 16, 21), E(540, 836, 12, 16), E(564, 843, 10.5, 14), E(584, 858, 9.5, 12), E(599, 877, 8.5, 10.5)), kertas('#0d1216', .05), kasar=1.2, alpha=.92); o['jejak'] = K.jadi((540, 980))
    K = Sprite(); K.datar(P(('M', 260, 960), ('C', 300, 900, 470, 916, 560, 906), ('C', 720, 890, 830, 930, 820, 972), ('C', 800, 1030, 620, 1014, 520, 1026), ('C', 400, 1040, 270, 1020, 260, 960), ('Z',)), kertas('#1a242c', .05), kasar=2); o['genangan'] = K.jadi((540, 966)); return o
def foto_ibu(n='ib', luntur=0.0):
    """foto keluarga: Ibu (poros paku 540,714, ukuran sama dengan potret())"""
    k = ('ibu', n, luntur)
    if k not in _ptr2:
        w, h = 300, 372; x0, y0 = 390, 774; sp = {q: v for q, v in potret('bp').items() if q != '_h'}; sp['im'] = sp['im'].copy(); g = np.zeros((H, W, 3), np.uint8); g[:] = tuple(int(q) for q in warna('#a08d6c') / 1.6 * 255); orang_ibu(g, C0, n, (540, 1020), .55, .4, kepala=dict(senyum=True, luntur=luntur), kaki=None); c = rona('#d9bf94', .20, .95)(g.astype(np.float32)); ax, ay = x0 - sp['x'], y0 - sp['y']; sp['im'][ay:ay + h, ax:ax + w, :3] = np.clip(c[y0:y0 + h, x0:x0 + w], 0, 255).astype(np.uint8); _ptr2[k] = sp
    return _ptr2[k]
_ptr2 = {}
_hj = {}
def hujan(im, t, k=1.0, batas=None, seed=0, n=150):
    """garis hujan jatuh LURUS ke bawah (Bos 15 Des), di koordinat layar; batas = (x0, y0, x1, y1) layar"""
    x0, y0, x1, y1 = (int(max(0, q)) for q in batas) if batas else (0, 0, W, H); x1, y1 = min(W, x1), min(H, y1)
    if x1 - x0 < 8 or y1 - y0 < 8 or k <= 0: return
    if seed not in _hj: r = np.random.default_rng(seed + 50); _hj[seed] = (r.uniform(0, 1, 400), r.uniform(0, 1, 400), r.uniform(.75, 1.25, 400), r.uniform(.35, 1, 400))
    a, b, v, q = _hj[seed]; h = y1 - y0; L = np.zeros((h, x1 - x0), np.uint8); m = max(12, int(n * (x1 - x0) * h / (W * H)))
    for i in range(m):
        pj = int(70 + 80 * v[i]); y = (b[i] * (h + pj) + t * 2300 * v[i]) % (h + pj) - pj; x = int(a[i] * (x1 - x0)); cv2.line(L, (x * 8, int(y * 8)), (x * 8, int((y + pj) * 8)), int(150 * q[i]), 2 if q[i] > .7 else 1, cv2.LINE_AA, 3)
    d = im[y0:y1, x0:x1]; g = cv2.merge([cv2.convertScaleAbs(L, alpha=.42 * k), cv2.convertScaleAbs(L, alpha=.38 * k), cv2.convertScaleAbs(L, alpha=.33 * k)]); im[y0:y1, x0:x1] = cv2.add(d, g)
def halaman(im, cam, t, siapa='gi', x=562, y=884, s=.60, kepala=None, buka=0.0, tangan_=True, kado=False, alpha=1.0, gudang=False, dekat=0.0, siang=False):
    """luar rumah. Ibu berdiri di BALIK pagar, jarinya di atas papan. buka 0..1 = pintu pagar terayun ke dalam"""
    tempel(im, S['luar'], cam=cam)
    if siang: im[:] = cv2.addWeighted(cv2.convertScaleAbs(im, alpha=1.9), .55, np.full_like(im, (112, 122, 116)), .55, 0)
    if siapa and dekat <= 0:
        k = dict(kiri=(-104, 96), kanan=(104, 96), siku=(-1, 1)) if tangan_ else dict(kiri=(-112, 420), kanan=(112, 420)); h = orang_ibu(im, cam, siapa, (x, y), s, t, kepala=kepala, depan=(), kaki=None, alpha=alpha, **k)
    tempel(im, S['pagar'], cam=cam); b = eio(buka); tempel(im, S['pintu_pagar'], sx=1 - .74 * b, sy=1 + .10 * b, cam=cam)
    if siapa and dekat > 0: orang_ibu(im, cam, siapa, (x, y), s, t, kepala=kepala, kiri=(-112, 420), kanan=(112, 420), alpha=alpha); return   # sudah melewati pagar, berdiri tepat di luar jendela
    if siapa and kado: tempel(im, S['kado'], dx=x - 540, dy=1014 - 958, sx=.46, cam=cam)
    if siapa and tangan_:
        for q, sg in (('kiri', 1), ('kanan', -1)): wx, wy, _ = h[q]; tempel(im, S[f'tt_{siapa}_bulat'], dx=wx - NX, dy=wy - NY - 6 * s, sx=s * 1.05 * sg, sy=s * 1.05, cam=cam, alpha=alpha)
    if gudang: tempel(im, S['gudang_luar'], cam=cam)
def ruang_depan(cam, t, luar=None, gorden=0.0, foto='depan', kal=True, jam_=True, hj=1.0, redup=1.0):
    """dinding + jendela; luar(im) menggambar yang tampak di jendela; gorden 0 = terbuka, 1 = tertutup"""
    im = np.zeros((H, W, 3), np.uint8); (luar or (lambda q: halaman(q, cam, t, None)))(im); x, y, w, h = JX; a, b = layar(cam, x, y), layar(cam, x + w, y + h); hujan(im, t, hj, (*a, *b), 1); g = eio(gorden)
    for nm, sg in (('gorden_ki', 1), ('gorden_ka', -1)): tempel(im, S[nm], sx=.34 + .66 * g, sy=1, rot=.004 * halus(t, 1.1, sg), cam=cam)
    tempel(im, S['dinding_jendela'], cam=cam); tempel(im, S['kusen'], cam=cam)
    if foto: tempel(im, foto_ibu() if foto == 'depan' else S['balik_foto'], dx=150 - 540, dy=330 - 714, sx=.50, cam=cam)
    if kal: tempel(im, kalender('YOGYA', '1994'), dx=930 - 540, dy=330 - 640, sx=.50, rot=.006 * halus(t, 1), cam=cam)
    if jam_: tempel(im, S['jam_satu'], dx=0, dy=300 - 832, sx=.92, cam=cam)
    return im
@sprite('balik_foto')
def _balik_foto(): K = Sprite(); K.lapis(kotak(356, 740, 368, 440), kertas('#5b4129', .08, .14), by=12, bl=14); K.lapis(kotak(384, 768, 312, 384), kertas('#8b7450', .07, .06), by=3, bl=4, ba=.4); K.datar(banyak(G(5, (540, 768), (540, 1152)), G(5, (384, 960), (696, 960))), kertas('#5b4129'), alpha=.6); return dict(balik_foto=K.jadi((540, 714)))
@sprite('gi_bahu')
def _gi_bahu():
    k = '#c6bfb1'; K = Sprite()
    for x, dx, L, w in ((480, -16, 104, 35), (518, -6, 128, 37), (557, 4, 124, 37), (594, 15, 98, 33)):
        K.lapis(G(w, (x, 690), (x + dx * .2, 690 + L * .5, x + dx * .5, 690 + L * .75, x + dx, 690 + L)), kertas(k, .06, .03), by=7, bl=8, ba=.6, dalam=.26); K.lapis(E(x + dx, 690 + L - 1, w * .30, w * .40), kertas('#6f695f', .05), by=1, bl=2, ba=.3, tepi=.3, dalam=0, kasar=.4); K.datar(G(3, (x + dx * .3 - w * .3, 690 + L * .50), (x + dx * .35, 690 + L * .53, x + dx * .35, 690 + L * .53, x + dx * .4 + w * .3, 690 + L * .50)), kertas('#8a8377'), alpha=.75)
    K.lapis(P(('M', 458, 716), ('C', 452, 664, 480, 640, 536, 638), ('C', 592, 640, 620, 664, 614, 712), ('C', 596, 726, 576, 720, 556, 728), ('C', 536, 720, 516, 730, 496, 720), ('C', 482, 728, 468, 724, 458, 716), ('Z',)), kertas(k, .06, .03), by=5, bl=7, ba=.45, dalam=.2)
    for x in (480, 517, 556, 593): K.datar(G(3, (x - 9, 700), (x - 4, 692, x + 4, 692, x + 9, 700)), kertas('#8a8377'), alpha=.7)
    K.datar(banyak(G(7, (512, 816), (513, 870), (511, 912)), G(6, (561, 812), (562, 850), (561, 880)), E(511, 914, 6, 9), E(561, 882, 5, 8)), kertas('#1b1a19'), kasar=1.4, alpha=.62); return dict(gi_bahu=K.jadi((536, 690)))
@sprite('bp_murung')
def _murung(): K = Sprite(); K.datar(G(7, (492, 969), (520, 952, 562, 950, 594, 965)), kertas('#4d2a26')); return dict(bp_murung=K.jadi((540, 956)))
@sprite('jam_satu')
def _jam_satu():
    K = Sprite(); x, y, r = 540, 832, 96; K.lapis(E(x, y, r, r), kertas('#5a3b26', .08, .12), by=12, bl=14); K.lapis(E(x, y, r * .82, r * .82), kertas('#e6dabd', .04), by=2, bl=3, tepi=0, dalam=.25); K.datar(banyak(*[G(6 if i % 3 == 0 else 3.5, (x + r * .62 * math.sin(a), y - r * .62 * math.cos(a)), (x + r * .73 * math.sin(a), y - r * .73 * math.cos(a))) for i, a in enumerate(np.arange(12) * math.pi / 6)]), kertas('#3a2a1e')); a = math.pi / 6
    K.datar(banyak(G(9, (x, y), (x + r * .38 * math.sin(a), y - r * .38 * math.cos(a))), G(5.5, (x, y), (x, y - r * .60)), E(x, y, 7, 7)), kertas('#1d1612')); return dict(jam_satu=K.jadi((540, 832)))
