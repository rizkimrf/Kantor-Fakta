"""TUJUH TERMOS HAJATAN (video panjang 3): tenda hajatan biru di gang kampung Klaten 2003, termos hijau Mbah Karsih, wartel, teras belakang, gang kota 2026.
Denah tenda: terpal belakang menghadap kita, meja prasmanan di depannya, tiang bambu berkalender di kiri, pengeras suara di kanan. Celah terpal = SATU susunan untuk tiga orang: Mbah hidup, Om Bayu, Mbah hantu."""
from warung import *
from warung import _daf, _ibu_badan, _tangan_ib, _pr_muka, _pr_tubuh, _papanL, _redup, _k
import warung as _wr, tangan as _TG
from gelas import buyut
_wr._HR.update(R=[((.15, 0), (.15, 1)), ((.15, .04), (.72, .08), (.68, .46), (.15, .5)), ((.35, .5), (.85, 1))], O=[((.45, .0), (.08, .5), (.45, 1), (.85, .5), (.45, .0))], T=[((.05, .04), (.9, .0)), ((.48, .02), (.46, 1))])
CK = '#b0202c'                                                  # cat kuku
# ---------------------------------------------------------------- pemeran: Mbah Karsih = kepala Buyut (pemeran tetap) + kebaya; mk hantu, mh masih hidup
IB.update(mk=dict(IB['pd'], kulit='#989287', gelap='#666055', baju=('#7d776b', '#a39c8d'), bawah=('#4c4841', '#7b7467'), kerah='#b5ae9f'), mh=dict(IB['pd'], kulit='#a37a60', gelap='#6f4a39', baju=('#5b6b4c', '#94a074'), bawah=('#4a3426', '#9a7448'), kerah='#d8c79c'))
for _n in ('mk', 'mh'):
    UK[_n] = dict(hip=430, bahu=(100, 66), L=(192, 186), kulit=IB[_n]['kulit']); _s = str(IB[_n]); _daf(f'ibb_{_n}', (lambda n=_n: _ibu_badan(n)), [f'tb_{_n}', f'tk_{_n}', f'tl_{_n}'], _s + 'b'); _daf(f'ibt_{_n}', (lambda n=_n: _tangan_ib(n)), [f'tt_{_n}_bulat', f'tt_{_n}_buka'], _s + 't')
def mbah(im, cam, n, xy, s, t, kepala=None, **k):
    """n 'mk' hantu hitam-putih, 'mh' hidup"""
    r = 'bz' if n == 'mk' else 'bh'; kp = dict(kepala or {}); q = (xy[0], xy[1] - 10 * s); c = di(cam, (540, 1015), q, s); tempel(im, S['by_rambut_penuh' if 0 else r + '_belakang'], cam=c, rot=kp.get('rot', 0) * .8); h = orang(im, cam, n, xy, s, t, kepala='kosong', **k); buyut(im, cam, h['kepala'], s, t, rupa_=r, belakang=False, **kp); return h
PR.update(dm=dict(kulit='#94674a', gelap='#6a4833', baju=('lurik', '#7b6a45', '#544729'), kerah='#93804f', rambut='putih', kumis='tipis', tua=True, celana='#46423a')); UK['dm'] = dict(hip=446, bahu=(112, 68), L=(204, 196), kulit='#94674a'); _s = str(PR['dm'])
_daf('prm_dm', lambda: _pr_muka('dm'), [f'dm_{q}' for q in BR_], _s + 'muka'); _daf('prt_dm', lambda: _pr_tubuh('dm'), ['tb_dm', 'tk_dm', 'tk_dm_duduk', 'tl_dm'], _s + 'tubuh'); _daf('prg_dm', lambda: __import__('tokoh')._tgn('dm'), ['tt_dm_bulat', 'tt_dm_buka'], _s + 'tangan')
_TG.daftar('tmk', '#989287', '#5a5248', '#c4bdae', 1.02, .90, keriput=1.0, lengan=.84); _TG.daftar('tmh', '#a37a60', '#64422f', CK, 1.0, .90, keriput=1.0, lengan=.84); _TG.daftar('tdm', '#94674a', '#573a28', '#c79c7c', 1.0, 1.04, keriput=.4)
# ---------------------------------------------------------------- Rara tanpa pita (pitanya sudah diberikan malam keempat)
@sprite('r_poni_np', 'tj_pita')
def _poni():
    o = {}; K = Sprite(); K.lapis(P(('M', 440, 900), ('C', 410, 690, 516, 596, 642, 596), ('C', 774, 596, 874, 690, 844, 900), ('C', 840, 836, 822, 790, 800, 762), ('L', 776, 806), ('L', 748, 746), ('L', 716, 800), ('L', 684, 742), ('L', 650, 796), ('L', 612, 742), ('L', 578, 800), ('L', 546, 748), ('L', 512, 806), ('C', 474, 800, 452, 840, 440, 900), ('Z',)), kertas('#2b2024', .12, .14), by=11, bl=11)
    for a in ((642, 600, 638, 660, 640, 734), (560, 628, 540, 680, 548, 730), (726, 628, 744, 680, 738, 728)): K.datar(G(4, (a[0], a[1]), (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#4a3a40'))
    o['r_poni_np'] = K.jadi((642, 1080)); K = Sprite(); q = lambda x, y: (540 + x, 960 + y)
    K.lapis(banyak(P(('M', *q(-10, 20)), ('C', *q(-60, 110), *q(-120, 190), *q(-96, 300)), ('L', *q(-52, 262)), ('L', *q(-22, 304)), ('C', *q(-30, 200), *q(0, 110), *q(14, 26)), ('Z',)), P(('M', *q(-8, 26)), ('C', *q(40, 110), *q(110, 180), *q(104, 292)), ('L', *q(64, 252)), ('L', *q(30, 300)), ('C', *q(30, 200), *q(0, 110), *q(-14, 26)), ('Z',))), kertas('#8c2826', .06), by=8, bl=9)
    for sg in (-1, 1): K.lapis(P(('M', *q(0, 0)), ('C', *q(sg * 60, -120), *q(sg * 210, -130), *q(sg * 200, -10)), ('C', *q(sg * 196, 90), *q(sg * 70, 70), *q(0, 0)), ('Z',)), kertas('#b0302c', .06), by=9, bl=10); K.datar(G(5, q(sg * 24, -6), (*q(sg * 80, -40), *q(sg * 120, -44), *q(sg * 160, -30))), kertas('#6d1f1e'), alpha=.6)
    K.lapis(E(540, 960, 34, 38), kertas('#c33a34', .05), by=5, bl=6); o['tj_pita'] = K.jadi((540, 960)); return o
def tanpa_pita(ya=True): S['r_poni'] if 0 else None; S.setdefault('_pita', S['r_poni']); dict.__setitem__(S, 'r_poni', S['r_poni_np'] if ya else S['_pita'])
# ---------------------------------------------------------------- termos
HJ, HT = '#3f7a54', '#2c5a3d'
def _termos(K, nama, k=lambda f: f, lb=1.0, tutup=True, obat=False):
    q = lambda f: k(f); K.lapis(q(G(20, (668, 900), (770, 880, 776, 1130, 670, 1120))), kertas('#2a2c2b', .06), by=8 * lb, bl=9 * lb)
    K.lapis(q(P(('M', 408, 800), ('C', 404, 760, 440, 734, 540, 732), ('C', 640, 734, 676, 760, 672, 800), ('L', 676, 1276), ('C', 660, 1306, 420, 1306, 404, 1276), ('Z',))), kertas(HJ, .06, .05), by=16 * lb, bl=18 * lb, dalam=.34); K.datar(q(banyak(*[E(x + 15 * math.cos(w), y + 15 * math.sin(w), 11, 11) for x, y in ((450, 850), (540, 832), (630, 850), (450, 1196), (540, 1212), (630, 1196)) for w in np.linspace(-1.57, 4.71, 6)[:-1]])), kertas('#9cc39a', .08), alpha=.8); K.datar(q(banyak(*[E(x, y, 7.5, 7.5) for x, y in ((450, 850), (540, 832), (630, 850), (450, 1196), (540, 1212), (630, 1196))])), kertas('#d9a94e'))
    K.lapis(q(banyak(kotak(402, 1240, 276, 40, 10), kotak(424, 716, 232, 34, 8))), kertas('#a9b0a8', .07, .08), by=5 * lb, bl=6 * lb, tepi=.6); K.datar(q(P(('M', 424, 800), ('L', 452, 780), ('L', 452, 1230), ('L', 424, 1230), ('Z',))), kertas('#79b08b'), alpha=.35)
    if tutup: _tutup(K, q, lb)
    elif tutup is None: K.datar(q(E(540, 720, 78, 12)), kertas('#17211b'))
    else: K.lapis(q(banyak(kotak(476, 676, 128, 48, 12))), kertas('#cbb78c', .07), by=5 * lb, bl=6 * lb)
    if nama: w = gores(nama, 0, 0, 100, w=50, seed=len(nama), goyang=.8).lebar; f = min(1.0, 226 / w); K.datar(q(gores(nama, 540 - w * f / 2, 1060, 100 * f, w=50 * f, lb=10 * f, seed=len(nama), goyang=.8)), kertas(CK, .08), kasar=.4)
def _tutup(K, q, lb=1.0):
    """tutup = cangkir terbalik; penyoknya di kanan atas, selalu di tempat yang sama"""
    K.lapis(q(P(('M', 436, 716), ('L', 452, 580), ('C', 456, 556, 500, 548, 552, 548), ('C', 590, 548, 604, 552, 600, 580), ('C', 596, 606, 634, 612, 632, 640), ('L', 644, 716), ('C', 600, 728, 480, 728, 436, 716), ('Z',))), kertas(HT, .06, .05), by=10 * lb, bl=11 * lb, dalam=.3); K.datar(q(P(('M', 600, 582), ('C', 590, 606, 628, 616, 630, 640), ('C', 604, 640, 578, 616, 584, 584), ('Z',))), kertas('#16301f'), alpha=.75); K.datar(q(G(5, (600, 580), (594, 606, 630, 614, 632, 640))), kertas('#9cc3a5'), alpha=.9); K.datar(q(G(5, (452, 690), (520, 700, 570, 700, 630, 690))), kertas('#1c3b27'), alpha=.6)
@sprite('tm', 'tm_buka', 'tm_lain', 'tm_tuang')
def _tm(): 
    o = {}
    for k, n, tt in (('tm', 'Karsih', True), ('tm_buka', 'Karsih', False), ('tm_lain', 'Tumirah', True), ('tm_tuang', 'Karsih', None)): K = Sprite(); _termos(K, n, tutup=tt); o[k] = K.jadi((540, 1300))
    return o
@sprite('tmB_nama', 'tmB_lain', 'tmB_lain0', 'tmB_tutup')
def _tmB():
    """bagian termos dilihat dekat, digambar ulang 2,5 kali supaya tajam"""
    o = {}
    for k, n, c in (('tmB_nama', 'Karsih', (540, 1030)), ('tmB_lain', 'Tumirah', (540, 1030)), ('tmB_lain0', 'Tumirah', (540, 1030)), ('tmB_tutup', 'Karsih', (540, 660))):
        K = Sprite(); g = (lambda c: (lambda f: (lambda cr: (cr.save(), cr.translate(540, 960), cr.scale(2.5, 2.5), cr.translate(-c[0], -c[1]), f(cr), cr.restore()))))(c); _termos(K, n, g, 2.2); 
        if k == 'tmB_lain': K.datar(g(gores('rumah belakang', 540 - 105, 1126, 34, w=17, lb=4, seed=9, goyang=.6)), kertas(CK, .08), kasar=.4)
        o[k] = K.jadi((540, 960))
    return o
@sprite('ck_teh', 'ck_air', 'ck_permen', 'ck_obat', 'ck_kosong', 'permen')
def _cangkir_tutup():
    """tutup termos sebagai cangkir, dilihat dari atas depan (poros dasar 540,1200)"""
    o = {}
    def permen(K, x, y, r, s=1.0):
        g = lambda f: (lambda c: (c.save(), c.translate(x, y), c.rotate(r), c.scale(s, s), f(c), c.restore())); K.lapis(g(banyak(poli((-34, -4), (-84, -34), (-78, 34)), poli((34, 4), (84, -34), (78, 34)))), kertas('#e6d3a2', .07), by=5, bl=6); K.lapis(g(E(0, 0, 46, 33)), kertas('#c98a35', .08), by=7, bl=8, tepi=.5); K.datar(g(banyak(G(4, (-30, -14), (0, -22), (30, -10)), G(4, (-34, 6), (0, -2), (34, 10)))), kertas('#f0dca6'), alpha=.8)
    for k in ('teh', 'air', 'permen', 'obat', 'kosong'):
        K = Sprite(); K.lapis(P(('M', 262, 860), ('L', 330, 1180), ('C', 420, 1226, 660, 1226, 750, 1180), ('L', 818, 860), ('Z',)), kertas(HT, .06, .06), by=18, bl=20, dalam=.3); K.datar(P(('M', 760, 900), ('C', 742, 960, 800, 980, 780, 1040), ('L', 812, 890), ('Z',)), kertas('#16301f'), alpha=.6); K.lapis(E(540, 860, 280, 88), kertas('#5f9a72', .06), by=4, bl=5, tepi=.6); K.datar(E(540, 866, 252, 72), kertas('#1a2a20'))
        if k == 'teh': K.lapis(E(540, 888, 232, 56), kertas('#9a5a24', .06), ba=0, tepi=0, dalam=.3); K.datar(P(('M', 380, 872), ('C', 440, 850, 520, 846, 580, 850), ('C', 520, 860, 440, 866, 380, 872), ('Z',)), kertas('#e2aa62'), alpha=.8)
        if k == 'air': K.lapis(E(540, 888, 232, 56), kertas('#9db4b8', .05), ba=0, tepi=0, dalam=.2); K.datar(P(('M', 380, 872), ('C', 440, 850, 520, 846, 580, 850), ('C', 520, 860, 440, 866, 380, 872), ('Z',)), kertas('#eef6f6'), alpha=.9)
        if k == 'permen': permen(K, 460, 866, -.3, 1.15); permen(K, 620, 872, .4, 1.15)
        if k == 'obat': K.datar(gores('Obat.', 418, 1100, 110, w=54, lb=11, seed=3, goyang=.8), kertas(CK, .08), kasar=.4)
        o['ck_' + k] = K.jadi((540, 1200))
    K = Sprite(); permen(K, 540, 960, 0, 1.7); o['permen'] = K.jadi((540, 960)); return o
# ---------------------------------------------------------------- tenda
BI, BT, BM = '#2f5f93', '#244a75', '#4077ac'
def _terpalL(K, x0, x1, y0, y1, n=9, seed=1, terang=1.0):
    r = np.random.default_rng(seed); K.lapis(kotak(x0, y0, x1 - x0, y1 - y0), kL(_redup(BI, terang), .06, .05), by=10, bl=14, tepi=.2, dalam=.12); w = (x1 - x0) / n
    for i in range(n): x = x0 + w * (i + .5) + r.uniform(-.2, .2) * w; b = r.uniform(.12, .24) * w; K.datar(P(('M', x - b, y0), ('C', x - b * .4, y0 + (y1 - y0) * .4, x - b * 1.4, y0 + (y1 - y0) * .7, x - b, y1), ('L', x + b, y1), ('C', x + b * .5, y0 + (y1 - y0) * .7, x + b * 1.2, y0 + (y1 - y0) * .4, x + b * .6, y0), ('Z',)), kL(_redup(BT if i % 2 else BM, terang), .06), kasar=2, alpha=.55)
    K.datar(banyak(*[G(1.6, (x0, y), (x1, y + 2)) for y in range(int(y0) + 14, int(y1), 26)]), kL(_redup('#86b0d6', terang)), alpha=.16)
@sprite('tj_latar', 'tj_drap', 'tj_meja', 'tj_speaker', 'tj_knob', 'tj_bambu')
def _tj():
    o = {}; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#1b2f49'), ba=0, tepi=0, dalam=0); _terpalL(K, -190, 2110, -110, 838, 12, 3)
    K.lapis(poli((-180, 820), (2100, 814), (2100, 1190), (-180, 1190)), kL('#6d5638', .09, .08), by=-8, bl=12, tepi=.15, dalam=0); [K.datar(banyak(*[G(3, (960 + i * 120, 824), (960 + i * 236, 1180)) for i in range(-9, 10)], *[G(3, (-180, 824 + 340 * (j / 7) ** 1.6), (2100, 824 + 340 * (j / 7) ** 1.6)) for j in range(1, 7)]), kL('#3f301d'), alpha=.45)]; o['tj_latar'] = K.jadi((960, 540))
    K = Lebar(); mt = pL(kawung(60), '#d9c79a', '#b08f55')
    for j, (yy, dl, tx) in enumerate(((-120, 230, mt), (-120, 130, kL('#a13a34', .06, .05)))): n = 7 if j == 0 else 9; w = 2280 / n; K.lapis(P(('M', -180, yy), *sum([[('L', -180 + w * i, yy + dl * .62), ('C', -180 + w * (i + .2), yy + dl * 1.25, -180 + w * (i + .8), yy + dl * 1.25, -180 + w * (i + 1), yy + dl * .62)] for i in range(n)], []), ('L', 2100, yy), ('Z',)), tx, by=12, bl=14)
    o['tj_drap'] = K.jadi((960, 0)); K = Lebar()
    for x in (300, 1610):
        K.lapis(poli((x - 20, -120), (x + 20, -120), (x + 23, 930), (x - 23, 930)), kL('#a98a4c', .08, .10), by=12, bl=13); K.datar(banyak(*[G(5, (x - 22, y), (x, y + 6), (x + 22, y)) for y in (40, 230, 430, 640, 830)]), kL('#6c5526'))
        for i in range(9): a = -1.2 + i * .3; K.lapis(P(('M', x, 90), ('C', x + 60 * math.sin(a), 90 + 40, x + 130 * math.sin(a), 90 + 90 * math.cos(a) + 60, x + 150 * math.sin(a), 90 + 130 * math.cos(a) + 90), ('C', x + 110 * math.sin(a), 90 + 80 * math.cos(a) + 70, x + 40 * math.sin(a) + 8, 120, x + 8, 92), ('Z',)), kL('#c5c163' if i % 2 else '#a9ab4c', .07), by=4, bl=5, ba=.45)
    o['tj_bambu'] = K.jadi((960, 540)); K = Lebar(); K.lapis(poli((-180, 846), (2100, 840), (2100, 1190), (-180, 1190)), pL(parang(58), '#6b2a2c', '#a5684a'), by=12, bl=16)
    n = 10; w = 2280 / n; K.lapis(P(('M', -180, 742), ('L', 2100, 736), ('L', 2100, 850), *sum([[('C', 2100 - w * (i + .2), 916, 2100 - w * (i + .8), 916, 2100 - w * (i + 1), 850)] for i in range(n)], []), ('Z',)), kL('#e4dcc6', .05, .03), by=12, bl=14, tepi=.5); K.datar(G(5, (-180, 846), (2100, 840)), kL('#b9ad90'), alpha=.6); o['tj_meja'] = K.jadi((960, 790))
    K = Lebar(); K.lapis(kotak(1190, 90, 560, 940, 14), kL('#26262a', .06, .06), by=20, bl=24)
    for y, rr in ((730, 220), (300, 130)): K.lapis(E(1470, y, rr, rr), kL('#3b3c40', .05), by=8, bl=9); K.lapis(E(1470, y, rr * .82, rr * .82), kL('#17171a', .06), ba=0, dalam=.4); K.lapis(E(1470, y, rr * .34, rr * .34), kL('#4b4c50', .05), by=6, bl=7, tepi=.5)
    for x, y in ((1214, 114), (1726, 114), (1214, 1004), (1726, 1004)): K.datar(E(x, y, 9, 9), kL('#8c8d8a'))
    K.lapis(kotak(230, 320, 800, 480, 16), kL('#8d918c', .06, .08), by=16, bl=20, tepi=.5); K.datar(kotak(270, 360, 720, 120), kL('#22302b')); K.datar(kotak(270, 510, 720, 8), kL('#565a56')); K.datar(tulisL('KERAS', 880, 640, 44), kL('#2c2e2c'), alpha=.8); K.datar(banyak(*[G(5, (640 + 142 * math.cos(a), 640 + 142 * math.sin(a)), (640 + 164 * math.cos(a), 640 + 164 * math.sin(a))) for a in np.linspace(2.5, 6.9, 11)]), kL('#2c2e2c')); o['tj_speaker'] = K.jadi((960, 540))
    K = Lebar(); K.lapis(E(640, 640, 118, 118), kL('#2b2c2e', .06), by=9, bl=10, tepi=.5); K.lapis(kotak(632, 528, 16, 70, 6), kL('#e8dfc4'), by=2, bl=2, ba=.3); o['tj_knob'] = K.jadi((640, 640)); return o
# ---------------------------------------------------------------- isi tenda hajatan (31 Des, cek ulang Bos 18.54: tenda kosong tidak terbaca sebagai hajatan)
@sprite('tj_bendera', 'tj_tumpuk', 'tj_sound', 'mj_piring', 'mj_tudung')
def _hias():
    """umbul-umbul kertas, tumpukan kursi plastik, menara pengeras suara, tumpukan piring, tudung saji. Semua di belakang tokoh."""
    o = {}; K = Lebar(); W4 = ('#a8392f', '#cfa23c', '#ddd2b4', '#5f8a57')
    for (x0, y0), (x1, y1), tr, n in (((-150, 210), (300, 176), 70, 7), ((300, 176), (960, 196), 104, 10), ((960, 196), (1610, 176), 104, 10), ((1610, 176), (2070, 210), 70, 7)):
        ln = lambda v: (x0 + (x1 - x0) * v, y0 + (y1 - y0) * v + 4 * tr * v * (1 - v)); K.datar(banyak(*[G(4, ln(i / 24), ln((i + 1) / 24)) for i in range(24)]), kL('#d8ccab'), kasar=.4)
        for i in range(n): v = (i + .5) / n; x, y = ln(v); K.lapis(poli((x - 29, y - 3), (x + 29, y + 2), (x + 3 + 5 * math.sin(i * 2.1), y + 74)), kL(W4[(i + int(x0 > 900)) % 4], .06, .04), by=5, bl=6, ba=.45, tepi=.45)
    o['tj_bendera'] = K.jadi((960, 0)); K = Lebar(); x = 430   # tumpukan kursi plastik merah; lantai y 850
    K.lapis(banyak(*[G(15, (x + q, 640), (x + q * 1.12, 872)) for q in (-84, 84)]), kL('#5b2320', .06), by=8, bl=9)
    for i in range(7): y = 690 - i * 34; w = 100 - i * .8; K.lapis(P(('M', x - w, y - 26), ('L', x + w, y - 30), ('L', x + w + 10, y + 12), ('C', x + 40, y + 26, x - 40, y + 26, x - w - 10, y + 14), ('Z',)), kL('#a63a33' if i % 2 else '#97332d', .06, .06), by=8, bl=9, tepi=.5)
    y = 454; K.lapis(P(('M', x - 96, y + 6), ('C', x - 100, y - 120, x - 84, y - 156, x - 62, y - 160), ('L', x + 62, y - 164), ('C', x + 86, y - 158, x + 100, y - 118, x + 96, y + 2), ('Z',)), kL('#b1433a', .06, .06), by=12, bl=13, tepi=.5); K.lapis(banyak(*[kotak(x - 58 + i * 34, y - 126, 15, 94, 7) for i in range(4)]), kL('#1f3f63', .05), by=-3, bl=4, tepi=.15); o['tj_tumpuk'] = K.jadi((430, 860)); K = Lebar(); x = 1436
    for y, h in ((604, 262), (354, 246)):
        K.lapis(kotak(x - 122, y, 244, h, 8), kL('#2a2a2f', .06, .06), by=14, bl=16, tepi=.55); r = h * .32; K.lapis(E(x, y + h * .60, r, r), kL('#43444a', .05), by=5, bl=6); K.lapis(E(x, y + h * .60, r * .80, r * .80), kL('#17171a', .06), ba=0, dalam=.4); K.lapis(E(x, y + h * .60, r * .30, r * .30), kL('#56575c', .05), by=4, bl=5, tepi=.5); K.lapis(E(x, y + h * .16, 24, 24), kL('#3b3c41', .05), by=3, bl=4)
    o['tj_sound'] = K.jadi((1436, 866)); K = Lebar(); x, y = 180, 776                                          # piring sewaan bertumpuk + gelas
    for i in range(9): K.lapis(E(x, y - i * 12, 92, 17), kL('#ded8c8' if i % 2 else '#cfc8b6', .05), by=4, bl=5, ba=.5, tepi=.5)
    K.lapis(E(x, y - 8 * 12 - 1, 60, 10), kL('#bdb5a2', .05), by=-2, bl=3, tepi=.2)
    for i in range(4): K.lapis(P(('M', x + 128, y - 2 - i * 25), ('L', x + 176, y - 2 - i * 25), ('L', x + 184, y - 40 - i * 25), ('L', x + 120, y - 40 - i * 25), ('Z',)), kL('#a9bcc2', .05), by=3, bl=4, ba=.45, tepi=.6, alpha=.93)
    o['mj_piring'] = K.jadi((180, 790)); K = Lebar(); x, y = 1716, 786                                         # tudung saji anyaman
    f = P(('M', x - 176, y), ('C', x - 168, y - 104, x - 84, y - 158, x, y - 162), ('C', x + 84, y - 158, x + 168, y - 104, x + 176, y), ('C', x + 90, y + 16, x - 90, y + 16, x - 176, y), ('Z',)); K.lapis(f, pL(banyak(lurik(30, .5, 0), lambda c: [(c.set_line_width(9), c.move_to(-400, v), c.line_to(2600, v), c.stroke()) for v in range(500, 900, 24)]), '#a8402f', '#cf9f3e'), by=12, bl=14, tepi=.5, dalam=.34); K.lapis(banyak(kotak(x - 12, y - 184, 24, 28, 8)), kL('#7a2c22', .06), by=4, bl=5); K.lapis(P(('M', x - 182, y - 8), ('C', x - 90, y + 14, x + 90, y + 14, x + 182, y - 8), ('L', x + 182, y + 8), ('C', x + 90, y + 30, x - 90, y + 30, x - 182, y + 8), ('Z',)), kL('#8a3227', .06), by=5, bl=6, tepi=.4); o['mj_tudung'] = K.jadi((1716, 796)); return o
@sprite('tj_dekat', 'tj_dekat2', 'tj_tepi', 'tj_lubang', 'tj_gelap')
def _dekat():
    """terpal penuh layar; sobekan sebesar uang logam dilihat dekat (lubang tembus: 960,540, jari-jari 250)"""
    o = {}; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL(BI), ba=0, tepi=0, dalam=0); _terpalL(K, -190, 2110, -110, 1190, 6, 8); o['tj_dekat'] = K.jadi((960, 540)); r = np.random.default_rng(4); a = np.linspace(0, math.tau, 25)[:-1]; rr = 250 + r.uniform(-34, 34, 24); f = poli(*[(960 + x * math.cos(b), 540 + x * .94 * math.sin(b)) for x, b in zip(rr, a)]); lub = 1 - tL(f, 1.0)
    K = Lebar(); k0 = K.lapis; K.lapis = lambda f, tex, **k: k0(f, tex, potong=lub, **k); K.lapis(kotak(-200, -120, 2400, 1400), kL(BI), ba=0, tepi=0, dalam=0); _terpalL(K, -190, 2110, -110, 1190, 4, 8); K.lapis = k0
    g = poli(*[(960 + (x + 26 + 14 * math.sin(i * 2.3)) * math.cos(b), 540 + (x + 26 + 14 * math.sin(i * 2.3)) * .94 * math.sin(b)) for i, (x, b) in enumerate(zip(rr, a))]); K.lapis(g, kL('#9dbfe0', .06), potong=lub, by=6, bl=8, tepi=.6)
    for i in range(0, 24, 3): b = a[i]; K.lapis(G(5, (960 + rr[i] * math.cos(b), 540 + rr[i] * .94 * math.sin(b)), (960 + (rr[i] - 46) * math.cos(b + .1), 540 + (rr[i] - 46) * .94 * math.sin(b + .1))), kL('#7ea6cc'), by=3, bl=3)
    o['tj_dekat2'] = K.jadi((960, 540)); K = Lebar(); q = [(960 + 26 * math.cos(b) * (1 + .3 * math.sin(i * 2.1)), 540 + 25 * math.sin(b) * (1 + .3 * math.sin(i * 1.7))) for i, b in enumerate(a)]; K.lapis(poli(*[(960 + (x - 960) * 1.35, 540 + (y - 540) * 1.35) for x, y in q]), kL('#9dbfe0'), by=3, bl=4); K.datar(poli(*q), kL('#090c12')); o['tj_lubang'] = K.jadi((960, 540))
    K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#1a1e22', .09, .05), ba=0, tepi=0, dalam=0); _papanL(K, -170, 2100, -110, 1200, ['#23272a', '#1f2326', '#272b2d'], 170); o['tj_gelap'] = K.jadi((960, 540)); K = Lebar(); K.datar(kotak(0, 0, 4, 4), kL('#000000')); o['tj_tepi'] = K.jadi((0, 0)); return o
@sprite('tj_ta', 'tj_tb')
def _tirai_terpal():
    o = {}
    for k, sg in (('tj_ta', -1), ('tj_tb', 1)):
        K = Lebar(); m = tL(P(('M', 960, -120), ('C', 960 + sg * 30, 200, 960 - sg * 26, 460, 960 + sg * 12, 700), ('C', 960 - sg * 20, 900, 960 + sg * 20, 1040, 960, 1200), ('L', 960 + sg * 1130, 1200), ('L', 960 + sg * 1130, -120), ('Z',))); k0 = K.lapis; x0, x1 = (-190, 1000) if sg < 0 else (920, 2110); K.lapis(lambda c: None, kL('#000000')) if 0 else None
        K.lapis(P(('M', 960, -120), ('C', 960 + sg * 30, 200, 960 - sg * 26, 460, 960 + sg * 12, 700), ('C', 960 - sg * 20, 900, 960 + sg * 20, 1040, 960, 1200), ('L', 960 + sg * 1130, 1200), ('L', 960 + sg * 1130, -120), ('Z',)), kL(BI), by=0, bl=26, ba=.8); K.lapis = lambda f, tex, **k: k0(f, tex, potong=m, **k); _terpalL(K, x0, x1, -110, 1190, 5, 5 + sg); K.lapis = k0; K.datar(P(('M', 960, -120), ('C', 960 + sg * 30, 200, 960 - sg * 26, 460, 960 + sg * 12, 700), ('C', 960 - sg * 20, 900, 960 + sg * 20, 1040, 960, 1200), ('L', 960 + sg * 34, 1200), ('C', 960 + sg * 52, 1040, 960 + sg * 14, 900, 960 + sg * 46, 700), ('C', 960 + sg * 8, 460, 960 + sg * 64, 200, 960 + sg * 34, -120), ('Z',)), kL('#7ea6cc', .06), alpha=.8); o[k] = K.jadi((960, 540))
    return o
@sprite('kl_', 'kl_silang')
def _kalender():
    """kalender tujuh malam di tiang tenda, dilihat dekat"""
    K = Lebar(); K.lapis(kotak(560, 120, 800, 860, 6), kL('#e9dfc4', .05, .03), by=18, bl=22, tepi=.5); K.lapis(kotak(560, 120, 800, 170), kL('#a13a34', .06, .05), by=3, bl=4, ba=.4); K.datar(tulisL('HAJATAN', 960, 208, 92), kL('#f0e2bd'), kasar=.5); K.lapis(G(6, (960, 40), (900, 124)), kL('#5a4a30'), by=3, bl=3); K.lapis(G(6, (960, 40), (1020, 124)), kL('#5a4a30'), by=3, bl=3)
    for i in range(7): x, y = KP[i]; K.datar(lambda c, x=x, y=y: (c.rectangle(x - 82, y - 82, 164, 164), c.set_line_width(5), c.stroke()), kL('#8c7f62'), alpha=.8); K.datar(gores(str(i + 1), x - 30, y + 46, 92, w=62, lb=9, seed=i, goyang=.4), kL('#3a3226' if i < 6 else '#a13a34'), alpha=.9)
    o = dict(kl_=K.jadi((960, 540))); K = Sprite(); K.datar(banyak(G(13, (476, 896), (540, 950, 566, 990, 604, 1026)), G(13, (606, 894), (560, 950, 520, 980, 474, 1028))), kertas('#a02824', .1), kasar=1.2, alpha=.92); o['kl_silang'] = K.jadi((540, 960)); return o
KP = [(690, 420), (880, 420), (1070, 420), (1260, 420), (780, 640), (970, 640), (1160, 640)]
def kalender(cam, u, n, baru=None):
    """n malam sudah dicoret; baru = detik coretan terakhir muncul"""
    im = kosongL('tj_dekat', jagaL((1 + (cam[0] - 1) * .6, 960, 540, 960, 540))); tempel(im, S['kl_'], cam=cam)
    for i in range(n): x, y = KP[i]; a = 1 if baru is None or i < n - 1 else eio((u - baru) / .18); a > 0 and tempel(im, S['kl_silang'], dx=x - 540, dy=y - 960, sx=1.0, rot=.1 * math.sin(i * 2), cam=cam, alpha=a)
    return im
@sprite('kl_kecil', 'kl_sobek')
def _kal_kecil():
    K = Sprite(); K.lapis(kotak(440, 860, 200, 230), kertas('#e9dfc4', .05), by=9, bl=10); K.datar(kotak(440, 860, 200, 48), kertas('#a13a34')); K.datar(banyak(*[kotak(458 + (i % 4) * 44, 928 + (i // 4) * 60, 34, 40) for i in range(7)]), kertas('#b7aa88'), alpha=.8); o = dict(kl_kecil=K.jadi((540, 860)))
    K = Sprite(); K.lapis(kotak(300, 560, 480, 760, 8), kertas('#7a4a34', .07, .1), by=16, bl=18); K.lapis(kotak(340, 640, 400, 560), kertas('#cfc4a6', .05), by=3, bl=4); [K.lapis(kotak(340 - i, 634 - 5 * i, 400, 560), kertas('#eee5cb', .05), by=3, bl=3, ba=.3) for i in range(3)]; K.datar(gores('1', 470, 1110, 300, w=170, lb=30, seed=4, goyang=.3), kertas('#a13a34', .08)); K.datar(tulis('JUMAT', 540, 716, 74), kertas('#3a3226'), kasar=.5); K.lapis(poli((340, 618), (740, 612), (736, 640), (640, 634), (560, 650), (470, 632), (344, 648)), kertas('#d8ccac'), by=4, bl=5); o['kl_sobek'] = K.jadi((540, 960)); return o
# ---------------------------------------------------------------- belakang tenda, pagar kecil, teras Mbah
GP = (760, 470, 400, 500)                                       # pagar kecil: x, y, lebar, tinggi
@sprite('bl_latar', 'bl_siang', 'bl_pagar', 'bl_meja', 'bl_tembok')
def _belakang():
    o = {}
    for nm, w in (('bl_siang', '#8fa3a6'), ('bl_latar', '#1f2a36')):
        K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL(w, .06, .04), ba=0, tepi=0, dalam=0); nm == 'bl_latar' and K.datar(E(1560, 90, 46, 46), kL('#cfc7ab', .05), alpha=.7); _papanL(K, 420, 1540, 180, 900, ['#4d4a40', '#454238', '#56523f'], 112); K.lapis(poli((340, 230), (460, 30), (1500, 26), (1620, 226), (1600, 250), (356, 256)), kL('#6d3f30', .08, .1), by=18, bl=20); K.lapis(kotak(1220, 330, 200, 210), kL('#5b3f2b', .07, .1), by=8, bl=9); K.datar(kotak(1238, 348, 164, 174), kL('#0e1114')); o[nm] = K.jadi((960, 540))
    x, y, w, h = GP; K = Lebar(); lub = 1 - tL(kotak(x, y - 500, w, h + 900), .6); k0 = K.lapis; K.lapis = lambda f, t, **k: k0(f, t, potong=lub, **k); K.lapis(poli((-180, y - 60), (2100, y - 66), (2100, 1000), (-180, 1000)), kL('#7d6a52', .09, .05), by=8, bl=12)
    r = np.random.default_rng(3); [K.datar(kotak(-170 + i * 118 + (59 if j % 2 else 0), y - 50 + j * 54, 110, 46), kL(('#8b7459', '#75624b', '#806b52')[(i + j) % 3], .09), alpha=.8) for j in range(9) for i in range(20)]; K.lapis(poli((-180, y - 84), (2100, y - 90), (2100, y - 54), (-180, y - 48)), kL('#93805f', .08), by=9, bl=10); K.lapis(poli((-180, 960), (2100, 954), (2100, 1190), (-180, 1190)), kL('#4d3d29', .10, .05), by=-6, bl=10, tepi=.15, dalam=0); K.lapis = k0; K.lapis(poli((x - 10, 962), (x + w + 10, 960), (x + w + 40, 1190), (x - 40, 1190)), kL('#5a4831', .10, .05), ba=0, tepi=0, dalam=0); [K.lapis(kotak(q, y - 110, 44, h + 130, 6), kL('#5b4a34', .08, .1), by=9, bl=10) for q in (x - 40, x + w - 4)]; o['bl_tembok'] = K.jadi((960, 540))
    K = Lebar(); [K.lapis(poli((x + 6 + i * 66, y + 26 - 18 * math.sin((i + .5) / 6 * math.pi)), (x + 62 + i * 66, y + 24 - 18 * math.sin((i + .5) / 6 * math.pi)), (x + 60 + i * 66, y + h), (x + 8 + i * 66, y + h)), kL(('#6f7f5a', '#667552', '#788862')[i % 3], .08, .10), by=8, bl=9) for i in range(6)]; [K.lapis(kotak(x, q, w, 34), kL('#56633f', .08, .1), by=7, bl=8) for q in (y + 100, y + 380)]; K.lapis(G(9, (x + w - 60, y + 210), (x + w - 24, y + 212)), kL('#2a2723'), by=4, bl=4); o['bl_pagar'] = K.jadi((x, y + h))
    K = Lebar()
    for j, (yy, dx) in enumerate(((930, 0), (770, 26), (612, -18))):
        K.lapis(poli((500 + dx, yy - 100), (1420 + dx, yy - 106), (1440 + dx, yy - 58), (484 + dx, yy - 50)), kL(('#8a6a45', '#7d5f3d', '#94744d')[j], .08, .14), by=14, bl=16); K.lapis(banyak(*[G(20, (q + dx, yy - 60), (q + dx + sg * 40, yy + 60)) for q, sg in ((560, 1), (640, -1), (1300, 1), (1370, -1))]), kL('#4e5356', .06), by=6, bl=7)
    [K.lapis(poli((q, 330), (q + 150, 326), (q + 156, 510), (q - 4, 514)), kL('#a13a34', .07, .05), by=9, bl=10) for q in (590, 1130)]; [K.lapis(G(12, (q, 500), (q - 20, 600)), kL('#4e5356'), by=4, bl=5) for q in (600, 730, 1140, 1270)]; o['bl_meja'] = K.jadi((960, 1000)); return o
@sprite('tr_latar', 'tr_kursi', 'tr_pot', 'tr_tangan')
def _teras_mbah():
    o = {}; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#33352f'), ba=0, tepi=0, dalam=0); _papanL(K, -170, 2100, -110, 846, ['#6f6a56', '#66614e', '#78725c', '#5e5947'], 128); K.lapis(poli((-180, 836), (2100, 828), (2100, 1190), (-180, 1190)), kL('#5f4c38', .09, .08), by=-6, bl=12, tepi=.2, dalam=0); [K.datar(G(4, (960 + i * 150, 838), (960 + i * 270, 1180)), kL('#3b2e20'), alpha=.6) for i in range(-8, 9)]
    K.lapis(kotak(1290, 170, 330, 670), kL('#4f3a28', .07, .13), by=12, bl=14); K.lapis(kotak(1316, 196, 278, 644), kL('#5e7058', .08, .10), by=5, bl=6); [K.datar(kotak(1344, q, 222, 250), kL('#526349', .06), alpha=.8) for q in (230, 530)]; K.datar(E(1356, 520, 11, 11), kL('#c9b26a')); K.lapis(kotak(250, 210, 330, 300), kL('#4f3a28', .07, .13), by=12, bl=14); K.datar(kotak(276, 236, 278, 248), kL('#12161a')); K.lapis(banyak(kotak(408, 236, 14, 248), kotak(276, 354, 278, 14)), kL('#4f3a28'), by=4, bl=5); o['tr_latar'] = K.jadi((960, 540))
    K = Lebar(); K.lapis(P(('M', 760, 420), ('C', 780, 380, 1140, 380, 1160, 420), ('L', 1176, 760), ('L', 744, 760), ('Z',)), kL('#8a5f36', .08, .14), by=14, bl=16); [K.datar(G(5, (800 + i * 46, 412), (796 + i * 46, 750)), kL('#5f3f20'), alpha=.7) for i in range(8)]; K.lapis(banyak(*[G(24, (q, 740), (q + sg * 18, 1040)) for q, sg in ((770, -1), (1150, 1))]), kL('#6b4826', .08, .1), by=8, bl=9); K.lapis(poli((716, 730), (1204, 724), (1226, 790), (694, 798)), kL('#97683c', .08, .14), by=10, bl=12); o['tr_kursi'] = K.jadi((960, 1040))
    K = Lebar(); [K.lapis(kotak(q, 590, 90, 30, 14), kL('#a3733f', .08, .12), by=8, bl=9) for q in (690, 1140)]; o['tr_tangan'] = K.jadi((960, 600)); K = Sprite(); K.lapis(poli((410, 980), (670, 980), (640, 1200), (440, 1200)), kertas('#a1583a', .07, .06), by=12, bl=13); K.lapis(kotak(396, 950, 288, 46, 8), kertas('#b56844', .07), by=5, bl=6); r = np.random.default_rng(2)
    for i in range(11): a = -1.25 + i * .25; x, y = 540 + 190 * math.sin(a), 960 - 210 * math.cos(a) - 20 * (i % 2); K.lapis(P(('M', 540, 960), ('C', 540 + 40 * math.sin(a), 880, x - 30, y + 30, x, y), ('C', x + 22, y + 40, 560 + 60 * math.sin(a), 900, 552, 960), ('Z',)), kertas('#5b7a45' if i % 2 else '#6c8c50', .08), by=5, bl=6)
    [K.lapis(banyak(*[E(x + 20 * math.cos(b), y + 20 * math.sin(b), 15, 15) for b in np.linspace(0, math.tau, 6)[:-1]]), kertas('#d8b24a', .07), by=4, bl=5) for x, y in ((400, 800), (520, 730), (640, 780), (700, 850))]; o['tr_pot'] = K.jadi((540, 1200)); return o
@sprite('tj_kain')
def _kain_mbah(): K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), pL(kawung(150), '#4a3426', '#9a7448'), ba=0, tepi=0, dalam=0); [K.datar(G(26, (x, -100), (x + 90, 300, x - 80, 700, x + 40, 1180)), kL('#1d1416'), alpha=.30) for x in (260, 760, 1300, 1740)]; return dict(tj_kain=K.jadi((960, 540)))
# ---------------------------------------------------------------- wartel, luar tenda, gang kota
@sprite('wt_latar', 'wt_telepon', 'wt_gagang', 'wt_kaca')
def _wartel():
    o = {}; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#c9b98a'), ba=0, tepi=0, dalam=0); _papanL(K, -170, 2100, -110, 1200, ['#c6b888', '#bbad7c', '#cfc194'], 190, 4); K.lapis(kotak(260, 60, 520, 120, 10), kL('#27507e', .05), by=9, bl=10); K.lapis(tulisL('WARTEL', 520, 120, 84), kL('#f3e8c4'), ba=0, tepi=.2, dalam=0, kasar=.4); K.lapis(poli((-180, 880), (2100, 872), (2100, 940), (-180, 950)), kL('#7a5937', .08, .14), by=14, bl=16); K.lapis(poli((-180, 944), (2100, 936), (2100, 1190), (-180, 1190)), kL('#5c4229', .08, .14), ba=0, tepi=.1, dalam=0); K.lapis(kotak(1500, 200, 250, 330), kL('#e9e0c6', .05), by=8, bl=9); K.datar(tulisL('TARIF', 1625, 250, 46), kL('#8a2f2a')); K.datar(banyak(*[G(6, (1530, 310 + i * 40), (1720 - 30 * (i % 3), 310 + i * 40)) for i in range(5)]), kL('#7c7258')); o['wt_latar'] = K.jadi((960, 540))
    K = Sprite(); K.lapis(P(('M', 250, 900), ('L', 830, 900), ('L', 900, 1260), ('L', 180, 1260), ('Z',)), kertas('#3a4c5c', .06, .06), by=18, bl=20, dalam=.25); K.lapis(kotak(330, 940, 260, 60, 8), kertas('#9fb08e', .04), by=3, bl=4); K.datar(tulis('2.400', 460, 970, 50), kertas('#23301f')); [K.lapis(kotak(336 + (i % 3) * 92, 1026 + (i // 3) * 54, 76, 42, 8), kertas('#dcd6c4', .05), by=4, bl=5, tepi=.5) for i in range(12)]; K.lapis(banyak(kotak(660, 920, 150, 50, 14), kotak(680, 1180, 160, 50, 14)), kertas('#2c3a47'), by=6, bl=7); o['wt_telepon'] = K.jadi((540, 1260))
    K = Sprite(); K.lapis(P(('M', 470, 700), ('C', 420, 700, 412, 800, 470, 806), ('C', 520, 860, 520, 1060, 470, 1114), ('C', 412, 1120, 420, 1220, 470, 1220), ('C', 540, 1220, 610, 1100, 610, 960), ('C', 610, 820, 540, 700, 470, 700), ('Z',)), kertas('#33475a', .06, .06), by=12, bl=13, tepi=.5); K.lapis(G(7, (480, 1214), (470, 1300), (520, 1360, 440, 1420, 500, 1500), (560, 1580, 470, 1640, 520, 1760)), kertas('#1f2c38'), by=4, bl=5); o['wt_gagang'] = K.jadi((540, 960)); K = Lebar(); K.datar(poli((-160, -90), (500, -90), (80, 1180), (-160, 1180)), kL('#ffffff'), alpha=.10); o['wt_kaca'] = K.jadi((960, 540)); return o
@sprite('lt_tutup')
def _tutup_tenda(): K = Lebar(); K.lapis(poli((852, 462), (1182, 458), (1196, 902), (838, 904)), kL(BT, .06, .05), by=8, bl=10); K.datar(banyak(*[P(('M', x, 462), ('C', x + 14, 600, x - 12, 760, x + 6, 902), ('L', x + 34, 902), ('C', x + 20, 760, x + 40, 600, x + 22, 462), ('Z',)) for x in (880, 960, 1040, 1120)]), kL(BM, .06), kasar=2, alpha=.5); return dict(lt_tutup=K.jadi((1016, 680)))
@sprite('tk_r_polos')
def _r_polos():
    from pagar import _kaki_polos
    K = Sprite(); h = 330; [K.lapis(P(('M', X(s_ * 48 - 27), Y(h + 60)), ('L', X(s_ * 48 + 27), Y(h + 60)), ('L', X(s_ * 46 + 23), Y(h + 322)), ('L', X(s_ * 46 - 23), Y(h + 322)), ('Z',)), kertas('#b17f5c'), by=8, bl=9) for s_ in (-1, 1)]; _kaki_polos(K, (-47, 47), h + 330, '#b17f5c'); return dict(tk_r_polos=K.jadi((NX, NY + h)))
@sprite('wt_meja')
def _wt_meja(): K = Lebar(); K.lapis(poli((-180, 944), (2100, 936), (2100, 1190), (-180, 1190)), kL('#5c4229', .08, .14), ba=0, tepi=.1, dalam=0); K.lapis(poli((-180, 880), (2100, 872), (2100, 940), (-180, 950)), kL('#7a5937', .08, .14), by=10, bl=12); return dict(wt_meja=K.jadi((960, 900)))
@sprite('lt_langit', 'lt_rumah', 'lt_tenda', 'lt_malam')
def _luar_tenda():
    """tenda biru dilihat dari jalan: rumah Nenek di kiri, tenda menutup gang sampai atap rumah belakang yang cuma kelihatan ujungnya"""
    o = {}; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#8fa3a6', .05, .04), ba=0, tepi=0, dalam=0); K.lapis(poli((1180, 470), (1300, 250), (1760, 246), (1880, 466)), kL('#6d3f30', .08, .1), by=10, bl=12); K.lapis(kotak(1230, 460, 600, 330), kL('#66614e', .07, .07), by=5, bl=7); K.datar(kotak(1600, 520, 110, 110), kL('#12161a')); K.lapis(poli((-180, 800), (2100, 794), (2100, 1190), (-180, 1190)), kL('#8a7358', .10, .05), by=-5, bl=10, tepi=.15, dalam=0); o['lt_langit'] = K.jadi((960, 540)); K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#1b2733', .06, .04), ba=0, tepi=0, dalam=0); K.datar(E(1640, 110, 44, 44), kL('#cfc7ab', .05)); K.lapis(poli((1180, 470), (1300, 250), (1760, 246), (1880, 466)), kL('#46291f', .08, .1), by=10, bl=12); K.lapis(poli((-180, 800), (2100, 794), (2100, 1190), (-180, 1190)), kL('#8a7358', .10, .05), by=-5, bl=10, tepi=.15, dalam=0); o['lt_malam'] = K.jadi((960, 540))
    K = Lebar(); _papanL(K, -170, 560, 330, 830, ['#8c8a70', '#827f66', '#969378'], 100); K.lapis(poli((-200, 370), (-180, 150), (520, 140), (660, 366), (640, 392), (-200, 396)), kL('#8a4a36', .08, .1), by=18, bl=20); K.lapis(kotak(300, 470, 190, 200), kL('#5b3f2b', .07, .13), by=9, bl=10); K.datar(kotak(318, 488, 154, 164), kL('#1a1d20')); K.lapis(kotak(20, 450, 180, 380), kL('#5b3f2b', .07, .13), by=9, bl=10); o['lt_rumah'] = K.jadi((960, 540))
    K = Lebar(); K.lapis(poli((560, 330), (1000, 190), (1500, 180), (1900, 330), (1880, 400), (580, 404)), kL(BM, .06, .05), by=18, bl=20); m = tL(poli((590, 396), (1880, 392), (1896, 900), (574, 906))); k0 = K.lapis; K.lapis(poli((590, 396), (1880, 392), (1896, 900), (574, 906)), kL(BI), by=12, bl=14); K.lapis = lambda f, t, **k: k0(f, t, potong=m, **k); _terpalL(K, 570, 1900, 390, 910, 9, 2); K.lapis = k0; n = 9; w = 1320 / n; K.lapis(P(('M', 566, 380), *sum([[('L', 566 + w * i, 420), ('C', 566 + w * (i + .2), 480, 566 + w * (i + .8), 480, 566 + w * (i + 1), 420)] for i in range(n)], []), ('L', 1886, 376), ('Z',)), kL('#e4dcc6', .05), by=8, bl=9)
    K.lapis(poli((860, 470), (1170, 466), (1190, 902), (842, 904)), kL('#3a2c1e', .06), by=2, bl=6); [K.lapis(kotak(q, 300, 24, 616), kL('#a98a4c', .08, .1), by=8, bl=9) for q in (836, 1176)]; o['lt_tenda'] = K.jadi((960, 540)); return o
@sprite('kt_gang', 'kt_daun', 'kt_pagar', 'kt_belakang')
def _kota():
    o = {}; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#59616a', .05), ba=0, tepi=0, dalam=0)
    for i, (x, w, c) in enumerate(((-180, 520, '#8d8a80'), (340, 560, '#a29c8c'), (900, 520, '#7f8a8c'), (1420, 700, '#998f7e'))): K.lapis(poli((x, -110), (x + w - 6, -110), (x + w - 8, 850), (x + 2, 850)), kL(c, .06, .04), by=8, bl=10)
    for x, c in ((-60, '#5d4a3a'), (1540, '#3f5560')): K.lapis(kotak(x, 250, 280, 600), kL('#3a3733', .06), by=9, bl=10); K.lapis(kotak(x + 20, 270, 240, 580), kL(c, .07, .08), by=4, bl=5)
    for x in (380, 1180): K.lapis(kotak(x, 280, 190, 190), kL('#3a3733', .06), by=7, bl=8); K.datar(kotak(x + 14, 294, 162, 162), kL('#1a1f24')); K.datar(banyak(*[G(6, (x + 40 + i * 36, 294), (x + 40 + i * 36, 456)) for i in range(4)]), kL('#6b6f70'))
    K.lapis(kotak(660, 190, 330, 660), kL('#35322e', .06), by=9, bl=10); K.datar(kotak(686, 216, 278, 634), kL('#2b2118')); K.lapis(poli((-180, 842), (2100, 836), (2100, 1190), (-180, 1190)), kL('#5b5e60', .07, .05), by=-6, bl=12, tepi=.2, dalam=0); K.lapis(poli((600, 846), (1050, 844), (1080, 900), (572, 904)), kL('#85827a', .07), by=8, bl=9); K.datar(banyak(G(4, (-160, 130), (600, 170, 1300, 170, 2090, 120)), G(4, (-160, 160), (600, 210, 1300, 206, 2090, 150))), kL('#25282b')); o['kt_gang'] = K.jadi((960, 540))
    K = Lebar(); K.lapis(kotak(686, 216, 278, 634), kL('#6b4c33', .07, .12), by=7, bl=8); [K.datar(kotak(712, q, 226, 250), kL('#5a3f29'), alpha=.8) for q in (246, 546)]; K.lapis(E(934, 540, 12, 12), kL('#c9b26a'), by=3, bl=3); o['kt_daun'] = K.jadi((686, 540))
    K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#23282d', .06), ba=0, tepi=0, dalam=0); K.lapis(poli((-180, 60), (620, 60), (620, 1200), (-180, 1200)), kL('#7d7a70', .07, .05), by=10, bl=12); K.lapis(poli((1300, 60), (2100, 60), (2100, 1200), (1300, 1200)), kL('#7d7a70', .07, .05), by=10, bl=12); K.datar(poli((620, 60), (1300, 60), (1300, 1200), (620, 1200)), kL('#0d1013')); K.lapis(poli((-180, 20), (2100, 16), (2100, 84), (-180, 90)), kL('#8e8b80', .07), by=9, bl=10); o['kt_belakang'] = K.jadi((960, 540))
    K = Lebar(); K.lapis(kotak(620, 120, 680, 1080), kL('#4b5a55', .07, .08), by=10, bl=12); [K.datar(kotak(652, q, 616, 300), kL('#41504b', .07), alpha=.85) for q in (160, 510, 860)]; r = np.random.default_rng(7); K.datar(banyak(*[E(r.uniform(640, 1280), r.uniform(140, 1180), r.uniform(6, 26), r.uniform(4, 16), r.uniform(0, 3)) for _ in range(34)]), kL('#7a4d30', .1), kasar=2, alpha=.55); K.lapis(kotak(640, 610, 90, 34, 8), kL('#8c8f8a', .06), by=6, bl=7); o['kt_pagar'] = K.jadi((960, 660)); return o
@sprite('un_', 'kn_', 'kuas', 'gembokB', 'melati', 'senterB', 'sandal_ikat')
def _kecil_tj():
    o = {}; K = Lebar(); K.lapis(kotak(520, 170, 880, 740, 8), pL(parang(60), '#c9a45c', '#a67f3c'), by=20, bl=22); K.lapis(kotak(570, 220, 780, 640), kL('#efe6cd', .04), by=4, bl=5); K.datar(tulisL('Undangan', 960, 330, 78), kL('#7a2b30'), kasar=.4); K.datar(gores('Bayu', 800, 560, 150, w=92, lb=12, seed=2, goyang=.4), kL('#3a2a22', .1), kasar=.4); K.datar(G(4, (720, 610), (960, 622, 960, 622, 1200, 608)), kL('#a67f3c')); K.datar(tulisL('Malam Jumat', 960, 700, 66), kL('#3a2a22'), kasar=.4); K.datar(tulisL('Klaten, 2003', 960, 784, 40), kL('#7c6a52'), kasar=.4); o['un_'] = K.jadi((960, 540))
    K = Sprite(); K.lapis(lambda c: (c.arc(540, 760, 78, 0, 7), c.set_line_width(26), c.stroke()), kertas('#b39a55', .07, .06), by=8, bl=9, tepi=.6); K.lapis(banyak(kotak(526, 834, 28, 300, 6), kotak(552, 1060, 52, 24), kotak(552, 1104, 38, 24)), kertas('#b39a55', .07, .06), by=8, bl=9, tepi=.6); o['kn_'] = K.jadi((540, 760)); K = Sprite(); K.lapis(kotak(520, 560, 40, 260, 14), kertas('#1d1a1a'), by=7, bl=8, tepi=.5); K.lapis(kotak(530, 815, 20, 70, 4), kertas('#b9bdb8'), by=4, bl=4); K.lapis(P(('M', 528, 880), ('L', 552, 880), ('L', 548, 950), ('L', 540, 964), ('L', 532, 950), ('Z',)), kertas(CK), by=3, bl=4); o['kuas'] = K.jadi((540, 964))
    K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#3b2a1c'), ba=0, tepi=0, dalam=0); _papanL(K, -170, 2100, -110, 1200, ['#6d6a4c', '#646144', '#767354'], 210); K.lapis(poli((300, 440), (1000, 436), (1004, 520), (300, 526)), kL('#6c6f6c', .07, .08), by=9, bl=10, tepi=.5); K.lapis(lambda c: (c.set_line_width(44), c.move_to(848, 660), c.line_to(848, 520), c.arc(960, 520, 112, math.pi, 2 * math.pi), c.line_to(1072, 660), c.stroke()), kL('#a9aeaa', .06, .06), by=9, bl=10, tepi=.6); K.lapis(kotak(790, 610, 340, 290, 30), kL('#b8974a', .07, .08), by=16, bl=18, tepi=.6); K.datar(banyak(E(960, 730, 28, 28), poli((946, 740), (974, 740), (984, 820), (936, 820))), kL('#1d1712')); o['gembokB'] = K.jadi((960, 540))
    K = Sprite(); r = np.random.default_rng(3); t = np.linspace(0, 1, 26); K.lapis(banyak(*[E(540 + 118 * math.cos(math.pi * (1 - q)) * (1 - .25 * math.sin(q * math.pi)), 330 + 330 * math.sin(q * math.pi) + r.uniform(-5, 5), 15, 13) for q in t]), kertas('#eee9d6', .06), by=6, bl=7, tepi=.5); K.lapis(banyak(*[E(540 + r.uniform(-14, 14), 670 + i * 20, 15, 12) for i in range(5)]), kertas('#eee9d6', .06), by=5, bl=6, tepi=.5); K.lapis(E(540, 660, 22, 20), kertas('#a13a34'), by=4, bl=5); o['melati'] = K.jadi((540, 300))
    K = Sprite(); K.lapis(kotak(486, 700, 108, 330, 16), kertas('#8a2f2a', .06, .06), by=10, bl=11); K.lapis(poli((470, 640), (610, 640), (594, 720), (486, 720)), kertas('#b9bdb8', .06), by=7, bl=8, tepi=.6); o['senterB'] = K.jadi((540, 900)); K = Lebar(); K.lapis(poli((820, -120), (960, -120), (966, 800), (816, 800)), kL('#7a5836', .08, .13), by=16, bl=18)
    for x, y, rt in ((640, 860, -.25), (1120, 880, .2)): g = lambda f, x=x, y=y, rt=rt: (lambda c: (c.save(), c.translate(x, y), c.rotate(rt), f(c), c.restore())); K.lapis(g(P(('M', -230, 0), ('C', -230, -90, -60, -100, 60, -84), ('C', 190, -70, 240, -50, 240, 0), ('C', 230, 60, 100, 80, -60, 80), ('C', -190, 80, -230, 60, -230, 0), ('Z',))), kL('#b8493c', .07, .05), by=14, bl=16); K.lapis(g(banyak(G(22, (120, -4), (20, -90, -60, -80, -110, -70)), G(22, (120, -4), (20, 80, -60, 74, -110, 66)))), kL('#e6d9b8', .06), by=6, bl=7)
    K.lapis(banyak(G(9, (590, 800), (700, 700, 800, 720, 884, 640)), G(9, (1100, 820), (1040, 720, 960, 700, 894, 650)), *[G(9, (812, 600 + i * 18), (890, 612 + i * 18), (970, 600 + i * 18)) for i in range(4)]), kL('#d8c79c', .08), by=4, bl=5); o['sandal_ikat'] = K.jadi((960, 540)); return o
# ---------------------------------------------------------------- meja siaran penutup (sama dengan Tujuh Piring, isi panggungnya bebas)
@sprite('rl_tirai_a', 'rl_tirai_b')
def _tiraiR():
    o = {}; x, y, w, h = PR_R
    for nm, x0, s in (('rl_tirai_a', x, 1), ('rl_tirai_b', x + w, -1)):
        K = Lebar()
        for i in range(7): a = x0 + s * i * w / 14; K.lapis(P(('M', a, y - 4), ('L', a + s * w / 14 * 1.12, y - 4), ('C', a + s * w / 14 * 1.2, y + h * .5, a + s * w / 14 * .95, y + h * .8, a + s * w / 14 * 1.1, y + h + 4), ('L', a, y + h + 4), ('Z',)), pL(parang(46), ('#6d262b', '#7d3034')[i % 2], '#9a5a42'), by=5 * s, bl=7, ba=.5, dalam=.2)
        o[nm] = K.jadi((x0, y))
    return o
def siaran(isi, u, T):
    """isi = gambar penuh layar yang mengecil jadi panggung kertas di meja siaran"""
    e = eio(u / 1.4); x, y, w, h = PR_R; z = math.exp(campur(math.log(LW / w), 0, e)) * (1 + .010 * max(0, u - 1.4)); cam = (z, campur(x + w / 2, 960, e), campur(y + h / 2, 540, e), 960, 540); im = kosongL('rl_latar', cam); tr = eio((u - T + 1.7) / 1.0); a = layar(cam, x, y); M_ = np.float32([[z * w / LW, 0, a[0]], [0, z * h / LH, a[1]]]); s2 = cv2.warpAffine(isi, M_, (LW, LH), flags=cv2.INTER_AREA); v = cv2.warpAffine(np.full((LH, LW), 255, np.uint8), M_, (LW, LH)); o = cv2.convertScaleAbs(s2, alpha=campur(1, .92, e))
    def benda(c, hitam=False):
        tp = (lambda sp: dict(im=np.dstack([np.zeros_like(sp['im'][:, :, :3]), sp['im'][:, :, 3]]), x=sp['x'], y=sp['y'], p=sp['p'])) if hitam else (lambda sp: sp)
        for nm in ('rl_tirai_a', 'rl_tirai_b'): tempel(c, tp(S[nm]), sx=.10 + .92 * tr, sy=1, cam=cam)
        for nm in ('rl_bingkai', 'rl_mik', 'rl_radio'): tempel(c, tp(S[nm]), cam=cam)
    lat = im.copy(); benda(lat); lit = cahayaL(lat, u, [(*layar(cam, 960, 480), 640 * z, .95, HANGAT), (*layar(cam, 1640, 146), 260 * z, .6, (.35, .5, 1.2)), (*layar(cam, 1700, 780), 260 * z, .6 * lampu(u, 3), HANGAT)], biru=.85, jenuh=.62); hit = np.full_like(im, 255); benda(hit, True); return np.where((v[..., None] > 127) & (hit > 127), o, lit)
def rara_besar(im, cam, xy, s, u, kepala, **k): h = tokohL(im, cam, 'rd', xy, s, u, kepala=kepala, **k); kx, ky = h['kepala']; tempel(im, S['pita'], dx=kx - 540, dy=ky - 1015, sx=s, rot=kepala.get('rot', 0), cam=cam, p=(540, 1015)); return h
def uap(im, cam, u, x, y, k=1.0, l=1.0):
    q = np.zeros((LH // 4, LW // 4), np.float32)
    for i in range(5): v = (u * .35 + i / 5) % 1; xx, yy = layar(cam, x + (70 * math.sin(i * 2.4) + 26 * math.sin(u * 1.4 + i)) * l, y - 260 * v * l); cv2.circle(q, (int(xx / 4), int(yy / 4)), max(1, int((14 + 26 * v) * cam[0] * l)), float(math.sin(v * math.pi) * .5), -1)
    q = cv2.resize(cv2.GaussianBlur(q, (0, 0), 9), (LW, LH)); im[:] = cv2.add(im, cv2.convertScaleAbs(q, alpha=62 * k)[..., None].repeat(3, 2))
