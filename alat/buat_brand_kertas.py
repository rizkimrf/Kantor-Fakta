"""Brand kit Radio Kentongan gaya KERTAS (24 Des 2026), digambar mesin yang sama dengan K06/K07.
python alat/buat_brand_kertas.py [--cek]  -> aset/brand-kertas/"""
import sys, math
from pathlib import Path
R_ = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R_ / 'studio-aset/kertas'))
from benda import *; from benda import _papan_dinding
OUT = R_ / 'aset/brand-kertas'; CEK = '--cek' in sys.argv
CREAM, MERAH, KAYU, MALAM = '#efe2c0', '#7a2b30', '#6e4729', '#23272d'
def _badan_kt(c0=0, k=1.0):                                     # bentuk kentongan: agak gembung di tengah, ujung membulat
    a, b = 196 * k, 214 * k
    return P(('M', 540 - a * .82, 520), ('C', 540 - a * .8, 470, 540 + a * .8, 470, 540 + a * .82, 520), ('C', 540 + b * 1.04, 760, 540 + b * 1.04, 1140, 540 + a * .84, 1390), ('C', 540 + a * .8, 1446, 540 - a * .8, 1446, 540 - a * .84, 1390), ('C', 540 - b * 1.04, 1140, 540 - b * 1.04, 760, 540 - a * .82, 520), ('Z',))
def _garis_v(n=32, seed=3):                                     # serat kayu tegak
    r = np.random.default_rng(seed); q = []
    for i in range(n): x = 540 + (i / (n - 1) - .5) * 480; y0, y1 = 520 + r.uniform(0, 260), 1390 - r.uniform(0, 260); q.append(G(r.uniform(2, 4.2), (x, y0), (x + r.uniform(-9, 9) + (x - 540) * .05, (y0 + y1) / 2), (x + r.uniform(-5, 5), y1)))
    return banyak(*q)
@sprite('kentongan')
def _kentongan():
    K = Sprite(); kayu = kertas(KAYU, .10, .10)
    K.lapis(P(('M', 512, 500), ('C', 470, 330, 520, 268, 540, 268), ('C', 562, 268, 612, 330, 568, 500), ('L', 548, 500), ('C', 580, 350, 556, 306, 540, 306), ('C', 524, 306, 500, 350, 532, 500), ('Z',)), kertas('#c7a873', .1, .1), by=8, bl=9, tepi=.5)   # tali
    K.lapis(_badan_kt(k=1.2), kayu, by=20, bl=26, ba=.75, tepi=.6, dalam=.5); m = topeng(_badan_kt(k=1.2), 1.0); K.lapis(_garis_v(), kertas('#3f2613', .08), ba=0, tepi=0, dalam=0, kasar=.6, alpha=.42, potong=m)
    for y in (566, 1330): K.lapis(P(('M', 250, y - 34), ('C', 440, y - 24, 640, y - 24, 830, y - 34), ('L', 830, y + 34), ('C', 640, y + 44, 440, y + 44, 250, y + 34), ('Z',)), pola(kawung(56), MERAH, '#b98a55'), by=8, bl=9, ba=.55, tepi=.5, dalam=.1, potong=m)
    cel = lambda d: kotak(540 - 84 - d, 668 - d, 168 + 2 * d, 566 + 2 * d, 84 + d); K.lapis(cel(20), kertas('#4b2e17', .10, .12), by=-5, bl=7, ba=.5, tepi=.55); K.lapis(cel(0), kertas('#0c0a09', .05), by=-9, bl=11, ba=.8, tepi=0, dalam=.1); q = topeng(cel(-3), 1.0)
    # yang mengintip: kepala dimiringkan, jadi dua matanya bertumpuk di celah; hitam-putih seperti foto lama; jarinya menahan tepi celah
    K.lapis(P(('M', 430, 716), ('C', 520, 690, 640, 730, 660, 800), ('L', 660, 1130), ('C', 640, 1196, 520, 1226, 440, 1190), ('Z',)), kertas('#3a3732', .10, .06), ba=0, tepi=0, dalam=1.0, potong=q)
    K.lapis(E(604, 936, 60, 168), kertas('#0f0e0c', .08), ba=0, tepi=0, dalam=.3, potong=q, alpha=.7)
    for x, y, a_, b_, r_, px, py in ((536, 806, 53, 45, .30, 14, 6), (524, 1016, 60, 50, -.16, 16, -8)):
        K.lapis(E(x, y, a_ + 17, b_ + 17, r_), kertas('#0f0e0c', .06), ba=0, tepi=0, dalam=.2, potong=q, alpha=.9); K.lapis(E(x, y, a_, b_, r_), kertas('#e9e3d5', .06), by=4, bl=6, ba=.7, tepi=.4, dalam=.3, kasar=1.3, potong=q)
        K.lapis(E(x + px, y + py, 10, 11), kertas('#0b0a09'), ba=0, tepi=0, dalam=0, potong=q); K.datar(banyak(*[G(1.7, (x - a_ * .9 + i * 9, y + (b_ - 8) * (1, -1)[i % 2]), (x - a_ * .5 + i * 8, y + b_ * .45 * (1, -1)[i % 2])) for i in range(6)]), kertas('#8e8577'), alpha=.6)
    return dict(kentongan=K.jadi((540, 300)))
def dinding(w, h, lantai=None, warna_=('#2b3037', '#262b31', '#2f353c', '#23282e')):
    im = np.zeros((h, w, 3), np.uint8); K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#1f2227', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, list(warna_), n=9, y1=1960); s = opak(K)
    g = s['im'][:, 40:1040, :3]; g = np.tile(np.concatenate([g, g[::-1]], 1), (1, math.ceil(w / 2000), 1)); im[:] = g[24:h + 24, :w]
    if lantai:
        sh = np.zeros((h, w), np.float32); sh[lantai - 20:lantai + 6] = .6; sh = cv2.GaussianBlur(sh, (0, 0), 20); im = (im * (1 - sh[..., None])).astype(np.uint8)
        K = Sprite(); K.lapis(kotak(-60, 300, 1200, 1700), kertas('#5a3d29', .08, .16), ba=0, tepi=.4, dalam=0); K.lapis(kotak(-60, 300, 1200, 44), kertas('#6c4b33', .08, .16), by=6, bl=8, ba=.5, tepi=.4, dalam=0); s = K.jadi((0, 300)); s['im'] = s['im'][:, 16:-16].copy(); s['x'] = 0; lb = s['im'].shape[1]; s2 = dict(s, im=s['im'][:, ::-1].copy()); s2.pop('_h', None)
        for i in range(math.ceil(w / (lb - 1))): tempel(im, (s, s2)[i % 2], dx=i * (lb - 1), dy=lantai - 300, cam=(1, 0, 0, 0, 0))
    return im
def terangi(im, sinar, dasar=(.30, .235, .17), biru=.85, jenuh=.62, terang=1.0, vin=.75):   # rumus sama dengan kertas.cahaya, untuk ukuran bebas
    h, w = im.shape[:2]; ys, xs = np.mgrid[0:h // 6 + 1, 0:w // 6 + 1].astype(np.float32) * 6; L = np.empty((*xs.shape, 3), np.float32); L[:] = np.array(dasar, np.float32) * biru
    for x, y, r, k, c in sinar: L += np.exp(-(((xs - x) ** 2 + ((ys - y) / 1.12) ** 2) / (r * r)))[..., None] * (k * np.array(c, np.float32))
    L = cv2.resize(L, (w, h), interpolation=cv2.INTER_LINEAR) * (terang * 1.6 / 255); o = im.astype(np.float32) * L; m = o.mean(2, keepdims=True); o = o * jenuh + m * (1 - jenuh)
    v = np.clip(1.08 - vin * .5 * (((np.arange(w, dtype=np.float32)[None] - w / 2) / (w * .62)) ** 2 + ((np.arange(h, dtype=np.float32)[:, None] - h / 2) / (h * .72)) ** 2), .3, 1.05); o *= v[..., None]; np.clip(o, 0, 1, out=o); o = (np.sqrt(o) * .24 + o * .76) * 255
    b = np.random.default_rng(2).standard_normal((h // 2 + 1, w // 2 + 1)).astype(np.float32) * 3.2; o += cv2.resize(b, (w, h))[..., None]; return np.clip(o, 0, 255).astype(np.uint8)
def taruh(im, nama, x, y, s=1.0, rot=0.0, sp=None, sy=None, **k): sp = sp or S[nama]; px, py = sp['p']; tempel(im, sp, dx=x - px, dy=y - py, sx=s, sy=sy, rot=rot, cam=(1, 0, 0, 0, 0), **k)
_h = {}
def huruf_kertas(c, uk, warna_=CREAM):
    k = (c, uk, warna_)
    if k not in _h: K = Sprite(); K.lapis(tulis(c, 540, 960, uk), kertas(warna_, .07, .05), by=max(5, uk * .05), bl=max(6, uk * .06), ba=.85, tepi=.5, dalam=.16, kasar=min(1, uk / 170)); _h[k] = K.jadi((540, 960))
    return _h[k]
def judul(im, teks, xc, y, uk, rapat=.0, warna_=CREAM, goyang=1.0, seed=1):
    F = huruf('Poppins-Bold.ttf', uk); r = np.random.default_rng(seed); lw = [F.getlength(c) + uk * rapat for c in teks]; x = xc - sum(lw) / 2
    for c, w in zip(teks, lw):
        if c != ' ': taruh(im, None, x + w / 2 - uk * rapat / 2, y + r.uniform(-.025, .025) * uk * goyang, rot=r.uniform(-.035, .035) * goyang, sp=huruf_kertas(c, uk, warna_))
        x += w
    return sum(lw)
def label(im, teks, xc, y, uk, dasar=MERAH, isi=CREAM, rot=-.012):      # potongan kertas bertulisan seperti di sampul
    F = huruf('Poppins-Bold.ttf', uk); w = F.getlength(teks) + uk * 1.1; h = uk * 1.62; K = Sprite(); q = w / 2; assert w < 1060
    K.lapis(poli((540 - q, 960 - h / 2 + 4), (540 + q - 5, 960 - h / 2 - 3), (540 + q, 960 + h / 2 - 4), (540 - q + 6, 960 + h / 2 + 3)), kertas(dasar, .07, .06), by=9, bl=11, ba=.7, tepi=.6); K.datar(tulis(teks, 540, 960, uk), kertas(isi, .05), kasar=.3); taruh(im, None, xc, y, rot=rot, sp=K.jadi((540, 960)))
def panggung(im, x, y, s, celah=46):                            # panggung radio penutup tiap video, tirai hampir tertutup, ada yang mengintip
    cam = (s, 540, 900, x, y); X0, Y0, w, h = PANG; (xa, ya), (xb, yb) = layar(cam, X0, Y0), layar(cam, X0 + w, Y0 + h); im[int(ya):int(yb), int(xa):int(xb)] = (9, 7, 6)
    tempel(im, S['tirai_ka'], sx=.80, sy=1, cam=cam)
    e = lambda ex, ey: (tempel(im, S['mata_kt'], dx=ex - 540, dy=ey - 960, cam=cam))
    e(X0 + w * .5 + 14, Y0 + h * .38)
    for i in (3, 2, 1, 0): tempel(im, S[f'jw{i}'], dx=X0 + w * .5 - 6 - 520, dy=Y0 + h * .55 + i * 35 - 960, rot=.03 * (i - 1.5), cam=cam)
    tempel(im, S['tirai_ki'], sx=.905, sy=1, cam=cam); tempel(im, S['panggung'], cam=cam)
@sprite('mata_kt')
def _mata_kt():
    K = Sprite(); K.lapis(E(540, 960, 66, 120), kertas('#8d877c', .09, .05), ba=0, tepi=0, dalam=.8); K.lapis(E(540, 960, 50, 40), kertas('#4a453d'), ba=0, tepi=0, dalam=.3); K.lapis(E(540, 958, 40, 31), kertas('#efe9dc', .05), by=3, bl=4, ba=.6, tepi=.4); K.lapis(E(534, 962, 13, 13), kertas('#0b0a09'), ba=0, tepi=0, dalam=0); return dict(mata_kt=K.jadi((540, 960)))
def simpan(n, im): cv2.imwrite(str(OUT / n), im, [cv2.IMWRITE_JPEG_QUALITY, 95] if n.endswith('jpg') else []); print(n, im.shape)
HG, HGB = (.62, .88, 1.12), (.42, .74, 1.2)
def jari_celah(im, x, y, s):                                   # jari pucat keluar dari gelap celah kentongan dan menahan tepi kirinya; x, y = poros kentongan
    for i in (3, 2, 1, 0):
        k = f'jk{i}'
        if k not in _h:
            q = S[f'jw{i}']['im'][:, -186:].copy(); g = np.clip(np.arange(q.shape[1], dtype=np.float32) / 92, 0, 1); g3 = g[None, :, None]; q = q.astype(np.float32); q[:, :, :3] *= g3 ** 1.5 * .92; q[:, :, 3:] *= np.clip(g3 * 3, 0, 1); _h[k] = dict(im=q.astype(np.uint8), x=0, y=0, p=(q.shape[1], q.shape[0] / 2))
        taruh(im, None, x + (404 - 540 + (0, -10, -5, 9)[i]) * s, y + (1096 + i * 33 - 300) * s, -s * .95, sy=s * .95, rot=.05 * (i - 1.5), sp=_h[k])
def kentongan(im, x, y, s, paku=True):
    if paku: K = Sprite(); K.lapis(E(540, 960, 15, 15), kertas('#8b8f8c', .06), by=6, bl=6, ba=.8); taruh(im, None, x, y - 12 * s, max(.5, s), sp=K.jadi((540, 960)))
    taruh(im, 'kentongan', x, y, s); jari_celah(im, x, y, s)
def ikon(n=1500):
    k = n / 1500; im = dinding(n, n); kentongan(im, n * .5, -170 * k, 1.38 * k)
    return terangi(im, [(n * .5, n * .46, n * .50, 1.40, HG), (n * .49, n * .50, n * .13, .45, (.96, .92, .86))], jenuh=.70, terang=1.08, vin=1.0)
def banner():
    w, h = 2560, 1440; im = dinding(w, h, 1130); panggung(im, 2216, 742, .88); taruh(im, 'radio', 1800, 1180, .74); kentongan(im, 292, 216, .76)
    judul(im, 'RADIO', 1214, 592, 178, .03, seed=4); judul(im, 'KENTONGAN', 1214, 740, 178, .02, seed=9); label(im, 'Masih ada yang belum tidur?', 1214, 862, 46); label(im, '101,3 FM', 1650, 578, 42, '#c39a5c', '#2a1a12', .05)
    return terangi(im, [(1214, 720, 900, 1.15, HG), (292, 720, 420, .95, HG), (290, 690, 90, .35, (.96, .92, .86)), (2216, 700, 430, .85, HG), (2222, 640, 120, .5, (.96, .92, .86))], jenuh=.70, terang=1.08, vin=.9)
def sampul_fb():
    w, h = 1640, 624; im = dinding(w, h, 548); panggung(im, 1432, 322, .52); kentongan(im, 170, 6, .43)
    judul(im, 'RADIO', 792, 172, 132, .03, seed=4); judul(im, 'KENTONGAN', 792, 284, 132, .02, seed=9); label(im, 'Selamat malam, Warga Yang Belum Tidur.', 792, 392, 34); label(im, '101,3 FM', 1118, 160, 32, '#c39a5c', '#2a1a12', .05)
    return terangi(im, [(820, 280, 520, 1.15, HG), (170, 270, 240, .95, HG), (1432, 300, 240, .85, HG), (1434, 262, 70, .5, (.96, .92, .86))], jenuh=.70, terang=1.08, vin=.8)
def tembus(w, h, gambar):                                       # PNG latar tembus pandang: cahaya rata, alfa dari topeng putih
    im = np.zeros((h, w, 3), np.uint8); gambar(im); global tempel; asli = tempel; a = np.full((h, w, 3), 255, np.uint8)
    def hitam(d, sp, **k): t = dict(sp, im=np.dstack([np.zeros_like(sp['im'][:, :, :3]), sp['im'][:, :, 3]])); t.pop('_h', None); asli(d, t, **k)
    tempel = hitam
    try: gambar(a)
    finally: tempel = asli
    al = 1 - a[:, :, 0].astype(np.float32) / 255; o = terangi(im, [(w / 2, h / 2, max(w, h), 1.0, HG)], jenuh=.70, vin=0).astype(np.float32) * (al > .002)[..., None]; return np.dstack([np.clip(o / np.maximum(al, .02)[..., None], 0, 255), al * 255]).astype(np.uint8)
def tulis_biasa(im, baris, warna_=(200, 222, 236)):
    q = Image.fromarray(im[:, :, ::-1]); d = ImageDraw.Draw(q)
    for x, y, uk, t, j in baris: d.text((x, y), t, font=huruf('Poppins-Bold.ttf', uk), fill=warna_[::-1], anchor=j)
    return np.asarray(q)[:, :, ::-1].copy()
WARNA = (('Krem', '#EFE2C0', 'tulisan'), ('Merah tirai', '#7A2B30', 'label'), ('Emas tua', '#C39A5C', 'bingkai'), ('Kayu', '#6E4729', 'kentongan'), ('Malam', '#23272D', 'dinding'), ('Foto lama', '#B7AE9A', 'hantu saja'))
def panduan():
    w, h = 2400, 1640; im = dinding(w, h); kentongan(im, 330, 210, .78, True); judul(im, 'RADIO', 1050, 330, 150, .03, seed=4); judul(im, 'KENTONGAN', 1050, 460, 150, .02, seed=9); label(im, 'Masih ada yang belum tidur?', 1050, 580, 40)
    for i, (n, c, g) in enumerate(WARNA): K = Sprite(); K.lapis(kotak(540 - 122, 960 - 92, 244, 184), kertas(c, .08, .06), by=12, bl=14, ba=.75, tepi=.6); taruh(im, None, 810 + i * 278, 860, rot=(-.02, .015, -.01, .02, -.015, .01)[i], sp=K.jadi((540, 960)))
    for i, t in enumerate((pola(kawung(56), MERAH, '#b98a55'), pola(parang(60), '#7a2b30', '#a96a4c'), pola(lurik(40, .34), '#4a4038', '#2b2624'))): K = Sprite(); K.lapis(kotak(540 - 122, 960 - 92, 244, 184), t, by=12, bl=14, ba=.75, tepi=.6); taruh(im, None, 810 + i * 278, 1290, rot=(.015, -.02, .01)[i], sp=K.jadi((540, 960)))
    panggung(im, 1900, 445, .56); im = terangi(im, [(1200, 800, 1500, 1.0, HG), (330, 700, 500, .4, HG), (1900, 400, 300, .4, HG)], jenuh=.78, terang=1.05, vin=.5)
    b = [(688, 716, 34, 'WARNA', 'ls'), (688, 1146, 34, 'KAIN', 'ls'), (1522, 1146, 34, 'HURUF', 'ls'), (1522, 1240, 74, 'Poppins Bold', 'ls'), (1522, 1306, 34, 'Judul: potongan kertas krem', 'ls'), (1522, 1354, 34, 'Label: krem di kertas merah', 'ls')]
    for i, (n, c, g) in enumerate(WARNA): x = 688 + i * 278; b += [(x, 1002, 30, n, 'ls'), (x, 1040, 26, c, 'ls'), (x, 1074, 24, g, 'ls')]
    b += [(688 + i * 278, 1432, 30, t, 'ls') for i, t in enumerate(('Kawung', 'Parang', 'Lurik'))] + [(120, 1560, 32, 'Hantu selalu hitam-putih seperti foto lama. Dunia manusia tetap berwarna. Semua benda bertepi sobek.', 'ls')]
    return tulis_biasa(im, b)
if __name__ == '__main__':
    OUT.mkdir(exist_ok=True); L = lambda n: (lambda im: kentongan(im, n * .5, n * .046, n / 1500 * 1.21, False))
    simpan('foto-profil-1500.png', ikon()); simpan('banner-youtube-2560x1440.png', banner()); simpan('sampul-facebook-1640x624.png', sampul_fb()); q = tembus(1500, 1500, L(1500)); simpan('logo-tembus-1500.png', q); simpan('watermark-youtube-150.png', cv2.resize(q, (150, 150), interpolation=cv2.INTER_AREA))
    simpan('tulisan-tembus-1800x560.png', tembus(1800, 560, lambda im: (judul(im, 'RADIO', 900, 160, 220, .03, seed=4), judul(im, 'KENTONGAN', 900, 366, 220, .02, seed=9)))); simpan('panduan-2400x1640.png', panduan())
