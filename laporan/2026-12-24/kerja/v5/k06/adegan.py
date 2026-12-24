"""K06 v5 — Potong Kuku Malam Hari (Bandung 1996). Tiap fungsi: (u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
from benda import *
C0 = (1, 540, 960, 540, 960)
campur_w = lambda a, b, u: tuple(campur(x, y, u) for x, y in zip(a, b))
def kosong(n, cam=C0): im = np.zeros((H, W, 3), np.uint8); tempel(im, S[n], cam=cam); return im
def ranjang(im, cam, dy=0):
    tempel(im, S['ranjang'], dy=dy, cam=cam); y = int(layar(cam, 0, 1872 + dy)[1])
    if y < H: im[max(0, y):] = (20, 14, 11)
def jepit(im, cam, xy, s, rot, buka): [tempel(im, S[k], dx=xy[0] - 420, dy=xy[1] - 970, sx=s, rot=rot + r * buka, cam=cam) for k, r in (('g_bawah', .10), ('g_atas', -.10))]
# 1. kamar: Rara bertanya, jari pucat sudah menunggu di tepi ranjang sejak bingkai pertama
def kamar(u, T, p, M):
    a, b, c = p['nenek'], p['rara'], p['patah']; k0, k1 = p['kuku'], p['boleh']; cam = kamera((0, 1.08, 556, 1226), (k0 - .30, 1.18, 540, 1220), (k0 + .30, 1.92, 352, 1470), (k1 - .20, 2.02, 348, 1474), (k1 + .30, 1.46, 640, 1040), (a - .20, 1.52, 636, 1030), (a + .40, 1.42, 420, 960), (b - .05, 1.44, 428, 962), (b + .50, 1.24, 560, 1190), (c - .15, 1.30, 520, 1230), (c + .70, 2.15, 330, 1500), (T, 2.36, 324, 1512), batas=(0, 0, W, 2300))(u)
    im = kosong('bg_kamar', jaga((1 + (cam[0] - 1) * .75, 540 + (cam[1] - 540) * .7, 960 + (cam[2] - 960) * .8, 540, 960))); kaget = eio((u - a) / .4)
    nenek(im, cam, t=u, lirik=(11 * eio((u - .8) / .5), 4 + 9 * kaget), m=M.m('tamu_tua'), rot=.05 * kaget, melotot=.45 * kaget)
    l = eio((u - .9) / .4) * (1 - eio((u - a + .5) / .3)) + eio((u - b) / .35); rara(im, cam, t=u, lirik=(-22 * l, 24 * l), m=M.m('tamu_anak'), rot=-.035 * l, alis=.6 + .5 * eio((u - a + .8) / .4))
    g = halus(u, 1.6); jp = max(0, math.sin((u - 1.3) * 7)) ** 6 * (1 if 1.2 < u < 2.4 else 0); jepit(im, cam, (872, 1150 + 5 * g), .62, -2.45, 1 - jp); tangan(im, cam, 'tr', (880, 1356 + 5 * g), .72, -.16 + .02 * g, .55, [.62, .60, .66, .74, .30], u); ranjang(im, cam)
    ks = eio((u - k0) / .3) * (1 - eio((u - k1 + .1) / .4)); k = [.16 + (.18 + .45 * ks) * max(0, math.sin(u * (2.9 + 0 * ks) - i * .6 + 3.2 * ks)) ** 3 for i in range(4)] + [0]; tangan(im, cam, 'tk', (318, 1962 - 112 * keluar((u + .25) / 1.0)), 1.02, .03 + .012 * halus(u, .9), .92, k, u, jari=(0, 1, 2, 3))
    lx, ly = layar(cam, 905, 600); hx, hy = layar(cam, 318, 1480); dk = max(ks, eio((u - c + .1) / .7))
    return cahaya(im, u, [(lx, ly, 720 * cam[0], 1.32 * lampu(u), HANGAT), (hx, hy, 340 * cam[0], .42 + .38 * dk, DINGIN)], biru=.74, jenuh=.60, terang=1.03)
# 2. dinding foto: siapa yang tinggal di rumah, siapa yang hilang, siapa yang menurunkan fotonya
FT = dict(foto_nenek=(236, 1230, .86), foto_rara=(566, 1262, .82), foto_paman=(884, 1216, .86), foto_kakek=(660, 640, 1.0))
def _taruh(im, cam, n, rot=0, geser=(0, 0), sp=None): x, y, s = FT[n]; tempel(im, S[sp or n], dx=x - 540 + geser[0], dy=y - (714 + 246 * s) + geser[1], sx=s, rot=rot, cam=cam)
def foto(u, T, p, M):
    k = kamera((0, 2.05, 262, 520), (p['rumah'] - .1, 1.95, 262, 560), (p['nenek'], 1.62, 300, 1200), (p['rara'] + .1, 1.62, 566, 1230), (p['paman'] + .1, 1.62, 800, 1200), (p['paman'] + .7, 1.62, 806, 1200), (p['kakek'] + .35, 1.52, 640, 690), (p['kabur'] + .2, 1.60, 650, 690), (T, 1.66, 654, 692)); cam = k(u)
    im = kosong('bg_foto', cam); tempel(im, S['kalender'], dx=262 - 540, dy=300 - 640, sx=.86, rot=.01 * halus(u, 1.0), cam=cam); ay = lambda t0: .05 * math.exp(-1.7 * max(0, u - t0)) * math.sin(9 * (u - t0)) if u > t0 else 0
    for n, w in (('foto_nenek', 'nenek'), ('foto_rara', 'rara'), ('foto_paman', 'paman')): _taruh(im, cam, n, ay(p[w]))
    _taruh(im, cam, 'foto_kakek', sp='bekas'); v = eio((u - p['kabur'] + .55) / .4); w = eio((u - p['kabur'] - .10) / .75); gx, gy = 640 * w, 40 * math.sin(w * 3.1) - 60 * w; r = ay(p['kakek'] + .3) + .10 * w
    if w < 1: _taruh(im, cam, 'foto_kakek', r, (gx, gy))
    if v > 0: xy = (campur(1420, 1010, v) + gx, 1010 + gy); tangan(im, cam, 'tp', xy, .95, -1.05 + .1 * w, .7, [.35, .3, .35, .45, 0], u)
    lx, ly = layar(cam, 560, 760); return cahaya(im, u, [(lx, ly, 900 * cam[0] ** .5, .98 * lampu(u), HANGAT)], biru=.95, jenuh=.56)
# 3. dari dalam kolong: penonton di tempat hantunya
def kolong(u, T, p, M):
    n0, td, ct, rr = p['nenek'], p['tangan'], p['cat'], p['rara']; cam = kamera((0, 1.0, 540, 960), (ct - .35, 1.07, 545, 1010), (ct + .55, 2.5, 640, 1348), (rr - .25, 2.62, 640, 1350), (rr + .5, 1.16, 575, 850), (T, 1.26, 600, 830))(u); im = kosong('bg_kolong', cam); v = keluar((u - n0) / .8); s = eio((u - td) / .5); q = eio((u - rr - .05) / .45)
    nenek(im, cam, (campur(500, 352, q), campur(260, 588, v)), .72, u, lirik=(-8 * halus(u, 1.2) * (1 - s) - 4, -14 * s - 3), m=0, rot=math.pi + .05 * halus(u, .8), badan=False, melotot=.35 + .6 * s)
    if q > 0: rara(im, cam, (752, campur(260, 588, keluar((u - rr) / .5))), .74, u, lirik=(20 * eio((u - rr - .9) / .4) - 6, -22 * eio((u - rr - 1.6) / .4)), m=M.m('tamu_anak'), rot=math.pi - .07, badan=False, alis=.7)
    tempel(im, S['kolong_atas'], cam=cam); gr = max(0, math.sin((u - p['garuk']) * 9.5)) * (1 if 0 < u - p['garuk'] < 1.3 else 0); k = [.10 + .10 * max(0, math.sin(u * 1.9 - i * .7)) ** 2 + .6 * gr for i in range(5)]
    tangan(im, cam, 'tk', (600 - 30 * q + 10 * halus(u, .6), 2010 - 60 * eio(u / 2.5) - 175 * q + 34 * gr), 1.62, .06 + .03 * halus(u, .7), 1.05 - .12 * s, k, u)
    x1, y1 = layar(cam, 520, 720); x2, y2 = layar(cam, 640, 1400); d = eio((u - ct) / .6) * (1 - eio((u - rr + .2) / .5)); return cahaya(im, u, [(x1, y1, 620 * cam[0], 1.25 * lampu(u), HANGAT), (x2, y2, 430 * cam[0] ** .6, .30 + .55 * d, DINGIN)], biru=.52, jenuh=.62)
# 4. lorong: satu-satunya pintu hijau; lalu Paman dengan kuncinya
def _pintu_lorong(im, cam, gt, gembok=True, t=0):
    tempel(im, S['kusen'], cam=cam); j = 2.6 * math.sin(t * 19) * gt; tempel(im, S['pintu_hijau'], dx=j, rot=.0022 * math.sin(t * 17) * gt, cam=cam)
    if gembok: tempel(im, S['gembok'], dx=652 - 540 + j, dy=846 - 880, sx=.42, rot=.10 * math.sin(t * 15) * gt + .02 * halus(t, 1.3), cam=cam)
def lorong(u, T, p, M):
    g, q = p['garuk'], p['paman']; cam = kamera((0, 2.9, 540, 905), (.25, 2.75, 540, 905), (1.75, 1.0, 540, 960), (g - .5, 1.12, 540, 930), (g + .2, 1.55, 540, 860), (q - .25, 1.66, 545, 850), (q + .40, 1.0, 560, 1010), (T, 1.05, 575, 1010))(u); im = kosong('bg_lorong', cam); gt = eio((u - g + .15) / .25) * (1 - eio((u - q + .5) / .4)) * (.55 + .45 * math.sin((u - g) * 5.2)); _pintu_lorong(im, cam, max(0, gt), t=u)
    if gt > .05: debu(im, cam, u, 9, 3, (410, 520, 270, 640), 260, .7 * gt)
    ay = .05 * halus(u, 1.5) + .05 * gt; tempel(im, S['bohlam'], rot=ay, cam=cam); v = keluar((u - q + .25) / .55)
    if v > 0:
        x = campur(1560, 770, v); kx, ky = x - 356, 1540
        tangan(im, cam, 'tp', (kx, ky), .92, -.20, .7, [.95, .06, .95, .95, .5], u); tempel(im, S['kunci'], dx=kx - 62 - 540, dy=ky - 330 - 800, sx=.98, rot=.42 * math.sin(u * 5.2) * math.exp(-.35 * max(0, u - q)), cam=cam)
        pria(im, cam, 'pm', (x, 1275), 1.10, u, lirik=(-16 + 30 * eio((u - q - 1.0) / .3), 3), m=M.m('tamu_pria'), rot=-.03 + .04 * v, sipit=.8, alis=.5)
    lx, ly = layar(cam, 540 + 380 * math.sin(-ay), 330); return cahaya(im, u, [(lx, ly, 620 * cam[0], 1.22 * lampu(u, 2) * (1 - .22 * max(0, gt)), HANGAT), (*layar(cam, 760, 1100), 520, .62 * v, HANGAT)], biru=.62, jenuh=.58)
# 5. dari dalam kamar belakang: pintu didobrak
def dobrak(u, T, p, M):
    b = p['dobrak']; e = u - b; g = max(0, 1 - abs(e + .45) / .12) * .6 + (math.exp(-7 * e) if e > 0 else 0); cam = kamera((0, 1.05, 540, 940), (b, 1.08, 540, 940), (b + .5, 1.18, 540, 930), (T, 1.26, 540, 920))(u); cam = (cam[0], cam[1] + 9 * g * math.sin(u * 60), cam[2] + 6 * g * math.cos(u * 53), 540, 960); im = kosong('luar_pintu', cam); v = eio(e / .22)
    nenek(im, cam, (548, 1010), .98, u, lirik=(-14 * math.sin(max(0, e - .5) * 2.6), 8), rot=.02, melotot=.55); tempel(im, S['daun'], sx=campur(1, -.16, v) if v < 1 else -.16 - .03 * math.exp(-5 * e) * math.sin(e * 22), sy=1, cam=cam); tempel(im, S['dinding_gelap'], cam=cam); debu(im, cam, u, 22, 5, (230, 300, 640, 1300), 55, .75 * v); x, y = layar(cam, 545, 860)
    return cahaya(im, u, [(x, y, campur(760, 560, v) * cam[0], campur(.62, 1.28, v) * lampu(u), campur_w((.92, .90, .82), HANGAT, v))], biru=campur(1.05, .46, v), jenuh=.56)
# 6. pintu penuh garukan -> lantai -> sandal Kakek (satu gerak kamera)
def garukan(u, T, p, M):
    sd, kb = p['sandal'], p['kabur']; cam = kamera((0, 1.30, 520, 520), (sd - .35, 1.42, 560, 1120), (sd + .55, 1.34, 540, 2010), (kb, 1.42, 540, 2020), (T, 1.74, 540, 2030), batas=(0, 0, W, 3300))(u); im = kosong('bg_dalam', cam); tempel(im, S['lantai_dalam'], dy=1640, cam=cam); tempel(im, S['sandal'], dy=2060 - 940, sx=.86, rot=-.04, cam=cam); h = keluar((u - kb - .35) / 1.1)
    if h > 0: tangan(im, cam, 'tk', (campur(1360, 950, h), 2130), .92, -1.34 + .02 * halus(u, 1.1), .9, [.25, .2, .25, .35, .1], u)
    x, y = cam[1] + 60 * halus(u, 1.7) * (1 - eio((u - sd) / .5)), cam[2] + 26 * halus(u, 2.1, 2); lx, ly = layar(cam, x, y - 20); debu(im, cam, u, 12, 8, (150, cam[2] - 700, 760, 1400), 20, .5); return cahaya(im, u, [(lx, ly, 500 * cam[0] ** .5, 1.42 * lampu(u, 5) * (1 - .28 * h), HANGAT)], biru=.34, jenuh=.56)
# 7. Nenek memotong kuku Kakek
def potong(u, T, p, M):
    j = p['potong']; cam = kamera((0, 1.10, 556, 1130), (j, 1.17, 560, 1150), (T, 1.27, 570, 1160), batas=(0, 0, W, 2300))(u); im = kosong('bg_kamar', jaga((1.5, 440, 760, 540, 960))); al = eio((u - .10) / 1.2)
    hantu_kakek(im, cam, (800, 1000), .84, u, ((-20, 14), (-10, 18)), .85, alpha=al); nenek(im, cam, (330, 950), .98, u, lirik=(14, 20), m=M.m('tamu_tua'), rot=.10 + .02 * halus(u, .7), melotot=.1, air=u + .4); ranjang(im, cam, 40); jp = max([math.exp(-((u - q) / .06) ** 2) for q in (j, j + .95)])
    tangan(im, cam, 'tn', (130, 1640), .98, 1.02, .8, [.5, .45, .5, .55, .2], u, balik=True, gerak=.5); tangan(im, cam, 'tk', (1010, 1500), .98, -1.12 + .012 * halus(u, .8), .85, [.12, .10, .14, .2, .1], u, gerak=.5); jepit(im, cam, (330, 1300), .60, .10, 1 - jp); tangan(im, cam, 'tn', (190, 1360), .70, 1.28, .5, [.75, .7, .75, .8, .3], u, gerak=.4)
    for q in (j, j + .95):
        e = u - q
        if 0 < e < 1.1: tempel(im, S['kuku'], dx=505 + 70 * e - 545, dy=1300 + 1500 * e * e - 90 * e - 968, rot=7 * e, sx=1.0, cam=cam)
    lx, ly = layar(cam, 330, 920); gx, gy = layar(cam, 810, 900); return cahaya(im, u, [(lx, ly, 560 * cam[0], 1.05 * lampu(u), HANGAT), (gx, gy, 420 * cam[0], .72 * al, DINGIN), (*layar(cam, 560, 1360), 420, .62, HANGAT)], biru=.42, jenuh=.56)
# 8. pagi: di dinding, foto Kakek kembali; foto Paman yang tidak ada
def fotopagi(u, T, p, M):
    h = p['hilang']; cam = kamera((0, 1.50, 650, 700), (h - .15, 1.50, 780, 1010), (h + .45, 1.75, 850, 1190), (T, 1.86, 860, 1195))(u); im = kosong('bg_foto', cam); tempel(im, S['kalender'], dx=262 - 540, dy=300 - 640, sx=.86, cam=cam); [_taruh(im, cam, n) for n in ('foto_nenek', 'foto_rara', 'foto_kakek')]; _taruh(im, cam, 'foto_paman', sp='bekas'); e = max(0, u - h + .22); _taruh(im, cam, 'foto_paman', .03 * math.sin(u * 7) * (u > h - 1.0) + .95 * e ** 1.4, (-60 * e, 1500 * e * e)) if e < .9 else None; debu(im, cam, u, 12, 2, (100, 300, 900, 1300), 14, .55)
    return cahaya(im, u, [(*layar(cam, 200, 500), 1100, 1.05, PAGI)], biru=1.55, jenuh=.56)
def lorongpagi(u, T, p, M):
    g = p['garuk']; k = p['kunci']; cam = kamera((0, 1.0, 540, 930), (k - .1, 1.25, 560, 880), (k + .5, 2.5, 618, 860), (g - .75, 2.62, 612, 868), (g + .1, 1.72, 548, 870), (T, 2.0, 545, 880))(u); im = kosong('bg_lorong', cam); gt = eio((u - g) / .2) * (.6 + .4 * math.sin((u - g) * 6)); _pintu_lorong(im, cam, max(0, gt) * 1.7, t=u); tempel(im, S['bohlam'], rot=.02 * halus(u, 1.2) + .04 * gt, cam=cam)
    if gt > .05: debu(im, cam, u, 12, 3, (410, 520, 270, 640), 240, .7 * gt)
    return cahaya(im, u, [(*layar(cam, 120, 900), 900 * cam[0] ** .5, .95 * (1 - .3 * gt), PAGI)], biru=1.18 * (1 - .22 * gt), jenuh=.56)
# 9. sarapan: "Paling... tikus."
def _makan_isi(u, p, M, genggam=0.0, cam=C0):
    q, w = p.get('nenek', 0), p.get('tikus', 1); im = kosong('bg_makan', cam); gt = .5 * (1 + math.sin(u * 3.1)) * (1 if p.get('garuk', True) else 0); tempel(im, S['pintu_hijau'], dx=452 - 408 + 1.6 * math.sin(u * 19) * gt, dy=-120, sx=.70, cam=cam, p=(408, 850)); tempel(im, S['gembok'], dx=628 - 540, dy=742 - 880, sx=.28, cam=cam)
    mn = eio((u - .1) / .6) * (1 - eio((u - q + .75) / .5)); mt = eio((u - w - .55) / .35); nenek(im, cam, (300, 1010), .95, u, lirik=(6 * mt, 3 - 2 * mt + 8 * mn), m=M.m('tamu_tua') if u >= q - .1 else 0, rot=.05 * mn - .015, tutup=.45 * mn, melek=u > w - .3, senyum=u > w, melotot=.10 * mt)
    rara(im, cam, (846, 1185), .80, u + 2.35, lirik=(-26 + 10 * eio((u - q) / .3), -8 + 4 * eio((u - q) / .3)), m=M.m('tamu_anak'), rot=-.05, alis=.9); cx, cy = 340 - 14 * mn, 1318 - 146 * mn + 2 * halus(u, 1.1)
    lengan(im, cam, 'n', (cx - 158, cy + 212), .66, .62 - .10 * mn); tempel(im, S['cangkir'], dx=cx - 546, dy=cy - 1070, sx=.74, rot=-.22 * mn, cam=cam); tangan(im, cam, 'tn', (cx - 158, cy + 212), .70, .62 - .10 * mn, .45, [.80, .74, .78, .84, .35], u, gerak=.4); tempel(im, S['meja'], cam=cam)
    y = int(layar(cam, 0, 1900)[1]); (im.__setitem__(slice(y, None), im[max(0, y - 8):y - 3].mean((0, 1)).astype(np.uint8)) if 8 < y < H else None)
    lengan(im, cam, 'n', (492, 1462), .84, 2.30); tangan(im, cam, 'tn', (492, 1462), .90, 2.30 + .008 * halus(u, .9) + .05 * genggam, .85 - .25 * genggam, [q_ + .42 * genggam for q_ in (.40, .34, .36, .42, .15)], u, gerak=.5); tempel(im, S['kunci'], dx=640 - 540, dy=1592 - 800, sx=.86, rot=1.32 + .01 * halus(u, 1.2), cam=cam); return im
def _pagi(im, u, cam): return cahaya(im, u, [(*layar(cam, 160, 430), 1150 * cam[0] ** .5, .66, PAGI), (*layar(cam, 430, 1150), 640, .30, HANGAT), (*layar(cam, 640, 1600), 540 * cam[0] ** .5, .50, PAGI)], biru=1.30, jenuh=.58)
def makan(u, T, p, M): q, w = p['nenek'], p['tikus']; cam = kamera((0, 1.0, 560, 960), (q - .3, 1.10, 590, 960), (q + .35, 1.30, 400, 900), (w - .05, 1.34, 380, 880), (w + .75, 1.62, 330, 830), (T, 1.70, 328, 828))(u); return _pagi(_makan_isi(u, p, M, cam=cam), u, cam)
# 10. penutup: ternyata panggung kertas di meja siaran Kak Ratih
def radio(u, T, p, M):
    a = p['tanya']; k = kamera((0, 1.95, 610, 1545), (a - .35, 2.10, 616, 1560), (a + .55, 1.0, 540, 960), (T, 1.0, 540, 960), batas=(0, 0, W, 2030)); cam = k(u); isi = _pagi(_makan_isi(u + 3, dict(nenek=-9, tikus=-9), M, genggam=eio((u - .55) / .7), cam=cam), u, cam); z = (u - a - .05) / 1.25; tp = (u - T + 1.80) / .8
    return panggung_radio(isi, z, u, tutup=max(0, tp), intip=max(0, (u - T + 1.02) / .4)) if z > 0 else isi
ADEGAN = dict(kamar=kamar, foto=foto, kolong=kolong, lorong=lorong, dobrak=dobrak, garukan=garukan, potong=potong, fotopagi=fotopagi, lorongpagi=lorongpagi, makan=makan, radio=radio)
