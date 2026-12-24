"""PANGGUNG untuk tokoh badan utuh: dipan tinggi + kolong, lantai, potret keluarga, telapak besar. (24 Des sore)"""
from benda_duka import *
from tokoh import *
import tangan as TG
import benda as B_
LT = 1395                                                       # garis lantai
@sprite('kolong_gelap', 'dipan', 'lantai')
def _dipan():
    o = {}; K = Sprite(); K.lapis(kotak(-9, 1120, W + 18, LT - 1112), kertas('#0f0b0b', .06, .05), ba=0, tepi=0, dalam=0); o['kolong_gelap'] = K.jadi((540, LT))
    K = Sprite()
    for x in (34, 972): K.lapis(poli((x, 1130), (x + 74, 1130), (x + 66, LT + 26), (x + 8, LT + 26)), kertas('#4b2f20', .07, .12), by=10, bl=12)
    K.lapis(poli((-60, 1098), (1140, 1090), (1140, 1158), (-60, 1164)), kertas('#5d3b28', .07, .15), by=16, bl=18, ba=.75); K.lapis(poli((-60, 1112), (1140, 1104), (1140, 1112), (-60, 1120)), kertas('#7a5236', .06, .1), by=0, ba=0, tepi=0, dalam=0)
    hem = [('L', 1140 - i * 60, 1108 + (16 if i % 2 else -4)) for i in range(0, 21)]; K.lapis(P(('M', -60, 1012), ('C', 200, 1000, 420, 1018, 620, 1008), ('C', 820, 1000, 980, 1014, 1140, 1006), *hem, ('Z',)), pola(kawung(74), '#b9b19c', '#8f9782'), by=10, bl=12); o['dipan'] = K.jadi((540, LT))
    K = Sprite(); K.lapis(kotak(-9, LT, W + 18, 540), kertas('#4a3324', .07, .12), by=0, ba=0, tepi=.3, dalam=0)
    for j, y in enumerate((LT, LT + 74, LT + 168, LT + 282, LT + 420)):
        h = (74, 94, 114, 138, 170)[j]; sw = (190, 230, 280, 340, 420)[j]; of = (0, -90, -40, -150, -60)[j]
        for i in range(-1, 8): x = of + i * sw; K.lapis(poli((x, y), (x + sw - 4, y), (x + sw - 4, y + h), (x, y + h)), kertas(('#553a28', '#4b3222', '#5c402c', '#503626')[(i + j) % 4], .08, .17), by=3, bl=3, ba=.45, tepi=.10, dalam=.10)
    o['lantai'] = K.jadi((540, LT)); return o
def lantai(im, cam, y=LT):
    tempel(im, S['lantai'], dy=y - LT, cam=cam); yb = int(layar(cam, 0, y + 500)[1])
    if 8 < yb < H: im[yb:] = im[yb - 8:yb - 3].mean((0, 1)).astype(np.uint8)
_ptr = {}
def potret(n, lirik=None, tutup=False):
    """foto keluarga dengan tokoh proporsi baru (poros paku 540,714 seperti foto_*)"""
    kc = (n, lirik, tutup)
    if kc not in _ptr:
        w, h = 300, 372; x0, y0 = 390, 774; K = Sprite(); K.lapis(kotak(x0 - 34, y0 - 34, w + 68, h + 68), kertas('#4b2f1f', .07, .14), by=12, bl=14); K.lapis(kotak(x0 - 12, y0 - 12, w + 24, h + 24), kertas('#d8cdb2', .05), by=3, bl=4, ba=.5); K.datar(kotak(x0, y0, w, h), kertas('#8c7a5c', .06), kasar=1); sp = K.jadi((540, 714)); g = np.zeros((H, W, 3), np.uint8); g[:] = tuple(int(q) for q in warna('#a08d6c') / 1.6 * 255); q = dict(n=(540, 1026, .54), r=(540, 1036, .53), pm=(540, 1028, .55), kk=(540, 1026, .55), om=(540, 1028, .55), bp=(540, 1028, .55))[n]
        orang(g, C0, n, q[:2], q[2], .4, kiri=(-120, 420), kanan=(120, 420), kaki=None, kepala=dict(tutup=1.0) if tutup else dict(lirik=lirik) if lirik else dict(senyum=True) if n in ('r',) else None); c = rona('#d9bf94', .20, .95)(g.astype(np.float32)); im = sp['im']; ax, ay = x0 - sp['x'], y0 - sp['y']; im[ay:ay + h, ax:ax + w, :3] = np.clip(c[y0:y0 + h, x0:x0 + w], 0, 255).astype(np.uint8); _ptr[kc] = sp
    return _ptr[kc]
def telapak(im, cam, n, xy, s, rot, tekuk=.3, t=0, lengan_=None, sebar=.8, cermin=-1, gerak=1.0):
    """telapak tangan terbuka (sisi dalam) untuk memberi/memegang benda"""
    TG.tangan(im, cam, n, xy, s, rot, sebar, tekuk, t, cermin=cermin, gerak=gerak, muka=True)
    if lengan_: lengan(im, cam, lengan_, (xy[0] - 60 * s * math.sin(rot), xy[1] + 60 * s * math.cos(rot)), s * .98, rot)

def redam_kolong(im, cam, y0=1160, y1=1290, g=.0):
    """benda yang keluar dari kolong muncul perlahan dari gelap (panggil sebelum menempel dipan)"""
    a, b = int(layar(cam, 0, y0)[1]), int(layar(cam, 0, y1)[1]); a_, b_ = max(0, a), min(H, b); c_ = max(0, int(layar(cam, 0, 1124)[1]))
    if a_ > c_: im[c_:min(H, a_)] = (9, 7, 6)
    if b_ > a_: r = ((np.arange(a_, b_) - a) / max(1, b - a)).astype(np.float32); r = np.clip(r, g, 1)[:, None, None]; im[a_:b_] = (im[a_:b_] * r + np.float32([9, 7, 6]) * (1 - r)).astype(np.uint8)
def kamar_dipan(cam, k=.86): im = kosong('bg_kamar', jaga((1 + (cam[0] - 1) * k, 540 + (cam[1] - 540) * k, 960 + (cam[2] - 960) * k, 540, 960), (0, 0, W, 1900))); lantai(im, cam); tempel(im, S['kolong_gelap'], cam=cam); return im

# ---------------------------------------------------------------- LOGIKA RUANG (catatan Bos 24 Des 15.49): satu rumah, letak pintu/jendela/lampu/gembok sama di semua adegan; hanya hantu yang boleh mengubahnya
def lorong_dari_dalam(cam, x=540, y=925, z=.66):
    """lorong yang sama dilihat dari dalam kamar belakang: papan lantai & dinding menyempit menjauh, ujungnya bukaan gelap ke ruang tengah"""
    c = (cam[0] * z, 540, 960, *layar(cam, x, y)); im = np.zeros((H, W, 3), np.uint8); tempel(im, S['bg_lorong'], cam=c); tempel(im, S['kusen'], cam=c); return im
def daun_buka(im, cam, th, D=1500, cy=925, x0=262, y0=330, w=556, h=1190):
    """daun pintu hijau berengsel di kiri kusen, terayun ke dalam kamar (ke arah penonton) dengan perspektif sungguhan; th 0 = tertutup"""
    def pr(r, y): f = D / (D - r * math.sin(th)); return layar(cam, 540 + (x0 + r * math.cos(th) - 540) * f, cy + (y - cy) * f)
    q = np.float32([pr(0, y0), pr(w, y0), pr(w, y0 + h), pr(0, y0 + h)])
    if abs(q[1][0] - q[0][0]) < 3: return
    sp = S['daun' if q[1][0] > q[0][0] else 'daun_luar']; a, b = x0 - sp['x'], y0 - sp['y']; M = cv2.getPerspectiveTransform(np.float32([(a, b), (a + w, b), (a + w, b + h), (a, b + h)]), q); r = cv2.warpPerspective(sp['im'], M, (W, H), flags=cv2.INTER_LINEAR); al = cv2.cvtColor(r[:, :, 3], cv2.COLOR_GRAY2BGR); im[:] = cv2.add(cv2.multiply(im, 255 - al, scale=1 / 255), r[:, :, :3])
_sbk = {}
def potret_sobek():
    """foto Kakek yang disobek Paman: (bingkai + separuh kiri, separuh kanan, foto utuh berbekas sobekan, bayangan separuh kanan). Garisnya sama dengan garis di wajah hantunya."""
    if not _sbk:
        sp = potret('kk'); im = sp['im']; w, h = 300, 372; ax, ay = 390 - sp['x'], 774 - sp['y']; ys = np.arange(h); r = np.random.default_rng(8); ty = np.linspace(500, 1056, 26); tx = 548 + r.uniform(-15, 15, 26); r2 = np.random.default_rng(3); ty = np.concatenate([ty, np.linspace(1080, 1260, 9)]); tx = np.concatenate([tx, 548 + np.cumsum(r2.uniform(-12, 16, 9))])
        xs = 150 + (np.interp(1016 + (ys + 774 - 1026) / .55, ty, tx) - 540) * .55; d = np.arange(w)[None, :] - xs[:, None]; ki = np.clip(.5 - d, 0, 1)[..., None].astype(np.float32); put = np.float32([200, 218, 226]) / 1.6 * .86; ft = im[ay:ay + h, ax:ax + w, :3].astype(np.float32); alas = kertas('#2f231a', .10, .10); alas = np.broadcast_to(alas, (H, W, 3))[774:774 + h, 390:390 + w] / 1.6 * 255
        rim = lambda c, l: np.clip(1 - np.abs(d - c) / l, 0, 1)[..., None]; byg = np.clip(1 - d / 26, 0, 1)[..., None] * .55
        a = im.copy(); L_ = ft * (1 - rim(-3.5, 5)) + put * rim(-3.5, 5); a[ay:ay + h, ax:ax + w, :3] = np.clip(alas * (1 - byg) * (1 - ki) + L_ * ki, 0, 255); R_ = ft * (1 - rim(3.5, 5)) + put * rim(3.5, 5); b = np.dstack([R_ * (1 - ki), (1 - ki) * 255]); c = im.copy(); c[ay:ay + h, ax:ax + w, :3] = np.clip(ft * (1 - rim(0, 3.4) * .85) + put * rim(0, 3.4) * .85, 0, 255)
        mk = lambda q, x, y, p: dict(im=np.clip(q, 0, 255).astype(np.uint8), x=x, y=y, p=p); g = cv2.GaussianBlur(np.pad((1 - ki[..., 0]) * 255, 20), (0, 0), 7); _sbk['v'] = (mk(a, sp['x'], sp['y'], sp['p']), mk(b, 390, 774, (690, 1010)), mk(c, sp['x'], sp['y'], sp['p']), mk(np.dstack([g * 0, g * 0, g * 0, g * .6]), 370, 754, (690, 1010)))
    return _sbk['v']
@sprite('meja_atas')
def _meja_atas():
    """permukaan meja makan dari dekat (kain yang sama), garis tepi jauh di y=700"""
    K = Sprite(); K.lapis(P(('M', -60, 704), ('C', 200, 694, 420, 706, 620, 698), ('C', 820, 692, 980, 704, 1140, 696), ('L', 1140, 1980), ('L', -60, 1980), ('Z',)), pola(megamendung(210), '#8f3f3a', '#c08d6d'), by=-12, bl=20, tepi=.4, dalam=.1); return dict(meja_atas=K.jadi((540, 700)))

# ---------------------------------------------------------------- KAMERA TANPA LOMPATAN (catatan Bos 24 Des 16.25: gerak patah-patah): potong keras ke bidikan baru, di dalam bidikan kamera hanya mendorong pelan
def bidik(u, T, *K, batas=(0, 0, W, H)):
    """K = ((t mulai, (z,x,y) awal, (z,x,y) akhir), ...) -> (kamera, nomor bidikan)"""
    i = max([0] + [k for k, q in enumerate(K) if u >= q[0] - 1e-6]); t0, a, b = K[i]; t1 = K[i + 1][0] if i + 1 < len(K) else max(T, t0 + .1); e = min(1.15, max(0, (u - t0) / (t1 - t0))); e = .8 * e + .2 * (1 - (1 - min(1, e)) ** 2)
    KAM.clear(); return jaga((math.exp(campur(math.log(a[0]), math.log(b[0]), e)) * (1 + .0016 * halus(u, 1.0)), campur(a[1], b[1], e) + 1.6 * halus(u, .7, 3), campur(a[2], b[2], e) + 1.6 * halus(u, .8, 5), W / 2, H / 2), batas), i
def getar(cam, e, g=10, f=7.0):
    """guncangan sesudah hantaman: halus & mereda (bukan acak per bingkai)"""
    return cam if e < 0 or e > 1.2 else (cam[0], cam[1] + g / cam[0] * math.exp(-4.5 * e) * math.sin(math.tau * f * e), cam[2] + .7 * g / cam[0] * math.exp(-4.5 * e) * math.sin(math.tau * f * .83 * e + 1), cam[3], cam[4])
# ---------------------------------------------------------------- WAJAH YANG SALAH (24 Des 16.25): Kakek yang dikenal dari fotonya, matanya dicungkil, senyumnya robekan yang bisa menganga. Poros dagu (540,1015)
def _lubang(cx, cy, seed, a=47, b=43):
    r = np.random.default_rng(seed); n = 26; q = np.linspace(0, math.tau, n, endpoint=False); k1, k2 = r.uniform(.84, 1.10, n), r.uniform(1.0, 1.17, n)
    return poli(*[(cx + a * k1[i] * math.cos(q[i]), cy + b * k1[i] * math.sin(q[i])) for i in range(n)]), poli(*[(cx + a * k2[i] * math.cos(q[i]), cy + b * k2[i] * math.sin(q[i])) for i in range(n)]), r
def _garisan(cx, cy, r, n=6):                                   # goresan kunci melintasi mata, curam (bukan mendatar supaya tidak terbaca seperti gagang kacamata)
    L = []
    for i in range(n): a = math.pi / 2 + r.uniform(-.55, .55); p1, p2 = r.uniform(62, 104), r.uniform(58, 96); ox = r.uniform(-30, 30); x0, y0, x1, y1 = cx + ox - p1 * math.cos(a), cy - p1 * math.sin(a), cx + ox + p2 * math.cos(a), cy + p2 * math.sin(a); nx_, ny_ = -(y1 - y0), x1 - x0; l = math.hypot(nx_, ny_) + 1e-6; w = r.uniform(1.8, 3.6); L.append(poli((x0, y0), ((x0 + x1) / 2 + nx_ / l * w, (y0 + y1) / 2 + ny_ / l * w), (x1, y1), ((x0 + x1) / 2 - nx_ / l * w, (y0 + y1) / 2 - ny_ / l * w)))
    return banyak(*L)
@sprite('mata_ki', 'mata_ka', 'titik')
def _mata_cungkil():
    o = {}                                                      # goresan curam v3
    for k, cx, sd in (('mata_ki', 462, 11), ('mata_ka', 618, 23)):
        K = Sprite(); dl, lr, r = _lubang(cx, 770, sd); K.datar(_garisan(cx, 770, r), kertas('#c9c9ba', .08), kasar=1.4, alpha=.8); K.lapis(lr, kertas('#a9b0a4', .10, .06), by=3, bl=5, ba=.5, tepi=.35, dalam=.1, kasar=2.4); K.datar(dl, kertas('#070507', .03), kasar=2.4); o[k] = K.jadi((cx, 770))
    K = Sprite(); g = np.exp(-(((XX - 540) ** 2 + (YY - 770) ** 2) / 11.0 ** 2)).astype(np.float32); K._atas(np.float32([.62, .92, 1.0]), g * .30); K.datar(E(540, 770, 4.6, 4.6), kertas('#fff3cf', .01), kasar=.2); o['titik'] = K.jadi((540, 770)); return o
def _garis_mulut(x): d = np.abs(x - 540); return np.where(d < 126, 912 + 58 * (1 - (d / 126) ** 2), 912 - (d - 126) * .55)
@sprite('gh_atas', 'gh_rahang', 'gh_rongga')
def _wajah_salah():
    K = Sprite(); kul = '#bbb29e'
    for s in (-1, 1): K.lapis(E(540 + s * 172, 806, 30, 50, s * .12), kertas('#8a8171'), by=7, bl=8)
    K.lapis(P(('M', 374, 760), ('C', 364, 604, 440, 538, 540, 538), ('C', 640, 538, 716, 604, 706, 760), ('C', 702, 880, 668, 1000, 540, 1022), ('C', 412, 1000, 378, 880, 374, 760), ('Z',)), kertas(kul, .05, .015), by=14, bl=18, dalam=.55); mk = np.minimum(1, K.A)
    g = lambda x, y, a, b: np.exp(-(((XX - x) / a) ** 2 + ((YY - y) / b) ** 2)).astype(np.float32); gel = np.clip(g(462, 778, 98, 84) * .92 + g(618, 778, 98, 84) * .92 + g(412, 900, 50, 96) * .62 + g(668, 900, 50, 96) * .62 + g(540, 1012, 130, 30) * .34 + g(540, 560, 190, 60) * .18, 0, .93); K._atas(np.float32([.11, .13, .15]), gel * mk)
    for y, l in ((622, 140), (650, 168), (680, 140)): K.datar(G(4.5, (540 - l / 2, y + 6), (540 - l / 4, y - 7, 540 + l / 4, y - 7, 540 + l / 2, y + 6)), kertas('#675f53'), alpha=.8)
    K.lapis(P(('M', 530, 772), ('C', 518, 836, 500, 858, 512, 878), ('C', 528, 890, 554, 890, 568, 876), ('C', 578, 856, 560, 836, 550, 772), ('Z',)), kertas('#9b9180'), by=6, bl=7, ba=.6, dalam=.2)
    for s in (-1, 1):
        V = lambda v: 540 + s * v; K.lapis(P(('M', V(160), 856), ('C', V(202), 800, V(200), 690, V(150), 612), ('L', V(158), 664), ('L', V(142), 648), ('C', V(150), 700, V(142), 740, V(146), 800), ('L', V(154), 790), ('Z',)), kertas('#d6cfbe', .07, .03), by=8, bl=9); K.datar(G(4, (V(58), 872), (V(98), 890, V(118), 900, V(134), 902)), kertas('#675f53'), alpha=.75)
        K.lapis(P(('M', V(4), 888), ('C', V(40), 876, V(92), 888, V(116), 924), ('C', V(84), 918, V(40), 922, V(4), 908), ('Z',)), kertas('#ddd6c5', .07, .03), by=5, bl=6, ba=.55)
    for x0 in (-34, -4, 30): K.datar(G(3, (540 + x0, 548), (548 + x0, 520, 566 + x0, 508, 590 + x0, 506)), kertas('#d6cfbf'), alpha=.85)
    q = K.jadi((540, 1015)); yy, xx = np.mgrid[0:q['im'].shape[0], 0:q['im'].shape[1]]; r = np.random.default_rng(5); gx = np.arange(W); geri = np.interp(gx, np.arange(0, W + 9, 9), r.uniform(-3.4, 3.4, W // 9 + 2)[:len(np.arange(0, W + 9, 9))]); ys = _garis_mulut(gx.astype(float)) + geri; at = np.clip(ys[(xx + q['x']).clip(0, W - 1)] - (yy + q['y']) + .5, 0, 1).astype(np.float32); im = q['im'].astype(np.float32); rim = np.clip(1 - np.abs(ys[(xx + q['x']).clip(0, W - 1)] - (yy + q['y']) + 2) / 5, 0, 1) * (np.abs(xx + q['x'] - 540) < 132); put = np.float32([196, 214, 220]) / 1.6 * .72; a_ = im[:, :, 3:] / 255
    im2 = im.copy(); im2[:, :, :3] = im[:, :, :3] * (1 - rim[..., None] * .7) + put * rim[..., None] * .7 * a_; o = {}
    for nm, m in (('gh_atas', at), ('gh_rahang', 1 - at)): o[nm] = dict(im=np.clip(im2 * m[..., None], 0, 255).astype(np.uint8), x=q['x'], y=q['y'], p=q['p'])
    K = Sprite(); K.datar(P(('M', 410, 890), ('L', 670, 890), ('C', 660, 1000, 610, 1040, 540, 1042), ('C', 470, 1040, 420, 1000, 410, 890), ('Z',)), kertas('#0a0607', .03))
    for i, x in enumerate(np.linspace(446, 634, 9)): h = 15 + (i * 7) % 9; y = float(_garis_mulut(np.float64(x))) - 7; K.datar(poli((x - 9, y), (x + 9, y), (x + 7 - (i % 3), y + h), (x - 7 + (i % 2) * 3, y + h - 2)), kertas('#b9b294', .06), kasar=.8, alpha=.92)
    o['gh_rongga'] = K.jadi((540, 1015)); return o
def kakek_hantu(im, cam, xy, s=1.0, t=0, rot=0.0, buka=0.0, pin=(0, 0), alpha=1.0, nyala=1.0):
    """wajah Kakek yang salah: mata bolong bekas dicungkil kunci, titik cahaya kecil mengikuti penonton, senyum robek yang membuka (buka 0..1)"""
    c = di(cam, (540, 1015), xy, s); r = rot + .014 * halus(t, .9); d = 7 + 74 * buka + 1.5 * halus(t, 1.3); k = dict(rot=r, p=(540, 1015), cam=c, alpha=alpha); a, b = math.cos(r), math.sin(r); g = lambda x, y: (-b * y, a * y)
    tempel(im, S['gh_rongga'], **{**k, 'sx': 1.0, 'sy': .50 + .50 * buka, 'dx': -b * (912 - 1015) * (1 - (.50 + .50 * buka)), 'dy': a * (912 - 1015) * (1 - (.50 + .50 * buka))}); x_, y_ = g(0, d); tempel(im, S['gh_rahang'], dx=x_, dy=y_, **k); tempel(im, S['gh_atas'], **k)
    for q, cx in (('mata_ki', 462), ('mata_ka', 618)):
        ox, oy = 540 + a * (cx - 540) + b * 245 - cx, 1015 + b * (cx - 540) - a * 245 - 770; tempel(im, S[q], dx=ox, dy=oy, rot=r, cam=c, alpha=alpha)
        if nyala > .02: tempel(im, S['titik'], dx=ox + cx - 540 + pin[0] + 1.6 * halus(t, 2.3, cx), dy=oy + pin[1] + 1.4 * halus(t, 2.0, cx + 3), cam=c, alpha=alpha * nyala)
def tubuh_hantu(im, cam, xy, s, t, kepala=None, alpha=1.0, **k):
    """badan Kakek (baju lurik pucat) + wajah yang salah"""
    h = orang(im, cam, 'gk', xy, s, t, alpha=alpha, kepala='kosong', **k); kakek_hantu(im, cam, h['kepala'], s, t, alpha=alpha, **(kepala or {})); return h
def mata_di_foto(im, cam, xy, u1=1.0, u2=1.0, s=1.0):
    """bekas cungkilan di foto yang tergantung di xy (pusat bingkai); u1,u2 = 0..1 mata kiri/kanan"""
    c = di(cam, (540, 1015), (xy[0], xy[1] + (1025 - 960) * s), .55 * s)
    for q, u in (('mata_ka', u1), ('mata_ki', u2)):
        if u > 0: tempel(im, S[q], sx=.35 + .65 * u, cam=c, alpha=min(1, 3 * u))
def lubang_intip(im, cam, u, datang, siapa='kakek', arah=1, t=0):
    """pintu hijau dari dekat; dari balik lubang kayunya sebuah mata kosong bergeser datang (datang = detik mulai). cam = (z, cx, cy) di koordinat 'pintu_dekat', lubang di (457, 723)"""
    z, cx, cy = cam[:3]; k = 2.106; cb = (z * k, 408 + (cx - 262) / k, 518 + (cy - 253) / k, 540, 960); im[:] = kosong('bg_lorong', cb); tempel(im, S['kusen'], cam=cb); tempel(im, S['pintu_dekat'], cam=cam); tempel(im, S['lubang_dekat'], dx=457 - 540, dy=723 - 960, sx=.371, cam=cam)
    e = keluar((u - datang) / .55)
    if e <= 0: return
    X, Y = layar(cam, 457, 723); rx, ry = .371 * 120 * z, .371 * 145 * z; b = im.copy(); b[:] = (9, 8, 8); s = .62; gx = arah * 96 * (1 - e) + 2.2 * halus(t, .9); pin = (5 * math.sin(max(0, u - datang - .7) * 5.2) * (u - datang < 1.25), 0)
    if siapa == 'kakek': kakek_hantu(b, cam, (457 + 78 * s + gx, 723 + 245 * s), s, t, .02, .0, pin=pin)
    else:
        q = (457 + 78 * s + gx, 723 + 245 * s); pria(b, cam, siapa, q, s, t, badan=False); tempel(b, S['mata_ki'], cam=di(cam, (540, 1015), q, s)); tempel(b, S['titik'], dx=462 - 540 + pin[0], dy=2, cam=di(cam, (540, 1015), q, s), alpha=.9)
    m = np.zeros((H, W), np.uint8); cv2.ellipse(m, (int(X * 16), int(Y * 16)), (int(rx * .96 * 16), int(ry * .96 * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), 1.2 * z ** .5); al = cv2.cvtColor(m, cv2.COLOR_GRAY2BGR); im[:] = cv2.add(cv2.multiply(b, al, scale=1 / 255), cv2.multiply(im, 255 - al, scale=1 / 255))
def jari_bawah_pintu(im, cam, x, y, t, garuk=0.0, u=1.0, s=1.0, n='jt'):
    """empat jari keluar dari celah bawah pintu & menggaruk lantai"""
    for i in (3, 0, 2, 1): e = keluar((u - .12 * i) / .6); g = .5 + .5 * math.sin(t * 6.2 - i * .75); tempel(im, S[f'{n}{i}'], dx=x + (i - 1.5) * 37 * s - 520, dy=y - (1 - e) * 170 * s + 24 * s * g * garuk - 960, rot=math.pi / 2 + .05 * (i - 1.5) + .03 * halus(t, 1.3, i), sx=s, cam=cam)

def jari_bahu(im, cam, xy, t, u=1.0):
    """empat jari pucat mencengkeram bahu dari belakang"""
    for i in (3, 0, 2, 1): e = keluar((u - .08 * i) / .7); tempel(im, S[f'jt{i}'], dx=xy[0] + (i - 1.5) * 26 - 520, dy=xy[1] - (1 - e) * 60 - 960 + 1.5 * halus(t, 1.5, i), rot=math.pi / 2 - .22 + .10 * i, sx=.62, cam=cam, alpha=min(1, 2 * e))
@sprite('jp0', 'jp1', 'jp2', 'jp3')
def _jari_paman():
    """jari Paman (kulit sawo, kuku utuh) dari celah bawah pintu"""
    o = {}
    for i, (L, b, lk) in enumerate(((112, 16.5, 5), (138, 17.5, 3), (128, 17, -2), (94, 15, -6))):
        K = Sprite(); x0, y = 360, 960; xe = x0 + 160 + L; K.lapis(P(('M', x0, y - b), ('C', x0 + 90, y - b - 2, xe - 70, y - b - 2 + lk * .3, xe - 22, y - b * .82 + lk), ('C', xe + 4, y - b * .6 + lk, xe + 4, y + b * .75 + lk, xe - 22, y + b * .86 + lk), ('C', xe - 70, y + b + 2 + lk * .3, x0 + 90, y + b + 2, x0, y + b), ('Z',)), kertas('#a87955', .06, .04), by=9, bl=9, ba=.8, dalam=.3, tepi=.5)
        for q in (.30, .64): xs = x0 + 160 + L * q; K.datar(banyak(*[G(1.8, (xs + d, y - b * .6 + lk * q), (xs + d + 3, y - 3 + lk * q, xs + d + 3, y + 3 + lk * q, xs + d, y + b * .6 + lk * q)) for d in (-5, 1, 7)]), kertas('#6b4833'), alpha=.6)
        K.lapis(P(('M', xe - 34, y - b * .52 + lk), ('C', xe - 8, y - b * .62 + lk, xe - 2, y - b * .3 + lk, xe - 2, y + lk), ('C', xe - 2, y + b * .3 + lk, xe - 8, y + b * .6 + lk, xe - 34, y + b * .5 + lk), ('Z',)), kertas('#d8b89c', .04), by=1, bl=2, ba=.4, tepi=.3); o[f'jp{i}'] = K.jadi((x0 + 160, y))
    return o
