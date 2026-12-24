"""CERITA 5 "Dipanggil Sekali" (Yogyakarta 1994), gaya kertas. (u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi.
Denah: ruang depan; jendela di tengah, foto Ibu di kiri, jam di atas, kalender di kanan. Di luar jendela: pagar, jalan setapak, gudang di kanan.
Aturan makhluk: Ibu hanya bisa berdiri di BALIK pagar. Sesudah Rara menjawab, pagarnya terbuka dan ia tidak pernah di pagar lagi: gudang -> jendela -> tepat di belakang Bapak.
Hitam-putih = foto yang luntur kena hujan; sebabnya terlihat di koper (fotonya basah, tintanya mengalir)."""
from pagar import *
RAPAT[0] = False                                                # videonya sudah jadi sebelum celah rambut Rara ditutup; sampulnya memakai yang rapat
NEN, RAR, BPK = (206, 1010, .74), (872, 1210, .70), (300, 985, .80)
IBU = (562, 884, .60)
def ld(cam, u, **k): return lambda q: halaman(q, cam, u, **k)                                   # yang tampak di luar jendela
def malam(im, cam, u, k=1.0, ibu_=.8, lampu_=(560, 1240), biru=.66, extra=(), xy=(562, 760), r=230): return cahaya(im, u, [(*layar(cam, *lampu_), 900 * cam[0] ** .7, 1.12 * k * lampu(u), HANGAT), (*layar(cam, *xy), r * cam[0], .62 * ibu_, FOTO), *extra], biru=biru, jenuh=.62, terang=1.06)
def gelap(im, cam, u, k=1.0, xy=(562, 780), r=520, biru=.80, extra=()): return cahaya(im, u, [(*layar(cam, *xy), r * cam[0] ** .8, .95 * k, FOTO), (*layar(cam, xy[0], xy[1] + 520), 620 * cam[0] ** .6, .42, (.80, .92, 1.04)), *extra], biru=biru, jenuh=.62, terang=1.06)
def panggil_(u, t0, d=.8): v = (u - t0) / d; return max(0, math.sin(min(1, max(0, v)) * math.pi)) * (.75 + .25 * math.sin(v * 9))   # mulutnya membuka sekali: satu panggilan
def nenek_(im, cam, u, kn=(122, 424), sk=None, **kp): return orang(im, cam, 'n', NEN[:2], NEN[2], u, kiri=(-122, 424), kanan=kn, siku=(None, sk), depan=('kanan',), condong=.015, kepala=kp)
def rara_(im, cam, u, xy=RAR, kr=(-96, 268), kn=(96, 268), depan=('kiri',), co=0.0, **kp): return orang(im, cam, 'r', xy[:2], xy[2], u + .6, kiri=kr, kanan=kn, depan=depan, condong=co, kepala=kp)
def bapak_(im, cam, u, xy=BPK, kr=(-128, 434), kn=(128, 434), depan=('kanan',), co=.01, **kp): kp.setdefault('mulut', 'bp_murung'); return orang(im, cam, 'bp', xy[:2], xy[2], u, kiri=kr, kanan=kn, depan=depan, condong=co, kepala=kp)
# 1. "Nek... ada yang manggil Rara. Di luar pagar."
def panggil(u, T, p, M):
    g, m = p['pagar'], p['manggil']; cam, n = bidik(u, T, (0, (1.26, 546, 910), (1.38, 552, 895)), (g - .12, (2.55, 562, 790), (2.95, 562, 772)), batas=BR)
    im = ruang_depan(cam, u, foto='balik', luar=ld(cam, u, kepala=dict(m=.62 * panggil_(u, m - .1, 1.0) + .5 * panggil_(u, g + .25, .7), lirik=(16, 8), luntur=.22 + .05 * u, rot=.03 * math.sin(u * .9)), s=IBU[2])); v = eio((u - m + .4) / .6)
    nenek_(im, cam, u, lirik=(20, 6), melotot=.45 * eio((u - m) / .4), rot=.02); rara_(im, cam, u, kr=(campur(-96, -168, v), campur(268, 96, v)), lirik=(-24, -4), m=M.m('tamu_anak'), alis=.9, rot=-.04)
    return malam(im, cam, u, ibu_=.62 if n == 0 else .85)
# 2. "Kalau cuma sekali, jangan dijawab. Itu bukan orang."
def larang(u, T, p, M):
    j, o = p['jangan'], p['itu']; cam, n = bidik(u, T, (0, (1.95, 330, 890), (2.15, 344, 880)), (o - .15, (3.2, 562, 776), (3.75, 562, 764)), batas=BR); e = eio((u - o) / 1.3)
    im = ruang_depan(cam, u, foto='balik', luar=ld(cam, u, kepala=dict(lirik=(-14 + 20 * e, 8), luntur=.45 + .25 * e, rot=.02 + .15 * e, senyum=e > .55, sipit=.45 - .2 * e))); v = eio((u - j + .35) / .5)
    nenek_(im, cam, u, kn=(campur(122, 60, v), campur(424, 150, v) + 3 * math.sin(u * 8)), sk=campur(-.33, 1, eio(v / .6)), lirik=(20, 6 - 4 * v), m=M.m('tamu_tua'), melotot=.55 * v, rot=.03 + .008 * math.sin(u * 8)); rara_(im, cam, u, lirik=(-22, -6), alis=.9)
    return malam(im, cam, u, ibu_=.66 if n == 0 else .92)
# 3. "Tapi... itu suara Ibu."
def suara(u, T, p, M):
    i = p['ibu']; cam, _ = bidik(u, T, (0, (1.95, 728, 960), (2.25, 716, 930)), batas=BR); im = ruang_depan(cam, u, foto='balik', luar=ld(cam, u, kepala=dict(lirik=(18, 10), luntur=.60, m=.5 * panggil_(u, i + .05, .8), rot=.10)))
    v = eio((u - .3) / .7); rara_(im, cam, u, (850, 1210, .70), kr=(campur(-96, -30, v), campur(268, 140, v)), kn=(campur(96, 30, v), campur(268, 146, v)), depan=('kiri', 'kanan'), co=-.03, lirik=(-22 * eio((u - i + .3) / .4), 22 - 28 * eio((u - i + .3) / .4)), m=M.m('tamu_anak'), alis=1.0, rot=-.05, air=u - i + .2); return malam(im, cam, u, ibu_=.80)
# 4. "Malam itu hujan. Suaranya datang lagi. Kali ini... sambil menangis."
def hujan_lagi(u, T, p, M):
    s, k = p['suara'], p['kali']; cam, n = bidik(u, T, (0, (1.30, 562, 1010), (1.48, 562, 985)), (s - .12, (1.55, 640, 930), (1.75, 640, 912)), (k - .12, (2.75, 562, 812), (3.55, 562, 790)), batas=BR)
    if n != 1:
        im = np.zeros((H, W, 3), np.uint8); e = eio((u - k) / 1.6); halaman(im, cam, u, kepala=dict(lirik=(0, 10), luntur=.60 + .40 * e if n == 2 else .55, m=(.22 + .20 * math.sin(u * 10)) * e if n == 2 else .45 * panggil_(u, .5, .9), rot=.04 * math.sin(u * 1.6), sipit=.55 + .15 * e * (n == 2), alis=.8 * e)); hujan(im, u, 1.2); return gelap(im, cam, u, 1.0 if n == 0 else 1.12, r=460 if n == 0 else 330, biru=.95 if n == 0 else .74)
    im = ruang_depan(cam, u, foto='balik', luar=ld(cam, u, kepala=dict(lirik=(18, 8), luntur=.6, m=.6 * panggil_(u, s + .5, .9))), gorden=.12 + .08 * math.sin(u * 2.1), hj=1.3); rara_(im, cam, u, (822, 1200, .70), kr=(-150, 120), co=-.03, lirik=(-24, -6), alis=.9, rot=-.05); return malam(im, cam, u, .82, .8)
# 5. "Iya, Bu!" -> pagarnya kosong -> menerkam
def jawab(u, T, p, M):
    lj = eio((u - T + .50) / .16); hl = u > T - .92; cam, _ = bidik(u, T, (0, (2.10, 730, 960), (2.35, 712, 940)), batas=BR); im = ruang_depan(cam, u, foto='balik', luar=ld(cam, u, siapa=None if hl else 'gi', kepala=dict(lirik=(18, 8), luntur=.9, senyum=u > .75, rot=.10 + .10 * eio((u - .6) / .6))), hj=1.3)
    rara_(im, cam, u, (838, 1205, .70), kr=(-160, 60), depan=('kiri',), co=-.05 + .05 * eio((u - T + .84) / .25), lirik=(-24, -6), m=max(M.m('tamu_anak'), 0) * 1.1, senyum=not hl, alis=.7 + .6 * hl, rot=-.07 + .05 * eio((u - T + .84) / .25), air=u + 1.3); im = malam(im, cam, u, 1.0 - .35 * hl, 0 if hl else .85)
    if lj > 0:
        z = np.zeros((H, W, 3), np.uint8); z[:] = (18, 15, 14); s = campur(1.55, 3.05, lj) + .5 * max(0, u - T + .34); xy = (540, campur(1260, 1640, lj)); ibu(z, C0, 'gi', xy, s, u, belakang=True); ibu(z, C0, 'gi', xy, s, u, lirik=(0, 0), m=1.32 * lj, luntur=1.0, sipit=.0, rot=.04, alis=2.0); z = cahaya(z, u, [(540, 820, 1050, 1.12, FOTO)], biru=.62, jenuh=.72, terang=1.05, vin=1.1); q = min(1, 5 * lj); im = cv2.addWeighted(z, q, im, 1 - q, 0)
    return im
# 6. "Yogyakarta, sembilan empat. Kata Bapak, Ibu pergi. Tidak mau pulang lagi. Tapi tiap jam satu malam, nama Rara dipanggil. Cuma sekali."
def yogya(u, T, p, M):
    k, h, j, r = p['kata'], p['tidak'], p['tapi'], p['nama']; cam, n = bidik(u, T, (0, (2.35, 860, 420), (2.60, 880, 430)), (k - .12, (3.3, 176, 470), (3.7, 172, 474)), (j - .12, (3.4, 540, 330), (3.9, 540, 318)), (r - .14, (1.62, 660, 910), (2.05, 632, 850)), batas=BR)
    if n == 1:                                                  # tangan Bapak membalik foto Ibu menghadap dinding
        im = ruang_depan(cam, u, foto=None, hj=.7); v = (u - h + .30) / .75; c = math.cos(math.pi * eio(v)); q = dict(dx=150 - 540, dy=330 - 714, sx=.50 * max(.04, abs(c)), sy=.50, cam=cam); tempel(im, foto_ibu() if c > 0 else S['balik_foto'], **q); a = keluar((u - h + .75) / .45) * (1 - eio((u - h - .75) / .5)); X_ = 262 - 78 * eio(v); tangan(im, cam, 'tp', (campur(330, X_, a), campur(740, 560, a)), .30, -.42, .7, [.35, .3, .35, .4, .2], u, cermin=1)
        return cahaya(im, u, [(*layar(cam, 200, 520), 420 * cam[0] ** .6, 1.20 * lampu(u), HANGAT)], biru=.70, jenuh=.56, terang=1.06)
    if n == 2:
        im = ruang_depan(cam, u, foto='balik', hj=.7); g = max(0, math.sin((u - j) * math.pi)) ** 12; tempel(im, S['jam_satu'], dy=300 - 832, sx=.92, rot=.012 * g, cam=cam); return cahaya(im, u, [(*layar(cam, 540, 330), 420 * cam[0] ** .5, 1.05 * lampu(u, 2), HANGAT)], biru=.66, jenuh=.56, terang=1.06)
    if n == 0: im = ruang_depan(cam, u, ld(cam, u, siapa=None), hj=.8); return malam(im, cam, u, 1.1, 0, lampu_=(840, 620))
    d = p['panggil']; im = ruang_depan(cam, u, ld(cam, u, kepala=dict(lirik=(16, 8), luntur=.35, m=.7 * panggil_(u, d, 1.0), rot=.05 * math.sin(u))), foto='balik', hj=.7); rara_(im, cam, u, lirik=(-22 * eio((u - d) / .3), 24 - 28 * eio((u - d) / .3)), alis=.9, rot=.05 - .08 * eio((u - d) / .4)); return malam(im, cam, u, .9, .8)
# 7. "Itu cuma angin. Tidur."
def angin(u, T, p, M):
    t_ = p['tidur']; g = .50 * eio((u - .25) / 1.35); cam, n = bidik(u, T, (0, (1.55, 440, 900), (1.70, 452, 890)), (t_ - .10, (3.3, 552, 752), (4.0, 550, 748)), batas=BR)
    im = ruang_depan(cam, u, ld(cam, u, x=595, kepala=dict(lirik=(-6, 4), luntur=.45, sipit=.2)), gorden=g, foto='balik', hj=.7)
    if n == 0: xt = 296 + 330 * (.34 + .66 * g) - 10; bapak_(im, cam, u, kn=((xt - BPK[0]) / BPK[2], (1010 - BPK[1]) / BPK[2]), lirik=(-20 * eio((u - .8) / .4), 6), m=M.m('tamu_pria'), sipit=.66, alis=.5, rot=.01)
    return malam(im, cam, u, 1.0 if n == 0 else .8, .55 if n == 0 else 1.0)
# 8. "Pagar terbuka sendiri. Tidak ada orang. Cuma jejak kaki basah... menuju gudang."
JJ = ((590, 1262, .24), (632, 1316, .28), (620, 1378, .33), (690, 1440, .38), (694, 1512, .43), (762, 1580, .47), (776, 1660, .51))
def jejak(u, T, p, M):
    b, c, g = p['buka'], p['cuma'], p['gudang']; cam, n = bidik(u, T, (0, (1.62, 562, 1060), (1.78, 562, 1050)), (c - .12, (1.45, 640, 1440), (1.62, 690, 1450)), (g - .15, (2.30, 900, 1360), (2.75, 920, 1340)), batas=BR); im = np.zeros((H, W, 3), np.uint8); halaman(im, cam, u, None, buka=(u - b) / 1.5, gudang=n > 0)
    if n > 0:
        q = np.zeros((H, W, 3), np.uint8); a = np.zeros((H, W, 3), np.uint8); gn = dict(dx=476 - 540, dy=1500 - 966, sx=.66, cam=cam); tempel(q, S['genangan'], **gn); s_ = S['genangan']; tempel(a, dict(im=np.repeat(s_['im'][:, :, 3:], 4, 2), x=s_['x'], y=s_['y'], p=s_['p']), **gn)
        if n == 1:                                              # di genangan ada yang berjalan, padahal di tanah tidak ada siapa-siapa
            v = np.zeros((H, W, 3), np.uint8); w_ = (u - c) / (g - c); ibu(v, C0, 'gi', (540, 760), 1.0, u, belakang=True); ibu(v, C0, 'gi', (540, 760), 1.0, u, luntur=1.0, lirik=(16, 4)); x_, y_ = layar(cam, 396 + 140 * w_, 1464); z_ = .31 * cam[0]; A_ = np.float32([[z_, 0, x_ - 540 * z_], [0, -z_ * .52, y_ + 760 * z_ * .52]]); r_ = cv2.warpAffine(v, A_, (W, H)); q = cv2.add(q, cv2.convertScaleAbs(r_, alpha=.75))
        im = cv2.add(cv2.multiply(im, 255 - a, scale=1 / 255), cv2.multiply(q, a, scale=1 / 255))
        for i, (x, y, s) in enumerate(JJ):
            e = 1.0 if n == 2 else eio((u - c - .25 - i * .30) / .18)
            if e > 0: tempel(im, S['jejak'], dx=x - 540, dy=y - 980, sx=s * (1, -1)[i % 2], sy=s * .74, rot=math.pi - .30 + (.10, -.10)[i % 2], cam=cam, alpha=e)
        if n == 2: e = eio((u - g - .1) / .7); orang_ibu(im, cam, 'gi', (962, 1352), .305, u, kiri=(-112, 420), kanan=(112, 420), kepala=dict(lirik=(-16, 4), luntur=1.0), alpha=.92 * e)
    hujan(im, u, 1.0, seed=2); return gelap(im, cam, u, 1.0, xy=((562, 1060), (620, 1440), (930, 1290))[n], r=(620, 760, 330)[n], biru=(1.0, 1.05, .80)[n])
# 9. "Di gudang, ada koper Ibu. Masih basah. Di atasnya, kado ulang tahun Rara."
def gudang(u, T, p, M):
    b, k = p['basah'], p['kado']; cam, n = bidik(u, T, (0, (1.16, 540, 1090), (1.30, 540, 1080)), (b - .55, (2.35, 372, 1180), (2.70, 366, 1190)), (k - .14, (1.95, 552, 800), (2.30, 552, 782)), batas=BR); im = kosong('bg_gudang', cam); e = eio((u - k - .25) / 1.0) * (n == 2)
    if e > 0: ibu(im, cam, 'gi', (546, 742), .74, u, belakang=True, alpha=e); ibu(im, cam, 'gi', (546, 742), .74, u, lirik=(4, 15), luntur=1.0, sipit=.75, rot=.05, alpha=e)
    tempel(im, S['peti'], cam=cam); tempel(im, S['koper'], cam=cam); tempel(im, foto_ibu('gi', 1.0), dx=306 - 540, dy=1096 - 714, sx=.52, rot=-.10, cam=cam); tempel(im, S['kado'], cam=cam)
    for i, x in enumerate((262, 452, 640, 812)): w = (u * .62 + i * .37) % 1; tempel(im, S['n_air'], dx=x - 270, dy=1316 + 250 * w * w - 762, sx=.75, cam=cam, alpha=min(1, 5 * w) * (1 - eio((w - .72) / .28)))
    if e > 0: [tempel(im, S['tt_gi_bulat'], dx=x - NX, dy=770 - 46 * .7 - NY, sx=.72 * sg, sy=.72, cam=cam, alpha=e) for x, sg in ((424, 1), (668, -1))]
    return cahaya(im, u, [(*layar(cam, 560, 980), 640 * cam[0] ** .8, 1.22 * lampu(u, 5), HANGAT), (*layar(cam, 546, 600), 230 * cam[0], .50 * e, FOTO)], biru=.62, jenuh=.62, terang=1.07)
# 10. "Jadi... dia sudah pulang?"
def pulang(u, T, p, M):
    q = p['pulang']; cam, n = bidik(u, T, (0, (1.90, 330, 880), (2.10, 338, 868)), (q + .20, (2.25, 812, 850), (2.50, 806, 842)), batas=BR); im = ruang_depan(cam, u, ld(cam, u, siapa=None, buka=1.0), foto='balik', hj=.6); e = eio((u - q - .35) / .4)
    bapak_(im, cam, u, (820, 985, .80), lirik=(-14 * (1 - e) + 22 * e, 4 + 10 * e), sipit=.62, alis=1.0, rot=.03 * e); nenek_(im, cam, u, kn=(40 + 2 * math.sin(u * 9), 160), sk=1, lirik=(20, 4), m=M.m('tamu_tua'), melotot=.5, rot=.03 + .008 * math.sin(u * 8), air=u - .5); return malam(im, cam, u, 1.0, .2)
# 11. "Setahun lalu. Jam satu malam. Ibu memanggil dari luar pagar. Bapak mendengar. Tapi Bapak... tidak membukakan."
def setahun(u, T, p, M):
    i, b, t_, d = p['ibu'], p['bapak'], p['tapi'], p['tidak']; cam, n = bidik(u, T, (0, (2.5, 540, 390), (3.0, 540, 360)), (i - .14, (1.75, 562, 900), (2.10, 562, 875)), (b - .14, (1.50, 470, 900), (1.62, 474, 892)), (t_ - .12, (2.05, 420, 850), (2.30, 416, 842)), batas=BR)
    if n == 1: im = np.zeros((H, W, 3), np.uint8); halaman(im, cam, u, 'ib', kepala=dict(lirik=(0, 8), m=.75 * panggil_(u, p['manggil'], .9) + .5 * panggil_(u, p['manggil'] + 1.0, .7), alis=.9, sipit=.4), kado=True); hujan(im, u, 1.3); return cahaya(im, u, [(*layar(cam, 562, 820), 560 * cam[0] ** .8, 1.05, (.80, .92, 1.04))], biru=1.0, jenuh=.70, terang=1.06)
    g = .16 + .84 * eio((u - d + .55) / 1.1); pd = eio((u - d - .55) / .35); im = ruang_depan(cam, u, ld(cam, u, siapa='ib' if n else None, kado=True, kepala=dict(lirik=(-12, 8), m=.7 * panggil_(u, b + .2, 1.0), alis=.9)), gorden=g if n == 3 else .16, hj=1.2)
    if n > 0: xt = 296 + 330 * (.34 + .66 * (g if n == 3 else .16)) - 10; bapak_(im, cam, u, kn=((xt - BPK[0]) / BPK[2], (1010 - BPK[1]) / BPK[2]), lirik=(22 - 34 * eio((u - t_ - .3) / .5) * (n == 3), 6), sipit=.60, alis=1.0, rot=.02)
    return malam(im, cam, u, (.85 if n == 0 else .84) * (1 - .45 * pd), .0, biru=.66, extra=[(*layar(cam, 540, 330), 300 * cam[0] ** .6, .75 * (n == 0), HANGAT), (*layar(cam, 562, 780), 200 * cam[0], .34 * (1 - pd) * (n > 0), (.80, .92, 1.04))])
# 12. "Sejak koper itu ketemu, nama Rara tidak dipanggil lagi. Tadi malam, yang dipanggil... nama Bapak. Cuma sekali."
DK = dict(x=562, y=985, s=.78, dekat=1.0)
def semalam(u, T, p, M):
    t_, b = p['tadi'], p['bapak']; cam, n = bidik(u, T, (0, (1.62, 770, 1010), (1.82, 780, 1000)), (t_ - .14, (1.38, 480, 900), (1.54, 484, 890)), (b - .75, (2.05, 540, 820), (2.55, 552, 800)), batas=BR)
    if n == 0:
        im = ruang_depan(cam, u, ld(cam, u, siapa=None, buka=1.0, siang=True), hj=0); h = rara_(im, cam, u, (850, 1210, .70), kr=(-62, 206), kn=(62, 206), depan=(), senyum=True, lirik=(-6, 24), alis=.9, rot=.05 + .02 * math.sin(u * 1.3), air=u + .6); tempel(im, S['kado'], dx=850 - 540, dy=1370 - 958, sx=.50, cam=cam); [tempel(im, S['tt_r_bulat'], dx=h[q][0] - NX, dy=h[q][1] - NY, sx=.70 * sg, sy=.70, rot=h[q][2], cam=cam) for q, sg in (('kiri', 1), ('kanan', -1))]
        return cahaya(im, u, [(*layar(cam, 562, 800), 900 * cam[0] ** .5, .92, PAGI), (*layar(cam, 860, 1200), 520, .34, HANGAT)], biru=1.16, jenuh=.62)
    e = eio((u - t_ - .5) / .8); im = ruang_depan(cam, u, ld(cam, u, kepala=dict(lirik=(-20, 6), luntur=1.0, m=.7 * panggil_(u, b + .02, .8), senyum=u < b - .2 or u > b + .95, rot=-.06 - .06 * eio((u - b) / 1.0), sipit=.35), **DK), hj=.5); f = eio((u - b - .1) / .3); bapak_(im, cam, u, (236, 985, .80), lirik=(22 * f, 4), sipit=.62 - .40 * f, alis=1.1, rot=.02, co=-.02 * f); return malam(im, cam, u, .78, .92, xy=(562, 820), r=330)
# 13. "Cuma... angin."
def _belakang(cam, u, M=None, dekat=1.0):
    im = ruang_depan(cam, u, ld(cam, u, siapa=None, buka=1.0), hj=.5); xy = (campur(640, 468, dekat), 985 + 4 * math.sin(u * 1.1)); orang_ibu(im, cam, 'gi', xy, .82, u, kiri=(-112, 420), kanan=(112, 420), kepala=dict(lirik=(-20, 10), luntur=1.0, senyum=True, sipit=.30, rot=-.13)); g = .010 * math.sin(u * 9.5)
    bapak_(im, cam, u, (300, 1010, .82), lirik=(20 * eio((u - .9) / .6) if M else 14, 2), m=M.m('tamu_pria') if M else 0, sipit=.24, alis=1.3, rot=g, co=-.01, air=u - 1.5 if M else u - 7.2); tempel(im, S['gi_bahu'], dx=380 - 536, dy=1030 - 690 + 2 * math.sin(u * 1.7), rot=.40, sx=.56, cam=cam); return im
def cuma_angin(u, T, p, M): cam, _ = bidik(u, T, (0, (2.05, 388, 830), (2.45, 392, 812)), batas=BR); return malam(_belakang(cam, u, M), cam, u, .80, .80, lampu_=(260, 1150), xy=(470, 800), r=250)
# 14. "Kalau kamu jadi Bapak... kamu jawab?"
def radio(u, T, p, M):
    a = p['tanya']; cam, _ = bidik(u, max(.5, a), (0, (1.55, 420, 900), (1.85, 416, 880)), batas=BR); z = (u - a - .05) / 1.25; cam = jaga((1.25, 440, 930, 540, 960), BR) if z > 0 else cam; isi = malam(_belakang(cam, u + 9), cam, u, .86, .80, lampu_=(260, 1150), xy=(470, 800), r=250); tp = (u - T + 2.00) / .8
    if z > 0: KAM.clear()
    def wajah(d, c, x, y, e): ibu(d, c, 'gi', (x + 60, y + 96), .74, u, belakang=True); ibu(d, c, 'gi', (x + 60, y + 96), .74, u, lirik=(-6, 4), luntur=1.0, sipit=.25, senyum=True)
    return panggung_radio(isi, z, u, tutup=max(0, tp), intip=max(0, (u - T + 1.25) / .5), tk='tw', wajah=wajah) if z > 0 else isi
def sampul():                                                   # 25 Des (Bos 01.05): wajah & tulisan di dalam petak 3:4 Instagram (y 240-1680), tulisan di atas, wajah di bawahnya
    u = .9; cam = jaga((1.52, 610, 800, 540, 1108), BR); im = ruang_depan(cam, u, ld(cam, u, x=528, y=905, s=.84, kepala=dict(lirik=(17, 9), luntur=1.0, m=.55, sipit=.28)), kal=False, foto=None, jam_=False, hj=1.2); rara_(im, cam, u, (790, 1090, .74), kr=(-40, 120), kn=(40, 126), depan=('kiri', 'kanan'), co=-.03, lirik=(-24, -10), alis=1.0, rot=-.05, air=1.2, rapat=True)
    return cahaya(im, u, [(*layar(cam, 760, 1080), 900, 1.30, HANGAT), (*layar(cam, 528, 720), 470, .95, FOTO)], biru=.80, jenuh=.74, terang=1.10, vin=.7)
SAMPUL = dict(teks=('SUARA IBU', 'DARI LUAR PAGAR'), y=478, lebar=920)
ADEGAN = dict(panggil=panggil, larang=larang, suara=suara, hujan_lagi=hujan_lagi, jawab=jawab, yogya=yogya, angin=angin, jejak=jejak, gudang=gudang, pulang=pulang, setahun=setahun, semalam=semalam, cuma_angin=cuma_angin, radio=radio)
