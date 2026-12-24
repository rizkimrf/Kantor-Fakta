"""K06 v6 — Potong Kuku Malam Hari (Bandung 1996), TOKOH BADAN UTUH (catatan Bos 24 Des 15.31-15.34). (u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
from panggung import *
BB = (0, 0, W, 2300)
NEN, RAR = (372, 752), (664, 826)
def jepit(im, cam, xy, s, rot, buka): [tempel(im, S[k], dx=xy[0] - 420, dy=xy[1] - 970, sx=s, rot=rot + r * buka, cam=cam) for k, r in (('g_bawah', .12), ('g_atas', -.12))]
def tangan_kolong(im, cam, u, x=612, y=1262, s=.44, rot=math.pi + .08, garuk=0.0, tk=None):
    k = tk or [.10 + (.22 + .4 * garuk) * max(0, math.sin(u * (2.3 + 5 * garuk) - i * .65)) ** 3 for i in range(4)] + [.1]; tangan(im, cam, 'tk', (x + 3 * halus(u, .7), y + 4 * halus(u, .6, 3)), s, rot + .02 * halus(u, .5), .95, k, u)
# 1. dua orang duduk di dipan; tangan dari kolong menunggu sejak bingkai pertama
def kamar(u, T, p, M):
    a, b, c, k0, k1 = (p[q] for q in ('nenek', 'rara', 'patah', 'kuku', 'boleh'))
    cam = kamera((0, 1.12, 540, 1010), (k0 - .45, 1.20, 552, 1030), (k0 + .42, 1.66, 596, 1120), (k1 - .30, 1.74, 600, 1130), (k1 + .45, 2.00, 650, 770), (a - .20, 2.06, 650, 764), (a + .42, 1.96, 396, 706), (b - .05, 2.0, 396, 702), (b + .50, 1.42, 545, 930), (c - .15, 1.46, 556, 960), (c + .62, 2.25, 612, 1258), (T, 2.45, 612, 1268), batas=BB)(u)
    im = kamar_dipan(cam); dk = max(eio((u - k0) / .4) * (1 - eio((u - k1) / .4)), eio((u - c) / .5)); tangan_kolong(im, cam, u, garuk=.5 * dk); redam_kolong(im, cam); tempel(im, S['dipan'], cam=cam)
    kg = eio((u - a) / .3); nen = dict(lirik=(18 * eio((u - .5) / .3) * (1 - eio((u - a - .9) / .3)), 2 + 14 * eio((u - a - .9) / .3)), m=M.m('tamu_tua'), melotot=.62 * kg); orang(im, cam, 'n', (NEN[0] + 4 * kg, NEN[1] - 7 * kg * (1 - eio((u - a - .3) / .5))), .62, u, kiri=(-118, 372), kanan=(campur(104, 30, kg), campur(376, 184, kg)), kaki='duduk', condong=.03 * eio((u - .4) / .5) - .05 * kg, kepala=nen)
    l1, l2, l3 = eio((u - .25) / .25) * (1 - eio((u - k0 + .75) / .3)), eio((u - k0 + .75) / .3) * (1 - eio((u - k1 + .1) / .3)), eio((u - k1 + .1) / .3) * (1 - eio((u - a - .1) / .3)); l4 = eio((u - b + .1) / .3); ang = eio((u - b) / .35) * (1 - eio((u - c + .1) / .4))
    h = orang(im, cam, 'r', RAR, .60, u, kiri=(campur(-104, -196, ang), campur(268, 128, ang)), kanan=(campur(70, 190, ang), campur(188, 118, ang)), tkanan='bulat', tkiri='bulat', kaki=.92, ayun=.045 * math.sin(u * 2.5), condong=-.04 * l1 - .03 * l3 + .02 * math.sin(u * 1.4), kepala=dict(lirik=(-26 * l1 - 6 * l2 - 26 * l3 - 20 * l4, 26 * l2 + 4 * l3), m=M.m('tamu_anak'), alis=.6 + .5 * l2, rot=-.03 * l1 + .02 * l2))
    jp = max(0, math.sin((u - 1.3) * 7)) ** 6 * (1 if 1.2 < u < 2.4 else 0); jepit(im, cam, (h['kanan'][0] - 14, h['kanan'][1] + 16), .34, -2.5, 1 - jp)
    lx, ly = layar(cam, 905, 610); hx, hy = layar(cam, 612, 1390); return cahaya(im, u, [(lx, ly, 900 * cam[0] ** .8, 1.30 * lampu(u), HANGAT), (hx, hy, 300 * cam[0], .40 + .34 * dk, DINGIN)], biru=.82, jenuh=.62, terang=1.05)
# 2. dinding foto keluarga; Paman yang menurunkan foto Kakek
FT = dict(n=(214, 1200, .84), r=(548, 1226, .82), pm=(868, 1192, .84), kk=(640, 590, 1.0))
def _taruh(im, cam, n, rot=0, geser=(0, 0), bekas=False): x, y, s = FT[n]; tempel(im, S['bekas'] if bekas else potret(n), dx=x - 540 + geser[0], dy=y - (714 + 246 * s) + geser[1], sx=s, rot=rot, cam=cam)
def foto(u, T, p, M):
    cam = kamera((0, 2.0, 262, 490), (p['rumah'] - .1, 1.90, 262, 520), (p['nenek'], 1.62, 300, 1170), (p['rara'] + .1, 1.62, 548, 1196), (p['paman'] + .15, 1.62, 790, 1170), (p['paman'] + .7, 1.62, 796, 1166), (p['kakek'] + .4, 1.50, 640, 690), (p['kabur'] - .7, 1.46, 690, 760), (T, 1.50, 700, 770), batas=(0, 0, W, 1900))(u)
    im = kosong('bg_foto', cam); tempel(im, S['kalender'], dx=262 - 540, dy=290 - 640, sx=.86, rot=.01 * halus(u, 1.0), cam=cam); ay = lambda t0: .05 * math.exp(-1.7 * max(0, u - t0)) * math.sin(9 * (u - t0)) if u > t0 else 0
    for n, w in (('n', 'nenek'), ('r', 'rara'), ('pm', 'paman')): _taruh(im, cam, n, ay(p[w]))
    _taruh(im, cam, 'kk', bekas=True); k = p['kabur']; v = keluar((u - k + 1.0) / .6); w = eio((u - k - .02) / .85); gx = 640 * w; _taruh(im, cam, 'kk', ay(p['kakek'] + .3) - .07 * w, (gx, 26 * w))
    if v > 0:
        x = campur(1380, 905, v) + gx; gr = eio((u - k + .62) / .4); orang(im, cam, 'pm', (x, 985), .66, u, kiri=(campur(-150, -166, gr), campur(380, -268, gr)), kanan=(132, 432), kaki=None, depan=('kiri',), condong=.05 * w, kepala=dict(lirik=(-20 + 16 * eio((u - k + .35) / .2), -6), sipit=.75, alis=.6))
    return cahaya(im, u, [(*layar(cam, 560, 760), 900 * cam[0] ** .5, 1.0 * lampu(u), HANGAT)], biru=.98, jenuh=.56)
# 3. dari dalam kolong: penonton di tempat yang menunggu
def kolong(u, T, p, M):
    n0, td, ct, rr = p['nenek'], p['tangan'], p['cat'], p['rara']; cam = kamera((0, 1.0, 540, 960), (ct - .40, 1.08, 548, 990), (ct + .50, 2.35, 655, 1165), (rr - .34, 2.5, 655, 1160), (rr + .50, 1.24, 610, 800), (T, 1.33, 618, 790))(u); im = kosong('bg_kolong', cam); v = keluar((u - n0 - .1) / .75); s = eio((u - td) / .5); q = eio((u - rr - .05) / .45)
    tempel(im, S['tk_n'], dx=196 - NX, dy=330 - (NY + 430), sx=.98, rot=.02 * math.sin(u * 1.6), cam=cam)
    nenek(im, cam, (campur(520, 440, q), campur(200, 560, v)), .78, u, lirik=(10 * halus(u, 1.2) * (1 - s) - 8 * s, -14 * s - 2), rot=math.pi + .06 * halus(u, .8), badan=False, melotot=.35 + .6 * s)
    if q > 0: rara(im, cam, (792, campur(230, 570, keluar((u - rr) / .5))), .78, u, lirik=(20 * eio((u - rr - .9) / .4) - 4, -22 * eio((u - rr - 1.5) / .4)), m=M.m('tamu_anak'), rot=math.pi - .06, badan=False, alis=.7)
    tempel(im, S['kolong_atas'], cam=cam); gr = max(0, math.sin((u - p['garuk']) * 9.5)) * (1 if 0 < u - p['garuk'] < 1.3 else 0); k = [.08 + .10 * max(0, math.sin(u * 1.9 - i * .7)) ** 2 + .55 * gr for i in range(5)]
    tangan(im, cam, 'tk', (650 - 40 * q + 8 * halus(u, .6), 1660 - 40 * eio(u / 2.5) - 60 * q + 26 * gr), 1.06, .05 + .03 * halus(u, .7), 1.0 - .1 * s, k, u)
    d = eio((u - ct) / .6) * (1 - eio((u - rr + .2) / .5)); return cahaya(im, u, [(*layar(cam, 520, 700), 640 * cam[0], 1.30 * lampu(u), HANGAT), (*layar(cam, 655, 1220), 380 * cam[0] ** .6, .24 + .22 * d, DINGIN)], biru=.56, jenuh=.62, terang=1.04)
# 4. lorong: satu-satunya pintu hijau; Paman memegang kuncinya
def _pintu_lorong(im, cam, gt, gembok=True, t=0):
    tempel(im, S['kusen'], cam=cam); j = 2.6 * math.sin(t * 19) * gt; tempel(im, S['pintu_hijau'], dx=j, rot=.0022 * math.sin(t * 17) * gt, cam=cam)
    if gembok: tempel(im, S['gembok'], dx=652 - 540 + j, dy=846 - 880, sx=.42, rot=.10 * math.sin(t * 15) * gt + .02 * halus(t, 1.3), cam=cam)
def lorong(u, T, p, M):
    g, q = p['garuk'], p['paman']; cam = kamera((0, 2.9, 540, 905), (.25, 2.75, 540, 905), (1.8, 1.04, 520, 985), (g - .6, 1.12, 510, 980), (g + .25, 1.52, 520, 880), (q - .25, 1.60, 524, 876), (q + .45, 1.24, 560, 960), (T, 1.34, 610, 950))(u); im = kosong('bg_lorong', cam); gt = eio((u - g + .15) / .25) * (1 - eio((u - q + .5) / .4)) * (.55 + .45 * math.sin((u - g) * 5.2)); _pintu_lorong(im, cam, max(0, gt), t=u)
    if gt > .05: debu(im, cam, u, 9, 3, (410, 520, 270, 640), 260, .7 * gt)
    ay = .05 * halus(u, 1.5) + .05 * gt; tempel(im, S['bohlam'], rot=ay, cam=cam); v = keluar((u - q + .30) / .6); tk = eio((u - g) / .4); orang(im, cam, 'n', (236, 860), .70, u, kiri=(-128, 434), kanan=(campur(126, 34, tk), campur(434, 184, tk)), kepala=dict(lirik=(20 - 2 * eio((u - q) / .3), -2), melotot=.35 * tk), condong=-.03 * tk)
    if v > 0:
        x = campur(1400, 838, v); h = orang(im, cam, 'pm', (x, 812), .72, u, kiri=(campur(-134, -176, eio((u - q) / .5)), campur(440, 196, eio((u - q) / .5))), kanan=(134, 446), depan=('kiri',), kepala=dict(lirik=(-20 + 36 * eio((u - q - .95) / .3), 2), m=M.m('tamu_pria'), sipit=.8, alis=.5, rot=-.02), condong=-.03)
        tempel(im, S['kunci'], dx=h['kiri'][0] - 540 - 4, dy=h['kiri'][1] + 84 - 800, sx=.40, rot=.40 * math.sin(u * 5.2) * math.exp(-.35 * max(0, u - q)), cam=cam)
    return cahaya(im, u, [(*layar(cam, 540 + 380 * math.sin(-ay), 330), 660 * cam[0], 1.26 * lampu(u, 2) * (1 - .22 * max(0, gt)), HANGAT), (*layar(cam, 540, 1050), 620, .46, HANGAT)], biru=.72, jenuh=.60)
# 5. dari dalam kamar belakang: pintu didobrak
def dobrak(u, T, p, M):
    b = p['dobrak']; e = u - b; g = max(0, 1 - abs(e + .45) / .12) * .6 + (math.exp(-7 * e) if e > 0 else 0); z = kamera((0, 1.05, 540, 940), (b, 1.08, 540, 940), (b + .5, 1.18, 540, 930), (T, 1.28, 540, 920))(u); cam = (z[0], z[1] + 9 * g * math.sin(u * 60), z[2] + 6 * g * math.cos(u * 53), 540, 960); im = kosong('luar_pintu', cam); v = eio(e / .22); w = eio((e - .1) / .5)
    orang(im, cam, 'n', (545, 800), .82, u, kiri=(campur(-150, -122, w), campur(196, 424, w)), kanan=(campur(150, 122, w), campur(196, 424, w)), tkiri='buka', tkanan='buka', condong=.02 * (1 - w), kepala=dict(lirik=(-14 * math.sin(max(0, e - .5) * 2.6), 6), melotot=.55, melek=True))
    tempel(im, S['daun'], sx=campur(1, -.16, v) if v < 1 else -.16 - .03 * math.exp(-5 * e) * math.sin(e * 22), sy=1, cam=cam); tempel(im, S['dinding_gelap'], cam=cam); debu(im, cam, u, 22, 5, (230, 300, 640, 1300), 55, .75 * v); x, y = layar(cam, 545, 860)
    return cahaya(im, u, [(x, y, campur(760, 640, v) * cam[0], campur(.62, 1.26, v) * lampu(u), campur_w((.92, .90, .82), HANGAT, v))], biru=campur(1.05, .50, v), jenuh=.56)
# 6. pintu penuh garukan -> lantai -> Nenek berlutut memegang sandal Kakek
def garukan(u, T, p, M):
    sd, kb = p['sandal'], p['kabur']; cam = kamera((0, 1.28, 520, 520), (sd - .40, 1.36, 540, 760), (sd + .60, 1.22, 545, 1830), (kb - .1, 1.30, 550, 1810), (kb + .9, 1.72, 610, 1660), (T, 1.90, 612, 1640), batas=(0, 0, W, 3300))(u); im = kosong('bg_dalam', cam); tempel(im, S['lantai_dalam'], dy=1640, cam=cam); g = eio((u - sd - .3) / .7); k = eio((u - kb + .1) / .8)
    tempel(im, S['sandal'], dx=-150, dy=2060 - 940 + 20, sx=.50, rot=-.06, cam=cam)
    h = orang(im, cam, 'n', (640, 1598 + 10 * g), .84, u, kiri=(campur(-120, -236, g) + 196 * k, campur(372, 440, g) - 232 * k), kanan=(campur(116, 40, k), campur(400, 226, k)), kaki=.30, condong=-.10 * g + .05 * k, depan=('kanan', 'kiri'), kepala=dict(lirik=(-16 * (1 - k), 18 - 8 * k), rot=.05 * k - .05 * g, tutup=.25 * k, air=u - kb + .2 if u > kb - .2 else None, melotot=.3 * g * (1 - k)))
    x, y = cam[1] + 60 * halus(u, 1.7) * (1 - eio((u - sd) / .5)), cam[2] + 26 * halus(u, 2.1, 2); lx, ly = layar(cam, x, y - 20); debu(im, cam, u, 12, 8, (150, cam[2] - 700, 760, 1400), 20, .5); return cahaya(im, u, [(lx, ly, 560 * cam[0] ** .5, 1.40 * lampu(u, 5), HANGAT)], biru=.42, jenuh=.58, terang=1.03)
# 7. malam itu Nenek memotong kuku Kakek
def potong(u, T, p, M):
    j = p['potong']; cam = kamera((0, 1.62, 530, 840), (j, 1.80, 528, 830), (T, 2.02, 526, 815), batas=BB)(u); im = kamar_dipan(cam); tempel(im, S['dipan'], cam=cam); al = eio((u - .15) / 1.2); jp = max([math.exp(-((u - q) / .06) ** 2) for q in (j, j + .95)])
    orang(im, cam, 'gk', (694, 742), .62, u, kiri=(-214, 252), kanan=(140, 380), kaki='duduk', alpha=al, condong=-.03, hantu=dict(lirik=((-20, 14), (-10, 18)), renggang=.9))
    h = orang(im, cam, 'n', NEN, .62, u, kiri=(60, 300), kanan=(186, 262), kaki='duduk', condong=.05, kepala=dict(lirik=(16, 18), m=M.m('tamu_tua'), rot=.05 + .015 * halus(u, .7), tutup=.15, air=u + .4)); jepit(im, cam, (h['kanan'][0] + 26, h['kanan'][1] - 8), .30, .10, 1 - jp)
    for q in (j, j + .95):
        e = u - q
        if 0 < e < .9: tempel(im, S['kuku'], dx=h['kanan'][0] + 48 + 40 * e - 545, dy=h['kanan'][1] + 900 * e * e - 60 * e - 968, rot=7 * e, sx=.5, cam=cam)
    return cahaya(im, u, [(*layar(cam, 330, 640), 520 * cam[0], .98 * lampu(u), HANGAT), (*layar(cam, 760, 700), 430 * cam[0], .66 * al, DINGIN)], biru=.62, jenuh=.58, terang=1.06)
# 8. pagi: foto Kakek kembali, foto Paman jatuh; pintu terkunci lagi, Rara mendengar garukan
def fotopagi(u, T, p, M):
    h = p['hilang']; cam = kamera((0, 1.46, 650, 720), (h - .15, 1.50, 760, 1000), (h + .45, 1.70, 850, 1170), (max(T, h + 1.2), 1.78, 856, 1176), batas=(0, 0, W, 1900))(u); im = kosong('bg_foto', cam); tempel(im, S['kalender'], dx=262 - 540, dy=290 - 640, sx=.86, cam=cam); [_taruh(im, cam, n) for n in ('n', 'r', 'kk')]; _taruh(im, cam, 'pm', bekas=True); e = max(0, u - h + .22)
    if e < .9: _taruh(im, cam, 'pm', .03 * math.sin(u * 7) * (u > h - 1.0) + .95 * e ** 1.4, (-60 * e, 1500 * e * e))
    debu(im, cam, u, 12, 2, (100, 300, 900, 1300), 14, .55); return cahaya(im, u, [(*layar(cam, 200, 500), 1100, 1.05, PAGI)], biru=1.55, jenuh=.56)
def lorongpagi(u, T, p, M):
    g, k = p['garuk'], p['kunci']; cam = kamera((0, 1.04, 540, 960), (k - .1, 1.30, 575, 880), (k + .5, 2.4, 622, 862), (g - .75, 2.5, 616, 868), (g + .1, 1.36, 470, 930), (T, 1.50, 450, 925))(u); im = kosong('bg_lorong', cam); gt = eio((u - g) / .2) * (.6 + .4 * math.sin((u - g) * 6)); _pintu_lorong(im, cam, max(0, gt) * 1.7, t=u); tempel(im, S['bohlam'], rot=.02 * halus(u, 1.2) + .04 * gt, cam=cam)
    if gt > .05: debu(im, cam, u, 12, 3, (410, 520, 270, 640), 240, .7 * gt)
    w = eio((u - g - .05) / .35); orang(im, cam, 'r', (246, 1040), .66, u, kiri=(-104, 330), kanan=(campur(104, 26, w), campur(330, 34, w)), kepala=dict(lirik=(28, -6), alis=1.1, m=.25 * w), condong=-.05 * w); return cahaya(im, u, [(*layar(cam, 120, 900), 900 * cam[0] ** .5, .98 * (1 - .22 * gt), PAGI)], biru=1.20 * (1 - .15 * gt), jenuh=.58)
# 9. sarapan: "Paling... tikus."
def _makan_isi(u, p, M, cam=C0):
    q, w = p.get('nenek', 0), p.get('tikus', 1); im = kosong('bg_makan', cam); gt = .5 * (1 + math.sin(u * 3.1)); tempel(im, S['pintu_hijau'], dx=452 - 408 + 1.6 * math.sin(u * 19) * gt, dy=-120, sx=.70, cam=cam, p=(408, 850)); tempel(im, S['gembok'], dx=628 - 540, dy=742 - 880, sx=.28, cam=cam)
    mn = eio((u - .1) / .6) * (1 - eio((u - q + .75) / .5)); mt = eio((u - w - .55) / .35); h = orang(im, cam, 'n', (296, 1010), .86, u, kiri=(-122, 424), kanan=(campur(100, 34, mn), campur(250, 26, mn)), kaki=None, kepala=dict(lirik=(8 * mt, 3 - 2 * mt + 8 * mn), m=M.m('tamu_tua') if u >= q - .1 else 0, rot=.05 * mn - .015, tutup=.45 * mn, melek=u > w - .3, senyum=u > w, melotot=.10 * mt))
    hx, hy, _ = h['kanan']; tempel(im, S['cangkir'], dx=hx - 46 - 546, dy=hy + 4 - 1070, sx=.46, rot=-.24 * mn, cam=cam)
    orang(im, cam, 'r', (800, 1130), .82, u + 2.35, kiri=(-98, 320), kanan=(98, 320), kaki=None, kepala=dict(lirik=(-28 + 10 * eio((u - q) / .3), -4), m=M.m('tamu_anak'), alis=.9, rot=-.04)); tempel(im, S['meja'], cam=cam); return im
def _pagi(im, u, cam): return cahaya(im, u, [(*layar(cam, 160, 430), 1150 * cam[0] ** .5, .70, PAGI), (*layar(cam, 430, 1000), 640, .32, HANGAT)], biru=1.32, jenuh=.60)
def makan(u, T, p, M): q, w = p['nenek'], p['tikus']; cam = kamera((0, 1.04, 560, 960), (q - .3, 1.16, 560, 950), (q + .35, 1.50, 380, 850), (w - .05, 1.55, 366, 840), (w + .75, 2.02, 318, 800), (T, 2.14, 314, 796))(u); return _pagi(_makan_isi(u, p, M, cam=cam), u, cam)
# 10. kuncinya: genggaman terbuka
def kunci(u, T, p, M):
    b = eio((u - .35) / .7); cam = kamera((0, 1.12, 560, 930), (T, 1.34, 590, 925))(u); im = kosong('bg_makan', (1.6, 420, 700, 540, 960)); tempel(im, S['meja'], dy=-760, cam=cam); y = int(layar(cam, 0, 1140)[1]); im[max(0, y):] = im[max(0, y - 8):y - 3].mean((0, 1)).astype(np.uint8) if 8 < y < H else im[max(0, y):]
    r = 1.36 + .015 * halus(u, .8); telapak(im, cam, 'tn', (330, 960), 1.06, r, [campur(.92, .16, b) + .03 * halus(u, 1.2, i) for i in range(4)] + [campur(.75, .20, b)], u, 'n'); tempel(im, S['kunci'], dx=548 - 540, dy=930 - 800, sx=.90 * (.6 + .4 * b), rot=1.92 + .04 * (1 - b), cam=cam, alpha=eio((b - .35) / .4)); return cahaya(im, u, [(*layar(cam, 560, 900), 760 * cam[0], .92, PAGI), (*layar(cam, 560, 940), 420, .34, HANGAT)], biru=1.02, jenuh=.60, terang=1.03)
# 11. penutup: ternyata panggung kertas di meja siaran Kak Ratih
def radio(u, T, p, M):
    cam = kamera((0, 1.10, 540, 950), (T, 1.0, 540, 960))(u); isi = _pagi(_makan_isi(u + 3, dict(nenek=-9, tikus=-9), M, cam=cam), u, cam); KAM.clear(); return panggung_radio(isi, (u - .25) / 1.35, u, tutup=max(0, (u - T + 1.80) / .8), intip=max(0, (u - T + 1.02) / .4))
ADEGAN = dict(kamar=kamar, foto=foto, kolong=kolong, lorong=lorong, dobrak=dobrak, garukan=garukan, potong=potong, fotopagi=fotopagi, lorongpagi=lorongpagi, makan=makan, kunci=kunci, radio=radio)
def sampul():
    cam = jaga((1.42, 540, 1050, 540, 960), BB); im = kamar_dipan(cam); tangan_kolong(im, cam, .9, x=560, y=1230, s=.62, tk=[.05, 0, .05, .1, .1]); redam_kolong(im, cam); tempel(im, S['dipan'], cam=cam); orang(im, cam, 'n', NEN, .62, .9, kiri=(-146, 332), kanan=(30, 178), kaki='duduk', kepala=dict(lirik=(14, 20), melotot=.6, melek=True)); h = orang(im, cam, 'r', RAR, .60, .9, kiri=(-150, 214), kanan=(104, 196), kaki=.92, kepala=dict(lirik=(-10, 26), m=.35, alis=1.0)); jepit(im, cam, (h['kanan'][0] - 14, h['kanan'][1] + 16), .34, -2.5, 1)
    return cahaya(im, .9, [(*layar(cam, 905, 610), 1200, 1.42, HANGAT), (*layar(cam, 560, 1380), 460, .70, DINGIN)], biru=.86, jenuh=.72, terang=1.10, vin=.8)
SAMPUL = dict(teks=('DIA MINTA', 'DIPOTONG KUKU'), y=1236)
