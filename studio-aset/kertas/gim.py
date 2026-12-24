"""CERITA 8 'Sebentar' (Semarang 1995): ruang TV, gim lama, dan dua punggung dengan SUSUNAN YANG SAMA PERSIS: Mas Danu ("Sebentar, Buyut. Dikit lagi menang.") lalu Buyut ("Sebentar, Nak. Dikit lagi menang.").
Pemain baru: Mas Danu (dn, sepupu Rara, rambut jabrik 90-an). Buyut hidup (kilas balik) memakai wajah Buyut tanpa retakan, warna kulit manusia."""
from gelas import *
from tokoh import *
from benda_duka import *
import gelas as _gl
# ---------------------------------------------------------------- TV tabung di atas lemari rendah: dunia (540, 1000) = dasar TV; kaca 282-712 x 606-960
KACA = (282, 606, 712, 960)
@sprite('lemari_tv', 'tv', 'kaca_kilap')
def _tv():
    o = {}; K = Sprite(); K.lapis(kotak(120, 1004, 840, 330, 12), kertas('#573925', .08, .16), by=16, bl=22)
    for x in (146, 552): K.lapis(kotak(x, 1050, 382, 258, 6), kertas('#6b4730', .08, .16), by=5, bl=7); K.datar(kotak(x + 26, 1076, 330, 206, 4), kertas('#54361f', .08, .14), alpha=.7)
    K.lapis(banyak(E(508, 1180, 12, 12), E(572, 1180, 12, 12)), kertas('#c4a05a', .06, .1), by=4, bl=5)
    K.lapis(P(('M', 96, 988), ('L', 984, 988), ('L', 984, 1030), *[('L', 984 - i * 74, 1030 + (42 if i % 2 else 0)) for i in range(1, 12)], ('L', 96, 1030), ('Z',)), pola(parang(52), '#7c2f33', '#c79a63'), by=9, bl=10); o['lemari_tv'] = K.jadi((540, 1004))
    K = Sprite()
    for a in (((520, 566), (430, 380)), ((560, 566), (676, 366))): K.lapis(G(7, *a), kertas('#a9a59a', .05, .1), by=6, bl=6, ba=.5); K.lapis(E(*a[1], 10, 10), kertas('#c9c5ba'), by=3, bl=3)
    K.lapis(E(540, 572, 74, 20), kertas('#26221f'), by=5, bl=6); K.lapis(kotak(232, 562, 616, 440, 36), kertas('#4a4038', .07, .13), by=16, bl=22); K.lapis(kotak(258, 584, 480, 398, 34), kertas('#1b1817', .05), by=3, bl=5, ba=.5, tepi=.2)
    K.lapis(kotak(758, 590, 70, 386, 12), kertas('#322b26', .06, .1), by=3, bl=4, ba=.5)
    for y in (636, 716): K.lapis(E(793, y, 25, 25), kertas('#8b8378', .06, .08), by=6, bl=6); K.datar(G(5, (793, y - 18), (793, y - 4)), kertas('#2a2522'))
    K.datar(banyak(*[G(5, (770, y), (816, y)) for y in range(790, 950, 20)]), kertas('#1a1614'), alpha=.8); o['tv'] = K.jadi((540, 1000))
    K = Sprite(); K.datar(poli((330, 612), (430, 612), (330, 800), (292, 800), (292, 650)), kertas('#dfe8ea', .03), alpha=.10); K.datar(G(5, (296, 650), (296, 626), (312, 614), (340, 614)), kertas('#e8eef0'), alpha=.25); o['kaca_kilap'] = K.jadi((540, 1000)); return o
_GX, _GY = 108, 88
def _gim(t, hantu=False):
    """gambar gim karangan sendiri (kotak-kotak besar): Danu = kotak kecil melompati peti; dimainkan Buyut = pelan, pucat, yang dilompati GELAS AIR"""
    v = 34 if not hantu else 13; a = np.zeros((_GY, _GX, 3), np.uint8); a[:] = (74, 40, 28) if not hantu else (52, 48, 44); a[70:] = (52, 96, 62) if not hantu else (70, 72, 68); a[70:72] = (92, 158, 104) if not hantu else (112, 114, 108)
    for i in range(5): x = int((i * 37 - t * v * .3) % (_GX + 20)) - 10; y = 14 + (i * 13) % 24; a[y:y + 3, max(0, x):max(0, x + 9)] = (116, 72, 56) if not hantu else (82, 78, 74)
    jarak = 46.0; f = (t * v / jarak) % 1.0; hx = 26; dk = f * jarak   # peti di x = hx + ... ; lompat saat peti lewat
    for i in range(-1, 3):
        x = int(hx + 24 + i * jarak - dk); c = (62, 122, 206) if not hantu else (176, 178, 170)
        if not hantu: a[58:70, max(0, x):max(0, x + 11)] = c; a[60:68, max(0, x + 2):max(0, x + 9)] = (44, 88, 160)
        else: a[54:70, max(0, x):max(0, x + 2)] = c; a[54:70, max(0, x + 9):max(0, x + 11)] = c; a[68:70, max(0, x):max(0, x + 11)] = c; a[60:68, max(0, x + 2):max(0, x + 9)] = (150, 138, 104)
        y = 40 - (4 if i % 2 else 0); x2 = x + 27; a[y:y + 5, max(0, x2):max(0, x2 + 5)] = (70, 200, 236) if not hantu else (120, 122, 118)
    u = (dk - 10) / 26; lp = math.sin(max(0, min(1, u)) * math.pi) * 25; y = int(60 - lp); a[y:y + 10, hx:hx + 9] = (92, 214, 240) if not hantu else (205, 207, 200); a[y + 3:y + 5, hx + 5:hx + 7] = (30, 26, 24)
    for i in range(4): x = 8 + i * 7; a[5:10, x:x + 4] = (86, 96, 232) if (i < 3 and not hantu) else (110, 110, 106) if i < 1 else (60, 56, 52)
    q = int(t * 7) if not hantu else 0
    for i in range(5): x = 66 + i * 7; h = 2 + ((q >> i) + i) % 4; a[10 - h:10, x:x + 4] = (210, 222, 226) if not hantu else (140, 142, 138)
    return a
def ruang_tv(im, cam, t=0, hantu=False, nyala=1.0, kedip_=0.0, mati=False):
    """lemari + TV + layar gim. hasil: (x, y, r) cahaya layar untuk cahaya()"""
    tempel(im, S['lemari_tv'], cam=cam); tempel(im, S['tv'], cam=cam); (x0, y0), (x1, y1) = layar(cam, *KACA[:2]), layar(cam, *KACA[2:]); w, h = max(2, int(round(x1 - x0))), max(2, int(round(y1 - y0))); g = cv2.resize(_gim(t, hantu) if not mati else np.full((_GY, _GX, 3), (30, 27, 25), np.uint8), (w, h), interpolation=cv2.INTER_NEAREST).astype(np.float32)
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32); u, v = xs / w * 2 - 1, ys / h * 2 - 1; g = cv2.remap(g, (xs + u * v * v * w * .012).astype(np.float32), (ys + v * u * u * h * .012).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    g *= ((.90 + .10 * np.cos(ys / h * _GY * 2 * math.pi)) * (1.10 - .30 * (u * u + v * v) * .7) * (nyala * (1 + .05 * halus(t, 13)) * (1 - kedip_)))[..., None]; m = np.zeros((h, w), np.uint8); r = int(26 * cam[0]); cv2.rectangle(m, (r, 0), (w - 1 - r, h - 1), 255, -1); cv2.rectangle(m, (0, r), (w - 1, h - 1 - r), 255, -1); [cv2.circle(m, q, r, 255, -1, cv2.LINE_AA) for q in ((r, r), (w - 1 - r, r), (r, h - 1 - r), (w - 1 - r, h - 1 - r))]
    X0, Y0 = int(round(x0)), int(round(y0)); a0, b0, a1, b1 = max(0, X0), max(0, Y0), min(W, X0 + w), min(H, Y0 + h)
    if a1 > a0 and b1 > b0: mm = (m[b0 - Y0:b1 - Y0, a0 - X0:a1 - X0].astype(np.float32) / 255)[..., None]; d = im[b0:b1, a0:a1]; d[:] = np.clip(d * (1 - mm) + g[b0 - Y0:b1 - Y0, a0 - X0:a1 - X0] * mm, 0, 255).astype(np.uint8)
    tempel(im, S['kaca_kilap'], cam=cam); return (*layar(cam, 497, 783), 520 * cam[0])
# ---------------------------------------------------------------- punggung (poros pangkal leher (540, 1120)); kepala poros (540, 1100)
DNK, DNG = '#b2835f', '#89603f'
def _jabrik(K, w='#1f1a1c', dep=False):
    """rambut jabrik 90-an: runcing-runcing kertas"""
    r = np.random.default_rng(6); q = []
    for i in range(23):
        a = math.pi * (1.06 + .88 * i / 22) if dep else math.pi * (.90 + 1.20 * i / 22); d = (1.0 if i % 2 else 1.20) + r.uniform(-.03, .05); q.append((540 + 182 * d * math.cos(a), 742 + 214 * d * math.sin(a)))
    return q
@sprite('dp_badan', 'dp_kepala', 'dp_lki', 'dp_lka')
def _punggung_danu():
    o = {}; kaos = pola(kawung(60), '#2d5650', '#4e8276'); K = Sprite()
    K.lapis(P(('M', 540, 1086), ('C', 440, 1092, 356, 1124, 300, 1184), ('C', 262, 1240, 250, 1400, 246, 1990), ('L', 834, 1990), ('C', 830, 1400, 818, 1240, 780, 1184), ('C', 724, 1124, 640, 1092, 540, 1086), ('Z',)), kaos, by=16, bl=20)
    K.lapis(poli((470, 1010), (610, 1010), (622, 1104), (540, 1128), (458, 1104)), kertas(DNG), by=5, bl=7); K.lapis(P(('M', 440, 1092), ('C', 480, 1136, 600, 1136, 640, 1092), ('L', 654, 1116), ('C', 606, 1166, 474, 1166, 426, 1116), ('Z',)), kertas('#1f3d39', .06), by=4, bl=5)
    for a in ((372, 1210, 404, 1330, 384, 1470), (706, 1210, 676, 1330, 694, 1470), (536, 1190, 548, 1400, 532, 1620)): K.datar(G(4, a[:2], (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#16302c'), alpha=.45)
    o['dp_badan'] = K.jadi((540, 1700)); K = Sprite()
    for s in (-1, 1): K.lapis(E(540 + s * 176, 846, 30, 50, s * .14), kertas(DNG), by=7, bl=8); K.datar(E(540 + s * 180, 848, 13, 26, s * .14), kertas('#6f4a32'), alpha=.6)
    K.lapis(P(('M', 376, 800), ('C', 372, 640, 450, 566, 540, 566), ('C', 630, 566, 708, 640, 704, 800), ('C', 704, 940, 650, 1036, 604, 1062), ('L', 476, 1062), ('C', 430, 1036, 376, 940, 376, 800), ('Z',)), kertas(DNK, .06, .03), by=12, bl=14)
    q = _jabrik(K); K.lapis(P(('M', *q[0]), *[('L', *x) for x in q[1:]], ('C', 712, 900, 676, 980, 640, 1016), *[('L', 640 - i * 20, 1016 + (30 if i % 2 else -4)) for i in range(1, 11)], ('C', 404, 980, 368, 900, *q[0]), ('Z',)), kertas('#1f1a1c', .11, .16), by=11, bl=13)
    for a in ((540, 600, 520, 720, 536, 900), (450, 640, 420, 760, 436, 920), (632, 640, 662, 760, 642, 920), (496, 620, 470, 740, 482, 900), (588, 620, 612, 740, 598, 900)): K.datar(G(4, a[:2], (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#453b40'), alpha=.8)
    o['dp_kepala'] = K.jadi((540, 1080))
    for k, s in (('dp_lki', -1), ('dp_lka', 1)):               # lengan: bahu keluar, siku menekuk ke depan (tangan memegang stik di depan perutnya)
        x_ = lambda v: 540 + s * v; K = Sprite(); K.lapis(P(('M', x_(282), 1500), ('C', x_(330), 1560, x_(330), 1640, x_(270), 1680), ('L', x_(150), 1706), ('L', x_(150), 1640), ('L', x_(228), 1600), ('Z',)), kertas(DNK, .06, .03), by=9, bl=11)
        K.lapis(P(('M', x_(236), 1180), ('C', x_(300), 1196, x_(340), 1300, x_(352), 1420), ('C', x_(362), 1500, x_(350), 1560, x_(318), 1590), ('L', x_(232), 1548), ('C', x_(240), 1470, x_(228), 1380, x_(214), 1300), ('Z',)), kaos, by=12, bl=14); K.lapis(poli((x_(226), 1538), (x_(322), 1582), (x_(314), 1606), (x_(220), 1562)), kertas('#1f3d39', .06), by=3, bl=4); o[k] = K.jadi((x_(270), 1210))
    return o
@sprite('bp2_badan', 'bp2_rambut', 'bp2_lki', 'bp2_lka')
def _punggung_buyut():
    o = {}; ky = pola(lurik(34, .32, 0), '#8a857a', '#5f594f'); K = Sprite()
    K.lapis(P(('M', 540, 1100), ('C', 452, 1106, 380, 1140, 334, 1204), ('C', 296, 1270, 286, 1420, 280, 1990), ('L', 800, 1990), ('C', 794, 1420, 784, 1270, 746, 1204), ('C', 700, 1140, 628, 1106, 540, 1100), ('Z',)), ky, by=16, bl=20); K.lapis(poli((478, 1020), (602, 1020), (612, 1118), (540, 1140), (468, 1118)), kertas('#6d675c'), by=5, bl=7)
    for a in ((400, 1240, 428, 1350, 410, 1480), (680, 1240, 652, 1350, 668, 1480)): K.datar(G(4, a[:2], (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#34302a'), alpha=.5)
    o['bp2_badan'] = K.jadi((540, 1700)); K = Sprite()            # rambut putih terurai menutupi seluruh kepala, ujungnya lancip-lancip
    K.lapis(P(('M', 540, 540), ('C', 388, 536, 330, 650, 332, 820), ('C', 336, 960, 296, 1080, 306, 1250), ('L', 338, 1204), ('L', 360, 1296), ('L', 398, 1208), ('L', 436, 1322), ('L', 478, 1214), ('L', 516, 1336), ('L', 556, 1216), ('L', 598, 1326), ('L', 640, 1210), ('L', 682, 1300), ('L', 716, 1206), ('L', 750, 1262), ('C', 778, 1090, 744, 960, 748, 820), ('C', 750, 650, 692, 536, 540, 540), ('Z',)), kertas('#a19d93', .11, .17), by=13, bl=15)
    for i, x in enumerate(range(372, 720, 29)): K.datar(G(3.6, (540 + (x - 540) * .30, 556 + abs(x - 540) * .10), (540 + (x - 540) * .95, 700, 540 + (x - 540) * 1.02, 900, x + (x - 540) * .10, 1180 + (i % 3) * 22)), kertas('#6a665d' if i % 2 else '#d5d2c9'), alpha=.75)
    o['bp2_rambut'] = K.jadi((540, 1080))
    for k, s in (('bp2_lki', -1), ('bp2_lka', 1)):
        x_ = lambda v: 540 + s * v; K = Sprite(); K.lapis(P(('M', x_(262), 1540), ('C', x_(296), 1590, x_(296), 1650, x_(250), 1684), ('L', x_(150), 1700), ('L', x_(150), 1650), ('L', x_(216), 1612), ('Z',)), kertas('#8f897e', .07, .04), by=9, bl=11)
        K.lapis(P(('M', x_(200), 1200), ('C', x_(262), 1216, x_(296), 1310, x_(308), 1430), ('C', x_(318), 1520, x_(306), 1590, x_(280), 1622), ('L', x_(204), 1584), ('C', x_(212), 1500, x_(200), 1400, x_(186), 1310), ('Z',)), ky, by=12, bl=14); o[k] = K.jadi((x_(232), 1230))
    return o
@sprite('by_muka')
def _muka_buyut():
    c0 = (1, 540, 960, 540, 960); r = gabung([(S['by_kepala'], dict(cam=c0)), (S['by_pki'], dict(cam=c0, dy=4)), (S['by_pka'], dict(cam=c0, dy=4)), (S['by_kki'], dict(cam=c0, sy=.30)), (S['by_kka'], dict(cam=c0, sy=.30)), (S['by_m0'], dict(cam=c0))], (540, 1015)); return dict(by_muka=r)
def punggung(im, cam, siapa, t=0, xy=(540, 1120), s=1.0, putar=0.0, main=1.0, tunduk=0.0):
    """orang dari belakang sedang main gim. siapa 'danu' / 'buyut'; putar 0..1 = kepala berputar ke arah penonton (hanya Buyut)"""
    a, b = ('dp', 'dp_kepala') if siapa == 'danu' else ('bp2', 'bp2_rambut'); c = di(cam, (540, 1120), xy, s); jk = main * (halus(t, 9.5, 2) * .5 + .5 * math.sin(t * 6.3)); g = main * .010 * jk; k = dict(cam=c, p=(540, 1700)); nf = 1 + .005 * math.sin(t * 1.9); tempel(im, S[a + '_badan'], rot=g * .5, sy=nf, sx=1, **k)
    for q, sg, f in (('_lki', -1, 0), ('_lka', 1, 1.7)): tempel(im, S[a + q], rot=g * .5 + sg * .018 * main * math.sin(t * 8.1 + f), dy=-5 * main * max(0, math.sin(t * 8.1 + f)), cam=c)
    r = g + (.03 if siapa == 'danu' else .012) * halus(t, 1.3, 5) * main; d = dict(cam=c, rot=r, dy=14 * tunduk)
    if siapa == 'danu' or putar <= 0: tempel(im, S[b], **d); return
    w = math.cos(math.pi * min(1, putar))                       # 1 = belakang, -1 = depan: kepala kertas berputar pada batangnya
    if w > 0: tempel(im, S[b], sx=max(.05, w), sy=1, **d)
    else: z = di(c, (540, 1015), (540, 1062), .98); tempel(im, S['by_belakang'], sx=1, cam=z, rot=r); tempel(im, S['by_muka'], sx=max(.05, -w), sy=1, cam=z, rot=r)
# ---------------------------------------------------------------- Mas Danu dari depan (poros dagu 540,1015): dipakai lewat pria(im, cam, 'dn', ...)
import tangan as TG
from pemeran import _pria
from benda import _foto
@sprite(*['dn_' + q for q in ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1')])
def _danu(): return _pria('dn', '#b98b69', '#8d654b', pola(kawung(60), '#2d5650', '#4e8276'), kertas('#1f3d39'), 'jabrik', '')
TG.daftar('td', '#b98b69', '#704d37', '#dcb596', .98, 1.0); TG.daftar('tb', '#a49e92', '#4d473e', '#cfc9bb', 1.06, .90, keriput=1.0, lengan=.84); TG.daftar('tbh', '#a88067', '#6a4838', '#d6b59c', 1.04, .90, keriput=1.0, lengan=.84)
@sprite('dn_retak', 'dn_murung')
def _retak_danu():                                              # bibirnya pecah-pecah ke bawah (bukan ke pipi atas: jadi terbaca senyum), dan mulut diam yang cemas
    K = Sprite(); K.datar(_gl._retak((4.6, (508, 968), (500, 990), (508, 1010)), (4.6, (572, 968), (582, 992), (574, 1012)), (4, (540, 970), (536, 990), (544, 1008)), (3.6, (500, 990), (474, 998), (454, 990)), (3.6, (582, 992), (608, 1000), (628, 990)), (3.2, (474, 998), (466, 1016)), (3.2, (608, 1000), (616, 1016)), (3, (522, 944), (524, 962)), (3, (556, 944), (554, 962)), (3.4, (446, 900), (430, 930), (440, 956)), (3.4, (636, 900), (652, 930), (642, 956))), kertas(RETAK), kasar=1.1, alpha=.9); o = dict(dn_retak=K.jadi((540, 1015)))
    K = Sprite(); K.datar(G(7, (500, 966), (520, 950, 560, 950, 582, 966)), kertas('#4d2a26')); o['dn_murung'] = K.jadi((540, 956)); return o
def danu(im, cam, xy, s=1.0, t=0, retak=0.0, rot=0.0, **k): pria(im, cam, 'dn', xy, s, t, rot=rot, **{'mulut': 'dn_murung', **k}); retak > .02 and tempel(im, S['dn_retak'], rot=rot + .011 * halus(t, 1.2, 4), cam=di(cam, (540, 1015), xy, s), alpha=min(1, retak))
@sprite('foto_buyut')
def _foto_buyut(): return dict(foto_buyut=_foto([('bh_belakang', (540, 1015)), ('bh_badan', (540, 1015)), ('bh_kepala', (540, 1015)), ('bh_pki', (540, 1015)), ('bh_pka', (540, 1015)), ('bh_ms', (540, 1015))], skala=.40, dagu=(540, 1050)))
@sprite('weker', 'jr_pendek', 'jr_panjang')
def _weker():
    """jam weker dua bel; poros tengah muka jam (540, 960), jari-jari 120"""
    o = {}; K = Sprite(); K.lapis(banyak(poli((462, 1052), (486, 1064), (452, 1116), (434, 1106)), poli((618, 1052), (594, 1064), (628, 1116), (646, 1106))), kertas('#3a2f28', .07, .1), by=6, bl=7)
    for s in (-1, 1): K.lapis(E(540 + s * 72, 842, 50, 34, s * .55), kertas('#9a7a3c', .08, .12), by=7, bl=8)
    K.lapis(poli((532, 806), (548, 806), (550, 852), (530, 852)), kertas('#6b5226'), by=4, bl=5); K.lapis(E(540, 960, 128, 128), kertas('#7a2e2a', .07, .1), by=12, bl=14); K.lapis(E(540, 960, 103, 103), kertas('#e6dcc3', .05), by=4, bl=6, ba=.5)
    for i in range(12): a = i * math.pi / 6; K.datar(G(8 if i % 3 == 0 else 4, (540 + 90 * math.sin(a), 960 - 90 * math.cos(a)), (540 + (74 if i % 3 == 0 else 81) * math.sin(a), 960 - (74 if i % 3 == 0 else 81) * math.cos(a))), kertas('#2b211a'))
    o['weker'] = K.jadi((540, 960)); K = Sprite(); K.lapis(poli((532, 966), (548, 966), (545, 902), (535, 902)), kertas('#231b16'), by=3, bl=3, ba=.5); o['jr_pendek'] = K.jadi((540, 960)); K = Sprite(); K.lapis(poli((534, 968), (546, 968), (543, 880), (537, 880)), kertas('#231b16'), by=3, bl=3, ba=.5); o['jr_panjang'] = K.jadi((540, 960)); return o
def weker(im, cam, xy, s=1.0, jam=2.0, t=0):
    c = di(cam, (540, 960), xy, s); g = .012 * math.sin(t * math.tau) ; tempel(im, S['weker'], cam=c, rot=g * .3); tempel(im, S['jr_pendek'], rot=(jam % 12) * math.pi / 6, cam=c); tempel(im, S['jr_panjang'], rot=(jam % 1) * math.tau + g, cam=c)
def garam(im, cam, x, y0, y1, t, mulai=0.0, lama=1.2, n=95, lebar=26):
    """butir garam jatuh dari (x, y0) ke permukaan air y1"""
    r = np.random.default_rng(12); z = cam[0]
    for i in range(n):
        u = t - mulai - r.uniform(0, lama); dx = r.normal(0, 1); 
        if u < 0: continue
        y = y0 + 260 * u + 900 * u * u
        if y > y1: continue
        a, b = layar(cam, x + dx * lebar * (.35 + .65 * (y - y0) / max(1, y1 - y0)), y); cv2.circle(im, (int(a * 16), int(b * 16)), int(max(1.4, r.uniform(2.2, 4.6) * z) * 16), (158, 159, 160), -1, cv2.LINE_AA, 4)
def meja_kamar(im, cam, y=1500):
    """papan meja kecil di depan (dunia y ke bawah)"""
    a = layar(cam, 0, y)[1]; b = H + 40
    if a < H: m = topeng(kotak(-40, a, 1160, b - a + 60), .8)[..., None]; im[:] = (im * (1 - m) + kertas('#5b3d29', .08, .14) * 255 / 1.6 * m).astype(np.uint8); e = topeng(kotak(-40, a, 1160, 18 * cam[0]), .8)[..., None]; im[:] = (im * (1 - e) + kertas('#8a6242', .06) * 255 / 1.6 * e).astype(np.uint8)
def pegang_gelas(im, cam, tg, xy, s=1.0, isi=0.0, t=0, rot=0.0, cermin=1, ukur=.98, potong=None, lengan_=None):
    """tangan menggenggam gelas: jari di belakang kaca (terlihat menembus), ibu jari di depan. xy = tengah dasar gelas (dunia), rot = arah lengan (0 = lengan datang dari bawah)"""
    a = .52 * cermin + rot; wx, wy = xy[0] - cermin * 150 * s * math.cos(rot) + 0 * s, xy[1] - 30 * s + 60 * s * math.sin(rot) * cermin; kw = dict(rot=a, sebar=.25, tekuk=[.16, .14, .18, .30, .10], t=t, cermin=cermin, gerak=.25, potong=potong)
    TG.tangan(im, cam, tg, (wx, wy), ukur * s, jari=(0, 1, 2, 3), **kw); gelas(im, cam, xy, s, isi, t); TG.tangan(im, cam, tg, (wx, wy), ukur * s, jari=(4,), telapak=False, **{**kw, 'rot': a + .16 * cermin})
@sprite('sendok', 'stoples')
def _dapur():
    o = {}; K = Sprite(); K.lapis(P(('M', 532, 700), ('L', 548, 700), ('L', 552, 1010), ('L', 528, 1010), ('Z',)), kertas('#b9b6ab', .05, .08), by=6, bl=7); K.lapis(E(540, 1058, 44, 62), kertas('#cfccc1', .05, .08), by=7, bl=8); K.datar(E(540, 1062, 33, 48), kertas('#9a978d', .05), alpha=.6); K.lapis(P(('M', 510, 1046), ('C', 516, 1010, 564, 1010, 570, 1046), ('C', 566, 1092, 514, 1092, 510, 1046), ('Z',)), kertas('#f3f1ea', .06), by=2, bl=3, ba=.4); o['sendok'] = K.jadi((540, 720))
    K = Sprite(); K.lapis(kotak(440, 860, 200, 250, 26), kertas('#c9d3d0', .05), by=12, bl=14, alpha=.62); K.lapis(kotak(456, 930, 168, 168, 18), kertas('#f3f1ea', .08), by=0, ba=0, tepi=.2, dalam=.2); K.lapis(kotak(428, 826, 224, 56, 10), kertas('#8a3a33', .07, .08), by=6, bl=7); K.lapis(kotak(458, 968, 164, 74, 4), kertas('#e4dac0', .06), by=3, bl=4, ba=.5); K.datar(tulis('GARAM', 540, 1006, 42), kertas('#3a2a22'), kasar=.5); o['stoples'] = K.jadi((540, 1110)); return o
