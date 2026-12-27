"""CERITA 17 'Udah Makan Kok' (Purwokerto 1996): dapur dengan meja makan dan telepon dinding, sendok yang mengetuk piring kosong, Mbah berblangkon (hidup & hantu hitam-putih yang pupilnya berbentuk sendok).
Cacatnya punya sebab: ia terlalu lama menunggu piringnya diisi, jadi yang terlihat di matanya tinggal sendok. Waktu menerkam pupilnya biasa. Badannya wajar, tanpa luka, tanpa darah.
Denah DAPUR: jendela kiri atas, rak panci tengah, telepon dinding kanan, meja makan di depan kiri (yang duduk ada di belakang meja). RUANG DEPAN: dinding papan zaitun, pintu bertirai menuju dapur di tengah."""
from nanti import *
from nanti import _abu
from benda import _papan_dinding
from warung import PR, _pr_muka, _pr_tubuh, _daf
import tokoh as _tk, tangan as TG
FOTO = (.96, .92, .86)
KAKI, MEJA = 1500, 1150                                          # telapak kaki orang berdiri; permukaan meja
def daftar_orang(n, q, hantu=False):
    """orang dewasa baru dari pola Tujuh Piring: muka, badan, tangan, mulut murung & senyum"""
    PR[n] = q; UK[n] = dict(hip=446, bahu=(112, 68), L=(204, 196), kulit=q['kulit']); s = str(q) + str(hantu)
    def muka():
        o = _pr_muka(n); K = Sprite(); K.datar(G(7, (484, 948), (510, 974, 570, 974, 596, 948)), kertas('#4d2a26')); o[n + '_ms'] = K.jadi((540, 956)); K = Sprite(); K.datar(G(7, (498, 966), (520, 950, 560, 950, 584, 966)), kertas('#4d2a26')); o[n + '_murung'] = K.jadi((540, 956)); return {k: _abu(v, .96) for k, v in o.items()} if hantu else o
    _daf(f'otm_{n}', muka, [f'{n}_{k}' for k in ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1', 'ms', 'murung')], s + inspect.getsource(daftar_orang)); _daf(f'ott_{n}', lambda: _pr_tubuh(n), [f'tb_{n}', f'tk_{n}', f'tk_{n}_duduk', f'tl_{n}'], s + 't'); _daf(f'otg_{n}', lambda: _tk._tgn(n), [f'tt_{n}_bulat', f'tt_{n}_buka'], s + 'g')
import inspect
daftar_orang('mb', dict(kulit='#a87a58', gelap='#7c5840', baju=('lurik', '#6d5a3c', '#4c3f2b'), kerah='#8a744e', rambut='putih', kumis='putih', tua=True, celana='#4a4038')); daftar_orang('mx', dict(kulit='#aaa498', gelap='#736d62', baju=('lurik', '#77736a', '#57534b'), kerah='#8b867b', rambut='putih', kumis='putih', tua=True, celana='#55514a'), True)
@sprite('mb_blangkon', 'mx_blangkon', 'sd_ki', 'sd_ka')
def _blangkon():
    o = {}
    for k, a, b, c_ in (('mb_blangkon', '#4a3020', '#b08a55', '#2f1e14'), ('mx_blangkon', '#55514a', '#8f8a7e', '#36332e')):
        K = Sprite(); K.lapis(P(('M', 352, 668), ('C', 332, 560, 380, 462, 540, 454), ('C', 700, 462, 748, 560, 728, 668), ('C', 640, 624, 440, 624, 352, 668), ('Z',)), pola(kawung(44), a, b), by=11, bl=12, tepi=.4, dalam=.25); K.lapis(P(('M', 350, 672), ('C', 440, 622, 640, 622, 730, 672), ('L', 726, 628), ('C', 640, 584, 560, 590, 540, 616), ('C', 520, 590, 440, 584, 354, 628), ('Z',)), kertas(c_, .07, .08), by=7, bl=8, tepi=.45); K.datar(banyak(G(4, (540, 616), (500, 560, 450, 520, 420, 510)), G(4, (540, 616), (580, 560, 630, 520, 660, 510))), kertas(c_), alpha=.6); o[k] = K.jadi((540, 1015))
    for k, cx in (('sd_ki', 462), ('sd_ka', 618)): K = Sprite(); K.datar(banyak(E(cx, 758, 15, 18), G(7, (cx, 774), (cx, 800))), kertas('#1f1d1e', .03), kasar=.3); K.datar(E(cx - 3, 755, 8, 10), kertas('#8d9294'), kasar=.3); o[k] = K.jadi((cx, 772))
    return o
class sendokmata:
    """selama blok ini pupil Mbah berbentuk sendok"""
    def __enter__(s): s.lama = {k: S[k] for k in ('mx_pki', 'mx_pka')}; S.update(mx_pki=S['sd_ki'], mx_pka=S['sd_ka'])
    def __exit__(s, *a): S.update(s.lama)
def mbah(im, cam, n, xy, s, t, kepala=None, senyum=False, sendok_=True, **k):
    kp = dict(kepala or {}); kp.setdefault('mulut', f'{n}_ms' if senyum else f'{n}_murung'); h = orang(im, cam, n, xy, s, t, kepala='kosong', **k)
    if n == 'mx' and sendok_:
        with sendokmata(): pria(im, cam, n, h['kepala'], s, t, badan=False, **kp)
    else: pria(im, cam, n, h['kepala'], s, t, badan=False, **kp)
    tempel(im, S[n + '_blangkon'], rot=kp.get('rot', 0) + .011 * halus(t, 1.2, 4), cam=di(cam, (540, 1015), h['kepala'], s)); return h
# ---------------------------------------------------------------- dapur
JD, TL = (70, 330, 300, 340), (968, 560)                         # jendela; pusat telepon
@sprite('dp_latar', 'dp_malam', 'dp_pagi', 'dp_kusen', 'dp_meja', 'dp_telepon', 'dp_gagang', 'dp_gantung')
def _dapur17():
    o = {}; x, y, w, h = JD; K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#5a4a34', .07, .05), ba=0, tepi=0, dalam=0); K.lapis(kotak(-20, -20, 1120, 960), kertas('#b08d55', .07, .05), ba=0, tepi=0, dalam=.12); r = np.random.default_rng(7); K.datar(banyak(*[E(r.uniform(0, W), r.uniform(0, 900), r.uniform(40, 120), r.uniform(14, 44)) for _ in range(10)]), kertas('#94733f'), kasar=3, alpha=.32)
    K.lapis(kotak(-20, 900, 1120, 510), kertas('#a89c7a', .05, .04), by=0, bl=6, tepi=.3); K.datar(banyak(*[G(4, (-20, 900 + i * 86), (1100, 902 + i * 86)) for i in range(6)], *[G(4, (i * 90 + (j % 2) * 0, 900 + j * 86), (i * 90, 986 + j * 86)) for i in range(13) for j in range(6)]), kertas('#6e6548'), alpha=.55); K.lapis(kotak(-20, 888, 1120, 22), kertas('#6b4a30', .08, .14), by=7, bl=8, tepi=.4)
    K.lapis(kotak(-20, 1396, 1120, 560), kertas('#7a5140', .08, .05), by=-5, bl=10, tepi=.2)
    for yy in (1450, 1530, 1650, 1820): K.datar(G(4, (-20, yy), (1100, yy + 3)), kertas('#4a2e24'), alpha=.6)
    for i in range(-5, 6): K.datar(G(4, (540 + i * 150, 1396), (540 + i * 300, 1960)), kertas('#4a2e24'), alpha=.5)
    K.lapis(kotak(430, 560, 400, 22), kertas('#6b4a30', .08, .15), by=13, bl=14, tepi=.45)                  # rak panci
    for cx, a, b, c in ((500, 52, 92, '#8d9294'), (624, 60, 112, '#767d80')): K.lapis(kotak(cx - a, 560 - b, 2 * a, b, 14), kertas(c, .06, .08), by=9, bl=10, tepi=.5); K.lapis(banyak(E(cx, 560 - b, a + 7, 11), E(cx, 545 - b, 11, 9)), kertas('#9da3a4', .06, .08), by=5, bl=6, tepi=.5)
    K.lapis(P(('M', 716, 560), ('L', 724, 480), ('L', 798, 480), ('L', 806, 560), ('Z',)), kertas('#a8432f', .07), by=8, bl=9, tepi=.4)
    for cx, l in ((470, 120), (550, 150), (640, 108), (730, 140)): K.lapis(banyak(G(7, (cx, 582), (cx, 582 + l * .55)), E(cx, 582 + l * .78, 24, l * .24)), kertas('#6f7678', .06, .08), by=7, bl=8, tepi=.5)
    K.datar(kotak(x, y, w, h), kertas('#151b22')); o['dp_latar'] = opak(K)
    for k, c1, c2 in (('dp_malam', '#28384c', '#172029'), ('dp_pagi', '#dfe2cc', '#9aa889')):
        K = Sprite(); K.lapis(kotak(x, y, w, h), kertas(c1, .05), ba=0, tepi=0, dalam=.2); K.lapis(poli((x, y + 260), (x + 90, y + 230), (x + 190, y + 266), (x + w, y + 240), (x + w, y + h), (x, y + h)), kertas(c2, .06), by=4, bl=7, ba=.4)
        if k == 'dp_malam': K.lapis(E(x + 212, y + 80, 34, 34), kertas('#e3dabb', .05), by=0, ba=0, tepi=.2, dalam=.1); K.datar(banyak(*[E(x + a, y + b, 3, 3) for a, b in ((40, 60), (90, 130), (140, 50), (60, 190), (250, 170), (180, 160))]), kertas('#dfe0d0'), kasar=.2)
        o[k] = K.jadi((540, 960))
    K = Sprite(); g = lambda c: (c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), c.rectangle(x - 30, y - 30, w + 60, h + 60), c.rectangle(x - 2, y - 2, w + 4, h + 4), c.fill()); K.lapis(g, kertas('#5b3f2a', .08, .14), by=12, bl=14, tepi=.4); K.lapis(banyak(kotak(x + w / 2 - 8, y, 16, h), kotak(x, y + h / 2 - 7, w, 14)), kertas('#5b3f2a', .08, .1), by=5, bl=6, ba=.5); o['dp_kusen'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(kotak(604, MEJA + 60, 44, 390, 6), kertas('#5b3d28', .08, .14), by=10, bl=11, tepi=.4); K.lapis(P(('M', -60, MEJA + 6), ('L', 668, MEJA), ('C', 676, MEJA + 60, 664, MEJA + 150, 672, MEJA + 222), *[('L', 660 - i * 46, MEJA + (238 if i % 2 else 214)) for i in range(17)], ('Z',)), pola(megamendung(110), '#3f6a66', '#c9b98a'), by=16, bl=18, tepi=.45, dalam=.18); K.lapis(poli((-60, MEJA - 24), (674, MEJA - 28), (694, MEJA + 22), (-60, MEJA + 28)), kertas('#547f79', .06, .05), by=8, bl=9, tepi=.5); o['dp_meja'] = K.jadi((540, 960))
    a, b = TL; K = Sprite(); K.lapis(kotak(a - 62, b - 96, 124, 214, 18), kertas('#7e2f2a', .06, .05), by=11, bl=12, tepi=.5); K.lapis(E(a, b + 36, 46, 46), kertas('#e4dac0', .05), by=5, bl=6, tepi=.4); K.datar(banyak(*[E(a + 32 * math.cos(q), b + 36 + 32 * math.sin(q), 6.5, 6.5) for q in np.arange(10) * math.tau / 11]), kertas('#4a1d1a'), kasar=.3); K.lapis(E(a, b + 36, 15, 15), kertas('#7e2f2a'), by=3, bl=3); K.lapis(banyak(kotak(a - 50, b - 74, 22, 34, 5), kotak(a + 28, b - 74, 22, 34, 5)), kertas('#5e211d', .06), by=5, bl=6, tepi=.4); o['dp_telepon'] = K.jadi((a, b))
    K = Sprite(); K.lapis(banyak(kotak(516, 860, 48, 200, 22), kotak(498, 840, 62, 66, 22), kotak(498, 1014, 62, 66, 22)), kertas('#8a352f', .06, .05), by=9, bl=10, tepi=.55); o['dp_gagang'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(lambda c: (c.set_line_width(7), c.move_to(a - 20, b + 118), c.curve_to(a - 30, b + 330, a - 120, b + 330, a - 100, b + 150), c.stroke()), kertas('#5e211d', .06), by=5, bl=6); K.datar(banyak(*[G(5, (a - 20 - 4 * i - 9, b + 150 + 12 * i), (a - 20 - 4 * i + 9, b + 154 + 12 * i)) for i in range(9)]), kertas('#3f1512'), alpha=.6); o['dp_gantung'] = K.jadi((a, b)); return o
def dapur(cam, t, pagi=False, gagang=True, getar_=0.0):
    im = kosong('dp_latar', cam); tempel(im, S['dp_pagi' if pagi else 'dp_malam'], cam=cam); tempel(im, S['dp_kusen'], cam=cam); tempel(im, S['dp_telepon'], dx=getar_, cam=cam); gagang and tempel(im, S['dp_gagang'], dx=TL[0] - 540 + getar_ * 1.5, dy=TL[1] - 66 - 960, rot=math.pi / 2, sx=.62, cam=cam); return im
def meja(im, cam): tempel(im, S['dp_meja'], cam=cam)
def gagang(im, cam, xy, s=.62, rot=0.0): tempel(im, S['dp_gagang'], dx=xy[0] - 540, dy=xy[1] - 960, sx=s, rot=rot, cam=cam)
def piring(im, cam, xy, isi='kosong', s=.9): tempel(im, S['pr_' + isi], dx=xy[0] - 540, dy=xy[1] - 980, sx=s, cam=cam)
def sendok(im, cam, xy, s, rot): tempel(im, S['pb_sendok'], dx=xy[0] - 540, dy=xy[1] - 1220, sx=s, rot=rot, cam=cam)
def ketukan(u, waktu, lama=.26):
    """0..1: seberapa terangkat sendoknya; 0 tepat di setiap waktu ketukan"""
    d = min([abs(u - w) for w in waktu] or [9]); return eio(d / lama)
def uap(im, cam, t, xy, s=1.0, k=1.0):
    for i in range(3): q = (t * .45 + i / 3) % 1; [tempel(im, S['dp_uap'], dx=xy[0] + (i - 1) * 46 * s + 12 * math.sin(t * 2 + i * 2) - 540, dy=xy[1] - 170 * s * q - 960, sx=s * (.7 + .4 * q), cam=cam, alpha=k * .24 * math.sin(math.pi * q)) for _ in (0, 1)]
@sprite('dp_uap', 'pt_tirai', 'pt_isi')
def _tirai():
    o = {}; K = Sprite(); K.lapis(G(13, (540, 1020), (516, 990, 566, 950, 540, 910)), kertas('#eef0ea', .04), by=3, bl=6, ba=.25, tepi=.4); o['dp_uap'] = K.jadi((540, 960)); K = Sprite(); x, y, w, h = PT17; K.lapis(kotak(x - 36, y - 36, w + 72, h + 40), kertas('#5b3f2a', .08, .15), by=14, bl=16, tepi=.45); K.lapis(kotak(x, y, w, h), kertas('#d0a45c', .05), ba=0, tepi=0, dalam=.25); K.lapis(kotak(x, y + 640, w, h - 640), kertas('#7a5140', .06), by=-3, bl=5); o['pt_isi'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(G(12, (x - 14, y + 14), (x + w + 14, y + 12)), kertas('#8a673a'), by=5, bl=6)
    for i, q in enumerate((x, x + w / 2)): K.lapis(P(('M', q, y + 16), ('L', q + w / 2 + 4, y + 16), ('C', q + w / 2 - 8, y + 260, q + w / 2 + 10, y + 520, q + w / 2, y + 760), ('L', q + 4, y + 770), ('C', q + 14, y + 520, q - 6, y + 260, q, y + 16), ('Z',)), pola(parang(70), '#7c3b33', '#c79a62'), by=10, bl=12, tepi=.4, dalam=.22); K.datar(banyak(*[G(6, (q + a, y + 20), (q + a + 6, y + 380), (q + a - 4, y + 740)) for a in (40, 90, 140)]), kertas('#4c1f1a'), kasar=1.4, alpha=.35)
    o['pt_tirai'] = K.jadi((x, y)); return o
PT17 = (380, 380, 330, 850)                                     # pintu bertirai di ruang depan
def ruang_depan17(cam, t):
    im = kosong('bg_ruang', cam); tempel(im, S['pt_isi'], cam=cam); tempel(im, S['pt_tirai'], rot=.006 * math.sin(t * 1.3), cam=cam); return im
S['sd_ki'], S['bp_murung']
@sprite('mj17', 'dp_suap')
def _taplak():
    """meja makan dari atas untuk bidikan dekat; dan sesuap nasi"""
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), pola(megamendung(230), '#3f6a66', '#8fa58c'), ba=0, tepi=0, dalam=0); K.datar(banyak(G(12, (-20, 420), (400, 400, 700, 470, 1100, 430)), G(12, (-20, 1480), (300, 1520, 800, 1440, 1100, 1500))), kertas('#24423f'), kasar=2, alpha=.35); o = dict(mj17=opak(K)); K = Sprite(); K.lapis(P(('M', 512, 968), ('C', 514, 944, 530, 934, 544, 936), ('C', 562, 938, 572, 950, 570, 968), ('C', 550, 976, 530, 976, 512, 968), ('Z',)), kertas('#f3eee0', .09), by=3, bl=4, tepi=.4); o['dp_suap'] = K.jadi((540, 960)); return o
