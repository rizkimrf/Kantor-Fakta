"""BENDA & RUANG gaya kertas yang dipakai ulang: kamar, kolong, lorong pintu hijau, dinding foto, meja makan, panggung radio Ratih (penutup semua video)."""
from pemeran import *
KAYU = ['#4a3222', '#553a28', '#432d1f', '#4f3625']
def _papan_dinding(K, warna_, x0=-20, n=8, lebar=140, y0=-40, y1=1960, by=8):
    for i in range(n): x = x0 + i * lebar; K.lapis(poli((x, y0), (x + lebar - 4, y0), (x + lebar - 6, y1), (x + 2, y1)), kertas(warna_[i % len(warna_)], .07, .09), by=by, bl=9, ba=.55, tepi=.16, dalam=.18)
# ---------------- kamar Rara: ranjang, jendela, lampu
@sprite('jendela_pagi')
def _jendela_pagi():
    """kaca jendela kamar yang terang (ditempel di atas bg_kamar untuk adegan pagi)"""
    K = Sprite(); K.lapis(poli((126, 222), (392, 214), (398, 608), (122, 614)), kertas('#d5dccb', .05), by=0, ba=0, tepi=0, dalam=.18); K.lapis(banyak(G(16, (150, 612), (170, 520), (205, 440)), G(12, (190, 612), (240, 520), (300, 470)), G(10, (140, 612), (135, 560), (128, 500))), kertas('#8d9c86'), by=2, bl=6, ba=.3); K.lapis(banyak(G(20, (258, 214), (260, 612)), G(20, (122, 410), (396, 406))), kertas('#5b3a2a', .06, .12), by=8, bl=8); return dict(jendela_pagi=K.jadi((540, 960)))
@sprite('bg_kamar')
def _kamar():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#25403f', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, ['#2e4b4a', '#2a4545', '#32504e', '#284140'], y1=1300)
    K.lapis(poli((96, 190), (420, 180), (428, 640), (90, 648)), kertas('#5b3a2a', .06, .12), by=16, bl=18); K.lapis(poli((126, 222), (392, 214), (398, 608), (122, 614)), kertas('#16252e', .05), by=0, ba=0, tepi=0, dalam=.35); K.datar(E(186, 306, 44, 44), kertas('#d9d0b4', .05), kasar=1)
    K.lapis(banyak(G(16, (150, 640), (170, 520), (205, 440)), G(12, (190, 640), (240, 520), (300, 470)), G(10, (140, 640), (135, 560), (118, 500))), kertas('#0d181d'), by=5, bl=6); K.lapis(banyak(G(20, (258, 214), (260, 612)), G(20, (122, 410), (396, 406))), kertas('#5b3a2a', .06, .12), by=8, bl=8)
    for x in (806, 984): K.lapis(poli((x, 880), (x + 34, 880), (x + 34 if x > 900 else x + 34, 892), (x + 12, 962), (x, 962)), kertas('#3f281c', .07, .12), by=8, bl=9)      # siku penyangga ambalan
    K.lapis(poli((742, 866), (1090, 862), (1090, 894), (742, 898)), kertas('#5b3a28', .07, .14), by=14, bl=16); K.lapis(poli((889, 862), (895, 700), (915, 700), (921, 862)), kertas('#8a6234', .06, .05), by=8, bl=8); K.lapis(E(905, 860, 62, 15), kertas('#6e4a27'), by=6, bl=7)
    K.lapis(poli((827, 470), (983, 470), (1047, 716), (763, 716)), kertas('#e8c58a', .05, .04), by=10, bl=14, dalam=.05, tepi=.5); return dict(bg_kamar=opak(K))
@sprite('ranjang')
def _ranjang():
    K = Sprite(); K.lapis(P(('M', -80, 1310), ('C', 200, 1284, 420, 1306, 620, 1296), ('C', 820, 1284, 980, 1304, 1160, 1290), ('L', 1160, 1530), ('L', -80, 1530), ('Z',)), pola(kawung(96), '#b9b19c', '#8f9782'), by=16, bl=20)
    K.lapis(poli((-80, 1506), (1160, 1492), (1160, 1600), (-80, 1612)), kertas('#4e3222', .07, .16), by=14, bl=18); K.lapis(poli((-80, 1600), (1160, 1588), (1160, 1990), (-80, 1990)), kertas('#0b0d11', .05), ba=0, tepi=0, dalam=0); return dict(ranjang=K.jadi((540, 1500)))
# ---------------- dari dalam kolong: penonton berada di tempat hantunya
@sprite('bg_kolong', 'kolong_atas')
def _kolong():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#3a4744', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, ['#46544f', '#3f4d49', '#4b5953'], y1=1010, by=5)
    K.lapis(poli((-20, 930), (1100, 930), (1100, 1012), (-20, 1012)), kertas('#5a4330', .07, .12), by=8, bl=8); K.lapis(kotak(-20, 1005, 1120, 940), kertas('#4a3424', .08, .12), by=6, bl=8, tepi=.1)
    for i in range(-6, 7):                                      # papan lantai menuju titik jauh
        a, b = 540 + i * 95, 540 + i * 330; K.lapis(poli((a, 1006), (a + 91, 1006), (b + 318, 1950), (b, 1950)), kertas(KAYU[i % 4], .08, .06), by=3, bl=4, ba=.5, tepi=.14, dalam=.08)
    o = dict(bg_kolong=opak(K)); K = Sprite(); K.lapis(P(('M', -80, -60), ('L', 1160, -60), ('L', 1160, 470), ('C', 900, 500, 700, 470, 540, 486), ('C', 360, 500, 160, 474, -80, 492), ('Z',)), kertas('#100f12', .08, .1), by=26, bl=30, ba=.8, tepi=.05)
    K.lapis(P(('M', -80, 420), ('C', 120, 440, 260, 410, 420, 432), ('C', 620, 452, 820, 410, 1160, 436), ('L', 1160, 560), ('L', 1080, 590), ('L', 990, 552), ('L', 880, 596), ('L', 770, 556), ('L', 640, 600), ('L', 520, 560), ('L', 400, 598), ('L', 280, 556), ('L', 160, 592), ('L', 40, 552), ('L', -80, 588), ('Z',)), pola(kawung(80), '#8d8776', '#6c7265'), by=18, bl=20, ba=.7)
    for x in (30, 1050): K.lapis(poli((x - 62, 380), (x + 62, 380), (x + 50, 1330), (x - 50, 1334)), kertas('#2e1e15', .07, .16), by=20, bl=22, ba=.7)
    o['kolong_atas'] = K.jadi((540, 480)); return o
# ---------------- lorong & pintu hijau
HJ = '#3f7058'
@sprite('bg_lorong', 'pintu_hijau', 'kusen', 'bohlam')
def _lorong():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#2b2a26', .07, .05), ba=0, tepi=0, dalam=0); a, b, c, d = (322, 420), (758, 420), (758, 1190), (322, 1190)
    K.lapis(poli((-40, -160), (1120, -160), b, a), kertas('#3a342c', .07, .1), by=4, bl=6)
    for i in range(5):                                          # dinding kiri & kanan: papan yang mengecil
        u0, u1 = i / 5, (i + 1) / 5; q = lambda u: 1 - (1 - u) ** 1.7
        for s, w_ in ((0, ['#5d6a5e', '#566358', '#626f63']), (1, ['#4f5b51', '#49554c', '#54605a'])):
            X = lambda u: campur(-40, 322, q(u)) if s == 0 else campur(1120, 758, q(u)); Yt = lambda u: campur(-160, 420, q(u)); Yb = lambda u: campur(2060, 1190, q(u)); g = 3 if s == 0 else -3
            K.lapis(poli((X(u0), Yt(u0)), (X(u1) - g, Yt(u1)), (X(u1) - g, Yb(u1)), (X(u0), Yb(u0))), kertas(w_[i % 3], .07, .07), by=6, bl=8, ba=.5, tepi=.14, dalam=.15)
    for s in (0, 1): X = (-40, 322) if s == 0 else (1120, 758); K.lapis(poli((X[0], 1290), (X[1], 905), (X[1], 925), (X[0], 1340)), kertas('#4b3525', .07, .1), by=7, bl=8)
    K.lapis(poli(d, c, (1120, 2060), (-40, 2060)), kertas('#4a3424', .08, .1), ba=0, tepi=0, dalam=0)
    for i in range(-4, 4): x0, x1 = 540 + i * 54.5, 540 + i * 145; K.lapis(poli((x0, 1190), (x0 + 52, 1190), (x1 + 140, 2060), (x1, 2060)), kertas(KAYU[i % 4], .08, .06), by=3, bl=4, ba=.5, tepi=.14, dalam=.08)
    K.lapis(poli(a, b, c, d), kertas('#55624f', .07, .06), by=0, ba=0, tepi=.1, dalam=.25); o = dict(bg_lorong=opak(K))
    K = Sprite(); K.lapis(kotak(392, 500, 296, 700), kertas('#1a120d', .06), by=8, bl=10); o['kusen'] = K.jadi((540, 850))
    K = Sprite(); _pintu(K, 408, 518, 264, 676); o['pintu_hijau'] = K.jadi((408, 850))   # dengan lubang kayu (24 Des 16.52)
    K = Sprite(); K.lapis(G(5, (540, -80), (540, 250)), kertas('#141010'), by=4, bl=4); K.lapis(poli((522, 244), (558, 244), (562, 286), (518, 286)), kertas('#2b211b'), by=5, bl=6); K.lapis(E(540, 316, 34, 40), kertas('#f3e2b4', .04), by=5, bl=6, tepi=.6, dalam=0); o['bohlam'] = K.jadi((540, -80)); return o
def _lubang_kayu(K, x, y, rx, ry, isi='#0b0908', tepi='#8a6f50', benih=9):
    """lubang bekas mata kayu yang lapuk (tempat mengintip); letaknya sama di setiap gambar pintu hijau: 0,35 lebar & 0,33 tinggi dari sisi lorong"""
    r = np.random.default_rng(benih); n = 15; f = r.uniform(.90, 1.12, n); q = lambda k, d=1.0: poli(*[(x + math.cos(math.tau * i / n) * rx * f[i] * k * d, y + math.sin(math.tau * i / n) * ry * f[i] * k) for i in range(n)])
    K.datar(q(1.34), kertas(tepi, .10, .06), kasar=1.6); K.datar(q(1.14), kertas('#4a3625', .10, .05), kasar=1.4); K.datar(q(1.0), kertas(isi, .03), kasar=1.2)
def _pintu(K, x, y, w, h, lubang=True):
    K.lapis(kotak(x, y, w, h), kertas(HJ, .08, .12), by=8, bl=10, dalam=.2)
    for i in range(1, 4): K.datar(G(4, (x + w * i / 4, y + 8), (x + w * i / 4, y + h - 8)), kertas('#294d3c'), alpha=.8)
    for v in (.09, .5, .86): K.lapis(kotak(x + 6, y + h * v, w - 12, h * .062), kertas('#47795f', .08, .12), by=6, bl=6, ba=.55)
    r = np.random.default_rng(6)
    for _ in range(9): qx, qy = x + r.uniform(8, w - 30), y + r.uniform(20, h - 30); K.datar(poli((qx, qy), (qx + r.uniform(8, 22), qy + r.uniform(-6, 5)), (qx + r.uniform(4, 16), qy + r.uniform(12, 34))), kertas('#8a6f50', .08), kasar=1, alpha=.85)
    if lubang: _lubang_kayu(K, x + .35 * w, y + .33 * h, .080 * w, .096 * w)
@sprite('pintu_dekat', 'lubang_dekat')
def _dekat():
    K = Sprite(); _pintu(K, 262, 253, 556, 1424, lubang=False); o = dict(pintu_dekat=K.jadi((262, 965)))
    K = Sprite(); _lubang_kayu(K, 540, 960, 120, 145); o['lubang_dekat'] = K.jadi((540, 960)); return o
@sprite('gembok', 'kunci', 'sandal', 'g_atas', 'g_bawah', 'kuku', 'cangkir', 'debu')
def _kecil():
    o = {}; K = Sprite(); K.lapis(lambda c: (c.set_line_width(20), c.arc(540, 900, 44, math.pi, 2 * math.pi), c.line_to(584, 960), c.move_to(496, 900), c.line_to(496, 960), c.stroke()), kertas('#8f9391', .06, .08), by=5, bl=6); K.lapis(kotak(472, 944, 136, 122, 16), kertas('#a98544', .07, .1), by=9, bl=10, tepi=.5); K.datar(banyak(E(540, 992, 13, 13), kotak(534, 996, 12, 34)), kertas('#1a1410')); o['gembok'] = K.jadi((540, 880))
    K = Sprite(); K.lapis(lambda c: (c.set_line_width(20), c.arc(540, 800, 46, 0, 6.2832), c.stroke()), kertas('#b08a48', .07, .08), by=6, bl=7, tepi=.55, dalam=0); K.lapis(banyak(kotak(530, 842, 20, 190), kotak(548, 960, 40, 16), kotak(548, 996, 54, 18)), kertas('#b08a48', .07, .08), by=6, bl=7, tepi=.55, dalam=0); o['kunci'] = K.jadi((540, 800))
    K = Sprite()
    for x, r_ in ((410, -.10), (672, .12)): K.lapis(banyak(E(x, 860, 84, 118, r_), E(x + 14 * (1 if r_ > 0 else -1) * -1, 1010, 66, 86, r_), E(x, 940, 70, 110, r_)), kertas('#6b4c34', .09, .1), by=12, bl=12); K.lapis(banyak(E(x, 862, 66, 98, r_), E(x, 1000, 50, 68, r_), E(x, 940, 54, 90, r_)), kertas('#8c6a49', .1, .12), by=2, bl=3, ba=.3, tepi=.15); K.lapis(banyak(G(24, (x - 74, 900), (x - 30, 840, x - 6, 822, x, 796)), G(24, (x + 74, 900), (x + 30, 840, x + 6, 822, x, 796))), kertas('#3b2b22', .08, .08), by=8, bl=8)
    o['sandal'] = K.jadi((540, 940))
    K = Sprite(); K.lapis(P(('M', 420, 950), ('C', 520, 936, 600, 940, 690, 962), ('L', 690, 976), ('C', 600, 962, 520, 960, 420, 968), ('Z',)), kertas('#aeb4b4', .05, .06), by=5, bl=5, tepi=.5, dalam=0); o['g_atas'] = K.jadi((420, 960)); K = Sprite(); K.lapis(P(('M', 420, 972), ('C', 520, 972, 600, 976, 690, 984), ('L', 690, 998), ('C', 600, 996, 520, 994, 420, 988), ('Z',)), kertas('#868d8d', .05, .06), by=5, bl=5, tepi=.4, dalam=0); o['g_bawah'] = K.jadi((420, 980))
    K = Sprite(); K.lapis(P(('M', 512, 986), ('C', 520, 944, 566, 942, 576, 984), ('C', 562, 964, 530, 966, 512, 986), ('Z',)), kertas('#cdbf98', .04), by=4, bl=4, ba=.5, tepi=.6, dalam=0, kasar=.3); K.datar(poli((536, 950), (556, 948), (550, 960)), kertas('#2f8a5c')); o['kuku'] = K.jadi((545, 968))
    K = Sprite(); K.lapis(lambda c: (c.set_line_width(20), c.arc(676, 960, 46, -1.5, 1.5), c.stroke()), kertas('#d8cfba', .05), by=6, bl=7); K.lapis(P(('M', 420, 880), ('L', 672, 880), ('C', 668, 1010, 640, 1072, 546, 1076), ('C', 452, 1072, 424, 1010, 420, 880), ('Z',)), pola(kawung(52), '#e0d8c4', '#7f9a94'), by=12, bl=14); K.lapis(E(546, 882, 126, 26), kertas('#cfc6b0'), by=3, bl=4, ba=.4); K.datar(E(546, 886, 108, 18), kertas('#6b3d22')); o['cangkir'] = K.jadi((546, 1070))
    K = Sprite(); K.datar(E(540, 960, 5, 5), kertas('#e9dcc0')); o['debu'] = K.jadi((540, 960)); return o
def debu(im, cam, t, n=14, seed=1, area=(60, 200, 960, 1400), v=26, alpha=.5):
    r = np.random.default_rng(seed)
    for i in range(n): x0, y0, ph, sk = r.uniform(area[0], area[0] + area[2]), r.uniform(0, area[3]), r.uniform(0, 9), r.uniform(.4, 1.25); y = area[1] + (y0 + v * sk * t) % area[3]; tempel(im, S['debu'], dx=x0 + 22 * math.sin(t * .6 + ph) - 540, dy=y - 960, sx=sk, cam=cam, alpha=alpha * (.55 + .45 * math.sin(t * 1.3 + ph)))
@sprite('engsel')
def _engsel(): K = Sprite(); K.lapis(poli((418, 862), (668, 858), (670, 906), (420, 910)), kertas('#767c7a', .07, .09), by=6, bl=7, ba=.6); K.datar(banyak(E(446, 886, 8, 8), E(642, 882, 8, 8), kotak(524, 868, 32, 32, 6)), kertas('#1f1c1a')); return dict(engsel=K.jadi((540, 880)))
# ---------------- dalam kamar belakang: pintu penuh garukan, lantai, sandal
@sprite('bg_dalam', 'lantai_dalam')
def _dalam():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#2a2622', .08, .06), ba=0, tepi=0, dalam=0); K.lapis(kotak(120, -60, 840, 2060), kertas('#1a1310', .07), by=0, ba=0, tepi=0); K.lapis(kotak(160, -60, 760, 2060), kertas(HJ, .08, .12), by=14, bl=18, dalam=.15)
    for x in (350, 540, 730): K.datar(G(5, (x, -60), (x, 2000)), kertas('#294d3c'), alpha=.85)
    r = np.random.default_rng(12); luka, inti, serat = [], [], []
    def gores(x, y, pj, a, w):                                  # satu bekas kuku: lancip di kedua ujung, cat hijau terkelupas sampai kayu, alur gelap di tengah
        n = 9; ts = np.linspace(0, 1, n); j = r.uniform(-1.2, 1.2, n).cumsum() * 1.3; cxs, cys = x + a * pj * ts + j, y + pj * ts; hw = w * np.sin(np.pi * np.clip(ts * .92 + .04, 0, 1)) ** .7 * r.uniform(.8, 1.2, n)
        luka.append(poli(*[(cxs[i] - hw[i], cys[i]) for i in range(n)], *[(cxs[i] + hw[i], cys[i]) for i in range(n - 1, -1, -1)])); q = hw * .34; g = -hw * .30
        inti.append(poli(*[(cxs[i] + g[i] - q[i], cys[i]) for i in range(1, n - 1)], *[(cxs[i] + g[i] + q[i], cys[i]) for i in range(n - 2, 0, -1)]))
    for _ in range(46):                                         # tiap garukan = 4 jari sejajar, turun, tidak rata
        x, y, a, pj, w = r.uniform(190, 800), r.uniform(40, 1560), r.normal(.0, .20), r.uniform(130, 340), r.uniform(4.2, 8.5)
        for j in range(4): gores(x + j * r.uniform(23, 31), y + (0, -26, -20, 14)[j] + r.uniform(-12, 12), pj * (.82, 1.06, 1.0, .74)[j] * r.uniform(.85, 1.1), a + r.normal(0, .025), w * r.uniform(.7, 1.15))
    K.datar(banyak(*luka), kertas('#9c8360', .16, .14), kasar=2.2); K.datar(banyak(*inti), kertas('#2c1c12', .1), kasar=1.4, alpha=.88); _lubang_kayu(K, 654, 520, 50, 60, '#b5874c')
    o = dict(bg_dalam=opak(K))
    K = Sprite(); K.lapis(kotak(-60, 60, 1200, 1900), kertas('#3a2b20', .08, .1), by=0, ba=0, tepi=0, dalam=0)
    for i in range(9): y = 60 + i * 120 + i * i * 9; K.lapis(poli((-80, y), (1160, y - 10), (1160, y + 118 + i * 18), (-80, y + 128 + i * 18)), kertas(KAYU[i % 4], .08, .17), by=6, bl=6, ba=.5, tepi=.12, dalam=.12)
    o['lantai_dalam'] = K.jadi((540, 60)); return o
@sprite('dinding_gelap', 'daun', 'daun_luar')
def _dobrak():
    o = {}; K = Sprite(); K.lapis(lambda c: (c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), c.rectangle(-60, -60, W + 120, H + 120), c.rectangle(262, 330, 556, 1190), c.fill()), kertas('#1b1815', .08, .08), by=0, ba=0, tepi=.15, dalam=0); K.lapis(lambda c: (c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), c.rectangle(226, 296, 628, 1240), c.rectangle(262, 330, 556, 1190), c.fill()), kertas('#241812', .08, .1), by=12, bl=14, ba=.6, tepi=.3, dalam=0); o['dinding_gelap'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(kotak(262, 330, 556, 1190), kertas(HJ, .08, .12), by=6, bl=8, dalam=.2); [K.datar(G(5, (x, 336), (x, 1514)), kertas('#294d3c'), alpha=.85) for x in (400, 540, 680)]; r = np.random.default_rng(4); L = []
    for _ in range(26):
        x, y, a = r.uniform(290, 700), r.uniform(380, 1250), r.normal(0, .2)
        for j in range(4): pj = r.uniform(90, 230); L.append(G(r.uniform(3, 5.5), (x + j * 23, y), (x + j * 23 + a * pj, y + pj)))
    K.datar(banyak(*L), kertas('#a78c66', .1), kasar=1.5); _lubang_kayu(K, 262 + 556 * .65, 330 + .33 * 1190, 44, 53, '#b5874c'); o['daun'] = K.jadi((262, 960))
    K = Sprite(); _pintu(K, 262, 330, 556, 1190); K.lapis(poli((744, 884), (842, 878), (844, 914), (746, 920)), kertas('#7f8583', .07, .08), by=5, bl=6); K.datar(banyak(E(764, 901, 6, 6), E(796, 899, 6, 6)), kertas('#2a2422')); o['daun_luar'] = K.jadi((262, 960)); return o   # sisi lorong: sama dengan pintu di lorong, engsel gembok ikut terlepas
# ---------------- dinding foto keluarga
def _foto(daftar, w=300, h=372, skala=.44, dagu=(540, 1090)):
    K = Sprite(); x0, y0 = 540 - w / 2, 960 - h / 2; K.lapis(kotak(x0 - 34, y0 - 34, w + 68, h + 68), kertas('#4b2f1f', .07, .14), by=12, bl=14); K.lapis(kotak(x0 - 12, y0 - 12, w + 24, h + 24), kertas('#d8cdb2', .05), by=3, bl=4, ba=.5); K.datar(kotak(x0, y0, w, h), kertas('#8c7a5c', .06), kasar=1); ms = topeng(kotak(x0, y0, w, h), 1)
    if daftar:
        C = np.zeros((H, W, 3), np.uint8); A = np.zeros((H, W, 3), np.uint8); c = (1, 540, 960, 540, 960)
        for sp, p in daftar: cc = di(c, p, dagu, skala); tempel(C, S[sp], cam=cc); tempel(A, dict(im=np.repeat(S[sp]['im'][:, :, 3:], 4, 2), x=S[sp]['x'], y=S[sp]['y'], p=S[sp]['p']), cam=cc)
        C = rona('#d9bf94', .18, .95)(C.astype(np.float32)) / 255 * 1.6; a = A[:, :, 0].astype(np.float32) / 255 * ms; K._atas(C * ms[..., None], a) if 0 else None; K.C = K.C * (1 - a[..., None]) + C * ms[..., None]; K.A = np.maximum(K.A, a)
    return K.jadi((540, 960 - h / 2 - 60))
@sprite('bg_foto', 'foto_nenek', 'foto_rara', 'foto_paman', 'foto_kakek', 'kalender', 'bekas')
def _foto2():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#4a5247', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, ['#59645a', '#525d53', '#5f6a60', '#4d584e'], n=9); o = dict(bg_foto=opak(K)); n, r, k, b = (334, 930), (642, 1080), (540, 1015), None
    o['foto_nenek'] = _foto([(q, n) for q in ('n_badan', 'n_kepala', 'n_pki', 'n_pka', 'n_ms')], skala=.42, dagu=(540, 1050)); o['foto_rara'] = _foto([(q, r) for q in ('r_badan', 'r_rambut', 'r_wajah', 'r_pki', 'r_pka', 'r_alis', 'r_poni', 'r_ms')], skala=.46, dagu=(540, 1060))
    o['foto_paman'] = _foto([('pm_' + q, k) for q in ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0')], skala=.40, dagu=(540, 1050)); o['foto_kakek'] = _foto([('kk_' + q, k) for q in ('badan', 'kepala', 'pki', 'pka', 'alis', 'm0')], skala=.40, dagu=(540, 1050))
    K = Sprite(); K.lapis(kotak(506 - 34 - 122, 960 - 186 - 34, 368 + 12, 440), kertas('#77826f', .06, .05), by=0, ba=0, tepi=0, dalam=.1); K.lapis(E(540, 700, 9, 9), kertas('#8f9391'), by=5, bl=5); o['bekas'] = K.jadi((540, 700))
    K = Sprite(); K.lapis(kotak(330, 640, 420, 560), kertas('#e4dac0', .05, .03), by=14, bl=16); K.lapis(kotak(330, 640, 420, 170), kertas('#8a3a33', .06, .05), by=4, bl=5, ba=.4); K.datar(tulis('BANDUNG', 540, 690, 48), kertas('#e9dfc6'), kasar=.5); K.datar(tulis('1996', 540, 762, 76), kertas('#e9dfc6'), kasar=.5)
    for j in range(5):
        for i in range(7): K.datar(kotak(362 + i * 52, 850 + j * 64, 40, 44, 5), kertas('#b9ab8c' if i else '#b06a5e', .06), kasar=.6, alpha=.85)
    K.datar(lambda c: (c.set_line_width(7), c.arc(362 + 4 * 52 + 20, 850 + 2 * 64 + 22, 36, .3, 6.2), c.stroke()), kertas('#8a3a33')); o['kalender'] = K.jadi((540, 640)); return o
# ---------------- ruang makan pagi: di sela Nenek & Rara tampak pintu hijau
@sprite('bg_makan', 'meja')
def _makan():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#66705f', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, ['#6c7767', '#657060', '#727d6d', '#606b5b'], n=9, y1=1500)
    K.lapis(poli((372, 300), (716, 300), (716, 1330), (372, 1330)), kertas('#3d2a1e', .07, .12), by=12, bl=14); K.lapis(kotak(396, 324, 296, 1010), kertas('#221d19', .06), by=0, ba=0, tepi=0, dalam=.3); K.lapis(poli((396, 324), (452, 430), (452, 1040), (396, 1334)), kertas('#454b42', .06, .05), by=3, bl=4, ba=.4); K.lapis(poli((692, 324), (636, 430), (636, 1040), (692, 1334)), kertas('#3a4038', .06, .05), by=3, bl=4, ba=.4); K.lapis(poli((452, 1040), (636, 1040), (692, 1334), (396, 1334)), kertas('#463224', .08, .1), by=0, ba=0, tepi=.1)
    K.lapis(poli((40, 230), (292, 224), (296, 640), (36, 646)), kertas('#5b3a2a', .06, .12), by=14, bl=16); K.lapis(poli((66, 256), (268, 250), (272, 614), (62, 620)), kertas('#cfd6c6', .05), by=0, ba=0, tepi=0, dalam=.1); K.lapis(banyak(G(16, (166, 252), (168, 618)), G(16, (64, 436), (270, 432))), kertas('#5b3a2a', .06, .12), by=6, bl=7)
    o = dict(bg_makan=opak(K)); K = Sprite(); K.lapis(P(('M', -80, 1420), ('C', 200, 1402, 420, 1418, 620, 1408), ('C', 820, 1400, 980, 1414, 1160, 1404), ('L', 1160, 2040), ('L', -80, 2040), ('Z',)), pola(megamendung(170), '#8f3f3a', '#c08d6d'), by=-14, bl=20, tepi=.4); K.lapis(poli((-80, 1770), (1160, 1756), (1160, 2060), (-80, 2060)), kertas('#5e2a28', .07, .08), by=10, bl=12, ba=.4); o['meja'] = K.jadi((540, 1420)); return o
# ---------------- PANGGUNG RADIO (penutup semua video): cerita tadi ternyata dimainkan di panggung kertas di meja siaran Ratih
PANG = (300, 470, 480, 853)                                     # x, y, lebar, tinggi lubang panggung (9:16)
@sprite('bg_radio', 'panggung', 'tirai_ki', 'tirai_ka', 'mik', 'radio')
def _radio():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#1f2227', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, ['#262b31', '#22262c', '#2b3037', '#20242a'], n=9, y1=1400); K.lapis(kotak(702, 150, 300, 118, 14), kertas('#3a1512', .06), by=12, bl=14); K.lapis(tulis('ON AIR', 852, 210, 62), kertas('#ff8a5c', .03), ba=0, tepi=.3, dalam=0, kasar=.4)
    K.lapis(poli((-60, 1352), (1140, 1336), (1140, 2010), (-60, 2010)), kertas('#5a3d29', .08, .16), by=-20, bl=26, ba=.7); K.lapis(poli((-60, 1352), (1140, 1336), (1140, 1392), (-60, 1408)), kertas('#6c4b33', .08, .16), by=6, bl=8, ba=.5); o = dict(bg_radio=opak(K)); x, y, w, h = PANG
    K = Sprite(); g = lambda c: (c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), c.rectangle(x - 78, y - 60, w + 156, h + 140), c.rectangle(x, y, w, h), c.fill()); K.lapis(g, kertas('#7a3b33', .08, .12), by=20, bl=24, ba=.75); K.lapis(lambda c: (c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), c.rectangle(x - 22, y - 20, w + 44, h + 40), c.rectangle(x, y, w, h), c.fill()), kertas('#c39a5c', .07, .1), by=6, bl=7, ba=.5, tepi=.5)
    K.lapis(P(('M', x - 120, y - 40), ('L', 540, y - 190), ('L', x + w + 120, y - 40), ('Z',)), kertas('#8a453b', .08, .12), by=14, bl=16, ba=.6); K.lapis(tulis('101,3', 540, y - 88, 58), kertas('#e9d6a8', .05), by=4, bl=4, ba=.5, kasar=.5)
    gig = [('M', x, y)] + sum([[('L', x + w * i / 6, y), ('C', x + w * (i + .1) / 6, y + 74, x + w * (i + .9) / 6, y + 74, x + w * (i + 1) / 6, y)] for i in range(6)], []) + [('L', x, y - 6), ('Z',)]; K.lapis(P(*gig), pola(parang(46), '#7a2b30', '#a96a4c'), by=10, bl=12, ba=.6); o['panggung'] = K.jadi((540, y + h))
    for nm, x0, s in (('tirai_ki', x, 1), ('tirai_ka', x + w, -1)):
        K = Sprite()
        for i in range(5): a = x0 + s * i * w / 10; K.lapis(P(('M', a, y - 4), ('L', a + s * w / 10 * 1.12, y - 4), ('C', a + s * w / 10 * 1.2, y + h * .5, a + s * w / 10 * .95, y + h * .8, a + s * w / 10 * 1.1, y + h + 4), ('L', a, y + h + 4), ('Z',)), pola(parang(46), ('#6d262b', '#7d3034')[i % 2], '#9a5a42'), by=5 * s, bl=7, ba=.5, dalam=.2)
        o[nm] = K.jadi((x0, y))
    K = Sprite(); K.lapis(poli((196, 1560), (232, 1560), (226, 1180), (202, 1180)), kertas('#33363b', .06, .05), by=8, bl=9); K.lapis(E(214, 1566, 112, 26), kertas('#2a2d31'), by=8, bl=9); K.lapis(kotak(138, 900, 152, 286, 76), kertas('#8f948f', .07, .05), by=14, bl=16, tepi=.5)
    for i in range(7): K.datar(G(5, (152, 960 + i * 28), (276, 960 + i * 28)), kertas('#4a4f4e'), alpha=.85)
    K.lapis(kotak(130, 1044, 168, 34, 8), kertas('#5b2a28', .06), by=4, bl=5, ba=.5); o['mik'] = K.jadi((214, 1566))
    K = Sprite(); K.lapis(kotak(764, 1236, 296, 238, 22), kertas('#7b5230', .08, .14), by=14, bl=16); K.lapis(kotak(782, 1254, 150, 200, 10), kertas('#c8b084', .06, .05), by=3, bl=4, ba=.5)
    for i in range(8): K.datar(G(4, (792, 1274 + i * 23), (922, 1274 + i * 23)), kertas('#6e4b2c'), alpha=.85)
    K.lapis(E(994, 1306, 40, 40), kertas('#efdca0', .04), by=4, bl=5, ba=.5, tepi=.5); K.datar(G(5, (994, 1306), (1016, 1282)), kertas('#8a2f2a')); K.lapis(E(972, 1414, 20, 20), kertas('#2b2019'), by=4, bl=4); K.lapis(E(1022, 1414, 20, 20), kertas('#2b2019'), by=4, bl=4); o['radio'] = K.jadi((912, 1474)); return o
JT = ((112, 15.5, 5), (138, 16.5, 3), (128, 16, -2), (94, 14, -6))
@sprite('jt0', 'jt1', 'jt2', 'jt3')
def _jari_tirai():
    """empat jari pucat berkuku patah (tangan yang sama dengan di kolong) yang menyibak tirai dari celahnya"""
    o = {}
    for i, (L, b, lk) in enumerate(((112, 15.5, 5), (138, 16.5, 3), (128, 16, -2), (94, 14, -6))):
        K = Sprite(); x0, y = 360, 960; xe = x0 + 160 + L; K.lapis(P(('M', x0, y - b), ('C', x0 + 90, y - b - 2, xe - 70, y - b - 2 + lk * .3, xe - 22, y - b * .82 + lk), ('C', xe + 4, y - b * .6 + lk, xe + 4, y + b * .75 + lk, xe - 22, y + b * .86 + lk), ('C', xe - 70, y + b + 2 + lk * .3, x0 + 90, y + b + 2, x0, y + b), ('Z',)), kertas('#b7ae9a', .07, .05), by=9, bl=9, ba=.8, dalam=.3, tepi=.5)
        for q in (.30, .64): xs = x0 + 160 + L * q; K.datar(banyak(*[G(1.8, (xs + d, y - b * .6 + lk * q), (xs + d + 3, y - 3 + lk * q, xs + d + 3, y + 3 + lk * q, xs + d, y + b * .6 + lk * q)) for d in (-5, 1, 7)]), kertas('#5e564a'), alpha=.6)
        K.lapis(poli((xe - 32, y - b * .54 + lk), (xe - 7, y - b * .52 + lk), (xe + 7, y - b * .18 + lk), (xe - 2, y + 1 + lk), (xe + 10, y + b * .24 + lk), (xe - 5, y + b * .54 + lk), (xe - 32, y + b * .52 + lk)), kertas('#c9bb98', .05), by=2, bl=2, ba=.4, tepi=.3); K.datar(poli((xe - 32, y - b * .46 + lk), (xe - 23, y - b * .48 + lk), (xe - 20, y + b * .34 + lk), (xe - 31, y + b * .45 + lk)), kertas('#2f8a5c'), alpha=.9); o[f'jt{i}'] = K.jadi((x0 + 160, y))
    return o
@sprite('jw0', 'jw1', 'jw2', 'jw3')
def _jari_tirai_utuh():
    """empat jari pucat berkuku utuh tanpa cat hijau yang menyibak tirai dari celahnya"""
    o = {}
    for i, (L, b, lk) in enumerate(((112, 15.5, 5), (138, 16.5, 3), (128, 16, -2), (94, 14, -6))):
        K = Sprite(); x0, y = 360, 960; xe = x0 + 160 + L; K.lapis(P(('M', x0, y - b), ('C', x0 + 90, y - b - 2, xe - 70, y - b - 2 + lk * .3, xe - 22, y - b * .82 + lk), ('C', xe + 4, y - b * .6 + lk, xe + 4, y + b * .75 + lk, xe - 22, y + b * .86 + lk), ('C', xe - 70, y + b + 2 + lk * .3, x0 + 90, y + b + 2, x0, y + b), ('Z',)), kertas('#b7ae9a', .07, .05), by=9, bl=9, ba=.8, dalam=.3, tepi=.5)
        for q in (.30, .64): xs = x0 + 160 + L * q; K.datar(banyak(*[G(1.8, (xs + d, y - b * .6 + lk * q), (xs + d + 3, y - 3 + lk * q, xs + d + 3, y + 3 + lk * q, xs + d, y + b * .6 + lk * q)) for d in (-5, 1, 7)]), kertas('#5e564a'), alpha=.6)
        K.lapis(poli((xe - 32, y - b * .54 + lk), (xe - 8, y - b * .52 + lk), (xe + 5, y - b * .26 + lk), (xe + 8, y + lk), (xe + 5, y + b * .28 + lk), (xe - 8, y + b * .54 + lk), (xe - 32, y + b * .52 + lk)), kertas('#c9bb98', .05), by=2, bl=2, ba=.4, tepi=.3); o[f'jw{i}'] = K.jadi((x0 + 160, y))
    return o
def panggung_radio(isi, u, t=0, tutup=0.0, intip=0.0, redup=.92, tk='tk', wajah=None):
    """isi = bingkai cerita yang SUDAH jadi (H,W,3 uint8). u 0..1 = kamera mundur dari panggung sepenuh layar ke meja radio; tutup = tirai; intip = jari pucat di celah tirai"""
    x, y, w, h = PANG; e = eio(u); z = math.exp(campur(math.log(W / w), 0, e)) * (1 + .013 * max(0, u - .55)); cx, cy = campur(x + w / 2, 540, e), campur(y + h / 2, 960, e); cam = (z, cx, cy, 540, 960); im = np.zeros((H, W, 3), np.uint8); tempel(im, S['bg_radio'], cam=cam)
    def depan(d, isi_=False):
        tr = lambda q, k=0: tempel(d, S[q], sx=.10 + .93 * eio(tutup) - k, sy=1, cam=cam) if tutup > 0 else None; ce = eio(intip) if intip > 0 else 0
        lb = eio((intip - .75) / .9) * 62 if wajah and intip > 0 else 0
        if ce > 0: (xa, ya), (xb, yb) = layar(cam, x + w * .5 - 46 - lb * .3, y), layar(cam, x + w * .5 + 14 + lb, y + h); d[int(ya):int(yb), int(xa):int(xb)] = (9, 7, 6)
        if wajah and isi_ and lb > 1: wajah(d, cam, x + w * .5 + lb * .35, y + h * .47, lb / 62)   # sepasang mata bolong mengintip dari celah tirai
        tr('tirai_ka', .23 * (eio((intip - .75) / .9) if wajah and intip > 0 else 0))
        if intip > 0:                                          # jari muncul satu per satu dari celah, tertutup tirai kiri
            for i in (3, 2, 1, 0): e_ = keluar((intip - (.0, .10, .22, .36)[i]) / .7); tempel(d, S[f'{"jw" if tk == "tw" else "jt"}{i}'], dx=x + w * .5 - 8 - 520 - (1 - e_) * (JT[i][0] + 40) + (eio((intip - .75) / .9) * 30 if wajah else 0), dy=y + h * .47 + i * 35 - 960, rot=.03 * (i - 1.5) + .02 * halus(t, 2.2, i), cam=cam)
        tr('tirai_ki', .115 * ce); tempel(d, S['panggung'], cam=cam); tempel(d, S['mik'], rot=.004 * halus(t, 1.1), cam=cam); tempel(d, S['radio'], cam=cam)
    depan(im, True); lx, ly = layar(cam, 540, 830); ax, ay = layar(cam, 852, 210); rx, ry = layar(cam, 994, 1306); g = cahaya(im, t, [(lx, ly, 620 * z, 1.05 * lampu(t), HANGAT), (ax, ay, 260 * z, .55, (.35, .5, 1.2)), (rx, ry, 170 * z, .5 * lampu(t, 3), HANGAT)], biru=.85, jenuh=.62)
    M = np.float32([[z * w / W, 0, 540 + (x - cx) * z], [0, z * h / H, 960 + (y - cy) * z]]); q = cv2.warpAffine(isi, M, (W, H), flags=cv2.INTER_AREA if z * w / W < .7 else cv2.INTER_LINEAR); v = cv2.warpAffine(np.full((H, W, 3), 255, np.uint8), M, (W, H)); hitam = im * 0; tempel_hitam(v, depan)
    q = cv2.convertScaleAbs(q, alpha=campur(1, redup, e)); return cv2.add(cv2.multiply(g, 255 - v, scale=1 / 255), cv2.multiply(q, v, scale=1 / 255))
def tempel_hitam(v, gambar):                                    # benda di depan panggung melubangi topeng
    global tempel; asli = tempel; import pemeran
    def hitam(dst, sp, **k): s2 = sp.setdefault('_k', dict(im=np.dstack([np.zeros_like(sp['im'][:, :, :3]), sp['im'][:, :, 3]]), x=sp['x'], y=sp['y'], p=sp['p'])); asli(dst, s2, **k)
    tempel = pemeran.tempel = hitam
    try: gambar(v)
    finally: tempel = pemeran.tempel = asli
