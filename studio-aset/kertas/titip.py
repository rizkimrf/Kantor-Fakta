"""CERITA 18 'Titip Dulu Ya' (Palembang 1998): kardus bertali rafia merah yang selalu balik, Kakek penjaga pasar (hidup & hantu hitam-putih), teras rumah papan, tepi kali, kamar Rara, los pasar dengan bangku penjaga.
Cacatnya punya sebab: ia terlalu lama menjaga titipan, jadi tali rafia kardus itu melilit kedua tangannya. Satu-satunya warna pada hantu ini adalah rafia merahnya. Badannya wajar, tanpa luka, tanpa darah.
Denah PASAR: los tertutup di belakang, bangku penjaga di kanan depan; yang berdiri di kiri, yang duduk di kanan. TERAS: jendela kiri, pintu kanan. KAMAR: dinding papan ungu, ranjang kiri, tikar tengah."""
from dapur import *
from warung import tokohL
from nanti import _abu
import bantal                                                    # dinding kamar Rara, celana duduk
KJ = 1174                                                        # permukaan bangku pasar
daftar_orang('jp', dict(kulit='#96694a', gelap='#6d4a34', baju=('lurik', '#41596a', '#2c3e4c'), kerah='#56707f', rambut='putih', kumis='', tua=True, celana='#3a3a40')); daftar_orang('jh', dict(kulit='#a6a094', gelap='#6f695e', baju=('lurik', '#74716a', '#55524b'), kerah='#8a867b', rambut='putih', kumis='', tua=True, celana='#52504b'), True)
RF = '#b8402f'                                                   # rafia merah
def _kardus(K, cx, cy, w, h, tali=True):
    K.lapis(kotak(cx - w / 2, cy - h / 2, w, h, 4), kertas('#a27a4c', .08, .06), by=15, bl=17, tepi=.5, dalam=.22); K.lapis(poli((cx - w / 2 - 4, cy - h / 2 - 2), (cx + w / 2 + 4, cy - h / 2 - 4), (cx + w / 2 - 6, cy - h / 2 + h * .20), (cx - w / 2 + 6, cy - h / 2 + h * .21)), kertas('#b88d5b', .08, .06), by=6, bl=7, tepi=.5)
    K.datar(banyak(*[G(3, (cx - w * .42, cy + h * q), (cx + w * .42, cy + h * q + 2)) for q in (-.12, .02, .16, .30, .42)]), kertas('#7d5b36'), alpha=.35); K.lapis(kotak(cx - w * .40, cy + h * .10, w * .30, h * .26, 3), kertas('#ddd0ae', .06), by=3, bl=4, tepi=.5); K.datar(banyak(*[G(4, (cx - w * .37, cy + h * (.16 + i * .06)), (cx - w * (.14 + .05 * (i % 2)), cy + h * (.16 + i * .06))) for i in range(3)]), kertas('#4a3a2c'), alpha=.8)
    if tali: K.lapis(banyak(G(w * .045, (cx + w * .10, cy - h / 2 - 2), (cx + w * .11, cy + h / 2 + 2)), G(w * .045, (cx - w / 2 - 2, cy - h * .02), (cx + w / 2 + 2, cy - h * .03))), kertas(RF, .10, .16), by=5, bl=6, tepi=.6); x, y = cx + w * .105, cy - h * .025; K.lapis(banyak(G(w * .035, (x, y), (x - w * .16, y - h * .20), (x - w * .16, y + h * .06), (x, y)), G(w * .035, (x, y), (x + w * .16, y - h * .20), (x + w * .16, y + h * .06), (x, y)), G(w * .03, (x, y), (x - w * .06, y + h * .28)), G(w * .03, (x, y), (x + w * .08, y + h * .24)), E(x, y, w * .04, w * .035)), kertas(RF, .10, .12), by=6, bl=7, tepi=.6)
@sprite('kd', 'kd_polos', 'rf_lilit', 'rf_lepas', 'jp_peci', 'jh_peci', 'jp_janggut', 'jh_janggut', 'jp_sarung', 'jh_sarung')
def _titipan():
    o = {}
    for k, t in (('kd', True), ('kd_polos', False)): K = Sprite(); _kardus(K, 540, 960, 420, 310, t); o[k] = K.jadi((540, 960))
    K = Sprite(); r = np.random.default_rng(18)                  # lilitan di dua tangan yang menempel di muka kardus
    for sg in (-1, 1): cx = 540 + sg * 78; K.lapis(banyak(*[G(11, (cx - 50, 926 + i * 19 + sg * 3), (cx, 938 + i * 19 + r.uniform(-6, 6)), (cx + 50, 922 + i * 19)) for i in range(5)]), kertas(RF, .12, .16), by=5, bl=5, tepi=.65)
    K.lapis(banyak(*[G(10, (478, 934 + i * 24), (540, 922 + i * 30 + r.uniform(-8, 8)), (602, 938 + i * 22)) for i in range(4)], G(9, (520, 1004), (500, 1050), (512, 1092)), G(9, (556, 1004), (580, 1040), (572, 1080))), kertas(RF, .12, .16), by=6, bl=6, tepi=.65); o['rf_lilit'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(banyak(G(12, (440, 960), (480, 900, 520, 1010, 560, 950), (600, 900, 640, 990, 660, 940)), G(12, (470, 990), (520, 950, 570, 1030, 630, 985))), kertas(RF, .12, .16), by=6, bl=7, tepi=.6); o['rf_lepas'] = K.jadi((540, 960))
    for n, a, b, sr, g1, g2 in (('jp', '#25242a', '#3a3940', '#e6e0d2', '#7c2f35', '#c9b48a'), ('jh', '#57544d', '#6d6a61', '#dcd9cf', '#5f5c55', '#97938a')):
        K = Sprite(); K.lapis(P(('M', 362, 640), ('L', 384, 462), ('C', 440, 434, 640, 434, 696, 462), ('L', 718, 640), ('C', 640, 610, 440, 610, 362, 640), ('Z',)), kertas(a, .07, .06), by=12, bl=13, tepi=.45, dalam=.25); K.lapis(P(('M', 384, 464), ('C', 440, 436, 640, 436, 696, 464), ('C', 640, 486, 440, 486, 384, 464), ('Z',)), kertas(b, .07, .05), by=4, bl=5, tepi=.4)
        if n == 'jh': K.lapis(banyak(*[E(x, y, p, q) for x, y, p, q in ((440, 468, 40, 10), (540, 456, 62, 11), (640, 468, 38, 10), (430, 614, 44, 9), (640, 612, 40, 9))]), kertas('#cdc8bb', .14, .05), by=2, bl=3, ba=.3, tepi=.2, dalam=.1, kasar=2.4)
        o[n + '_peci'] = K.jadi((540, 1015)); K = Sprite(); K.lapis(P(('M', 474, 986), ('C', 500, 1002, 580, 1002, 606, 986), ('C', 604, 1040, 572, 1084, 540, 1096), ('C', 508, 1084, 476, 1040, 474, 986), ('Z',)), kertas(sr, .08, .10), by=6, bl=7, tepi=.5); K.datar(banyak(*[G(3, (540 + i * 18, 1004), (540 + i * 11, 1066)) for i in (-2, -1, 0, 1, 2)]), kertas('#a49e90'), alpha=.6); o[n + '_janggut'] = K.jadi((540, 1015))
        K = Sprite(); K.lapis(P(('M', NX - 122, NY + 26), ('C', NX - 100, NY - 6, NX - 50, NY - 2, NX - 40, NY + 22), ('C', NX - 34, NY + 150, NX - 44, NY + 300, NX - 40, NY + 420), ('L', NX - 118, NY + 424), ('C', NX - 110, NY + 300, NX - 126, NY + 150, NX - 122, NY + 26), ('Z',)), pola(banyak(lurik(40, .3, 0), lambda c: [(c.set_line_width(14), c.move_to(-9, y), c.line_to(W + 9, y), c.stroke()) for y in range(0, H, 44)]), g1, g2), by=9, bl=10, tepi=.45); o[n + '_sarung'] = K.jadi((NX, NY))
    return o
@sprite('jh_duduk')
def _duduk_h(): return dict(jh_duduk=_abu(bantal._bp_duduk13()['kn_bp_duduk'], .96))
def _hias(im, cam, n, neck, dagu, s, t, kp):
    r = kp.get('rot', 0) + .011 * halus(t, 1.2, 4); c = di(cam, (540, 1015), dagu, s); tempel(im, S[n + '_janggut'], rot=r, cam=c); tempel(im, S[n + '_peci'], rot=r, cam=c)
def penjaga(im, cam, n, xy, s, t, kepala=None, senyum=False, **k):
    """Kakek penjaga pasar ('jp' hidup, 'jh' hantu)"""
    kp = dict(kepala or {}); kp.setdefault('mulut', f'{n}_ms' if senyum else f'{n}_murung'); tg = k.pop('tanpa', ())
    if k.get('kaki') == 'duduk': tempel(im, S['kn_bp_duduk' if n == 'jp' else 'jh_duduk'], dx=xy[0] - NX, dy=xy[1] + 446 * s - NY - UK['bp']['hip'], sx=s, cam=cam); k['kaki'] = None      # pangkuan lebar, sama dengan Om Toni
    h = tokohL(im, cam, n, xy, s, t, kepala='kosong', tanpa=tuple(q for q in ('kiri', 'kanan')), **k); tempel(im, S[n + '_sarung'], dx=xy[0] - NX, dy=xy[1] - NY, sx=s, cam=cam)
    [orang_lengan(im, cam, n, xy, s, t, q, k.get(q, (-120 if q == 'kiri' else 120, 420)), **({'t' + q: k['t' + q]} if 't' + q in k else {})) for q in ('kiri', 'kanan') if q not in tg]; pria(im, cam, n, h['kepala'], s, t, badan=False, **kp); _hias(im, cam, n, xy, h['kepala'], s, t, kp); return h
def berdiri(n, s): return KAKI - (676 if n == 'r' else 944) * s
def duduk_y(s): return KJ - 446 * s
def tokoh18(im, cam, n, xy, s, t, dudukkan=False, **k):
    if n in ('jp', 'jh'): return penjaga(im, cam, n, xy, s, t, **({**k, 'kaki': 'duduk'} if dudukkan else k))
    if dudukkan: tempel(im, S['kn_bp_duduk'], dx=xy[0] - NX, dy=xy[1] + 446 * s - NY - UK['bp']['hip'], sx=s, cam=cam); k['kaki'] = None
    return orang(im, cam, n, xy, s, t, **k)
BX = dict(jp=(320, .66), jh=(320, .66), om=(320, .66), r=(210, .46))      # letak & besar kardus dari pangkal leher (satuan tokoh)
def peluk(im, cam, n, xy, s, t, ikat=False, dudukkan=False, tarik=0.0, dkardus=(0, 0), **k):
    """memeluk kardus: badan, kardus, lalu dua tangan di mukanya; ikat = rafia melilit kedua tangan. tarik = sentakan tangan (satuan tokoh)"""
    by, bs = BX[n]; h = tokoh18(im, cam, n, xy, s, t, dudukkan, tanpa=('kiri', 'kanan'), **k); c = (xy[0] + dkardus[0] * s, xy[1] + (by + dkardus[1]) * s); tempel(im, S['kd'], dx=c[0] - 540, dy=c[1] - 960, sx=bs * s, cam=cam); f = bs / .66
    for q, sg in (('kiri', -1), ('kanan', 1)): orang_lengan(im, cam, n, xy, s, t, q, (sg * 58 * f + dkardus[0] + sg * tarik, by - 26 * f + dkardus[1] - tarik * .5))
    if ikat: tempel(im, S['rf_lilit'], dx=c[0] - 540, dy=c[1] + 14 * f * s - 960, sx=.70 * bs * s / .66 * (1 + tarik / 160), sy=.70 * bs * s / .66, cam=cam)
    return c
def kardus(im, cam, xy, s=.6, rot=0.0, alpha=1.0): tempel(im, S['kd'], dx=xy[0] - 540, dy=xy[1] - 155 * s - 960, sx=s, rot=rot, cam=cam, alpha=alpha)      # xy = tengah alasnya
# ---------------------------------------------------------------- set
JD18, PT18 = (110, 480, 300, 380), (650, 400, 340, 1010)
def _papan(K, y0, y1, c, x0=-20, x1=1100, n=9, seed=3):
    r = np.random.default_rng(seed); w = (x1 - x0) / n
    for i in range(n): K.lapis(kotak(x0 + i * w, y0, w - 3, y1 - y0), kertas(c[i % len(c)], .08, .14), by=5, bl=7, ba=.5, tepi=.2, dalam=.12)
def _lantai18(K, y0, c, g, n=6): K.lapis(kotak(-20, y0, 1120, 1960 - y0), kertas(c, .08, .10), by=-5, bl=10, tepi=.2); K.datar(banyak(*[G(4, (-20, y0 + (560 * (i / n) ** 1.5)), (1100, y0 + 3 + (560 * (i / n) ** 1.5))) for i in range(1, n + 1)]), kertas(g), alpha=.7)
@sprite('tp_latar', 'kl_latar18', 'kl_air', 'km_bawah', 'ps_los', 'ps_bangku', 'ps_lampu')
def _set18():
    o = {}; K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#2f3f42', .07), ba=0, tepi=0, dalam=0); _papan(K, -20, 1420, ('#55776f', '#4d6e67', '#5b7e75')); K.lapis(kotak(-20, 236, 1120, 52), kertas('#7a5a3a', .08, .14), by=12, bl=14, tepi=.4)
    x, y, w, h = PT18; K.lapis(kotak(x - 34, y - 34, w + 68, h + 38), kertas('#6b4a2f', .08, .15), by=14, bl=16, tepi=.45); K.lapis(kotak(x, y, w, h), kertas('#c39a57', .05), ba=0, tepi=0, dalam=.22); K.lapis(poli((x, y + 900), (x + w, y + 900), (x + w, y + h), (x, y + h)), kertas('#7a5a3c', .07, .1), by=-3, bl=5)
    K.lapis(P(('M', x, y), ('L', x + w * .62, y), ('C', x + w * .50, y + 300, x + w * .24, y + 520, x + w * .20, y + 760), ('L', x, y + 770), ('Z',)), pola(kawung(70), '#8c3a34', '#d0a45e'), by=9, bl=11, tepi=.4, dalam=.2)
    x, y, w, h = JD18; K.lapis(kotak(x - 30, y - 30, w + 60, h + 60), kertas('#6b4a2f', .08, .15), by=14, bl=16, tepi=.45); K.datar(kotak(x, y, w, h), kertas('#1a2227')); K.lapis(banyak(*[kotak(x + 14 + i * 46, y, 16, h) for i in range(7)]), kertas('#8a6845', .08, .1), by=6, bl=7, tepi=.4)
    K.lapis(kotak(-20, 1392, 1120, 30), kertas('#5b3f2a', .08, .12), by=6, bl=7); _lantai18(K, 1416, '#84603f', '#4b3422'); o['tp_latar'] = opak(K)
    K = Sprite(); K.lapis(kotak(-20, -20, 1120, 700), kertas('#1f2c3b', .06), ba=0, tepi=0, dalam=.1); K.lapis(E(780, 250, 62, 62), kertas('#e3dabb', .05), by=0, ba=0, tepi=.2, dalam=.1); K.datar(banyak(*[E(a, b, 3.5, 3.5) for a, b in ((90, 130), (210, 330), (330, 90), (470, 260), (600, 140), (960, 120), (1010, 380), (150, 480))]), kertas('#dfe0d0'), kasar=.2)
    K.lapis(P(('M', -40, 700), ('L', -40, 560), ('C', 60, 500, 120, 560, 200, 540), ('C', 300, 470, 360, 560, 460, 552), ('C', 560, 520, 640, 570, 760, 548), ('C', 860, 500, 960, 560, 1120, 520), ('L', 1120, 700), ('Z',)), kertas('#141f27', .07), by=5, bl=9)
    for a, b in ((150, 610), (620, 618), (880, 606)): K.lapis(banyak(kotak(a - 70, b - 30, 140, 74), poli((a - 92, b - 28), (a, b - 92), (a + 92, b - 28))), kertas('#2a2622', .07, .1), by=6, bl=7); K.datar(kotak(a - 18, b - 6, 32, 30), kertas('#d9a552'))
    K.lapis(kotak(-20, 660, 1120, 1320), kertas('#22394a', .06, .04), by=-4, bl=8, tepi=.3, dalam=.15); K.datar(banyak(*[E(780 + (i % 3 - 1) * 22, 700 + i * 46, max(18, 66 - i * 3), 7) for i in range(18)]), kertas('#cfc7a4'), kasar=2, alpha=.45); o['kl_latar18'] = opak(K)
    K = Sprite(); K.datar(banyak(*[G(5, (-60 + (i * 271) % 1150, 740 + i * 34), (30 + (i * 271) % 1150, 734 + i * 34), (130 + (i * 271) % 1150, 742 + i * 34)) for i in range(34)]), kertas('#5d7f90'), kasar=.8, alpha=.7); o['kl_air'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(kotak(-20, 1360, 1120, 34), kertas('#3a2c38', .08, .12), by=7, bl=8); _lantai18(K, 1388, '#6a4d3c', '#3a281e'); K.lapis(poli((250, 1450), (990, 1450), (1080, 1720), (150, 1720)), pola(lurik(26, .4), '#b39a66', '#8a7347'), by=6, bl=8, tepi=.4); K.lapis(banyak(G(9, (250, 1450), (990, 1450)), G(9, (150, 1720), (1080, 1720))), kertas('#8c3a34'), by=2, bl=3)
    K.lapis(kotak(-60, 900, 60 + 96, 560, 8), kertas('#5b3f2a', .08, .15), by=12, bl=13, tepi=.45); K.lapis(kotak(-60, 1160, 330, 300, 10), pola(kawung(80), '#41586b', '#7d95a3'), by=16, bl=18, tepi=.4); K.lapis(P(('M', -40, 1170), ('C', -30, 1070, 200, 1070, 214, 1130), ('C', 224, 1180, 60, 1190, -40, 1176), ('Z',)), kertas('#d8cdb4', .05), by=9, bl=11, tepi=.5); o['km_bawah'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#4b463b', .07), ba=0, tepi=0, dalam=0); K.lapis(kotak(-20, -20, 1120, 1450), kertas('#7f745c', .07, .05), ba=0, tepi=0, dalam=.1)
    for x, c, d in ((-150, '#6a8076', '#5d7269'), (390, '#8c6a4a', '#7c5c3f'), (930, '#6a8076', '#5d7269')):
        K.lapis(kotak(x - 10, 420, 520, 990), kertas('#4a3524', .08, .14), by=10, bl=12)
        for i in range(6): K.lapis(kotak(x + 8 + i * 81, 440, 77, 700), kertas((c, d)[i % 2], .09, .14), by=6, bl=7, tepi=.35, dalam=.15)
        K.lapis(kotak(x - 10, 760, 520, 34), kertas('#4a3524', .08, .12), by=7, bl=8); K.lapis(kotak(x - 14, 1140, 528, 40), kertas('#5b412c', .08, .14), by=9, bl=10); K.lapis(kotak(x + 8, 1180, 484, 230), kertas('#5d4c38', .09, .12), by=-3, bl=6, tepi=.2)
        K.lapis(banyak(kotak(x + 232, 742, 40, 66, 6)), kertas('#8f9491', .06, .08), by=5, bl=6, tepi=.6)
    for j in range(3):                                           # terpal bergaris
        x = -150 + j * 540; K.lapis(P(('M', x - 26, 250), ('L', x + 530, 250), ('L', x + 556, 430), *[('L', x + 556 - i * 48.6, 430 + (34 if i % 2 else 0)) for i in range(13)], ('Z',)), pola(lambda c: [(c.rectangle(a, 0, 44, H), c.fill()) for a in range(-20, W + 60, 88)], ('#3f6272', '#8c4038', '#3f6272')[j], '#d3c7a6'), by=15, bl=17, tepi=.45, dalam=.25)
    _lantai18(K, 1408, '#7b7260', '#4e483c'); K.datar(banyak(*[G(4, (a, 1408), (540 + (a - 540) * 2, 1960)) for a in range(-160, 1300, 170)]), kertas('#4e483c'), alpha=.5)
    for a, b, q, c in ((110, 1420, 1.0, '#b59a68'), (-10, 1440, 1.1, '#a48a5a')): K.lapis(P(('M', a - 70 * q, b), ('C', a - 96 * q, b - 90, a - 80 * q, b - 170, a - 40 * q, b - 190), ('L', a - 14 * q, b - 226), ('L', a + 18 * q, b - 224), ('L', a + 42 * q, b - 190), ('C', a + 84 * q, b - 160, a + 92 * q, b - 80, a + 70 * q, b), ('Z',)), kertas(c, .11, .05), by=14, bl=16, tepi=.4); K.datar(G(8, (a - 34 * q, b - 196), (a + 36 * q, b - 194)), kertas(RF), kasar=.6)
    o['ps_los'] = opak(K)
    K = Sprite(); K.lapis(banyak(kotak(560, KJ + 30, 34, 316), kotak(946, KJ + 30, 34, 316)), kertas('#4c3422', .08, .1), by=9, bl=10, tepi=.35); K.lapis(kotak(574, KJ + 170, 390, 24), kertas('#5b3f2a', .08, .12), by=6, bl=7); K.lapis(poli((520, KJ - 8), (1012, KJ - 12), (1030, KJ + 36), (506, KJ + 40)), kertas('#8a6541', .08, .15), by=12, bl=14, tepi=.5); o['ps_bangku'] = K.jadi((540, 960))
    K = Sprite(); K.datar(G(4, (540, 0), (540, 270)), kertas('#1f1a16')); K.lapis(poli((500, 306), (580, 306), (562, 266), (518, 266)), kertas('#4d5a52', .07), by=6, bl=7); K.lapis(E(540, 322, 22, 26), kertas('#f1d58c', .04), by=3, bl=6, tepi=.4); o['ps_lampu'] = K.jadi((540, 0)); return o
def pasar18(cam, t, lampu_=True):
    im = kosong('ps_los', cam); lampu_ and tempel(im, S['ps_lampu'], rot=.03 * math.sin(t * 1.4), cam=cam); tempel(im, S['ps_bangku'], cam=cam); return im
def kamar18(cam, t): im = kosong('kr_dinding', cam); tempel(im, S['km_bawah'], cam=cam); return im
def kali(cam, t):
    im = kosong('kl_latar18', cam); tempel(im, S['kl_air'], dx=22 * math.sin(t * .9), cam=cam, alpha=.8); return im
S['kd'], S['ps_los']
@sprite('genang18', 'basah')
def _air18():
    K = Sprite(); K.datar(banyak(G(7, (380, 960), (460, 944, 620, 944, 700, 960)), G(6, (420, 972), (500, 984, 590, 984, 660, 972))), kertas('#a9c0c8'), kasar=.8, alpha=.9); o = dict(genang18=K.jadi((540, 960))); K = Sprite(); K.lapis(banyak(E(540, 960, 250, 34), E(380, 984, 90, 18), E(730, 978, 80, 16)), kertas('#33414a', .05), by=-2, bl=4, tepi=.5, dalam=0, kasar=1.8); o['basah'] = K.jadi((540, 960)); return o
