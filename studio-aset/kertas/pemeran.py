"""PEMERAN & BENDA gaya kertas (tetap sama di semua video): Rara, Nenek, pria dewasa (Paman/Bapak/Om), Kakek + versi hantunya, tangan, benda kecil.
Cara pakai: rara(im, cam, xy, s, t, lirik, m) — xy = titik dagu di dunia, m = bukaan mulut 0..1, lirik = arah mata (x, y) px."""
from kertas import *
KN, KR = '#a9785a', '#c08c66'
# ---------------------------------------------------------------- Nenek (poros dagu 334,930)
@sprite('n_badan', 'n_kepala', 'n_m0', 'n_m1', 'n_ms', 'n_pki', 'n_pka', 'n_kki', 'n_kka', 'n_air')
def _nenek():
    o = {}; K = Sprite(); K.lapis(P(('M', 40, 1500), ('C', 46, 1140, 150, 1010, 300, 985), ('C', 470, 1005, 592, 1120, 626, 1500), ('Z',)), pola(parang(76), '#5c2430', '#93594a'), by=16, bl=20)
    K.lapis(poli((272, 860), (392, 860), (402, 1040), (332, 1090), (262, 1040)), kertas('#8f6248'), by=8, bl=10)
    K.lapis(P(('M', 300, 985), ('L', 338, 1130), ('L', 384, 985), ('L', 430, 1010), ('L', 344, 1240), ('L', 250, 1010), ('Z',)), kertas('#c9ab74', .05), by=5, bl=6); o['n_badan'] = K.jadi((330, 1330))
    K = Sprite(); K.lapis(banyak(E(410, 470, 74, 60, .3)), kertas('#cfc9bb', .07, .05), by=10, bl=12)
    K.lapis(P(('M', 182, 690), ('C', 176, 560, 250, 500, 336, 500), ('C', 424, 500, 496, 560, 490, 694), ('C', 486, 800, 440, 905, 336, 936), ('C', 236, 908, 188, 800, 182, 690), ('Z',)), kertas(KN, .06, .03), by=14, bl=16, dalam=.34)
    K.lapis(P(('M', 172, 690), ('C', 150, 520, 240, 452, 338, 452), ('C', 440, 452, 522, 520, 500, 694), ('C', 478, 600, 430, 560, 340, 566), ('C', 250, 560, 200, 604, 172, 690), ('Z',)), kertas('#ddd8cc', .07, .06), by=9, bl=9)
    for a in ((210, 640, 250, 560, 320, 540), (462, 640, 426, 566, 352, 540)): K.datar(G(5, (a[0], a[1]), (a[2], a[3], a[4], a[5], a[4], a[5])), kertas('#b3ada0'))
    for cx in (262, 412): K.datar(E(cx, 722, 57, 54), kertas('#7a4f45', .05), alpha=.55); K.lapis(E(cx, 716, 37, 34), kertas('#efe8d6', .035), by=5, bl=5, ba=.6, tepi=.25, dalam=.3)
    for y, l in ((602, 120), (630, 136)): K.datar(G(5, (336 - l / 2, y + 6), (336 - l / 4, y - 6, 336 + l / 4, y - 6, 336 + l / 2, y + 6)), kertas('#7d5440'), alpha=.8)
    K.lapis(P(('M', 330, 730), ('C', 318, 780, 300, 800, 312, 816), ('C', 326, 826, 350, 826, 362, 814), ('C', 370, 800, 352, 780, 346, 730), ('Z',)), kertas('#9a6a4f'), by=5, bl=6, ba=.5, dalam=.1)
    for s in (-1, 1): K.datar(G(5, (336 + s * 44, 800), (336 + s * 70, 826, 336 + s * 74, 850, 336 + s * 66, 880)), kertas('#7d5440'), alpha=.8); K.datar(G(4, (336 + s * 50, 762), (336 + s * 80, 776, 336 + s * 100, 772, 336 + s * 112, 760)), kertas('#7d5440'), alpha=.7)
    o['n_kepala'] = K.jadi((334, 930))
    K = Sprite(); K.datar(G(7, (286, 868), (312, 858, 362, 858, 388, 868)), kertas('#4d2a26')); o['n_m0'] = K.jadi((336, 864))
    K = Sprite(); K.lapis(E(336, 868, 32, 21), kertas('#7a4038'), by=3, bl=3, ba=.4, tepi=.2, dalam=0, kasar=.5); K.datar(E(336, 869, 25, 15), kertas('#1c0a0c')); o['n_m1'] = K.jadi((336, 858))
    K = Sprite(); K.datar(G(7, (280, 856), (306, 878, 366, 878, 394, 854)), kertas('#4d2a26')); o['n_ms'] = K.jadi((336, 866))
    for k, cx in (('n_pki', 262), ('n_pka', 412)): K = Sprite(); K.datar(E(cx, 716, 10.5, 10.5), kertas('#120d10', .03), kasar=.4); o[k] = K.jadi((cx, 716))
    for k, cx in (('n_kki', 262), ('n_kka', 412)): K = Sprite(); K.lapis(P(('M', cx - 43, 672), ('L', cx + 43, 672), ('L', cx + 41, 706), ('C', cx + 20, 716, cx - 20, 716, cx - 41, 706), ('Z',)), kertas('#9d6e52', .06), by=5, bl=5, ba=.5); o[k] = K.jadi((cx, 672))
    K = Sprite(); K.lapis(P(('M', 270, 762), ('C', 256, 796, 254, 812, 270, 816), ('C', 286, 812, 284, 796, 270, 762), ('Z',)), kertas('#cfe2e6', .03), by=3, bl=4, ba=.35, tepi=.7, dalam=0, kasar=.3); o['n_air'] = K.jadi((270, 762)); return o
def _puter(p, q, rot): c, s = math.cos(rot), math.sin(rot); return p[0] + c * (q[0] - p[0]) - s * (q[1] - p[1]) - q[0], p[1] + s * (q[0] - p[0]) + c * (q[1] - p[1]) - q[1]
def air_mata(im, c, air, dagu, mata, r, dy):
    """tetes air mata turun pelan dari dua mata; air = detik sejak mulai menangis (None = tidak)"""
    if air is None: return
    for (cx, cy), w in zip(mata, (0, .9)):
        u = (air - w) / 1.9
        if u > 0: v = u % 1.7; ox, oy = _puter(dagu, (cx, cy), r); e = eio(v); tempel(im, S['n_air'], dx=ox + cx - 270 + (dagu[0] - cx) * .20 * e, dy=oy + dy + cy - 768 + 92 * e, sx=.72, alpha=min(1, 4 * v) * (1 - eio((v - .85) / .45)), cam=c)
def nenek(im, cam, xy=(334, 930), s=1.0, t=0, lirik=(0, 0), m=0, rot=0, tutup=0.0, melek=False, melotot=0.0, senyum=False, badan=True, air=None):
    c = di(cam, (334, 930), xy, s); nf = 1 + .006 * math.sin(t * 1.9)
    if badan: tempel(im, S['n_badan'], sx=1, sy=nf, cam=c)
    r = rot + .011 * halus(t, 1.1, 3); dy = -(nf - 1) * 330 - 3 * m; k = dict(rot=r, dy=dy, cam=c, p=(334, 930)); tempel(im, S['n_kepala'], **k); b = (0 if melek else kedip(t, 1, 3.1))
    for q, cx in (('n_pki', 262), ('n_pka', 412)): ox, oy = _puter((334, 930), (cx, 716), r); tempel(im, S[q], dx=ox + max(-22, min(22, lirik[0])), dy=oy + dy + max(-18, min(20, lirik[1])), sx=1 - .28 * melotot, cam=c)
    for q, cx in (('n_kki', 262), ('n_kka', 412)): ox, oy = _puter((334, 930), (cx, 672), r); tempel(im, S[q], rot=r, dx=ox, dy=oy + dy, sx=1, sy=max(.12, 1.0 - .75 * melotot + 1.02 * max(b, tutup)), cam=c)
    ox, oy = _puter((334, 930), (336, 862), r)
    if m > .07: tempel(im, S['n_m1'], rot=r, dx=ox, dy=oy + dy, sx=.78 + .26 * m, sy=.3 + .95 * m, cam=c)
    else: tempel(im, S['n_ms' if senyum else 'n_m0'], rot=r, dx=ox, dy=oy + dy, cam=c)
    if air is not None:
        for q, (cx, w) in enumerate(((262, 0), (412, .7))):
            u = (air - w) / 1.5
            if u > 0: v = u % 1.6; ox, oy = _puter((334, 930), (cx, 762), r); tempel(im, S['n_air'], dx=ox + cx - 270, dy=oy + dy - 8 + 120 * eio(v), sx=.8, alpha=min(1, 4 * v) * (1 - eio((v - .8) / .5)), cam=c)
# ---------------------------------------------------------------- Rara (poros dagu 642,1080)
@sprite('r_badan', 'r_rambut', 'r_wajah', 'r_pki', 'r_pka', 'r_kki', 'r_kka', 'r_alis', 'r_poni', 'r_m0', 'r_m1', 'r_ms')
def _rara():
    o = {}; K = Sprite(); K.lapis(P(('M', 380, 1560), ('C', 392, 1240, 470, 1140, 640, 1120), ('C', 810, 1140, 888, 1240, 902, 1560), ('Z',)), pola(kawung(70), '#b98a3a', '#8a6428'), by=18, bl=22)
    K.lapis(poli((592, 1020), (692, 1020), (700, 1150), (642, 1186), (584, 1150)), kertas('#a87553'), by=8, bl=10)
    for s in (-1, 1): X = lambda v: 642 + s * v; K.lapis(P(('M', X(82), 1128), ('C', X(52), 1190, X(22), 1196, 642, 1186), ('L', X(32), 1238), ('C', X(82), 1220, X(112), 1180, X(114), 1146), ('Z',)), kertas('#e0d0aa'), by=6, bl=7)
    o['r_badan'] = K.jadi((642, 1400))
    K = Sprite(); K.lapis(P(('M', 440, 840), ('C', 420, 1010, 440, 1110, 470, 1130), ('C', 520, 1140, 540, 1090, 540, 1060), ('L', 744, 1060), ('C', 744, 1090, 764, 1140, 814, 1130), ('C', 844, 1110, 864, 1010, 844, 840), ('Z',)), kertas('#231a1d', .12, .12), by=14, bl=16); o['r_rambut'] = K.jadi((642, 1050))
    K = Sprite(); K.lapis(P(('M', 470, 850), ('C', 464, 720, 540, 650, 642, 650), ('C', 744, 650, 820, 720, 814, 852), ('C', 812, 980, 744, 1082, 642, 1090), ('C', 540, 1082, 472, 980, 470, 850), ('Z',)), kertas(KR, .055, .03), by=14, bl=16, dalam=.30)
    for cx in (566, 718): K.datar(E(cx, 878, 70, 74), kertas('#8a5a62', .05), alpha=.55); K.lapis(E(cx, 872, 50, 54), kertas('#efe8d6', .035), by=5, bl=5, ba=.6, tepi=.25, dalam=.3, kasar=.6)
    K.lapis(P(('M', 636, 890), ('C', 628, 930, 616, 946, 624, 956), ('C', 636, 964, 652, 964, 662, 955), ('C', 668, 945, 654, 930, 650, 890), ('Z',)), kertas('#ad7a57'), by=4, bl=5, ba=.45, dalam=.05); o['r_wajah'] = K.jadi((642, 1080))
    for k, cx in (('r_pki', 566), ('r_pka', 718)): K = Sprite(); K.datar(E(cx, 874, 12, 12), kertas('#120d10', .03), kasar=.4); o[k] = K.jadi((cx, 874))
    for k, cx in (('r_kki', 566), ('r_kka', 718)): K = Sprite(); K.lapis(P(('M', cx - 54, 812), ('C', cx - 30, 800, cx + 30, 800, cx + 54, 812), ('L', cx + 54, 872), ('C', cx + 40, 926, cx - 40, 926, cx - 54, 872), ('Z',)), kertas('#b07d59', .06), by=4, bl=5, ba=.5); o[k] = K.jadi((cx, 812))
    K = Sprite(); K.lapis(banyak(G(9, (520, 790), (545, 772, 585, 772, 606, 784)), G(9, (678, 784), (700, 772, 740, 772, 764, 790))), kertas('#241a1c'), by=3, bl=3, ba=.4, tepi=0, dalam=0); o['r_alis'] = K.jadi((642, 790))
    K = Sprite(); K.lapis(P(('M', 440, 900), ('C', 410, 690, 516, 596, 642, 596), ('C', 774, 596, 874, 690, 844, 900), ('C', 840, 836, 822, 790, 800, 762), ('L', 776, 806), ('L', 748, 746), ('L', 716, 800), ('L', 684, 742), ('L', 650, 796), ('L', 612, 742), ('L', 578, 800), ('L', 546, 748), ('L', 512, 806), ('C', 474, 800, 452, 840, 440, 900), ('Z',)), kertas('#2b2024', .12, .14), by=11, bl=11)
    for a in ((642, 600, 638, 660, 640, 734), (560, 628, 540, 680, 548, 730), (726, 628, 744, 680, 738, 728)): K.datar(G(4, (a[0], a[1]), (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#4a3a40'))
    K.lapis(banyak(P(('M', 806, 690), ('C', 850, 640, 900, 650, 884, 700), ('C', 876, 724, 840, 722, 806, 700), ('Z',)), P(('M', 806, 694), ('C', 780, 640, 730, 632, 740, 680), ('C', 746, 706, 780, 712, 806, 700), ('Z',)), E(808, 694, 17, 17)), kertas('#a3322f', .05), by=6, bl=7); o['r_poni'] = K.jadi((642, 1080))
    K = Sprite(); K.datar(G(7, (612, 1012), (630, 1008, 656, 1008, 674, 1012)), kertas('#5a2b2a')); o['r_m0'] = K.jadi((642, 1010))
    K = Sprite(); K.lapis(E(642, 1012, 30, 24), kertas('#7a3a35'), by=3, bl=3, ba=.4, tepi=.2, dalam=0, kasar=.5); K.datar(E(642, 1013, 24, 18), kertas('#1c0a0c')); K.datar(poli((624, 998), (660, 998), (657, 1004), (627, 1004)), kertas('#e9e0cc'), kasar=.3); o['r_m1'] = K.jadi((642, 1000))
    K = Sprite(); K.datar(G(7, (604, 1002), (626, 1022, 660, 1022, 682, 1002)), kertas('#5a2b2a')); o['r_ms'] = K.jadi((642, 1010)); return o
@sprite('r_jatuh', 'r_poni_j')
def _rara_gantung():
    """kepala terbalik: rambut jatuh ke arah ubun-ubun (gravitasi), dahi terbuka"""
    o = {}; K = Sprite(); K.lapis(P(('M', 452, 900), ('C', 424, 770, 432, 640, 456, 520), ('L', 486, 440), ('L', 512, 516), ('L', 548, 408), ('L', 586, 510), ('L', 640, 392), ('L', 690, 512), ('L', 730, 414), ('L', 766, 514), ('L', 802, 446), ('L', 830, 524), ('C', 854, 640, 860, 770, 832, 900), ('Z',)), kertas('#231a1d', .12, .12), by=-14, bl=16); o['r_jatuh'] = K.jadi((642, 1050))
    K = Sprite(); K.lapis(P(('M', 452, 890), ('C', 446, 800, 476, 748, 524, 736), ('C', 590, 716, 694, 716, 760, 736), ('C', 808, 748, 838, 800, 832, 890), ('C', 862, 790, 866, 660, 834, 556), ('L', 806, 498), ('L', 776, 566), ('L', 738, 480), ('L', 696, 568), ('L', 644, 470), ('L', 592, 566), ('L', 552, 484), ('L', 512, 564), ('L', 482, 500), ('L', 452, 560), ('C', 418, 660, 422, 790, 452, 890), ('Z',)), kertas('#2b2024', .12, .14), by=-11, bl=11)
    for a in ((642, 720, 640, 640, 644, 520), (560, 730, 548, 650, 554, 530), (726, 730, 738, 650, 736, 530), (480, 790, 462, 690, 476, 560), (804, 790, 822, 690, 806, 560)): K.datar(G(4, (a[0], a[1]), (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#4a3a40'))
    K.lapis(banyak(P(('M', 806, 690), ('C', 850, 640, 900, 650, 884, 700), ('C', 876, 724, 840, 722, 806, 700), ('Z',)), P(('M', 806, 694), ('C', 780, 640, 730, 632, 740, 680), ('C', 746, 706, 780, 712, 806, 700), ('Z',)), E(808, 694, 17, 17)), kertas('#a3322f', .05), by=-6, bl=7); o['r_poni_j'] = K.jadi((642, 1080)); return o
RAPAT = [True]                                                  # rambut belakang menutup celah kecil di pelipis Rara (tembok tembus di sana). Cerita 5-7 mematikannya di adegan.py karena videonya sudah jadi: gambarnya harus tetap sama
def rara(im, cam, xy=(642, 1080), s=1.0, t=0, lirik=(0, 0), m=0, rot=0, alis=0, tutup=0.0, senyum=False, badan=True, gantung=False, air=None, rapat=None):
    c = di(cam, (642, 1080), xy, s); f = 1 + .007 * math.sin(t * 2.2 + 1)
    if badan: tempel(im, S['r_badan'], sx=1, sy=f, cam=c)
    r = rot - .012 + .013 * halus(t, 1.3); dy = -(f - 1) * 330 - 5 * m; k = dict(rot=r, dy=dy, cam=c, p=(642, 1080)); tempel(im, S['r_jatuh' if gantung else 'r_rambut'], **{**k, 'rot': (r + .02 * halus(t, 1.5, 5)) if gantung else r * .8 + .006 * halus(t, 1.7, 5)}); (RAPAT[0] if rapat is None else rapat) and not gantung and tempel(im, S['r_rambut'], **{**k, 'dy': dy - 84}); tempel(im, S['r_wajah'], **k); b = max(kedip(t + .9, 0, 2.9), tutup)
    for q, cx in (('r_pki', 566), ('r_pka', 718)): ox, oy = _puter((642, 1080), (cx, 874), r); tempel(im, S[q], dx=ox + max(-32, min(32, lirik[0])) + 2 * halus(t, .8, 7), dy=oy + dy + max(-30, min(32, lirik[1])), cam=c)
    if b > .02:
        for q, cx in (('r_kki', 566), ('r_kka', 718)): ox, oy = _puter((642, 1080), (cx, 812), r); tempel(im, S[q], rot=r, dx=ox, dy=oy + dy, sx=1, sy=b, cam=c)
    tempel(im, S['r_alis'], **{**k, 'dy': dy - 8 * alis - 3 * m}); tempel(im, S['r_poni_j' if gantung else 'r_poni'], **k); ox, oy = _puter((642, 1080), (642, 1008), r)
    if m > .07: tempel(im, S['r_m1'], rot=r, dx=ox, dy=oy + dy, sx=.72 + .28 * m, sy=.25 + .95 * m, cam=c)
    else: tempel(im, S['r_ms' if senyum else 'r_m0'], rot=r, dx=ox, dy=oy + dy, cam=c)
    air_mata(im, c, air, (642, 1080), ((566, 930), (718, 930)), r, dy)
# ---------------------------------------------------------------- pria dewasa (poros dagu 540,1015)
def _pria(n, kulit, gelap, baju, kerah, rambut, kumis, tua=False):
    o = {}; K = Sprite(); K.lapis(P(('M', 96, 1600), ('C', 104, 1270, 214, 1146, 420, 1094), ('L', 660, 1094), ('C', 866, 1146, 976, 1270, 984, 1600), ('Z',)), baju, by=18, bl=22); K.lapis(poli((466, 960), (614, 960), (628, 1112), (540, 1184), (452, 1112)), kertas(gelap), by=8, bl=10)
    K.datar(G(5, (540, 1190), (538, 1600)), kertas('#1d1713'), alpha=.6)
    for s in (-1, 1): X = lambda v: 540 + s * v; K.lapis(P(('M', X(96), 1080), ('L', X(0), 1190), ('L', X(56), 1262), ('L', X(168), 1118), ('Z',)), kerah, by=7, bl=8)
    o[n + '_badan'] = K.jadi((540, 1500))
    K = Sprite()
    for s in (-1, 1): K.lapis(E(540 + s * 172, 806, 32, 50, s * .12), kertas(gelap), by=7, bl=8); K.datar(E(540 + s * 174, 808, 15, 28, s * .12), kertas('#7a4e3a'), alpha=.6)
    K.lapis(P(('M', 372, 760), ('C', 364, 606, 440, 540, 540, 540), ('C', 640, 540, 716, 606, 708, 760), ('C', 706, 900, 640, 1004, 540, 1016), ('C', 440, 1004, 374, 900, 372, 760), ('Z',)), kertas(kulit, .06, .03), by=14, bl=16, dalam=.34)
    if rambut == 'klimis':
        K.lapis(P(('M', 360, 770), ('C', 326, 560, 430, 462, 556, 470), ('C', 700, 474, 756, 590, 720, 772), ('C', 712, 700, 700, 652, 664, 620), ('C', 600, 640, 512, 632, 452, 594), ('C', 402, 626, 378, 690, 360, 770), ('Z',)), kertas('#1d181b', .10, .2), by=10, bl=11)
        for a in ((456, 590, 500, 520, 570, 492), (520, 612, 580, 560, 650, 540), (600, 620, 650, 590, 694, 590)): K.datar(G(4, (a[0], a[1]), (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#4c434a'), alpha=.8)
    elif rambut == 'belah':
        K.lapis(P(('M', 360, 780), ('C', 330, 560, 440, 470, 540, 474), ('C', 660, 470, 752, 566, 720, 780), ('C', 712, 700, 690, 640, 628, 604), ('L', 540, 566), ('L', 470, 612), ('C', 402, 640, 376, 700, 360, 780), ('Z',)), kertas('#2a2220', .10, .16), by=10, bl=11)
    elif rambut == 'jabrik':                                    # 25 Des, Mas Danu: runcing-runcing ke atas, 90-an
        z = np.random.default_rng(6); q = [(540 + 186 * (1.0 if i % 2 else 1.24 + z.uniform(-.04, .06)) * math.cos(math.pi * (1.0 + i / 18)), 700 + 216 * (1.0 if i % 2 else 1.18 + z.uniform(-.04, .06)) * math.sin(math.pi * (1.0 + i / 18))) for i in range(19)]
        K.lapis(P(('M', 356, 790), *[('L', *x) for x in q], ('L', 724, 790), ('L', 700, 700), ('L', 668, 640), ('L', 640, 684), ('L', 604, 622), ('L', 570, 676), ('L', 534, 616), ('L', 498, 678), ('L', 462, 626), ('L', 430, 692), ('L', 392, 660), ('L', 378, 716), ('Z',)), kertas('#1f1a1c', .11, .16), by=10, bl=11)
        for a in ((470, 600, 450, 560, 440, 520), (540, 596, 540, 550, 544, 500), (616, 600, 634, 560, 648, 522)): K.datar(G(4, (a[0], a[1]), (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#453b40'), alpha=.8)
    else:                                                       # botak putih di samping
        for s in (-1, 1): X = lambda v: 540 + s * v; K.lapis(P(('M', X(172), 846), ('C', X(214), 760, X(206), 640, X(146), 588), ('C', X(156), 650, X(150), 700, X(162), 760), ('Z',)), kertas('#d9d5ca', .09, .06), by=7, bl=8)
        for x0 in (-30, 0, 34): K.datar(G(3, (540 + x0, 556), (546 + x0, 530, 560 + x0, 520, 574 + x0, 516)), kertas('#cfcabd'), alpha=.8)
    for cx in (462, 618): K.datar(E(cx, 776, 62, 50), kertas('#6d453a', .05), alpha=.5); K.lapis(E(cx, 770, 40, 33), kertas('#efe8d6', .035), by=5, bl=5, ba=.6, tepi=.25, dalam=.3, kasar=.6)
    K.lapis(P(('M', 530, 780), ('C', 516, 840, 494, 862, 508, 884), ('C', 526, 898, 556, 898, 574, 882), ('C', 584, 862, 562, 840, 550, 780), ('Z',)), kertas(gelap), by=5, bl=6, ba=.5, dalam=.1)
    if tua:
        for y, l in ((640, 150), (668, 170), (696, 130)): K.datar(G(5, (540 - l / 2, y + 6), (540 - l / 4, y - 6, 540 + l / 4, y - 6, 540 + l / 2, y + 6)), kertas(gelap), alpha=.85)
        for s in (-1, 1): K.datar(G(5, (540 + s * 52, 868), (540 + s * 90, 896, 540 + s * 96, 930, 540 + s * 84, 962)), kertas(gelap), alpha=.85); K.datar(G(4, (540 + s * 62, 816), (540 + s * 92, 830, 540 + s * 118, 826, 540 + s * 132, 810)), kertas(gelap), alpha=.8)
    else:
        for s in (-1, 1): K.datar(G(4, (540 + s * 58, 874), (540 + s * 84, 896, 540 + s * 88, 918, 540 + s * 80, 940)), kertas(gelap), alpha=.7)
    if kumis == 'tipis': K.lapis(P(('M', 466, 918), ('C', 496, 896, 528, 898, 540, 908), ('C', 552, 898, 584, 896, 614, 918), ('C', 584, 922, 556, 916, 540, 920), ('C', 524, 916, 496, 922, 466, 918), ('Z',)), kertas('#1d181b', .1), by=3, bl=3, ba=.4, tepi=.1, dalam=0)
    if kumis == 'putih': K.lapis(P(('M', 440, 936), ('C', 470, 890, 520, 886, 540, 902), ('C', 560, 886, 610, 890, 640, 936), ('C', 600, 940, 566, 926, 540, 930), ('C', 514, 926, 480, 940, 440, 936), ('Z',)), kertas('#ddd8cc', .1, .08), by=5, bl=6, ba=.5)
    o[n + '_kepala'] = K.jadi((540, 1015))
    for k, cx in ((n + '_pki', 462), (n + '_pka', 618)): K = Sprite(); K.datar(E(cx, 772, 11, 11), kertas('#120d10', .03), kasar=.4); o[k] = K.jadi((cx, 772))
    for k, cx in ((n + '_kki', 462), (n + '_kka', 618)): K = Sprite(); K.lapis(P(('M', cx - 46, 728), ('L', cx + 46, 728), ('L', cx + 44, 762), ('C', cx + 22, 772, cx - 22, 772, cx - 44, 762), ('Z',)), kertas(gelap, .06), by=5, bl=5, ba=.5); o[k] = K.jadi((cx, 728))
    K = Sprite(); w = '#d9d5ca' if tua else '#1d181b'; K.lapis(banyak(P(('M', 408, 722), ('C', 430, 694, 480, 692, 512, 716), ('C', 480, 712, 440, 716, 408, 722), ('Z',)), P(('M', 672, 722), ('C', 650, 694, 600, 692, 568, 716), ('C', 600, 712, 640, 716, 672, 722), ('Z',))), kertas(w, .1), by=4, bl=4, ba=.4, tepi=.1, dalam=0); o[n + '_alis'] = K.jadi((540, 712))
    K = Sprite(); K.datar(G(7, (496, 958), (524, 966, 566, 960, 590, 944)), kertas('#4d2a26')); o[n + '_m0'] = K.jadi((540, 956))
    K = Sprite(); K.lapis(E(540, 960, 36, 22), kertas('#6d3a33'), by=3, bl=3, ba=.4, tepi=.2, dalam=0, kasar=.5); K.datar(E(540, 961, 29, 16), kertas('#1c0a0c')); K.datar(poli((518, 948), (562, 948), (558, 954), (522, 954)), kertas('#e4dbc6'), kasar=.3); o[n + '_m1'] = K.jadi((540, 950)); return o
@sprite(*['pm_' + q for q in ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1')])
def _paman(): return _pria('pm', '#a87955', '#85593f', pola(lurik(34, .4), '#4a4038', '#2b2624'), kertas('#5a4e43'), 'klimis', 'tipis')
@sprite(*['bp_' + q for q in ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1')])
def _bapak(): return _pria('bp', '#b08262', '#8a5f47', pola(kawung(58), '#33434a', '#54666a'), kertas('#3d4e55'), 'belah', '')
@sprite(*['om_' + q for q in ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1')])
def _om(): return _pria('om', '#a2714f', '#7f543b', pola(parang(66), '#2a2a2e', '#565049'), kertas('#38373a'), 'klimis', '')
@sprite(*['kk_' + q for q in ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1')])
def _kakek(): return _pria('kk', '#a57a5e', '#84604a', pola(lurik(46, .3), '#6b6252', '#4b4438'), kertas('#7d7362'), 'putih', 'putih', True)
def pria(im, cam, n, xy=(540, 1015), s=1.0, t=0, lirik=(0, 0), m=0, rot=0, sipit=.55, alis=0, tutup=0.0, badan=True, mulut=None, air=None):
    c = di(cam, (540, 1015), xy, s); f = 1 + .006 * math.sin(t * 2.0 + 2)
    if badan: tempel(im, S[n + '_badan'], sx=1, sy=f, cam=c)
    r = rot + .011 * halus(t, 1.2, 4); dy = -(f - 1) * 400 - 4 * m; k = dict(rot=r, dy=dy, cam=c, p=(540, 1015)); tempel(im, S[n + '_kepala'], **k); b = max(kedip(t, 2, 3.4), tutup)
    for q, cx in (('_pki', 462), ('_pka', 618)): ox, oy = _puter((540, 1015), (cx, 772), r); tempel(im, S[n + q], dx=ox + max(-24, min(24, lirik[0])), dy=oy + dy + max(-14, min(16, lirik[1])), cam=c)
    for q, cx in (('_kki', 462), ('_kka', 618)): ox, oy = _puter((540, 1015), (cx, 728), r); tempel(im, S[n + q], rot=r, dx=ox, dy=oy + dy, sx=1, sy=min(1.85, sipit + 1.7 * b), cam=c)
    tempel(im, S[n + '_alis'], **{**k, 'dy': dy - 9 * alis}); ox, oy = _puter((540, 1015), (540, 956), r)
    if m > .07: tempel(im, S[n + '_m1'], rot=r, dx=ox, dy=oy + dy, sx=.75 + .28 * m, sy=.3 + .95 * m, cam=c)
    else: tempel(im, S[mulut or n + '_m0'], rot=r, dx=ox, dy=oy + dy, cam=c)
    air_mata(im, c, air, (540, 1015), ((462, 808), (618, 808)), r, dy)
# ---------------------------------------------------------------- Kakek sebagai hantu "salah tempel" (poros dagu 540,1015)
@sprite('gk_badan', 'gk_kiri', 'gk_kanan')
def _hantu_kakek():
    c0 = (1, 540, 960, 540, 960); q = gabung([(S['kk_kepala'], dict(cam=c0)), (S['kk_alis'], dict(cam=c0, dy=-6)), (S['kk_m0'], dict(cam=c0))], (540, 1015), rona('#b9c6c2', .16, 1.02)); a, b = belah(q, 548, 540, 1016, seed=8)
    return dict(gk_kiri=a, gk_kanan=b, gk_badan=gabung([(S['kk_badan'], dict(cam=c0))], (540, 1500), rona('#aab4ae', .3, .8)))
def hantu_kakek(im, cam, xy=(540, 1015), s=1.0, t=0, lirik=((-6, 8), (10, -4)), renggang=1.0, alpha=1.0, badan=True):
    c = di(cam, (540, 1015), xy, s); f = 1 + .004 * math.sin(t * 1.1)
    if badan: tempel(im, S['gk_badan'], sx=1, sy=f, cam=c, alpha=alpha)
    r = .03 * halus(t, .7); g = renggang
    for q, dx, dy, rr, cx, lk in (('gk_kiri', -5 * g, 0, r - .02 * g, 462, lirik[0]), ('gk_kanan', 9 * g, 24 * g, r + .055 * g, 618, lirik[1])):
        tempel(im, S[q], dx=dx, dy=dy, rot=rr, p=(540, 1015), cam=c, alpha=alpha); ox, oy = _puter((540, 1015), (cx, 772), rr); tempel(im, S['kk_pki' if cx < 540 else 'kk_pka'], dx=ox + dx + lk[0], dy=oy + dy + lk[1], cam=c, alpha=alpha)
# ---------------------------------------------------------------- tangan: telapak + 5 jari beruas dua (poros pergelangan 540,1200, jari ke atas)
JARI = ((-78, 1012, -.30, 196, 29), (-34, 978, -.10, 250, 31), (14, 972, .06, 262, 31), (60, 992, .22, 232, 29))   # x dari 540, y pangkal, sudut, panjang, lebar
def _tangan(n, kulit, gelap, kuku, ukur=1.0, lebar=1.0, patah=False, cat=None, lengan=1420):
    o = {}; K = Sprite(); K.lapis(P(('M', 540 - 62 * lebar, lengan), ('L', 540 - 60 * lebar, 1190), ('C', 540 - 124 * lebar, 1120, 540 - 122 * lebar, 1010, 540 - 96 * lebar, 986), ('C', 520, 946, 580, 946, 540 + 88 * lebar, 976), ('C', 540 + 118 * lebar, 1040, 540 + 108 * lebar, 1130, 540 + 58 * lebar, 1190), ('L', 540 + 60 * lebar, lengan), ('Z',)), kertas(kulit, .07, .03), by=10, bl=12, dalam=.3)
    for x0, x1 in ((-46, -34), (4, 8), (50, 40)): K.datar(G(4, (540 + x0, 1010), (540 + x1, 1080)), kertas(gelap), alpha=.55)
    o[n + '_telapak'] = K.jadi((540, 1200)); r = np.random.default_rng(3)
    for i, (dx, y0, _, pj, lb) in enumerate(JARI + ((-104, 1100, -.95, 176, 31),)):
        pj, lb = pj * ukur, lb * lebar; x = 540 + dx * lebar; ym = y0 - pj * .52
        K = Sprite(); K.lapis(P(('M', x - lb, y0 + 34), ('L', x - lb * .92, ym - 8), ('C', x - lb * .8, ym - 26, x + lb * .8, ym - 26, x + lb * .92, ym - 8), ('L', x + lb, y0 + 34), ('C', x + lb * .6, y0 + 52, x - lb * .6, y0 + 52, x - lb, y0 + 34), ('Z',)), kertas(kulit, .07, .03), by=6, bl=7, ba=.5, dalam=.25); K.datar(banyak(G(3, (x - lb * .5, ym + 20), (x + lb * .5, ym + 18)), G(3, (x - lb * .45, ym + 32), (x + lb * .45, ym + 31))), kertas(gelap), alpha=.6); o[f'{n}_a{i}'] = K.jadi((x, y0 + 10))
        K = Sprite(); yt = y0 - pj; K.lapis(P(('M', x - lb * .9, ym + 14), ('L', x - lb * .8, yt + lb * .7), ('C', x - lb * .7, yt - lb * .25, x + lb * .7, yt - lb * .25, x + lb * .8, yt + lb * .7), ('L', x + lb * .9, ym + 14), ('C', x + lb * .5, ym + 26, x - lb * .5, ym + 26, x - lb * .9, ym + 14), ('Z',)), kertas(kulit, .07, .03), by=6, bl=7, ba=.55, dalam=.25)
        a = lb * .56; top = yt - (20 if patah else 2)
        if patah: gig = [(x - a + 2 * a * q / 6, top + r.uniform(0, 26) * (1 if q % 2 else .35)) for q in range(7)]; f = poli((x - a, yt + lb * 1.0), *gig, (x + a, yt + lb * 1.0), (x, yt + lb * 1.28))
        else: f = P(('M', x - a, yt + lb * .95), ('C', x - a * 1.1, yt - 2, x + a * 1.1, yt - 2, x + a, yt + lb * .95), ('C', x + a * .5, yt + lb * 1.2, x - a * .5, yt + lb * 1.2, x - a, yt + lb * .95), ('Z',))
        K.lapis(f, kertas(kuku, .06), by=3, bl=3, ba=.5, tepi=.5, dalam=0, kasar=.5)
        if patah: K.datar(G(3, (x - a * .3, yt + lb * .9), (x - a * .1, yt + lb * .4), (x + a * .15, yt + 2)), kertas('#5b4a3a'), kasar=.4, alpha=.8)
        if cat:
            for _ in range(4): qx, qy = x + r.uniform(-a * .9, a * .7), yt + r.uniform(-10, lb * .9); K.lapis(poli((qx, qy), (qx + r.uniform(8, 17), qy + r.uniform(-7, 5)), (qx + r.uniform(5, 14), qy + r.uniform(8, 16))), kertas(cat, .08), by=2, bl=2, ba=.45, tepi=.4, dalam=0, kasar=.4)
        o[f'{n}_b{i}'] = K.jadi((x, ym))
    return o
def _nm(n): return [n + '_telapak'] + [f'{n}_{a}{i}' for a in 'ab' for i in range(5)]
@sprite(*_nm('tk'))
def _t_kakek(): return _tangan('tk', '#9fb0ab', '#6f817d', '#b7a883', 1.0, .92, True, '#2f8a5c', 1860)
@sprite(*_nm('tn'))
def _t_nenek(): return _tangan('tn', KN, '#7d5440', '#d3ab8a', .74, .94)
@sprite(*_nm('tr'))
def _t_rara(): return _tangan('tr', KR, '#96684a', '#e2a898', .66, .92, lengan=1760)
@sprite(*_nm('tp'))
def _t_pria(): return _tangan('tp', '#a87955', '#7d5440', '#d0a786', .82, 1.08)
@sprite('lengan_n')
def _lengan_n():
    K = Sprite(); K.lapis(P(('M', 470, 316), ('C', 452, 470, 424, 590, 416, 690), ('C', 412, 800, 668, 806, 664, 690), ('C', 654, 590, 628, 470, 610, 316), ('Z',)), pola(parang(76), '#5c2430', '#93594a'), by=14, bl=18, dalam=.2); K.lapis(poli((456, 282), (622, 278), (627, 330), (452, 335)), kertas('#c9b48a', .06, .05), by=6, bl=7); return dict(lengan_n=K.jadi((540, 300)))
def lengan(im, cam, n, xy, s=1.0, rot=0.0, alpha=1.0): r = 34 * s; tempel(im, S['lengan_' + n], dx=xy[0] - r * math.sin(rot) - 540, dy=xy[1] + r * math.cos(rot) - 300, sx=s, rot=rot, cam=cam, alpha=alpha)
def tangan(im, cam, n, xy, s=1.0, rot=0.0, sebar=1.0, tekuk=0.0, t=0, cermin=1, gerak=1.0, jari=range(5), alpha=1.0, ukur=None, balik=False, telapak=True):
    """xy = letak pergelangan; rot 0 = jari ke atas; tekuk 0..1 = jari menekuk (bisa daftar 5 angka)"""
    z, cx, cy, ox, oy = di(cam, (540, 1200), xy, s); c = (z, cx, cy, ox, oy); u = ukur or {'tk': 1.0, 'tn': .74, 'tr': .66, 'tp': .82, 'tw': .98, 'to': .84, 'tka': .86}[n]; lb = {'tk': .92, 'tn': .94, 'tr': .92, 'tp': 1.08, 'tw': .90, 'to': 1.06, 'tka': 1.0}[n]; tk = tekuk if hasattr(tekuk, '__len__') else [tekuk] * 5; P0 = (540, 1200)
    def pas(sp, sudut, titik, sy=1.0):                            # putar anak di sekitar titiknya, lalu ikut putaran tangan (cermin = tangan kiri)
        q = (P0[0] + cermin * (titik[0] - P0[0]), titik[1]); ex, ey = _puter(P0, q, rot); tempel(im, sp, dx=ex + q[0] - titik[0], dy=ey, rot=rot + cermin * sudut, sx=cermin, sy=sy, p=titik, cam=c, alpha=alpha); return
    J = JARI + ((-104, 1100, -.95, 176, 31),); urut = [4] + [0, 3, 1, 2]
    if telapak and not balik: pas(S[n + '_telapak'], 0, P0)
    for i in urut:
        if i not in jari: continue
        dx, y0, sd, pj, _ = J[i]; a = sd * sebar + .03 * gerak * halus(t, 1.9 + .2 * i, i) - (0 if i == 4 else tk[i] * .12 * (1 if dx > 0 else -1)); b0 = (540 + dx * lb, y0 + 10); pj *= u; ln = pj * .52 + 10; pas(S[f'{n}_a{i}'], a, b0, 1 - .28 * tk[i])
        ln *= 1 - .28 * tk[i]; jx, jy = b0[0] + math.sin(a) * ln, b0[1] - math.cos(a) * ln; ym = y0 - pj * .52; q = (P0[0] + cermin * (jx - P0[0]), jy); ex, ey = _puter(P0, q, rot); a2 = a + (.55 if i == 4 else .12 + .5 * tk[i]) * (.5 if dx < 0 else -.5) + .04 * gerak * halus(t, 2.3 + .3 * i, i + 4)
        tempel(im, S[f'{n}_b{i}'], dx=ex + q[0] - b0[0], dy=ey + jy - ym, rot=rot + cermin * a2, sx=cermin, sy=1 - .45 * tk[i], p=(b0[0], ym), cam=c, alpha=alpha)
    if telapak and balik: pas(S[n + '_telapak'], 0, P0)
# 24 Des 15.31 (Bos): TANGAN UTUH menggantikan tangan beruas di atas untuk semua pemakaian
from tangan import tangan
