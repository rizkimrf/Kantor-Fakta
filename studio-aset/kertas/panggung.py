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
    a, b = int(layar(cam, 0, y0)[1]), int(layar(cam, 0, y1)[1]); a_, b_ = max(0, a), min(H, b)
    if b_ > a_: r = ((np.arange(a_, b_) - a) / max(1, b - a)).astype(np.float32); r = np.clip(r, g, 1)[:, None, None]; im[a_:b_] = (im[a_:b_] * r + np.float32([9, 7, 6]) * (1 - r)).astype(np.uint8)
def kamar_dipan(cam, k=.86): im = kosong('bg_kamar', jaga((1 + (cam[0] - 1) * k, 540 + (cam[1] - 540) * k, 960 + (cam[2] - 960) * k, 540, 960), (0, 0, W, 1900))); lantai(im, cam); tempel(im, S['kolong_gelap'], cam=cam); return im
