"""K07 v8 — Cermin Ditutup Kain (Medan 1997), tokoh badan utuh di SATU ruang; Kakek yang lagi dandan: hitam-putih, terpejam, mata & senyumnya digambar lipstik.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi. Semua letak di koordinat dunia yang sama (cam)."""
from rias import *
RAPAT[0] = False                                                # videonya sudah jadi sebelum celah rambut Rara ditutup; sampulnya memakai yang rapat
BR = (0, 0, W, H)
RC = lambda cam: di(cam, (540, 1532), (600, 1640), .74)         # koordinat cermin -> dunia
dr = lambda x, y: (600 + (x - 540) * .74, 1640 + (y - 1532) * .74)
NEN, RAR, TON, KKK = (196, 1036, .78), (872, 1240, .72), (318, 1005, .80), (300, 1028, .78)
MLM = dict(biru=.62, jenuh=.62, terang=1.05)
def dinding(cam, u, kal=True, foto=True, tutup=False, api=1.0, tiup=0.0):
    im = kosong('bg_ruang', cam)
    if kal: tempel(im, kalender('MEDAN', '1997'), dx=900 - 540, dy=420 - 640, sx=.56, rot=.008 * halus(u, 1), cam=cam)
    if foto:
        k = dict(dx=168 - 540, dy=360 - 714, sx=.56, cam=cam); tempel(im, potret('kk', None, tutup), **k); tempel(im, S['pita'], **k); q = dict(dx=330 - 540, dy=632 - 1184, cam=cam, sx=.42, p=(540, 1184)); tempel(im, S['papan_kecil'], dx=330 - 540, dy=640 - 960, cam=cam); tempel(im, S['lilin'], **q); f = api * (1 + .08 * halus(u, 4.1)); tempel(im, S['api'], dx=330 - 540, dy=632 - .42 * 304 - 880, sx=.42 * (.9 + .1 * f), sy=.42 * f, rot=.08 * halus(u, 3.1) + tiup, p=(540, 880), cam=cam)
    return im
@sprite('papan_kecil')
def _papan_kecil(): K = Sprite(); K.lapis(kotak(470, 952, 140, 16, 3), kertas('#4b3525', .08, .14), by=8, bl=9); K.lapis(poli((500, 968), (516, 968), (508, 1000)), kertas('#3f2c1f', .07, .1), by=4, bl=5); K.lapis(poli((564, 968), (580, 968), (572, 1000)), kertas('#3f2c1f', .07, .1), by=4, bl=5); return dict(papan_kecil=K.jadi((540, 960)))
WG = (508, 1152, .735)                                          # dagu Kakek di celah kain (dunia)
def cermin_dunia(im, cam, u, isi=None, geser=298, lebar=.60, tonjol=0.0, tx=520, ty=760, ts=1.0):
    """cermin di tempat tetapnya; isi(im) menggambar memakai koordinat dunia (cam)"""
    cermin(im, RC(cam), u, isi=isi, kain=geser, sx=lebar, tonjol=tonjol, tx=tx, ty=ty, ts=ts)
def di_celah(cam, u, rot=0.0, lukis=(1, 1), xy=WG, melek=0.0, pin=(0, 0), tgn=None, rouge=1.0, gelap=.30, alpha=1.0, buka=0.0):
    """Kakek di balik kaca, tampak lewat celah kain"""
    def f(im):
        im[:] = (im * (1 - gelap)).astype(np.uint8); orang(im, cam, 'gk', (xy[0], xy[1] - 6), xy[2], u, kepala='kosong', kaki=None, tanpa=('kiri', 'kanan'), alpha=alpha); kakek_rias(im, cam, xy[:2], xy[2], u, rot, buka, melek, pin, alpha, lukis, rouge)
        if tgn is not None: r = rot + .014 * halus(u, .9); tangan_lipstik(im, cam, titik_bibir(cam, xy, xy[2], r, *tgn), xy[2], u, alpha=alpha)
    return f
def lampu_malam(im, cam, u, k=1.0, celah=.8, extra=()): return cahaya(im, u, [(*layar(cam, 640, 760), 820 * cam[0] ** .7, 1.10 * k * lampu(u), HANGAT), (*layar(cam, 505, 985), 190 * cam[0], celah, FOTO), *extra], **MLM)
# 1. "jangan dibuka, Kakek lagi dandan": di celah kain, wajah hitam-putih sedang menggambar senyumnya sendiri sejak bingkai pertama
def cermin_awal(u, T, p, M):
    j, d = p['jangan'], p['dandan']; cam, n = bidik(u, T, (0, (1.34, 552, 1074), (1.42, 556, 1062)), (d - .14, (3.00, 500, 1062), (3.45, 500, 1056)), batas=BR); im = dinding(cam, u); g = campur(.18, .62, eio(u / (d - .2))) if n == 0 else campur(.62, 1.0, eio((u - d + .05) / 1.0)); gt = .05 * math.sin(u * 5.2)
    cermin_dunia(im, cam, u, di_celah(cam, u, rot=-.06 + .03 * math.sin(u * 1.1), lukis=(max(0, g + gt * .3), .9), tgn=(-1, max(0, g + gt * .3)), rouge=.9))
    v = eio((u - .15) / .7) * (1 - eio((u - j + .05) / .35)); kx, ky = campur(120, 268, v), campur(330, 150, v); kg = eio((u - j) / .3); orang(im, cam, 'n', NEN[:2], NEN[2], u, kiri=(-122, 424), kanan=(kx, ky), siku=(None, campur(-.33, 1, eio(v / .6))), condong=.04 * v - .03 * kg, kepala=dict(lirik=(20, 4 - 4 * kg), melotot=.55 * kg, rot=.02))
    h = orang(im, cam, 'r', RAR[:2], RAR[2], u + .6, kiri=(-20, 24), kanan=(96, 322), tkiri=None, depan=('kiri', 'kanan'), condong=-.04, kepala=dict(lirik=(-26, -4), m=M.m('tamu_anak'), alis=.9, rot=-.04)); wx, wy = h['kiri'][:2]; tangan(im, cam, 'tr', (wx, wy + 6), .20, .30, .35, [.02, .96, .98, .98, .92], u, potong=1240)
    return lampu_malam(im, cam, u, celah=.34 if n == 0 else .40)
# 2. baru dimakamkan tadi sore: di fotonya pun matanya terpejam
def fotoduka(u, T, p, M):
    s = p['sore']; cam, n = bidik(u, T, (0, (2.35, 262, 520), (2.60, 250, 512)), (s - .10, (3.5, 176, 486), (3.9, 172, 480)), batas=BR); e = eio((u - s) / .22) * (1 - eio((u - s - .7) / .5)); im = dinding(cam, u, tutup=u > s + .42, api=1 - .45 * e, tiup=.65 * e); return cahaya(im, u, [(*layar(cam, 330, 560), 330 * cam[0], 1.30 * (1 - .40 * e) * lampu(u, 6), HANGAT), (*layar(cam, 170, 470), 200 * cam[0], .40, FOTO)], biru=.66, jenuh=.56, terang=1.05)
# 3. Nenek bertanya; di belakangnya, Kakek berhenti menggambar dan menoleh
def nenek_tanya(u, T, p, M):
    m = p['mana']; cam, _ = bidik(u, T, (0, (1.86, 352, 940), (2.10, 368, 924)), batas=BR); im = dinding(cam, u); v = eio((u - m + .15) / .7); cermin_dunia(im, cam, u, di_celah(cam, u, rot=-.06 - .16 * v, xy=(WG[0] - 26 * v, WG[1], WG[2]), lukis=(1, .9), tgn=(-1, 1.0) if v < .3 else None))
    gm = .010 * math.sin(u * 8.6); orang(im, cam, 'n', NEN[:2], NEN[2], u, kiri=(-122, 424), kanan=(48 + 2 * math.sin(u * 9), 176), condong=-.02, kepala=dict(lirik=(18, 8 - 14 * eio((u - m + .1) / .4)), m=M.m('tamu_tua'), rot=.03 + gm, melotot=.40)); return lampu_malam(im, cam, u, celah=.40)
# 4. Rara -> tangan yang mencari jam -> ketahuan
def nyari(u, T, p, M):
    y, j, k = p['nyari'], p['jam'], p['ketemu']; cam, n = bidik(u, T, (0, (2.20, 858, 1010), (2.36, 858, 1000)), (y - .10, (2.30, 540, 1380), (2.55, 560, 1392)), (k - .12, (2.85, 500, 1016), (3.30, 498, 1004)), batas=BR); im = dinding(cam, u)
    if n == 1:
        v = keluar((u - y + .1) / .9); cermin_dunia(im, cam, u, None); X, Y = 440 + 118 * v + 14 * math.sin(u * 2.1), 1392 + 16 * math.sin(u * 2.7); r = 1.50 + .14 * math.sin(u * 1.9); tk = [.25 + .50 * max(0, math.sin(u * 5.6 - i * .9)) for i in range(4)] + [.2]
        def gb(q): tangan(q, cam, 'tw', (X, Y), .62, r, .9, tk, u); tempel(q, S['bekas_jam'], dx=X - 540 - 6, dy=Y - 832, sx=.56, rot=r, cam=cam)
        di_kaca(im, RC(cam), gb, 0, 0, kiri=1)
    else: cermin_dunia(im, cam, u, di_celah(cam, u, rot=-.10 + .22 * eio((u - k - .25) / .5) * (n == 2), lukis=(1, 1), melek=.16 * max(0, math.sin((u - k) * 9)) * (n == 2)))
    orang(im, cam, 'r', RAR[:2], RAR[2], u + 1.0, kiri=(-96, 268), kanan=(96, 268), condong=.02 * math.sin(u * 1.3), kepala=dict(lirik=(-20 * (n > 0), -2), m=M.m('tamu_anak'), rot=.05 * math.sin(u * 1.6), alis=.5)); ex = [(*layar(cam, 560, 1400), 230 * cam[0], .34, FOTO)] if n == 1 else []
    return lampu_malam(im, cam, u, celah=.46 if n == 2 else .30, extra=ex)
# 5. pesan Kakek (masih hidup, cermin belum ditutup) -> kotak yang kosong
def pesan(u, T, p, M):
    a, j, r = p['pesan'], p['jam'], p['rara']; cam, n = bidik(u, T, (0, (2.55, 868, 512), (2.80, 876, 506)), (a - .12, (1.26, 540, 1090), (1.34, 540, 1100)), (r - .30, (2.45, 548, 1206), (2.68, 552, 1214)), batas=BR); im = dinding(cam, u, foto=False); cermin(im, RC(cam), u, kain=None)
    v = keluar((u - j + .30) / .7); w = eio((u - r + .1) / .5); orang(im, cam, 'r', (720, 1240), RAR[2], u + .4, kiri=(campur(-96, -176, w), campur(268, 40, w)), kanan=(98, 268), kepala=dict(lirik=(-22, 8), alis=.4, senyum=True, rot=-.05), depan=('kiri',))
    h = orang(im, cam, 'kk', KKK[:2], KKK[2], u, kiri=(-122, 424), kanan=(campur(122, 232, v), campur(424, 304, v)), siku=(None, campur(-.33, 1, eio(v / .5))), tkanan=None, condong=.03, kepala=dict(lirik=(18, 6), rot=.05, sipit=.7, alis=.3)); wx, wy = h['kanan'][:2]; q = 1.52 + .02 * halus(u, 1.1); tangan(im, cam, 'tka', (wx, wy), .245, q, .85, [.10, .08, .10, .14, .15], u, cermin=-1, muka=True, potong=1240); tempel(im, S['jam'], dx=wx + 56 * math.sin(q) - 540, dy=wy - 56 * math.cos(q) - 12 - 830, sx=.23, rot=q + .25, cam=cam)
    return cahaya(im, u, [(*layar(cam, 560, 900), 1050 * cam[0] ** .5, 1.20 * lampu(u), HANGAT)], biru=.92, jenuh=.50, terang=1.08)
def adegan_kotak(u, T, p, M):
    n0 = p['tidak']; cam, n = bidik(u, T, (0, (1.10, 540, 900), (1.20, 540, 905)), (n0 - .15, (1.75, 540, 900), (2.05, 540, 902)), batas=BR); im = (kosong('bg_ruang', (1.5, 540, 900, 540, 960)) * .5).astype(np.uint8); tempel(im, S['meja_kayu'], cam=cam); tempel(im, S['kotak_kosong'], dy=60, rot=.004 * halus(u, .9), cam=cam); g = 3 * math.sin(u * 8.2)
    for sg, X in ((1, 868), (-1, 212)): tangan(im, cam, 'tn', (X, 1330 + g * sg), .92, -.52 * sg, .8, [.30, .25, .3, .36, .1], u, cermin=sg)
    return cahaya(im, u, [(*layar(cam, 560, 860), 700 * cam[0], 1.14 * lampu(u), HANGAT)], biru=.60, jenuh=.56, terang=1.05)
# 6. "Hilang, Bu. Sumpah." — tangan diangkat, lengan bajunya melorot; mata di celah kain terbuka
def toni(u, T, p, M):
    s = p['sumpah']; cam, n = bidik(u, T, (0, (1.62, 410, 1000), (1.70, 412, 990)), (s + .30, (3.10, 470, 926), (3.55, 474, 934)), batas=BR); im = dinding(cam, u); lk = eio((u - s - .55) / .35); cermin_dunia(im, cam, u, di_celah(cam, u, rot=-.04 - .10 * lk, xy=(520, 1160, .735), lukis=(1, 1), melek=lk, pin=(-7, -9)))
    v = keluar((u - .10) / .45); jt = eio((u - s + .05) / .30); h = orang(im, cam, 'om', TON[:2], TON[2], u, kiri=(-128, 434), kanan=(campur(128, 172, v), campur(434, -96, v)), tkanan='buka', gl=dict(kanan='tl_om_naik') if jt > .5 else None, depan=('kanan',), putar=(0, 0), condong=.02, kepala=dict(lirik=(-20 * (1 - v) + 8 * jt, 2), m=M.m('tamu_pria'), sipit=.62, alis=1.0, rot=.02 * math.sin(u * 2.4)))
    wx, wy, r = h['kanan']
    if jt > .5: tempel(im, S['jam_ikat'], dx=wx - 540, dy=wy + 20 - 832, sx=.40, rot=r + math.pi, cam=cam)
    return lampu_malam(im, cam, u, celah=.34, extra=[(*layar(cam, wx, wy), 100 * cam[0], .26 * jt, HANGAT)])
# 7. tengah malam: kain bernapas -> dari DALAM cermin: bayangan Om Toni di balik kain, dan sesuatu yang menunggu di sisi ini
def _kain_dalam(cam, buka=0.0, t=0): q = np.zeros((H, W, 3), np.uint8); k = dict(dx=-282 + buka, dy=-358, sx=1.95 * (1 - .10 * min(1, buka / 600)), sy=1.62, rot=.004 * halus(t, .8), cam=cam); tempel(q, S['ulos'], **k); a = np.zeros((H, W, 3), np.uint8); s = S['ulos']; tempel(a, dict(im=np.repeat(s['im'][:, :, 3:], 4, 2), x=s['x'], y=s['y'], p=s['p']), **k); return q, a[:, :, 0].astype(np.float32) / 255
def _menunggu(im, cam, u, x, y, s, a=1.0, rot=0.0):
    """siluet Kakek dari belakang, menyisir rambut, tepat di depan penonton"""
    g = siluet(lambda q: (orang(q, cam, 'gk', (x, y - 6), s, u, kepala='kosong', kaki=None, tanpa=('kiri', 'kanan')), tempel(q, S['gh_atas'], cam=di(cam, (540, 1015), (x, y), s), rot=rot, p=(540, 1015)), tempel(q, S['gh_rahang'], cam=di(cam, (540, 1015), (x, y), s), rot=rot, p=(540, 1015)))); return cv2.GaussianBlur(g, (0, 0), 2.2) * a
def malam(u, T, p, M):
    d, k, j = p['depan'], p['kata'], p['jangan']; cam, n = bidik(u, T, (0, (1.10, 540, 980), (1.30, 520, 1010)), (k - .15, (1.02, 540, 955), (1.14, 540, 950)), (j - .55, (2.10, 492, 1090), (2.35, 506, 1080)), batas=BR)
    if n == 1:
        w = eio((u - k) / (j - k - .5)); s = campur(.95, 1.45, w); q, _a = _kain_dalam(cam, 0, u); b = cv2.GaussianBlur(cv2.resize(siluet(lambda z: orang(z, cam, 'om', (campur(690, 560, w), campur(900, 960, w)), s, u)), (W // 3, H // 3), interpolation=cv2.INTER_AREA), (0, 0), 3.2 - 1.4 * w); b = cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR); q = cv2.convertScaleAbs(q.astype(np.float32) * (1 - .80 * b)[..., None])
        q = cahaya(q, u, [(*layar(cam, 640, 760), 800 * cam[0], 1.46 * lampu(u, 3), HANGAT)], biru=.54, jenuh=.62, terang=1.10); g = _menunggu(q, cam, u, 262 + 6 * halus(u, .8), 1660 - 60 * eio((u - k - .2) / 1.6), 1.45, eio((u - k - .1) / .8), .05 * math.sin(u * 1.2))[..., None]; return (q * (1 - .92 * g)).astype(np.uint8)
    im = dinding(cam, u); nf = .5 + .5 * math.sin(u * 2.3); x = campur(60, 214, eio(u / 1.9)); cermin_dunia(im, cam, u, None, 0, 1.0, tonjol=.55 * nf * (n == 0) + .8 * (n == 2), tx=560, ty=760); v = eio((u - j + .5) / 1.1) * (n == 2); mv = 1 - eio(u / 1.9)
    h = orang(im, cam, 'om', (x, 1005 - 5 * abs(math.sin(u * 5.2)) * mv), TON[2], u, kiri=(-128, 434), kanan=(campur(128, 206, v), campur(434, 170, v)), siku=(None, campur(-.57, 1, eio(v / .6))), ayun=.03 * math.sin(u * 5.2) * mv, condong=.02 + .03 * v, depan=('kanan',), kepala=dict(lirik=(22, 4), sipit=.70, alis=.4)); tempel(im, S['jam_ikat'], dx=h['kanan'][0] - 540, dy=h['kanan'][1] - 10 - 832, sx=.40, rot=h['kanan'][2], cam=cam) if 0 else None
    return cahaya(im, u, [(*layar(cam, 430, 820), 620 * cam[0] ** .8, .96 * lampu(u, 3), HANGAT), (*layar(cam, 620, 1000), 420 * cam[0], .30, FOTO)], biru=.44, jenuh=.56, terang=1.05)
# 8. ia membukanya sedikit (dari dalam cermin), lalu mengagumi jam di tangannya; yang menunggu bergeser mendekat
def buka(u, T, p, M):
    b, j, t_ = p['buka'], p['jam'], p['tangan']; cam, n = bidik(u, T, (0, (1.04, 540, 960), (1.16, 530, 950)), (j - .25, (1.42, 560, 1010), (1.60, 566, 1030)), batas=BR); im = kosong('bg_ruang', (cam[0] * 1.0, *cam[1:])); o = 560 * keluar((u - b + .1) / 1.2) + 8 * halus(u, 1.2); v = keluar((u - j + .30) / .8) if n else 0; l = eio((u - j) / .4)
    tp = 62 + o; pg = n == 0; h = orang(im, cam, 'om', (520, 960), 1.30, u + .8, kiri=((tp - 24 - 520) / 1.30, 196) if pg else (-128, 434), siku=(-1 if pg and tp > 470 else None, None), tkiri=None if pg else 'bulat', kanan=(campur(128, 6, v), campur(434, 150, v)), tkanan='bulat', gl=dict(kanan='tl_om_naik') if v > .1 else None, depan=('kanan', 'kiri') if pg else ('kanan',), condong=.02, kepala=dict(lirik=(6 * halus(u, .9) + 4 * l, -2 + 18 * l), rot=.02 + .05 * l, sipit=.72 + .25 * (1 - l), alis=.9)); wx, wy, r = h['kanan']
    if v > .1: tempel(im, S['jam_ikat'], dx=wx - 540, dy=wy - 14 - 832, sx=.62, rot=r, cam=cam)
    q, a = _kain_dalam(cam, o + 150, u); im = cv2.convertScaleAbs(im.astype(np.float32) * (1 - a[..., None]) + q.astype(np.float32) * (.62 + .30 * (1 - eio((u - b) / 1.1)))); tempel(im, S['tt_om_bulat'], dx=h['kiri'][0] - NX, dy=h['kiri'][1] - NY, rot=h['kiri'][2], sx=1.30, sy=1.30, cam=cam) if pg else None; im = cahaya(im, u, [(*layar(cam, 420, 760), 760 * cam[0], 1.18 * lampu(u, 3) * (.82 + .18 * eio((u - b) / .8)), HANGAT)], biru=.60, jenuh=.62, terang=1.06)
    w = eio((u - b - .8) / 1.6) if n == 0 else 1.0; g = _menunggu(im, cam, u, (1010 if n else 930) - 60 * w - 40 * n * eio((u - j) / 1.8), 1770 if n else 1700, 1.45, w, -.10)[..., None]; return (im * (1 - .94 * g)).astype(np.uint8)
# 9. di cermin: tangan yang sama, tetapi keriput -> wajahnya -> kelopaknya terangkat -> menerkam
def pantulan(u, T, p, M):
    c, t_, k = p['cermin'], p['tangan'], p['keriput']; cam, n = bidik(u, T, (0, (1.70, 590, 1060), (1.82, 592, 1050)), (t_ - .12, (4.10, 612, 1336), (4.80, 612, 1330)), (k - .15, (2.10, 600, 960), (2.35, 600, 950)), batas=BR); im = dinding(cam, u); lj = eio((u - T + .44) / .16) * (n == 2); ml = eio((u - k - .62) / .30)
    def dalam(q):
        q[:] = (q * .55).astype(np.uint8)
        if n == 0: h = orang(q, cam, 'om', (600, 1080), .80, u + .8, kiri=(-128, 434), kanan=(40, 200), gl=dict(kanan='tl_om_naik'), depan=('kanan',), kepala=dict(lirik=(4, 14), sipit=.8, alis=.9)); tempel(q, S['jam_ikat'], dx=h['kanan'][0] - 540, dy=h['kanan'][1] - 8 - 832, sx=.36, rot=h['kanan'][2], cam=cam); q[:] = cv2.addWeighted(q, .82, np.full_like(q, (74, 62, 46)), .18, 0)
        else:
            h = orang(q, cam, 'gk', (600, 1080), .80, u, kiri=(-128, 434), kanan=(40, 270), kepala='kosong', depan=('kanan',), kaki=None, tkanan=None); kakek_rias(q, cam, h['kepala'], .80, u, .05 * math.sin(u * 1.4), .0, ml, pin=(0, 2)); wx, wy, r = h['kanan']; g_ = eio((u - k + .3) / .8)
            tangan(q, cam, 'tw', (wx, wy), .30, r + math.pi + .06 * math.sin(u * 2), .9, [.15 + .30 * (.5 + .5 * math.sin(u * 3.4 - i * .7)) for i in range(4)] + [.1], u, potong=1330); tempel(q, S['jam_ikat'], dx=wx - 540, dy=wy + 8 - 832, sx=.33, rot=r + math.pi, cam=cam)
    cermin(im, RC(cam), u, isi=dalam, kain=560, sx=.30)
    im = cahaya(im, u, [(*layar(cam, 330, 900), 520 * cam[0] ** .7, .80 * lampu(u, 3), HANGAT), (*(layar(cam, 616, 1330) if n == 1 else layar(cam, 600, 1010)), (110 if n == 1 else 260) * cam[0], .86 if n != 1 else .95, FOTO)], biru=.50, jenuh=.62, terang=1.06)
    if lj > 0:                                                  # keluar dari kaca, memenuhi layar
        z = np.zeros((H, W, 3), np.uint8); z[:] = (18, 15, 14); s = campur(1.75, 3.6, lj) + .5 * max(0, u - T + .28); kakek_rias(z, C0, (540, campur(1240, 1730, lj)), s, u, .04, .40 * lj, 1.0, pin=(0, 5)); z = cahaya(z, u, [(540, 800, 1050, 1.10, FOTO)], biru=.62, jenuh=.72, terang=1.05, vin=1.1); im = cv2.addWeighted(z, min(1, 5 * lj), im, 1 - min(1, 5 * lj), 0)
    return im
# 10. paginya: jam di bantal Rara, dan senyum yang digambar di sarungnya
def bantal(u, T, p, M):
    cam, n = bidik(u, T, (0, (1.20, 540, 1180), (1.42, 548, 1210)), batas=(0, 0, W, 2300)); im = kosong('bg_kamar', cam); tempel(im, S['jendela_pagi'], cam=cam); ranjang(im, cam, 90); tempel(im, S['bantal'], dy=250, cam=cam); tempel(im, S['noda_senyum'], dx=-120, dy=300, sx=.92, rot=-.06, cam=cam); tempel(im, S['jam'], dx=190, dy=410, rot=.42, sx=.86, cam=cam); debu(im, cam, u, 12, 4, (120, 500, 840, 900), 16, .55)
    return cahaya(im, u, [(*layar(cam, 200, 640), 1100 * cam[0] ** .5, .96, PAGI), (*layar(cam, 560, 1230), 420, .26, HANGAT)], biru=1.26, jenuh=.62)
def rapi(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.30, 600, 1130), (1.62, 600, 1090)), batas=BR); im = dinding(cam, u, tutup=True); q = eio((u - T + 1.15) / .7); cermin_dunia(im, cam, u, None, 0, 1.0, tonjol=.95 * q, tx=430, ty=780); tempel(im, S['tonjol'], dx=640 - 540, dy=-40, cam=RC(cam), alpha=q); [tempel(im, S['tonjol'], dx=x_ - 540 + 5 * halus(u, .8), dy=y_ - 880 + 6 * halus(u, .6, 2), cam=RC(cam), alpha=.8 * q) for x_, y_ in ((430, 780), (640, 840))]; debu(im, cam, u, 12, 9, (120, 500, 840, 1100), 16, .5)
    return cahaya(im, u, [(*layar(cam, 160, 700), 1100 * cam[0] ** .5, .92, PAGI)], biru=1.16, jenuh=.56)
# 11. "Lagi nemenin Kakek dandan."
def _berdua(cam, u, g=1.0, d=1.0):
    """di celah: Om Toni sudah hitam-putih; Kakek di belakangnya menggambar senyum di wajahnya"""
    def f(im):
        im[:] = (im * .6).astype(np.uint8); kakek_rias(im, cam, (578, 936 + 3 * math.sin(u * 1.3)), .54, u, -.14, 0, .0); xy = (520, 1210, .66); r = -.05; toni_rias(im, cam, xy[:2], xy[2], u, r, badan=True, lukis=(1, g), rouge=.4 + .6 * d); tangan_lipstik(im, cam, titik_bibir(cam, xy, xy[2], r + .012 * halus(u, 1.0, 5), 1, g), .60, u, rot=-.75)
    return f
def _akhir(u, p, M, cam, dekat=0):
    a, n, d = p['ada'], p['nemenin'], p['dandan']; im = dinding(cam, u, tutup=True); g = campur(.12, 1.0, eio((u - n - .1) / 1.6)); cermin_dunia(im, cam, u, _berdua(cam, u, g, g) if u > a - .2 else None, campur(0, 372, eio((u - n + 1.2) / .9)), campur(1.0, .50, eio((u - n + 1.2) / .9)), tonjol=.6 * (1 - eio((u - n + 1.2) / .5)), tx=440, ty=780)
    orang(im, cam, 'n', NEN[:2], NEN[2], u, kiri=(-122, 424), kanan=(46, 182), condong=.02, kepala=dict(lirik=(20, 6), m=M.m('tamu_tua'), rot=.03, melotot=.15 + .5 * eio((u - n) / .5)))
    h = orang(im, cam, 'r', RAR[:2], RAR[2], u + 1.4, kiri=(-34, 196), kanan=(96, 268), depan=('kiri',), kepala=dict(lirik=(-20 * (1 - eio((u - a + .1) / .3)) - 16 * eio((u - n - .2) / .4), 2), m=M.m('tamu_anak'), rot=-.04 + .02 * math.sin(u * 2.4), alis=.4, senyum=u > a - .1)); tempel(im, S['jam_ikat'], dx=h['kiri'][0] - 540 + 4, dy=h['kiri'][1] - 14 - 832, sx=.30, rot=h['kiri'][2], cam=cam); return im
def _siang(im, u, cam, celah=.0): return cahaya(im, u, [(*layar(cam, 160, 700), 1150 * cam[0] ** .5, .80, PAGI), (*layar(cam, 700, 1150), 640, .30, HANGAT), (*layar(cam, 510, 1060), 190 * cam[0], celah, FOTO)], biru=1.10, jenuh=.62)
def akhir(u, T, p, M): a, n, d = p['ada'], p['nemenin'], p['dandan']; cam, k = bidik(u, T, (0, (1.36, 520, 1080), (1.46, 530, 1070)), (a - .14, (2.15, 846, 1040), (2.30, 846, 1030)), (n - .08, (2.60, 520, 1062), (2.95, 520, 1072)), batas=BR); return _siang(_akhir(u, p, M, cam), u, cam, .42 * (k == 2))
def radio(u, T, p, M):
    a = p['tanya']; cam, _ = bidik(u, max(.5, a), (0, (1.62, 524, 1070), (2.05, 520, 1076)), batas=BR); z = (u - a - .05) / 1.25; cam = C0 if z > 0 else cam; isi = _siang(_akhir(u + 9, dict(ada=-9, nemenin=-9, dandan=-9), M, cam), u, cam, .42); tp = (u - T + 2.00) / .8
    if z > 0: KAM.clear()
    return panggung_radio(isi, z, u, tutup=max(0, tp), intip=max(0, (u - T + 1.25) / .5), tk='tw', wajah=lambda d, c, x, y, e: kakek_rias(d, c, (x + 66, y + 96), .74, u, -.05, 0, eio((u - T + .55) / .25), pin=(-4, 2))) if z > 0 else isi
ADEGAN = dict(cermin_awal=cermin_awal, fotoduka=fotoduka, nenek_tanya=nenek_tanya, nyari=nyari, pesan=pesan, kotak=adegan_kotak, toni=toni, malam=malam, buka=buka, pantulan=pantulan, bantal=bantal, rapi=rapi, akhir=akhir, radio=radio)
def sampul():                                                   # 25 Des (Bos 01.05): wajah & tulisan di dalam petak 3:4 Instagram (y 240-1680)
    cam = jaga((1.47, 699, 985, 540, 1000), BR); im = dinding(cam, .9, kal=False, foto=False); xy = (576, 1196, .82); cermin_dunia(im, cam, .9, di_celah(cam, .9, rot=-.04, xy=xy, lukis=(1, .9), tgn=(-1, 1.0)), 470, .26)
    h = orang(im, cam, 'r', (902, 1262), .72, .9, kiri=(-20, 24), kanan=(96, 322), tkiri=None, depan=('kiri', 'kanan'), condong=-.04, kepala=dict(lirik=(-26, -4), m=.0, alis=1.0, rot=-.04, rapat=True)); wx, wy = h['kiri'][:2]; tangan(im, cam, 'tr', (wx, wy + 6), .205, .30, .35, [.02, .96, .98, .98, .92], .9, potong=1240)
    return cahaya(im, .9, [(*layar(cam, 720, 760), 900, 1.30, HANGAT), (*layar(cam, 505, 1000), 420, .92, FOTO)], biru=.80, jenuh=.74, terang=1.10, vin=.8)
SAMPUL = dict(teks=('KAKEK LAGI', 'DANDAN'), y=478)
