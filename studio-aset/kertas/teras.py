"""CERITA 14 'Tunggu di Luar' (Cirebon 1996): Bi Inah (hidup & hantu hitam-putih yang selalu basah kuyup), ruang tamu bertegel, teras yang kehujanan, handuk Rara.
Cacatnya punya sebab: ia menunggu gaji di luar waktu hujan deras, jadi airnya tidak pernah berhenti menetes dan kulitnya keriput karena terlalu lama basah. Tanpa luka, tanpa darah.
Denah: dari DALAM pintu depan di kiri, jendela di kanan. Dari TERAS (kamera berbalik arah) jendela di kiri, pintu di kanan. KAMAR RARA = pintu di ujung ruang tamu."""
from nanti import *
from nanti import _abu
import pagar as _pg, tokoh as _tk
from pagar import IB, ibu, _kaki_polos
from tangga import _lukis, _daf
from sumur import tetes
from benda import _papan_dinding
from tokoh import _redup
FOTO = (.96, .92, .86)
# ---------------------------------------------------------------- Bi Inah: in = hidup, ih = hantu. Letak mata & mulut sama dengan Ibu, jadi memakai ibu()
IB.update({'in': dict(kulit='#ad7c5a', gelap='#83583f', rambut='#2b2224', baju=('#7a4b3a', '#c08e62'), bawah=('#3d4a3c', '#7f8c66'), kerah='#d6c294', mata='#efe8d6', bibir='#8a4c42', kain=('#a8623c', '#e0b56e')), 'ih': dict(kulit='#9f998d', gelap='#716c63', rambut='#2f2d2b', baju=('#6b675f', '#4f4b45'), bawah=('#5c5850', '#45423c'), kerah='#9a958a', mata='#dcd7cb', bibir='#4d4843', kain=('#7b766c', '#a9a497'))})
for _n in ('in', 'ih'): UK[_n] = dict(hip=430, bahu=(100, 66), L=(192, 186), kulit=IB[_n]['kulit'])
def _bunga(s=70):
    def f(c):
        for j in range(-1, H // s + 2):
            for i in range(-1, W // s + 2):
                x, y = i * s + (j % 2) * s * .5, j * s
                for a in range(5): c.save(); c.translate(x, y); c.rotate(a * math.tau / 5 + j); c.translate(s * .17, 0); c.scale(s * .15, s * .09); c.arc(0, 0, 1, 0, 6.2832); c.restore(); c.fill()
    return f
def _inah_kepala(n):
    """poros dagu (540,1015): kerudung kain bunga diikat di tengkuk, sedikit rambut keluar di dahi"""
    q = IB[n]; h = n == 'ih'; o = {}; kn = pola(_bunga(), *q['kain']); rb = kertas(q['rambut'], .12, .18); K = Sprite()
    K.lapis(P(('M', 540, 492), ('C', 372, 488, 338, 640, 348, 800), ('C', 354, 900, 372, 980, 420, 1060), ('L', 660, 1060), ('C', 708, 980, 726, 900, 732, 800), ('C', 742, 640, 708, 488, 540, 492), ('Z',)), kn, by=12, bl=14)
    for s in (-1, 1): K.lapis(P(('M', 540 + s * 120, 1010), ('C', 540 + s * 190, 1040, 540 + s * 206, 1110, 540 + s * 188, 1186), ('L', 540 + s * 150, 1160), ('L', 540 + s * 122, 1196), ('C', 540 + s * 130, 1120, 540 + s * 120, 1070, 540 + s * 84, 1040), ('Z',)), kn, by=8, bl=9)
    o[n + '_belakang'] = K.jadi((540, 1015)); K = Sprite(); K.lapis(P(('M', 384, 760), ('C', 378, 620, 446, 556, 540, 556), ('C', 634, 556, 702, 620, 696, 760), ('C', 694, 890, 632, 1002, 540, 1018), ('C', 448, 1002, 386, 890, 384, 760), ('Z',)), kertas(q['kulit'], .06, .03), by=14, bl=16, dalam=.36)
    for cx in (464, 616): K.datar(E(cx, 792, 62, 54), kertas('#74483d' if not h else '#5a564e', .05), alpha=.5 if not h else .82); K.lapis(E(cx, 784, 40, 36), kertas(q['mata'], .035), by=5, bl=5, ba=.6, tepi=.25, dalam=.3, kasar=.6)
    K.lapis(P(('M', 531, 796), ('C', 520, 848, 500, 866, 513, 884), ('C', 528, 896, 554, 896, 568, 883), ('C', 580, 866, 560, 848, 549, 796), ('Z',)), kertas(q['gelap']), by=5, bl=6, ba=.5, dalam=.1)
    for s in (-1, 1): K.datar(banyak(G(4, (540 + s * 50, 880), (540 + s * 80, 902, 540 + s * 86, 926, 540 + s * 76, 952)), G(3.2, (540 + s * 116, 806), (540 + s * 132, 810), (540 + s * 144, 804))), kertas(q['gelap']), alpha=.75)
    K.lapis(P(('M', 540, 560), ('C', 470, 566, 412, 630, 396, 742), ('C', 408, 690, 440, 640, 486, 616), ('C', 520, 602, 566, 602, 598, 618), ('C', 644, 642, 674, 690, 684, 742), ('C', 668, 630, 610, 566, 540, 560), ('Z',)), rb, by=5, bl=6)
    if h:
        for a, w in (((452, 628, 440, 700, 452, 770, 436, 858), 9), ((508, 604, 500, 660, 512, 700, 504, 742), 7), ((640, 640, 656, 720, 642, 800, 660, 900), 10), ((590, 612, 598, 640, 590, 668, 596, 700), 6)): K.lapis(G(w, a[:2], a[2:]), rb, by=3, bl=4, ba=.5, tepi=.1, dalam=0)      # rambut basah menempel
    K.lapis(P(('M', 540, 486), ('C', 372, 484, 334, 640, 346, 812), ('C', 350, 884, 366, 950, 392, 1000), ('C', 384, 900, 376, 800, 392, 720), ('C', 412, 626, 470, 580, 540, 578), ('C', 610, 580, 668, 626, 688, 720), ('C', 704, 800, 696, 900, 688, 1000), ('C', 714, 950, 730, 884, 734, 812), ('C', 746, 640, 708, 484, 540, 486), ('Z',)), kn, by=11, bl=12, tepi=.4)
    K.datar(banyak(G(5, (540, 500), (440, 520, 384, 620, 372, 760)), G(5, (540, 500), (640, 520, 696, 620, 708, 760))), kertas(_redup(q['kain'][0], .6)), alpha=.5); sp = K.jadi((540, 1015))
    if h:                                                       # jalur air: garis terang tipis yang mengalir turun, bekas basah gelap di kerudung
        sp = _lukis(sp, banyak(*[E(x, y, a, b) for x, y, a, b in ((420, 560, 60, 40), (640, 540, 70, 34), (366, 760, 16, 70), (716, 780, 14, 80))]), '#2b2927', .38, 2.6); sp = _lukis(sp, banyak(*[G(w, (x, y0), (x + 5, (y0 + y1) / 2 - 20, x - 5, (y0 + y1) / 2 + 20, x + 1, y1)) for x, y0, y1, w in ((420, 700, 930, 5), (556, 610, 760, 4), (500, 900, 1000, 4.5), (662, 740, 950, 5), (584, 890, 1006, 4), (396, 800, 900, 3.5))]), '#e9ecec', .62, 1.0)
        sp = _lukis(sp, banyak(*[G(2.6, (x - 13, y), (x - 4, y - 5, x + 4, y - 5, x + 13, y)) for x, y in ((464, 842), (464, 852), (616, 842), (616, 852), (540, 976), (540, 986), (440, 890), (640, 890))]), '#4d4942', .7, .6)
    o[n + '_kepala'] = sp
    for k, cx in (('_pki', 464), ('_pka', 616)): K = Sprite(); K.datar(E(cx, 786, 10.5, 10.5), kertas('#120d10', .03), kasar=.4); o[n + k] = K.jadi((cx, 786))
    for k, cx in (('_kki', 464), ('_kka', 616)): K = Sprite(); K.lapis(P(('M', cx - 46, 740), ('L', cx + 46, 740), ('L', cx + 44, 774), ('C', cx + 22, 784, cx - 22, 784, cx - 44, 774), ('Z',)), kertas(_redup(q['kulit'], .88), .06), by=5, bl=5, ba=.5); o[n + k] = K.jadi((cx, 740))
    K = Sprite(); K.lapis(banyak(G(7, (422, 744), (446, 720, 484, 720, 504, 734)), G(7, (576, 734), (596, 720, 634, 720, 658, 744))), kertas(q['rambut']), by=3, bl=3, ba=.3, tepi=0, dalam=0); o[n + '_alis'] = K.jadi((540, 734))
    K = Sprite(); K.lapis(P(('M', 498, 948), ('C', 516, 936, 531, 938, 540, 943), ('C', 549, 938, 564, 936, 582, 948), ('C', 564, 963, 516, 963, 498, 948), ('Z',)), kertas(q['bibir'], .06), by=2, bl=3, ba=.4, tepi=.1, dalam=0, kasar=.5); K.datar(G(3.6, (500, 951), (528, 947, 552, 947, 580, 951)), kertas('#2a1614' if not h else '#1d1b19')); o[n + '_m0'] = K.jadi((540, 946))
    K = Sprite(); K.lapis(E(540, 948, 35, 25), kertas(q['bibir'], .05), by=3, bl=3, ba=.4, tepi=.2, dalam=0, kasar=.5); K.datar(E(540, 949, 27, 18), kertas('#160a0a')); o[n + '_m1'] = K.jadi((540, 936))
    K = Sprite(); K.datar(G(7, (482, 930), (508, 960, 572, 960, 598, 930)), kertas(q['bibir'])); o[n + '_ms'] = K.jadi((540, 946)); return o
def _inah_badan(n):
    if n == 'in': return _pg._ibu_badan(n)
    asli = _pg._sandal
    try: _pg._sandal = _kaki_polos; o = _pg._ibu_badan(n)       # hantunya telanjang kaki: sama dengan jejaknya
    finally: _pg._sandal = asli
    r = np.random.default_rng(4)
    for k, y0, y1 in (('tb_ih', 330, 760), ('tk_ih', 720, 1150)): o[k] = _lukis(o[k], banyak(*[E(x, y0 + r.uniform(0, y1 - y0), r.uniform(16, 34), r.uniform(50, 110)) for x in np.linspace(420, 660, 7)]), '#1f1e1c', .34, 2.8); o[k] = _lukis(o[k], banyak(*[G(4, (x, y0 + 60), (x + r.uniform(-8, 8), (y0 + y1) / 2), (x + r.uniform(-10, 10), y1)) for x in (450, 520, 600, 640)]), '#dfe3e3', .34, 1.0)
    return o
for _n in ('in', 'ih'):
    _s = str(IB[_n]) + inspect.getsource(_pg._ibu_badan) + inspect.getsource(_tk._tgn); _daf(f'inb_{_n}', (lambda n=_n: _inah_badan(n)), [f'tb_{_n}', f'tk_{_n}', f'tl_{_n}'], _s + 'b'); _daf(f'int_{_n}', (lambda n=_n: _tk._tgn(n)), [f'tt_{_n}_bulat', f'tt_{_n}_buka'], _s + 't'); _daf(f'ink_{_n}', (lambda n=_n: _inah_kepala(n)), [f'{_n}_{q}' for q in ('belakang', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1', 'ms')], _s + 'k')
@sprite('hd_bahu', 'hd_lipat', 'pel', 'koran', 'cangkir14')
def _benda14():
    kn = pola(lurik(46, .42, 0), '#d98a7c', '#f0dcc0'); o = {}; K = Sprite()      # handuk di bahu, koordinat badan (pangkal leher 540,300)
    for s in (-1, 1): K.lapis(P(('M', 540 + s * 20, 306), ('C', 540 + s * 60, 292, 540 + s * 124, 312, 540 + s * 134, 366), ('L', 540 + s * 138, 640), ('L', 540 + s * 44, 650), ('C', 540 + s * 50, 520, 540 + s * 46, 420, 540 + s * 20, 306), ('Z',)), kn, by=9, bl=11, tepi=.4); K.lapis(banyak(*[G(5, (540 + s * (50 + i * 11), 644), (540 + s * (50 + i * 11), 668)) for i in range(8)]), kertas('#f0dcc0'), by=3, bl=4, ba=.4)
    K.lapis(P(('M', 446, 330), ('C', 470, 280, 610, 280, 634, 330), ('C', 600, 356, 480, 356, 446, 330), ('Z',)), kn, by=5, bl=7); o['hd_bahu'] = K.jadi((540, 300)); K = Sprite(); K.lapis(kotak(380, 880, 320, 170, 26), kn, by=13, bl=15, tepi=.45); K.lapis(kotak(376, 960, 328, 92, 24), kn, by=8, bl=9, ba=.5, tepi=.4); o['hd_lipat'] = K.jadi((540, 965))
    K = Sprite(); K.lapis(poli((531, 420), (549, 420), (552, 1420), (528, 1420)), kertas('#8a6242', .08, .1), by=8, bl=9, tepi=.4); r = np.random.default_rng(2); K.lapis(banyak(*[G(17, (540 + (i - 6) * 8, 1412), (540 + (i - 6) * 18, 1470), (540 + (i - 6) * 21 + r.uniform(-6, 6), 1530 + r.uniform(-10, 10))) for i in range(13)]), kertas('#c4bba4', .1, .1), by=6, bl=7, ba=.6, dalam=.3); K.lapis(kotak(486, 1396, 108, 30, 8), kertas('#4d6a72', .07), by=5, bl=6); o['pel'] = K.jadi((540, 760))
    K = Sprite(); K.lapis(poli((330, 900), (748, 880), (760, 960), (340, 984)), kertas('#cfc8b4', .06, .05), by=10, bl=12, tepi=.5); K.datar(banyak(*[G(5, (360 + i * 62, 912 - i * 3), (404 + i * 62, 910 - i * 3)) for i in range(6)], *[G(3, (360 + i * 62, y - i * 3), (406 + i * 62, y - 2 - i * 3)) for i in range(6) for y in (928, 940, 952, 964)]), kertas('#4a463e'), kasar=.5, alpha=.75); o['koran'] = K.jadi((540, 930))
    K = Sprite(); K.lapis(lambda c: (c.set_line_width(13), c.arc(604, 962, 25, -1.4, 1.5), c.stroke()), kertas('#e3dcc8'), by=4, bl=5); K.lapis(P(('M', 480, 920), ('L', 600, 920), ('C', 598, 985, 580, 1006, 540, 1008), ('C', 500, 1006, 482, 985, 480, 920), ('Z',)), kertas('#e3dcc8', .05), by=8, bl=9); K.lapis(E(540, 920, 60, 13), kertas('#6b3c22'), by=0, ba=0, tepi=.3); o['cangkir14'] = K.jadi((540, 960)); return o
def inah(im, cam, n, xy, s, t, kepala=None, handuk=False, tts=True, **k):
    """badan utuh; xy = pangkal leher; handuk = handuk Rara di bahunya; tts = air menetes (hanya hantu)"""
    kp = dict(kepala or {}); n == 'in' and kp.setdefault('tutup', kedip(t, 4, 3.8)); ibu(im, cam, n, (xy[0], xy[1] - 10 * s), s, t, rot=kp.get('rot', 0), belakang=True); d = k.pop('depan', ('kiri', 'kanan')); h = orang(im, cam, n, xy, s, t, kepala='kosong', depan=() if handuk else d, **k)
    handuk and tempel(im, S['hd_bahu'], dx=xy[0] - NX, dy=xy[1] - NY, sx=s, cam=cam); ibu(im, cam, n, h['kepala'], s, t, **kp)
    if n == 'ih' and tts: tetes(im, cam, t, [(xy[0] + a * s, xy[1] + b * s, w, j * s) for a, b, w, j in ((-176, 60, .1, 700), (176, 70, .9, 700), (-20, 18, 1.4, 500), (-124, 500, .5, 380), (126, 510, 1.7, 380))], .95 * s ** .5)
    return h
# ---------------------------------------------------------------- ruang tamu dari dalam: pintu depan kiri, jendela kanan
PD, JD = (96, 330, 344, 1012), (640, 420, 340, 430)               # lubang pintu & jendela (x, y, lebar, tinggi)
LTD = 1340                                                      # garis lantai ruang tamu
def _tegel(K, y0, y1, k=1.0, vx=540):
    """lantai tegel berpola, menyempit menjauh"""
    K.lapis(kotak(-20, y0, 1120, y1 - y0 + 20), kertas('#8f8a78', .06, .05), by=-6, bl=12, tepi=.2, dalam=0); ys = [y0 + (y1 - y0) * (i / 7) ** 1.55 for i in range(8)]; X_ = lambda q, y: vx + q * (118 + 150 * (y - y0) / (y1 - y0)) * k
    for j in range(7):
        a, b = ys[j], ys[j + 1]
        for i in range(-7, 7):
            if (i + j) % 2: K.datar(poli((X_(i, a), a), (X_(i + 1, a), a), (X_(i + 1, b), b), (X_(i, b), b)), kertas('#5f6f6c', .06, .05), alpha=.9)
            xm = [(X_(i + .5, a), a + (b - a) * .14), (X_(i + .86, (a + b) / 2), (a + b) / 2), (X_(i + .5, b), b - (b - a) * .14), (X_(i + .14, (a + b) / 2), (a + b) / 2)]; K.datar(poli(*xm), kertas('#b5a27c' if (i + j) % 2 else '#8a4f3f', .06), alpha=.62)
        K.datar(G(3, (-20, b), (1100, b)), kertas('#4d4a40'), alpha=.6)
    for i in range(-7, 8): K.datar(G(3, (X_(i, y0), y0), (X_(i, y1), y1)), kertas('#4d4a40'), alpha=.6)
@sprite('td_latar', 'td_luar', 'td_daun', 'td_kusen', 'td_kursi', 'td_jejak')
def _dalam14():
    o = {}; K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#4a4634', .07, .05), ba=0, tepi=0, dalam=0); K.lapis(kotak(-20, -20, 1120, 960), kertas('#8a7c54', .06, .05), ba=0, tepi=0, dalam=.1); r = np.random.default_rng(5)
    K.datar(banyak(*[E(r.uniform(0, W), r.uniform(0, 900), r.uniform(40, 130), r.uniform(12, 40)) for _ in range(9)]), kertas('#a0915f'), kasar=3, alpha=.25); K.lapis(kotak(-20, 930, 1120, LTD - 920), kertas('#466260', .07, .05), by=0, bl=6, tepi=.2); K.lapis(kotak(-20, 918, 1120, 26), kertas('#5a3f2b', .08, .14), by=8, bl=9, tepi=.4); K.lapis(kotak(-20, LTD - 34, 1120, 36), kertas('#4b3525', .08, .14), by=5, bl=6); _tegel(K, LTD, 1960)
    x, y, w, h = PD; K.lapis(kotak(x - 34, y - 34, w + 68, h + 44), kertas('#5b3f2a', .08, .15), by=14, bl=16, tepi=.45); K.datar(kotak(x, y, w, h + 8), kertas('#171d24')); x, y, w, h = JD; K.lapis(kotak(x - 32, y - 32, w + 64, h + 64), kertas('#5b3f2a', .08, .15), by=14, bl=16, tepi=.45); K.datar(kotak(x, y, w, h), kertas('#1c2630')); o['td_latar'] = opak(K)
    K = Sprite(); x, y, w, h = PD; K.lapis(kotak(x, y, w, h + 8), kertas('#1e2a36', .06), ba=0, tepi=0, dalam=.25); K.lapis(kotak(x, y + 720, w, h - 712), kertas('#2c332f', .08), by=0, bl=5, tepi=.1); x2, y2, w2, h2 = JD; K.lapis(kotak(x2, y2, w2, h2), kertas('#223040', .06), ba=0, tepi=0, dalam=.25)
    K.lapis(P(('M', x2, y2 + 300), ('C', x2 + 90, y2 + 250, x2 + 130, y2 + 300, x2 + 200, y2 + 270), ('C', x2 + 260, y2 + 246, x2 + 300, y2 + 290, x2 + w2, y2 + 268), ('L', x2 + w2, y2 + h2), ('L', x2, y2 + h2), ('Z',)), kertas('#16211f', .08), by=4, bl=7); K.lapis(P(('M', x, y + 560), ('C', x + 110, y + 500, x + 200, y + 570, x + w, y + 530), ('L', x + w, y + 726), ('L', x, y + 726), ('Z',)), kertas('#16211f', .08), by=4, bl=7); o['td_luar'] = K.jadi((540, 960))
    def daun(K, x, y, w, h, gagang):
        K.lapis(kotak(x, y, w, h), kertas('#6d4a30', .08, .16), by=8, bl=10, tepi=.35, dalam=.2)
        for a, b, c, d in ((.12, .05, .33, .26), (.55, .05, .33, .26), (.12, .36, .33, .24), (.55, .36, .33, .24), (.12, .66, .33, .28), (.55, .66, .33, .28)): K.lapis(kotak(x + a * w, y + b * h, c * w, d * h, 6), kertas('#5c3d27', .08, .16), by=-4, bl=6, ba=.55, tepi=.3)
        gx = x + gagang * w; K.lapis(kotak(gx - 13, y + .50 * h, 26, 92, 8), kertas('#a88b4c', .06, .06), by=4, bl=5, tepi=.5); K.lapis(G(15, (gx, y + .50 * h + 26), (gx + (52 if gagang < .5 else -52), y + .50 * h + 28)), kertas('#c0a35c', .06), by=6, bl=6, tepi=.5); K.datar(E(gx, y + .50 * h + 70, 5, 7), kertas('#15100c'))
    K = Sprite(); daun(K, *PD[:3], PD[3] + 6, .87); o['td_daun'] = K.jadi((PD[0], 960))
    K = Sprite(); K.lapis(banyak(kotak(x2 + w2 / 2 - 8, y2, 16, h2), kotak(x2, y2 + h2 * .5 - 7, w2, 14)), kertas('#5b3f2a', .08, .1), by=5, bl=6, ba=.5); K.lapis(poli((x2 - 46, y2 + h2 + 24), (x2 + w2 + 46, y2 + h2 + 20), (x2 + w2 + 50, y2 + h2 + 54), (x2 - 50, y2 + h2 + 58)), kertas('#6c4c33', .08, .14), by=12, bl=13, tepi=.4); o['td_kusen'] = K.jadi((540, 960))
    K = Sprite()                                                 # kursi tamu rotan & meja kecil bertaplak megamendung
    K.lapis(P(('M', 620, 1000), ('C', 640, 960, 1020, 956, 1040, 1000), ('L', 1052, 1240), ('L', 610, 1240), ('Z',)), kertas('#a07b48', .08, .12), by=12, bl=14, tepi=.4); K.datar(banyak(*[G(4, (646 + i * 36, 990), (642 + i * 37, 1230)) for i in range(11)], *[G(4, (624, y), (1040, y - 3)) for y in range(1020, 1230, 34)]), kertas('#6b4c28'), alpha=.6); K.lapis(kotak(596, 1190, 476, 78, 26), pola(megamendung(74), '#7e3b36', '#c08d6d'), by=12, bl=13, tepi=.35)
    for a in (610, 1020): K.lapis(kotak(a, 1100, 34, 320, 10), kertas('#8a673a', .08, .12), by=8, bl=9, tepi=.4)
    K.lapis(kotak(620, 1262, 420, 40), kertas('#8a673a', .08, .12), by=5, bl=6); o['td_kursi'] = K.jadi((830, 1420))
    K = Sprite(); K.datar(banyak(P(('M', 498, 912), ('C', 500, 874, 584, 872, 592, 922), ('C', 598, 962, 578, 986, 574, 1016), ('C', 572, 1036, 582, 1056, 574, 1076), ('C', 562, 1104, 522, 1102, 514, 1074), ('C', 506, 1048, 522, 1030, 518, 1002), ('C', 514, 972, 496, 948, 498, 912), ('Z',)), E(508, 848, 16, 21), E(540, 836, 12, 16), E(564, 843, 10.5, 14), E(584, 858, 9.5, 12), E(599, 877, 8.5, 10.5)), kertas('#1b2a31', .05), kasar=1.2, alpha=.90); K.datar(banyak(G(7, (522, 900), (526, 940), (536, 980)), E(545, 1072, 9, 13)), kertas('#cfe0e2'), kasar=1.0, alpha=.55); o['td_jejak'] = K.jadi((540, 980)); return o
def jejak(im, cam, titik, q, tuju=1):
    """jejak kaki telanjang basah: titik (x, y, skala, putar); q = berapa yang sudah muncul (pecahan = sedang muncul). tuju 1 = jari kaki ke arah penonton"""
    for i, (x, y, s, r) in enumerate(titik):
        a = eio(min(1, max(0, q - i)) * 1.4)
        if a > .02: sg = 1 if i % 2 else -1; tempel(im, S['td_jejak'], dx=x + sg * 95 * s - 540, dy=y - 980, rot=r, sx=sg * 1.35 * s * (.86 + .14 * a), sy=-tuju * 1.35 * s * .62 * (.86 + .14 * a), cam=cam, alpha=a)
def genang(im, cam, x, y, s, a=.8): tempel(im, S['genangan'], dx=x - 540, dy=y - 966, sx=s, sy=s * .55, cam=cam, alpha=a)
MASUK = [(268, 1400, .30, -.30), (330, 1444, .34, -.42), (404, 1498, .40, -.46), (492, 1560, .47, -.46), (592, 1636, .55, -.44), (704, 1730, .65, -.40), (830, 1840, .76, -.36)]
def ruang_tamu(cam, t, buka=0.0, hujan_=0.0, luar=None, kursi=True, siang=False):
    """buka 0..1 = pintu depan terbuka ke dalam; luar(im) = yang tampak di luar pintu/jendela"""
    im = kosong('td_latar', cam); tempel(im, S['td_luar'], cam=cam)
    if siang: x, y, w, h = JD; a, b = layar(cam, x, y), layar(cam, x + w, y + h); s = np.s_[max(0, int(a[1])):max(0, int(b[1])), max(0, int(a[0])):max(0, int(b[0]))]; im[s] = cv2.addWeighted(im[s], .5, np.full_like(im[s], (112, 124, 118)), .8, 0) if im[s].size else im[s]
    if luar:
        lp = im.copy(); luar(lp)
        for x, y, w, h in ((PD[0], PD[1], PD[2], PD[3] + 8), JD): a, b = layar(cam, x, y), layar(cam, x + w, y + h); s = np.s_[max(0, int(a[1])):max(0, int(b[1])), max(0, int(a[0])):max(0, int(b[0]))]; im[s] = lp[s]
    if hujan_:
        for i, (x, y, w, h) in enumerate((PD, JD)): _pg.hujan(im, t, hujan_, (*layar(cam, x, y), *layar(cam, x + w, y + h)), i + 1)
    b = eio(buka); tempel(im, S['td_daun'], sx=1 - .80 * b, sy=1, cam=cam); tempel(im, S['td_kusen'], cam=cam); kursi and tempel(im, S['td_kursi'], cam=cam); return im
# ---------------------------------------------------------------- teras dari luar: jendela kiri, pintu kanan (kamera berbalik arah)
PT, JT_ = (566, 356, 372, 1052), (110, 470, 330, 420)
LTT = 1408                                                      # lantai teras; tanah mulai 1560
@sprite('tt_latar', 'tt_isi', 'tt_gelap', 'tt_daun14', 'tt_kisi', 'tt_atap')
def _teras():
    o = {}; K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#3a4644', .07, .05), ba=0, tepi=0, dalam=0); K.lapis(kotak(-20, -20, 1120, 1080), kertas('#7f8a78', .06, .05), ba=0, tepi=0, dalam=.1); K.lapis(kotak(-20, 1050, 1120, 370), kertas('#4a5a58', .08, .06), by=0, bl=6, tepi=.2)
    for i in range(9): K.datar(G(4, (-20 + i * 134 + (i % 2) * 20, 1060), (-10 + i * 134, 1410)), kertas('#33403e'), alpha=.4)
    _tegel(K, LTT, 1572, .8); K.lapis(kotak(-20, 1566, 1120, 44), kertas('#6d6a5c', .08, .06), by=8, bl=10, tepi=.35); K.lapis(kotak(-20, 1606, 1120, 360), kertas('#3d3a30', .11, .06), by=-5, bl=10, tepi=.1)
    for x, y, a, b in ((250, 1700, 230, 34), (760, 1780, 280, 40), (420, 1880, 200, 30)): K.lapis(E(x, y, a, b), kertas('#52616a', .05), by=-3, bl=5, tepi=.4, dalam=0, kasar=1.8)
    for x, y, w, h in (PT, JT_): K.lapis(kotak(x - 34, y - 34, w + 68, h + (34 if h > 900 else 68)), kertas('#5b3f2a', .08, .15), by=14, bl=16, tepi=.45); K.datar(kotak(x, y, w, h), kertas('#14110f'))
    o['tt_latar'] = opak(K); K = Sprite(); x, y, w, h = PT; K.lapis(kotak(x, y, w, h), kertas('#b08a50', .05), ba=0, tepi=0, dalam=.12); K.lapis(kotak(x, y + 560, w, 330), kertas('#5b7a74', .06), by=0, bl=4, tepi=.2); K.lapis(poli((x, y + 884), (x + w, y + 884), (x + w, y + h), (x, y + h)), kertas('#a89c80', .06), by=-3, bl=5)
    K.datar(banyak(*[poli((x + i * 74, y + 884), (x + 37 + i * 74, y + 884), (x + 26 + i * 80, y + 960), (x - 16 + i * 80, y + 960)) for i in range(5)], *[poli((x + 40 + i * 92, y + 960), (x + 84 + i * 92, y + 960), (x + 90 + i * 100, y + h), (x + 40 + i * 100, y + h)) for i in range(4)]), kertas('#6d7d78'), alpha=.7); K.datar(banyak(P(('M', x + 60, y + 900), ('L', x + 130, y + 900), ('L', x + 90, y + h), ('L', x + 10, y + h), ('Z',))), kertas('#f2e3b8'), kasar=2, alpha=.35)      # lantai mengilap baru dipel
    a, b, c, d = JT_; K.lapis(kotak(a, b, c, d), kertas('#c89a58', .05), ba=0, tepi=0, dalam=.12); o['tt_isi'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(kotak(x, y, w, h), kertas('#26282a', .06), ba=0, tepi=0, dalam=.3); K.lapis(poli((x, y + 884), (x + w, y + 884), (x + w, y + h), (x, y + h)), kertas('#454a49', .06), by=-3, bl=5); K.lapis(kotak(a, b, c, d), kertas('#24272b', .05), ba=0, tepi=0, dalam=.3); o['tt_gelap'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(kotak(x, y, w, h), kertas('#6d4a30', .08, .16), by=8, bl=10, tepi=.35, dalam=.2)
    for q in ((.12, .05, .33, .26), (.55, .05, .33, .26), (.12, .36, .33, .24), (.55, .36, .33, .24), (.12, .66, .33, .28), (.55, .66, .33, .28)): K.lapis(kotak(x + q[0] * w, y + q[1] * h, q[2] * w, q[3] * h, 6), kertas('#5c3d27', .08, .16), by=-4, bl=6, ba=.55, tepi=.3)
    gx = x + .10 * w; K.lapis(kotak(gx - 14, y + .50 * h, 28, 96, 8), kertas('#a88b4c', .06, .06), by=4, bl=5, tepi=.5); K.lapis(G(16, (gx, y + .50 * h + 28), (gx + 56, y + .50 * h + 30)), kertas('#c0a35c', .06), by=6, bl=6, tepi=.5); K.datar(E(gx, y + .50 * h + 74, 5, 7), kertas('#15100c')); o['tt_daun14'] = K.jadi((x + w, 960))
    K = Sprite(); K.lapis(banyak(kotak(a + c / 2 - 8, b, 16, d), kotak(a, b + d * .5 - 7, c, 14)), kertas('#5b3f2a', .08, .1), by=5, bl=6, ba=.5); K.lapis(poli((a - 46, b + d + 24), (a + c + 46, b + d + 20), (a + c + 50, b + d + 54), (a - 50, b + d + 58)), kertas('#6c4c33', .08, .14), by=12, bl=13, tepi=.4); o['tt_kisi'] = K.jadi((540, 960))
    K = Sprite()                                                 # tepi atap genteng
    for j in range(3):
        for i in range(-1, 12): X_, Y_ = i * 100 + (j % 2) * 50, 150 - j * 74; K.lapis(P(('M', X_, Y_ - 90), ('L', X_ + 98, Y_ - 90), ('L', X_ + 98, Y_ + 10), ('C', X_ + 80, Y_ + 46, X_ + 18, Y_ + 46, X_, Y_ + 10), ('Z',)), kertas(('#7a4632', '#6d3d2b', '#84503a')[(i + j) % 3], .09, .1), by=9, bl=10, tepi=.35, dalam=.2)
    o['tt_atap'] = K.jadi((540, 100)); return o
def teras(cam, t, nyala=True, daun_=None, dalam=None, di_jendela=None):
    """daun_ None = pintu terbuka, 0..1 = seberapa tertutup; dalam(im) = orang di ambang pintu; di_jendela(im) = yang tampak di jendela"""
    im = kosong('tt_latar', cam); tempel(im, S['tt_isi' if nyala else 'tt_gelap'], cam=cam)
    if di_jendela: lp = im.copy(); di_jendela(lp); x, y, w, h = JT_; a, b = layar(cam, x, y), layar(cam, x + w, y + h); s = np.s_[max(0, int(a[1])):max(0, int(b[1])), max(0, int(a[0])):max(0, int(b[0]))]; im[s] = lp[s]
    tempel(im, S['tt_kisi'], cam=cam); dalam and dalam(im); daun_ is not None and tempel(im, S['tt_daun14'], sx=.12 + .88 * eio(daun_), sy=1, cam=cam); return im
def hujan_teras(im, cam, t, k=1.0):
    """hujan jatuh di depan teras (halaman), air juga menetes rapat dari tepi atap"""
    tempel(im, S['tt_atap'], cam=cam); bx = layar(cam, PT[0] - 40, 0)[0]; by = layar(cam, 0, 1572)[1]      # ambang pintu terlindung atap: hujan hanya di halaman
    _pg.hujan(im, t, 1.2 * k, (0, layar(cam, 0, 150)[1], bx, H), 3, 210); _pg.hujan(im, t, 1.0 * k, (bx, by, W, H), 4, 170); tetes(im, cam, t, [(40 + i * 96, 190, (i * .37) % 1.9, 1400) for i in (0, 1, 4, 5)], .8)
# ---------------------------------------------------------------- pintu kamar Rara
PK = (300, 210, 480, 1120)
@sprite('tk14_latar', 'tk14_daun')
def _kamar14():
    x, y, w, h = PK; K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#4a4634', .07, .05), ba=0, tepi=0, dalam=0); K.lapis(kotak(-20, -20, 1120, 960), kertas('#8a7c54', .06, .05), ba=0, tepi=0, dalam=.1); K.lapis(kotak(-20, 930, 1120, 420), kertas('#466260', .07, .05), by=0, bl=6, tepi=.2); K.lapis(kotak(-20, 918, 1120, 26), kertas('#5a3f2b', .08, .14), by=8, bl=9, tepi=.4); K.lapis(kotak(-20, 1306, 1120, 36), kertas('#4b3525', .08, .14), by=5, bl=6); _tegel(K, 1340, 1960)
    K.lapis(kotak(x - 38, y - 38, w + 76, h + 48), kertas('#5b3f2a', .08, .15), by=14, bl=16, tepi=.45); K.datar(kotak(x, y, w, h + 12), kertas('#0f1012')); o = dict(tk14_latar=opak(K)); K = Sprite(); K.lapis(kotak(x, y, w, h - 10), kertas('#6f8f86', .07, .12), by=8, bl=10, tepi=.35, dalam=.2)
    for a, b, c, d in ((.10, .05, .80, .38), (.10, .50, .80, .42)): K.lapis(kotak(x + a * w, y + b * h, c * w, d * h, 8), kertas('#5f7d75', .07, .12), by=-4, bl=6, ba=.55, tepi=.3)
    K.lapis(kotak(x + 176, y + 116, 130, 62, 8), kertas('#e6d3a4', .05), by=6, bl=7, tepi=.5); K.datar(tulis('RARA', x + 241, y + 148, 40, putar=3), kertas('#a3322f'), kasar=.4); K.lapis(E(x + w - 46, y + h * .53, 19, 19), kertas('#c0a35c', .06), by=6, bl=7, tepi=.6); o['tk14_daun'] = K.jadi((x, 960)); return o
def pintu_kamar(cam, buka=0.0, dalam=None):
    im = kosong('tk14_latar', cam); dalam and dalam(im); buka < .999 and tempel(im, S['tk14_daun'], sx=1 - .84 * eio(buka), sy=1, cam=cam); return im
