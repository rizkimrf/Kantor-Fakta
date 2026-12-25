"""CERITA 9 'Boros' (Pekanbaru 1998). Tangan Kakek di sakelar (baris 6) = tangan kecil Abang di sakelar (baris 10): susunan SAMA.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from boros import *
BR = (0, 0, W, H); MALAM = dict(biru=.80, jenuh=.62, terang=1.06)
# 1a. detik 0: Abang memegang bohlam yang menyala, kabelnya putus
def awal(u, T, p, M):
    cam = jaga((1.0 + .02 * u, 540, 960, 540, 960), BR); im = np.zeros((H, W, 3), np.uint8); tempel(im, S['luar'], cam=cam); im = (im * .80).astype(np.uint8); tempel(im, S['sm_tiang'], cam=cam); tempel(im, S['kabel_atas'], dx=880 - 540, dy=130 - 200, sx=.92, rot=.03 * halus(u, 1.1, 2), cam=cam); tempel(im, S['sm_dalam'], cam=cam)
    s = 1.52; xy = (540, 1062); g = 2.2 * halus(u, 2.1, 4); abang(im, cam, xy, s, u, kepala=False); [abang_lengan(im, cam, xy, s, k, (k * 72, (1322 + g - xy[1]) / s + 12)) for k in (-1, 1)]   # lengan berbaju yang sama dengan adegan lain
    tempel(im, S['sm_depan'], cam=cam); abang(im, cam, xy, s, u, badan=False, lirik=(0, 4), alis=.4, m=0); bohlam_putus(im, cam, (540, 1322 + g), 1.04, u); tempel(im, S['ab_jari'], dx=0, dy=22 + g, sx=1.12, cam=cam); tetes(im, cam, u + .55, ((258, 716, .10, 330), (823, 706, 1.05, 360)), 1.0)
    n = 1 + .05 * halus(u, 13, 1); o = cahaya(im, u, [(540, 1230, 520, .62 * n, FOTO), (540, 1230, 250, .20 * n, HANGAT), (540, 1640, 560, .42, HANGAT), (180, 300, 700, .34, DINGIN), (900, 330, 420, .34, DINGIN)], biru=.86, jenuh=.74, terang=1.33); return silau(o, 540, 1190, 250, .60 * n)
def _titik(im, cam, x, y, s, k, u): o = silau(im, *layar(cam, x, y - 70 * s), 210 * s * cam[0] + 40, k * (1 + .06 * halus(u, 12))); return o
# 1b. Rara di jendela dapur; kabel yang sudah dipotong tergantung di depan
def kabel(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.50, 390, 948), (1.60, 392, 942)), batas=BR); im = (kosong('bg_kamar', cam) * .80).astype(np.uint8); q = eio((u - .5) / .3); orang(im, cam, 'r', (404, 1080), .98, u + 2.2, kiri=(-96, 268), kanan=(campur(110, 214, q), campur(250, -40, q)), tkanan='buka' if q > .3 else 'bulat', depan=('kiri', 'kanan'), condong=.02, kepala=dict(lirik=(-26 + 52 * q, -14 + 10 * q), m=M.m('tamu_anak'), alis=.9, rot=-.05 + .10 * q))
    tempel(im, S['kabel_atas'], dx=640 - 540, dy=10 - 200, sx=2.4, rot=.06 * math.sin(u * 2.3), cam=cam); o = cahaya(im, u, [(*layar(cam, 760, 800), 860, .98 * lampu(u), HANGAT), (*layar(cam, 150, 560), 300, .50, FOTO)], biru=.70, jenuh=.66, terang=1.06); return _titik(o, cam, 148, 590, .24, .85, u)   # cahayanya terlihat DI DALAM kaca jendela
# 2. Kakek: tang di tangan, kabel di ujungnya
def potong(u, T, p, M):
    b = p['boros']; cam, _ = bidik(u, T, (0, (1.34, 520, 1000), (1.46, 520, 985)), batas=BR); im = (kosong('bg_ruang', cam) * .86).astype(np.uint8); X, Y, s = 470, 1000, .98; v = keluar(u / .4); wx, wy = campur(720, 700, v), campur(1380, 1130, v) + 3 * math.sin(u * 2); tempel(im, S['tang'], dx=wx - 540 + 22, dy=wy - 1060 - 60, sx=.86, rot=.30, cam=cam); tempel(im, S['kabel_atas'], dx=wx - 540 + 84, dy=wy - 200 - 236, sx=.9, rot=.10 * math.sin(u * 3), cam=cam)
    orang(im, cam, 'kk', (X, Y), s, u, kiri=(-122, 424), kanan=((wx - X) / s, (wy - Y) / s), depan=('kiri', 'kanan'), condong=.02, kepala=dict(lirik=(20 - 38 * eio((u - b + .1) / .3), 4), m=M.m('kakek'), alis=-1.1, sipit=.95, rot=.03)); return cahaya(im, u, [(*layar(cam, 720, 760), 880, 1.10 * lampu(u), HANGAT)], biru=.68, jenuh=.62, terang=1.06)
# 3. malam pertama di sumur, malam kedua di jendela
def dua_malam(u, T, p, M):
    k = p['kedua']; cam, n = bidik(u, T, (0, (1.05, 540, 900), (1.16, 548, 880)), (k - .12, (1.18, 520, 960), (1.34, 480, 1010)), batas=BR); q = np.zeros((H, W, 3), np.uint8); z = di(cam, (540, 960), (540, 820), .62) if n == 0 else cam; tempel(q, S['luar'], cam=cam); q = (q * (1.0 if n == 0 else .72)).astype(np.uint8)
    tempel(q, S['sm_dalam'], cam=di(cam, (540, 1440), (724, 1150), .36)); tempel(q, S['sm_depan'], cam=di(cam, (540, 1440), (724, 1150), .36))   # sumurnya tetap ada di malam kedua, gelap
    if n: q = (q * .80).astype(np.uint8); w = eio((u - k) / .9); ab = (campur(300, 372, w), 1110); lp = q.copy(); abang(lp, cam, ab, .84, u, m=0); abang_bohlam(lp, cam, ab, .84, u, (0, 214)); q = cv2.addWeighted(lp, .40 + .50 * w, q, .60 - .50 * w, 0)
    tempel(q, S['jendela_dalam'], cam=cam); L = [(*layar(cam, 724, 1040), 300, 1.05, HANGAT), (*layar(cam, 540, 700), 900, .80, DINGIN)] if n == 0 else [(*layar(cam, 340, 1180), 420, .95, HANGAT), (*layar(cam, 640, 600), 900, .62, DINGIN)]
    o = cahaya(q, u, L, biru=.92, jenuh=.62, terang=1.06); return _titik(o, cam, 724, 1062, .38, .95, u) if n == 0 else _titik(o, cam, campur(300, 372, eio((u - k) / .9)), 1262, .62, .85, u)
# 4. "Dik... gelap."
def dik(u, T, p, M):
    d = p['dik']; lj = eio((u - T + .38) / .18); cam = (1, 540, 960, 540, 960); im = np.zeros((H, W, 3), np.uint8); tempel(im, S['luar'], cam=cam); im = (im * .45).astype(np.uint8); s = 2.10 + .12 * eio(u / T) + 1.0 * lj; abang(im, cam, (540, 1340 + 270 * lj), s, u, m=max(M.m('abang'), .8 * lj), alis=.9, lirik=(0, 3)); abang_bohlam(im, cam, (540, 1340 + 270 * lj), s, u, (0, 226), sb=.714)
    n = 1 + .03 * halus(u, 13, 1); o = cahaya(im, u, [(540, 1640, 700, .95 * n, HANGAT), (540, 900, 640, .62, FOTO)], biru=.74, jenuh=.70, terang=1.05); return silau(o, 540, 1644 + 240 * lj, 330, .62 * n * (1 - .6 * lj))
# 5. lebih kecil dari Rara
def tinggi(u, T, p, M):
    k = p['kok']; cam, _ = bidik(u, T, (0, (1.14, 540, 1120), (1.26, 520, 1110)), batas=BR); im = (kosong('bg_kamar', cam) * .78).astype(np.uint8); ax, ay, as_ = 330, 1190, .74; abang_utuh(im, cam, (ax, ay), as_, u, lirik=(10, -4), alis=.5, m=0); bx, by = abang_bohlam(im, cam, (ax, ay), as_, u); X, Y, s = 730, 1010, .98; v = keluar((u - k + .2) / .5); wx, wy = campur(620, 372, v), campur(1330, 806, v)
    orang(im, cam, 'r', (X, Y), s, u, kiri=((wx - X) / s, (wy - Y) / s), kanan=(96, 268), tkiri='buka' if v > .3 else 'bulat', depan=('kanan', 'kiri'), condong=-.03 * v, kepala=dict(lirik=(-26 + 50 * (u < k - .3), 8), m=M.m('tamu_anak'), alis=.8, rot=-.05)); o = cahaya(im, u, [(*layar(cam, 640, 820), 820, .96 * lampu(u), HANGAT), (*layar(cam, 330, 1200), 420, .55, FOTO)], biru=.72, jenuh=.66, terang=1.06); return _titik(o, cam, bx, by - 20, .52, .6, u)
# 6 & 10. sakelar: tangan Kakek mematikan lampu sumur, lalu tangan kecil Abang (susunan sama)
def _tangan_sakelar(im, cam, tg, u, tekan, nyala, s=1.0, wy0=0): sakelar(im, cam, (760, 900), 1.06, nyala); y = 1030 - 60 * eio((u - tekan + .5) / .4) + 46 * (eio((u - tekan) / .10)); TG.tangan(im, cam, tg, (860 + wy0, y + 270), 1.02 * s, -.34, .3, [.04, .82, .92, .96, .60], u, cermin=-1)
def abangmu(u, T, p, M):
    d, m, lm = p['dulu'], p['mati'], p['lampu']; cam, n = bidik(u, T, (0, (1.66, 520, 930), (1.80, 520, 920)), (d - .10, (1.02, 540, 960), (1.10, 548, 955)), (lm - .10, (1.84, 622, 962), (1.96, 616, 958)), (m + .55, (1.34, 540, 1330), (1.50, 540, 1350)), batas=BR)
    if n == 0: im = kosong('bg_ruang', cam); orang(im, cam, 'n', (520, 1020), .98, u, kiri=(-122, 424), kanan=(30, 190), depan=('kiri', 'kanan'), condong=-.02, kepala=dict(lirik=(-14, 12), m=M.m('tamu_tua'), rot=-.05 + .012 * math.sin(u * 8), sipit=None, melotot=.0, air=u + .4) if 0 else dict(lirik=(-14, 12), m=M.m('tamu_tua'), rot=-.05 + .012 * math.sin(u * 8), air=u + .4)); return cahaya(im, u, [(*layar(cam, 700, 780), 760, 1.06 * lampu(u), HANGAT)], biru=.70, jenuh=.62, terang=1.05)
    im = np.zeros((H, W, 3), np.uint8); tempel(im, S['luar'], cam=cam); im = (im * .75).astype(np.uint8); hd = 1 - eio((u - m) / .06); z = di(cam, (540, 1440), (400, 1330), .52)
    if n < 3:
        tempel(im, S['sm_tiang'], cam=di(cam, (540, 960), (400, 1080), .52)); tempel(im, S['sm_dalam'], cam=z); tempel(im, S['sm_depan'], cam=z); x = campur(150, 262, eio((u - d) / 1.8)) - 400 * (n == 2); tempel(im, S['ah_punggung'], cam=di(cam, (540, 1820), (x, 1560), .46), rot=.02 * math.sin(u * 6)); tempel(im, S['ember'], cam=di(cam, (540, 660), (x + 96, 1392), .40), rot=.06 * math.sin(u * 5)); tempel(im, S['bohlam'], cam=di(cam, (540, 960), (430, 930), .5)) if 0 else None
        tempel(im, S['kabel_utuh'], dx=430 - 540, dy=652 - 300, sx=.62, sy=.985, cam=cam); bohlam_putus(im, cam, (430, 1000), .30, u, kabel=False, rot=math.pi, nyala=hd); tempel(im, S['dinding_pintu'], dx=-42, cam=cam); _tangan_sakelar(im, cam, 'tka', u, m, u < m); yk = 1300 - 60 * eio((u - m + .5) / .4) + 46 * eio((u - m) / .10); lengan(im, cam, 'k', (860 + .333 * 215, yk + .943 * 215), .92, -.34)   # lengan baju lurik Kakek: penonton tahu tangan siapa
        o = cahaya(im, u, [(*layar(cam, 420, 1150), 560, 1.10 * hd, HANGAT), (*layar(cam, 820, 1000), 520, .66, HANGAT), (*layar(cam, 300, 900), 900, .55, DINGIN)], biru=1.05, jenuh=.40, terang=1.08); return _titik(o, cam, 430, 1080, .34, .95 * hd, u) if hd > .03 else o
    tempel(im, S['sm_dalam'], cam=cam); tempel(im, S['sm_depan'], cam=cam); tempel(im, S['ember'], dx=770 - 540, dy=1438 - 660, sx=.92, rot=1.42, cam=cam); tempel(im, S['sandal_anak'], dx=352 - 540, dy=1556 - 1020, sx=.80, rot=.05, cam=cam); return cahaya(im, u, [(*layar(cam, 500, 1400), 620, 1.25, DINGIN)], biru=1.20, jenuh=.40, terang=1.16)
# 7. Rara menyalakan semua lampu
LM = ((214, 1240, .0), (866, 1250, .55), (300, 1520, 1.05), (800, 1530, 1.45))
def nyalain(u, T, p, M):
    b = p['biar']; cam, n = bidik(u, T, (0, (1.10, 540, 1080), (1.20, 540, 1090)), (b - .08, (1.24, 540, 1080), (1.40, 540, 1060)), batas=BR); im = (kosong('bg_kamar', cam) * .72).astype(np.uint8); L, sl = [], []; m0 = 0 if n == 0 else -9
    if n == 0: orang(im, cam, 'r', (540, 1010), .96, u, kiri=(-96, 268), kanan=(campur(118, 214, eio((u - .05) / .35)), campur(230, -34, eio((u - .05) / .35)) + 9 * math.sin(u * 3)), tkanan='buka' if u > .2 else 'bulat', depan=('kiri', 'kanan'), kepala=dict(lirik=(24 * math.sin(u * 2.2), 4), m=M.m('tamu_anak'), alis=.6, senyum=True, rot=.03 * math.sin(u * 2)))
    else: v = eio((u - b) / 1.1); abang_utuh(im, cam, (540, 1090), .92, u, manik=campur(1.0, .46, v), senyum=v > .35, alis=.7, m=0, lirik=(6 * math.sin(u), 2)); bl = abang_bohlam(im, cam, (540, 1090), .92, u)
    for x, y, w in LM: k = eio((u - m0 - .15 - w) / .16); tempel(im, S['lampu_meja'], dx=x - 540, dy=y + 150 - 1160, sx=1.0, cam=cam); L.append((*layar(cam, x, y - 60), 430, .72 * k, HANGAT)); sl.append((x, y - 90, k))
    k = eio((u - m0 - .02) / .14); L.append((*layar(cam, 952, 560), 460, .80 * k, HANGAT)); sl.append((952, 560, 1.25 * k))      # lampu besar di ambalan ikut menyala: "semua lampu"
    o = cahaya(im, u, [(*layar(cam, 540, 900), 700, .34 + .30 * (n == 1), HANGAT)] + L, biru=.72, jenuh=.68, terang=1.06)
    for x, y, k in sl: o = silau(o, *layar(cam, x, y), 150 * cam[0], .42 * k) if k > .02 else o
    return o if n == 0 else _titik(o, cam, bl[0], bl[1] - 20, .60, .5, u)
# 8. cuma satu yang gelap
def satu_gelap(u, T, p, M):
    k = p['kakek']; cam, n = bidik(u, T, (0, (1.02, 540, 980), (1.12, 560, 985)), (k - .10, (2.0, 664, 1030), (2.7, 664, 1020)), batas=BR); im = np.zeros((H, W, 3), np.uint8); tempel(im, S['luar'], cam=cam); im = (im * .72).astype(np.uint8); q = [(eio((u - w) / .12) if n == 0 else 1) * (i != 2) for i, w in enumerate((.10, .38, 9, .66, .92))]
    rumah(im, cam, u, q); o = cahaya(im, u, [(*layar(cam, x, y), 260 * cam[0], .62 * a, HANGAT) for (x, y), a in zip(JD, q)] + [(300, 300, 800, .60, DINGIN), (560, 1150, 700, .42, DINGIN)], biru=1.10, jenuh=.66, terang=1.10)
    for (x, y), a in zip(JD, q): o = silau(o, *layar(cam, x, y), 130 * cam[0], .22 * a) if a > .02 else o
    v = eio((u - k - .55) / .5) if n else 0                      # di jendela yang gelap itu, bohlam kecil menyala sendiri
    return silau(o, *layar(cam, 646, 1062), 24 * cam[0], .9 * v * (1 + .1 * halus(u, 13))) if v > .02 else o
# 9. Kakek menekan sakelar berkali-kali
def gelap(u, T, p, M):
    n_ = p['nyalakan']; cam, _ = bidik(u, T, (0, (1.40, 548, 990), (1.56, 552, 980)), batas=BR); im = (kosong('bg_ruang', cam) * .55).astype(np.uint8); X, Y, s = 440, 1010, .98; tk = .5 + .5 * math.sin(u * 13); sakelar(im, cam, (770, 960), .52, tk > .5); wx, wy = 742, 1052 + 16 * tk
    orang(im, cam, 'kk', (X, Y), s, u, kiri=(-122, 424), kanan=((wx - X) / s, (wy - Y) / s), depan=('kiri', 'kanan'), condong=.05, kepala=dict(lirik=(22 - 40 * eio((u - n_ + .3) / .2) * (u < n_ + .4), 2), m=M.m('kakek'), alis=1.4, sipit=.12, rot=.04, mulut='bp_murung')); return cahaya(im, u, [(*layar(cam, 420, 860), 520, .62, DINGIN), (*layar(cam, 780, 900), 360, .30, FOTO)], biru=1.05, jenuh=.40, terang=1.28)
# 10. "Jangan, Kek. Boros."
def jangan(u, T, p, M):
    b = p['boros']; mt = T - .45                                 # sakelarnya baru ditekan sesudah ia bicara: klik, langsung gelap
    cam, _ = bidik(u, T, (0, (1.02, 540, 960), (1.12, 530, 955)), batas=BR); im = (kosong('bg_ruang', cam) * .50).astype(np.uint8); hd = 1 - eio((u - mt) / .05); abang_utuh(im, cam, (300, 1150), 1.12, u, m=M.m('abang'), lirik=(12, -3), alis=.2, senyum=u > b + .5); abang_bohlam(im, cam, (300, 1150), 1.12, u, (0, 303), nyala=hd, satu=True, sb=.82); sakelar(im, cam, (760, 900), 1.06, u < mt); r = .92 - .05 * eio((u - mt + .06) / .1); wx, wy = 614, 1090 - 26 * eio((u - .05) / .4) + 18 * eio((u - mt + .06) / .1); abang_lengan(im, cam, (300, 1150), 1.12, 1, ((wx - 300) / 1.12, (wy - 1150) / 1.12), 0); TG.tangan(im, cam, 'ta', (wx, wy), .66, r, .3, [.04, .82, .92, .96, .60], u, potong=1262)
    n = 1 + .06 * halus(u, 13, 1); o = cahaya(im, u, [(*layar(cam, 300, 1400), 620, 1.05 * n * hd, HANGAT), (*layar(cam, 330, 900), 460, .46 * hd, FOTO), (*layar(cam, 860, 980), 380, .40 * hd + .05, HANGAT)], biru=.70 + .40 * (1 - hd), jenuh=.66 - .30 * (1 - hd), terang=1.05 * (1.62 - .62 * hd)); return _titik(o, cam, 300, 1460, .92, .8 * n * hd, u) if hd > .03 else o
def radio(u, T, p, M): isi = satu_gelap(1.4, 9, dict(kakek=99), M); KAM.clear(); return panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8), redup=.92 - .30 * eio((u - T + 2.25) / .55))   # di kata "mati?" lampunya meredup sekali dan tidak kembali
ADEGAN = dict(awal=awal, kabel=kabel, potong=potong, dua_malam=dua_malam, dik=dik, tinggi=tinggi, abangmu=abangmu, nyalain=nyalain, satu_gelap=satu_gelap, gelap=gelap, jangan=jangan, radio=radio)
def sampul():                                                   # wajah, bohlam & tulisan di dalam petak 3:4 Instagram (y 240-1680)
    cam = (1.2, 540, 800, 540, 960); im = np.zeros((H, W, 3), np.uint8); tempel(im, S['luar'], cam=cam); im = (im * .86).astype(np.uint8); tempel(im, S['sm_tiang'], cam=cam); tempel(im, S['kabel_atas'], dx=880 - 540, dy=130 - 200, sx=.92, rot=.02, cam=cam); tempel(im, S['sm_dalam'], cam=cam)
    xy = (540, 1062); abang(im, cam, xy, 1.52, .9, kepala=False); [abang_lengan(im, cam, xy, 1.52, k, (k * 72, (1322 - xy[1]) / 1.52 + 12)) for k in (-1, 1)]; tempel(im, S['sm_depan'], cam=cam); abang(im, cam, xy, 1.52, .9, badan=False, lirik=(0, 4), alis=.4, m=0); bohlam_putus(im, cam, (540, 1322), 1.04, .9); tempel(im, S['ab_jari'], dx=0, dy=22, sx=1.12, cam=cam)
    o = cahaya(im, .9, [(540, 1476, 700, .74, FOTO), (540, 1476, 300, .22, HANGAT), (540, 900, 560, .30, FOTO), (180, 300, 700, .40, DINGIN), (900, 330, 420, .38, DINGIN)], biru=.86, jenuh=.80, terang=1.10); return silau(o, 540, 1428, 300, .62)
SAMPUL = dict(teks=('JANGAN', 'DIMATIKAN'), y=392)
