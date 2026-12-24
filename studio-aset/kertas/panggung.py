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
def potret(n):
    """foto keluarga dengan tokoh proporsi baru (poros paku 540,714 seperti foto_*)"""
    if n not in _ptr:
        w, h = 300, 372; x0, y0 = 390, 774; K = Sprite(); K.lapis(kotak(x0 - 34, y0 - 34, w + 68, h + 68), kertas('#4b2f1f', .07, .14), by=12, bl=14); K.lapis(kotak(x0 - 12, y0 - 12, w + 24, h + 24), kertas('#d8cdb2', .05), by=3, bl=4, ba=.5); K.datar(kotak(x0, y0, w, h), kertas('#8c7a5c', .06), kasar=1); sp = K.jadi((540, 714)); g = np.zeros((H, W, 3), np.uint8); g[:] = tuple(int(q) for q in warna('#a08d6c') / 1.6 * 255); q = dict(n=(540, 1026, .54), r=(540, 1036, .53), pm=(540, 1028, .55), kk=(540, 1026, .55), om=(540, 1028, .55), bp=(540, 1028, .55))[n]
        orang(g, C0, n, q[:2], q[2], .4, kiri=(-120, 420), kanan=(120, 420), kaki=None, kepala=dict(senyum=True) if n in ('r',) else None); c = rona('#d9bf94', .20, .95)(g.astype(np.float32)); im = sp['im']; ax, ay = x0 - sp['x'], y0 - sp['y']; im[ay:ay + h, ax:ax + w, :3] = np.clip(c[y0:y0 + h, x0:x0 + w], 0, 255).astype(np.uint8); _ptr[n] = sp
    return _ptr[n]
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
