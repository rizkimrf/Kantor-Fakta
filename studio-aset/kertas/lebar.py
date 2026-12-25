"""LAYAR LEBAR 16:9 untuk gaya kertas (video panjang, 25 Des 2026). Tokoh dan benda memakai sprite tegak yang sama; yang baru hanya layar 1920x1080, latar lebar, kamera, dan cahayanya.
Dunia: x 0..1920, y 0..1080. Tokoh ditempel seperti biasa lewat di()/orang()/pria() karena tempel() mengikuti ukuran gambar tujuan."""
from gim import *
LW, LH, OX, OY = 1920, 1080, 160, 90; KW, KH = LW + 2 * OX, LH + 2 * OY      # kanvas latar lebih besar dari layar: kamera boleh bergeser tanpa pinggiran
CL = (1, LW / 2, LH / 2, LW / 2, LH / 2); BL = (-OX, -OY, LW + OX, LH + OY)
def _bl(s, seed, amp=1.0): q = np.random.default_rng(seed).standard_normal((KH // s + 2, KW // s + 2)).astype(np.float32); return cv2.resize(q, (KW, KH), interpolation=cv2.INTER_CUBIC) * amp
_sl = _bl(1, 1, .9) + _bl(2, 2) + _bl(5, 3, .8) + _bl(24, 4, .9) + _bl(120, 5, 1.2); _sl /= _sl.std()
_gl = cv2.blur(cv2.GaussianBlur(np.random.default_rng(9).standard_normal((KH, KW)).astype(np.float32), (0, 0), .7), (41, 1)); _gl /= _gl.std()
_nx, _ny = _bl(46, 11, 1.5) + _bl(9, 13, .55), _bl(46, 12, 1.5) + _bl(9, 14, .55); _X, _Y = np.meshgrid(np.arange(KW, dtype=np.float32), np.arange(KH, dtype=np.float32))
def kL(h, k=.055, g=0): return warna(h)[None, None] * (1 + k * _sl[..., None] + g * _gl[..., None])
def tL(f, kasar=1.0):
    if isinstance(f, np.ndarray): return f                      # topeng yang sudah jadi (tulisan sampul)
    s = cairo.ImageSurface(cairo.FORMAT_A8, KW, KH); c = cairo.Context(s); c.set_source_rgba(1, 1, 1, 1); c.translate(OX, OY); f(c); s.flush(); m = np.frombuffer(s.get_data(), np.uint8).reshape(KH, s.get_stride())[:, :KW].astype(np.float32) / 255
    return cv2.remap(m, _X + _nx * kasar, _Y + _ny * kasar, cv2.INTER_LINEAR) if kasar else m
def pL(motif, h1, h2, k=.05):                                   # motif kain ditulis untuk kanvas 1080; di sini diulang sampai selebar layar
    import kertas as _kt; lama = _kt.W; _kt.W = KW + 200
    try: m = tL(lambda c: (c.translate(-OX, -OY), motif(c)), .6)[..., None]
    finally: _kt.W = lama
    return kL(h1, k) * (1 - m) + kL(h2, k) * m
def tulisL(teks, x, y, ukuran, font='Poppins-Bold.ttf', putar=0): return lambda c: _tl(c, teks, x, y, ukuran, putar)
def _tl(c, teks, x, y, u, putar):
    im = Image.new('L', (KW, KH), 0); ImageDraw.Draw(im).text((x + OX, y + OY), teks, font=huruf('Poppins-Bold.ttf', u), fill=255, anchor='mm'); im = im.rotate(-putar, center=(x + OX, y + OY), resample=Image.BICUBIC) if putar else im
    a = np.zeros((KH, cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_A8, KW)), np.uint8); a[:, :KW] = np.asarray(im); c.translate(-OX, -OY); c.mask_surface(cairo.ImageSurface(cairo.FORMAT_A8, KW, KH, a.data if False else bytearray(a.tobytes()), a.shape[1]), 0, 0)
class Lebar:                                                    # sama dengan Sprite, kanvasnya lebar
    def __init__(s): s.C = np.zeros((KH, KW, 3), np.float32); s.A = np.zeros((KH, KW), np.float32)
    def _atas(s, c, a): s.C = s.C * (1 - a[..., None]) + c * a[..., None]; s.A = s.A + a * (1 - s.A)
    def lapis(s, f, tex, by=12, bl=14, ba=.6, tepi=.35, dalam=.22, kasar=1.0, alpha=1.0, potong=None):
        m = tL(f, kasar); m = m if potong is None else m * potong; tex = kL(tex) if isinstance(tex, str) else tex
        if ba: M = np.float32([[1, 0, -.55 * by], [0, 1, .8 * by]]); s._atas(np.zeros(3, np.float32), cv2.GaussianBlur(cv2.warpAffine(m, M, (KW, KH)), (0, 0), max(1, bl)) * ba * (1 - m))
        t = np.broadcast_to(tex, (KH, KW, 3)).copy()
        if dalam: g = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (KW // 4, KH // 4), interpolation=cv2.INTER_AREA), (0, 0), 6.5), (KW, KH)); t *= (1 - dalam * (1 - np.clip(g * 1.25, 0, 1)))[..., None]
        if tepi: M = np.float32([[1, 0, -1.76], [0, 1, 2.56]]); t += (np.clip(m - cv2.warpAffine(m, M, (KW, KH)), 0, 1) * tepi)[..., None] * np.array([.75, .9, 1.0], np.float32)
        s._atas(t, m * alpha)
    def datar(s, f, tex, kasar=.5, alpha=1.0): s.lapis(f, tex, ba=0, tepi=0, dalam=0, kasar=kasar, alpha=alpha)
    def jadi(s, pivot):
        ys, xs = np.where(s.A > .004); y0, y1, x0, x1 = max(0, ys.min() - 3), min(KH, ys.max() + 4), max(0, xs.min() - 3), min(KW, xs.max() + 4)
        im = np.dstack([np.clip(s.C[y0:y1, x0:x1], 0, 1.6) / 1.6, s.A[y0:y1, x0:x1]]); return dict(im=(im * 255 + .5).astype(np.uint8), x=int(x0) - OX, y=int(y0) - OY, p=pivot)
def kosongL(n=None, cam=CL):
    im = np.zeros((LH, LW, 3), np.uint8); n and tempel(im, S[n], cam=cam); return im
def jagaL(cam, batas=BL): z, x, y, ox, oy = cam; z = max(z, LW / (batas[2] - batas[0] - 16), LH / (batas[3] - batas[1] - 16)); a, b = LW / 2 / z + 8, LH / 2 / z + 8; return (z, min(max(x, batas[0] + a), batas[2] - a), min(max(y, batas[1] + b), batas[3] - b), ox, oy)
def bidikL(u, T, *K, batas=BL):
    """seperti bidik(): K = ((t mulai, (z,x,y) awal, (z,x,y) akhir), ...); potong keras antar bidikan, dorongan pelan di dalamnya"""
    i = max([0] + [k for k, q in enumerate(K) if u >= q[0] - 1e-6]); t0, a, b = K[i]; t1 = K[i + 1][0] if i + 1 < len(K) else max(T, t0 + .1); e = min(1.15, max(0, (u - t0) / (t1 - t0))); e = .8 * e + .2 * (1 - (1 - min(1, e)) ** 2)
    return jagaL((math.exp(campur(math.log(a[0]), math.log(b[0]), e)) * (1 + .0016 * halus(u, 1.0)), campur(a[1], b[1], e) + 1.6 * halus(u, .7, 3), campur(a[2], b[2], e) + 1.6 * halus(u, .8, 5), LW / 2, LH / 2), batas), i
_yx, _yy = np.meshgrid(np.arange(LW, dtype=np.float32), np.arange(LH, dtype=np.float32)); VINL = np.clip(1.12 - .42 * (((_yx - 960) / 1300) ** 2 + ((_yy - 520) / 800) ** 2), .35, 1.05)[..., None]
_bt = [np.random.default_rng(i).standard_normal((LH // 2, LW // 2)).astype(np.float32) * 3.6 for i in range(6)]
def cahayaL(im, t, sinar, dasar=(.30, .235, .17), biru=1.0, jenuh=.62, terang=1.0):
    xs, ys = np.arange(0, LW, 6, dtype=np.float32), np.arange(0, LH, 6, dtype=np.float32); L = np.empty((len(ys), len(xs), 3), np.float32); L[:] = np.array(dasar, np.float32) * biru
    for x, y, r, k, c in sinar: L += np.exp(-(((xs[None] - x) ** 2 + ((ys[:, None] - y) / 1.0) ** 2) / (r * r)))[..., None] * (k * np.array(c, np.float32))
    o = im.astype(np.float32) * cv2.resize(L, (LW, LH), interpolation=cv2.INTER_LINEAR) * (terang * 1.6 / 255); m = cv2.transform(o, np.full((1, 3), 1 / 3, np.float32)); o = cv2.addWeighted(o, jenuh, cv2.merge([m, m, m]), 1 - jenuh, 0); o *= VINL; np.clip(o, 0, 1, out=o)
    o = (cv2.sqrt(o) * .24 + o * .76) * 255 + cv2.resize(_bt[int(t * 15) % 6], (LW, LH), interpolation=cv2.INTER_LINEAR)[..., None]; return np.clip(o, 0, 255).astype(np.uint8)
