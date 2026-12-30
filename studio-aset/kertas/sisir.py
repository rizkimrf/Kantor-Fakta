"""CERITA 19 'Sudah Tua, Wajar' (Samarinda 1995): Rara yang rambutnya memutih, Nenek hitam-putih berambut panjang terurai, sisir kayu, ruang tengah dengan kursi goyang kosong, lorong berpintu sama.
Cacatnya punya sebab: tidak ada lagi yang menyisirkan rambut Nenek, jadi rambutnya terurai panjang. Wajahnya wajar, tanpa luka, tanpa darah.
Akhir terbuka: Nenek SELALU hitam-putih dan hanya terlihat bersama Rara; Bapak tidak pernah melihatnya. Di dekat Bapak yang ada hanya kursi goyang yang bergerak sendiri.
Denah RUANG TENGAH: kursi goyang kiri, foto keluarga di tengah atas, Bapak di kursi kanan. KAMAR RARA: sandaran kayu, weker kanan atas. LORONG: tiga pintu yang sama."""
from titip import *
from titip import _papan, _lantai18, _abu
from gim import weker
_C1 = (1, 540, 960, 540, 960)
# ---------------------------------------------------------------- rambut Rara memutih
def _putihkan(sp, w_='#dedacf'):
    im = sp['im'].astype(np.float32); a = im[:, :, 3:] / 255; c = im[:, :, :3] / np.maximum(a, .02); g = c.mean(2); merah = np.clip((c[:, :, 2] - c[:, :, 0] - 34) / 26, 0, 1); isi = np.clip((g - 6) / 9, 0, 1) * np.clip((a[..., 0] - .55) / .35, 0, 1); rel = np.clip(g / max(1, float(np.median(g[isi > .9]))), .45, 1.7)
    t = warna(w_)[None, None] / 1.6 * 255 * (1 + .34 * (rel[..., None] - 1)); k = (isi * (1 - merah))[..., None]; im[:, :, :3] = im[:, :, :3] * (1 - k) + t * a * k; return dict(sp, im=np.clip(im, 0, 255).astype(np.uint8))
def _garis(sp, f, w_, alpha, kasar=.6):
    K = Sprite(); K.datar(f, kertas(w_), kasar=kasar, alpha=alpha); t = K.jadi(sp['p']); im = sp['im'].copy(); a, b = t['x'] - sp['x'], t['y'] - sp['y']; h, w = t['im'].shape[:2]; y0, x0, y1, x1 = max(0, b), max(0, a), min(im.shape[0], b + h), min(im.shape[1], a + w); r = im[y0:y1, x0:x1].astype(np.float32); q = t['im'][y0 - b:y1 - b, x0 - a:x1 - a].astype(np.float32); m = np.clip((r[:, :, 3:] / 255 - .6) / .3, 0, 1); al = q[:, :, 3:] / 255 * m; r[:, :, :3] = r[:, :, :3] * (1 - al) + q[:, :, :3] * m; im[y0:y1, x0:x1] = np.clip(r, 0, 255).astype(np.uint8); return dict(sp, im=im)
HL = [((468, 690, 446, 770, 446, 850)), ((512, 640, 482, 700, 488, 770)), ((560, 612, 536, 680, 548, 744)), ((604, 604, 588, 670, 604, 738)), ((650, 600, 646, 670, 650, 780)), ((694, 606, 706, 670, 694, 742)), ((738, 622, 760, 690, 750, 742)), ((784, 660, 822, 730, 834, 846))]
BL_ = [(456 + i * 22, 850, 446 + i * 20, 960, 462 + i * 16, 1100) for i in range(5)] + [(828 - i * 22, 850, 838 - i * 20, 960, 822 - i * 16, 1100) for i in range(5)]
_kv = lambda q, w: G(w, (q[0], q[1]), (q[2], q[3], q[2], q[3], q[4], q[5]))
UN = 5                                                          # helai putih yang sudah ada: 0..UN; 9 = semua
@sprite(*[f'{a}_u{n}' for a in ('r_rambut', 'r_poni') for n in (1, 2, 3, 4, 5, 9)])
def _uban():
    o = {}; urut = [2, 5, 3, 6, 1]; ub = [0, 5, 2, 7, 3]
    for a in ('r_rambut', 'r_poni'):
        o[a + '_u9'] = _garis(_putihkan(S[a]), banyak(*[_kv(q, 3.2) for q in (HL if a == 'r_poni' else BL_)]), '#8f8a80', .75)
        for n in range(1, UN + 1): L = [HL[i] for i in urut[:n]] if a == 'r_poni' else [BL_[i] for i in ub[:n]]; o[f'{a}_u{n}'] = _garis(S[a], banyak(*[_kv(q, 8.5) for q in L]), '#e6e2d8', .96, .9)
    return o
class uban:
    """selama blok ini rambut Rara beruban n helai (9 = putih semua)"""
    def __init__(s, n): s.n = int(n)
    def __enter__(s):
        s.lama = {k: S[k] for k in ('r_rambut', 'r_poni')}
        if s.n: S.update({k: S[f'{k}_u{s.n}'] for k in s.lama})
    def __exit__(s, *a): S.update(s.lama)
# ---------------------------------------------------------------- Nenek berambut terurai
@sprite('nu_kepala', 'nu_rambut', 'nu_poni')
def _nenek19():
    o = {}; sp = S['n_kepala']; m = topeng(banyak(P(('M', 176, 690), ('C', 150, 520, 240, 450, 338, 450), ('C', 440, 450, 524, 520, 502, 694), ('L', 502, 980), ('L', 176, 980), ('Z',)))); h, w = sp['im'].shape[:2]; q = m[sp['y']:sp['y'] + h, sp['x']:sp['x'] + w]; o['nu_kepala'] = _abu(dict(sp, im=(sp['im'] * q[..., None]).astype(np.uint8)), 1.10)
    K = Sprite(); r = np.random.default_rng(19); bw = [('L', x, y) for x, y in ((110, 1330), (136, 1440), (164, 1346), (190, 1470), (220, 1350), (244, 1420))]; bk = [('L', x, y) for x, y in ((448, 1420), (474, 1346), (504, 1466), (532, 1350), (560, 1436), (588, 1326))]
    K.lapis(P(('M', 338, 440), ('C', 190, 436, 128, 560, 134, 720), ('C', 138, 900, 74, 1080, 90, 1360), *bw, ('C', 262, 1200, 268, 1080, 262, 980), ('C', 256, 940, 246, 920, 240, 890), ('L', 436, 890), ('C', 430, 920, 420, 940, 414, 980), ('C', 410, 1080, 420, 1200, 432, 1330), *bk, ('C', 606, 1080, 540, 900, 542, 720), ('C', 548, 560, 486, 436, 338, 440), ('Z',)), kertas('#c9c4b8', .10, .17, True), by=13, bl=15, tepi=.4)
    for s in (-1, 1):
        for i in range(9): v = i / 8; K.datar(G((4.6, 3, 3.8)[i % 3], (338 + s * (150 + 46 * v), 740 + 60 * v), (338 + s * (118 + 100 * v), 960, 338 + s * (92 + 140 * v), 1100, 338 + s * (104 + 134 * v), 1250 + (i * 53) % 110)), kertas('#5d5950' if i % 3 == 0 else '#8b867b'), alpha=.85)
    o['nu_rambut'] = K.jadi((334, 930)); K = Sprite()            # dua helai jatuh di pelipis, tidak menutupi mata
    K.lapis(banyak(P(('M', 330, 462), ('C', 214, 470, 176, 580, 180, 720), ('C', 182, 800, 160, 900, 176, 1010), ('C', 214, 900, 216, 800, 204, 716), ('C', 206, 620, 260, 560, 330, 548), ('Z',)), P(('M', 344, 462), ('C', 462, 470, 500, 580, 496, 720), ('C', 494, 800, 516, 900, 500, 1010), ('C', 462, 900, 460, 800, 472, 716), ('C', 470, 620, 414, 560, 344, 548), ('Z',))), kertas('#dad6ca', .10, .15, True), by=8, bl=9, tepi=.45)
    K.datar(banyak(*[G(3.4, (338 + s * (12 + 12 * i), 474 + 5 * i), (338 + s * (96 + 8 * i), 520, 338 + s * (130 + 6 * i), 610, 338 + s * (140 + 5 * i), 730)) for s in (-1, 1) for i in range(3)]), kertas('#837e73'), alpha=.8); o['nu_poni'] = K.jadi((334, 930)); return o
@sprite(*['ab_' + k for k in ('n_m0', 'n_m1', 'n_ms', 'n_pki', 'n_pka', 'n_kki', 'n_kka', 'tb_n', 'tk_n', 'tk_n_duduk', 'tl_n', 'tt_n_bulat', 'tt_n_buka')])
def _nenek_abu(): return {'ab_' + k: _abu(S[k], 1.08) for k in ('n_m0', 'n_m1', 'n_ms', 'n_pki', 'n_pka', 'n_kki', 'n_kka', 'tb_n', 'tk_n', 'tk_n_duduk', 'tl_n', 'tt_n_bulat', 'tt_n_buka')}
class abu19:
    def __enter__(s): s.lama = {k: S[k] for k in ('n_kepala', 'n_m0', 'n_m1', 'n_ms', 'n_pki', 'n_pka', 'n_kki', 'n_kka', 'tb_n', 'tk_n', 'tk_n_duduk', 'tl_n', 'tt_n_bulat', 'tt_n_buka')}; S.update({k: S['nu_kepala' if k == 'n_kepala' else 'ab_' + k] for k in s.lama})
    def __exit__(s, *a): S.update(s.lama)
def muka19(im, cam, xy, s, t, rot=0.0, urai=1.0, **k):
    """wajah + rambut terurai; urai 0..1 = seberapa rapi (0 = sudah disisir ke belakang)"""
    c = di(cam, (334, 930), xy, s); r = rot + .011 * halus(t, 1.1, 3); g = .012 * halus(t, 1.2, 6)
    tempel(im, S['nu_rambut'], rot=r * .5 + g, cam=c)
    with abu19(): nenek(im, cam, xy, s, t, badan=False, rot=rot, melek=k.pop('melek', True), **k)
    tempel(im, S['nu_poni'], rot=r + g * .6, cam=c)
def nenek19(im, cam, xy, s, t, kepala=None, tanpa=(), **k):
    """badan utuh, rambut terurai di depan bahu, tangan di atas rambut"""
    dp = k.pop('depan', ('kiri', 'kanan')); kp = dict(kepala or {})
    with abu19(): h = orang(im, cam, 'n', xy, s, t, kepala='kosong', tanpa=('kiri', 'kanan'), **{q: v for q, v in k.items() if q not in ('kiri', 'kanan', 'tkiri', 'tkanan')})
    muka19(im, cam, h['kepala'], s, t, **kp)
    with abu19():
        for q in dp:
            if q not in tanpa: h.update(orang_lengan(im, cam, 'n', xy, s, t, q, k.get(q, (-116 if q == 'kiri' else 116, 420)), **({'t' + q: k['t' + q]} if 't' + q in k else {})))
    return h
# ---------------------------------------------------------------- sisir, helai putih Bapak
@sprite('sisir19')
def _sisir():
    o = {}; K = Sprite(); K.lapis(banyak(*[kotak(434 + i * 15.6, 952, 8.4, 74 if 0 < i < 13 else 80, 3) for i in range(14)]), kertas('#8a5a34', .07, .14), by=5, bl=6, tepi=.45); K.lapis(P(('M', 424, 966), ('C', 430, 902, 480, 886, 540, 886), ('C', 600, 886, 650, 902, 656, 966), ('Z',)), kertas('#9a663c', .08, .16), by=8, bl=9, tepi=.55); K.datar(banyak(G(4, (452, 944), (480, 910, 600, 910, 628, 944)), *[E(486 + i * 36, 930, 5, 5) for i in range(4)]), kertas('#5b381f'), alpha=.8); o['sisir19'] = K.jadi((540, 940))
    return o
def sisir(im, cam, xy, s, rot=0.0, alpha=1.0): tempel(im, S['sisir19'], dx=xy[0] - 540, dy=xy[1] - 940, sx=s, rot=rot, cam=cam, alpha=alpha)
def tangan_sisir(im, cam, xy, s, t, rot=1.45, cermin=-1, tg='tw'):
    """tangan pucat menjepit sisir; xy = tengah punggung sisir; gigi sisir ke bawah. rot = arah jari"""
    c, q = math.cos(rot), math.sin(rot); d = 214 * s; sisir(im, cam, xy, 1.02 * s); TG.tangan(im, cam, tg, (xy[0] - d * q, xy[1] - 16 * s + d * c), .80 * s, rot, .22, [.52, .50, .54, .60, .34], t, cermin=cermin, gerak=.35)
@sprite('bp_kepala_u1', 'bp_kepala_u2')
def _kepala_uban(): q = [(490, 500, 424, 548, 384, 680), (590, 500, 656, 548, 696, 680)]; return {f'bp_kepala_u{n}': _garis(S['bp_kepala'], banyak(*[_kv(v, 12) for v in q[:n]]), '#e9e5da', .96, .9) for n in (1, 2)}
class uban_bapak:
    """selama blok ini rambut Bapak beruban n helai"""
    def __init__(s, n): s.n = n
    def __enter__(s): s.lama = S['bp_kepala']; S['bp_kepala'] = S[f'bp_kepala_u{s.n}']
    def __exit__(s, *a): S['bp_kepala'] = s.lama
# ---------------------------------------------------------------- ruang tengah, lorong, foto berdua
JD19 = (742, 380, 270, 400)
@sprite('rt_latar', 'rt_goyang', 'rt_kursi', 'rt_koran', 'lr_latar')
def _ruang19():
    o = {}; K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#4b5a55', .07), ba=0, tepi=0, dalam=0); _papan(K, -20, 1420, ('#7d8f7f', '#748676', '#869887'), n=8, seed=5); K.lapis(kotak(-20, 214, 1120, 46), kertas('#6f4e34', .08, .14), by=12, bl=14, tepi=.4)
    x, y, w, h = JD19; K.lapis(kotak(x - 32, y - 32, w + 64, h + 64), kertas('#6b4a2f', .08, .15), by=14, bl=16, tepi=.45); K.lapis(kotak(x, y, w, h), kertas('#dfe0c8', .05), ba=0, tepi=0, dalam=.15); K.lapis(P(('M', x, y + 260), ('C', x + 60, y + 210, x + 110, y + 270, x + 160, y + 240), ('C', x + 200, y + 220, x + 240, y + 260, x + w, y + 236), ('L', x + w, y + h), ('L', x, y + h), ('Z',)), kertas('#8fa27d', .08), by=4, bl=7, ba=.3); K.lapis(banyak(kotak(x + w / 2 - 8, y, 16, h), kotak(x, y + h * .5 - 7, w, 14)), kertas('#6b4a2f', .08, .1), by=5, bl=6, ba=.5)
    for s in (0, 1): a = x - 30 + s * (w + 60); d = 1 if s == 0 else -1; K.lapis(P(('M', a, y - 36), ('L', a + d * 104, y - 36), ('C', a + d * 88, y + 140, a + d * 40, y + 250, a + d * 34, y + h + 20), ('L', a - d * 8, y + h + 26), ('Z',)), pola(kawung(56), '#a5503c', '#dcb070'), by=8, bl=10, tepi=.4, dalam=.2)
    K.lapis(kotak(-20, 1392, 1120, 32), kertas('#5b3f2a', .08, .12), by=6, bl=7); _lantai18(K, 1418, '#8a6342', '#4b3422'); o['rt_latar'] = opak(K)
    K = Sprite()                                                 # kursi goyang rotan, tampak depan agak menyerong; poros di lantai (270,1560)
    K.lapis(banyak(G(20, (120, 1532), (150, 1590, 390, 1590, 420, 1532))), kertas('#6a4425', .08, .14), by=9, bl=10, tepi=.45); K.lapis(banyak(G(20, (162, 1330), (156, 1560)), G(20, (378, 1330), (384, 1560))), kertas('#7a5230', .08, .14), by=8, bl=9, tepi=.45)
    K.lapis(P(('M', 152, 1330), ('C', 130, 1100, 140, 930, 190, 880), ('C', 230, 850, 310, 850, 350, 880), ('C', 400, 930, 410, 1100, 388, 1330), ('Z',)), kertas('#8f6337', .08, .14), by=13, bl=15, tepi=.45); K.lapis(P(('M', 180, 1310), ('C', 164, 1110, 172, 960, 208, 914), ('C', 240, 892, 300, 892, 332, 914), ('C', 368, 960, 376, 1110, 360, 1310), ('Z',)), pola(banyak(lurik(26, .3, 0), lambda c: [(c.set_line_width(8), c.move_to(0, v), c.line_to(W, v), c.stroke()) for v in range(0, H, 26)]), '#c79f63', '#8f6a3c'), by=-4, bl=7, tepi=.3)
    K.lapis(poli((138, 1322), (402, 1318), (428, 1376), (112, 1382)), kertas('#7a5230', .08, .14), by=11, bl=12, tepi=.5); K.lapis(P(('M', 160, 1336), ('C', 200, 1296, 340, 1294, 380, 1334), ('L', 392, 1356), ('L', 148, 1360), ('Z',)), pola(parang(46), '#5c2430', '#93594a'), by=8, bl=9, tepi=.4); K.lapis(banyak(G(17, (150, 1180), (110, 1186), (104, 1200), (112, 1370)), G(17, (390, 1180), (430, 1186), (436, 1200), (428, 1370))), kertas('#7a5230', .08, .14), by=8, bl=9, tepi=.45); o['rt_goyang'] = K.jadi((270, 1580))
    K = Sprite(); K.lapis(banyak(kotak(620, 830, 26, 700), kotak(894, 830, 26, 700)), kertas('#5b3b22', .08, .12), by=9, bl=10, tepi=.4); K.lapis(banyak(*[kotak(632, v, 276, 40, 6) for v in (850, 930, 1010)]), kertas('#7a5230', .08, .15), by=8, bl=9, tepi=.4); K.lapis(poli((606, KJ - 6), (934, KJ - 6), (956, KJ + 34), (584, KJ + 36)), kertas('#8a6541', .08, .15), by=11, bl=12, tepi=.5); K.lapis(banyak(kotak(600, KJ + 30, 28, 330), kotak(912, KJ + 30, 28, 330)), kertas('#6a4629', .08, .12), by=8, bl=9, tepi=.4); o['rt_kursi'] = K.jadi((770, KJ))
    K = Sprite(); K.lapis(P(('M', 330, 830), ('L', 536, 850), ('L', 540, 1110), ('L', 336, 1088), ('Z',)), kertas('#d8d1bb', .06, .04), by=11, bl=13, tepi=.5); K.lapis(P(('M', 540, 850), ('L', 748, 828), ('L', 742, 1086), ('L', 540, 1110), ('Z',)), kertas('#cdc6b0', .06, .04), by=11, bl=13, tepi=.5); K.datar(banyak(*[G(7, (356 + a, 866 + a * .09), (508, 880)) for a in (0,)], G(7, (568, 880), (720, 864)), *[G(3.4, (356, 902 + i * 22), (510, 916 + i * 22)) for i in range(8)], *[G(3.4, (566, 916 + i * 22), (720, 900 + i * 22)) for i in range(8)]), kertas('#5a554b'), kasar=.5, alpha=.75); K.lapis(kotak(596, 950, 90, 74, 3), kertas('#8f8a7c', .06), by=2, bl=3, ba=.4); o['rt_koran'] = K.jadi((540, 970))
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#2f353c', .07), ba=0, tepi=0, dalam=0); _papan(K, -20, 1420, ('#59626b', '#525b64', '#606972'), n=9, seed=7)
    for i, a in enumerate((60, 410, 760)):                       # tiga pintu yang persis sama
        K.lapis(kotak(a - 26, 470, 312, 960), kertas('#4c3524', .08, .15), by=13, bl=15, tepi=.45); K.lapis(kotak(a, 496, 260, 930), kertas('#7a5638', .08, .16), by=-4, bl=8, tepi=.3, dalam=.2); K.lapis(banyak(kotak(a + 34, 550, 192, 320, 4), kotak(a + 34, 930, 192, 410, 4)), kertas('#6b4a30', .08, .15), by=-5, bl=7, tepi=.35); K.lapis(E(a + 226, 946, 15, 15), kertas('#b79a5a', .06), by=5, bl=6, tepi=.6)
    K.lapis(kotak(-20, 1412, 1120, 26), kertas('#3a2a20', .08, .12), by=6, bl=7); _lantai18(K, 1434, '#6a4d3c', '#3a281e'); o['lr_latar'] = opak(K); return o
def goyang19(im, cam, t, k=1.0): tempel(im, S['rt_goyang'], rot=.055 * k * math.sin(t * 2.5), cam=cam)
_ft = {}
def foto_berdua():
    """foto keluarga: Bapak di kanan, Rara di kiri, di tengahnya ada kursi yang kosong. Poros paku (540,700)"""
    if not _ft:
        w, h = 520, 400; x0, y0 = 540 - w / 2, 760; K = Sprite(); K.lapis(kotak(x0 - 36, y0 - 36, w + 72, h + 72), kertas('#4b2f1f', .07, .14), by=12, bl=14, tepi=.45); K.lapis(kotak(x0 - 12, y0 - 12, w + 24, h + 24), kertas('#d8cdb2', .05), by=3, bl=4, ba=.5); K.datar(kotak(x0, y0, w, h), kertas('#8c7a5c', .06), kasar=1); sp = K.jadi((540, 700)); g = np.zeros((H, W, 3), np.uint8); g[:] = tuple(int(q) for q in warna('#a08d6c') / 1.6 * 255)
        tempel(g, S['rt_goyang'], dx=540 - 270, dy=1150 - 1580, sx=.52); orang(g, C0, 'bp', (700, 940), .40, .4, kiri=(-120, 420), kanan=(120, 420), kepala=dict(sipit=.4)); orang(g, C0, 'r', (385, 1000), .40, .4, kiri=(-98, 262), kanan=(98, 262), kepala=dict(senyum=True)); c = rona('#d9bf94', .22, .95)(g.astype(np.float32)); im = sp['im']; ax, ay = int(x0 - sp['x']), y0 - sp['y']; im[ay:ay + h, ax:ax + w, :3] = np.clip(c[y0:y0 + h, int(x0):int(x0) + w], 0, 255).astype(np.uint8); _ft['f'] = sp
    return _ft['f']
def ruang19(cam, t, goyang=1.0, foto=True, kursi=True):
    im = kosong('rt_latar', cam); foto and tempel(im, foto_berdua(), dx=440 - 540, dy=330 - 700, sx=.62, cam=cam); goyang19(im, cam, t, goyang); kursi and tempel(im, S['rt_kursi'], cam=cam); return im
def bapak19(im, cam, s, t, koran=0.0, **k):
    """Bapak duduk di kursi kanan; koran 0 = tidak ada, 1 = terbuka di depan dada"""
    xy = (770, duduk_y(s)); h = tokoh18(im, cam, 'om' if False else 'bp', xy, s, t, True, tanpa=('kiri', 'kanan') if koran else (), **k)
    if koran: tempel(im, S['rt_koran'], dx=xy[0] - 540, dy=xy[1] + 260 * s - 970, sx=.80 * s, rot=.012 * math.sin(t * 1.4), cam=cam); [orang_lengan(im, cam, 'bp', xy, s, t, q, (sg * 158, 262)) for q, sg in (('kiri', -1), ('kanan', 1))]
    return h
def lorong19(cam, t): return kosong('lr_latar', cam)
def kamar19(cam, t, jam=2.0, sandaran=True):
    im = kosong('kr_dinding', cam); weker(im, cam, (900, 478), .56, jam, t); sandaran and tempel(im, S['ka_sandaran'], cam=cam); return im
S['bp_kepala_u1'], S['ab_n_m0'], S['nu_kepala'], S['r_poni_u9'], S['bp_murung']
foto_berdua()                                                    # dibuat saat dimuat, supaya cek_gerak.py tidak membaca tokoh di dalam foto sebagai lompatan
