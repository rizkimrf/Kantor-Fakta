"""TANGAN UTUH (24 Des 15.31, Bos: "tampilan tangan kenapa jadi seperti boneka"): satu bentuk menyatu, jari melengkung mulus, tanpa sambungan ruas.
Digambar ulang tiap bingkai sesuai pose lalu ditempel dengan tempel(). Koordinat lokal: pergelangan (540,1200), jari ke atas, punggung tangan, ibu jari di kiri (cermin=-1 untuk sebaliknya)."""
from kertas import *
X0, Y0, LW, LH = 180, 560, 720, 1340                            # jendela lokal
# telunjuk, tengah, manis, kelingking: (dx pangkal, y pangkal, sudut, panjang, setengah lebar); lalu ibu jari
JR = ((-60, 1010, -.13, 226, 23), (-20, 994, -.035, 252, 24), (21, 999, .055, 234, 23), (59, 1020, .165, 186, 20.5))
JP = (-58, 1118, -.72, 176, 25)
GAYA = {}                                                       # nama -> pengaturan rupa
def daftar(n, kulit, gelap, kuku, jari=1.0, lebar=1.0, patah=False, cat=None, keriput=0.0, lengan=1.0): GAYA[n] = dict(kulit=kulit, gelap=gelap, kuku=kuku, jari=jari, lebar=lebar, patah=patah, cat=cat, keriput=keriput, lengan=lengan)
daftar('tk', '#b3aa96', '#5e564a', '#c3b592', 1.16, .92, True, '#2f8a5c', .55, .86)
daftar('tw', '#b3aa96', '#5a5246', '#ddd6c4', 1.08, .92, keriput=1.0, lengan=.88)
daftar('tn', '#a8785a', '#6d4836', '#d3ab8a', .92, .98, keriput=.8, lengan=.95); daftar('tr', '#cb9870', '#8a5f45', '#e2a898', .86, .92, lengan=.86)
daftar('tp', '#a87955', '#6b4833', '#d0a786', 1.0, 1.06); daftar('to', '#a2714f', '#66442f', '#cfa484', 1.0, 1.05); daftar('tka', '#a57a5e', '#63442f', '#d0ab8c', .98, 1.02, keriput=.8)
def _isi(w, h, f):
    s = cairo.ImageSurface(cairo.FORMAT_A8, w, h); c = cairo.Context(s); c.set_source_rgba(1, 1, 1, 1); f(c); s.flush(); return np.frombuffer(s.get_data(), np.uint8).reshape(h, s.get_stride())[:, :w].astype(np.float32) / 255
def _lekuk(c, pts):                                             # kurva tertutup mulus lewat titik-titik (Catmull-Rom)
    n = len(pts); c.move_to(*pts[0])
    for i in range(n): a, b, d, e = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]; c.curve_to(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, *d)
    c.close_path()
_tek = {}
def _tekstur(h, ke=0):
    if (h, ke) not in _tek: q = np.broadcast_to(kertas(h, .07, .03), (H, W, 3)); q = np.vstack([q, q[::-1]]); _tek[(h, ke)] = q[200 + 37 * ke:200 + 37 * ke + LH, X0:X0 + LW].astype(np.float32).copy()
    return _tek[(h, ke)]
_nx, _ny = np.vstack([nx, nx[::-1]])[Y0:Y0 + LH, X0:X0 + LW], np.vstack([ny, ny[::-1]])[Y0:Y0 + LH, X0:X0 + LW]
_LX, _LY = np.meshgrid(np.arange(LW, dtype=np.float32), np.arange(LH, dtype=np.float32))
_dasar = {}
def _telapak(n):
    """punggung tangan + pergelangan + lengan, satu bentuk; siap pakai (warna, topeng)"""
    if n in _dasar: return _dasar[n]
    g = GAYA[n]; b, a = g['lebar'], g['lengan']; L = lambda x, y: (540 + x * b - X0, y - Y0); A_ = lambda x, y: (540 + x * a - X0, y - Y0)
    p = [A_(-84, 1960), A_(-72, 1600), A_(-56, 1380), A_(-46, 1262), L(-47, 1210), L(-62, 1150), L(-76, 1090), L(-82, 1034), L(-74, 996), L(-40, 978), L(0, 972), L(42, 980), L(74, 1006), L(80, 1046), L(74, 1100), L(58, 1156), L(46, 1210), A_(45, 1262), A_(54, 1380), A_(72, 1600), A_(86, 1960)]
    m = _isi(LW, LH, lambda c: (_lekuk(c, p), c.fill())); C = _tekstur(g['kulit']).copy(); s = cv2.GaussianBlur(m, (0, 0), 17); C *= (1 - .30 * (1 - np.clip(s * 1.22, 0, 1)))[..., None]
    gl = warna(g['gelap']); r = np.random.default_rng(8); k = g['keriput']
    def garis(c):
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for x0, y0, x1, y1 in ((-22, 1160, -56, 1030), (-7, 1150, -19, 1016), (9, 1152, 20, 1020), (23, 1164, 54, 1040)): c.set_line_width(2.4 + 1.2 * k); c.move_to(*L(x0, y0)); c.curve_to(*L(x0 + (x1 - x0) * .3, y0 - 44), *L(x0 + (x1 - x0) * .7, y1 + 40), *L(x1, y1)); c.stroke()
        for y in (1212, 1223): c.set_line_width(2.4); c.move_to(*L(-34, y)); c.curve_to(*L(-10, y + 6), *L(14, y + 6), *L(34, y - 1)); c.stroke()
        if k:
            for x, y in ((-60, 1016), (-20, 1000), (21, 1005), (58, 1026)):
                for dy in (-6, 3, 12): c.set_line_width(1.9); c.move_to(*L(x - 13, y + dy)); c.curve_to(*L(x - 4, y + dy - 4), *L(x + 4, y + dy - 4), *L(x + 13, y + dy)); c.stroke()
    ln = _isi(LW, LH, garis) * m; C = C * (1 - .42 * ln[..., None]) + gl * .42 * ln[..., None]; _dasar[n] = (C, m); return _dasar[n]
def _jari(i, n, tk, sd, melengkung, dalam=None):
    """titik tengah + setengah lebar jari -> poligon mulus; hasil juga ujung & arah ujung untuk kuku"""
    g = GAYA[n]; dx, y0, _, pj, lb = (JR + (JP,))[i]; b = g['lebar']; lb = lb * (b if i < 4 else (b + 1) / 2); pj = pj * g['jari'] * (1 - (.56 if i < 4 else .34) * tk ** 1.25); x0 = 540 + dx * b; N = 26; u = np.linspace(0, 1, N); masuk = dalam or (46 if i < 4 else 58)
    ang = sd + melengkung * (u - .12).clip(0) ** 1.15; st = (pj + masuk) / (N - 1); px = x0 - masuk * math.sin(sd) + np.concatenate([[0], np.cumsum(np.sin((ang[1:] + ang[:-1]) / 2) * st)]); py = y0 + masuk * math.cos(sd) - np.concatenate([[0], np.cumsum(np.cos((ang[1:] + ang[:-1]) / 2) * st)])
    v = (u * (pj + masuk) - masuk) / pj; buku = lambda c_, w_: np.exp(-((v - c_) / w_) ** 2); w = lb * (1.0 - .16 * v.clip(0, 1) + .045 * buku(.46, .09) + .03 * buku(.76, .07) - .035 * buku(.25, .10) - .03 * buku(.62, .08)); ujung = lb * .80 / pj; q = ((v - (1 - ujung)) / ujung).clip(0, 1); w = w * np.sqrt(np.clip(1 - q ** 2.3, 0, 1)) * (1 - .0 * q)
    nxx, nyy = np.cos(ang), np.sin(ang); kiri = np.stack([px - nxx * w, py - nyy * w], 1); kanan = np.stack([px + nxx * w, py + nyy * w], 1); return kiri, kanan, px, py, ang, lb, pj, v
def _muka(n):
    """telapak tangan (sisi dalam) dengan garis telapak"""
    if (n, 't') in _dasar: return _dasar[(n, 't')]
    g = GAYA[n]; C0, m = _telapak(n); b = g['lebar']; L = lambda x, y: (540 + x * b - X0, y - Y0); C = np.minimum(1.5, _tekstur(g['kulit']) * 1.16); s = cv2.GaussianBlur(m, (0, 0), 17); C = C * (1 - .26 * (1 - np.clip(s * 1.22, 0, 1)))[..., None]; bt = lambda x, y, a_, b_: np.exp(-(((_LX - L(x, y)[0]) / a_) ** 2 + ((_LY - L(x, y)[1]) / b_) ** 2)); C = C * (1 + .10 * (bt(-46, 1120, 26, 46) + bt(50, 1110, 24, 60) + bt(0, 1010, 62, 16)) - .13 * bt(4, 1080, 34, 46))[..., None]; gl = warna(g['gelap'])
    def garis(c):
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for lw, q in ((4.2, ((-70, 1052), (-30, 1050), (-14, 1100), (-26, 1180))), (3.6, ((-66, 1046), (-20, 1056), (30, 1076), (62, 1104))), (3.4, ((74, 1040), (40, 1046), (0, 1036), (-34, 1012))), (2.4, ((8, 1182), (14, 1140), (12, 1100), (6, 1056))), (2.6, ((-36, 1206), (-10, 1214), (14, 1214), (36, 1204)))): c.set_line_width(lw); c.move_to(*L(*q[0])); c.curve_to(*L(*q[1]), *L(*q[2]), *L(*q[3])); c.stroke()
    ln = _isi(LW, LH, garis) * m; C = C * (1 - .50 * ln[..., None]) + gl * .50 * ln[..., None]; _dasar[(n, 't')] = (C, m); return _dasar[(n, 't')]
def rupa(n, sudut, tekuk, urut, lengkung, telapak=True, balik=False, seed=0, muka=False, pudar=False):
    """sprite tangan utuh pada pose ini"""
    g = GAYA[n]; C0_, m0 = _muka(n) if muka else _telapak(n); C = C0_.copy() if telapak else np.zeros((LH, LW, 3), np.float32); A = m0.copy() if telapak else np.zeros((LH, LW), np.float32); gl = warna(g['gelap']); T = _tekstur(g['kulit'], 1); r = np.random.default_rng(3 + seed)
    if balik: C[:], A[:] = 0, 0
    kerja = []
    for i in urut:
        kiri, kanan, px, py, ang, lb, pj, v = _jari(i, n, tekuk[i], sudut[i], lengkung[i], 128 if pudar else None); pts = np.vstack([kiri, kanan[::-1]]) - (X0, Y0); x0, y0 = np.floor(pts.min(0)).astype(int) - 26; x1, y1 = np.ceil(pts.max(0)).astype(int) + 26; x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(LW, x1), min(LH, y1); w, h = x1 - x0, y1 - y0
        if w < 8 or h < 8: continue
        sl = np.s_[y0:y1, x0:x1]; pl = pts - (x0, y0); m = _isi(w, h, lambda c: (c.move_to(*pl[0]), [c.line_to(*q) for q in pl[1:]], c.close_path(), c.fill())); D = np.stack([px, py], 1) - (X0 + x0, Y0 + y0)
        # tanjakan 0..1 dari pangkal: jari tumbuh dari punggung tangan tanpa garis sambungan
        j = int(np.searchsorted(v, .10)); d = np.array([math.sin(ang[j]), -math.cos(ang[j])]); gx, gy = _LX[:h, :w], _LY[:h, :w]; ramp = np.clip(((gx - D[j][0]) * d[0] + (gy - D[j][1]) * d[1]) / 46 + .05, 0, 1)
        rp = np.clip(((gx - D[0][0]) * d[0] + (gy - D[0][1]) * d[1]) / 66 - .06, 0, 1) if pudar else 1.0   # 25 Des (temuan Dimas): ibu jari yang digambar sendiri di depan gelas dulu berpangkal terpotong lurus seperti jari putus
        if not telapak or balik: ramp = np.ones_like(ramp)
        m = m * rp
        sh = cv2.GaussianBlur(cv2.warpAffine(m, np.float32([[1, 0, -4], [0, 1, 6]]), (w, h)), (0, 0), 5.5) * .55 * ramp * (1 - m) * A[sl]; C[sl] *= (1 - sh)[..., None]
        tx = T[sl] * (1.16 if muka else 1.0); s = cv2.GaussianBlur(m, (0, 0), 8.5); ddl = .34 * (1 - np.clip(s * 1.26, 0, 1)); tx *= (1 - ddl * ramp)[..., None]; q = np.clip(m - cv2.warpAffine(m, np.float32([[1, 0, -2.2], [0, 1, 3.0]]), (w, h)), 0, 1) * ramp; tx += (q * .22)[..., None] * np.array([.75, .9, 1.0], np.float32)
        def lipat(c):
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            for c_, k_ in (((.05, .66), (.43, .66), (.47, .5), (.74, .6)) if muka else ((.47, .62), (.50, .48), (.775, .50))):
                if tekuk[i] > .72 and c_ > .6: continue
                a = int(np.searchsorted(v, c_)); a = min(a, len(v) - 2); nn = np.array([math.cos(ang[a]), math.sin(ang[a])]); tt = np.array([math.sin(ang[a]), -math.cos(ang[a])]); lw = lb * k_; p0, p1 = D[a] - nn * lw, D[a] + nn * lw; pm = D[a] - tt * 5; c.set_line_width(2.3); c.move_to(*p0); c.curve_to(*(p0 * .5 + pm * .5), *(p1 * .5 + pm * .5), *p1); c.stroke()
        ln = _isi(w, h, lipat) * m * (.40 + .16 * g['keriput']); tx = tx * (1 - ln[..., None]) + gl * ln[..., None]; al = np.maximum(m * ramp, 0) if telapak and not balik else m; dasar = A[sl]; al = np.where(dasar > .5, m * ramp, m); C[sl] = C[sl] * (1 - al[..., None]) + tx * al[..., None]; A[sl] = np.maximum(dasar, m)
        if tekuk[i] < .66: kerja.append((i, D + (x0, y0), ang, lb, v))
        if tekuk[i] < .66 and not muka:                          # kuku ditempel menyusul arah ujung jari
            e = len(v) - 1; a = ang[e]; tt, nn = np.array([math.sin(a), -math.cos(a)]), np.array([math.cos(a), math.sin(a)]); pu = D[e] - tt * 3; kw, kh = lb * .56, lb * 1.14; kn = 1 - .55 * tekuk[i]; TT = lambda a_, b_: tuple(pu + nn * a_ * kw + tt * b_ * kh * kn)
            if g['patah']:
                rr = np.random.default_rng(20 + i); z = [TT(-1 + 2 * k_ / 7, (.16 + (.46 if k_ % 2 else .06) * rr.uniform(.5, 1.1))) for k_ in range(8)]; fk = lambda c: (c.move_to(*TT(-1, -.55)), [c.line_to(*q_) for q_ in z], c.line_to(*TT(1, -.55)), c.curve_to(*TT(.8, -1.0), *TT(-.8, -1.0), *TT(-1, -.55)), c.close_path(), c.fill())
            else: fk = lambda c: (c.move_to(*TT(-1, -.42)), c.curve_to(*TT(-1.02, .02), *TT(-.6, .06), *TT(0, .07)), c.curve_to(*TT(.6, .06), *TT(1.02, .02), *TT(1, -.42)), c.curve_to(*TT(.86, -.92), *TT(-.86, -.92), *TT(-1, -.42)), c.close_path(), c.fill())
            K = _isi(w, h, fk); bs = np.clip(cv2.GaussianBlur(K, (0, 0), 2.4) - K, 0, 1) * .55; C[sl] *= (1 - bs * A[sl])[..., None]; kk = np.broadcast_to(warna(g['kuku'])[None, None], (h, w, 3)) * (1 + .5 * (T[sl] / warna(g['kulit'])[None, None] - 1)); kk = kk * (1 - .22 * (1 - np.clip(cv2.GaussianBlur(K, (0, 0), 4) * 1.3, 0, 1)))[..., None]; C[sl] = C[sl] * (1 - K[..., None]) + kk * K[..., None]; A[sl] = np.maximum(A[sl], K)
            if g['cat']:
                rr = np.random.default_rng(50 + i)
                def sr(c):
                    for _ in range(5): u_, w_ = rr.uniform(-.75, .55), rr.uniform(-.55, .18); c.move_to(*TT(u_, w_)); c.line_to(*TT(u_ + rr.uniform(.25, .55), w_ + rr.uniform(-.12, .12))); c.line_to(*TT(u_ + rr.uniform(.1, .4), w_ + rr.uniform(.16, .34))); c.close_path(); c.fill()
                    c.set_line_width(5); c.move_to(*TT(-.8, -.66)); c.curve_to(*TT(-.4, -.84), *TT(.4, -.84), *TT(.8, -.66)); c.stroke()
                K2 = _isi(w, h, sr) * np.maximum(K, m); bs = np.clip(cv2.GaussianBlur(K2, (0, 0), 1.6) - K2, 0, 1) * .5; C[sl] *= (1 - bs)[..., None]; C[sl] = C[sl] * (1 - K2[..., None]) + warna(g['cat']) * K2[..., None]
    if balik and telapak: a = m0 * 1.0; sh = cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, -4], [0, 1, -6]]), (LW, LH)), (0, 0), 6) * .4 * (1 - a) * A; C *= (1 - sh)[..., None]; C = C * (1 - a[..., None]) + C0_ * a[..., None]; A = np.maximum(A, a)
    # tepi serat putih & bayangan luar untuk seluruh bentuk sekaligus
    q = np.clip(A - cv2.warpAffine(A, np.float32([[1, 0, -1.8], [0, 1, 2.6]]), (LW, LH)), 0, 1); C += (q * .30)[..., None] * np.array([.75, .9, 1.0], np.float32); F = np.dstack([C * A[..., None], A]); F = cv2.remap(F, _LX + _nx * .8, _LY + _ny * .8, cv2.INTER_LINEAR)
    kc = cv2.resize(F[:, :, 3], (LW // 4, LH // 4), interpolation=cv2.INTER_AREA); b = cv2.resize(cv2.GaussianBlur(cv2.warpAffine(kc, np.float32([[1, 0, -1.6], [0, 1, 2.4]]), (LW // 4, LH // 4)), (0, 0), 2.6), (LW, LH)) * .55; F[:, :, 3] = F[:, :, 3] + b * (1 - F[:, :, 3]); F[:, :, :3] /= 1.6
    return dict(im=(np.clip(F, 0, 1) * 255 + .5).astype(np.uint8), x=X0, y=Y0, p=(540, 1200))
def tangan(im, cam, n, xy, s=1.0, rot=0.0, sebar=1.0, tekuk=0.0, t=0, cermin=1, gerak=1.0, jari=range(5), alpha=1.0, ukur=None, balik=False, telapak=True, muka=False, potong=None, pudar=False):
    """xy = letak pergelangan; rot 0 = jari ke atas; tekuk 0..1 (atau daftar 5: telunjuk, tengah, manis, kelingking, ibu jari)"""
    tk = [max(0.0, min(1.0, q)) for q in (tekuk if hasattr(tekuk, '__len__') else [tekuk] * 5)]; J = JR + (JP,); sd = [J[i][2] * (sebar if i < 4 else .55 + .45 * sebar) + .022 * gerak * halus(t, 1.6 + .2 * i, i) for i in range(5)]; lk = [(.10 if i == 0 else .04 if i == 1 else -.05 if i == 2 else -.13 if i == 3 else .50) + (.16, .06, -.06, -.16, .30)[i] * tk[i] + .03 * gerak * halus(t, 2.0 + .3 * i, i + 3) for i in range(5)]
    urut = [i for i in (4, 3, 0, 2, 1) if i in jari]; sp = rupa(n, sd, tk, urut, lk, telapak, balik, muka=muka, pudar=pudar); z, cx, cy, ox, oy = cam
    if potong: sp = dict(im=sp['im'][:max(1, potong - sp['y'])], x=sp['x'], y=sp['y'], p=sp['p'])   # hanya telapak & jari (disambung ke lengan tokoh)
    tempel(im, sp, dx=xy[0] - 540, dy=xy[1] - 1200, rot=rot, sx=cermin * s, sy=s, cam=cam, alpha=alpha)
