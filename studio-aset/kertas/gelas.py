"""CERITA 8 'Asin' (Semarang 1995): Buyut sebagai hantu kehausan (hitam-putih, kulit & bibir retak seperti tanah kering), gelas dari kertas kalkir, air yang turun.
Aturan 25 Des: bingkai pertama = SATU benda/wajah yang janggal, >= 45% lebar layar, di tengah. Di sini: Buyut minum dari gelas di samping kasur, menatap penonton."""
from panggung import *
from pemeran import _puter
FOTO = (.96, .92, .86)
RETAK = '#26211c'
def _retak(*jalur): return banyak(*[G(w, *t) for w, *t in jalur])
@sprite('by_belakang', 'by_kepala', 'by_pki', 'by_pka', 'by_kki', 'by_kka', 'by_m0', 'by_m1')
def _buyut():
    """poros dagu (540,1015); tua, pipi cekung, rambut putih terurai, retakan menyebar dari bibir"""
    kl, gl, rb = '#8f897e', '#5d574d', '#8b877e'; o = {}; r = np.random.default_rng(5)
    K = Sprite(); K.lapis(P(('M', 540, 470), ('C', 360, 466, 300, 600, 312, 780), ('C', 320, 930, 262, 1060, 286, 1240), ('L', 316, 1196), ('L', 338, 1270), ('L', 372, 1192), ('L', 408, 1262), ('L', 446, 1180), ('L', 634, 1180), ('L', 670, 1258), ('L', 706, 1196), ('L', 742, 1274), ('L', 766, 1198), ('L', 796, 1236), ('C', 818, 1060, 760, 930, 768, 780), ('C', 780, 600, 720, 466, 540, 470), ('Z',)), kertas(rb, .10, .14), by=12, bl=14)
    for x0, x1 in ((330, 300), (356, 344), (724, 738), (752, 780)): K.datar(G(4, (x0, 700), (x0 - 8, 900), (x1, 1160)), kertas('#5f5b53'), alpha=.8)
    o['by_belakang'] = K.jadi((540, 1015)); K = Sprite()
    K.lapis(P(('M', 384, 736), ('C', 376, 600, 448, 548, 540, 548), ('C', 632, 548, 704, 600, 696, 736), ('C', 700, 792, 664, 836, 660, 890), ('C', 652, 956, 598, 1016, 540, 1018), ('C', 482, 1016, 428, 956, 420, 890), ('C', 416, 836, 380, 792, 384, 736), ('Z',)), kertas(kl, .07, .04), by=14, bl=16, dalam=.40)
    for s in (-1, 1): K.datar(E(540 + s * 104, 884, 34, 58, s * .25), kertas(gl), kasar=3, alpha=.38)                                                                                     # pipi cekung
    for cx in (462, 618): K.datar(E(cx, 776, 70, 60), kertas('#2f2a24', .05), kasar=1.6, alpha=.85); K.lapis(E(cx, 774, 47, 44), kertas('#d9d5c9', .035), by=5, bl=5, ba=.6, tepi=.25, dalam=.3, kasar=.7)
    for y, l in ((612, 130), (640, 156), (668, 140)): K.datar(G(4.5, (540 - l / 2, y + 7), (540 - l / 4, y - 6, 540 + l / 4, y - 6, 540 + l / 2, y + 7)), kertas('#575146'), alpha=.85)
    for s in (-1, 1): K.datar(banyak(*[G(4, (540 + s * 126, 770 + d), (540 + s * 140, 764 + d * 1.6), (540 + s * 150, 758 + d * 2.4)) for d in (-14, 0, 14)]), kertas('#575146'), alpha=.8); K.datar(G(5.5, (540 + s * 42, 866), (540 + s * 72, 892, 540 + s * 78, 930, 540 + s * 62, 968)), kertas('#575146'), alpha=.85)
    K.lapis(P(('M', 532, 780), ('C', 524, 834, 502, 852, 512, 872), ('C', 526, 884, 554, 884, 568, 872), ('C', 578, 852, 556, 834, 548, 780), ('Z',)), kertas('#7f796e'), by=5, bl=6, ba=.55, dalam=.12)
    K.datar(_retak((5.5, (500, 930), (470, 916), (452, 884), (424, 872)), (4, (470, 916), (446, 930), (436, 958)), (3.5, (452, 884), (462, 856)), (5.5, (582, 928), (612, 910), (626, 876), (652, 866)), (4, (612, 910), (636, 924), (640, 952)), (3.5, (626, 876), (616, 850)),
                   (5, (520, 972), (506, 992), (512, 1012)), (4, (562, 974), (578, 990), (572, 1010)), (3.5, (506, 992), (478, 996)), (3.5, (578, 990), (604, 986)), (4, (540, 548), (552, 580), (534, 606)), (3.2, (552, 580), (580, 592)), (3.6, (400, 700), (424, 716), (420, 742)), (3.6, (682, 690), (660, 704), (664, 734))), kertas(RETAK), kasar=1.3, alpha=.92)
    K.lapis(P(('M', 540, 520), ('C', 476, 540, 420, 590, 398, 700), ('C', 384, 780, 372, 860, 342, 960), ('C', 322, 900, 330, 820, 332, 740), ('C', 330, 566, 420, 462, 540, 462), ('C', 660, 462, 750, 566, 748, 740), ('C', 750, 820, 758, 900, 738, 960), ('C', 708, 860, 696, 780, 682, 700), ('C', 660, 590, 604, 540, 540, 520), ('Z',)), kertas(rb, .10, .14), by=10, bl=11)
    for a in ((534, 470, 440, 520, 372, 700), (538, 486, 470, 540, 410, 660), (546, 470, 640, 520, 708, 700), (542, 486, 610, 540, 670, 660)): K.datar(G(3.6, (a[0], a[1]), (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#5b574f'))
    for a in ((398, 690, 384, 800, 402, 900, 388, 1000), (684, 700, 700, 800, 676, 890, 694, 980)): K.lapis(G(6, a[:2], a[2:]), kertas(rb), by=3, bl=4, ba=.5, tepi=.1, dalam=0)
    o['by_kepala'] = K.jadi((540, 1015))
    for k, cx in (('by_pki', 462), ('by_pka', 618)): K = Sprite(); K.datar(E(cx, 776, 10.5, 10.5), kertas('#141210', .03), kasar=.4); o[k] = K.jadi((cx, 776))
    for k, cx in (('by_kki', 462), ('by_kka', 618)): K = Sprite(); K.lapis(P(('M', cx - 54, 720), ('L', cx + 54, 720), ('L', cx + 50, 758), ('C', cx + 24, 772, cx - 24, 772, cx - 50, 758), ('Z',)), kertas('#79736a', .07), by=5, bl=6, ba=.55); o[k] = K.jadi((cx, 720))
    K = Sprite(); K.lapis(P(('M', 488, 944), ('C', 510, 930, 530, 934, 540, 940), ('C', 550, 934, 570, 930, 592, 944), ('C', 572, 962, 508, 962, 488, 944), ('Z',)), kertas('#4a443c', .08), by=2, bl=3, ba=.4, tepi=.15, dalam=0); K.datar(banyak(G(4, (490, 945), (520, 950, 560, 950, 590, 945)), *[G(3, (x, 934), (x + 2, 958)) for x in (508, 528, 552, 574)]), kertas('#231f1b')); o['by_m0'] = K.jadi((540, 944))
    K = Sprite(); K.lapis(E(540, 946, 58, 40), kertas('#4a443c', .08), by=3, bl=4, ba=.5, tepi=.25, dalam=0); K.datar(E(540, 948, 45, 29), kertas('#17120f')); K.datar(banyak(*[G(3.4, (540 + 52 * math.cos(a), 946 + 35 * math.sin(a)), (540 + 64 * math.cos(a), 946 + 46 * math.sin(a))) for a in (.4, 1.0, 1.7, 2.4, 2.9, 3.7, 4.3, 5.0, 5.7)]), kertas('#231f1b')); o['by_m1'] = K.jadi((540, 946)); return o
def buyut(im, cam, xy, s=1.0, t=0, lirik=(0, 0), m=0, rot=0, sipit=.55, belakang=True, alpha=1.0, mulut=True):
    c = di(cam, (540, 1015), xy, s); r = rot + .010 * halus(t, .9, 4); k = dict(rot=r, cam=c, p=(540, 1015), alpha=alpha); f = dict(cam=c, alpha=alpha)
    if belakang: tempel(im, S['by_belakang'], **{**k, 'rot': r * .8})
    tempel(im, S['by_kepala'], **k)
    for q, cx in (('by_pki', 462), ('by_pka', 618)): ox, oy = _puter((540, 1015), (cx, 776), r); tempel(im, S[q], dx=ox + max(-28, min(28, lirik[0])), dy=oy + max(-20, min(22, lirik[1])), **f)
    for q, cx in (('by_kki', 462), ('by_kka', 618)): ox, oy = _puter((540, 1015), (cx, 720), r); sipit > .03 and tempel(im, S[q], rot=r, dx=ox, dy=oy, sx=1, sy=sipit, **f)
    if mulut: ox, oy = _puter((540, 1015), (540, 945), r); q, ks = ('by_m1', dict(sx=.75 + .35 * m, sy=.35 + 1.0 * m)) if m > .07 else ('by_m0', {}); tempel(im, S[q], rot=r, dx=ox, dy=oy, **ks, **f)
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
