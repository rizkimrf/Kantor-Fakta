"""CERITA 14 'Tunggu di Luar' (Cirebon 1996). Susunan 'janji' (Om Toni di ambang pintu, Bi Inah di halaman kehujanan) = susunan 'balas' (Bi Inah di ambang pintu, Om Toni di halaman kehujanan): SAMA, orangnya bertukar.
Denah: dari DALAM pintu depan kiri, jendela kanan; dari TERAS terbalik (jendela kiri, pintu kanan). Jejak basah berjalan dari pintu depan ke arah kamar Rara.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from teras import *
BR = (0, 0, W, H); TG_ = TG
def _tl(n, s, kaki): return kaki - (676 if n == 'r' else 916 if n in ('in', 'ih') else 944) * s
def _malam(cam, *L): return [(*layar(cam, 268, 700), 560, .34, DINGIN), (*layar(cam, 810, 600), 480, .30, DINGIN), *L]
def _siang(cam, *L): return [(*layar(cam, 810, 640), 760, .62, PAGI), *L]
# 1a. detik 0: wajah basah kuyup di ambang pintu, airnya tidak berhenti
def awal(u, T, p, M):
    cam = jaga((1.0 + .022 * u, 540, 960, 540, 960), BR); im = (ruang_tamu(jaga((1.5, 420, 900, 540, 960), BR), u, buka=1, hujan_=0, kursi=False) * .72).astype(np.uint8); k = kedip(u + .3, 0, 2.2)
    inah(im, cam, 'ih', (540, 1210), 1.62, u, kepala=dict(lirik=(3 * math.sin(u * 1.4), 5), sipit=1.3 * k, alis=.7, rot=.012 * math.sin(u * 2)), kaki=None); return cahaya(im, u, [(540, 900, 700, .98, FOTO), (160, 420, 560, .34, HANGAT), (940, 1560, 600, .36, HANGAT)], biru=.86, jenuh=.64, terang=1.16)
PAGI1 = MASUK[:4]                                               # pagi pertama baru di dekat pintu; malam kedua sampai ruang tamu
# 1b. jejaknya bertambah satu-satu di tegel
def lantai14(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.62, 430, 1420), (1.76, 420, 1440)), batas=BR); im = ruang_tamu(cam, u, siang=True); jejak(im, cam, PAGI1, 1.4 + u * 2.4); return cahaya(im, u, _siang(cam, (*layar(cam, 560, 1560), 820, .92, HANGAT)), biru=.98, jenuh=.62, terang=1.16)
# 1c. Rara menunjuk lantai, Om Toni tidak melihat
def tanya(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.08, 550, 1050), (1.14, 550, 1045)), batas=BR); im = ruang_tamu(cam, u, siang=True, kursi=False); jejak(im, cam, PAGI1, 9); q = eio((u + .1) / .4)
    orang(im, cam, 'om', (866, _tl('om', .82, 1560)), .82, u + 1, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(-20, -2), m=0, alis=.1, sipit=.72, rot=.02))
    h = orang(im, cam, 'r', (590, _tl('r', .92, 1640)), .92, u, kiri=(campur(-120, -160, q), campur(262, 236, q)), kanan=(98, 262), tkiri=None, depan=('kanan', 'kiri'), kepala=dict(lirik=(campur(-14, 26, eio((u - .7) / .3)), campur(18, -10, eio((u - .7) / .3))), m=M.m('tamu_anak'), alis=.9, rot=.05)); TG.tangan(im, cam, 'tr', h['kiri'][:2], .34, math.pi + .50, .3, [.0, .95, 1.0, 1.0, .8], u, potong=1266, cermin=-1); return cahaya(im, u, _siang(cam, (*layar(cam, 560, 1000), 900, .92, HANGAT)), biru=.96, jenuh=.70, terang=1.10)
# 2. "Kucing itu, Ra." lalu tongkat pel disodorkan
def salah(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.66, 740, 830), (1.78, 744, 820)), batas=BR); im = ruang_tamu(cam, u, siang=True, kursi=False); jejak(im, cam, PAGI1, 9); orang(im, cam, 'om', (800, _tl('om', .82, 1560)), .82, u, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(campur(-18, 22, eio((u - .75) / .3)), 6), m=M.m('tamu_pria'), alis=.2, sipit=.62, rot=-.02)); return cahaya(im, u, _siang(cam, (*layar(cam, 760, 820), 860, .98, HANGAT)), biru=.92, jenuh=.70, terang=1.10)
def pel(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.08, 552, 1050), (1.14, 552, 1055)), batas=BR); im = ruang_tamu(cam, u, siang=True, kursi=False); jejak(im, cam, PAGI1, 9); q = eio((u + .05) / .4); yo = _tl('om', .82, 1560); g = 3 * math.sin(u * 4)
    orang(im, cam, 'r', (520, _tl('r', .92, 1640)), .92, u, kiri=(-96, 268), kanan=(98, 262), depan=('kiri', 'kanan'), kepala=dict(lirik=(26, -4), m=0, alis=.4, rot=.03)); hx = campur(-150, -196, q); hy = 250 + g; orang(im, cam, 'om', (880, yo), .82, u, kiri=(hx, hy), kanan=(118, 424), depan=('kanan',), tanpa=('kiri',), kepala=dict(lirik=(-20, 8), m=M.m('tamu_pria'), alis=.2, sipit=.66, rot=-.03)); X0_, Y0_ = 880 + hx * .82, yo + hy * .82
    tempel(im, S['pel'], dx=X0_ - 540, dy=Y0_ + 30 - 760, sx=.86, rot=.05 * (1 - q), cam=cam); orang_lengan(im, cam, 'om', (880, yo), .82, u, 'kiri', (hx, hy), siku=(None, None)); return cahaya(im, u, _siang(cam, (*layar(cam, 600, 1050), 900, .96, HANGAT)), biru=.94, jenuh=.70, terang=1.10)
# 3. malam kedua di ruang tamu, malam ketiga di depan kamar
def malam2(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.14, 540, 1130), (1.28, 560, 1330)), batas=BR); im = ruang_tamu(cam, u); q = max(0, (u - p['jejak'] + .3) * 3.6); jejak(im, cam, MASUK, q); genang(im, cam, 268, 1372, .26 * eio(u / .6), .7); return cahaya(im, u, _malam(cam, (*layar(cam, 420, 1480), 760, .92 * lampu(u, 2), HANGAT)), biru=1.12, jenuh=.56, terang=1.20)
SAMPAI = [(560, 1880, .80, .06), (530, 1770, .70, -.05), (555, 1670, .61, .05), (532, 1585, .54, -.04), (545, 1510, .48, .03), (540, 1420, .44, 0), (540, 1420, .44, 0)]
def depan_kamar(u, T, p, M):
    h = p['henti']; cam, _ = bidik(u, T, (0, (1.16, 540, 1130), (1.38, 540, 1290)), batas=BR); im = pintu_kamar(cam, 0); genang(im, cam, 540, 1392, .34 * eio((u - h - .2) / 1.2), .8); jejak(im, cam, SAMPAI, max(0, (u - .15) * 5 / max(.6, h - .1)) if u < h + .1 else 5 + (u - h) * 6, tuju=-1)
    return cahaya(im, u, [(*layar(cam, 540, 1420), 760, .94 * lampu(u, 2), HANGAT), (*layar(cam, 540, 700), 620, .52, DINGIN)], biru=1.05, jenuh=.56, terang=1.18)
# 4. "Permisi." -> menerkam
def permisi(u, T, p, M):
    lj = eio((u - T + .40) / .18); cam = (1, 540, 960, 540, 960); im = (pintu_kamar((1.75, 540, 700, 540, 960), 1) * (.8 - .5 * lj)).astype(np.uint8); s = 1.78 + .10 * eio(u / T) + 1.15 * lj
    inah(im, cam, 'ih', (540, 1290 + 300 * lj), s, u, kepala=dict(lirik=(0, 4), m=max(M.m('buyut'), .95 * lj), sipit=campur(.42, 0, lj), alis=campur(.9, 1.3, lj), rot=.03 * (1 - lj)), kaki=None, tts=lj < .5); return cahaya(im, u, [(540, 900, 820, 1.10, FOTO), (180, 300, 560, .34, DINGIN)], biru=.80, jenuh=.60, terang=1.14)
# 5. Rara mengenalinya
def _di_kamar(cam, u, hd=False, y=640, s=.78, **kp): return pintu_kamar(cam, 1, dalam=lambda q: None)
def kenal(u, T, p, M):
    k = p['kok']; cam, _ = bidik(u, T, (0, (1.24, 520, 960), (1.36, 510, 950)), batas=BR); im = pintu_kamar(cam, 1); inah(im, cam, 'ih', (640, _tl('ih', .80, 1440)), .80, u, kepala=dict(lirik=(-20, 12), sipit=.34, alis=1.0, rot=-.03)); genang(im, cam, 640, 1452, .46, .7); q = eio((u - k) / .5)
    orang(im, cam, 'r', (320, _tl('r', .96, 1640)), .96, u, kiri=(-96, 268), kanan=(182 + 6 * q, 110 - 8 * q + 3 * math.sin(u * 2.2)), tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(26, campur(-10, 2, q)), m=M.m('tamu_anak'), alis=campur(1.1, .7, q), rot=.07)); return cahaya(im, u, [(*layar(cam, 340, 980), 640, 1.0 * lampu(u), HANGAT), (*layar(cam, 640, 760), 520, .92, FOTO)], biru=.88, jenuh=.66, terang=1.14)
# 6. menunggu gaji, dari sore
def gaji(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.86, 540, 700), (2.02, 540, 690)), batas=BR); im = pintu_kamar(cam, 1); inah(im, cam, 'ih', (540, _tl('ih', .80, 1440)), .80, u, kepala=dict(lirik=(-16 + 10 * eio((u - 1.3) / .4), 12), m=M.m('buyut'), sipit=.5, alis=1.1, rot=.03)); return cahaya(im, u, [(*layar(cam, 540, 640), 760, 1.0, FOTO), (900, 1540, 640, .40, HANGAT)], biru=.82, jenuh=.62, terang=1.16)
def sore(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.0, 540, 960), (1.09, 540, 950)), batas=BR); im = np.zeros((H, W, 3), np.uint8); c2 = di(cam, (540, 740), (540, 960), 5.2); tempel(im, S['tb_ih'], cam=c2); tempel(im, S['tk_ih'], cam=c2); im = (im * .72).astype(np.uint8); g = 5 * math.sin(u * 9)
    for sg in (-1, 1): TG.tangan(im, cam, 'tw', (540 + sg * 178, 1330 + g * sg * .4), .98, -sg * .34, .6, [.10, .12, .16, .22, .25], u, cermin=-sg, muka=True, gerak=.9)
    tetes(im, cam, u, ((330, 1050, .2, 800), (480, 1090, 1.0, 800), (620, 1080, .5, 800), (770, 1040, 1.5, 800)), 1.7); return cahaya(im, u, [(540, 960, 780, .84, FOTO), (900, 1600, 600, .36, HANGAT)], biru=.86, jenuh=.60, terang=1.14)
# 7. malam itu: ia di luar kehujanan, tamunya minum kopi
XP, SP, KP = 752, .72, 1400                                      # yang di ambang pintu
XH, SH_, KH_ = 280, .84, 1690                                    # yang di halaman
def _teras_cahaya(cam, u, nyala=1.0, *L): return [(*layar(cam, 752, 840), 640 * cam[0] ** .5, 1.02 * nyala * lampu(u), HANGAT), (*layar(cam, 280, 1000), 760 * cam[0] ** .5, .72, DINGIN), *L]
def lalu(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.12, 480, 1010), (1.24, 440, 1010)), batas=BR)
    def tamu(q): [orang(q, cam, n, (x, 806 + 4 * math.sin(u * 5 + x)), .34, u + x, kaki=None, kepala=dict(lirik=(lk, 0), alis=.4), kiri=(-110, 300), kanan=(110, 300)) for n, x, lk in (('om', 196, 20), ('pm', 356, -20))]
    im = teras(cam, u, True, 1.0, di_jendela=tamu); inah(im, cam, 'in', (548, _tl('in', SH_, KH_)), SH_, u, kiri=(-40, 236), kanan=(40, 240), kepala=dict(lirik=(18, -8), m=0, alis=1.1, sipit=.5, rot=.04 + .012 * math.sin(u * 17))); hujan_teras(im, cam, u); return cahaya(im, u, [(*layar(cam, 275, 680), 460, .92 * lampu(u), HANGAT), (*layar(cam, 300, 1250), 760, .82, DINGIN)], biru=1.10, jenuh=.54, terang=1.18)
def tamu(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.10, 552, 900), (1.18, 552, 895)), batas=BR); im = ruang_tamu(cam, u, hujan_=1.0, kursi=False, luar=lambda q: inah(q, cam, 'in', (872, 742), .40, u, kaki=None, kepala=dict(lirik=(-14, 8), alis=1.1, sipit=.5))); w = .5 + .5 * math.sin(u * 7)
    for n, x, lk, ph in (('om', 226, 22, 0), ('pm', 584, -22, 1.6)):
        s = .86; y = 850 - 5 * abs(math.sin(u * 6 + ph)); sg = 1 if n == 'om' else -1; tg = (sg * 92, 214); a, b = ('kiri', 'kanan') if sg > 0 else ('kanan', 'kiri'); orang(im, cam, n, (x, y), s, u + ph, **{a: (-sg * 122, 424), b: tg}, tanpa=(b,), depan=(a,), kepala=dict(lirik=(lk, 2), m=.45 * max(0, math.sin(u * 8 + ph * 2)), alis=.5, sipit=.7, rot=.03 * math.sin(u * 5 + ph)))
        tempel(im, S['cangkir14'], dx=x + (tg[0] - sg * 62) * s - 540, dy=y + (tg[1] - 26) * s - 960, sx=.72 * (1 if sg > 0 else -1), sy=.72, cam=cam); orang_lengan(im, cam, n, (x, y), s, u + ph, b, tg, siku=(None, None))
    return cahaya(im, u, _malam(cam, (*layar(cam, 500, 860), 860, 1.10 * lampu(u), HANGAT)), biru=.80, jenuh=.52, terang=1.12)
# 8 & 12. janji = balas
K1, K2 = ((1.12, 540, 1020), (1.18, 545, 1015)), ((2.26, 752, 712), (2.42, 752, 704))
def _luar_pintu(im, cam, u, n, **kp):
    """yang di halaman, menggigil memeluk badan sendiri"""
    g = .014 * math.sin(u * 19); f = inah if n == 'in' else orang; y = _tl(n, SH_, KH_); return f(im, cam, n, (XH, y), SH_, u, kiri=(26, 214 + 3 * math.sin(u * 19)), kanan=(-22, 246 + 3 * math.sin(u * 19 + 1)), depan=('kiri', 'kanan'), kepala=dict(rot=.05 + g, **kp))
def janji(u, T, p, M):
    b = p['lantai']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); y = _tl('om', SP, KP); im = teras(cam, u, True, None, dalam=lambda q: orang(q, cam, 'om', (XP, y), SP, u, kiri=(-186, 150 + 14 * math.sin(u * 5)) if n == 0 else (-120, 424), kanan=(118, 424), tkiri='buka' if n == 0 else 'bulat', depan=('kanan', 'kiri'), kepala=dict(lirik=(-20, 12) if n == 0 else (campur(-16, 22, eio((u - b - .9) / .3)), campur(4, 14, eio((u - b - .3) / .3))), m=M.m('tamu_pria'), alis=.1, sipit=.62, rot=-.03)))
    _luar_pintu(im, cam, u, 'in', lirik=(22, -10), m=0, alis=1.1, sipit=.45); hujan_teras(im, cam, u); return cahaya(im, u, _teras_cahaya(cam, u), biru=.98, jenuh=.54, terang=1.12)
def balas(u, T, p, M):
    b, t_ = p['lantai'], p['tutup']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); y = _tl('ih', SP, KP); d = (u - t_) / .5
    im = teras(cam, u, False, None if d <= 0 else d, dalam=lambda q: inah(q, cam, 'ih', (XP, y), SP, u, handuk=True, kepala=dict(lirik=(-20, 12) if n == 0 else (campur(-16, 0, eio((u - b - .9) / .3)), 8), m=M.m('buyut'), sipit=.24, alis=.4, senyum=True, rot=-.03)))
    _luar_pintu(im, cam, u, 'om', lirik=(24, -12), m=0, alis=1.4, sipit=.10, mulut='bp_murung'); hujan_teras(im, cam, u); return cahaya(im, u, [(*layar(cam, 752, 760), 560 * cam[0] ** .5, .80 if n == 0 else .94, FOTO), (*layar(cam, 280, 1000), 760 * cam[0] ** .5, .86, DINGIN), (*layar(cam, 900, 1300), 420, .30, HANGAT)], biru=.98, jenuh=.60, terang=1.16)
# 9. handuk Rara
def masuk(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.18, 520, 1000), (1.26, 510, 1000)), batas=BR); im = ruang_tamu(cam, u, buka=1, kursi=False); inah(im, cam, 'ih', (330, _tl('ih', .82, 1500)), .82, u, kepala=dict(lirik=(20, 12), sipit=.36, alis=1.0, rot=.03)); genang(im, cam, 330, 1512, .46, .7); s = .94; x, y = 760, _tl('r', .94, 1640); q = eio((u + .1) / .5); hx, hy = campur(-110, -172, q), campur(206, 176, q)
    orang(im, cam, 'r', (x, y), s, u, kiri=(-96, 220), kanan=(96, 220), depan=(), tanpa=('kiri', 'kanan'), condong=-.03, kepala=dict(lirik=(-28, -8), m=M.m('tamu_anak'), alis=.7, rot=-.06)); tempel(im, S['hd_lipat'], dx=x + hx * s - 540, dy=y + hy * s - 965, sx=.56, rot=.02 * math.sin(u * 2), cam=cam); [orang_lengan(im, cam, 'r', (x, y), s, u, sd, (hx + sg * 74, hy + 12), siku=(None, None)) for sd, sg in (('kiri', -1), ('kanan', 1))]
    return cahaya(im, u, _malam(cam, (*layar(cam, 720, 1000), 700, 1.06 * lampu(u), HANGAT), (*layar(cam, 330, 780), 480, .80, FOTO)), biru=.86, jenuh=.68, terang=1.14)
def handuk(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.38, 400, 830), (1.46, 396, 815)), batas=BR); im = ruang_tamu(cam, u, buka=1, kursi=False); w = eio((u - .45) / .5); inah(im, cam, 'ih', (390, _tl('ih', .96, 1590)), .96, u, handuk=True, kepala=dict(lirik=(campur(6, 20, w), campur(14, 10, w)), sipit=campur(.36, .60, w), alis=.7, senyum=w > .4, rot=.04)); return cahaya(im, u, _malam(cam, (*layar(cam, 390, 780), 700, .94, FOTO), (*layar(cam, 760, 1100), 620, .62 * lampu(u), HANGAT)), biru=.82, jenuh=.72, terang=1.14)
# 10. giliran Om Toni pulang kehujanan
def pulang(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.08, 520, 1020), (1.18, 440, 1040)), batas=BR); im = teras(cam, u, False, 1.0); q = eio(u / 2.2); x = campur(-60, 330, q); jl = 1 - eio((u - 1.9) / .3); s = SH_; y = _tl('om', s, KH_) - 8 * abs(math.sin(u * 7)) * jl; tg = (204, -316)
    orang(im, cam, 'om', (x, y), s, u, kiri=(-122, 424), kanan=tg, tanpa=('kanan',), depan=('kiri',), ayun=.05 * math.sin(u * 7) * jl, kepala=dict(lirik=(22, -2), m=0, alis=1.1, sipit=.45, rot=.03, mulut='bp_murung')); tempel(im, S['koran'], dx=x + 6 - 540, dy=y - 372 * s - 930, sx=1.0, rot=.04 + .02 * math.sin(u * 7) * jl, cam=cam); orang_lengan(im, cam, 'om', (x, y), s, u, 'kanan', tg, siku=(None, None)); hujan_teras(im, cam, u); return cahaya(im, u, [(*layar(cam, x, 1050), 700, .92, DINGIN), (*layar(cam, x + 40, 900), 520, .52, HANGAT), (*layar(cam, 760, 900), 560, .40, DINGIN)], biru=1.12, jenuh=.56, terang=1.20)
def gagang(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.7, 700, 900), (3.0, 690, 900)), batas=BR); g = max(0, math.sin(u * 9)); c2 = getar(cam, (u * 1.43) % .7, 5); im = teras(c2, u, False, 1.0); hx, hy = PT[0] + .10 * PT[2] + 50, PT[1] + .50 * PT[3] + 36 + 9 * g; TG.tangan(im, c2, 'to', (hx + 14, hy + 98), .40, -.12, .2, [.70, .74, .78, .84, .5], u, gerak=.4, cermin=1); lengan(im, c2, 'o', (hx + 14 + 44 * .4 * .12, hy + 98 + 44 * .4), .40, -.12); tetes(im, c2, u, ((hx + 6, hy + 60, .2, 300), (hx + 60, hy + 150, 1.0, 300)), .5); return cahaya(im, u, [(*layar(cam, 680, 900), 720, 1.0 * lampu(u, 2), HANGAT), (150, 420, 640, .56, DINGIN)], biru=1.0, jenuh=.56, terang=1.16)
# 11. "Buka!" dari balik kaca jendela
def buka(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.10, 810, 640), (2.26, 810, 636)), batas=BR); b = 10 * max(0, math.sin(u * 9)); s = .56
    def luar(q): h = orang(q, cam, 'om', (800, 806), s, u, kaki=None, kiri=(-214, -24 + b), kanan=(214, -40 - b * .5), tkiri='buka', tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(10 * math.sin(u * 2.6), 6), m=M.m('tamu_pria'), alis=1.6, sipit=.05, rot=.02 * math.sin(u * 6), mulut='bp_murung'))
    im = ruang_tamu(cam, u, hujan_=1.1, luar=luar); return cahaya(im, u, [(*layar(cam, 810, 640), 620, 1.06, DINGIN), (*layar(cam, 810, 700), 420, .50 * lampu(u, 2), HANGAT), (160, 1500, 620, .42, HANGAT)], biru=.92, jenuh=.58, terang=1.20)
# 13. Ratih: di teras itu masih ada yang menunggu
def radio(u, T, p, M):
    c = (1.0, 540, 960, 540, 960); isi = teras(c, u, False, 1.0, di_jendela=lambda q: inah(q, c, 'ih', (275, 852), .54, u, handuk=True, kaki=None, tts=False, kepala=dict(lirik=(6, 8), sipit=.12 + 1.2 * kedip(u, 1, 2.4)))); orang(isi, c, 'om', (486, _tl('om', .74, 1640)), .74, u, kiri=(26, 214), kanan=(-22, 246), depan=('kiri', 'kanan'), kepala=dict(lirik=(18, 4), m=0, alis=1.3, sipit=.3, rot=.04, mulut='bp_murung')); hujan_teras(isi, c, u); isi = cahaya(isi, u, [(275, 680, 420, .66, FOTO), (480, 1100, 640, .70, HANGAT), (760, 900, 640, .56, DINGIN)], biru=1.05, jenuh=.62, terang=1.22); KAM.clear(); return panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8), redup=.92 - .30 * eio((u - T + 2.25) / .55))
ADEGAN = dict(awal=awal, lantai14=lantai14, tanya=tanya, salah=salah, pel=pel, malam2=malam2, depan_kamar=depan_kamar, permisi=permisi, kenal=kenal, gaji=gaji, sore=sore, lalu=lalu, tamu=tamu, janji=janji, masuk=masuk, handuk=handuk, pulang=pulang, gagang=gagang, buka=buka, balas=balas, radio=radio)
def sampul():
    cam = (1.0, 540, 960, 540, 960); im = (ruang_tamu(jaga((1.5, 420, 900, 540, 960), BR), .9, buka=1, kursi=False) * .82).astype(np.uint8); inah(im, cam, 'ih', (540, 1430), 1.46, .9, kepala=dict(lirik=(0, 5), sipit=0, alis=.7), kaki=None); return cahaya(im, .9, [(540, 1140, 720, .98, FOTO), (140, 420, 620, .52, HANGAT), (940, 1660, 620, .46, HANGAT)], biru=.90, jenuh=.66, terang=1.18)
SAMPUL = dict(teks=('BERHENTI DI', 'KAMAR RARA'), y=392)
