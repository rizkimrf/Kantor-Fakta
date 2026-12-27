"""CERITA 18 'Titip Dulu Ya' (Palembang 1998). Susunan 'janji' (Om Toni berdiri di kiri, Kakek duduk di bangku menerima kardus) = susunan 'balas' (Kakek berdiri di kiri, Om Toni duduk di bangku memeluk kardus): SAMA, orangnya bertukar.
Denah: TERAS = jendela kiri, pintu kanan. KALI = air dan rumah seberang. KAMAR = ranjang kiri, tikar tengah. PASAR = los tertutup, bangku penjaga kanan depan.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from titip import *
BR = (0, 0, W, H); XB, XD, SO = 330, 762, .84; YD = duduk_y(SO); YB = berdiri('om', SO)
def _malam(cam, u, *L): return [(*layar(cam, 540, 420), 620 * cam[0] ** .5, .40 * lampu(u), HANGAT), (*layar(cam, 200, 1300), 640, .30, DINGIN), *L]
# 1a. detik 0: Kakek memeluk kardus, rafia merah melilit kedua tangannya
def awal(u, T, p, M):
    cam = jaga((1.0 + .022 * u, 540, 960, 540, 960), BR); im = (kamar18(jaga((1.5, 540, 800, 540, 960), BR), u) * .74).astype(np.uint8); peluk(im, cam, 'jh', (540, 1090), 1.42, u, True, kepala=dict(lirik=(3 * math.sin(u * 1.3), 5), sipit=.16 + kedip(u + .6, 0, 2.2), alis=1.2, rot=.02 * math.sin(u * 1.6)), kaki=None); return cahaya(im, u, [(540, 800, 720, .98, FOTO), (540, 1560, 580, .80, HANGAT), (140, 420, 560, .30, DINGIN)], biru=.96, jenuh=.86, terang=1.14)
# 1b. kardusnya duduk manis di teras
def teras18(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.62, 560, 1310), (1.74, 550, 1322)), batas=BR); im = kosong('tp_latar', cam); kardus(im, cam, (540, 1530), .80, .012 * math.sin(u * 9) * math.exp(-2 * u)); return cahaya(im, u, [(*layar(cam, 560, 1380), 720, 1.02 * lampu(u), HANGAT), (120, 300, 520, .40, DINGIN)], biru=.96, jenuh=.74, terang=1.14)
# 1c. Rara menunjuk kardus, Om Toni melihat ke arah lain
def tanya(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.06, 540, 990), (1.12, 540, 990)), batas=BR); im = kosong('tp_latar', cam); orang(im, cam, 'om', (850, berdiri('om', .82)), .82, u + 1, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(campur(-20, 20, eio((u - .5) / .3)), 6), m=0, alis=.2, sipit=.68, rot=.02)); h = orang(im, cam, 'r', (230, berdiri('r', .96)), .96, u, kiri=(-98, 262), kanan=(204, 176 + 3 * math.sin(u * 3)), tkanan=None, depan=('kiri', 'kanan'), kepala=dict(lirik=(26, 4), m=M.m('tamu_anak'), alis=.9, rot=.05)); hx, hy, r = h['kanan']; TG.tangan(im, cam, 'tr', (hx, hy), .34, r + math.pi, .3, [.0, .95, 1.0, 1.0, .8], u, potong=1266); kardus(im, cam, (548, 1685), .64)
    return cahaya(im, u, [(*layar(cam, 540, 700), 460, .60, HANGAT), (*layar(cam, 300, 950), 640, .92 * lampu(u), HANGAT), (*layar(cam, 850, 760), 560, .86, HANGAT)], biru=.98, jenuh=.72, terang=1.14)
# 2. "Salah lihat kamu. Buang lagi."
def salah(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.62, 742, 720), (1.70, 742, 712)), batas=BR); im = kosong('tp_latar', cam); orang(im, cam, 'om', (800, berdiri('om', .84)), .84, u, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(-20, 6), m=M.m('tamu_pria'), alis=.1, sipit=.70, rot=-.02)); return cahaya(im, u, [(*layar(cam, 800, 700), 780, 1.0 * lampu(u), HANGAT), (*layar(cam, 260, 700), 420, .40, DINGIN)], biru=.94, jenuh=.72, terang=1.12)
def buang(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.40, 620, 860), (1.48, 610, 860)), batas=BR); im = kosong('tp_latar', cam); peluk(im, cam, 'om', (620 - 26 * u, berdiri('om', .84) + 5 * abs(math.sin(u * 5))), .84, u, kepala=dict(lirik=(-16, 8), m=M.m('tamu_pria'), alis=.1, sipit=.62, rot=-.03)); return cahaya(im, u, [(*layar(cam, 620, 800), 800, 1.0 * lampu(u), HANGAT), (*layar(cam, 150, 700), 420, .40, DINGIN)], biru=.94, jenuh=.72, terang=1.12)
# 3. dibuang ke kali, balik; dibuang lagi, balik
def _kali(u, T, z0, z1, x0, vx):
    cam, _ = bidik(u, T, (0, (z0, 540, 830), (z1, 540, 842)), batas=BR); im = kali(cam, u); x = x0 + vx * u; b = 12 * math.sin(u * 2.6); lp = im.copy(); kardus(lp, cam, (x, 930 + b), .74, .10 * math.sin(u * 1.9) - .06); y = int(layar(cam, x, 884 + b * .4)[1]); im[:y] = lp[:y]; a = None
    [tempel(im, S['genang18'], dx=x - 540, dy=890 + j * 13 - 960, sx=.9 + .28 * j + .1 * math.sin(u * 3 + j), sy=.5, cam=cam, alpha=.8 - .22 * j) for j in range(3)]; return cahaya(im, u, [(*layar(cam, 780, 300), 620, .72, DINGIN), (*layar(cam, x, 850), 520, .86, FOTO), (540, 1700, 700, .30, DINGIN)], biru=1.05, jenuh=.80, terang=1.26)
def kali1(u, T, p, M): return _kali(u, T, 1.30, 1.42, 470, 60)
def kali2(u, T, p, M): return _kali(u, T, 1.36, 1.52, 640, -70)
def balik_teras(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.66, 560, 1318), (1.84, 550, 1338)), batas=BR); im = kosong('tp_latar', cam); tempel(im, S['basah'], dx=0, dy=1540 - 960, sx=1.0, cam=cam, alpha=.8); kardus(im, cam, (540, 1530), .80); return cahaya(im, u, [(*layar(cam, 560, 1380), 640, .86 * lampu(u, 2), HANGAT), (120, 300, 520, .46, DINGIN)], biru=1.0, jenuh=.70, terang=1.14)
def balik_kamar(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.70, 580, 1340), (1.92, 580, 1360)), batas=BR); im = kamar18(cam, u); tempel(im, S['basah'], dx=40, dy=1560 - 960, sx=1.0, cam=cam, alpha=.6); kardus(im, cam, (580, 1550), .80); q = eio((u - .7) / .7)
    if q > .02:
        lp = im.copy(); [TG.tangan(lp, cam, 'tw', (580 + sg * 220, 1342), .44, -sg * 2.05, .3, [.30, .34, .40, .46, .2], u, cermin=sg, gerak=.4) for sg in (-1, 1)]; im = cv2.addWeighted(lp, q, im, 1 - q, 0)
    return cahaya(im, u, [(*layar(cam, 580, 1420), 640, .94 * lampu(u, 2), HANGAT), (180, 240, 560, .46, DINGIN)], biru=1.05, jenuh=.72, terang=1.18)
# 4. "Punyamu." -> menerkam
def punyamu(u, T, p, M):
    lj = eio((u - T + .40) / .18); cam = (1, 540, 960, 540, 960); im = (kamar18(jaga((1.6, 540, 760, 540, 960), BR), u) * (.72 - .5 * lj)).astype(np.uint8); s = 1.60 + .08 * eio(u / T) + 1.20 * lj; peluk(im, cam, 'jh', (540, 1190 + 370 * lj), s, u, True, kepala=dict(lirik=(0, 4), sipit=campur(.24, 0, lj), alis=1.0 + .4 * lj, m=max(M.m('kakek'), .95 * lj), rot=.04 * (1 - lj)), kaki=None); return cahaya(im, u, [(540, 880, 820, 1.08, FOTO), (540, 1650, 520, .60, HANGAT), (180, 300, 560, .34, DINGIN)], biru=.88, jenuh=.80, terang=1.14)
# 5. Rara mengenalinya
def kenal(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.18, 545, 960), (1.25, 545, 950)), batas=BR); im = kamar18(cam, u); peluk(im, cam, 'jh', (330, berdiri('om', .84)), .84, u, True, kepala=dict(lirik=(18, 10), sipit=.34, alis=1.2, rot=.04)); orang(im, cam, 'r', (780, berdiri('r', .96)), .96, u, kiri=(-168, 104 + 4 * math.sin(u * 2)), kanan=(98, 262), tkiri='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(campur(-26, -28, eio(u)), campur(-10, 10, eio((u - p['kok']) / .4))), m=M.m('tamu_anak'), alis=.9, rot=-.07)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 780, 960), 600, .96 * lampu(u), HANGAT), (*layar(cam, 330, 760), 560, .72, FOTO)), biru=.96, jenuh=.78, terang=1.18)
# 6. "Takut hilang, Nak. Kakek jagain terus."
def takut(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.62, 334, 660), (1.74, 334, 650)), batas=BR); im = kamar18(cam, u); peluk(im, cam, 'jh', (330, berdiri('om', .84)), .84, u, True, kepala=dict(lirik=(14, 6), m=M.m('kakek'), sipit=.42, alis=1.4, rot=.04 + .02 * math.sin(u * 1.6))); return cahaya(im, u, [(*layar(cam, 334, 600), 760, 1.02, FOTO), (900, 1540, 620, .36, HANGAT)], biru=.92, jenuh=.76, terang=1.18)
def ikatan(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.5, 330, 1010), (2.8, 330, 1012)), batas=BR); im = kamar18(cam, u); peluk(im, cam, 'jh', (330, berdiri('om', .84)), .84, u, True, tarik=-3 * eio((u % 1.4) / .5) * (1 - eio((u % 1.4 - .6) / .5)), kepala=dict(lirik=(0, 14))); return cahaya(im, u, [(*layar(cam, 330, 980), 760, .98 * lampu(u), HANGAT), (540, 300, 560, .40, FOTO)], biru=.94, jenuh=.84, terang=1.14)
# 7. dulu: menunggu di bangku pasar, sore lalu malam
LAMA = dict(biru=.80, jenuh=.52, terang=1.14)
def tunggu(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.18, 600, 950), (1.25, 612, 945)), batas=BR); im = pasar18(cam, u, False); peluk(im, cam, 'jp', (XD, YD), SO, u, dudukkan=True, kepala=dict(lirik=(campur(-22, 18, eio((u - .8) / .4)), 2), sipit=.30, alis=.9, rot=.03 * math.sin(u * 1.1))); return cahaya(im, u, [(*layar(cam, 300, 500), 760, .70, (1.0, .72, .42)), (*layar(cam, XD, 840), 720, .90, HANGAT)], **LAMA)
def tunggu_malam(u, T, p, M):
    q = eio((u - .5) / .8); cam, _ = bidik(u, T, (0, (1.34, 640, 930), (1.52, 670, 915)), batas=BR); im = pasar18(cam, u); peluk(im, cam, 'jp', (XD, YD), SO, u, dudukkan=True, kepala=dict(lirik=(-14, 12), sipit=campur(.40, .66, q), alis=1.3, rot=campur(.02, .10, q))); return cahaya(im, u, [(*layar(cam, 540, 330), 560, .80 * lampu(u, 2), HANGAT), (*layar(cam, XD, 860), 620, .62, HANGAT), (120, 1200, 620, .34, DINGIN)], biru=1.0, jenuh=.46, terang=1.12)
# 8 & 12. janji = balas
K1, K2 = ((1.10, 548, 950), (1.16, 548, 945)), ((1.62, 370, 640), (1.72, 372, 632))
def janji(u, T, p, M):
    b = p['sore']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = pasar18(cam, u, False); r = lambda x, y, px, py: ((x - px) / SO, (y - py) / SO); bx, by = 556, 1010
    tokoh18(im, cam, 'jp', (XD, YD), SO, u, True, tanpa=('kiri', 'kanan'), kepala=dict(lirik=(-20, 2 if n == 0 else 2), sipit=.40, alis=1.1, rot=-.04)); orang(im, cam, 'om', (XB, YB), SO, u, tanpa=('kiri', 'kanan'), kepala=dict(m=M.m('tamu_pria'), lirik=((20 if n == 0 else campur(18, -22, eio((u - b - .6) / .3))), 6), sipit=.6, alis=.3, rot=.04))
    tempel(im, S['kd'], dx=bx - 540, dy=by - 960, sx=.55, cam=cam); [orang_lengan(im, cam, 'om', (XB, YB), SO, u, q, r(bx - 98 + d, by + 24 + e, XB, YB)) for q, d, e in (('kiri', -4, 40), ('kanan', 10, -10))]; [orang_lengan(im, cam, 'jp', (XD, YD), SO, u, q, r(bx + 98 + d, by + 30 + e, XD, YD)) for q, d, e in (('kiri', -6, -20), ('kanan', 6, 46))]
    return cahaya(im, u, [(*layar(cam, 300, 500), 760, .60, (1.0, .72, .42)), (*layar(cam, 560, 820), 860, .92, HANGAT)], **LAMA)
def balas(u, T, p, M):
    b = p['sore']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = pasar18(cam, u, False); peluk(im, cam, 'om', (XD, YD), SO, u, True, dudukkan=True, kepala=dict(lirik=(-20, -4), m=0, mulut='bp_murung', sipit=.08, alis=1.5, rot=-.05)); penjaga(im, cam, 'jh', (XB, YB), SO, u, senyum=True, kiri=(-122, 424), kanan=(330, 330), kepala=dict(m=M.m('kakek'), lirik=((20 if n == 0 else campur(18, 0, eio((u - b - .6) / .35))), 5), sipit=.30, alis=.4, rot=.04))
    return cahaya(im, u, [(*layar(cam, XB, 700), 560 * cam[0] ** .5, .84, FOTO), (*layar(cam, XD, 860), 520 * cam[0] ** .5, .66, HANGAT)], biru=.96, jenuh=.76, terang=1.14)
# 9. "Kek, sudah Rara terima. Kakek pulang, ya."
def terima(u, T, p, M):
    q = eio((u - .15) / .8); cam, _ = bidik(u, T, (0, (1.12, 565, 960), (1.18, 568, 955)), batas=BR); im = kamar18(cam, u); y = berdiri('om', .84); s = .96; yr = berdiri('r', s); XR = 790
    bx, by = campur(460, 560, q), campur(y + 300 * .84, y + 330 * .84, q); f = lambda x, y_, px, py, k: ((x - px) / k, (y_ - py) / k)
    penjaga(im, cam, 'jh', (330, y), .84, u, tanpa=('kiri', 'kanan'), kepala=dict(lirik=(16, 12), sipit=.36, alis=1.1, rot=.04)); orang(im, cam, 'r', (XR, yr), s, u, tanpa=('kiri', 'kanan'), kepala=dict(lirik=(-28, campur(8, -6, eio((u - 1.0) / .4))), m=M.m('tamu_anak'), alis=.7, rot=-.05)); tempel(im, S['kd_polos'], dx=bx - 540, dy=by - 960, sx=.55, cam=cam)
    [orang_lengan(im, cam, 'jh', (330, y), .84, u, a, f(bx - 60 + d, by + e, 330, y, .84)) for a, d, e in (('kiri', -40, 24), ('kanan', 0, -20))]; [orang_lengan(im, cam, 'r', (XR, yr), s, u, a, f(bx + 104 + d, by + e, XR, yr, s)) for a, d, e in (('kiri', 0, -20), ('kanan', 10, 44))]
    j = max(0, u - .35); tempel(im, S['rf_lepas'], dx=bx - 70 - 540, dy=by + 10 + min(1500 * j * j, 500) - 960, rot=1.6 * min(j, .577), sx=.62, cam=cam); return cahaya(im, u, _malam(cam, u, (*layar(cam, 790, 960), 620, 1.0 * lampu(u), HANGAT), (*layar(cam, 330, 760), 520, .60, FOTO)), biru=.96, jenuh=.78, terang=1.18)
def lega(u, T, p, M):
    w = eio((u - .15) / .5); cam, _ = bidik(u, T, (0, (1.52, 340, 760), (1.62, 340, 752)), batas=BR); im = kamar18(cam, u); penjaga(im, cam, 'jh', (330, berdiri('om', .84)), .84, u, senyum=w > .5, kiri=(-46, 250), kanan=(46, 246), kepala=dict(lirik=(campur(6, 14, w), campur(16, 4, w)), sipit=campur(.34, .55, w), alis=.8, rot=.03)); return cahaya(im, u, [(*layar(cam, 334, 680), 760, 1.04, FOTO), (*layar(cam, 334, 1000), 460, .60 * lampu(u), HANGAT)], biru=.92, jenuh=.78, terang=1.18)
# 10. paginya: Om Toni di bangku pasar
def pagi(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.10, 580, 960), (1.24, 640, 930)), batas=BR); im = pasar18(cam, u, False); peluk(im, cam, 'om', (XD, YD), SO, u, True, dudukkan=True, kepala=dict(lirik=(campur(-22, 0, eio((u - 1.0) / .4)), campur(0, 14, eio((u - 1.0) / .4))), m=0, mulut='bp_murung', sipit=.12, alis=1.4, rot=.02)); return cahaya(im, u, [(*layar(cam, 200, 480), 800, .74, PAGI), (*layar(cam, XD, 840), 720, .86, HANGAT)], biru=1.02, jenuh=.74, terang=1.12)
def lekat(u, T, p, M):
    g = max(0, math.sin(u * 5.2)); cam, _ = bidik(u, T, (0, (2.4, XD - 40, YD + 345), (2.6, XD - 40, YD + 340)), batas=BR); im = pasar18(cam, u, False); peluk(im, cam, 'om', (XD, YD), SO, u, True, tarik=16 * g, dudukkan=True, kepala=dict(lirik=(0, 16), mulut='bp_murung')); return cahaya(im, u, [(540, 960, 800, .98, HANGAT), (140, 300, 620, .5, PAGI)], biru=1.0, jenuh=.80, terang=1.12)
# 11. "Kek, ambil! Saya mau pulang!"
def minta(u, T, p, M):
    cam, _ = bidik(u, T, (0, *K1), batas=BR); im = pasar18(cam, u, False); v = eio((u - .5) / .7)
    if v > .02: lp = im.copy(); penjaga(lp, cam, 'jh', (XB, YB), SO, u, kiri=(-122, 424), kanan=(122, 424), kepala=dict(lirik=(18, 6), sipit=.34, alis=.6, m=0, rot=.02)); im = cv2.addWeighted(lp, v, im, 1 - v, 0)
    peluk(im, cam, 'om', (XD, YD), SO, u, True, tarik=10 * max(0, math.sin(u * 7)), dudukkan=True, kepala=dict(lirik=(-22, -6), m=M.m('tamu_pria'), mulut='bp_murung', sipit=.04, alis=1.6, rot=-.04)); return cahaya(im, u, [(*layar(cam, 200, 480), 760, .56, PAGI), (*layar(cam, XD, 840), 620, .84, HANGAT), (*layar(cam, XB, 700), 480, .38 * v, FOTO)], biru=1.0, jenuh=.76, terang=1.12)
# 13. Ratih
def radio(u, T, p, M):
    c = (1.18, 640, 930, 540, 960); isi = pasar18(c, u); peluk(isi, c, 'jh', (XD - 60, YD), SO, u, True, dudukkan=True, kepala=dict(lirik=(-6, 6), sipit=.24 + kedip(u, 1, 2.4), alis=1.2, m=0, rot=.02)); isi = cahaya(isi, u, [(*layar(c, 540, 330), 560, .90, HANGAT), (*layar(c, 700, 780), 640, .84, FOTO), (*layar(c, 700, 1080), 460, .60, HANGAT)], biru=.96, jenuh=.80, terang=1.14); KAM.clear(); return panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8), redup=.92 - .30 * eio((u - T + 2.25) / .55))
ADEGAN = dict(awal=awal, teras=teras18, tanya=tanya, salah=salah, buang=buang, kali1=kali1, balik_teras=balik_teras, kali2=kali2, balik_kamar=balik_kamar, punyamu=punyamu, kenal=kenal, takut=takut, ikatan=ikatan, tunggu=tunggu, tunggu_malam=tunggu_malam, janji=janji, terima=terima, lega=lega, pagi=pagi, lekat=lekat, minta=minta, balas=balas, radio=radio)
def sampul():
    cam = (1.0, 540, 960, 540, 960); im = (kamar18(jaga((1.5, 540, 800, 540, 960), BR), 1.6) * .80).astype(np.uint8); peluk(im, cam, 'jh', (540, 1290), 1.30, 1.6, True, kepala=dict(lirik=(0, 4), sipit=.12, alis=1.2, rot=.02), kaki=None); return cahaya(im, 1.6, [(540, 1040, 760, 1.0, FOTO), (540, 1720, 560, .80, HANGAT), (140, 420, 620, .40, DINGIN)], biru=.98, jenuh=.90, terang=1.16)
SAMPUL = dict(teks=('SUDAH DIBUANG', 'BALIK LAGI'), y=392)
