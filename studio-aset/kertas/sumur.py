"""CERITA 9 'Boros' (Pekanbaru 1998): Abang (kakak Rara yang tenggelam di sumur saat lampunya dimatikan), sumur timba, bohlam yang kabelnya sudah dipotong tetapi menyala.
Aturan 25 Des: bingkai pertama = SATU benda/wajah yang janggal, >= 45% lebar layar, di tengah. Di sini: anak hitam-putih di dalam sumur memegang bohlam menyala di bawah dagunya.
Cacatnya punya sebab: manik matanya melebar hampir memenuhi mata karena terlalu lama di tempat gelap. Tanpa darah."""
from panggung import *
from pemeran import _puter
from pagar import S as _S                                       # memuat halaman malam ('luar')
FOTO = (.96, .92, .86)
def rebung(s=92):
    """pucuk rebung: segitiga bertingkat, gambar sendiri"""
    def f(c):
        for j in range(-1, int(H / (s * 1.25)) + 2):
            for i in range(-1, W // s + 2):
                x, y = i * s + (j % 2) * s * .5, j * s * 1.25
                for q, l in ((.40, .07), (.24, .06)): c.set_line_width(s * l); c.move_to(x - s * q, y + s * .52); c.line_to(x, y + s * .52 - s * q * 2.5); c.line_to(x + s * q, y + s * .52); c.stroke()
                c.arc(x, y + s * .40, s * .055, 0, 6.2832); c.fill()
    return f
@sprite('ab_belakang', 'ab_kepala', 'ab_poni', 'ab_pki', 'ab_pka', 'ab_kki', 'ab_kka', 'ab_alis', 'ab_m0', 'ab_m1', 'ab_ms', 'ab_badan')
def _abang():
    """poros dagu (540,1015); anak +-5 tahun: kepala bulat, mata besar rendah di wajah, rambut mangkok basah"""
    kl, gl, rb = '#b9b2a4', '#837c70', '#33312e'; o = {}; K = Sprite()
    K.lapis(P(('M', 540, 506), ('C', 398, 500, 346, 610, 350, 730), ('C', 350, 800, 356, 850, 376, 896), ('L', 392, 860), ('L', 404, 902), ('L', 424, 866), ('L', 656, 866), ('L', 676, 904), ('L', 688, 860), ('L', 704, 896), ('C', 724, 850, 730, 800, 730, 730), ('C', 734, 610, 682, 500, 540, 506), ('Z',)), kertas(rb, .12, .16), by=12, bl=14); o['ab_belakang'] = K.jadi((540, 1015)); K = Sprite()
    for s in (-1, 1): K.lapis(E(540 + s * 180, 836, 30, 44, s * .12), kertas('#a59e90', .06, .03), by=8, bl=9, dalam=.3); K.datar(G(4.5, (540 + s * 188, 812), (540 + s * 200, 826, 540 + s * 198, 850, 540 + s * 184, 860)), kertas(gl), alpha=.8)
    K.lapis(P(('M', 364, 800), ('C', 358, 660, 440, 588, 540, 588), ('C', 640, 588, 722, 660, 716, 800), ('C', 716, 900, 654, 1004, 540, 1018), ('C', 426, 1004, 364, 900, 364, 800), ('Z',)), kertas(kl, .06, .03), by=14, bl=16, dalam=.34)
    for cx in (462, 618): K.datar(E(cx, 816, 78, 78), kertas('#474139', .05), kasar=1.6, alpha=.80); K.lapis(E(cx, 818, 55, 57), kertas('#e4dfd2', .035), by=5, bl=5, ba=.6, tepi=.25, dalam=.3, kasar=.6)
    K.datar(P(('M', 524, 900), ('C', 528, 860, 532, 800, 536, 742), ('L', 546, 742), ('C', 550, 800, 553, 860, 557, 900), ('Z',)), kertas('#6b6459'), kasar=1.6, alpha=.42)   # bayangan hidung naik karena lampu dari bawah
    K.lapis(P(('M', 534, 848), ('C', 528, 880, 516, 892, 524, 902), ('C', 534, 909, 548, 909, 557, 901), ('C', 563, 891, 552, 880, 546, 848), ('Z',)), kertas('#9a9284'), by=4, bl=5, ba=.45, dalam=.05); o['ab_kepala'] = K.jadi((540, 1015))
    for k, cx in (('ab_pki', 462), ('ab_pka', 618)): K = Sprite(); K.datar(E(cx, 818, 46, 48), kertas('#0d0c0c', .03), kasar=.5); K.datar(banyak(E(cx + 1, 838, 7.5, 8.5), G(6, (cx + 1, 844), (cx + 1, 852))), kertas('#ffe9b8', .02), kasar=.3); o[k] = K.jadi((cx, 818))
    for k, cx in (('ab_kki', 462), ('ab_kka', 618)): K = Sprite(); K.lapis(P(('M', cx - 60, 752), ('L', cx + 60, 752), ('L', cx + 58, 800), ('C', cx + 28, 816, cx - 28, 816, cx - 58, 800), ('Z',)), kertas('#a39c8e', .06), by=5, bl=6, ba=.5); o[k] = K.jadi((cx, 752))
    K = Sprite(); K.lapis(banyak(G(8, (424, 744), (446, 724, 478, 724, 500, 738)), G(8, (580, 738), (602, 724, 634, 724, 656, 744))), kertas(rb), by=3, bl=3, ba=.3, tepi=0, dalam=0); o['ab_alis'] = K.jadi((540, 740))
    K = Sprite(); K.lapis(P(('M', 352, 770), ('C', 336, 600, 420, 508, 540, 508), ('C', 660, 508, 744, 600, 728, 770), ('L', 712, 742), ('L', 700, 776), ('L', 676, 712), ('L', 656, 742), ('L', 634, 706), ('L', 606, 736), ('L', 584, 704), ('L', 556, 738), ('L', 530, 704), ('L', 500, 736), ('L', 478, 706), ('L', 450, 742), ('L', 426, 712), ('L', 406, 748), ('L', 384, 734), ('L', 368, 776), ('Z',)), kertas(rb, .12, .16), by=11, bl=11)
    for a in ((536, 512, 450, 560, 412, 700), (540, 512, 500, 580, 490, 700), (544, 512, 590, 580, 596, 700), (548, 512, 640, 560, 670, 700)): K.datar(G(4, (a[0], a[1]), (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#65615a'), alpha=.75)
    for a in ((410, 730, 402, 752, 404, 778, 412, 802), (668, 728, 678, 750, 676, 772, 666, 794)): K.lapis(G(8, a[:2], a[2:]), kertas(rb), by=3, bl=4, ba=.5, tepi=.1, dalam=0)   # helai basah menempel di dahi
    o['ab_poni'] = K.jadi((540, 1015))
    K = Sprite(); K.lapis(P(('M', 506, 952), ('C', 522, 942, 532, 944, 540, 949), ('C', 548, 944, 558, 942, 574, 952), ('C', 558, 966, 522, 966, 506, 952), ('Z',)), kertas('#6f685d', .08), by=2, bl=3, ba=.4, tepi=.12, dalam=0); K.datar(G(4, (508, 955), (526, 950, 554, 950, 572, 955)), kertas('#221f1c')); o['ab_m0'] = K.jadi((540, 952))
    K = Sprite(); K.lapis(E(540, 954, 32, 26), kertas('#6f685d', .08), by=3, bl=3, ba=.4, tepi=.2, dalam=0, kasar=.5); K.datar(E(540, 955, 25, 19), kertas('#0f0d0c')); o['ab_m1'] = K.jadi((540, 942))
    K = Sprite(); K.datar(G(7, (490, 938), (512, 972, 568, 972, 590, 938)), kertas('#221f1c')); o['ab_ms'] = K.jadi((540, 952))
    K = Sprite(); K.lapis(P(('M', 330, 1420), ('C', 322, 1240, 330, 1120, 380, 1076), ('C', 430, 1046, 480, 1040, 500, 1036), ('L', 580, 1036), ('C', 600, 1040, 650, 1046, 700, 1076), ('C', 750, 1120, 758, 1240, 750, 1420), ('Z',)), pola(rebung(84), '#777165', '#a8a191'), by=16, bl=20); K.lapis(P(('M', 492, 940), ('L', 588, 940), ('L', 592, 1044), ('C', 570, 1076, 510, 1076, 488, 1044), ('Z',)), kertas('#8f887b'), by=6, bl=8)
    for s in (-1, 1): K.lapis(P(('M', 540 + s * 52, 1030), ('C', 540 + s * 44, 1072, 540 + s * 20, 1086, 540, 1088), ('L', 540 + s * 22, 1128), ('C', 540 + s * 64, 1116, 540 + s * 86, 1080, 540 + s * 84, 1044), ('Z',)), kertas('#cbc4b4', .06), by=5, bl=6)
    for x, y0, y1 in ((420, 1120, 1330), (470, 1160, 1400), (626, 1140, 1380), (672, 1110, 1300)): K.datar(G(16, (x, y0), (x + 5, (y0 + y1) / 2), (x - 2, y1)), kertas('#3b3833', .06), kasar=2.2, alpha=.34)   # basah
    o['ab_badan'] = K.jadi((540, 1200)); return o
def abang(im, cam, xy, s=1.0, t=0, lirik=(0, 0), m=0, rot=0, sipit=.04, alis=0, senyum=False, badan=True, kepala=True, alpha=1.0, manik=1.0, tutup=0.0):
    """manik = lebar manik mata (1 = melebar karena gelap, .45 = biasa); digambar dua tahap supaya tangan bisa di antaranya"""
    if alpha < .999:                                            # memudar sebagai satu bentuk utuh: leher tidak terlihat menembus dagu
        if alpha > .003: lp = im.copy(); abang(lp, cam, xy, s, t, lirik, m, rot, sipit, alis, senyum, badan, kepala, 1.0, manik, tutup); cv2.addWeighted(lp, alpha, im, 1 - alpha, 0, dst=im)
        return
    c = di(cam, (540, 1015), xy, s); r = rot + .010 * halus(t, 1.0, 8); k = dict(rot=r, cam=c, p=(540, 1015), alpha=alpha); f = dict(cam=c, alpha=alpha); dy = -4 * m
    if badan: tempel(im, S['ab_badan'], dy=-30, sx=1, sy=1 + .005 * math.sin(t * 1.9), cam=c, alpha=alpha)
    if not kepala: return
    tempel(im, S['ab_belakang'], **k); tempel(im, S['ab_kepala'], **{**k, 'dy': dy})
    for q, cx in (('ab_pki', 462), ('ab_pka', 618)): ox, oy = _puter((540, 1015), (cx, 818), r); tempel(im, S[q], dx=ox + max(-14, min(14, lirik[0])), dy=oy + dy + max(-14, min(14, lirik[1])), sx=manik, **f)
    b = max(sipit, tutup * 1.9)
    for q, cx in (('ab_kki', 462), ('ab_kka', 618)): ox, oy = _puter((540, 1015), (cx, 752), r); b > .12 and tempel(im, S[q], rot=r, dx=ox, dy=oy + dy, sx=1, sy=b, **f)
    tempel(im, S['ab_alis'], **{**k, 'dy': dy - 9 * alis}); tempel(im, S['ab_poni'], **{**k, 'dy': dy}); ox, oy = _puter((540, 1015), (540, 952), r); q, ks = ('ab_m1', dict(sx=.72 + .34 * m, sy=.3 + 1.05 * m)) if m > .07 else ('ab_ms' if senyum else 'ab_m0', {}); tempel(im, S[q], rot=r, dx=ox, dy=oy + dy, **ks, **f)
# ---------------------------------------------------------------- bohlam menyala, soket, kabel putus: poros soket (540,1300), kaca di atasnya
@sprite('bh_kaca', 'bh_soket', 'bh_kabel', 'kabel_atas')
def _bohlam():
    o = {}; K = Sprite(); K.lapis(P(('M', 512, 1246), ('C', 508, 1210, 466, 1190, 466, 1132), ('C', 466, 1084, 500, 1056, 540, 1056), ('C', 580, 1056, 614, 1084, 614, 1132), ('C', 614, 1190, 572, 1210, 568, 1246), ('Z',)), kertas('#fff2c6', .03), by=4, bl=8, ba=.35, tepi=.8, dalam=0, kasar=.7); K.datar(banyak(G(4.5, (524, 1240), (520, 1170)), G(4.5, (556, 1240), (560, 1170)), G(5, (520, 1170), (528, 1146), (536, 1170), (544, 1146), (552, 1170), (560, 1150))), kertas('#d98a2e'), alpha=.9); o['bh_kaca'] = K.jadi((540, 1300))
    K = Sprite(); K.lapis(kotak(506, 1240, 68, 26, 5), kertas('#a89a72', .06), by=4, bl=5); K.lapis(P(('M', 498, 1262), ('L', 582, 1262), ('L', 572, 1344), ('C', 560, 1356, 520, 1356, 508, 1344), ('Z',)), kertas('#231f1d', .08), by=7, bl=8, tepi=.4); K.datar(banyak(*[G(4, (502 + i * .6, y), (578 - i * .6, y)) for i, y in enumerate((1282, 1300, 1318))]), kertas('#4a443e')); o['bh_soket'] = K.jadi((540, 1300))
    def putus(K, x, y, arah=1):                                  # ujung kabel terpotong: kulit hitam, dua urat tembaga mekar
        for dx, l in ((-9, 44), (9, 38)): K.lapis(G(10, (x + dx * .4, y - 6 * arah), (x + dx, y + 14 * arah)), kertas('#8f2f28' if dx < 0 else '#38505e', .06), by=3, bl=4, ba=.5, tepi=.3); K.datar(banyak(*[G(3.4, (x + dx, y + 14 * arah), (x + dx + q * .4, y + (14 + l * .5) * arah, x + dx + q * .8, y + (14 + l * .8) * arah, x + dx + q, y + (14 + l) * arah)) for q in (-13, -5, 3, 11)]), kertas('#e0944a', .05), kasar=.4)
    K = Sprite(); K.lapis(G(17, (540, 1340), (536, 1420, 580, 1440, 588, 1492), (594, 1540, 566, 1560, 560, 1596)), kertas('#171413', .1), by=8, bl=8, ba=.7, tepi=.45); putus(K, 560, 1602); o['bh_kabel'] = K.jadi((540, 1344))
    K = Sprite(); K.lapis(G(17, (540, 200), (546, 260, 534, 320, 540, 392)), kertas('#171413', .1), by=8, bl=8, ba=.7, tepi=.45); putus(K, 540, 398); o['kabel_atas'] = K.jadi((540, 200)); return o
_MATI = {}
def bohlam_putus(im, cam, xy, s=1.0, t=0, kabel=True, rot=0, nyala=1.0):
    """xy = soket; kaca di atas; nyala 0 = padam (kaca kelabu gelap)"""
    c = di(cam, (540, 1300), xy, s)
    if kabel: tempel(im, S['bh_kabel'], rot=.035 * halus(t, 1.6, 3), cam=c)
    if nyala < .99:
        if not _MATI: _MATI.update({k: v for k, v in S['bh_kaca'].items() if k != '_h'}); _MATI['im'] = (_MATI['im'] * np.float32([.36, .30, .27, 1])).astype(np.uint8)
        tempel(im, _MATI, rot=rot, cam=c)
    tempel(im, S['bh_kaca'], rot=rot, cam=c, alpha=nyala); tempel(im, S['bh_soket'], rot=rot, cam=c)
def tetes(im, cam, t, daftar, s=1.0):
    """air menetes dari rambut/dagu: daftar (x, y, mulai, jatuh px)"""
    for x, y, w, j in daftar:
        u = (t + w) % 1.9; g = eio(u / .8) if u < .8 else 1; jt = 0 if u < .8 else 1400 * (u - .8) ** 2
        if jt < j: tempel(im, S['n_air'], dx=x - 270, dy=y - 762 + jt, sx=s * (.55 + .45 * g), sy=s * g * (1 + .5 * min(1, jt / 300)), cam=cam)
def silau(im, x, y, r, k=1.0, warna_=(150, 214, 255)):
    """lingkar cahaya bohlam (ditambah sesudah cahaya()): inti kecil + kabut lebar"""
    g = bulat(x, y, r); g2 = bulat(x, y, r * .34); L = cv2.resize(np.clip(g * 62 * k + g2 * 120 * k, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR); return cv2.add(im, cv2.merge([cv2.convertScaleAbs(L, alpha=q / 255) for q in warna_]))
# ---------------------------------------------------------------- tangan anak menggenggam soket + lengan basah
@sprite('ab_lki', 'ab_lka', 'ab_jari')
def _abang_tangan():
    kl, g = '#b9b2a4', '#7b7468'; o = {}
    for nm, s in (('ab_lki', -1), ('ab_lka', 1)): K = Sprite(); K.lapis(P(('M', 540 + s * 214, 1470), ('C', 540 + s * 190, 1420, 540 + s * 120, 1372, 540 + s * 58, 1330), ('L', 540 + s * 80, 1276), ('C', 540 + s * 160, 1300, 540 + s * 250, 1360, 540 + s * 300, 1440), ('Z',)), kertas(kl, .06, .03), by=9, bl=11, dalam=.3); o[nm] = K.jadi((540, 1300))
    K = Sprite()
    for s in (1, -1):                                           # punggung tangan + empat jari melingkari soket; tangan kiri menutup tangan kanan
        K.lapis(P(('M', 540 + s * 96, 1262), ('C', 540 + s * 116, 1300, 540 + s * 104, 1346, 540 + s * 74, 1360), ('C', 540 + s * 50, 1362, 540 + s * 34, 1340, 540 + s * 34, 1310), ('C', 540 + s * 34, 1276, 540 + s * 60, 1250, 540 + s * 96, 1262), ('Z',)), kertas(kl, .06, .03), by=6, bl=8, dalam=.26)
        for i, y in enumerate((1276, 1300, 1324, 1346)): K.lapis(G(23 - i, (540 + s * 66, y + 4), (540 + s * 30, y - 3, 540 + s * 12, y - 1, 540 - s * 6, y + 3)), kertas(kl, .06, .03), by=4, bl=5, ba=.55, dalam=.22); K.datar(E(540 - s * 5, y + 3, 6.5, 7.5), kertas('#cbc4b5'), alpha=.55, kasar=.3)
    o['ab_jari'] = K.jadi((540, 1300)); return o
# ---------------------------------------------------------------- sumur timba
SB = (540, 1440, 428, 74)                                       # bibir sumur: pusat x,y dan setengah lebar, tinggi
@sprite('sm_dalam', 'sm_depan', 'sm_tiang')
def _sumur():
    x, y, a, b = SB; o = {}; r = np.random.default_rng(21); K = Sprite(); K.lapis(E(x, y, a + 46, b + 26), kertas('#6a665b', .1, .05), by=-10, bl=18, tepi=.3, dalam=.2); K.lapis(E(x, y, a - 12, b - 8), kertas('#07090b', .04), by=-6, bl=8, tepi=0, dalam=0); o['sm_dalam'] = K.jadi((540, 1440))
    K = Sprite(); mk = topeng(P(('M', x - a - 46, y), ('C', x - a - 30, y + b + 44, x + a + 30, y + b + 44, x + a + 46, y), ('L', x + a + 28, 1960), ('L', x - a - 28, 1960), ('Z',)), 1.0); K.lapis(mk, kertas('#38352e', .08), by=10, bl=18, tepi=0, dalam=.1, kasar=0)
    lk = lambda px: math.sqrt(max(0.0, 1 - ((px - x) / (a + 46)) ** 2))     # lengkung bibir depan
    for j in range(7):
        n = 7; w = 2 * (a + 46) / n
        for i in range(-1, n + 1):
            x0 = x - a - 46 + (i + (j % 2) * .5) * w; x1 = x0 + w; c0, c1 = lk(min(max(x0, x - a - 46), x + a + 46)), lk(min(max(x1, x - a - 46), x + a + 46)); yy = y + 26 + j * 78; h0 = [(-(b + 22) * .0 + (b + 20) * c) for c in (c0, c1)]; p = 6; d = r.uniform(-4, 4, 4)
            K.lapis(poli((x0 + p, yy + h0[0] + d[0]), (x1 - p, yy + h0[1] + d[1]), (x1 - p, yy + h0[1] + 68 + d[2]), (x0 + p, yy + h0[0] + 68 + d[3])), kertas(['#6d685c', '#625e53', '#757063', '#5a574d', '#69705f'][int(r.integers(5))], .10, .05), by=6, bl=7, ba=.55, tepi=.28, dalam=.25, kasar=1.8, potong=mk)
    lb = P(('M', x - a - 58, y - 4), ('C', x - a - 40, y + b + 40, x + a + 40, y + b + 40, x + a + 58, y - 4), ('L', x + a + 54, y + 34), ('C', x + a + 34, y + b + 82, x - a - 34, y + b + 82, x - a - 54, y + 34), ('Z',)); K.lapis(lb, kertas('#8a8576', .10, .05), by=10, bl=12, tepi=.5, dalam=.2)
    for mx, my, mw in ((190, 1516, 92), (330, 1552, 70), (840, 1528, 104), (930, 1492, 60), (706, 1556, 54)): K.datar(P(('M', mx - mw, my - 10), ('C', mx - mw * .5, my - 26, mx + mw * .5, my - 24, mx + mw, my - 8), ('L', mx + mw * .7, my + 22), ('L', mx + mw * .45, my + 8), ('L', mx + mw * .2, my + 46), ('L', mx - mw * .1, my + 12), ('L', mx - mw * .4, my + 34), ('L', mx - mw * .7, my + 8), ('Z',)), kertas('#43533a', .12), kasar=2.4, alpha=.82)   # lumut
    o['sm_depan'] = K.jadi((540, 1440)); K = Sprite()
    for q in (74, 1006): K.lapis(poli((q - 27, 60), (q + 25, 56), (q + 30, 1500), (q - 31, 1500)), kertas('#4c3a29', .09, .15), by=12, bl=14)
    K.lapis(poli((-20, 104), (1100, 92), (1100, 156), (-20, 170)), kertas('#5a4531', .09, .15), by=14, bl=15); o['sm_tiang'] = K.jadi((540, 960)); return o
