"""K06 v7 (Bos 24 Des 16.25: belum seram, gerak patah): wajah Kakek yang salah, potong keras + dorongan pelan. Awal: K06 v6 — Potong Kuku Malam Hari (Bandung 1996), TOKOH BADAN UTUH (catatan Bos 24 Des 15.31-15.34). (u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
from panggung import *
RAPAT[0] = False                                                # videonya sudah jadi sebelum celah rambut Rara ditutup; sampulnya memakai yang rapat
FOTO = (.96, .92, .86)                                         # cahaya untuk hantu: warna foto lama (hitam-putih), bukan biru
BB = (0, 0, W, 2300)
NEN, RAR = (372, 752), (664, 826)
def jepit(im, cam, xy, s, rot, buka): [tempel(im, S[k], dx=xy[0] - 420, dy=xy[1] - 970, sx=s, rot=rot + r * buka, cam=cam) for k, r in (('g_bawah', .12), ('g_atas', -.12))]
def tangan_kolong(im, cam, u, x=606, y=1384, s=.44, rot=math.pi + .08, garuk=0.0, tk=None, potong=None):
    k = tk or [.10 + (.22 + .4 * garuk) * max(0, math.sin(u * (2.3 + 5 * garuk) - i * .65)) ** 3 for i in range(4)] + [.1]; tangan(im, cam, 'tk', (x + 3 * halus(u, .7), y + 4 * halus(u, .6, 3)), s, rot + .02 * halus(u, .5), .95, k, u, potong=potong)
# 1. dua orang duduk di dipan; di gelapnya kolong, wajah Kakek sudah mengintai di belakang tangannya sejak bingkai pertama
WJ = (742, 1392)                                                # letak dagu wajah di kolong (terbaring, pipi di lantai)
def _kolong_depan(im, cam, u, garuk=0.0, dekat=0.0, x=590, senyum=0.0):
    tangan_kolong(im, cam, u, x=x, y=1388 + 16 * dekat, garuk=garuk); redam_kolong(im, cam, 1262, 1404)                                                                         # lengannya hilang ke dalam gelap
    b = im.copy(); kakek_hantu(b, cam, (800 - 10 * dekat, 1408), .53 + .02 * dekat, u, -.12 + .22 * dekat, .03 + .30 * senyum, pin=(-9, 6), nyala=.95); g = campur(.80, 1.0, dekat); im[:] = cv2.addWeighted(b, g, im, 1 - g, 0)   # wajahnya: dagu di lantai, menatap penonton
def kamar(u, T, p, M):
    a, b, c, k0, k1 = (p[q] for q in ('nenek', 'rara', 'patah', 'kuku', 'boleh'))
    cam, n = bidik(u, T, (0, (1.06, 540, 1168), (1.13, 552, 1190)), (k0 + .10, (2.10, 700, 1478), (2.50, 714, 1462)), (k1 - .12, (1.92, 652, 792), (2.06, 652, 776)), (a - .10, (1.88, 392, 736), (2.02, 394, 716)), (b - .10, (1.36, 548, 906), (1.42, 556, 898)), (c - .10, (2.75, 604, 1500), (3.10, 604, 1516)), batas=BB)
    im = kamar_dipan(cam); dk = eio((u - k0) / .9) * (n in (1, 5)); _kolong_depan(im, cam, u, garuk=(.35 if n == 0 else .9) * (n in (0, 1, 5)), dekat=dk, senyum=eio((u - k0 - .5) / 1.0) * (n == 1)); tempel(im, S['dipan'], cam=cam)
    kg = eio((u - a) / .45); nen = dict(lirik=(18 * eio((u - .5) / .6) * (1 - eio((u - a - .9) / .5)), 2 + 14 * eio((u - a - .9) / .5)), m=M.m('tamu_tua'), melotot=.62 * kg); orang(im, cam, 'n', (NEN[0] + 4 * kg, NEN[1] - 6 * kg * (1 - eio((u - a - .4) / .7))), .62, u, kiri=(-118, 372), kanan=(campur(104, 30, eio((u - a) / .7)), campur(376, 184, eio((u - a) / .7))), kaki='duduk', condong=.03 * eio((u - .4) / .8) - .05 * kg, kepala=nen)
    l1, l2, l3 = eio((u - .3) / .6) * (n == 0), 1.0 * (n == 2) * eio((u - k1 + .1) / .5), 1.0 * (n == 2) * eio((u - k1 - .9) / .5); ang = eio((u - b) / .55) * (1 - eio((u - c + .2) / .5))
    h = orang(im, cam, 'r', RAR, .60, u, kiri=(campur(-104, -196, ang), campur(268, 128, ang)), kanan=(campur(70, 190, ang), campur(188, 118, ang)), kaki=.92, ayun=.045 * math.sin(u * 2.1), condong=-.03 * l1 + .02 * math.sin(u * 1.2), kepala=dict(lirik=(-22 * l1 - 6 * l2 - 18 * l3 - 20 * (n == 4), 22 * l2 * (1 - l3) + 4 * l3), m=M.m('tamu_anak'), alis=.6 + .5 * l2, rot=-.03 * l1 + .02 * l2))
    jp = max(0, math.sin((u - 1.3) * 7)) ** 6 * (1 if 1.2 < u < 2.0 else 0); jepit(im, cam, (h['kanan'][0] - 14, h['kanan'][1] + 16), .34, -2.5, 1 - jp)
    lx, ly = layar(cam, 905, 610); hx, hy = layar(cam, 740, 1400); return cahaya(im, u, [(lx, ly, 900 * cam[0] ** .8, 1.26 * lampu(u), HANGAT), (hx, hy, 340 * cam[0] ** .8, .70 + .34 * dk, FOTO)], biru=.80, jenuh=.60, terang=1.04)
# 2. dinding foto keluarga; Paman yang menurunkan foto Kakek
FT = dict(n=(214, 1200, .84), r=(548, 1226, .82), pm=(868, 1192, .84), kk=(640, 590, 1.0))
def _taruh(im, cam, n, rot=0, geser=(0, 0), bekas=False, lirik=None): x, y, s = FT[n]; tempel(im, S['bekas'] if bekas else potret(n, lirik), dx=x - 540 + geser[0], dy=y - (714 + 246 * s) + geser[1], sx=s, rot=rot, cam=cam)
def foto(u, T, p, M):
    k = p['kabur']; cam, n = bidik(u, T, (0, (1.80, 262, 540), (1.92, 262, 520)), (p['rumah'] - .1, (1.07, 540, 1120), (1.13, 540, 1130)), (p['kakek'] - .1, (1.85, 640, 640), (2.20, 640, 600)), (k - 1.95, (1.42, 668, 640), (1.55, 664, 610)), batas=(0, 0, W, 1900)); im = kosong('bg_foto', cam); tempel(im, S['kalender'], dx=262 - 540, dy=290 - 640, sx=.86, rot=.01 * halus(u, 1.0), cam=cam); ay = lambda t0: .05 * math.exp(-1.7 * max(0, u - t0)) * math.sin(7 * (u - t0)) if u > t0 else 0
    for q, w in (('n', 'nenek'), ('r', 'rara'), ('pm', 'paman')): _taruh(im, cam, q, ay(p[w]))
    e = int(round(4 * eio((u - p['paman'] - .10) / .22))) * (n == 1); _taruh(im, cam, 'kk', ay(p['kakek'] + .3) if n == 2 else 0, lirik=(4 * e, 6 * e) if e else None)
    if n == 3:                                                 # Paman mencungkil mata Kakek di foto dengan kunci pintu hijau
        e1, e2 = eio((u - k + .86) / .14), eio((u - k + .34) / .14); mata_di_foto(im, cam, FT['kk'], e1, e2); v = eio((u - k + 1.75) / .75); pl = eio((u - k - .15) / .6)
        gx = lambda t0: 15 * math.sin((u - t0) * 26) * math.exp(-((u - t0 - .10) / .16) ** 2); tx = campur(campur(campur(860, 690, v), 604, eio((u - k + .62) / .24)), 740, pl) + gx(k - .90) + gx(k - .38); ty = campur(campur(campur(960, 560, v), 556, eio((u - k + .62) / .24)), 860, pl) + .8 * gx(k - .90) + .8 * gx(k - .38); X, Y = 1010, 730
        h = orang(im, cam, 'pm', (X, Y), 1.0, u, kiri=(tx - X + 26, ty - Y + 58), kanan=(134, 446), depan=(), tanpa=('kiri',), kaki=None, condong=-.02, kepala=dict(lirik=(-24 + 30 * eio((u - k - .30) / .4), -6 + 8 * eio((u - k - .3) / .4)), sipit=.55, alis=-.6, tutup=0))
        tempel(im, S['kunci'], dx=tx - 540 + 4, dy=ty + 4 - 1032, sx=.58, rot=2.42 + .5 * pl, p=(540, 1032), cam=cam); orang_lengan(im, cam, 'pm', (X, Y), 1.0, u, 'kiri', (tx - X + 76, ty - Y + 66))
    return cahaya(im, u, [(*layar(cam, 560, 760), 900 * cam[0] ** .5, .98 * lampu(u), HANGAT)], biru=.90, jenuh=.54)
# 3. Nenek menunduk (dari dalam kolong) -> tangan merayap -> kukunya -> WAJAHNYA keluar dari gelap
def kolong(u, T, p, M):
    n0, td, ct, rr = p['nenek'], p['tangan'], p['cat'], p['rara']; bt = (0, 0, W, H)
    if u < td - 1.35: cam, _ = bidik(u, td - 1.35, (0, (1.02, 540, 965), (1.12, 536, 985))); return _dari_dalam(cam, u, p, M)
    if u < ct - 1.55:                                           # sudut pandang Nenek: tangan merayap keluar, dua titik cahaya di gelap
        v = u - td + 1.35; L_ = ct - 1.55 - td + 1.35; cam, _ = bidik(v, L_, (0, (1.62, 560, 1440), (1.86, 566, 1450)), batas=BB); im = kamar_dipan(cam); y = 1500 - 120 * (1 - eio(v / (L_ * 1.05))); im[:] = im
        k = [.10 + .55 * max(0, math.sin(v * 4.4 - i * .8)) for i in range(4)] + [.2]; tangan(im, cam, 'tk', (476 + 5 * halus(u, .7), y - 60), .56, math.pi + .10, .95, k, u, potong=1700); redam_kolong(im, cam, 1262, 1404)
        b = im.copy(); kakek_hantu(b, cam, (674, 1388), .44, u, .10, .04, pin=(-8, 6), nyala=0); w = campur(.10, .34, eio(v / L_)); im[:] = cv2.addWeighted(b, w, im, 1 - w, 0)
        for cx in (640, 708): tempel(im, S['titik'], dx=cx - 540 + .8 * halus(u, 2.3, cx), dy=1284 + (7 if cx > 700 else 0) - 770, sx=.60, cam=cam, alpha=.95 * eio((v - .5) / .8))
        tempel(im, S['dipan'], cam=cam); return cahaya(im, u, [(*layar(cam, 600, 1560), 520 * cam[0] ** .7, .92 * lampu(u), HANGAT), (*layar(cam, 580, 1470), 300 * cam[0], .40, FOTO)], biru=.72, jenuh=.56, terang=1.02)
    if u < rr - .12: v = u - ct + 1.55; cam, _ = bidik(v, rr - .12 - ct + 1.55, (0, (2.05, 432, 1215), (2.55, 430, 1175))); return _dari_dalam(cam, u, p, M)
    return wajah(u - rr + .12, T - rr + .12, dict(garuk=p['garuk'] - rr + .12), M)
def _dari_dalam(cam, u, p, M):
    n0, td, ct = p['nenek'], p['tangan'], p['cat']; im = kosong('bg_kolong', cam); v = keluar((u - n0 - .1) / 1.1); s = eio((u - td) / .6)
    tempel(im, S['tk_n'], dx=884 - NX, dy=330 - (NY + 430), sx=.98, rot=-.02 * math.sin(u * 1.4), cam=cam); nenek(im, cam, (560, campur(200, 556, v)), .78, u, lirik=(8 * halus(u, 1.0) * (1 - s) + 8 * s, -14 * s - 2), rot=math.pi - .05 * halus(u, .7), badan=False, melotot=.35 + .6 * s); tempel(im, S['kolong_atas'], cam=cam)
    k = [.08 + .12 * max(0, math.sin(u * 1.9 - i * .7)) ** 2 for i in range(5)]; tangan(im, cam, 'tk', (430 + 6 * halus(u, .6), 1690 - 40 * eio(u / 2.5)), 1.06, -.03 + .03 * halus(u, .7), 1.0, k, u)
    return cahaya(im, u, [(*layar(cam, 560, 700), 640 * cam[0], 1.26 * lampu(u), HANGAT), (*layar(cam, 435, 1240), 380 * cam[0] ** .6, .30, FOTO)], biru=.56, jenuh=.60, terang=1.03)
def wajah(u, T, p, M):
    """dari gelap kolong, wajah yang tadi ada di foto merayap mendekat sampai memenuhi layar"""
    Tj = T - .42; lj = eio((u - Tj) / .15); e = min(1, u / Tj); q = e * e * (3 - 2 * e) * .55 + e * .45; cam = (1, 540, 960, 540, 960); im = np.zeros((H, W, 3), np.uint8); im[:] = (18, 15, 14); lt = 1500 + 90 * q; tempel(im, S['lantai'], dy=lt - LT, sx=1.0 + .5 * q, cam=cam); im[int(min(H - 1, lt)):] = (im[int(min(H - 1, lt)):] * .55).astype(np.uint8)
    s = campur(.92, 2.02, q) * (1 + .80 * lj + .30 * max(0, u - Tj)); y = campur(1240, 1335, q) + 400 * lj; g = p['garuk']; bk = .04 + .40 * eio((u - g - .35) / 1.6); rot = campur(-.52, -.10, eio(u / (T * .85))) + .025 * halus(u, 1.1)
    for sg, x0 in ((-1, 170), (1, 910)):                        # kedua tangannya menapak lantai, bergantian maju
        m = max(0, math.sin(u * 2.3 + (0 if sg < 0 else math.pi))); tangan(im, cam, 'tk', (x0 + sg * 30 * q, 1560 + 90 * q - 34 * m), .80 + .35 * q, math.pi + sg * .16, .95, [.15 + .25 * m] * 5, u, cermin=-sg)
    r = np.clip((np.arange(H) - 1400 - 60 * q) / 190, 0, 1).astype(np.float32)[:, None, None]; im[:] = (im * r + np.float32([18, 15, 14]) * (1 - r)).astype(np.uint8); kakek_hantu(im, cam, (540 + 8 * halus(u, .6), y), s, u, rot * (1 - lj) + .05 * lj, bk, pin=(0, 3 + 3 * q))
    return cahaya(im, u, [(campur(470, 540, lj), campur(y - 430 * s, 800, lj), campur(760, 1000, lj), campur(.98, 1.10, eio(u / 1.2)), FOTO), (760, 1750, 620, .30 * lampu(u, 3), HANGAT)], biru=.62, jenuh=.55, terang=1.04, vin=1.15)
# 4. lorong: satu-satunya pintu hijau; Paman memegang kuncinya
def _pintu_lorong(im, cam, gt, gembok=True, t=0):
    tempel(im, S['kusen'], cam=cam); j = 2.6 * math.sin(t * 19) * gt; tempel(im, S['pintu_hijau'], dx=j, rot=.0022 * math.sin(t * 17) * gt, cam=cam)
    tempel(im, S['engsel'], dx=655 - 540 + j * .5, dy=850 - 880, sx=.36, cam=cam)
    if gembok: tempel(im, S['gembok'], dx=655 - 540 + j, dy=850 - 880, sx=.33, rot=.10 * math.sin(t * 15) * gt + .02 * halus(t, 1.3), cam=cam)
def _daun_lorong(im, cam, gt, t, naik=0): j = 2.6 * math.sin(t * 19) * gt; tempel(im, S['pintu_hijau'], dx=j, dy=-naik, rot=.0022 * math.sin(t * 17) * gt, cam=cam); tempel(im, S['engsel'], dx=655 - 540 + j * .5, dy=850 - 880, sx=.36, cam=cam); tempel(im, S['gembok'], dx=655 - 540 + j, dy=850 - 880, sx=.33, rot=.10 * math.sin(t * 15) * gt + .02 * halus(t, 1.3), cam=cam)   # gembok selalu ada selama pintu terkunci (temuan Dimas 24 Des)
def _celah(im, cam, u, y=1196):                                # celah gelap di bawah pintu
    a, b = layar(cam, 404, y - 20), layar(cam, 676, y + 6); im[max(0, int(a[1])):max(0, min(H, int(b[1]))), max(0, int(a[0])):min(W, int(b[0]))] = (7, 6, 6)
def bawah_pintu(u, L_, M, garuk, cahaya_, n='jt', biru=.72):
    """dekat ke celah bawah pintu hijau: jari menggaruk dari baliknya"""
    cam, _ = bidik(u, L_, (0, (2.35, 540, 1168), (2.75, 540, 1176)), batas=(0, 0, W, 2100)); im = kosong('bg_lorong', cam); gt = eio((u - garuk) / .3); tempel(im, S['kusen'], cam=cam); _celah(im, cam, u); jari_bawah_pintu(im, cam, 540, 1200, u, garuk=gt, u=(u - garuk + .45) / 1.0, s=.62, n=n); _daun_lorong(im, cam, .55 * gt, u, naik=9)
    debu(im, cam, u, 9, 3, (410, 1120, 270, 160), 60, .6 * gt); return cahaya_(im, u, cam, gt)
def lubang(u, L_, cahaya_, siapa, datang):
    """dekat ke lubang kayu pintu hijau: dari baliknya sebuah mata kosong bergeser datang"""
    cam, _ = bidik(u, L_, (0, (2.45, 452, 748), (3.55, 457, 727)), batas=(0, 0, W, 1950)); im = np.zeros((H, W, 3), np.uint8); lubang_intip(im, cam, u, datang, siapa, t=u); return cahaya_(im, u, cam)
def lorong(u, T, p, M):
    g, q = p['garuk'], p['paman']; t1, t2 = g - 1.55, q - .16; t0 = p['kamar'] - .10
    if t0 <= u < t1: return lubang(u - t0, t1 - t0, lambda im, v, cam: cahaya(im, v, [(*layar(cam, 457, 735), 330 * cam[0] ** .7, .98 * lampu(v, 2), HANGAT), (*layar(cam, 457, 723), 64 * cam[0], .72 * eio((v - .45) / .5), FOTO)], biru=.56, jenuh=.54), 'kakek', .50)
    if t1 <= u < t2: return bawah_pintu(u - t1, t2 - t1, M, g - t1 - .3, lambda im, v, cam, gt: cahaya(im, v, [(*layar(cam, 560, 1120), 330 * cam[0], 1.05 * lampu(v, 2) * (1 - .3 * gt), HANGAT)], biru=.70, jenuh=.56))
    if u < t0: cam, _ = bidik(u, t0, (0, (1.05, 540, 962), (1.16, 536, 950)))
    else: cam, _ = bidik(u - t2, T - t2, (0, (1.26, 566, 962), (1.36, 590, 942)))
    im = kosong('bg_lorong', cam); _pintu_lorong(im, cam, 0, t=u); tempel(im, S['bohlam'], rot=.05 * halus(u, 1.2), cam=cam); tk = 1.0 * (u >= t2); orang(im, cam, 'n', (236, 860), .70, u, kiri=(-128, 434), kanan=(campur(126, 34, tk), campur(434, 184, tk)), kepala=dict(lirik=(20 - 3 * tk, -2), melotot=.25 * tk), condong=-.03 * tk)
    if tk:
        v = u - t2; h = orang(im, cam, 'pm', (838, 812), .72, u, kiri=(-168, 236 + 5 * math.sin(v * 2.0)), kanan=(134, 446), depan=('kiri',), kepala=dict(lirik=(-20 + 36 * eio((v - 1.0) / .5), 2), m=M.m('tamu_pria'), sipit=.8, alis=.5, rot=-.02 + .03 * eio((v - .9) / .6)), condong=-.03); tempel(im, S['kunci'], dx=h['kiri'][0] - 540 - 4, dy=h['kiri'][1] + 62 - 800, sx=.27, rot=.22 * math.sin(v * 3.6), cam=cam)
    return cahaya(im, u, [(*layar(cam, 540, 330), 660 * cam[0], 1.24 * lampu(u, 2), HANGAT), (*layar(cam, 540, 1050), 620, .42, HANGAT)], biru=.72, jenuh=.58)
# 5. dari dalam kamar belakang: pintu didobrak, daunnya terayun ke dalam, lorong yang sama terlihat di belakang Nenek
def dobrak(u, T, p, M):
    b = p['dobrak']; e = u - b; g = max(0, 1 - abs(e + .45) / .12) * .6 + (math.exp(-7 * e) if e > 0 else 0); z, _ = bidik(u, T, (0, (1.04, 540, 945), (1.12, 546, 930))); cam = getar(getar(z, e + .47, 5), e, 9); im = lorong_dari_dalam(cam); v = eio(e / .40); w = eio((e - .55) / .6)
    th = .035 * max(0, 1 - abs(e + .45) / .12) if e < 0 else 1.98 * (1 - (1 - min(1, e / .46)) ** 2)
    orang(im, cam, 'n', (552, 812 - 26 * math.exp(-5 * max(0, e))), .82, u, kiri=(campur(-132, -124, w), campur(212, 432, w)), kanan=(campur(132, 124, w), campur(212, 432, w)), siku=(0, 0) if w < .02 else (None, None), tkiri='buka', tkanan='buka', putar=(math.pi * .97 * (1 - w), -math.pi * .97 * (1 - w)), condong=.03 * (1 - w), kepala=dict(lirik=(-14 * math.sin(max(0, e - .6) * 2.6), 6), melotot=.55, melek=True))
    tempel(im, S['dinding_gelap'], cam=cam); daun_buka(im, cam, th); debu(im, cam, u, 22, 5, (230, 300, 640, 1300), 55, .75 * v); x, y = layar(cam, 552, 860)
    return cahaya(im, u, [(x, y, campur(760, 700, v) * cam[0], campur(.62, 1.30, v) * lampu(u), campur_w((.92, .90, .82), HANGAT, v))], biru=campur(.80, .50, v), jenuh=.56)
# 6. sisi dalam pintu penuh garukan -> sandal di lantai -> Nenek berlutut; di belakangnya, tanpa ia tahu, wajah itu muncul
def garukan(u, T, p, M):
    ln, sd, kb = p['lantai'], p['sandal'], p['kabur']; t1, t2 = ln - .30, kb - .55; cam, n = bidik(u, T, (0, (1.42, 520, 700), (1.62, 545, 760)), (t1, (1.95, 420, 2060), (2.20, 428, 2068)), (t2, (1.24, 560, 1720), (1.40, 566, 1690)), batas=(0, 0, W, 3300)); im = kosong('bg_dalam', cam); tempel(im, S['lantai_dalam'], dy=1640, cam=cam)
    sp = S['sandal']; q = 541 - sp['x']; ki, ka = dict(im=sp['im'][:, :q], x=sp['x'], y=sp['y'], p=(410, 930)), dict(im=sp['im'][:, q:], x=sp['x'] + q, y=sp['y'], p=(672, 930)); tempel(im, ki, dx=318 - 410, dy=2110 - 930, sx=.50, rot=-.10, cam=cam)
    if n < 2: tempel(im, ka, dx=452 - 672, dy=2106 - 930, sx=.50, rot=.02 + .05 * math.sin(u * 2) * eio((u - sd) / .3) * 0, cam=cam)
    if n == 1: v = eio((u - sd + .75) / .9); orang_lengan(im, cam, 'n', (760, 1560 + 20 * (1 - v)), .92, u, 'kiri', (campur(-150, -292, v), campur(300, 545, v)))
    if n == 2:
        gh = eio((u - t2 - .75) / 1.5); 
        if gh > .01: tubuh_hantu(im, cam, (318, 1402 - 14 * gh), .72, u, kepala=dict(rot=.16 * gh, buka=.02 + .16 * eio((u - t2 - 1.7) / 1.2), pin=(6, 8)), alpha=.92 * gh, kiri=(-120, 430), kanan=(128, 430), condong=.03)
        h = orang(im, cam, 'n', (650, 1608), .84, u, kiri=(-46, 252), kanan=(52, 282), kaki='lutut', condong=-.03, depan=('kanan', 'kiri'), kepala=dict(lirik=(0, 12), rot=.05, tutup=.25 * eio((u - kb) / .6), air=u - kb + .3 if u > kb - .3 else None)); tempel(im, ka, dx=h['kiri'][0] + 26 - 672, dy=h['kiri'][1] - 6 - 930, sx=.50, rot=.34, cam=cam); [tempel(im, S['tt_n_bulat'], dx=h[s_][0] - NX, dy=h[s_][1] - NY, rot=h[s_][2], sx=.84 * (-1 if s_ == 'kanan' else 1), sy=.84, cam=cam) for s_ in ('kanan', 'kiri')]
    debu(im, cam, u, 12, 8, (150, cam[2] - 700, 760, 1400), 20, .5); lx, ly = layar(cam, cam[1] + (50 * halus(u, 1.1) if n == 0 else 60 if n == 2 else 0), cam[2] + (30 * halus(u, 1.3, 2) if n == 0 else -20)); S_ = [(lx, ly, 560 * cam[0] ** .5, 1.36 * lampu(u, 5), HANGAT)]
    if n == 2: S_.append((*layar(cam, 318, 1230), 300 * cam[0], .75 * eio((u - t2 - .75) / 1.5), FOTO))
    return cahaya(im, u, S_, biru=.42, jenuh=.56, terang=1.02)
# 7. malam itu Nenek memotong kuku Kakek: tangan yang sama dengan yang keluar dari kolong
def potong(u, T, p, M):
    j = p['potong']; ak = j + 1.45; cam, n = bidik(u, T, (0, (1.50, 540, 868), (1.64, 542, 862)), (j - .15, (1.98, 545, 806), (2.14, 545, 812)), (ak, (2.10, 706, 660), (2.42, 712, 640)), batas=BB); im = kamar_dipan(cam); tempel(im, S['dipan'], cam=cam); al = eio((u + .2) / 1.0); jp = max([math.exp(-((u - q) / .07) ** 2) for q in (j, j + .95)]); gm = 2.5 * halus(u, 1.1)
    k = tubuh_hantu(im, cam, (722, 742), .62, u, kepala=dict(rot=campur(-.12, .10, eio((u - ak) / 1.2)), buka=.03 + .10 * eio((u - ak - .3) / .9), pin=(-7 * (n < 2), 8 - 6 * (n == 2))), alpha=al, kiri=(-172, 284 + gm), kanan=(140, 380), tkiri=None, kaki='duduk', condong=-.03)
    orang(im, cam, 'n', NEN, .62, u, kiri=(92, 318), kanan=(100, 286), depan=('kiri', 'kanan'), kaki='duduk', condong=.05, kepala=dict(lirik=(14, 18), m=M.m('tamu_tua'), rot=.05 + .015 * halus(u, .7), tutup=.15, air=u + .4))
    rt = -1.75 + .02 * halus(u, .9); wx, wy = k['kiri'][:2]; tangan(im, cam, 'tk', (wx, wy), .225, rt, .8, [.12, .06, .10, .16, .1], u, alpha=al, potong=1238); ux, uy = wx + 104 * math.sin(rt), wy - 104 * math.cos(rt); jepit(im, cam, (ux - 78, uy - 12), .30, .10, 1 - jp)
    for q in (j, j + .95):
        e = u - q
        if 0 < e < .9: tempel(im, S['kuku'], dx=ux + 40 * e - 545, dy=uy + 900 * e * e - 60 * e - 968, rot=7 * e, sx=.24, cam=cam)
    return cahaya(im, u, [(*layar(cam, 330, 640), 520 * cam[0], .92 * lampu(u), HANGAT), (*layar(cam, 760, 690), 430 * cam[0], .80 * al, FOTO)], biru=.62, jenuh=.56, terang=1.05)
# 8. pagi: mata Kakek di fotonya kembali, giliran mata Paman yang tercungkil; di balik pintu yang terkunci lagi ada jari yang menggaruk
def fotopagi(u, T, p, M):
    h = p['hilang']; cam, n = bidik(u, T, (0, (1.70, 640, 640), (1.84, 640, 622)), (h - .62, (1.95, 868, 1210), (2.30, 868, 1192)), batas=(0, 0, W, 1900)); im = kosong('bg_foto', cam); tempel(im, S['kalender'], dx=262 - 540, dy=290 - 640, sx=.86, cam=cam); [_taruh(im, cam, q, lirik=(16, 24) if q == 'kk' else None) for q in ('n', 'r', 'kk', 'pm')]; x, y, s = FT['pm']; mata_di_foto(im, cam, (x, y), 1, 1, s)
    debu(im, cam, u, 12, 2, (100, 300, 900, 1300), 14, .55); return cahaya(im, u, [(*layar(cam, 420, 520), 1100, 1.05, PAGI)] if n == 0 else [(*layar(cam, 800, 1130), 620 * cam[0], 1.12, PAGI)], biru=1.40, jenuh=.52)
def lorongpagi(u, T, p, M):
    g, k = p['garuk'], p['kunci']; t1 = g - .86; t0 = p['dalam'] - .10
    if t0 <= u < t1: return lubang(u - t0, t1 - t0, lambda im, v, cam: cahaya(im, v, [(*layar(cam, 457, 735), 420 * cam[0] ** .7, .92, PAGI), (*layar(cam, 457, 723), 64 * cam[0], .40 * eio((v - .3) / .5), FOTO)], biru=1.0, jenuh=.54), 'pm', .38)
    if u >= t1: return bawah_pintu(u - t1, T - t1, M, g - t1 - .75, lambda im, v, cam, gt: cahaya(im, v, [(*layar(cam, 480, 1130), 420 * cam[0], .98 * (1 - .15 * gt), PAGI)], biru=1.18, jenuh=.54), n='jp')
    cam, _ = bidik(u, t0, (0, (1.75, 580, 836), (2.05, 606, 852))); im = kosong('bg_lorong', cam); _pintu_lorong(im, cam, 0, t=u); return cahaya(im, u, [(*layar(cam, 420, 760), 900 * cam[0] ** .5, .98, PAGI)], biru=1.20, jenuh=.56)
# 9. sarapan: "Paling... tikus."
def _makan_isi(u, p, M, cam=C0, hantu=0.0, mulut=0.0):
    q, w = p.get('nenek', 0), p.get('tikus', 1); im = kosong('bg_makan', cam); gt = .5 * (1 + math.sin(u * 3.1)); tempel(im, S['pintu_hijau'], dx=452 - 408 + 1.6 * math.sin(u * 19) * gt, dy=-120, sx=.70, cam=cam, p=(408, 850)); tempel(im, S['engsel'], dx=626 - 540, dy=738 - 880, sx=.25, cam=cam); tempel(im, S['gembok'], dx=626 - 540, dy=738 - 880, sx=.23, cam=cam)
    if hantu > .01: tubuh_hantu(im, cam, (campur(330, 552, hantu), campur(1010, 946, hantu)), .80, u, kepala=dict(rot=-.16 * hantu, buka=.02 + .20 * mulut, pin=(-9, 7)), alpha=min(1, 1.6 * hantu), kiri=(-120, 430), kanan=(128, 430), kaki=None, tanpa=('kiri',))
    mn = eio((u - .1) / .6) * (1 - eio((u - q + .75) / .5)); mt = eio((u - w - .55) / .35); h = orang(im, cam, 'n', (296, 1010), .86, u, kiri=(-122, 424), kanan=(campur(100, 34, mn), campur(250, 26, mn)), kaki=None, kepala=dict(lirik=(8 * mt, 3 - 2 * mt + 8 * mn), m=M.m('tamu_tua') if u >= q - .1 else 0, rot=.05 * mn - .015, tutup=.45 * mn, melek=u > w - .3, senyum=u > w, melotot=.10 * mt))
    if hantu > .01: tangan(im, cam, 'tk', (campur(470, 432, eio((hantu - .4) / .6)), 1036), .235, math.pi + .62 + .02 * halus(u, 1.1), .95, [.22, .18, .2, .26, .2], u, alpha=eio((hantu - .35) / .3), potong=1240)
    hx, hy, _ = h['kanan']; tempel(im, S['cangkir'], dx=hx - 46 - 546, dy=hy + 4 - 1070, sx=.46, rot=-.24 * mn, cam=cam)
    orang(im, cam, 'r', (800, 1130), .82, u + 2.35, kiri=(-98, 320), kanan=(98, 320), kaki=None, kepala=dict(lirik=(-28 + 10 * eio((u - q) / .3), -4), m=M.m('tamu_anak'), alis=.9, rot=-.04)); tempel(im, S['meja'], cam=cam); return im
def _pagi(im, u, cam): return cahaya(im, u, [(*layar(cam, 160, 430), 1150 * cam[0] ** .5, .70, PAGI), (*layar(cam, 430, 1000), 640, .32, HANGAT)], biru=1.32, jenuh=.60)
def makan(u, T, p, M):
    q, w = p['nenek'], p['tikus']; cam, n = bidik(u, T, (0, (1.05, 560, 962), (1.12, 560, 950)), (q - .22, (1.55, 408, 862), (1.86, 428, 820))); hn = eio((u - w + 1.05) / 1.35) * (n == 1); return _pagi(_makan_isi(u, p, M, cam=cam, hantu=hn, mulut=eio((u - w - .35) / .8)), u, cam)
# 10. kuncinya: Nenek masih duduk di kiri meja, telapaknya terbuka di atas kain meja yang sama; di belakangnya pintu hijau yang terkunci
def kunci(u, T, p, M):
    b = eio((u - .30) / .8); cam, _ = bidik(u, T, (0, (1.04, 540, 960), (1.14, 560, 950))); lt = (cam[0] * 1.25, 544, 880, *layar(cam, 556, 960)); im = kosong('bg_makan', lt); gt = .5 * (1 + math.sin(u * 3.1)); tempel(im, S['pintu_hijau'], dx=452 - 408 + 1.6 * math.sin(u * 19) * gt, dy=-120, sx=.70, cam=lt, p=(408, 850)); tempel(im, S['engsel'], dx=626 - 540, dy=738 - 880, sx=.25, cam=lt); tempel(im, S['gembok'], dx=626 - 540, dy=738 - 880, sx=.23, cam=lt)
    orang(im, cam, 'n', (60, 250), 1.70, u, kanan=(112, 432), kaki=None, tanpa=('kiri',), kepala=dict(lirik=(20, 16), senyum=True, melek=True)); tempel(im, S['meja_atas'], dy=130, cam=cam)
    r = 1.70 + .015 * halus(u, .8); wx, wy = 318, 968; dx, dy = math.sin(r), -math.cos(r); telapak(im, cam, 'tn', (wx, wy), 1.04, r, [campur(.92, .16, b) + .03 * halus(u, 1.2, i) for i in range(4)] + [campur(.75, .20, b)], u, 'n')
    tempel(im, S['kunci'], dx=wx + 232 * dx - 540, dy=wy + 232 * dy - 916, sx=.86 * (.6 + .4 * b), rot=r + .52 + .04 * (1 - b), cam=cam, alpha=eio((b - .35) / .4), p=(540, 916)); return cahaya(im, u, [(*layar(cam, 200, 560), 1000 * cam[0], .80, PAGI), (*layar(cam, 560, 960), 460, .40, HANGAT)], biru=1.18, jenuh=.60, terang=1.03)
# 11. penutup: ternyata panggung kertas di meja siaran Kak Ratih
def radio(u, T, p, M):
    cam = C0; isi = _pagi(_makan_isi(u + 3, dict(nenek=-9, tikus=-9), M, cam=cam), u, cam); KAM.clear(); return panggung_radio(isi, (u - .25) / 1.35, u, tutup=max(0, (u - T + 2.10) / .8), intip=max(0, (u - T + 1.35) / .5), wajah=lambda d, c, x, y, e: kakek_hantu(d, c, (x + 66, y + 96), .74, u, -.05, .06, pin=(-4, 2)))
ADEGAN = dict(kamar=kamar, foto=foto, kolong=kolong, lorong=lorong, dobrak=dobrak, garukan=garukan, potong=potong, fotopagi=fotopagi, lorongpagi=lorongpagi, makan=makan, kunci=kunci, radio=radio)
def sampul():                                                   # 25 Des (Bos 01.05): wajah & tulisan di dalam petak 3:4 Instagram (y 240-1680)
    cam = jaga((1.17, 545, 1010, 540, 960), BB); im = kamar_dipan(cam); tangan_kolong(im, cam, .9, x=462, y=1366, s=.46, tk=[.05, 0, .05, .1, .1], potong=1590); redam_kolong(im, cam, 1240, 1396); kakek_hantu(im, cam, (752, 1474), .64, .9, .10, .26, pin=(-7, 1)); tempel(im, S['dipan'], cam=cam); orang(im, cam, 'n', NEN, .62, .9, kiri=(-118, 372), kanan=(34, 184), kaki='duduk', kepala=dict(lirik=(10, 22), melotot=.6, melek=True)); h = orang(im, cam, 'r', RAR, .60, .9, kiri=(-104, 268), kanan=(70, 188), kaki=.92, kepala=dict(lirik=(10, 30), m=.45, alis=1.1, rapat=True)); jepit(im, cam, (h['kanan'][0] - 14, h['kanan'][1] + 16), .34, -2.5, 1)
    return cahaya(im, .9, [(*layar(cam, 905, 610), 1150, 1.36, HANGAT), (*layar(cam, 700, 1330), 520, .66, FOTO)], biru=.86, jenuh=.70, terang=1.10, vin=.8)
SAMPUL = dict(teks=('DIA MINTA', 'DIPOTONG KUKU'), y=938, lebar=920)
