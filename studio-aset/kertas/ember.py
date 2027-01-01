"""CERITA 21 'Nggak Apa-apa' (Makassar 1996): angka basah di telapak tangan, Daeng Tola tukang air bercaping (hidup & hantu hitam-putih) dengan pikulan dan dua ember seng, Om Fadli yang selalu tiduran di kursi panjang.
Sebabnya: ia terus disuruh "satu ember lagi", jadi ia belum boleh berhenti memikul. Badan dan wajahnya wajar, tanpa luka, tanpa darah.
Denah RUANG TENGAH: pintu gelap ke belakang di kiri, jendela di tengah atas, kursi panjang Om Fadli di kanan, ember berjajar di kaki dinding. Petunjuk diam-diam: genangan di bawah kursi Om membesar."""
from kaca20 import *
from titip import _papan, _lantai18, _abu
from teras import genang
daftar_orang('dt', dict(kulit='#8d6144', gelap='#664431', baju=('lurik', '#7b6742', '#57482e'), kerah='#927b50', rambut='putih', kumis='', tua=True, celana='#4b4a40')); daftar_orang('dh', dict(kulit='#a8a297', gelap='#6d675c', baju=('lurik', '#787469', '#545048'), kerah='#8d897d', rambut='putih', kumis='', tua=True, celana='#55534b'), True)
def _lk(lw, a, c, b): return G(lw, a, (a[0] + (c[0] - a[0]) * 2 / 3, a[1] + (c[1] - a[1]) * 2 / 3, b[0] + (c[0] - b[0]) * 2 / 3, b[1] + (c[1] - b[1]) * 2 / 3, b[0], b[1]))   # garis melengkung satu titik kendali
@sprite('dt_caping', 'dh_caping', 'pikul', 'pikul_h', 'ember', 'ember_h', 'gayung', 'kipas21', 'bangku21', 'an_3', 'an_2', 'an_10')
def _benda21():
    o = {}; K = Sprite(); B = P(('M', 190, 664), ('C', 300, 560, 440, 452, 540, 388), ('C', 640, 452, 780, 560, 890, 664), ('C', 760, 728, 320, 728, 190, 664), ('Z',)); K.lapis(B, kertas('#b79658', .09, .12), by=14, bl=16, tepi=.5, dalam=.30)
    K.datar(banyak(*[_lk(4, (540, 396), (540 + a * .55, 540), (540 + a, 690 - abs(a) * .09)) for a in (-310, -240, -170, -100, -34, 34, 100, 170, 240, 310)]), kertas('#7d6234'), alpha=.55); K.datar(banyak(*[G(4, (540 - w, y), (540 - w * .4, y + w * .17, 540 + w * .4, y + w * .17, 540 + w, y)) for w, y in ((92, 470), (186, 556), (272, 626))]), kertas('#7d6234'), alpha=.5); K.datar(P(('M', 190, 664), ('C', 320, 728, 760, 728, 890, 664), ('C', 760, 752, 320, 752, 190, 664), ('Z',)), kertas('#2a1f12'), alpha=.72); o['dt_caping'] = K.jadi((540, 1015)); o['dh_caping'] = _abu(K.jadi((540, 1015)), 1.0)
    K = Sprite(); K.lapis(P(('M', 54, 962), ('C', 260, 934, 820, 934, 1026, 962), ('L', 1026, 984), ('C', 820, 958, 260, 958, 54, 984), ('Z',)), kertas('#a07c3c', .08, .14), by=9, bl=10, tepi=.5); K.datar(banyak(*[G(5, (x, 940 + abs(x - 540) * .045), (x, 966 + abs(x - 540) * .045)) for x in (210, 380, 540, 700, 870)]), kertas('#5f471f'), alpha=.8); o['pikul'] = K.jadi((540, 958)); o['pikul_h'] = _abu(K.jadi((540, 958)))
    K = Sprite(); K.lapis(banyak(G(7, (540, 604), (456, 886)), G(7, (540, 604), (624, 886)), E(540, 606, 13, 13)), kertas('#8a6f45', .1, .1), by=5, bl=6, tepi=.5); K.lapis(P(('M', 440, 884), ('L', 640, 884), ('L', 614, 1094), ('C', 590, 1110, 490, 1110, 466, 1094), ('Z',)), kertas('#8f9a9c', .05, .10), by=13, bl=14, tepi=.5, dalam=.32); K.datar(banyak(G(5, (450, 956), (500, 972, 580, 972, 630, 956)), G(5, (458, 1020), (506, 1036, 574, 1036, 622, 1020))), kertas('#5f6a6d'), alpha=.75); K.datar(poli((470, 900), (492, 902), (506, 1086), (486, 1082)), kertas('#c3cccc'), alpha=.45)
    K.lapis(E(540, 884, 101, 24), kertas('#aeb8b8', .05), by=3, bl=4, tepi=.6); K.datar(E(540, 886, 88, 17), kertas('#22404c', .05)); K.datar(G(4, (486, 884), (520, 890), (560, 882)), kertas('#8fb4bd'), alpha=.8); o['ember'] = K.jadi((540, 606)); o['ember_h'] = _abu(K.jadi((540, 606)), .96)
    K = Sprite(); K.lapis(banyak(G(9, (540, 1180), (544, 1040))), kertas('#8a6a3a', .08), by=5, bl=6); K.lapis(P(('M', 452, 1046), ('L', 470, 870), ('C', 510, 846, 580, 846, 616, 872), ('L', 634, 1046), ('C', 580, 1066, 506, 1066, 452, 1046), ('Z',)), pola(banyak(lurik(26, .3, 0), lambda c: [(c.set_line_width(8), c.move_to(-9, y), c.line_to(W + 9, y), c.stroke()) for y in range(0, H, 26)]), '#c39a4c', '#8b6a30'), by=8, bl=9, tepi=.5); o['kipas21'] = K.jadi((542, 1170))
    K = Sprite(); K.lapis(banyak(poli((440, 1200), (470, 1200), (458, 1420), (430, 1420)), poli((610, 1200), (640, 1200), (650, 1420), (622, 1420)), kotak(452, 1320, 176, 20)), kertas('#5c3d25', .08, .14), by=9, bl=10, tepi=.4); K.lapis(poli((410, 1170), (670, 1170), (684, 1208), (396, 1208)), kertas('#8b623b', .08, .15), by=11, bl=12, tepi=.5); o['bangku21'] = K.jadi((540, 1420))
    K = Sprite(); K.lapis(P(('M', 420, 900), ('L', 660, 900), ('C', 656, 1010, 640, 1060, 612, 1080), ('L', 468, 1080), ('C', 440, 1060, 424, 1010, 420, 900), ('Z',)), kertas('#b5483a', .05), by=9, bl=10, tepi=.5, dalam=.25); K.lapis(G(20, (650, 940), (850, 930)), kertas('#b5483a', .05), by=6, bl=7, tepi=.4); K.datar(E(540, 902, 112, 18), kertas('#2c4a55')); o['gayung'] = K.jadi((850, 930))
    for k, tx, u in (('an_3', '3', 196), ('an_2', '2', 196), ('an_10', '10', 168)):                       # angka basah di telapak: biru tinta, tepinya mengalir
        K = Sprite(); r = np.random.default_rng(len(tx) * 7 + int(tx)); m = tulis(tx, 540, 1040, u); K.datar(m, kertas('#16303c', .05), kasar=1.3, alpha=.90); K.datar(banyak(*[G(7, (540 + a, 1088), (540 + a + r.uniform(-3, 3), 1088 + l)) for a, l in ((-26, 34), (18, 52), (46, 22))], *[E(540 + a, 1092 + l, 7, 10) for a, l in ((-26, 34), (18, 52), (46, 22))]), kertas('#16303c', .05), kasar=.9, alpha=.80); K.datar(tulis(tx, 536, 1035, u), kertas('#5f98a8'), kasar=1.0, alpha=.16); o[k] = K.jadi((540, 1200))
    return o
@sprite('air21', 'baskom21', 'riak21', 'gentong21', 'bayang21', 'tetes21', 'an_1', 'tumpah21', 'jinjing21', 'jinjing21_h')
def _air21():
    o = {}; BL = lambda f: P(('M', 540 - 300 * f, 960), ('C', 540 - 290 * f, 934, 540 - 150 * f, 930, 540 - 60 * f, 922), ('C', 540 + 70 * f, 914, 540 + 210 * f, 926, 540 + 280 * f, 944), ('C', 540 + 320 * f, 960, 540 + 230 * f, 990, 540 + 110 * f, 996), ('C', 540 - 20 * f, 1006, 540 - 250 * f, 996, 540 - 300 * f, 960), ('Z',))
    K = Sprite(); K.lapis(BL(1.0), kertas('#55808d', .05), by=1, bl=3, ba=.35, tepi=.35, dalam=.18, alpha=.82); K.datar(banyak(_lk(6, (330, 950), (420, 936), (540, 936)), _lk(5, (600, 978), (700, 980), (770, 958)), _lk(4, (420, 978), (470, 984), (530, 982))), kertas('#c4dde0'), alpha=.62); o['air21'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(P(('M', 120, 1130), ('C', 140, 1290, 230, 1420, 340, 1440), ('L', 740, 1440), ('C', 850, 1420, 940, 1290, 960, 1130), ('Z',)), kertas('#87939a', .05, .1), by=18, bl=20, tepi=.5, dalam=.32); K.datar(banyak(_lk(6, (176, 1270), (540, 1420), (904, 1270))), kertas('#5f6b72'), alpha=.6); K.lapis(E(540, 1130, 430, 206), kertas('#b4bfc4', .05, .08), by=6, bl=8, tepi=.6); K.lapis(E(540, 1134, 398, 180), kertas('#2f5966', .05), by=0, ba=0, tepi=.2, dalam=.35); K.datar(banyak(_lk(6, (250, 1080), (330, 1010), (470, 992)), _lk(5, (700, 1250), (800, 1220), (850, 1160))), kertas('#a6c6cd'), alpha=.5); o['baskom21'] = K.jadi((540, 1130))
    def cincin(c): c.save(); c.translate(540, 1130); c.scale(1, .46); c.arc(0, 0, 150, 0, 6.2832); c.restore(); c.set_line_width(7); c.stroke()
    K = Sprite(); K.datar(cincin, kertas('#b9d5da'), alpha=.75); o['riak21'] = K.jadi((540, 1130))
    K = Sprite(); K.lapis(P(('M', 424, 910), ('C', 424, 960, 300, 1010, 300, 1160), ('C', 300, 1290, 400, 1380, 430, 1400), ('L', 650, 1400), ('C', 680, 1380, 780, 1290, 780, 1160), ('C', 780, 1010, 656, 960, 656, 910), ('Z',)), kertas('#96563a', .07, .10), by=16, bl=18, tepi=.5, dalam=.34); K.datar(banyak(_lk(6, (316, 1090), (540, 1140), (764, 1090)), _lk(5, (306, 1124), (540, 1176), (774, 1124))), kertas('#6b3a26'), alpha=.6); K.lapis(E(540, 908, 126, 32), kertas('#b06a48', .06), by=4, bl=5, tepi=.5); K.datar(E(540, 910, 104, 23), kertas('#24454f', .05)); K.datar(_lk(4, (480, 908), (520, 900), (566, 906)), kertas('#9dc0c8'), alpha=.7); o['gentong21'] = K.jadi((540, 1400))
    K = Sprite(); K.datar(P(('M', 190, 664), ('C', 300, 560, 440, 452, 540, 388), ('C', 640, 452, 780, 560, 890, 664), ('C', 760, 752, 320, 752, 190, 664), ('Z',)), kertas('#0b0907', 0), alpha=.9); o['bayang21'] = K.jadi((540, 600))
    K = Sprite(); K.lapis(P(('M', 540, 926), ('C', 546, 948, 556, 958, 556, 972), ('C', 556, 992, 524, 992, 524, 972), ('C', 524, 958, 534, 948, 540, 926), ('Z',)), kertas('#a8c9d1', .03), by=2, bl=3, ba=.4, tepi=.4, dalam=.2); o['tetes21'] = K.jadi((540, 926))
    K = Sprite(); K.datar(tulis('1', 540, 1040, 196), kertas('#16303c', .05), kasar=1.3, alpha=.90); K.datar(banyak(G(7, (556, 1088), (559, 1124)), E(559, 1128, 7, 10)), kertas('#16303c', .05), kasar=.9, alpha=.8); K.datar(tulis('1', 536, 1035, 196), kertas('#5f98a8'), kasar=1, alpha=.16); o['an_1'] = K.jadi((540, 1200))
    K = Sprite(); K.lapis(P(('M', 440, 884), ('L', 640, 884), ('L', 614, 1094), ('C', 590, 1110, 490, 1110, 466, 1094), ('Z',)), kertas('#8f9a9c', .05, .10), by=10, bl=12, tepi=.5, dalam=.32); K.datar(banyak(G(5, (450, 956), (500, 972, 580, 972, 630, 956)), G(5, (458, 1020), (506, 1036, 574, 1036, 622, 1020))), kertas('#5f6a6d'), alpha=.75); K.lapis(E(540, 884, 101, 24), kertas('#aeb8b8', .05), by=3, bl=4, tepi=.6); K.datar(E(540, 886, 88, 17), kertas('#1d2325', .05)); o['tumpah21'] = K.jadi((540, 1000))
    K = Sprite(); K.datar(lambda c: (c.set_line_width(8), c.move_to(446, 886), c.curve_to(450, 764, 630, 764, 634, 886), c.stroke()), kertas('#59646a'), alpha=.95); K.lapis(P(('M', 440, 884), ('L', 640, 884), ('L', 614, 1094), ('C', 590, 1110, 490, 1110, 466, 1094), ('Z',)), kertas('#8f9a9c', .05, .10), by=13, bl=14, tepi=.5, dalam=.32); K.datar(banyak(G(5, (450, 956), (500, 972, 580, 972, 630, 956)), G(5, (458, 1020), (506, 1036, 574, 1036, 622, 1020))), kertas('#5f6a6d'), alpha=.75); K.lapis(E(540, 884, 101, 24), kertas('#aeb8b8', .05), by=3, bl=4, tepi=.6); K.datar(E(540, 886, 88, 17), kertas('#22404c', .05)); o['jinjing21'] = K.jadi((540, 796)); o['jinjing21_h'] = _abu(K.jadi((540, 796)), .96); return o
def jinjing(im, cam, xy, s, rot=0.0, hantu=False): tempel(im, S['jinjing21_h' if hantu else 'jinjing21'], dx=xy[0] - 540, dy=xy[1] - 796, sx=s, rot=rot, cam=cam)
def air(im, cam, x, y, s, a=1.0): tempel(im, S['air21'], dx=x - 540, dy=y - 960, sx=s, sy=.5 + .5 * s, cam=cam, alpha=a)
def tetes21(im, cam, t, daftar, s=1.0, w=1.5):
    """tetes air: daftar (x, y mulai, y lantai, fase 0..1)"""
    for x, y0, y1, f in daftar:
        u = ((t / w + f) % 1.0) * w; g = eio(u / .5) if u < .5 else 1; y = y0 + (0 if u < .5 else 1500 * (u - .5) ** 2)
        if y < y1: tempel(im, S['tetes21'], dx=x - 540, dy=y - 926, sx=s * (.5 + .5 * g), sy=s * g, cam=cam)
def caping(im, cam, n, dagu, s, r, t, turun=0.0): tempel(im, S[n + '_caping'], dy=turun, rot=r + .011 * halus(t, 1.2, 4), cam=di(cam, (540, 1015), dagu, s))
def ember(im, cam, xy, s, rot=0.0, hantu=False, tali=True):
    """xy = titik gantung (tali) atau alas ember (tali=False)"""
    sp = S['ember_h' if hantu else 'ember']
    if tali: tempel(im, sp, dx=xy[0] - 540, dy=xy[1] - 606, sx=s, rot=rot, cam=cam)
    else: q = dict(im=sp['im'][max(0, 852 - sp['y']):], x=sp['x'], y=max(sp['y'], 852), p=(540, 1104)); tempel(im, q, dx=xy[0] - 540, dy=xy[1] - 1104, sx=s, rot=rot, cam=cam)
def _kepala21(im, cam, n, dagu, s, t, kp, topi=True, turun=0.0):
    """wajah + caping; turun > 0 = caping menutup mata (batok kepala di atas tepi caping tidak digambar)"""
    if topi and turun > 1: lp = im.copy(); pria(lp, cam, n, dagu, s, t, badan=False, **kp); yb = int(max(0, min(H, layar(cam, 0, dagu[1] - (318 - turun) * s)[1]))); im[yb:] = lp[yb:]
    else: pria(im, cam, n, dagu, s, t, badan=False, **kp)
    topi and caping(im, cam, n, dagu, s, kp.get('rot', 0), t, turun)
def tola(im, cam, n, xy, s, t, pikul=True, ayun=None, kepala=None, senyum=False, caping_=True, lebar=432, ember_=True, turun=0.0, **k):
    """Daeng Tola ('dt' hidup, 'dh' hantu); pikul = memikul dua ember dengan dua tangan di pikulan; ayun = simpangan ember (radian)"""
    kp = dict(kepala or {}); kp.setdefault('mulut', f'{n}_ms' if senyum else f'{n}_murung'); h_ = n == 'dh'; a = .07 * math.sin(t * 2.3) if ayun is None else ayun; y = xy[1] + 30 * s
    if pikul: tempel(im, S['pikul_h' if h_ else 'pikul'], dx=xy[0] - 540, dy=y - 958, sx=.92 * s, rot=.012 * math.sin(t * 2.3), cam=cam); k = {**dict(kiri=(-250, 44), kanan=(250, 44), depan=('kiri', 'kanan')), **k}
    h = tokohL(im, cam, n, xy, s, t, kepala='kosong', **k); _kepala21(im, cam, n, h['kepala'], s, t, kp, caping_, turun)
    if pikul and ember_: [ember(im, cam, (xy[0] + q * lebar * s, y + 12 * s), .86 * s, a * (1 + .2 * q), h_) for q in (-1, 1)]
    return h
def muka_tola(im, cam, n, dagu, s, t, senyum=False, turun=0.0, **kp):
    kp.setdefault('mulut', f'{n}_ms' if senyum else f'{n}_murung'); _kepala21(im, cam, n, dagu, s, t, kp, True, turun)
def telapak21(im, cam, tg, angka, xy, s, rot, t, cermin=1, kuat=1.0, angka2=None, q=0.0, jari=.06):
    """telapak terbuka menghadap penonton dengan angka basah di tengahnya; angka2 + q = angka berganti 0..1"""
    TG.tangan(im, cam, tg, xy, s, rot, .9, jari, t, cermin=cermin, gerak=.3, muka=True); c = di(cam, (540, 1200), xy, s)
    if angka: tempel(im, S[angka], rot=rot, dy=60 * q, sy=1 + .25 * q, sx=1, cam=c, alpha=kuat * (1 - q))
    if angka2: tempel(im, S[angka2], rot=rot, dy=-26 * (1 - q), cam=c, alpha=kuat * q)
def tola_duduk(im, cam, n, xy, s, t, topi=True, kipas=False, kepala=None, senyum=True, sb=None):
    """duduk di bangku kayu, caping di pangkuan; xy = (x, permukaan bangku)"""
    x, yk = xy; y = yk - 446 * s; sb = sb or 1.15 * s; tempel(im, S['bangku21'], dx=x - 540, dy=yk + 240 * sb - 1420, sx=sb, cam=cam); tempel(im, S['jh_duduk' if n == 'dh' else 'kn_bp_duduk'], dx=x - NX, dy=y + 446 * s - NY - UK['bp']['hip'], sx=s, cam=cam)
    kp = dict(kepala or {}); kp.setdefault('mulut', f'{n}_ms' if senyum else f'{n}_murung'); h = tokohL(im, cam, n, (x, y), s, t, kepala='kosong', kaki=None, tanpa=('kiri', 'kanan')); pria(im, cam, n, h['kepala'], s, t, badan=False, **kp)
    if topi: tempel(im, S[n + '_caping'], dx=x - 540, dy=y + 520 * s - 700, sx=.70 * s, rot=.02 * math.sin(t * 1.3), cam=cam, p=(540, 700))
    orang_lengan(im, cam, n, (x, y), s, t, 'kiri', (-176, 424))
    if kipas: a = .34 * math.sin(t * 4.2); kx, ky = x + 268 * s, y + 150 * s; tempel(im, S['kipas21'], dx=kx - 542, dy=ky - 1170, sx=.92 * s, rot=-.42 + a, cam=cam); orang_lengan(im, cam, n, (x, y), s, t, 'kanan', (262, 148))
    else: orang_lengan(im, cam, n, (x, y), s, t, 'kanan', (176, 424))
    return h
# ---------------------------------------------------------------- ruang tengah & kursi panjang
JD21, PT21 = (500, 330, 330, 360), (40, 380, 300, 1020)
@sprite('rt21_latar', 'rt21_siang', 'kp21', 'om21_kaki', 'om21_badan')
def _ruang21():
    o = {}; W3 = ('#a5813f', '#9a7738', '#ae8a47'); x, y, w, h = JD21; a, b, c, d = PT21
    for k, l1, l2 in (('rt21_latar', '#243347', '#162029'), ('rt21_siang', '#dfe0c8', '#96a684')):
        K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#5b4524', .07), ba=0, tepi=0, dalam=0); _papan(K, -20, 1400, W3, n=9, seed=21); K.lapis(kotak(-20, 214, 1120, 40), kertas('#5f4526', .08, .14), by=12, bl=14, tepi=.4); _lantai18(K, 1396, '#7a5535', '#4a3220')
        K.lapis(kotak(x - 30, y - 30, w + 60, h + 60), kertas('#5f4526', .08, .14), by=12, bl=14, tepi=.45); K.lapis(kotak(x, y, w, h), kertas(l1, .05), ba=0, tepi=0, dalam=.2); K.lapis(poli((x, y + 270), (x + 110, y + 236), (x + 220, y + 276), (x + w, y + 246), (x + w, y + h), (x, y + h)), kertas(l2, .06), by=4, bl=7, ba=.4); k == 'rt21_latar' and K.lapis(E(x + 250, y + 78, 34, 34), kertas('#e3dabb', .05), by=0, ba=0, tepi=.2, dalam=.1); K.lapis(banyak(kotak(x + w / 2 - 8, y, 16, h), kotak(x, y + h * .46, w, 14)), kertas('#5f4526', .08, .1), by=5, bl=6, ba=.5)
        K.lapis(kotak(a - 30, b - 34, c + 60, d + 40), kertas('#5f4526', .08, .14), by=12, bl=14, tepi=.45); K.lapis(kotak(a, b, c, d + 10), kertas('#17120e' if k == 'rt21_latar' else '#3c2f20', .05), ba=0, tepi=0, dalam=.15); o[k] = opak(K)
    K = Sprite(); WK = '#6a4325'                                  # kursi panjang: sandaran berjeruji, bantalan, kaki
    K.lapis(banyak(kotak(120, 846, 34, 560, 8), kotak(926, 846, 34, 560, 8)), kertas(WK, .08, .14), by=10, bl=12, tepi=.4); K.lapis(banyak(*[kotak(x_, 900, 22, 270) for x_ in range(190, 920, 66)]), kertas('#7b5230', .08, .14), by=7, bl=8, tepi=.3); K.lapis(banyak(poli((104, 862), (976, 862), (968, 916), (112, 916)), kotak(140, 1010, 800, 24)), kertas('#845a36', .08, .15), by=10, bl=11, tepi=.5)
    K.lapis(kotak(112, 1196, 856, 54), kertas(WK, .08, .15), by=14, bl=15, tepi=.45); K.lapis(P(('M', 136, 1150), ('C', 300, 1136, 780, 1136, 944, 1150), ('C', 960, 1170, 958, 1196, 944, 1206), ('L', 136, 1206), ('C', 122, 1196, 120, 1170, 136, 1150), ('Z',)), pola(kawung(44), '#7c3d34', '#c79a5c'), by=9, bl=10, tepi=.45, dalam=.2); K.lapis(banyak(poli((94, 1010), (200, 1004), (204, 1042), (92, 1048)), poli((880, 1004), (986, 1010), (988, 1048), (876, 1042))), kertas('#845a36', .08, .15), by=8, bl=9, tepi=.5); K.lapis(P(('M', 176, 1160), ('C', 166, 1060, 200, 1030, 262, 1040), ('C', 350, 1030, 372, 1080, 360, 1160), ('Z',)), pola(lurik(30, .32, 0), '#d6cbae', '#a2967a'), by=10, bl=11, tepi=.45, dalam=.2); o['kp21'] = K.jadi((540, 1404))
    K = Sprite(); C2 = kertas('#3b3a40', .07, .05); kl = '#a2714f'; K.lapis(P(('M', 900, 1118), ('C', 940, 1096, 974, 1100, 980, 1128), ('C', 982, 1154, 950, 1166, 904, 1162), ('Z',)), kertas(kl), by=6, bl=7); K.datar(banyak(*[G(4, (962 + i * 3, 1108 + i * 11), (976, 1110 + i * 11)) for i in range(4)]), kertas('#7f543b'), alpha=.7); K.lapis(P(('M', 590, 1092), ('L', 910, 1108), ('L', 912, 1162), ('L', 590, 1172), ('Z',)), C2, by=9, bl=10, tepi=.35); K.lapis(P(('M', 846, 1134), ('L', 896, 1140), ('C', 916, 1150, 912, 1172, 890, 1172), ('L', 812, 1170), ('Z',)), kertas(kl), by=6, bl=7); K.lapis(P(('M', 582, 1076), ('C', 660, 1030, 730, 944, 786, 934), ('C', 838, 932, 850, 974, 838, 1010), ('L', 864, 1150), ('L', 800, 1166), ('L', 770, 1040), ('C', 720, 1090, 680, 1150, 600, 1170), ('Z',)), C2, by=13, bl=14, tepi=.4, dalam=.25); o['om21_kaki'] = K.jadi((600, 1130))
    K = Sprite(); K.lapis(P(('M', 318, 1092), ('C', 340, 1026, 420, 1010, 500, 1022), ('C', 580, 1032, 640, 1052, 652, 1094), ('C', 660, 1136, 648, 1164, 628, 1176), ('C', 520, 1184, 400, 1182, 336, 1172), ('C', 314, 1150, 310, 1118, 318, 1092), ('Z',)), pola(parang(48), '#2a2a2e', '#565049'), by=12, bl=13, tepi=.4, dalam=.25); K.datar(G(4, (420, 1034), (520, 1060, 600, 1080, 640, 1096)), kertas('#151517'), alpha=.6); o['om21_badan'] = K.jadi((480, 1120)); return o
def om_rebah(im, cam, t, xy=(690, 1404), s=.86, kepala=None, kipas=True, satu=0.0, lambai=0.0, rot=-.62, kursi=True):
    """Om Fadli tiduran di kursi panjang; xy = alas kursi; satu 0..1 = mengacungkan satu jari tanpa membuka mata"""
    c = di(cam, (540, 1404), xy, s); f = 1 + .012 * math.sin(t * 1.9); kursi and tempel(im, S['kp21'], cam=c); tempel(im, S['om21_kaki'], cam=c)
    lg_ = lambda y, k: int(1200 + max(10, (1130 - y) / k))                  # lengan bawah berhenti di belakang badan
    if satu > 0: y = campur(1130, 944, satu); TG.tangan(im, c, 'to', (campur(480, 500, satu), y), .50, campur(.5, .10, satu) + .03 * math.sin(t * 5), .25, [.0, 1.0, 1.0, 1.0, 1.0], t, potong=lg_(y, .50))
    if lambai > 0: y = campur(1150, 930, lambai); TG.tangan(im, c, 'to', (campur(520, 540, lambai), y), .46, .16 + .24 * math.sin(t * 7), .7, .08, t, potong=lg_(y, .46))
    tempel(im, S['om21_badan'], sy=f, cam=c, p=(480, 1176)); kp = dict(sipit=.55, lirik=(0, 0)); kp.update(kepala or {}); rt = rot + kp.pop('rot', 0)
    pria(im, c, 'om', (342, 1084), .50, t, badan=False, rot=rt, **kp)
    if kipas: a = .30 * math.sin(t * 3.4); tempel(im, S['kipas21'], dx=520 - 542, dy=1078 - 1170, sx=.66, rot=-.35 + a, cam=c); TG.tangan(im, c, 'to', (560, 1150), .30, -.55 + a * .7, .3, [.9, .95, .95, .9, .7], t, potong=1330)
def ruang21(cam, t, siang=False): return kosong('rt21_siang' if siang else 'rt21_latar', cam)
def deret(im, cam, n, x0, dx, y, s=.56, hantu=False): [ember(im, cam, (x0 + i * dx, y + 5 * (i % 2)), s, hantu=hantu, tali=False) for i in range(n)]
def bangku(im, cam, xy, s=.9): tempel(im, S['bangku21'], dx=xy[0] - 540, dy=xy[1] - 1420, sx=s, cam=cam)
S['dt_caping'], S['rt21_latar'], S['kp21'], S['air21']
