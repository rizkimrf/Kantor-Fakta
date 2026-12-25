"""CERITA 8 'Asin' (Semarang 1995): Buyut sebagai hantu kehausan (hitam-putih, kulit & bibir retak seperti tanah kering), gelas dari kertas kalkir, air yang turun.
Aturan 25 Des: bingkai pertama = SATU benda/wajah yang janggal, >= 45% lebar layar, di tengah. Di sini: Buyut minum dari gelas di samping kasur, menatap penonton."""
from panggung import *
from pemeran import _puter
FOTO = (.96, .92, .86)
RETAK = '#26211c'
def _retak(*jalur): return banyak(*[G(w, *t) for w, *t in jalur])
_BYN = ('belakang', 'kepala', 'pki', 'pka', 'kki', 'kka', 'm0', 'm1')
def _wajah_buyut(pre, kl, gl, rb, cekung, mt, retak):
    """poros dagu (540,1015); tua, pipi cekung, rambut putih terurai, retakan menyebar dari bibir (retak=True)"""
    o = {}; r = np.random.default_rng(5); hd, kp, br, bg, kr = ('#8c644e', '#8a6350', '#7a4a40', '#4d2a26', '#5e4234') if pre == 'bh' else ('#7f796e', '#79736a', '#4a443c', '#231f1b', '#575146')      # 25 Des (temuan Dimas): hidung, kelopak, bibir, celah bibir, keriput; yang masih hidup ikut warna kulitnya, bukan abu-abu
    K = Sprite(); K.lapis(P(('M', 540, 470), ('C', 360, 466, 300, 600, 312, 780), ('C', 320, 930, 262, 1060, 286, 1240), ('L', 316, 1196), ('L', 338, 1270), ('L', 372, 1192), ('L', 408, 1262), ('L', 446, 1180), ('L', 634, 1180), ('L', 670, 1258), ('L', 706, 1196), ('L', 742, 1274), ('L', 766, 1198), ('L', 796, 1236), ('C', 818, 1060, 760, 930, 768, 780), ('C', 780, 600, 720, 466, 540, 470), ('Z',)), kertas(rb, .10, .17, True), by=12, bl=14)
    gh = '#a0967f' if pre == 'bh' else '#807b70'               # 25 Des (temuan Dimas): helai rambut & belahan, supaya tidak terbaca kerudung atau mukena
    for s in (-1, 1):
        for i in range(8): x0 = 150 + i * 8.5; K.datar(G((3.4, 2.4, 2.9)[i % 3], (540 + s * x0, 640 + i * 9), (540 + s * (x0 + 10), 800, 540 + s * (x0 + 2 + i * 2), 960, 540 + s * (x0 + 14 + (i % 3) * 7), 1130 + (i * 37) % 96)), kertas('#5f5b53' if i % 3 == 0 else gh), alpha=.85)
    o['by_belakang'] = K.jadi((540, 1015)); K = Sprite()
    K.lapis(P(('M', 384, 736), ('C', 376, 600, 448, 548, 540, 548), ('C', 632, 548, 704, 600, 696, 736), ('C', 700, 792, 664, 836, 660, 890), ('C', 652, 956, 598, 1016, 540, 1018), ('C', 482, 1016, 428, 956, 420, 890), ('C', 416, 836, 380, 792, 384, 736), ('Z',)), kertas(kl, .07, .04), by=14, bl=16, dalam=.40)
    for s in (-1, 1): K.datar(E(540 + s * 104, 884, 34, 58, s * .25), kertas(gl), kasar=3, alpha=.38)                                                                                     # pipi cekung
    for cx in (462, 618): K.datar(E(cx, 776, 70, 60), kertas(cekung, .05), kasar=1.6, alpha=.85 if retak else .55); K.lapis(E(cx, 774, 47, 44), kertas(mt, .035), by=5, bl=5, ba=.6, tepi=.25, dalam=.3, kasar=.7)
    for y, l in ((612, 130), (640, 156), (668, 140)): K.datar(G(4.5, (540 - l / 2, y + 7), (540 - l / 4, y - 6, 540 + l / 4, y - 6, 540 + l / 2, y + 7)), kertas(kr), alpha=.85)
    for s in (-1, 1): K.datar(banyak(*[G(4, (540 + s * 126, 770 + d), (540 + s * 140, 764 + d * 1.6), (540 + s * 150, 758 + d * 2.4)) for d in (-14, 0, 14)]), kertas(kr), alpha=.8); K.datar(G(5.5, (540 + s * 42, 866), (540 + s * 72, 892, 540 + s * 78, 930, 540 + s * 62, 968)), kertas(kr), alpha=.85)
    K.lapis(P(('M', 532, 780), ('C', 524, 834, 502, 852, 512, 872), ('C', 526, 884, 554, 884, 568, 872), ('C', 578, 852, 556, 834, 548, 780), ('Z',)), kertas(hd), by=5, bl=6, ba=.55, dalam=.12)
    if retak: K.datar(_retak((5.5, (500, 930), (470, 916), (452, 884), (424, 872)), (4, (470, 916), (446, 930), (436, 958)), (3.5, (452, 884), (462, 856)), (5.5, (582, 928), (612, 910), (626, 876), (652, 866)), (4, (612, 910), (636, 924), (640, 952)), (3.5, (626, 876), (616, 850)),
                   (5, (520, 972), (506, 992), (512, 1012)), (4, (562, 974), (578, 990), (572, 1010)), (3.5, (506, 992), (478, 996)), (3.5, (578, 990), (604, 986)), (4, (540, 548), (552, 580), (534, 606)), (3.2, (552, 580), (580, 592)), (3.6, (400, 700), (424, 716), (420, 742)), (3.6, (682, 690), (660, 704), (664, 734))), kertas(RETAK), kasar=1.3, alpha=.92)
    K.lapis(P(('M', 540, 520), ('C', 476, 540, 420, 590, 398, 700), ('C', 384, 780, 372, 860, 342, 960), ('C', 322, 900, 330, 820, 332, 740), ('C', 330, 566, 420, 462, 540, 462), ('C', 660, 462, 750, 566, 748, 740), ('C', 750, 820, 758, 900, 738, 960), ('C', 708, 860, 696, 780, 682, 700), ('C', 660, 590, 604, 540, 540, 520), ('Z',)), kertas(rb, .10, .17, True), by=10, bl=11)
    for a in ((534, 470, 440, 520, 372, 700), (538, 486, 470, 540, 410, 660), (546, 470, 640, 520, 708, 700), (542, 486, 610, 540, 670, 660)): K.datar(G(3.6, (a[0], a[1]), (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#5b574f'))
    for s in (-1, 1):
        for i in range(7): t = i / 6; K.datar(G((2.6, 3.2, 2.2)[i % 3], (540 + s * 5, 468 + 44 * t), (540 + s * (92 - 12 * t), 468 + 58 * t, 540 + s * (194 - 44 * t), 548 + 60 * t, 540 + s * (205 - 56 * t), 742 - 66 * t)), kertas(gh), alpha=.85)
        for i, (x0, y1) in enumerate(((203, 930), (192, 958), (180, 914), (168, 890))): K.datar(G(2.6, (540 + s * x0, 730 + 14 * i), (540 + s * (x0 + 5), 820, 540 + s * (x0 + 1), 870, 540 + s * (x0 + 6), y1)), kertas(gh), alpha=.8)
    K.datar(P(('M', 537, 464), ('L', 543, 464), ('L', 548, 526), ('L', 540, 536), ('L', 532, 526), ('Z',)), kertas(gl, .06), alpha=.80)      # kulit kepala di belahan rambut
    for a in ((398, 690, 384, 800, 402, 900, 388, 1000), (684, 700, 700, 800, 676, 890, 694, 980)): K.lapis(G(6, a[:2], a[2:]), kertas(rb), by=3, bl=4, ba=.5, tepi=.1, dalam=0)
    o['by_kepala'] = K.jadi((540, 1015))
    for k, cx in (('by_pki', 462), ('by_pka', 618)): K = Sprite(); K.datar(E(cx, 776, 10.5, 10.5), kertas('#141210', .03), kasar=.4); o[k] = K.jadi((cx, 776))
    for k, cx in (('by_kki', 462), ('by_kka', 618)): K = Sprite(); K.lapis(P(('M', cx - 54, 720), ('L', cx + 54, 720), ('L', cx + 50, 758), ('C', cx + 24, 772, cx - 24, 772, cx - 50, 758), ('Z',)), kertas(kp, .07), by=5, bl=6, ba=.55); o[k] = K.jadi((cx, 720))
    K = Sprite(); K.lapis(P(('M', 488, 944), ('C', 510, 930, 530, 934, 540, 940), ('C', 550, 934, 570, 930, 592, 944), ('C', 572, 962, 508, 962, 488, 944), ('Z',)), kertas(br, .08), by=2, bl=3, ba=.4, tepi=.15, dalam=0); K.datar(banyak(G(4, (490, 945), (520, 950, 560, 950, 590, 945)), G(3, (516, 949), (511, 964)), G(2.6, (547, 950), (551, 963), (546, 976)), G(2.4, (573, 947), (580, 957)), G(2.4, (531, 944), (527, 933))), kertas(bg)); o['by_m0'] = K.jadi((540, 944))
    K = Sprite(); K.lapis(E(540, 946, 58, 40), kertas(br, .08), by=3, bl=4, ba=.5, tepi=.25, dalam=0); K.datar(E(540, 948, 45, 29), kertas('#17120f')); K.datar(banyak(*[G(3.4, (540 + 52 * math.cos(a), 946 + 35 * math.sin(a)), (540 + 64 * math.cos(a), 946 + 46 * math.sin(a))) for a in (.62, 2.05, 2.38, 4.45)]), kertas(bg)); o['by_m1'] = K.jadi((540, 946)); return {pre + k[2:]: v for k, v in o.items()}
@sprite(*['by_' + q for q in _BYN])
def _buyut(): return _wajah_buyut('by', '#8f897e', '#5d574d', '#8b877e', '#2f2a24', '#d9d5c9', True)
@sprite(*['bz_' + q for q in _BYN])
def _buyut_utuh(): return _wajah_buyut('bz', '#989287', '#666055', '#8b877e', '#3a342d', '#d9d5c9', False)          # hantu yang sudah diberi minum: retakannya hilang
@sprite(*['bh_' + q for q in _BYN])
def _buyut_hidup(): return _wajah_buyut('bh', '#a37a60', '#6f4a39', '#cfcabd', '#7a5145', '#d3cab6', False)         # kilas balik: masih hidup
@sprite('by_ms', 'bh_ms')
def _senyum_buyut():
    o = {}
    for k, a, b in (('by_ms', '#4a443c', '#231f1b'), ('bh_ms', '#7a4a40', '#4d2a26')): K = Sprite(); K.lapis(P(('M', 480, 928), ('C', 506, 950, 574, 950, 600, 926), ('C', 578, 974, 504, 976, 480, 928), ('Z',)), kertas(a, .08), by=2, bl=3, ba=.4, tepi=.15, dalam=0); K.datar(G(4, (482, 930), (508, 958, 572, 958, 598, 928)), kertas(b)); o[k] = K.jadi((540, 944))
    return o
def buyut(im, cam, xy, s=1.0, t=0, lirik=(0, 0), m=0, rot=0, sipit=.55, belakang=True, alpha=1.0, mulut=True, rupa_='by', retak=1.0, senyum=False, badan=False):
    """rupa_ 'by' = hantu retak, 'bh' = masih hidup; retak 1..0 = retakannya memudar; badan = ikut badan kebaya dari depan"""
    if alpha < .999:                                            # memudar sebagai satu bentuk utuh: rambut tidak terlihat menembus wajah
        if alpha > .003: lp = im.copy(); buyut(lp, cam, xy, s, t, lirik, m, rot, sipit, belakang, 1.0, mulut, rupa_, retak, senyum, badan); cv2.addWeighted(lp, alpha, im, 1 - alpha, 0, dst=im)
        return
    c = di(cam, (540, 1015), xy, s); r = rot + .010 * halus(t, .9, 4); k = dict(rot=r, cam=c, p=(540, 1015), alpha=alpha); f = dict(cam=c, alpha=alpha); n = rupa_
    if belakang: tempel(im, S['by_rambut_penuh' if belakang == 'belah' else n + '_belakang'], **{**k, 'rot': r * .8})          # 'belah' = terbelah kiri dan kanan, leher terlihat
    if badan: tempel(im, S[('bh' if n == 'bh' else 'by') + '_badan'], sx=1, sy=1 + .005 * math.sin(t * 1.7), cam=c, alpha=alpha)
    if n == 'by' and retak < 1: tempel(im, S['bz_kepala'], **k)
    if n != 'by' or retak > 0: tempel(im, S[n + '_kepala'], **{**k, 'alpha': alpha * (retak if n == 'by' else 1)})
    for q, cx in (('_pki', 462), ('_pka', 618)): ox, oy = _puter((540, 1015), (cx, 776), r); tempel(im, S[n + q], dx=ox + max(-28, min(28, lirik[0])), dy=oy + max(-20, min(22, lirik[1])), **f)
    for q, cx in (('_kki', 462), ('_kka', 618)): ox, oy = _puter((540, 1015), (cx, 720), r); sipit > .03 and tempel(im, S[n + q], rot=r, dx=ox, dy=oy, sx=1, sy=sipit, **f)
    if mulut: ox, oy = _puter((540, 1015), (540, 945), r); q, ks = ('_m1', dict(sx=.75 + .35 * m, sy=.35 + 1.0 * m)) if m > .07 else ('_ms' if senyum else '_m0', {}); tempel(im, S[n + q], rot=r, dx=ox, dy=oy, **ks, **f)
@sprite('by_badan', 'bh_badan')
def _badan_buyut():
    """kebaya lurik dari depan (poros dagu 540,1015)"""
    o = {}
    for k, a, b, c, d in (('by_badan', '#8a857a', '#5f594f', '#a7a196', '#6d675c'), ('bh_badan', '#6d5a48', '#46382c', '#c9b48a', '#84604a')):
        K = Sprite(); K.lapis(P(('M', 540, 1092), ('C', 440, 1098, 352, 1140, 306, 1216), ('C', 268, 1296, 252, 1440, 244, 1990), ('L', 836, 1990), ('C', 828, 1440, 812, 1296, 774, 1216), ('C', 728, 1140, 640, 1098, 540, 1092), ('Z',)), pola(lurik(34, .32, 0), a, b), by=16, bl=20); K.lapis(poli((484, 960), (596, 960), (612, 1110), (540, 1184), (468, 1110)), kertas(d), by=5, bl=7)
        for s_ in (-1, 1): x_ = lambda v: 540 + s_ * v; K.lapis(P(('M', x_(70), 1084), ('L', x_(108), 1100), ('L', x_(20), 1330), ('L', x_(0), 1300), ('L', x_(4), 1190), ('Z',)), kertas(c, .05), by=5, bl=6)
        K.datar(G(4, (542, 1320), (546, 1980)), kertas('#241c16'), alpha=.5); o[k] = K.jadi((540, 1500))
    return o
# ---------------------------------------------------------------- gelas kertas kalkir: poros dasar tengah (540,1300), tinggi 470, bibir atas y 830
GA, GB, GX0, GX1 = 830, 1300, 172, 134                            # y bibir, y dasar, setengah lebar atas, bawah
_gw = lambda y: GX0 + (GX1 - GX0) * (y - GA) / (GB - GA)
@sprite('gl_belakang', 'gl_depan')
def _gelas():
    o = {}; K = Sprite(); K.lapis(P(('M', 540 - GX0, GA), ('L', 540 + GX0, GA), ('L', 540 + GX1, GB), ('C', 540 + 90, GB + 22, 540 - 90, GB + 22, 540 - GX1, GB), ('Z',)), kertas('#b9cdc9', .05), by=10, bl=16, ba=.55, tepi=.2, dalam=.1, alpha=.22); K.lapis(E(540, GA, GX0, 30), kertas('#dfeae6', .04), ba=0, tepi=0, dalam=0, alpha=.20); o['gl_belakang'] = K.jadi((540, GB))
    K = Sprite(); K.lapis(P(('M', 540 - GX0, GA), ('L', 540 + GX0, GA), ('L', 540 + GX1, GB), ('C', 540 + 90, GB + 22, 540 - 90, GB + 22, 540 - GX1, GB), ('Z',)), kertas('#cfe0db', .05), ba=0, tepi=0, dalam=0, alpha=.13)
    K.datar(banyak(G(7, (540 - GX0, GA), (540 - GX1, GB)), G(7, (540 + GX0, GA), (540 + GX1, GB)), G(9, (540 - GX1, GB), (540 - 90, GB + 24, 540 + 90, GB + 24, 540 + GX1, GB))), kertas('#eef4f0', .05), alpha=.80)
    def bibir(c): c.save(); c.translate(540, GA); c.scale(GX0, 30); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_line_width(7); c.stroke()
    K.datar(bibir, kertas('#f2f6f2', .04), alpha=.85); K.lapis(P(('M', 540 - GX1 + 2, GB - 26), ('C', 540 - 80, GB - 6, 540 + 80, GB - 6, 540 + GX1 - 2, GB - 26), ('L', 540 + GX1 - 4, GB), ('C', 540 + 84, GB + 20, 540 - 84, GB + 20, 540 - GX1 + 4, GB), ('Z',)), kertas('#e6efea', .05), ba=0, tepi=.4, dalam=0, alpha=.42)
    K.lapis(poli((540 - 128, GA + 56), (540 - 96, GA + 52), (540 - 82, GB - 70), (540 - 104, GB - 66)), kertas('#ffffff', .03), ba=0, tepi=0, dalam=0, alpha=.34); K.lapis(poli((540 + 112, GA + 70), (540 + 126, GA + 66), (540 + 102, GB - 120), (540 + 92, GB - 118)), kertas('#ffffff', .03), ba=0, tepi=0, dalam=0, alpha=.26); o['gl_depan'] = K.jadi((540, GB)); return o
def _air_(im, cam, xy, s, isi, t):
    """air: isi 0..1; permukaan bergoyang pelan"""
    if isi <= .01: return
    z = cam[0] * s; y = GB - 24 - isi * (GB - GA - 74); w = _gw(y) - 9; X_ = lambda x, y_: (xy[0] + (x - 540) * s, xy[1] + (y_ - GB) * s); pt = lambda x, y_: layar(cam, *X_(x, y_)); g = 3 * math.sin(t * 5.1); kiri, kanan, bk, bn = pt(540 - w, y + g), pt(540 + w, y - g), pt(540 - GX1 + 10, GB - 20), pt(540 + GX1 - 10, GB - 20); tg = pt(540, GB - 2)
    m = topeng(P(('M', *kiri), ('L', *kanan), ('L', *bn), ('C', bn[0] - 40 * z, tg[1], bk[0] + 40 * z, tg[1], *bk), ('Z',)), .35)[..., None]; c = warna('#8fb7bd')[None, None] / 1.6 * 255 * (1 + .05 * SERAT[..., None]); im[:] = (im * (1 - .58 * m) + c * .58 * m).astype(np.uint8); a = pt(540, y); e = topeng(E(a[0], a[1], w * z, 25 * z, math.atan2(kanan[1] - kiri[1], kanan[0] - kiri[0])), .35)[..., None]; c2 = warna('#cfe5e6')[None, None] / 1.6 * 255; im[:] = (im * (1 - .72 * e) + c2 * .72 * e).astype(np.uint8)
def gelas(im, cam, xy, s=1.0, isi=.8, t=0, di_dalam=None):
    """xy = tengah dasar gelas; di_dalam(im) = yang terlihat menembus kaca, digambar di antara kaca belakang dan air"""
    c = di(cam, (540, GB), xy, s); tempel(im, S['gl_belakang'], cam=c)
    if di_dalam: di_dalam(im)
    _air_(im, cam, xy, s, isi, t); tempel(im, S['gl_depan'], cam=c)
