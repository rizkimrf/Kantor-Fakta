"""CERITA 10 'Nanti Dijemput' (Jakarta 1997). Susunan 'janji' (Bapak berdiri, Nenek duduk) = susunan 'balas' (Nenek berdiri, Bapak duduk): SAMA, orangnya bertukar.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from nanti import *
BR = (0, 0, W, H); LGX, LGY = LG[0] - 92, LG[1] + 14
def hitung(u, w=1.35): v = (u % w) / w; return .75 * math.sin(min(1, v / .42) * math.pi) ** 1.3 if v < .42 else 0.0   # bibir menghitung tanpa suara
def _gang(cam, k=1.0): im = (kosong('gang', cam) * k).astype(np.uint8); tempel(im, S['kertas_pesta'], cam=cam); return im
def _lampu_gang(im, cam, u, k, L=()): o = cahaya(im, u, [(*layar(cam, LGX, LGY + 250), 520 * cam[0], 1.0 * k, HANGAT), (*layar(cam, 540, 700), 1000, .62, DINGIN), *L], biru=1.0, jenuh=.62, terang=1.12); return silau(o, *layar(cam, LGX, LGY), 130 * cam[0], .75 * k) if k > .03 else o
def kedip_(u, *w): return min([1.0] + [1 - .20 * math.exp(-((u - x) / .20) ** 2) for x in w])   # redup lembut, bukan kedip satu-dua gambar
# 1a. detik 0: wajah Nenek bercoret hitungan, bibirnya masih menghitung
def awal(u, T, p, M):
    cam = jaga((1.0 + .022 * u, 540, 960, 540, 960), BR); im = _gang(jaga((1.35, 540, 900, 540, 960), BR), .62); s = 1.86; hantu_n(im, cam, (540, 1246), s, u, dict(lirik=(0, 3), m=hitung(u + .30), melotot=.35, melek=True, rot=.012 * math.sin(u * 2)), kaki=None, kiri=(-120, 420), kanan=(120, 420))
    n = 1 + .04 * halus(u, 9, 2); return cahaya(im, u, [(540, 960, 640, .78 * n, FOTO), (200, 500, 640, .40, HANGAT), (900, 1500, 700, .34, DINGIN)], biru=.86, jenuh=.62, terang=1.22)
def _luar_kosong(cam): return lambda q: q.__setitem__(slice(None), _gang(di(cam, (540, 960), (540, 830), .72), .85))
def _kal(im, cam, u): tempel(im, kalender('JAKARTA', '1997'), dx=930 - 540, dy=330 - 640, sx=.50, rot=.006 * halus(u, 1), cam=cam)
def _ruang(cam, u, luar, g=0.0): im = ruang_depan(cam, u, luar=luar, gorden=g, foto=None, kal=False, jam_=False, hj=0); _kal(im, cam, u); return im
# 1b. Rara di depan jendela bertanya ke Bapak
def tanya(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.10, 540, 1000), (1.20, 552, 1000)), batas=BR); im = _ruang(cam, u, _luar_kosong(cam)); q = eio((u - .35) / .35)
    orang(im, cam, 'bp', (270, 960), .90, u + 1, kiri=(-122, 424), kanan=(112, 424), kepala=dict(lirik=(campur(18, -16, eio((u - 1.0) / .3)), 6), m=0, alis=-.2, sipit=.75, rot=.02, mulut='bp_murung'))
    orang(im, cam, 'r', (764, 1110), .92, u, kiri=(-196, 24 - 10 * q), kanan=(100, 262), tkiri='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(-24, -8), m=M.m('tamu_anak'), alis=.9, rot=-.05)); return cahaya(im, u, [(*layar(cam, 560, 760), 900, 1.02 * lampu(u), HANGAT), (*layar(cam, 550, 760), 300, .30, DINGIN)], biru=.72, jenuh=.72, terang=1.08)
# 2. "Sepuluh... sembilan..." di ujung gang
def jauh(u, T, p, M):
    b = p['sembilan']; cam, n = bidik(u, T, (0, (1.02, 540, 960), (1.16, 548, 975)), (b - .12, (2.0, 552, 930), (2.35, 552, 925)), batas=BR); k = kedip_(u, .55, b - .1, b + .5) * (1 if n else 1); im = _gang(cam); s = .185 if n == 0 else .215; hantu_n(im, cam, (560, 1016 - UK['n']['hip'] * s + 60 - 498 * s + 40), s, u, dict(lirik=(0, 4), m=M.m('tamu_tua'), melotot=.4, melek=True), kiri=(-120, 420), kanan=(120, 420)); tempel(im, S['tiang_gang'], cam=cam); return _lampu_gang(im, cam, u, k, [(*layar(cam, 560, 980), 180 * cam[0], .14, FOTO)])
# 3. Rara kenal suaranya
def senang(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.52, 690, 1010), (1.66, 700, 1000)), batas=BR); im = _ruang(cam, u, _luar_kosong(cam)); v = eio(u / .3); orang(im, cam, 'bp', (420, 930), .90, u, kiri=(-122, 424), kanan=(112, 424), kepala=dict(lirik=(-20, -4), m=0, alis=1.3, sipit=.15, rot=-.03, mulut='bp_murung'))
    orang(im, cam, 'r', (770, 1110 - 16 * abs(math.sin(u * 7)) * (u < 2 * math.pi / 7)), .92, u, kiri=(-190, campur(22, 4, v)), kanan=(186, campur(26, 8, v)), tkiri='buka', tkanan='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(-18, -6), m=M.m('tamu_anak'), alis=1.0, senyum=True, rot=.05)); return cahaya(im, u, [(*layar(cam, 640, 800), 900, 1.06 * lampu(u), HANGAT)], biru=.70, jenuh=.76, terang=1.08)
# 4. makin dekat: ujung gang -> depan pagar
def dekat(u, T, p, M):
    b = p['tujuh']; cam, n = bidik(u, T, (0, (1.10, 552, 1000), (1.26, 552, 1010)), (b - .12, (1.24, 556, 930), (1.42, 560, 915)), batas=BR)
    if n == 0: k = kedip_(u, .9, 1.25); im = _gang(cam); s = .40; hantu_n(im, cam, (548, 900), s, u, dict(lirik=(0, 5), m=hitung(u - .1), melotot=.4, melek=True)); tempel(im, S['tiang_gang'], cam=cam); return _lampu_gang(im, cam, u, k, [(*layar(cam, 548, 980), 330 * cam[0], .16, FOTO)])
    im = _gang(di(cam, (540, 960), (540, 900), 1.15), .8); s = .66; kp = dict(lirik=(0, 5), m=hitung(u - b + .1), melotot=.45, melek=True, rot=.03); h = hantu_n(im, cam, (562, 872), s, u, kp, kiri=(-110, 100), kanan=(110, 100), siku=(-1, 1), depan=(), kaki=None); tempel(im, S['pagar'], cam=cam); tempel(im, S['pintu_pagar'], cam=cam)
    with pucat():
        for q, sg in (('kiri', 1), ('kanan', -1)): wx, wy, _ = h[q]; tempel(im, S['tt_n_bulat'], dx=wx - NX, dy=wy - NY - 6 * s, sx=s * 1.05 * sg, sy=s * 1.05, cam=cam)
    return cahaya(im, u, [(*layar(cam, 562, 830), 430 * cam[0], .98, FOTO), (*layar(cam, 200, 500), 800, .55, DINGIN), (*layar(cam, 860, 1250), 500, .40, HANGAT)], biru=1.0, jenuh=.55, terang=1.12)
# 5. "Enam." tepat di jendela
def enam(u, T, p, M):
    d = p['enam']; lj = eio((u - T + .30) / .16); cam = (1, 540, 960, 540, 960); im = _ruang((1.36 + .06 * u, 550, 830, 540, 960), u, lambda q: q.__setitem__(slice(None), _gang((1.5, 540, 900, 540, 960), .4))) if lj < .02 else _gang((1.5, 540, 900, 540, 960), .30); mu = max(M.m('tamu_tua'), .95 * lj)
    if lj < .02:
        c2 = (1.36 + .06 * u, 550, 830, 540, 960); x, y, w, h = JX; a, b = layar(c2, x, y), layar(c2, x + w, y + h); lp = im.copy(); s = 1.12; hantu_n(lp, c2, (550, 1000), 1.0, u, dict(lirik=(0, 4), m=mu, melotot=.55, melek=True, rot=.02), kaki=None); ya, yb, xa, xb = max(0, int(a[1])), min(H, int(b[1])), max(0, int(a[0])), min(W, int(b[0])); im[ya:yb, xa:xb] = lp[ya:yb, xa:xb]; tempel(im, S['kusen'], cam=c2); return cahaya(im, u, [(*layar(c2, 550, 850), 460, .98, FOTO), (300, 1500, 700, .42, HANGAT)], biru=.70, jenuh=.55, terang=1.18)
    s = 2.0 + 1.25 * lj; hantu_n(im, cam, (540, 1350 + 200 * lj), s, u, dict(lirik=(0, 2), m=mu, melotot=.9, melek=True, rot=.05 * lj), kaki=None); return cahaya(im, u, [(540, 960, 900, 1.15, FOTO)], biru=.80, jenuh=.40, terang=1.22)
# 6. Bapak menutup gorden
def tidur(u, T, p, M):
    j = p['nenek']; cam, n = bidik(u, T, (0, (1.12, 540, 960), (1.20, 540, 950)), (j - .1, (1.78, 420, 880), (1.98, 416, 870)), batas=BR); g = eio((u - .10) / .85); im = _ruang(cam, u, lambda q: (q.__setitem__(slice(None), _gang(di(cam, (540, 960), (540, 830), .72), .7)), hantu_n(q, cam, (612, 960), .52, u, dict(lirik=(-8, 4), m=0, melotot=.3, melek=True), kaki=None)), g * .97)
    wx = campur(-20, 150, 1 - g); orang(im, cam, 'bp', (400, 970), .98, u, kiri=(-122, 424), kanan=(campur(262, 214, g), campur(40, 120, g)) if n == 0 else (112, 424), tkanan='bulat', depan=('kiri', 'kanan'), kepala=dict(lirik=(campur(6, 24, eio((u - j - .55) / .25)), 6), m=M.m('tamu_pria'), alis=.2, sipit=.55, rot=.02, mulut='bp_murung')); return cahaya(im, u, [(*layar(cam, 420, 800), 880, 1.02 * lampu(u), HANGAT)], biru=.70, jenuh=.70, terang=1.08)
# 7. setahun lalu, terminal
NJ, BJ = (318, 950), (788, 800)                                # susunan janji & balas
ND, NS = (420, 950), .86                                        # tempat duduk (Nenek dulu, Bapak nanti)
def lalu(u, T, p, M):
    b = p['bapak']; cam, _ = bidik(u, T, (0, (1.02, 540, 940), (1.14, 520, 960)), batas=BR); im = terminal(cam, u, bis=None); v = eio((u - b - .35) / 1.6); x = campur(800, 1260, v); orang(im, cam, 'n', ND, NS, u, kaki='duduk', kiri=(-70, 372), kanan=(70, 372), depan=('kiri', 'kanan'), kepala=dict(lirik=(campur(14, 22, v), -4), senyum=v < .3, m=0, rot=.04 + .04 * v))
    orang(im, cam, 'bp', (x, 760 - 7 * abs(math.sin(u * 6)) * (0 < v < 1)), .98, u, kiri=(-120, 424), kanan=(campur(120, 170, v), 400), kepala=dict(lirik=(campur(-18, 24, eio((u - b - .1) / .3)), 6), m=0, alis=-.2, rot=.03), ayun=.05 * math.sin(u * 6) * (0 < v < 1)); L = (1, 1, 1); return silau_neon(cahaya(im, u, sinar_neon(cam, L), biru=.82, jenuh=.74, terang=1.0), cam, L)
def _berdua(im, cam, u, berdiri, duduk): duduk(); berdiri()
# 8. janji: tangan di bahu Nenek; "Nanti saya jemput" matanya lari
def janji(u, T, p, M):
    b = p['nanti']; cam, n = bidik(u, T, (0, (1.34, 540, 960), (1.44, 540, 950)), (b - .10, (2.05, 780, 740), (2.30, 784, 735)), batas=BR); im = terminal(cam, u, bungkusan=None); orang(im, cam, 'n', NJ, NS, u, kaki='duduk', kiri=(-70, 372), kanan=(70, 372), depan=('kiri', 'kanan'), kepala=dict(lirik=(22, -12), senyum=True, m=0, rot=.06))
    orang(im, cam, 'bp', BJ, .98, u, kiri=(-338, 158), kanan=(120, 424), depan=('kanan', 'kiri'), condong=-.05, kepala=dict(lirik=(campur(-22, 24, eio((u - b - .25) / .3)), campur(12, 4, eio((u - b - .25) / .3))), m=M.m('tamu_pria'), alis=-.1, sipit=.6, rot=-.04)); L = (1, 1, 1); return silau_neon(cahaya(im, u, sinar_neon(cam, L), biru=.82, jenuh=.74, terang=1.0), cam, L)
# 9. Nenek mengulang sampai lampu terminal padam satu-satu
def mengulang(u, T, p, M):
    b = p['sampai']; cam, n = bidik(u, T, (0, (1.80, 430, 850), (1.96, 430, 845)), (b - .10, (1.02, 540, 950), (1.10, 520, 960)), batas=BR); L = (1, 1, 1) if n == 0 else tuple(1 - eio((u - b - w) / .06) for w in (1.35, .75, .20)); im = terminal(cam, u, tutup=eio((u - b - 1.55) / .25) if n else 0); g = .5 + .5 * math.sin(u * 4.6); orang(im, cam, 'n', ND, NS, u, kaki='duduk', kiri=(-70, 372), kanan=(236, campur(66, 30, g)), tkanan='buka' if g > .5 else 'bulat', depan=('kiri', 'kanan'), kepala=dict(lirik=(20 if n else 6, 0), m=hitung(u, .72), rot=.03, tutup=0))
    r = [(*layar(cam, *ND), 420 * cam[0], .62, DINGIN)] if n else []; return silau_neon(cahaya(im, u, sinar_neon(cam, L) + r, biru=.85 if n == 0 else 1.0 - .15 * sum(L) / 3, jenuh=.74 if n == 0 else .30 + .14 * sum(L), terang=1.0 if n == 0 else 1.10), cam, L)
# 10. Rara mengajak masuk (dilihat dari luar, dari balik kepala Nenek)
def masuk(u, T, p, M):
    b = p['dingin']; cam, _ = bidik(u, T, (0, (1.40, 550, 850), (1.52, 550, 850)), batas=BR); im = np.zeros((H, W, 3), np.uint8); tempel(im, S['bg_kamar'], cam=di(cam, (540, 960), (560, 830), .85)); v = eio((u - .15) / .5); orang(im, cam, 'r', (486, 930), .92, u, kiri=(-100, 262), kanan=(100, 262), kaki=None, depan=(), tanpa=('kanan',), kepala=dict(lirik=(12, -8), m=M.m('tamu_anak'), alis=.7, senyum=u > b + .9, rot=.04))
    for nm, sg in (('gorden_ki', 1), ('gorden_ka', -1)): tempel(im, S[nm], sx=.30, sy=1, cam=cam)
    tempel(im, S['dinding_jendela'], cam=cam); tempel(im, S['kusen'], cam=cam); orang_lengan(im, cam, 'r', (486, 930), .92, u, 'kanan', (campur(176, 200, v), campur(62, 74, v)), tkanan='buka', putar=(0, 3.0 * v * 0), siku=(None, None)); tempel(im, S['n_blk'], dx=campur(424, 404, eio(u / T)), dy=1500 - 1015 + 6 * math.sin(u * 1.4), sx=.96, cam=(1, 540, 960, 540, 960)); return cahaya(im, u, [(*layar(cam, 560, 830), 470, 1.18 * lampu(u), HANGAT), (800, 1450, 560, .30, FOTO), (120, 1500, 600, .34, DINGIN)], biru=.78, jenuh=.72, terang=1.10)
# 11. paginya: kamar kosong -> ada yang duduk di bangku itu
def kosong_(u, T, p, M):
    b = p['bangku']; cam, n = bidik(u, T, (0, (1.02, 540, 960), (1.14, 540, 1000)), (b - .10, (1.04, 540, 950), (1.30, 470, 930)), batas=BR)
    if n == 0:
        im = kamar_dipan(cam); tempel(im, S['jendela_pagi'], cam=jaga((1 + (cam[0] - 1) * .86, 540 + (cam[1] - 540) * .86, 960 + (cam[2] - 960) * .86, 540, 960), (0, 0, W, 1900))); K = _dinding_coret(); tempel(im, K, cam=cam, alpha=eio((u - .9) / .7)); tempel(im, S['dipan'], cam=cam); tempel(im, S['bantal'], dx=236 - S['bantal']['p'][0], dy=1000 - S['bantal']['p'][1], sx=.40, rot=-.06, cam=cam); tempel(im, _selimut(), cam=cam); return cahaya(im, u, [(*layar(cam, 330, 420), 900, .95, PAGI), (*layar(cam, 640, 1000), 800, .55, PAGI)], biru=1.05, jenuh=.70, terang=1.16)
    im = terminal(cam, u, bungkusan=(806, 1300), tutup=1); L = (.0, .0, .25 * kedip_(u, b + .8, b + 1.1)); bapak_duduk(im, cam, ND, NS, u, kiri=(-70, 372), kanan=(70, 372), depan=('kiri', 'kanan'), kepala=dict(lirik=(0, 14), m=0, tutup=.3, rot=.05, mulut='bp_murung')); v = eio((u - p['duduk']) / .5); return silau_neon(cahaya(im, u, [(*layar(cam, 420, 860), 420 * cam[0], .16 + .62 * v, PAGI), (*layar(cam, 900, 700), 760, .62, PAGI)] + sinar_neon(cam, L), biru=.80, jenuh=.45, terang=1.10), cam, L)
_ck = {}
def _dinding_coret():
    if 'd' not in _ck: K = Sprite(); K.datar(banyak(*[turus((330 + i * 92, 700 + j * 84), 1.15, 5, .05 * ((i * 3 + j) % 3 - 1)) for j in range(3) for i in range(5)]), kertas('#e9dfc6', .05), kasar=1.0, alpha=.80); _ck['d'] = K.jadi((540, 960))
    return _ck['d']
def _selimut():
    if 's' not in _ck: K = Sprite(); K.lapis(P(('M', 520, 1064), ('C', 560, 1000, 640, 1010, 700, 1026), ('C', 780, 990, 900, 1000, 960, 1040), ('L', 972, 1300), ('C', 900, 1322, 850, 1290, 780, 1312), ('C', 730, 1322, 700, 1290, 668, 1300), ('L', 650, 1110), ('C', 600, 1100, 560, 1090, 520, 1064), ('Z',)), pola(lurik(54, .4), '#5c6f78', '#8c9a94'), by=12, bl=15); K.datar(banyak(G(5, (640, 1000), (700, 1080, 690, 1130, 730, 1200)), G(5, (800, 980), (840, 1070, 830, 1160, 870, 1230))), kertas('#36444b'), alpha=.6); _ck['s'] = K.jadi((540, 1040))
    return _ck['s']
# 12. Bapak menghitung di tempat Nenek
def bapak_hitung(u, T, p, M):
    b = p['sembilan']; cam, n = bidik(u, T, (0, (1.80, 430, 850), (1.96, 430, 845)), (b - .10, (2.35, 420, 790), (2.62, 420, 785)), batas=BR); im = terminal(cam, u, tutup=1); L = (.55 * kedip_(u, .5, .7, b), 0, 0); g = .5 + .5 * math.sin(u * 4.6)
    with pucat('bp'): bapak_duduk(im, cam, ND, NS, u, kiri=(-70, 372), kanan=(236, campur(66, 30, g)), tkanan='buka' if g > .5 else 'bulat', depan=('kiri', 'kanan'), kepala=dict(lirik=(5 * math.sin(u * 9), 4), m=M.m('tamu_pria'), alis=1.3, sipit=.12, rot=.02 * math.sin(u * 11), air=u + .6, mulut='bp_murung'))
    return silau_neon(cahaya(im, u, [(*layar(cam, 420, 800), 430 * cam[0], .74, FOTO)] + sinar_neon(cam, L), biru=.80, jenuh=.40, terang=1.14), cam, L)
# 13. Nenek berdiri di tempat Bapak dulu
def balas(u, T, p, M):
    b = p['jemput']; cam, _ = bidik(u, T, (0, (1.34, 540, 960), (1.46, 560, 930)), batas=BR); im = terminal(cam, u, bungkusan=None, tutup=1); L = (.45, .0, .0)
    with pucat('bp'): bapak_duduk(im, cam, NJ, NS, u, kiri=(-70, 372), kanan=(70, 372), depan=('kiri', 'kanan'), kepala=dict(lirik=(24, -12), m=0, alis=1.4, sipit=.10, rot=.06, mulut='bp_murung'))
    hantu_n(im, cam, BJ, .98, u, dict(lirik=(campur(-20, 0, eio((u - b - .35) / .25)), campur(14, 2, eio((u - b - .35) / .25))), m=M.m('tamu_tua'), melotot=.2, melek=True, senyum=True, rot=-.05), kiri=(-338, 158), kanan=(120, 420), depan=('kanan', 'kiri'), condong=-.05); return silau_neon(cahaya(im, u, [(*layar(cam, 700, 760), 520 * cam[0], .86, FOTO), (*layar(cam, 420, 900), 380 * cam[0], .40, FOTO)] + sinar_neon(cam, L), biru=.80, jenuh=.42, terang=1.14), cam, L)
def radio(u, T, p, M): isi = jauh(1.2, 9, dict(sembilan=99), M); KAM.clear(); return panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8), redup=.92 - .30 * eio((u - T + 2.25) / .55))
ADEGAN = dict(awal=awal, tanya=tanya, jauh=jauh, senang=senang, dekat=dekat, enam=enam, tidur=tidur, lalu=lalu, janji=janji, mengulang=mengulang, masuk=masuk, kosong=kosong_, bapak_hitung=bapak_hitung, balas=balas, radio=radio)
def sampul():
    cam = (1.0, 540, 960, 540, 960); im = _gang((1.35, 540, 900, 540, 960), .66); hantu_n(im, cam, (540, 1500), 1.86, .9, dict(lirik=(0, 3), m=.8, melotot=.4, melek=True), kaki=None); return cahaya(im, .9, [(540, 1200, 700, .86, FOTO), (200, 500, 700, .50, HANGAT), (900, 1500, 700, .36, DINGIN)], biru=.86, jenuh=.62, terang=1.20)
SAMPUL = dict(teks=('SEPULUH...', 'SEMBILAN...'), y=392)
