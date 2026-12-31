"""CERITA 19 'Sudah Tua, Wajar' (Samarinda 1995), akhir terbuka. Bingkai 'awal' (tangan pucat menyisir rambut Rara, wajah Nenek di belakangnya) = bingkai 'akhir' (tangan yang sama menyisir rambut Bapak, tidak ada siapa-siapa di belakangnya).
Denah: RUANG TENGAH = kursi goyang kiri, foto tengah, Bapak di kursi kanan, jendela kanan. KAMAR = sandaran kayu, weker kanan atas. LORONG = tiga pintu yang sama.
Bapak tidak pernah satu gambar dengan Nenek; yang ada di dekatnya hanya kursi goyang yang bergerak sendiri.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from sisir import *
BR = (0, 0, W, H); C1 = (1.0, 540, 960, 540, 960)
def _malam(cam, u, *L): return [(*layar(cam, 860, 460), 620 * cam[0] ** .5, .46 * lampu(u), HANGAT), (*layar(cam, 160, 380), 620, .34, DINGIN), *L]
def _siang(cam, u, *L): return [(*layar(cam, 880, 560), 820 * cam[0] ** .5, .74, PAGI), (*layar(cam, 300, 900), 760, .60, HANGAT), *L]
def _gerak(u, w=1.9): v = (u % w) / w; return eio(v / .72) if v < .72 else 1 - eio((v - .72) / .28)          # sisir turun pelan, naik cepat
# 1a. detik 0: rambut Rara putih, tangan pucat menyisirnya, wajah Nenek di belakang
def awal(u, T, p, M):
    cam = jaga((1.0 + .022 * u, 540, 960, 540, 960), BR); im = (kamar19(jaga((1.25, 520, 760, 540, 960), BR), u) * .80).astype(np.uint8); q = _gerak(u + .3); nenek19(im, cam, (786, 770), 1.02, u, kaki=1.5, kiri=(8, 306), kanan=(84, 322), kepala=dict(rot=.26, lirik=(-8, 14), melotot=.25))
    with uban(9): rara(im, cam, (520, 1300), 1.42, u, lirik=(campur(0, 26, eio((u - .45) / .3)), -8), alis=1.2, m=M.m('tamu_anak'), rot=-.02)
    tangan_sisir(im, cam, (334, 700 + 84 * q), 1.05, u); return cahaya(im, u, [(540, 900, 820, .92, FOTO), (180, 340, 560, .34, DINGIN), (520, 1640, 560, .60, HANGAT)], biru=.92, jenuh=.84, terang=1.14)
# 1b. paginya: Rara menunjukkan rambutnya, Bapak di balik koran
def tanya(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.10, 560, 1000), (1.16, 560, 995)), batas=BR); im = ruang19(cam, u, 0); bapak19(im, cam, .80, u, 1.0, kepala=dict(lirik=(-4, 16), m=0, mulut='bp_murung', sipit=.6))
    with uban(9): orang(im, cam, 'r', (420, berdiri('r', .92)), .92, u, kiri=(-196, -40 + 4 * math.sin(u * 3)), kanan=(98, 262), depan=('kanan', 'kiri'), tkiri='buka', kepala=dict(lirik=(26, -2), m=M.m('tamu_anak'), alis=1.1, rot=.05))
    return cahaya(im, u, _siang(cam, u, (*layar(cam, 440, 900), 620, .30, HANGAT)), biru=.98, jenuh=.80, terang=1.06)
# 2. jam dua; ada yang menyisir; satu sisiran satu helai putih
def jam(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.46, 640, 720), (1.56, 610, 730)), batas=BR); im = kamar19(cam, u); v = eio((u - .22) / .80); orang(im, cam, 'r', (500, 1030), 1.0, u, kaki=None, depan=(), kepala=dict(lirik=(0, 6), tutup=1.0, m=0, rot=-.03)); bantal.selimut(im, cam, 0)
    tangan_sisir(im, cam, (campur(-40, 392, v), campur(548, 600, v)), .70, u); return cahaya(im, u, [(*layar(cam, 900, 478), 560, 1.0 * lampu(u), HANGAT), (*layar(cam, 470, 800), 640, .62, FOTO), (160, 1500, 640, .40, DINGIN)], biru=1.05, jenuh=.72, terang=1.14)
def nyisir(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.10, 540, 900), (1.22, 520, 880)), batas=BR); im = kamar19(cam, u); q = _gerak(u, 1.7); v = eio((u + .1) / .5); lp = im.copy(); nenek19(lp, cam, (760, 650), .80, u, kiri=(-40, 330), kanan=(44, 340), kepala=dict(rot=.12, lirik=(-12, 14))); im = cv2.addWeighted(lp, .35 + .65 * v, im, .65 - .65 * v, 0)
    with uban(1 if u > T * .55 else 0): orang(im, cam, 'r', (500, 1030), 1.0, u, kaki=None, depan=(), kepala=dict(lirik=(0, 6), tutup=1.0, m=0, rot=-.03))
    bantal.selimut(im, cam, 0); tangan_sisir(im, cam, (398, 604 + 70 * q), .70, u); return cahaya(im, u, _malam(cam, u, (*layar(cam, 560, 760), 660, .80, FOTO)), biru=1.0, jenuh=.72, terang=1.18)
def helai(u, T, p, M):
    a, b = p['satu'], p['putih']; cam, _ = bidik(u, T, (0, (1.02, 540, 960), (1.10, 540, 950)), batas=BR); im = (kamar19(jaga((1.6, 540, 760, 540, 960), BR), u) * .6).astype(np.uint8); n = 1 + (u > a) + (u > campur(a, b, .5)) + (u > b); q = _gerak(u + .2, max(.6, b - a) * 1.0)
    with uban(min(UN, n)): rara(im, cam, (560, 1480), 1.95, u, lirik=(0, 8), tutup=campur(1, 0, eio((u - b) / .25)), m=0, alis=.8)
    tangan_sisir(im, cam, (300, 640 + 130 * q), 1.25, u); return cahaya(im, u, [(520, 780, 860, .96, FOTO), (900, 1500, 620, .50, HANGAT), (140, 260, 560, .34, DINGIN)], biru=.94, jenuh=.80, terang=1.16)
# 3. "Ini rumah siapa, Nak?" -> menerkam
def siapa(u, T, p, M):
    lj = eio((u - T + .42) / .18); im = (kamar19(jaga((1.6, 540, 760, 540, 960), BR), u) * (.62 - .45 * lj)).astype(np.uint8); s = 1.75 + .10 * eio(u / T) + 1.30 * lj; nenek19(im, C1, (540, 1346 + 430 * lj), s, u, kaki=None, kepala=dict(rot=.05 * math.sin(u * 1.3) * (1 - lj), lirik=(campur(-16, 0, eio((u - .5) / .4)), 4), melotot=.30 + .7 * lj, m=max(M.m('tamu_tua'), .95 * lj))); return cahaya(im, u, [(540, 900, 860, 1.08, FOTO), (900, 1660, 560, .28, HANGAT)], biru=.84, jenuh=.74, terang=1.12)
# 4. Rara mengenalinya
def kenal(u, T, p, M):
    k = p['rumah']; cam, _ = bidik(u, T, (0, (1.14, 545, 950), (1.22, 545, 945)), batas=BR); im = kamar19(cam, u); nenek19(im, cam, (300, 810), .86, u, kaki=None, kiri=(-110, 420), kanan=(110, 420), kepala=dict(lirik=(18, 6), rot=-.04))
    with uban(5): orang(im, cam, 'r', (760, 960), .98, u, kaki=None, kiri=(-176, 96 + 4 * math.sin(u * 2)), kanan=(98, 262), tkiri='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(-28, campur(2, -4, eio((u - k) / .4))), m=M.m('tamu_anak'), alis=campur(1.2, .7, eio(u / .6)), rot=-.06))
    bantal.selimut(im, cam, -20); return cahaya(im, u, _malam(cam, u, (*layar(cam, 760, 860), 620, .92 * lampu(u), HANGAT), (*layar(cam, 300, 700), 560, .80, FOTO)), biru=.94, jenuh=.78, terang=1.18)
# 5. lorong berpintu sama; "Temani, ya."
def lupa(u, T, p, M):
    b = T; cam, _ = bidik(u, T, (0, (1.02, 540, 960), (1.16, 540, 930)), batas=BR); im = lorong19(cam, u); s = .74; g = eio((u - .2) / .5) - 2 * eio((u - 1.0) / .5); nenek19(im, cam, (540, KAKI - 928 * s), s, u, kepala=dict(lirik=(-22 * g, 0), rot=-.10 * g, m=M.m('tamu_tua'))); return cahaya(im, u, [(*layar(cam, 540, 760), 620, .94, FOTO), (*layar(cam, 540, 1500), 520, .50 * lampu(u, 2), HANGAT), (120, 300, 520, .26, DINGIN)], biru=.98, jenuh=.70, terang=1.16)
def temani(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.62, 300, 660), (1.72, 300, 650)), batas=BR); im = kamar19(cam, u); nenek19(im, cam, (300, 810), .86, u, kaki=None, kiri=(-110, 420), kanan=(110, 420), kepala=dict(lirik=(16, 8), rot=.05, m=M.m('tamu_tua'), melotot=.2)); return cahaya(im, u, [(*layar(cam, 300, 640), 760, 1.04, FOTO), (940, 1500, 560, .42, HANGAT)], biru=.90, jenuh=.76, terang=1.18)
# 6. "Sudah tua, wajar." Bapak tidak menoleh; di sebelahnya kursi goyang bergerak sendiri
def wajar(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.62, 742, 830), (1.72, 746, 822)), batas=BR); im = ruang19(cam, u, 1.0); bapak19(im, cam, .80, u, 1.0, kepala=dict(lirik=(-10, 16), m=M.m('tamu_pria'), mulut='bp_murung', sipit=.62, alis=.2)); return cahaya(im, u, _siang(cam, u, (*layar(cam, 760, 760), 640, .60, HANGAT)), biru=.94, jenuh=.78, terang=1.10)
def goyang(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.16, 480, 1080), (1.40, 380, 1130)), batas=BR); im = ruang19(cam, u, 1.25); bapak19(im, cam, .80, u, 1.0, kepala=dict(lirik=(-8, 16), m=M.m('tamu_pria'), mulut='bp_murung', sipit=.62, alis=.2)); return cahaya(im, u, _siang(cam, u, (*layar(cam, 270, 1150), 520, .66, FOTO)), biru=1.0, jenuh=.74, terang=1.10)
# 7. "Sini, Nek. Gantian Rara yang nyisirin."
def ajak(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.42, 700, 840), (1.50, 700, 836)), batas=BR); im = kamar19(cam, u); tg = (-172, 58 + 5 * math.sin(u * 4))
    with uban(9): h = orang(im, cam, 'r', (700, 960), .98, u, kaki=None, kiri=tg, kanan=(98, 262), depan=('kanan', 'kiri'), kepala=dict(lirik=(-24, 0), m=M.m('tamu_anak'), alis=.7, senyum=True, rot=-.05))
    sisir(im, cam, (h['kiri'][0], h['kiri'][1] - 60), .50, -.3); orang_lengan(im, cam, 'r', (700, 960), .98, u, 'kiri', tg); bantal.selimut(im, cam, -20); return cahaya(im, u, _malam(cam, u, (*layar(cam, 700, 820), 720, 1.02 * lampu(u), HANGAT)), biru=.92, jenuh=.80, terang=1.16)
def gantian(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.12, 540, 960), (1.20, 540, 945)), batas=BR); im = kamar19(cam, u); q = _gerak(u, 1.5); xr, yr, s = 700, 760, .92; tg = (-186, -96 + 64 * q)
    with uban(9 if u < T * .45 else 5): orang(im, cam, 'r', (xr, yr), s, u, kanan=(98, 262), kiri=tg, depan=('kanan',), tanpa=('kiri',), kepala=dict(lirik=(-22, 12), m=M.m('tamu_anak'), alis=.6, senyum=True, rot=-.07))
    nenek19(im, cam, (410, 1100), .98, u, kaki=None, kiri=(-84, 330), kanan=(84, 330), kepala=dict(lirik=(6, 8), melek=False, tutup=.55 + .4 * eio((u - .5) / .5), senyum=True, rot=.05)); x, y = xr + (tg[0] + 0) * s, yr + tg[1] * s; sisir(im, cam, (x - 26, y + 34), .52, .06); orang_lengan(im, cam, 'r', (xr, yr), s, u, 'kiri', tg); bantal.selimut(im, cam, 150)
    return cahaya(im, u, _malam(cam, u, (*layar(cam, 700, 760), 520, .66 * lampu(u), HANGAT), (*layar(cam, 400, 980), 620, .66, FOTO)), biru=.92, jenuh=.80, terang=1.16)
# 8. paginya rambutnya hitam lagi
def pagi(u, T, p, M):
    q = .97 + .03 * math.sin(u * 3); cam, _ = bidik(u, T, (0, (1.18, 540, 900), (1.28, 540, 885)), batas=BR); im = kamar19(cam, u, 6.0); orang(im, cam, 'r', (540, 980), 1.08, u, kaki=None, kiri=(campur(-98, -184, q), campur(262, -84, q)), kanan=(campur(98, 184, q), campur(262, -84, q)), tkiri='buka', tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(campur(-24, 10, eio((u - .8) / .5)), -10), m=0, alis=1.0, senyum=u > .7)); bantal.selimut(im, cam, 0); return cahaya(im, u, [(160, 360, 900, .94, PAGI), (*layar(cam, 540, 820), 720, .72, HANGAT)], biru=1.0, jenuh=.86, terang=1.12)
# 9. "Pak, Nenek sudah ingat jalan pulang!" kursi goyangnya diam, sisirnya tertinggal
def kabar(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.12, 560, 1000), (1.18, 560, 995)), batas=BR); l = 10 * abs(math.sin(u * 6)) * (1 - eio((u - .9) / .3)); im = ruang19(cam, u, 0); bapak19(im, cam, .80, u, 1.0, kepala=dict(lirik=(campur(-4, -20, eio((u - .7) / .3)), campur(16, 4, eio((u - .7) / .3))), m=0, mulut='bp_murung', sipit=.45)); orang(im, cam, 'r', (440, berdiri('r', .92) - l), .92, u, kiri=(-98, 262), kanan=(150, 40), tkanan='buka', kepala=dict(lirik=(26, -4), m=M.m('tamu_anak'), alis=.9, senyum=True, rot=.05)); return cahaya(im, u, _siang(cam, u, (*layar(cam, 440, 900), 620, .30, HANGAT)), biru=.98, jenuh=.84, terang=1.06)
def kursi(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.80, 290, 1190), (2.05, 286, 1230)), batas=BR); im = ruang19(cam, u, 0); sisir(im, cam, (270, 1306), .52, .10); return cahaya(im, u, [(*layar(cam, 270, 1200), 720, 1.0, FOTO), (900, 400, 620, .50, PAGI)], biru=.98, jenuh=.80, terang=1.12)
# 10. "Nenek siapa, Ra? Dari dulu kita cuma berdua."
def siapa_ra(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.70, 768, 760), (1.80, 768, 752)), batas=BR); im = ruang19(cam, u, 0, foto=False); bapak19(im, cam, .80, u, 0, kiri=(-96, 330), kanan=(96, 330), kepala=dict(lirik=(-20, 2), m=M.m('tamu_pria'), alis=1.1, sipit=.22, rot=-.04)); return cahaya(im, u, _siang(cam, u, (*layar(cam, 768, 720), 640, .62, HANGAT)), biru=.94, jenuh=.80, terang=1.10)
def foto(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.5, 440, 425), (2.95, 440, 440)), batas=BR); im = kosong('rt_latar', cam); tempel(im, foto_berdua(), dx=440 - 540, dy=330 - 700, sx=.62, cam=cam); return cahaya(im, u, [(*layar(cam, 440, 440), 760, 1.06, HANGAT), (960, 300, 560, .40, PAGI)], biru=.92, jenuh=.72, terang=1.12)
# 11. "Terus, yang nyisirin Bapak itu siapa?"
def terus(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.72, 440, 790), (1.90, 440, 780)), batas=BR); im = ruang19(cam, u, 0, kursi=False); q = eio((u - .15) / .35); orang(im, cam, 'r', (440, berdiri('r', .92)), .92, u, kiri=(-98, 262), kanan=(98, 262), kepala=dict(lirik=(26, campur(6, -26, q)), m=M.m('tamu_anak'), alis=campur(.6, 1.5, q), rot=.03)); return cahaya(im, u, _siang(cam, u, (*layar(cam, 440, 760), 640, .60, HANGAT)), biru=1.0, jenuh=.76, terang=1.10)
def akhir(u, T, p, M):
    cam = jaga((1.0 + .024 * u, 540, 960, 540, 960), BR); im = (ruang19(jaga((1.3, 440, 760, 540, 960), BR), u, 1.2, kursi=False) * .78).astype(np.uint8); q = _gerak(u + .3); pt = u > .75; dagu = (520, 1300)
    with uban_bapak(2 if pt else 1): pria(im, cam, 'bp', dagu, 1.42, u, lirik=(campur(-6, -20, eio((u - 1.0) / .4)), campur(4, -12, eio((u - 1.0) / .4))), alis=campur(.4, 1.6, eio((u - .9) / .4)), sipit=campur(.4, .04, eio((u - .9) / .3)), rot=-.02, mulut='bp_murung', tutup=0)
    tangan_sisir(im, cam, (334, 640 + 84 * q), 1.05, u); return cahaya(im, u, [(540, 900, 840, 1.04, FOTO), (900, 420, 620, .40, PAGI), (520, 1640, 560, .50, HANGAT)], biru=.96, jenuh=.76, terang=1.12)
ADEGAN = dict(awal=awal, tanya=tanya, jam=jam, nyisir=nyisir, helai=helai, siapa=siapa, kenal=kenal, lupa=lupa, temani=temani, wajar=wajar, goyang=goyang, ajak=ajak, gantian=gantian, pagi=pagi, kabar=kabar, kursi=kursi, siapa_ra=siapa_ra, foto=foto, terus=terus, akhir=akhir)
def sampul():
    im = (kamar19(jaga((1.25, 520, 760, 540, 960), BR), .9) * .82).astype(np.uint8); nenek19(im, C1, (752, 972), .96, .9, kaki=1.5, kiri=(6, 306), kanan=(82, 322), kepala=dict(rot=.24, lirik=(-6, 8), melotot=.3))
    with uban(9): rara(im, C1, (510, 1470), 1.36, .9, lirik=(0, 2), alis=1.2, rot=-.02)
    tangan_sisir(im, C1, (330, 930), 1.0, .9); return cahaya(im, .9, [(540, 1120, 820, 1.04, FOTO), (160, 420, 620, .44, HANGAT), (540, 1720, 560, .60, HANGAT)], biru=.94, jenuh=.86, terang=1.16)
SAMPUL = dict(teks=('SIAPA YANG', 'NYISIRIN AKU?'), y=392)
