"""CERITA 8 'Sebentar' (Semarang 1995). Satu gelas, satu kata. Baris 7 = baris 12 dan baris 8 = baris 13: susunan gambarnya SAMA PERSIS (Buyut meminta -> Danu meminta; punggung Danu -> punggung Buyut).
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from gim import *
from panggung import telapak
BR = (0, 0, W, H); GX, GY = 540, 1560                           # letak gelas di meja kamar Rara
def kamar(cam, k=.60, pagi=False):
    im = kosong('bg_kamar', cam); pagi and tempel(im, S['jendela_pagi'], cam=cam); return (im * k).astype(np.uint8) if k != 1 else im
# 1a. detik 0: Buyut minum dari gelas Rara sambil menatap penonton
def awal(u, T, p, M):
    cam = jaga((1.0 + .02 * u, 540, 960, 540, 960), BR); im = kosong('bg_kamar', (1.55, 430, 880, 540, 900)); im = (im * .60).astype(np.uint8); q = eio(u / 2.6); isi = 1.0 - .34 * q; yb = 1150 + 46 * q; sr = .5 + .5 * math.sin(u * 9)
    buyut(im, cam, (540, yb), 1.62, u, lirik=(0, -13), m=.30 + .14 * sr, rot=.0, sipit=.35, badan=True); meja_kamar(im, cam); gelas(im, cam, (GX, GY), 1.18, isi, u)
    return cahaya(im, u, [(900, 760, 900, 1.00, HANGAT), (540, 760, 560, .52, FOTO)], biru=.74, jenuh=.70, terang=1.06)
# 1b. paginya: gelas kosong diangkat Rara
def pagi(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.34, 560, 1070), (1.46, 566, 1060)), batas=BR); im = kamar(cam, .92, True); v = keluar((u + .05) / .55); X, Y, s = 440, 1050, 1.02; wx, wy = campur(566, 640, v), campur(1386, 1348, v); gx, gy = wx + 55, wy - 115   # pergelangan selalu dalam jangkauan lengannya: lengan dan tangan menyambung
    orang(im, cam, 'r', (X, Y), s, u, kiri=(-96, 268), kanan=((wx - X) / s, (wy - Y) / s), tkanan=None, depan=('kiri', 'kanan'), condong=.02, kepala=dict(lirik=(26 - 60 * eio((u - .9) / .3), 14 - 16 * eio((u - .9) / .3)), m=M.m('tamu_anak'), alis=.9, rot=.05))
    pegang_gelas(im, cam, 'tr', (gx, gy + 110), .50, 0, u, rot=.75, ukur=.80, potong=1250)
    return cahaya(im, u, [(*layar(cam, 200, 640), 1100 * cam[0] ** .5, .98, PAGI), (*layar(cam, 600, 1100), 520, .30, HANGAT)], biru=1.22, jenuh=.64)
# 2. garam: tangan Nenek menabur garam di atas gelas -> wajah Nenek, telunjuknya terangkat ("awas, ya")
def tabur(u, T, p, M):
    b = p['biar']; cam, n = bidik(u, T, (0, (1.02, 540, 1180), (1.12, 540, 1200)), (b - .10, (1.34, 520, 900), (1.46, 520, 890)), batas=(0, 0, W, 2200)); im = kamar(cam, .66)
    if n == 0:
        rara(im, cam, (164, 1530), .74, u, lirik=(26, 4), alis=1.0, rot=.10, badan=False); meja_kamar(im, cam); gelas(im, cam, (GX + 30, GY + 40), 1.14, .86, u); j = .05 * math.sin(u * 17); garam(im, cam, GX + 20, 1046, 1210, u, .10, 1.8, n=170, lebar=30)
        tempel(im, S['stoples'], dx=214 - 540, dy=1840 - 1110, sx=1.0, cam=cam); tempel(im, S['sendok'], dx=742 - 540, dy=760 - 720, sx=.86, rot=.62 + j, cam=cam); tangan(im, cam, 'tn', (764, 682), .90, 3.86 + j * .6, .2, [.86, .92, .96, .98, .70], u, potong=1300); lengan(im, cam, 'n', (764, 664), 1.05, 3.72)   # manset menutup pergelangan
        L = [(*layar(cam, 800, 700), 900, 1.10, HANGAT), (*layar(cam, 540, 1250), 420, .40, HANGAT)]
    else:
        v = keluar((u - b) / .45); X, Y, s = 470, 1000, 1.02; wx, wy = campur(690, 716, v), campur(1330, 992, v); tl = -.20 + .09 * math.sin(u * 5.2) * v
        kn = ((wx - X) / s, (wy - Y) / s); orang(im, cam, 'n', (X, Y), s, u, kiri=(-122, 424), tanpa=('kanan',), depan=('kiri',), condong=.02, kepala=dict(lirik=(20 * math.cos(u * .9), 8), m=M.m('tamu_tua'), rot=.05, melotot=.18)); lp = im.copy(); q = orang_lengan(lp, cam, 'n', (X, Y), s, u, 'kanan', kn, siku=(None, 1), tkanan=None, condong=.02)['kanan']
        tangan(im, cam, 'tn', q[:2], .46, q[2] + math.pi + .35 * tl, .3, [.0, .95, 1.0, 1.0, .8], u, potong=1266); orang_lengan(im, cam, 'n', (X, Y), s, u, 'kanan', kn, siku=(None, 1), tkanan=None, condong=.02, gl=dict(kanan='tl_n_polos'))
        L = [(*layar(cam, 760, 760), 900, 1.12, HANGAT)]
    return cahaya(im, u, L, biru=.72, jenuh=.66, terang=1.05)
# 3. jam dua: airnya turun sendiri; di balik gelas ada yang mendekat
def teguk(u, T, p, M):
    a, b = p['satu'], p['dua']; cam, n = bidik(u, T, (0, (1.10, 560, 1330), (1.22, 550, 1300)), (b - .12, (1.55, 540, 1270), (1.75, 540, 1250)), batas=(0, 0, W, 2100)); im = kamar(cam, .40); q1, q2 = eio((u - a) / .45), eio((u - b) / .45); isi = .90 - .24 * q1 - .26 * q2
    dk = eio((u - a - .2) / 1.2); buyut(im, cam, (540, 1420 - 40 * dk), .74 + .50 * dk + .22 * q2, u, lirik=(0, 6), sipit=.30, alpha=.16 + .55 * dk + .29 * q2, mulut=True, m=.0, badan=True); meja_kamar(im, cam, 1520); weker(im, cam, (872, 1490), .92, 2.0, u)
    gelas(im, cam, (GX, GY + 30), 1.10, isi + .012 * math.sin(u * 11) * (q1 * (1 - eio((u - a - .7) / .5)) + q2), u); return cahaya(im, u, [(*layar(cam, 900, 1000), 620 * cam[0], .46, DINGIN), (*layar(cam, 540, 1240), 420 * cam[0], .30 + .55 * dk, FOTO), (*layar(cam, 872, 1450), 260 * cam[0], .42, HANGAT)], biru=.66, jenuh=.60, terang=1.08)
# 4. "Asin."
def asin(u, T, p, M):
    a = p['asin']; lj = eio((u - T + .40) / .18); cam = (1, 540, 960, 540, 960); im = (kosong('bg_kamar', (1.6, 540, 900, 540, 960)) * .22).astype(np.uint8); s = 2.55 + .16 * eio(u / T) + 1.0 * lj; kr = eio((u - a) / .12) * (1 - eio((u - a - .5) / .4))
    buyut(im, cam, (540, 1530 + 230 * lj), s, u, lirik=(0, 2 + 6 * kr), m=max(M.m('buyut'), .85 * lj), sipit=max(0, .30 * (1 - 1.2 * lj) + .55 * kr), rot=.03 * math.sin(u * 2), badan=True); return cahaya(im, u, [(540, 860, 760, 1.06, FOTO), (860, 420, 500, .22, HANGAT)], biru=.66, jenuh=.70, terang=1.06)
# 5. Nenek mengenali ibunya; fotonya ada di dinding
def kaget(u, T, p, M):
    i = p['ibu']; cam, n = bidik(u, T, (0, (1.40, 500, 940), (1.52, 500, 920)), batas=BR); im = kosong('bg_ruang', cam); f = dict(dx=262 - 540, dy=520 - 714, sx=.80, cam=cam); tempel(im, S['foto_buyut'], **f); tempel(im, S['pita'], **f); X, Y, s = 690, 1030, .98; v = keluar(u / .4); tr = 3 * math.sin(u * 12); wx, wy = X + 6 + tr, campur(1390, 1150, v)
    kn = ((wx - X) / s, (wy - Y) / s); orang(im, cam, 'n', (X, Y), s, u, kiri=(-122, 424), tanpa=('kanan',), depan=('kiri',), condong=-.03, kepala=dict(lirik=(-22, 8), m=M.m('tamu_tua'), rot=-.05 + .01 * math.sin(u * 9), melotot=1.14, air=u - i - .3)); q = orang_lengan(im.copy(), cam, 'n', (X, Y), s, u, 'kanan', kn, siku=(None, -1), tkanan=None, condong=-.03)['kanan']
    tangan(im, cam, 'tn', q[:2], .46, -.92, .35, [.12, .10, .14, .22, .3], u, potong=1266); orang_lengan(im, cam, 'n', (X, Y), s, u, 'kanan', kn, siku=(None, -1), tkanan=None, condong=-.03, gl=dict(kanan='tl_n_polos'))
    return cahaya(im, u, [(*layar(cam, 760, 820), 720, 1.12 * lampu(u), HANGAT), (*layar(cam, 236, 640), 260, .30, FOTO)], biru=.66, jenuh=.62, terang=1.05)
# 6. Rara memegang tangannya
def pegang(u, T, p, M):
    d = p['danu']; cam, n = bidik(u, T, (0, (1.20, 530, 1110), (1.30, 520, 1120)), batas=BR); im = kamar(cam, .74); lk = eio((u - d + .2) / .4); X, Y, s = 300, 1190, .90
    buyut(im, cam, (788, 1040), .90, u, lirik=(-24, 12), sipit=.62, rot=-.06, badan=True); orang(im, cam, 'r', (X, Y), s, u, kiri=(-96, 268), kanan=(98, 268), depan=('kiri', 'kanan'), condong=.03, kepala=dict(lirik=(26 - 44 * lk, -8 + 6 * lk), m=M.m('tamu_anak'), alis=.7, rot=.06 - .08 * lk))
    pg = (X + 252, Y + 74 + 2 * math.sin(u * 1.6)); tangan(im, cam, 'tb', pg, .46, -1.36, .55, [.30, .34, .38, .42, .2], u, cermin=-1, potong=1290); lengan_tekuk(im, cam, 'tl_by', (640, 1178), (pg[0] + 6, pg[1] - 2), .88, sisi=1)   # tangannya memegang bahu Rara
    return cahaya(im, u, [(*layar(cam, 420, 900), 780, 1.04 * lampu(u), HANGAT), (*layar(cam, 790, 900), 420, .55, FOTO)], biru=.74, jenuh=.66, terang=1.06)
# 7 & 12. yang meminta minum: terbaring, tangannya keluar dari bawah selimut mengangkat gelas kosong (susunan sama)
def _minta(u, T, p, M, siapa):
    cam, n = bidik(u, T, (0, (1.06, 540, 960), (1.16, 548, 975)), batas=BR); im = kosong('bg_kamar', jaga((1.3, 470, 760, 540, 960), BR)); im = (im * .55).astype(np.uint8); kain = S['bantal']; m = topeng(kotak(-40, layar(cam, 0, 760)[1], 1160, H + 400), .8)[..., None]; im = (im * (1 - m) + pola(kawung(74), '#6b5648', '#8d7560') * 255 / 1.6 * m).astype(np.uint8); tempel(im, S['bantal'], dx=-110, dy=-410, sx=1.02, rot=-.05, cam=cam)
    h = p['haus']; g = eio((u - .10) / .7); tr = 7 * math.sin(u * 6.1); X, Y, r = 420, 1080, -.10
    if siapa == 'buyut': buyut(im, cam, (X, Y), 1.10, u, lirik=(18, -3), m=M.m('buyut'), rot=r, sipit=.46, rupa_='bh', badan=True); tg = 'tbh'
    else: danu(im, cam, (X, Y), 1.10, u, retak=1.0, rot=r, lirik=(18, -3), m=M.m('tamu_pria'), sipit=.62, alis=1.3); tg = 'td'
    gx, gy, gs, ro = 806 + tr, campur(1700, 1500, g) + tr * .6, campur(.86, .96, g), .10 + .03 * math.sin(u * 3.1); wx, wy = gx - 150 * gs * math.cos(ro), gy - 30 * gs + 60 * gs * math.sin(ro); kw = dict(sebar=.25, tekuk=[.16, .14, .18, .30, .10], t=u, gerak=.25); TG.tangan(im, cam, tg, (wx, wy), 1.16 * gs, .52 + ro, jari=(0, 1, 2, 3), **kw)
    gelas(im, cam, (gx, gy), gs, 0, u); TG.tangan(im, cam, tg, (wx, wy), 1.16 * gs, .68 + ro, jari=(4,), telapak=False, pudar=True, **kw)
    s2 = topeng(P(('M', -40, layar(cam, 0, 1500)[1]), ('C', 300, layar(cam, 0, 1410)[1], 640, layar(cam, 0, 1470)[1], 1120, layar(cam, 0, 1560)[1]), ('L', 1120, H + 60), ('L', -40, H + 60), ('Z',)), 1.2)[..., None]; im = (im * (1 - s2) + pola(parang(80), '#5a3a34', '#9a7355') * 255 / 1.6 * s2).astype(np.uint8)
    return im, cam
def minta(u, T, p, M):
    im, cam = _minta(u, T, p, M, 'buyut'); return cahaya(im, u, [(*layar(cam, 420, 860), 800, 1.02 * lampu(u), HANGAT), (*layar(cam, 800, 1450), 460, .42, HANGAT)], biru=.88, jenuh=.34, terang=1.06)
def minta_danu(u, T, p, M):
    im, cam = _minta(u, T, p, M, 'danu'); return cahaya(im, u, [(*layar(cam, 420, 860), 760, .86 * lampu(u, 2), HANGAT), (*layar(cam, 900, 700), 520, .46 * (1 + .12 * halus(u, 12)), (1.05, .95, .80))], biru=.80, jenuh=.62, terang=1.06)
# 8 & 13. punggung di depan TV (susunan sama)
def _main(u, T, p, M, siapa):
    m = p['menang']; cam, n = bidik(u, T, (0, (1.06, 540, 950), (1.18, 540, 930)), batas=BR); im = (kosong('bg_ruang', cam) * .46).astype(np.uint8); g = ruang_tv(im, di(cam, (540, 1000), (540, 830), 1.10), u + 3, siapa == 'buyut'); q = eio((u - m - .15) / .85) if siapa == 'buyut' else 0.0; punggung(im, cam, siapa, u, (540, 1390), 1.0, q, main=1 - q)
    lj = eio((u - T + .34) / .16) if siapa == 'buyut' else 0; w = (1.05, .95, .80) if siapa == 'danu' else FOTO; o = cahaya(im, u, [(g[0], g[1], 560, 1.20 * (1 + .06 * halus(u, 11)), w), (g[0], g[1], 260, .55, w), (900, 1500, 520, .22, HANGAT), (540, 1250, 420, .50 * q, FOTO)], biru=.44, jenuh=.62 if siapa == 'buyut' else .40, terang=1.08)
    if lj > 0: z = np.zeros((H, W, 3), np.uint8); z[:] = (18, 15, 14); xy, sk = (540, campur(1290, 1640, lj)), campur(1.3, 3.0, lj); kb = di((1, 540, 960, 540, 960), (540, 1062), xy, sk / .98); [tempel(z, S[n_], cam=kb) for n_ in ('bp2_badan', 'bp2_lki', 'bp2_lka')]; buyut(z, (1, 540, 960, 540, 960), xy, sk, u, m=.75 * lj, sipit=0, belakang='belah'); z = cahaya(z, u, [(540, 840, 900, 1.08, FOTO)], biru=.62, jenuh=.70, terang=1.05); k = min(1, 5 * lj); o = cv2.addWeighted(z, k, o, 1 - k, 0)
    return o
def main_danu(u, T, p, M): return _main(u, T, p, M, 'danu')
def main_buyut(u, T, p, M): return _main(u, T, p, M, 'buyut')
# 9. sampai pagi: tangannya sudah turun, gelasnya masih kosong
def sampai_pagi(u, T, p, M):
    q = eio((u - .3) / max(.6, T - .9)); cam, _ = bidik(u, T, (0, (1.20, 520, 1010), (1.32, 520, 1040)), batas=BR); im = kosong('bg_kamar', cam); tempel(im, S['jendela_pagi'], cam=cam, alpha=q); m = topeng(kotak(-40, layar(cam, 0, 1240)[1], 1160, H), .8)[..., None]; im = (im * (1 - m) + pola(kawung(74), '#6b5648', '#8d7560') * 255 / 1.6 * m).astype(np.uint8)
    gelas(im, cam, (790, 1380), .62, 0, u); d = eio((u - .2) / 1.0); telapak(im, cam, 'tbh', (campur(330, 250, d), campur(1500, 1600, d)), 1.05, campur(.45, 1.32, d), [campur(.2, .42, d)] * 4 + [.3], u, lengan_='bh', gerak=1 - d); return cahaya(im, u, [(*layar(cam, 200, 640), 1100, .16 + .80 * q, PAGI), (*layar(cam, 820, 900), 620, .50 * (1 - q), DINGIN)], biru=.62 + .62 * q, jenuh=.36, terang=1.05)
# 10. Rara memberi air yang tidak asin; retakannya hilang
def tidak_asin(u, T, p, M):
    y = p['yang']; cam, n = bidik(u, T, (0, (1.30, 520, 1090), (1.40, 520, 1080)), (y - .05, (1.36, 560, 960), (1.52, 560, 950)), batas=BR); im = kamar(cam, .80)
    if n == 0:
        X, Y, s = 470, 1040, 1.02; v = keluar((u + .1) / .5); wx, wy = campur(620, 678, v), campur(1374, 1350, v); gx, gy = wx + 36, wy - 116; orang(im, cam, 'r', (X, Y), s, u, kiri=(-96, 268), kanan=((wx - X) / s, (wy - Y) / s), tkanan=None, depan=('kiri', 'kanan'), condong=.03, kepala=dict(lirik=(18, -6), m=M.m('tamu_anak'), alis=.8, rot=.05, senyum=True))
        pegang_gelas(im, cam, 'tr', (gx + 30, gy + 110), .60, .86, u, rot=.75, ukur=.80, potong=1250); L = [(*layar(cam, 620, 860), 820, 1.12 * lampu(u), HANGAT)]
    else:
        q = eio((u - y) / 1.0); buyut(im, cam, (560, 1120), 1.36, u, lirik=(-10, 12 - 8 * q), sipit=.55 + .25 * q, retak=1 - q, senyum=q > .55, m=.22 * (1 - eio((u - y - .3) / .3)), rot=-.03, badan=True); gy = campur(1400, 1560, eio((u - y - .3) / .5)); pegang_gelas(im, cam, 'tb', (560, gy), .80, .70 - .30 * q, u, rot=.05, ukur=1.02, lengan_=lambda: lengan(im, cam, 'by', (560 - 120 - .54 * 66, gy - 22 + .84 * 66), .84, .57)); L = [(*layar(cam, 760, 820), 820, .92 + .22 * q, HANGAT), (*layar(cam, 540, 900), 520, .50 - .2 * q, FOTO)]
    return cahaya(im, u, L, biru=.76, jenuh=.68, terang=1.06)
# 11. besoknya: badannya tidak bisa bangun
def kaku(u, T, p, M):
    b = p['badan']; cam, n = bidik(u, T, (0, (1.16, 540, 1000), (1.24, 540, 1000)), (b - .10, (1.62, 540, 900), (1.86, 540, 890)), batas=BR); im = (kosong('bg_kolong', cam) * 0).astype(np.uint8); im[:] = (np.clip(pola(kawung(84), '#4f4a42', '#655d50') * 255 / 1.6, 0, 255)).astype(np.uint8); im = cv2.warpAffine(im, np.float32([[cam[0], 0, 540 - cam[1] * cam[0]], [0, cam[0], 960 - cam[2] * cam[0]]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    tempel(im, S['bantal'], dx=0, dy=-360, sx=1.10, cam=cam); lr = 24 * math.sin(u * (3.1 + 1.2 * n)); danu(im, cam, (540, 1090), 1.12, u, retak=eio((u - b) / 1.0), lirik=(lr, 4), sipit=.15, alis=1.2, m=0); a = layar(cam, 0, 1330)[1]; s2 = topeng(P(('M', -40, a + 30), ('C', 300, a - 34, 780, a - 34, 1120, a + 30), ('L', 1120, H + 60), ('L', -40, H + 60), ('Z',)), 1.2)[..., None]; im = (im * (1 - s2) + pola(parang(80), '#5a3a34', '#9a7355') * 255 / 1.6 * s2).astype(np.uint8)
    return cahaya(im, u, [(*layar(cam, 540, 840), 760, .98 * lampu(u, 2), HANGAT), (*layar(cam, 900, 500), 520, .30, DINGIN)], biru=.72, jenuh=.62, terang=1.06)
# 14. Ratih di meja radio; gelas di sampingnya tinggal setengah
def radio(u, T, p, M):
    isi = main_buyut(max(.1, p.get('_t', 2.2)) - .4, 9, dict(menang=.2), M); KAM.clear(); im = panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8)); e = eio((u / 1.2 - .45) / .5)
    if e > .02:                                                 # gelas di samping mikrofon: airnya turun sendiri selagi Ratih bertanya
        q = im.copy(); c = (1, 540, 960, 540, 960); gelas(q, c, (404, 1788), .50, .80 - .46 * eio((u - 1.6) / max(1.2, T - 3.4)), u); im = cv2.addWeighted(q, e, im, 1 - e, 0)
    return im
ADEGAN = dict(awal=awal, pagi=pagi, tabur=tabur, teguk=teguk, asin=asin, kaget=kaget, pegang=pegang, minta=minta, main_danu=main_danu, sampai_pagi=sampai_pagi, tidak_asin=tidak_asin, kaku=kaku, minta_danu=minta_danu, main_buyut=main_buyut, radio=radio)
def sampul():                                                   # wajah & tulisan di dalam petak 3:4 Instagram (y 240-1680)
    cam = (1, 540, 960, 540, 960); im = kosong('bg_kamar', (1.55, 430, 880, 540, 1010)); im = (im * .72).astype(np.uint8); buyut(im, cam, (540, 1360), 1.42, .9, lirik=(0, -12), m=.36, sipit=.32, badan=True); meja_kamar(im, cam, 1610); gelas(im, cam, (540, 1700), 1.02, .72, .9)
    return cahaya(im, .9, [(900, 860, 940, 1.06, HANGAT), (540, 1000, 620, .66, FOTO)], biru=.80, jenuh=.76, terang=1.12)
SAMPUL = dict(teks=('SIAPA YANG', 'HAUS?'), y=396)
