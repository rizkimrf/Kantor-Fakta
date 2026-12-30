"""CERITA 20 'Bukan Aku' (Bogor 1997): kaca besar berbingkai kayu di ruang depan, Pak Min tukang sapu (hidup & hantu hitam-putih yang hanya ada di dalam kaca), sapu ijuk, bola plastik, kaca pecah.
Sebabnya: ia dituduh memecahkan kaca itu, jadi ia terus menyapu pecahannya dari dalam. Badan dan wajahnya wajar, tanpa luka, tanpa darah.
Denah: kaca di kanan (KC), dinding kosong + meja kecil di kiri. Orang yang menunjuk berdiri di kiri, yang ditunjuk ada di tempat kaca. Yang dipantulkan kaca = dinding seberang: pintu dan lampu gantung."""
from titip import *
from titip import _papan, _lantai18, _abu
daftar_orang('mn', dict(kulit='#9c7050', gelap='#6f4d36', baju=('lurik', '#6f7a48', '#4d5632'), kerah='#8a9460', rambut='putih', kumis='putih', tua=True, celana='#4a4136')); daftar_orang('mh', dict(kulit='#aaa498', gelap='#6f695e', baju=('lurik', '#7a776e', '#55524a'), kerah='#8f8b80', rambut='putih', kumis='putih', tua=True, celana='#55524c'), True)
KC = (470, 330, 470, 1060)                                       # lubang kaca: x, y, lebar, tinggi
XK, YK = KC[0] + KC[2] / 2, KC[1] + KC[3]
@sprite('mn_ikat', 'mh_ikat', 'sp20', 'sp20_h', 'bola20', 'r_blk', 'r_krah_blk', 'r_badan_blk')
def _benda20():
    o = {}
    for n, a, b, c_ in (('mn', '#7a3a2c', '#cfa262', '#4c2219'), ('mh', '#57544d', '#a39f93', '#37352f')):
        K = Sprite(); K.lapis(banyak(P(('M', 712, 640), ('L', 786, 596), ('L', 770, 652), ('L', 716, 668), ('Z',)), P(('M', 712, 652), ('L', 776, 712), ('L', 736, 716), ('L', 706, 676), ('Z',))), pola(kawung(34), a, b), by=7, bl=8, tepi=.4); K.lapis(P(('M', 358, 690), ('C', 352, 640, 358, 610, 372, 590), ('C', 440, 556, 640, 556, 708, 590), ('C', 722, 610, 728, 640, 722, 690), ('C', 640, 640, 440, 640, 358, 690), ('Z',)), pola(kawung(40), a, b), by=9, bl=10, tepi=.45, dalam=.2); K.datar(G(4, (372, 640), (440, 606, 640, 606, 708, 640)), kertas(c_), alpha=.6); o[n + '_ikat'] = K.jadi((540, 1015))
    for k, g1, g2, g3 in (('sp20', '#a07a4a', '#2c2420', '#8c3a34'), ('sp20_h', '#9a958a', '#3a3833', '#6d6a62')):
        K = Sprite(); r = np.random.default_rng(20); K.lapis(poli((530, 380), (550, 380), (553, 1200), (527, 1200)), kertas(g1, .08, .12), by=8, bl=9, tepi=.45); K.lapis(banyak(*[P(('M', 540 + (i - 9) * 5, 1180), ('L', 540 + (i - 9) * 5 + 9, 1180), ('L', 540 + (i - 9) * 15 + 10 + r.uniform(-6, 6), 1430 + r.uniform(-16, 14)), ('L', 540 + (i - 9) * 15 - 8 + r.uniform(-6, 6), 1426 + r.uniform(-16, 14)), ('Z',)) for i in range(19)]), kertas(g2, .14, .2, True), by=8, bl=9, tepi=.35); K.lapis(banyak(kotak(482, 1160, 116, 26, 6), kotak(474, 1204, 132, 20, 6)), kertas(g3, .08), by=5, bl=6, tepi=.4); o[k] = K.jadi((540, 760))
    K = Sprite(); K.lapis(E(540, 960, 92, 92), kertas('#c2402f', .06), by=12, bl=14, tepi=.5, dalam=.35); K.lapis(P(('M', 452, 934), ('C', 500, 890, 580, 890, 628, 934), ('L', 631, 976), ('C', 580, 936, 500, 936, 449, 976), ('Z',)), kertas('#ece4cd', .05), by=0, ba=0, tepi=.2, dalam=.2); K.datar(E(508, 910, 20, 12, -.5), kertas('#f3ede0'), alpha=.6); o['bola20'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(P(('M', 440, 850), ('C', 410, 690, 516, 594, 642, 594), ('C', 774, 594, 874, 690, 844, 850), ('C', 858, 980, 856, 1080, 826, 1128), ('C', 780, 1146, 700, 1130, 642, 1140), ('C', 584, 1130, 504, 1146, 458, 1128), ('C', 428, 1080, 426, 980, 440, 850), ('Z',)), kertas('#2b2024', .12, .16, True), by=14, bl=16, tepi=.4)
    K.datar(banyak(*[G(5, (642 + a * .35, 610 + abs(a) * .2), (642 + a, 720, 642 + a * 1.12, 860, 642 + a * 1.05, 1110)) for a in (-160, -110, -60, -14, 34, 84, 136, 170)]), kertas('#4d3c43'), alpha=.8)
    K.lapis(banyak(P(('M', 478, 690), ('C', 434, 640, 384, 650, 400, 700), ('C', 408, 724, 444, 722, 478, 700), ('Z',)), P(('M', 478, 694), ('C', 504, 640, 554, 632, 544, 680), ('C', 538, 706, 504, 712, 478, 700), ('Z',)), E(476, 694, 17, 17)), kertas('#a3322f', .05), by=6, bl=7); o['r_blk'] = K.jadi((642, 1080))
    K = Sprite(); K.lapis(P(('M', 462, 306), ('C', 470, 284, 610, 284, 618, 306), ('C', 626, 350, 610, 410, 600, 420), ('L', 480, 420), ('C', 470, 410, 454, 350, 462, 306), ('Z',)), pola(kawung(44), '#b98a3a', '#8a6428'), ba=0, tepi=0, dalam=0); K.lapis(P(('M', 458, 316), ('C', 480, 286, 600, 286, 622, 316), ('C', 610, 350, 470, 350, 458, 316), ('Z',)), kertas('#e0d0aa'), by=5, bl=6, tepi=.4); o['r_krah_blk'] = K.jadi((540, 300))
    K = Sprite(); K.lapis(P(('M', 380, 1560), ('C', 392, 1240, 470, 1140, 640, 1120), ('C', 810, 1140, 888, 1240, 902, 1560), ('Z',)), pola(kawung(70), '#b98a3a', '#8a6428'), by=18, bl=22); K.lapis(P(('M', 520, 1150), ('C', 560, 1096, 724, 1096, 764, 1150), ('C', 740, 1206, 544, 1206, 520, 1150), ('Z',)), kertas('#e0d0aa'), by=8, bl=9, tepi=.45); K.datar(G(5, (642, 1200), (640, 1560)), kertas('#6b4c1c'), alpha=.5); o['r_badan_blk'] = K.jadi((642, 1400)); return o
def rara_punggung(im, cam, xy, s, t, rot=0.0, badan=True):
    """Rara dari belakang, setengah badan; poros dagu"""
    c = di(cam, (642, 1080), xy, s); f = 1 + .007 * math.sin(t * 2.2 + 1); badan and tempel(im, S['r_badan_blk'], sy=f, cam=c); tempel(im, S['r_blk'], rot=rot + .012 * halus(t, 1.3), dy=-(f - 1) * 330, cam=c)
def rara_belakang(im, cam, xy, s, t, kiri=(-98, 262), kanan=(98, 262), rot=0.0, tkanan='bulat', tkiri='bulat'):
    """badan utuh dari belakang; xy = pangkal leher"""
    h = orang(im, cam, 'r', xy, s, t, kiri=kiri, kanan=kanan, depan=(), kepala='kosong', tkanan=tkanan, tkiri=tkiri); tempel(im, S['r_krah_blk'], dx=xy[0] - 540, dy=xy[1] - 300, sx=s, cam=cam); tempel(im, S['r_blk'], rot=rot + .012 * halus(t, 1.3), cam=di(cam, (642, 1080), h['kepala'], s)); return h
@sprite('r_poni_b')
def _poni_balik(): sp = S['r_poni']; w = sp['im'].shape[1]; return dict(r_poni_b=dict(im=sp['im'][:, ::-1].copy(), x=2 * 642 - sp['x'] - w, y=sp['y'], p=sp['p']))
def rara_pantul(im, cam, xy, s, t, **k):
    """pantulan Rara: pitanya di sisi yang sama dengan punggungnya"""
    lama = S['r_poni']; S['r_poni'] = S['r_poni_b']
    try: return orang(im, cam, 'r', xy, s, t, **k)
    finally: S['r_poni'] = lama
def tunjuk(im, cam, h, tg, s, t): x, y, r = h['kanan']; TG.tangan(im, cam, tg, (x, y), s, r + math.pi, .3, [.0, .95, 1.0, 1.0, .8], t, potong=1266)
def sapu(im, cam, xy, s, rot=0.0, hantu=False): tempel(im, S['sp20_h' if hantu else 'sp20'], dx=xy[0] - 540, dy=xy[1] - 760, sx=s, rot=rot, cam=cam)
def bola(im, cam, xy, s, rot=0.0): tempel(im, S['bola20'], dx=xy[0] - 540, dy=xy[1] - 960, sx=s, rot=rot, cam=cam)
def pakmin(im, cam, n, xy, s, t, kepala=None, senyum=False, sapu_=None, tanpa=(), **k):
    """Pak Min ('mn' hidup, 'mh' hantu); sapu_ = kemiringan sapu yang dipegang dua tangan (None = tidak memegang)"""
    kp = dict(kepala or {}); kp.setdefault('mulut', f'{n}_ms' if senyum else f'{n}_murung')
    if sapu_ is not None: tanpa = ('kiri', 'kanan')
    h = orang(im, cam, n, xy, s, t, kepala='kosong', tanpa=tanpa, **k); pria(im, cam, n, h['kepala'], s, t, badan=False, **kp); tempel(im, S[n + '_ikat'], rot=kp.get('rot', 0) + .011 * halus(t, 1.2, 4), cam=di(cam, (540, 1015), h['kepala'], s))
    if sapu_ is not None: pegang_sapu(im, cam, n, xy, s, t, sapu_)
    return h
def pegang_sapu(im, cam, n, xy, s, t, a):
    """sapu di depan badan, dua tangan di gagangnya; a = ayunan (radian)"""
    P0 = (xy[0] + 34 * s, xy[1] + 250 * s); tempel(im, S['sp20_h' if n == 'mh' else 'sp20'], dx=P0[0] - 540, dy=P0[1] - 560, sx=.80 * s, rot=a, cam=cam, p=(540, 560)); f = lambda d: (34 - d * math.sin(a), 250 + d * math.cos(a)); [orang_lengan(im, cam, n, xy, s, t, q, f(d)) for q, d in (('kiri', 92), ('kanan', -56))]
def muka_min(im, cam, n, dagu, s, t, senyum=False, **kp):
    kp.setdefault('mulut', f'{n}_ms' if senyum else f'{n}_murung'); pria(im, cam, n, dagu, s, t, badan=False, **kp); tempel(im, S[n + '_ikat'], rot=kp.get('rot', 0) + .011 * halus(t, 1.2, 4), cam=di(cam, (540, 1015), dagu, s))
# ---------------------------------------------------------------- ruang depan & kaca
@sprite('k20_ruang', 'k20_pantul', 'k20_bingkai', 'k20_kilat', 'k20_retak', 'k20_lubang', 'k20_pecah', 'k20_meja')
def _ruang20():
    o = {}; x, y, w, h = KC; W3 = ('#8a5648', '#814f42', '#925d4e'); K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#4b2f28', .07), ba=0, tepi=0, dalam=0); _papan(K, -20, 1420, W3, n=8, seed=9); K.lapis(kotak(-20, 200, 1120, 46), kertas('#5a3a28', .08, .14), by=12, bl=14, tepi=.4); K.lapis(kotak(-20, 1396, 1120, 32), kertas('#4a3022', .08, .12), by=6, bl=7); _lantai18(K, 1420, '#6f5640', '#3f2d20')
    K.lapis(kotak(96, 520, 210, 270, 5), kertas('#4f3422', .08, .14), by=10, bl=12, tepi=.45); K.lapis(kotak(116, 540, 170, 230), kertas('#cbb98f', .06), by=0, ba=0, tepi=.2, dalam=.2); K.lapis(P(('M', 116, 700), ('C', 160, 620, 190, 700, 214, 660), ('C', 236, 630, 262, 690, 286, 676), ('L', 286, 770), ('L', 116, 770), ('Z',)), kertas('#6c8060', .08), by=4, bl=5, ba=.4); K.lapis(E(236, 592, 20, 20), kertas('#c2632f'), by=0, ba=0, tepi=.3); o['k20_ruang'] = opak(K)
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#2f3f45', .06), ba=0, tepi=0, dalam=0); _papan(K, -20, 1330, ('#5d6f74', '#55676c', '#64777c'), n=10, seed=4); K.lapis(kotak(530, 560, 200, 790), kertas('#33434a', .08, .1), by=10, bl=12, tepi=.35); K.lapis(kotak(548, 580, 164, 770), kertas('#1a2328', .05), ba=0, tepi=0, dalam=.2); K.lapis(kotak(-20, 1318, 1120, 26), kertas('#33434a', .08), by=5, bl=6); _lantai18(K, 1340, '#4f5c5c', '#2f3b3d'); K.datar(G(4, (820, 200), (820, 440)), kertas('#1c2528')); K.lapis(poli((776, 486), (864, 486), (842, 440), (798, 440)), kertas('#6d8086', .06), by=6, bl=7); K.lapis(E(820, 498, 22, 24), kertas('#ece6c4', .04), by=2, bl=4, tepi=.4); o['k20_pantul'] = opak(K)
    lub = topeng(kotak(x, y, w, h, 10)); K = Sprite(); K.lapis(P(('M', x - 54, y + h + 56), ('L', x - 54, y - 40), ('C', x - 20, y - 60, x + 40, y - 56, x + 90, y - 92), ('C', x + 160, y - 140, x + w - 160, y - 140, x + w - 90, y - 92), ('C', x + w - 40, y - 56, x + w + 20, y - 60, x + w + 54, y - 40), ('L', x + w + 54, y + h + 56), ('Z',)), kertas('#6d4426', .08, .16), by=16, bl=19, tepi=.5, potong=1 - lub); K.datar(lambda c: (c.set_line_width(8), c.rectangle(x - 26, y - 24, w + 52, h + 48), c.stroke()), kertas('#b07c3f'), alpha=.75)
    K.lapis(banyak(*[E(XK + s * q, y - 62 + abs(q) * .10, 26, 12, s * .5) for q in (30, 82, 134) for s in (-1, 1)], E(XK, y - 72, 20, 20)), kertas('#b07c3f', .08, .1), by=5, bl=6, tepi=.5); K.lapis(poli((x - 80, y + h + 40), (x + w + 80, y + h + 40), (x + w + 92, y + h + 86), (x - 92, y + h + 88)), kertas('#5a371f', .08, .14), by=12, bl=13, tepi=.45); o['k20_bingkai'] = K.jadi((XK, YK))
    K = Sprite(); [K.lapis(poli((x + a, y), (x + a + l, y), (x + a + l - 250, y + h), (x + a - 250, y + h)), kertas('#cfe0e2', .04), ba=0, tepi=0, dalam=0, alpha=.20, potong=lub) for a, l in ((150, 46), (230, 16), (470, 60), (640, 22))]; o['k20_kilat'] = K.jadi((XK, YK))
    r = np.random.default_rng(21); cx, cy = KC[0] + 118, 520; n = 13; A = np.sort(np.linspace(0, math.tau, n, endpoint=False) + r.uniform(-.15, .15, n)); R1 = [(cx + q * math.cos(a), cy + q * 1.1 * math.sin(a)) for a, q in zip(A, r.uniform(96, 190, n))]; K = Sprite(); K.lapis(poli(*[p for a, p1, p2 in zip(A, R1, R1[1:] + R1[:1]) for p in (p1, ((p1[0] + p2[0]) / 2 * .55 + cx * .45, (p1[1] + p2[1]) / 2 * .55 + cy * .45))]), kertas('#17110f', .05), by=-5, bl=8, tepi=.7, dalam=.1, potong=lub); o['k20_lubang'] = K.jadi((XK, YK))
    K = Sprite(); L = []
    for i, p in enumerate(R1): a = A[i]; q = r.uniform(260, 620); m = (p[0] + q * .5 * math.cos(a) + r.uniform(-30, 30), p[1] + q * .5 * math.sin(a) + r.uniform(-30, 30)); L.append((p, m, (p[0] + q * math.cos(a), p[1] + q * math.sin(a))))
    K.lapis(banyak(*[G(4.5, *l) for l in L], *[G(3, L[i][1], L[(i + 1) % n][1]) for i in range(0, n, 2)]), kertas('#e4eeee'), by=2, bl=3, ba=.5, tepi=.2, dalam=0, kasar=.5, potong=lub); o['k20_retak'] = K.jadi((XK, YK))
    K = Sprite(); q = []
    for i in range(17): a, b, z = XK + r.uniform(-330, 250), 1500 + r.uniform(-46, 110), r.uniform(18, 50); t = r.uniform(0, 6); q.append(poli(*[(a + z * math.cos(t + j * 2.1) * r.uniform(.7, 1.2), b + z * .55 * math.sin(t + j * 2.1)) for j in range(3)]))
    K.lapis(banyak(*q), kertas('#b9cfd3', .05), by=6, bl=7, tepi=.8, dalam=.1); o['k20_pecah'] = K.jadi((XK, 1540))
    K = Sprite(); K.lapis(banyak(kotak(88, 1100, 26, 420), kotak(286, 1100, 26, 420)), kertas('#5b3b22', .08, .12), by=9, bl=10, tepi=.4); K.lapis(kotak(60, 1068, 280, 38, 5), kertas('#8a6541', .08, .15), by=11, bl=12, tepi=.5); K.lapis(P(('M', 168, 1070), ('C', 140, 1040, 150, 980, 180, 960), ('L', 180, 934), ('L', 220, 934), ('L', 220, 960), ('C', 250, 980, 260, 1040, 232, 1070), ('Z',)), kertas('#4f7a7a', .06), by=8, bl=9, tepi=.5); K.lapis(banyak(*[G(5, (200, 940), (200 + a, 880, 200 + a * 1.4, 850, 200 + a * 1.5, 830)) for a in (-40, -10, 26, 50)]), kertas('#5d7a45'), by=4, bl=5); K.lapis(banyak(*[E(200 + a * 1.5, 826, 24, 22) for a in (-40, -10, 26, 50)]), kertas('#d9b24a', .08), by=5, bl=6, tepi=.4); o['k20_meja'] = K.jadi((200, 1500)); return o
def kaca(im, cam, isi=None, retak=False, kilat=1.0, biru=1.0, redup=1.0):
    """gambar isi kaca (isi(lapisan) menggambar yang tampak di dalam), kilau, retak, lalu bingkainya"""
    lp = kosong('k20_pantul', cam); isi and isi(lp); lp = np.clip(lp.astype(np.float32) * np.float32([1.06 * biru, 1.0, .90]) * redup, 0, 255).astype(np.uint8); x, y, w, h = KC; x0, y0 = layar(cam, x - 6, y - 6); x1, y1 = layar(cam, x + w + 6, y + h + 6); x0, x1 = (int(min(W, max(0, q))) for q in (x0, x1)); y0, y1 = (int(min(H, max(0, q))) for q in (y0, y1)); im[y0:y1, x0:x1] = lp[y0:y1, x0:x1]
    tempel(im, S['k20_kilat'], cam=cam, alpha=kilat)
    if retak: tempel(im, S['k20_lubang'], cam=cam); tempel(im, S['k20_retak'], cam=cam)
    tempel(im, S['k20_bingkai'], cam=cam)
def ruang20(cam, t, isi=None, meja=True, **k): im = kosong('k20_ruang', cam); kaca(im, cam, isi, **k); meja and tempel(im, S['k20_meja'], cam=cam); return im
def danu(im, cam, xy, s, t, kepala=None, **k): return orang(im, cam, 'dn', xy, s, t, kepala=dict(kepala or {}), **k)
def telapak_kaca(im, cam, tg, xy, s, t, cermin=1, rot=0.0, alpha=1.0): TG.tangan(im, cam, tg, xy, s, rot, .9, .06, t, cermin=cermin, gerak=.3, muka=True, potong=1330, alpha=alpha)
S['r_poni_b'], S['mn_ikat'], S['k20_ruang'], S['bp_murung']
