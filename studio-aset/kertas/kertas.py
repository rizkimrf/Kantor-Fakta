"""KERTAS & BATIK (gaya D, dikunci Bos 24 Des 2026): mesin potongan kertas sobek. Tanpa biaya: cairo + OpenCV.
Isi: serat kertas, topeng bertepi sobek, Sprite (lapisan), tempel (gerak + kamera), cahaya & warna akhir, tulisan."""
import cairocffi as cairo, cv2, hashlib, inspect, math, os, pickle, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(0)                                            # wajib sebelum fork (kalau tidak, render macet)
W, H = 1080, 1920
R = Path(__file__).resolve().parents[2]
def bising(s, seed=0, amp=1.0):
    r = np.random.default_rng(seed); q = r.standard_normal((max(2, H // s + 2), max(2, W // s + 2))).astype(np.float32); return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC) * amp
SERAT = bising(1, 1, .9) + bising(2, 2, 1.0) + bising(5, 3, .8) + bising(24, 4, .9) + bising(120, 5, 1.2); SERAT = SERAT / SERAT.std()
GARISS = cv2.GaussianBlur(np.random.default_rng(9).standard_normal((H, W)).astype(np.float32), (0, 0), .7); GARISS = cv2.blur(GARISS, (41, 1)); GARISS /= GARISS.std()
nx, ny = bising(46, 11, 1.5) + bising(9, 13, .55), bising(46, 12, 1.5) + bising(9, 14, .55)
XX, YY = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
def topeng(f, kasar=1.0):
    if isinstance(f, np.ndarray): m = f.astype(np.float32)
    else:
        s = cairo.ImageSurface(cairo.FORMAT_A8, W, H); c = cairo.Context(s); c.set_source_rgba(1, 1, 1, 1); f(c); s.flush(); st = s.get_stride(); m = np.frombuffer(s.get_data(), np.uint8).reshape(H, st)[:, :W].astype(np.float32) / 255
    return cv2.remap(m, XX + nx * kasar, YY + ny * kasar, cv2.INTER_LINEAR) if kasar else m
def warna(h): h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (4, 2, 0)], np.float32) / 255      # BGR
_TEGAK = lambda q: np.vstack([q.T, q.T[::-1]])[:H, :W]                  # serat yang sama, arahnya turun (rambut panjang)
SERAT_T, GARISS_T = _TEGAK(SERAT), _TEGAK(GARISS)
def kertas(h, k=.055, g=0, tegak=False): return warna(h)[None, None] * (1 + k * (SERAT_T if tegak else SERAT)[..., None] + g * (GARISS_T if tegak else GARISS)[..., None])
def P(*seg):
    def f(c):
        for q in seg:
            k = q[0]
            if k == 'M': c.move_to(*q[1:])
            elif k == 'L': c.line_to(*q[1:])
            elif k == 'C': c.curve_to(*q[1:])
            elif k == 'Z': c.close_path()
        c.fill()
    return f
def poli(*t): return P(('M', *t[0]), *[('L', *q) for q in t[1:]], ('Z',))
def E(x, y, a, b, r=0):
    def f(c): c.save(); c.translate(x, y); c.rotate(r); c.scale(a, b); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    return f
def G(lw, *pts):
    def f(c):
        c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*pts[0])
        for q in pts[1:]: (c.line_to if len(q) == 2 else c.curve_to)(*q)
        c.stroke()
    return f
def kotak(x, y, w, h, r=0):
    if not r: return poli((x, y), (x + w, y), (x + w, y + h), (x, y + h))
    def f(c):
        c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path(); c.fill()
    return f
def banyak(*fs):
    def f(c):
        for q in fs: q(c)
    return f
def pola(motif, h1, h2, k=.05):                                 # kain: dasar h1, motif h2
    m = topeng(motif, .35)[..., None]; return (warna(h1)[None, None] * (1 - m) + warna(h2)[None, None] * m) * (1 + k * SERAT[..., None] + .05 * GARISS[..., None])
def kawung(s=64):
    def f(c):
        for j in range(-1, H // s + 2):
            for i in range(-1, W // s + 2):
                for a in range(4): c.save(); c.translate(i * s, j * s); c.rotate(math.pi / 4 + a * math.pi / 2); c.translate(s * .36, 0); c.scale(s * .27, s * .12); c.arc(0, 0, 1, 0, 6.2832); c.restore(); c.fill()
                c.arc(i * s, j * s, s * .05, 0, 6.2832); c.fill()
    return f
def parang(s=74):
    def f(c):
        for i in range(-30, 50):
            for j in range(0, 40):
                x = i * s - j * s * .55; y = j * s * .8; c.save(); c.translate(x % (W + 200) - 100, y); c.rotate(-.9); c.move_to(-s * .42, 0); c.curve_to(-s * .2, -s * .3, s * .15, -s * .05, s * .42, -s * .12); c.curve_to(s * .2, s * .25, -s * .1, s * .1, -s * .42, 0); c.fill(); c.restore()
    return f
def lurik(s=30, w=.34, miring=.03):
    def f(c):
        for i in range(-6, W // s + 8): c.set_line_width(s * w * (1 if i % 3 else .45)); c.move_to(i * s, -10); c.line_to(i * s + miring * H, H + 10); c.stroke()
    return f
def megamendung(s=150):                                         # awan berlapis (Bandung/Cirebon)
    def f(c):
        for j in range(-1, H // s * 2 + 3):
            for i in range(-1, W // s + 2):
                x, y = i * s + (j % 2) * s * .5, j * s * .5
                for q in (.46, .33, .2): c.set_line_width(s * .045); c.arc(x, y, s * q, math.pi, 2 * math.pi); c.stroke()
    return f
def tulis(teks, x, y, ukuran, font='Poppins-Bold.ttf', jangkar='mm', putar=0):
    """tulisan sebagai topeng (dipakai sebagai lapisan kertas)"""
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).text((x, y), teks, font=huruf(font, ukuran), fill=255, anchor=jangkar)
    if putar: im = im.rotate(putar, center=(x, y), resample=Image.BICUBIC)
    return np.asarray(im, np.float32) / 255
_hf = {}
def huruf(n, u):
    if (n, u) not in _hf:
        for d in (R / 'aset/font', Path('/usr/share/fonts/truetype/google-fonts'), Path('/usr/share/fonts/truetype/dejavu')):
            if (d / n).exists(): _hf[n, u] = ImageFont.truetype(str(d / n), u); break
        else: raise FileNotFoundError(n)
    return _hf[n, u]
class Sprite:                                                   # kanvas tembus pandang; warna sudah dikali alfa
    def __init__(s): s.C = np.zeros((H, W, 3), np.float32); s.A = np.zeros((H, W), np.float32); s.cahaya = (-.55, .8)
    def _atas(s, c, a): s.C = s.C * (1 - a[..., None]) + c * a[..., None]; s.A = s.A + a * (1 - s.A)
    def lapis(s, f, tex, by=14, bl=16, ba=.6, tepi=.35, dalam=.25, kasar=1.0, alpha=1.0, potong=None):
        """by/bl/ba = jarak, lembut, kuat bayangan; tepi = serat putih di tepi; potong = topeng pembatas"""
        m = topeng(f, kasar)
        if potong is not None: m = m * potong
        tex = kertas(tex) if isinstance(tex, str) else tex
        if ba: M = np.float32([[1, 0, s.cahaya[0] * by], [0, 1, s.cahaya[1] * by]]); sh = cv2.GaussianBlur(cv2.warpAffine(m, M, (W, H)), (0, 0), bl) * ba * (1 - m); s._atas(np.zeros(3, np.float32), sh if potong is None else sh * potong)
        t = np.broadcast_to(tex, (H, W, 3)).copy()
        if dalam: g = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 6.5), (W, H)); t *= (1 - dalam * (1 - np.clip(g * 1.25, 0, 1)))[..., None]
        if tepi: M = np.float32([[1, 0, s.cahaya[0] * 3.2], [0, 1, s.cahaya[1] * 3.2]]); q = np.clip(m - cv2.warpAffine(m, M, (W, H)), 0, 1); t += (q * tepi)[..., None] * np.array([.75, .9, 1.0], np.float32)
        s._atas(t, m * alpha); return m
    def datar(s, f, tex, kasar=.5, alpha=1.0): return s.lapis(f, tex, ba=0, tepi=0, dalam=0, kasar=kasar, alpha=alpha)
    def jadi(s, pivot=(0, 0)):
        ys, xs = np.where(s.A > .004); y0, y1, x0, x1 = max(0, ys.min() - 3), min(H, ys.max() + 4), max(0, xs.min() - 3), min(W, xs.max() + 4)
        im = np.dstack([np.clip(s.C[y0:y1, x0:x1], 0, 1.6) / 1.6, s.A[y0:y1, x0:x1]]).astype(np.float32); return dict(im=(im * 255 + .5).astype(np.uint8), x=int(x0), y=int(y0), p=pivot)
REKAM = None                                                    # diisi daftar oleh gambar.py --sampul: (sprite, matriks, alfa) tiap potongan, untuk memeriksa tidak ada wajah/tulisan terpotong
def tempel(dst, sp, dx=0, dy=0, rot=0, sx=1, sy=None, cam=(1, W / 2, H / 2, W / 2, H / 2), alpha=1.0, p=None):
    """tempel sprite ke dst (uint8, skala 1/1,6) dengan putaran/skala di sekitar poros p + kamera (z, pusat dunia x,y, pusat layar x,y)"""
    if alpha <= .003: return
    sy = sx if sy is None else sy; px, py = p or sp['p']; z, cx, cy, ox, oy = cam; c, s_ = math.cos(rot), math.sin(rot)
    A = np.array([[c * sx, -s_ * sy, px + dx - (c * sx * px - s_ * sy * py)], [s_ * sx, c * sy, py + dy - (s_ * sx * px + c * sy * py)], [0, 0, 1]]); K = np.array([[z, 0, ox - z * cx], [0, z, oy - z * cy], [0, 0, 1]]); T = np.array([[1, 0, sp['x']], [0, 1, sp['y']], [0, 0, 1]]); M = K @ A @ T
    if REKAM is not None: REKAM.append((sp, M, alpha))
    h, w = sp['im'].shape[:2]; q = (M @ np.array([[0, w, 0, w], [0, 0, h, h], [1, 1, 1, 1]]))[:2]; x0, y0 = np.floor(q.min(1)).astype(int) - 1; x1, y1 = np.ceil(q.max(1)).astype(int) + 2; x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(dst.shape[1], x1), min(dst.shape[0], y1)
    if x1 <= x0 or y1 <= y0: return
    k = z * max(abs(sx), abs(sy)); src = sp['im']; M2 = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]) @ M
    if k < .5:                                                 # mengecil banyak: pakai versi separuh supaya tidak berkedip
        if '_h' not in sp: sp['_h'] = cv2.resize(src, (max(1, w // 2), max(1, h // 2)), interpolation=cv2.INTER_AREA)
        src = sp['_h']; M2 = M2 @ np.diag([w / src.shape[1], h / src.shape[0], 1])
    r = cv2.warpAffine(src, M2[:2], (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); d = dst[y0:y1, x0:x1]; a = cv2.cvtColor(r[:, :, 3], cv2.COLOR_GRAY2BGR); c3 = r[:, :, :3]
    if alpha < 1: a = cv2.convertScaleAbs(a, alpha=alpha); c3 = cv2.convertScaleAbs(c3, alpha=alpha)
    dst[y0:y1, x0:x1] = cv2.add(cv2.multiply(d, 255 - a, scale=1 / 255), c3)
def di(cam, p, xy, s=1.0):
    """kamera baru supaya titik poros p boneka jatuh di titik dunia xy dengan skala s"""
    z, cx, cy, ox, oy = cam; return (z * s, p[0] - (xy[0] - cx) / s, p[1] - (xy[1] - cy) / s, ox, oy)
def layar(cam, x, y): z, cx, cy, ox, oy = cam; return ox + (x - cx) * z, oy + (y - cy) * z
def gabung(daftar, pivot, warnai=None):
    """satukan beberapa sprite jadi satu (untuk foto, hantu)"""
    C = np.zeros((H, W, 3), np.uint8); A = np.zeros((H, W, 3), np.uint8)
    for sp, kw in daftar: tempel(C, sp, **kw); tempel(A, dict(im=np.repeat(sp['im'][:, :, 3:], 4, 2), x=sp['x'], y=sp['y'], p=sp['p']), **kw)
    C = C.astype(np.float32); a = A[:, :, 0]
    if warnai: C = warnai(C)
    ys, xs = np.where(a > 1); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return dict(im=np.dstack([np.clip(np.minimum(C, A), 0, 255).astype(np.uint8), a])[y0:y1, x0:x1].copy(), x=int(x0), y=int(y0), p=pivot)
def rona(tint, jenuh=.25, terang=1.0):                          # warna pucat/sepia untuk hantu & foto
    t = warna(tint) / max(warna(tint).max(), 1e-3)
    def f(C): g = C.mean(2, keepdims=True); return (g * (1 - jenuh) * t[None, None] * 1.05 + C * jenuh) * terang
    return f
def belah(sp, x, y0, y1, seed=5, amp=15, n=26, rim=11):
    """sobek sprite jadi dua di garis x: (kiri, kanan) dengan tepi serat putih — ciri hantu 'salah tempel'"""
    r = np.random.default_rng(seed); ty = np.linspace(y0 - 40, y1 + 40, n); tx = x + r.uniform(-amp, amp, n); xs = np.interp(np.arange(H), ty, tx) + nx[:, min(W - 1, int(x))] * 2
    m = (XX < xs[:, None]).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), .8); h, w = sp['im'].shape[:2]; pot = lambda q: q[sp['y']:sp['y'] + h, sp['x']:sp['x'] + w]; o = []
    for sisi, mm in ((-1, m), (1, 1 - m)):
        im = sp['im'].astype(np.float32); a = im[:, :, 3:] / 255; k = pot(mm)[..., None]; tepi = pot(np.clip(1 - np.abs(XX - xs[:, None] - sisi * rim * .45) / (rim * .62), 0, 1))[..., None] * a * k; put = np.array([200, 218, 226], np.float32) / 1.6 * (1 + .1 * pot(SERAT)[..., None])
        q = im[:, :, :3] * k * (1 - tepi) + put * tepi; o.append(dict(im=np.clip(np.dstack([q, im[:, :, 3:] * k]), 0, 255).astype(np.uint8), x=sp['x'], y=sp['y'], p=sp['p']))
    return o
def latar(tex): return dict(im=np.dstack([(np.clip(np.broadcast_to(tex, (H, W, 3)), 0, 1.6) / 1.6 * 255).astype(np.uint8), np.full((H, W), 255, np.uint8)]), x=0, y=0, p=(W / 2, H / 2))
def opak(K):                                                    # Sprite penuh layar -> latar tanpa lubang
    s = K.jadi((W / 2, H / 2)); im = np.zeros((H, W, 4), np.uint8); im[:, :, 3] = 255; h, w = s['im'].shape[:2]; im[s['y']:s['y'] + h, s['x']:s['x'] + w, :3] = s['im'][:, :, :3]; return dict(im=im, x=0, y=0, p=(W / 2, H / 2))
eio = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
keluar = lambda u: 1 - (1 - min(1, max(0, u))) ** 3
def pegas(u, f=3.2, d=5.0): return 0 if u <= 0 else 1 - math.exp(-d * u) * math.cos(f * math.tau * u)
def halus(t, f, seed=0): return math.sin(t * f + seed * 1.7) * .6 + math.sin(t * f * .53 + seed * 2.9) * .4
def kedip(t, seed=0, p=3.7, d=.22): u = (t + seed * 1.3) % p; return math.sin(min(1, u / d) * math.pi) ** 2 if u < d else 0.0
campur = lambda a, b, u: a + (b - a) * u
def jaga(cam, batas=(0, 0, W, H)):
    """geser kamera supaya tepi dunia tidak pernah kelihatan (tanpa pinggiran hitam)"""
    z, x, y, ox, oy = cam; z = max(z, W / (batas[2] - batas[0] - 16)); a, b = W / 2 / z + 8, H / 2 / z + 8; return (z, min(max(x, batas[0] + a), batas[2] - a), min(max(y, batas[1] + b), batas[3] - b), ox, oy)
KAM = {}                                                        # kamera utama bingkai ini (dipakai kabur gerak)
def kabur(im, t, fps=30, rana=.55):
    """kabur gerak seperti kamera sungguhan (rana 0,55 bingkai) supaya geseran cepat tidak terlihat patah-patah"""
    f = KAM.get('f')
    if f is None: return im
    d = rana / 2 / fps; c0 = f(t); qs = [f(t + d * k) for k in (-1, -.6, -.2, .2, .6, 1)]
    def T(c): z = c[0] / c0[0]; return np.float32([[z, 0, W / 2 + (c0[1] - c[1]) * c[0] - z * W / 2], [0, z, H / 2 + (c0[2] - c[2]) * c[0] - z * H / 2]])
    A, B = T(qs[0]), T(qs[-1]); sudut = np.float32([[0, 0, 1], [W, 0, 1], [0, H, 1], [W, H, 1]]).T; g = float(np.abs((B - A) @ sudut).max())
    if g < 5: return im
    n = int(min(15, max(6, g / 5))); o = np.zeros((H, W, 3), np.uint16)
    for k in range(n): o += cv2.warpAffine(im, T(f(t + d * (2 * k / (n - 1) - 1))), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.convertScaleAbs(o.astype(np.float32) / n)
def kamera(*kunci, batas=(0, 0, W, H)):
    """kamera berkunci: (t, z, x, y) ... -> fungsi(t) yang mengalir melewati kunci (PCHIP, tidak berhenti-jalan), plus napas tangan sangat pelan, selalu di dalam batas dunia"""
    K = [kunci[0]]
    for q in kunci[1:]: K.append((max(q[0], K[-1][0] + .04), *q[1:]))
    T = np.array([q[0] for q in K], float); V = np.array([[math.log(q[1]) * 700, q[2], q[3]] for q in K], float); n = len(T); h = np.diff(T); d = np.diff(V, axis=0) / h[:, None]; m = np.zeros_like(V)
    for i in range(1, n - 1):
        for c in range(3):
            if d[i - 1, c] * d[i, c] > 0: w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]; m[i, c] = (w1 + w2) / (w1 / d[i - 1, c] + w2 / d[i, c])
    def jalur(t):
        if t <= T[0]: return V[0]
        if t >= T[-1]: return V[-1]
        i = int(np.searchsorted(T, t) - 1); u = (t - T[i]) / h[i]; return (2 * u ** 3 - 3 * u * u + 1) * V[i] + (u ** 3 - 2 * u * u + u) * h[i] * m[i] + (3 * u * u - 2 * u ** 3) * V[i + 1] + (u ** 3 - u * u) * h[i] * m[i + 1]
    BB = (-.15, -.09, -.03, .03, .09, .15); BW = (.09, .18, .23, .23, .18, .09)
    def f(t):
        KAM['f'] = f if KAM.get('f') is None else KAM['f']
        q = sum(w * jalur(t + b) for b, w in zip(BB, BW)) if t > .16 else jalur(t) * (1 - t / .16) + sum(w * jalur(t + b) for b, w in zip(BB, BW)) * (t / .16) if t > 0 else jalur(t); z, x, y = math.exp(q[0] / 700), q[1], q[2]
        return jaga((z * (1 + .0025 * halus(t, 1.0) + .0042 * t), x + 2.2 * halus(t, .7, 3), y + 2.2 * halus(t, .8, 5), W / 2, H / 2), batas)
    return f
# ---- cahaya & warna akhir ----
VIN = np.clip(1.12 - .42 * (((XX - 540) / 760) ** 2 + ((YY - 900) / 1250) ** 2), .35, 1.05).astype(np.float32)
BUTIR = [(np.random.default_rng(i).standard_normal((H // 2, W // 2)).astype(np.float32) * 3.6) for i in range(6)]
_g = {}
def bulat(x, y, r):
    k = (round(x / 8), round(y / 8), round(r / 8))
    if k not in _g:
        if len(_g) > 80: _g.clear()
        xs = np.arange(0, W, 6, dtype=np.float32); ys = np.arange(0, H, 6, dtype=np.float32); _g[k] = np.exp(-(((xs[None] - x) ** 2 + ((ys[:, None] - y) / 1.12) ** 2) / (r * r)))
    return _g[k]
HANGAT, DINGIN, PAGI = (.62, .88, 1.12), (1.0, .82, .62), (.86, .97, 1.05)
def cahaya(im, t, sinar, dasar=(.30, .235, .17), biru=1.0, jenuh=.62, terang=1.0, vin=1.0):
    """sinar: (x, y, r, kuat, warna). Dihitung kecil lalu diperbesar supaya cepat."""
    h, w = H // 6, W // 6; L = np.empty((h, w, 3), np.float32); L[:] = np.array(dasar, np.float32) * biru
    for x, y, r, k, c in sinar: L += bulat(x, y, r)[:h, :w, None] * (k * np.array(c, np.float32))
    L = cv2.resize(L, (W, H), interpolation=cv2.INTER_LINEAR) * (terang * 1.6 / 255); o = im.astype(np.float32); o *= L; m = cv2.transform(o, np.full((1, 3), 1 / 3, np.float32)); o = cv2.addWeighted(o, jenuh, cv2.merge([m, m, m]), 1 - jenuh, 0)
    v = VIN if vin == 1 else 1 + (VIN - 1) * vin; o *= v[..., None]; np.clip(o, 0, 1, out=o); o = cv2.sqrt(o) * .24 + o * .76; o *= 255; b = cv2.resize(BUTIR[int(t * 15) % 6], (W, H), interpolation=cv2.INTER_LINEAR); o += b[..., None]
    return np.clip(o, 0, 255).astype(np.uint8)
def lampu(t, seed=0): return 1 + .03 * halus(t, 7.1, seed) + .015 * halus(t, 19, seed + 2)
# ---- gudang sprite: dibuat saat pertama dipakai, disimpan di disk menurut isi kodenya ----
CACHE = Path(os.environ.get('KERTAS_CACHE', '/tmp/kertas_cache')); CACHE.mkdir(exist_ok=True)
_buat, _isi_berkas = {}, {}
def _berkas(f):                                                 # 25 Des: isi seluruh berkas ikut jadi kunci; dulu fungsi pembantu yang berubah (mis. _wajah_buyut) tetap memakai bentuk lama dari gudang
    n = f.__code__.co_filename
    if n not in _isi_berkas: _isi_berkas[n] = Path(n).read_text(encoding='utf-8')
    return _isi_berkas[n]
class _Gudang(dict):
    def __missing__(s, k):
        f = _buat[k]; nm = getattr(f, 'kunci', f.__name__); h = hashlib.md5(((getattr(f, 'sumber', None) or inspect.getsource(f)) + _berkas(f) + _dasar + nm).encode()).hexdigest()[:16]; b = CACHE / f'{nm}_{h}.pkl'
        if b.exists(): isi = pickle.loads(b.read_bytes())
        else: isi = f(); b.write_bytes(pickle.dumps(isi, 4))
        s.update(isi); return dict.__getitem__(s, k)
S = _Gudang()
_dasar = Path(__file__).read_text(encoding='utf-8')
def sprite(*nama):
    def d(f):
        for n in nama: _buat[n] = f
        return f
    return d
