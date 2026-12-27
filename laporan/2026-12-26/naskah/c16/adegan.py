"""CERITA 16 'Cuma Bercanda' (Magelang 1997). Susunan 'janji' (Mas Danu memegang gerendel, Pak Karto di balik jeruji gudang) = susunan 'balas' (Pak Karto memegang gerendel, Mas Danu di balik jeruji lemari kelas): SAMA, orangnya bertukar. Bidikan 'geser' (tangan mendorong gerendel) juga dipakai dua kali.
Denah: LORONG = papan pengumuman kiri, kursi jaga berkartu "PULANG KAMPUNG" (hanya malam hari), pintu gudang kanan. KELAS = papan tulis kiri, lemari kanan. Pintu gudang dan pintu lemari seukuran dan seletak.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from gudang import *
BR = (0, 0, W, H)
def _tl(n, s): return KAKI - (676 if n == 'r' else 944) * s
def _malam(cam, u, *L): return [(*layar(cam, 420, 260), 640 * cam[0] ** .5, .62 * lampu(u, 3), HANGAT), (*layar(cam, 760, 1300), 760, .40, DINGIN), *L]
def _foto(cam, k=1.0): return (*layar(cam, 700, 580), 420 * cam[0] ** .5, k, FOTO)
# 1a. detik 0: wajah berdebu di balik jeruji pintu gudang
ZL = 3.0
def awal(u, T, p, M):
    g = ketuk(u, (.02, .34, .66, .98, 1.30), 5); cam = jaga((ZL + .06 * u, 700, 575, 540, 930), BR); im = lorong(cam, u, gx=g, dalam=di_lubang('kh', cam, u, lirik=(3 * math.sin(u * 1.4), 5), sipit=1.0 * kedip(u + .5, 0, 2.2) + .12, alis=.8, m=0, rot=.02)); return cahaya(im, u, [(540, 880, 760, 1.0, FOTO), (120, 300, 620, .50, HANGAT), (960, 1600, 620, .40, HANGAT)], biru=.92, jenuh=.68, terang=1.18)
# 1b. gerendelnya melonjak tiap ketukan
def getar_(u, T, p, M):
    g = ketuk(u, (.05, .36, .67, .98), 9); cam, _ = bidik(u, T, (0, (2.15, 560, 860), (2.35, 550, 880)), batas=BR); im = lorong(cam, u, gx=g); return cahaya(im, u, _malam(cam, u, (*layar(cam, 520, 890), 640, .96 * lampu(u), HANGAT)), biru=1.0, jenuh=.64, terang=1.18)
# 1c. Rara menunjuk, Mas Danu melihat ke arah lain
def tanya(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.03, 540, 985), (1.09, 540, 985)), batas=BR); im = lorong(cam, u); danu(im, cam, (884, _tl('dn', .80)), .80, u + 1, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(campur(-20, 20, eio((u - .5) / .3)), 6), m=0, alis=.3, sipit=.62, rot=.02))
    q = 1 - .04 * (1 + math.sin(u * 3)); h = orang(im, cam, 'r', (262, _tl('r', .96)), .96, u, kiri=(-98, 262), kanan=(campur(140, 172, q), campur(210, 96, q)), tkanan=None, depan=('kiri', 'kanan'), kepala=dict(lirik=(campur(8, 28, q), -4), m=M.m('tamu_anak'), alis=.9, rot=.05)); hx, hy, r = h['kanan']; TG.tangan(im, cam, 'tr', (hx, hy), .34, r + math.pi, .3, [.0, .95, 1.0, 1.0, .8], u, potong=1266)
    return cahaya(im, u, _malam(cam, u, (*layar(cam, 300, 950), 640, .90 * lampu(u), HANGAT), (*layar(cam, 884, 760), 500, .74, HANGAT)), biru=.98, jenuh=.72, terang=1.14)
# 2. "Angin, Ra. Biarin."
def salah(u, T, p, M):
    b = p['biarin']; cam, n = bidik(u, T, (0, (1.62, 742, 690), (1.70, 742, 684)), (b - .08, (1.90, 760, 640), (1.98, 760, 634)), batas=BR); im = lorong(cam, u, kursi=False); danu(im, cam, (800, _tl('dn', .84)), .84, u, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(-20 if n == 0 else campur(-18, 22, eio((u - b - .35) / .3)), 6), m=M.m('tamu_pria'), alis=.1, sipit=.66, rot=-.02)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 800, 660), 760, 1.02 * lampu(u), HANGAT)), biru=.92, jenuh=.72, terang=1.12)
# 3. tiap malam makin pelan; malam ini ada suaranya
def malam(u, T, p, M):
    m_ = p['makin']; g = ketuk(u, ((.10, 1.0), (.40, .9), (m_ - .35, .45), (m_ + .25, .22)), 11); cam, _ = bidik(u, T, (0, (1.04, 540, 985), (1.26, 610, 930)), batas=BR); im = lorong(cam, u, gx=g); return cahaya(im, u, _malam(cam, u, (*layar(cam, 640, 900), 760, campur(.80, .50, eio(u / T)) * lampu(u, 2), HANGAT)), biru=1.12, jenuh=.58, terang=1.20)
def suara(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.44, 520, 820), (1.60, 560, 790)), batas=BR); q = eio((u - .5) / 1.0); lub = di_lubang('kh', cam, u, dy=campur(70, 0, q), lirik=(-16, 10), sipit=.2, alis=.8, m=0)
    def dl(im): lp = im.copy(); lub(lp); im[:] = cv2.addWeighted(lp, q, im, 1 - q, 0)
    im = lorong(cam, u, dalam=dl); orang(im, cam, 'r', (326, 870), .98, u, kaki=None, kiri=(-98, 262), kanan=(176, 70 + 2 * math.sin(u * 2)), tkanan='buka', depan=('kiri', 'kanan'), condong=.05, kepala=dict(lirik=(26, campur(6, -6, eio((u - 1.5) / .4))), m=0, alis=campur(.6, 1.3, eio((u - 1.5) / .4)), rot=.10)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 330, 780), 620, .94 * lampu(u), HANGAT), _foto(cam, .85 * q)), biru=.98, jenuh=.64, terang=1.16)
# 4. "Danu." -> menembus jeruji
def panggil(u, T, p, M):
    lj = eio((u - T + .40) / .18); cam = jaga((3.1 + .1 * eio(u / T), 700, 575, 540, 930), BR); kp = dict(lirik=(0, 5), sipit=campur(.26, 0, lj), alis=campur(.9, 1.4, lj), m=max(M.m('kakek'), .95 * lj), rot=.03 * (1 - lj)); im = lorong(cam, u, dalam=di_lubang('kh', cam, u, **kp))
    if lj > 0: im = (im * (1 - .6 * lj)).astype(np.uint8); x, y = layar(cam, DL[0], DL[1]); s = DL[2] * cam[0]; c = (1, 540, 960, 540, 960); muka_karto(im, c, 'kh', (campur(x, 540, lj), campur(y, 1560, lj)), campur(s, 2.75, lj), u, False, mulut='kh_murung', **kp)
    return cahaya(im, u, [(540, 900, 820, 1.14, FOTO), (180, 300, 560, .34, HANGAT)], biru=.82, jenuh=.64, terang=1.16)
# 5. Rara mengenalinya; kursi jaganya kosong
def kenal(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.38, 520, 840), (1.48, 520, 835)), batas=BR); im = lorong(cam, u, dalam=di_lubang('kh', cam, u, lirik=(-18, 8), sipit=.36, alis=1.1, m=0, rot=-.03)); q = eio((u + .1) / .4); orang(im, cam, 'r', (300, 880), .96, u, kaki=None, kiri=(-98, 262), kanan=(162, 108 + 3 * math.sin(u * 2)), tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(28, -8), m=M.m('tamu_anak'), alis=1.0, rot=.06)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 310, 780), 640, 1.0 * lampu(u), HANGAT), _foto(cam, .92)), biru=.92, jenuh=.68, terang=1.16)
def kosong_(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.84, 300, 1260), (2.02, 280, 1240)), batas=BR); im = lorong(cam, u); return cahaya(im, u, [(*layar(cam, 200, 1200), 760, 1.04 * lampu(u, 2), HANGAT), (960, 400, 620, .42, DINGIN)], biru=1.05, jenuh=.62, terang=1.18)
# 6. minggu lalu, siang: Pak Karto menaruh kursi rusak, Mas Danu mengendap
LAMA = dict(biru=.80, jenuh=.52, terang=1.12)
def _siang(cam, u, *L): return [(*layar(cam, 420, 500), 900 * cam[0] ** .5, .92, PAGI), *L]
def lalu(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.05, 540, 975), (1.14, 550, 965)), batas=BR); s = .74; y = LTG + 6 - 944 * s
    def dalam(q): karto(q, cam, 'kt', (706, y), s, u, kepala=dict(lirik=(8, 14), m=0, alis=.2, sipit=.5, rot=.05), kiri=(-150, 236), kanan=(150, 236)); tempel(q, S['kursi_kt'], dx=706 - 540, dy=y + 250 * s - 900, sx=.92, rot=.03 * math.sin(u * 4), cam=cam); [orang_lengan(q, cam, 'kt', (706, y), s, u, sd, (sg * 118, 262), siku=(None, None)) for sd, sg in (('kiri', -1), ('kanan', 1))]
    im = lorong(cam, u, buka=1, kunci=0, dalam=dalam, kursi=False); q = eio(u / 1.7); x = campur(60, 262, q); jl = 1 - eio((u - 1.5) / .3); danu(im, cam, (x, _tl('dn', .84) - 9 * abs(math.sin(u * 6)) * jl), .84, u, kiri=(-122, 424), kanan=(120, 420), ayun=.05 * math.sin(u * 6) * jl, kepala=dict(lirik=(22, 4), m=0, alis=.7, sipit=.42, rot=.05)); return cahaya(im, u, _siang(cam, u, (*layar(cam, 700, 900), 640, .72, HANGAT)), **LAMA)
def _geser(u, k, cam, im, tg, lengan_=True):
    """tangan dari kiri mendorong gerendel masuk ke pengaitnya; k 0..1"""
    x, y = GR[0] + 40 + 66 * (1 - k), GR[1] + 34; TG.tangan(im, cam, tg, (x - 118, y + 26), .46, math.pi / 2 - .16, .35, [.46, .40, .50, .6, .05], u, cermin=-1, gerak=.5)
def geser(u, T, p, M):
    k = eio((u - p['kunci']) / .32); cam, _ = bidik(u, T, (0, (2.35, 500, 900), (2.55, 500, 905)), batas=BR); im = lorong(cam, u, kunci=k, kursi=False, dalam=samar(di_lubang('kt', cam, u, lirik=(-18, 10), sipit=.2, alis=1.2, m=0), .7), gx=ketuk(u, (p['kunci'] + .34,), 5)); _geser(u, k, cam, im, 'tdn'); return cahaya(im, u, _siang(cam, u, (*layar(cam, 520, 900), 700, .72, HANGAT)), **LAMA)
# 7 & 12. janji = balas
XK, SK = 292, .86
K1, K2 = ((1.24, 520, 860), (1.30, 520, 855)), ((1.68, 400, 726), (1.77, 404, 716))
TGG = lambda u: ((GR[0] + 22 - XK) / SK, (GR[1] - 2 - _tl('dn', SK)) / SK + 2 * math.sin(u * 3))
def janji(u, T, p, M):
    b = p['lima']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); g = ketuk(u, (.5, .8), 4); im = lorong(cam, u, kursi=False, gx=g, dalam=di_lubang('kt', cam, u, lirik=(-18, 8), sipit=.2, alis=1.2, m=0, rot=.03)); danu(im, cam, (XK, _tl('dn', SK)), SK, u, kiri=(-122, 424), kanan=TGG(u), depan=('kiri', 'kanan'), kepala=dict(lirik=(20 if n == 0 else campur(18, -20, eio((u - b - .8) / .3)), 4), m=M.m('tamu_pria'), alis=.5, sipit=.44, rot=.03)); return cahaya(im, u, _siang(cam, u, (*layar(cam, 330, 760), 640, .56, HANGAT), (*layar(cam, 700, 580), 300 * cam[0], .50, HANGAT)), **LAMA)
def balas(u, T, p, M):
    b = p['lima']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); g = ketuk(u, (.4, .7, 1.0, 1.9, 2.2), 6); im = lorong(cam, u, lemari=True, gx=g, dalam=di_lubang('dn', cam, u, dy=-30, lirik=(-20, 4), sipit=.04, alis=1.5, m=0, mulut='bp_murung', rot=.03)); karto(im, cam, 'kh', (XK, _tl('kh', SK)), SK, u, kiri=(-122, 424), kanan=TGG(u * .5), depan=('kiri', 'kanan'), senyum=True, kepala=dict(lirik=(20 if n == 0 else campur(18, 0, eio((u - b - .8) / .35)), 5), m=M.m('kakek'), alis=.4, sipit=.18, rot=.03))
    return cahaya(im, u, [(*layar(cam, 320, 740), 600 * cam[0] ** .5, 1.0, FOTO), (*layar(cam, 700, 580), 360 * cam[0] ** .5, .80, HANGAT), (900, 300, 600, .44, PAGI)], biru=.96, jenuh=.64, terang=1.16)
# 8. bel pulang, lalu lupa
def bel(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.36, 540, 830), (1.50, 540, 820)), batas=BR); im = kosong('sk_lonceng', cam); r = .24 * math.sin(math.tau * 1.55 * u) * eio(u / .25) * math.exp(-.25 * u); tempel(im, S['lonceng'], rot=r, cam=cam); return cahaya(im, u, _siang(cam, u, (540, 860, 640, .66, HANGAT)), **LAMA)
def lupa(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.05, 540, 975), (1.16, 590, 930)), batas=BR); g = ketuk(u, (.3, .62, .94, 1.4), 6); q = eio((u + .2) / 3.0); x = campur(420, -190, q); im = lorong(cam, u, kursi=False, gx=g, dalam=di_lubang('kt', cam, u, lirik=(-22, 6), sipit=.12, alis=1.4, m=.3 * abs(math.sin(u * 5)), rot=-.03)); danu(im, cam, (x, _tl('dn', .84) - 9 * abs(math.sin(u * 6))), .84, u, kiri=(-122, 424), kanan=(120, 420), ayun=.06 * math.sin(u * 6), kepala=dict(lirik=(-20, -6), m=0, alis=.6, sipit=.5, rot=-.04)); return cahaya(im, u, _siang(cam, u, (*layar(cam, 700, 590), 420, .62, HANGAT)), biru=campur(.80, 1.0, eio(u / T)), jenuh=.52, terang=campur(1.12, .96, eio(u / T)))
# 9. pintunya sudah Rara buka
def buka_(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.18, 540, 950), (1.28, 550, 940)), batas=BR); s = .74; y = LTG + 20 - 944 * s; im = lorong(cam, u, buka=1, kunci=0); karto(im, cam, 'kh', (694, y), s, u, kiri=(-120, 420), kanan=(120, 420), kepala=dict(lirik=(-20, 12), sipit=.36, alis=1.1, m=0, rot=-.04)); q = eio((u - .1) / .5)
    orang(im, cam, 'r', (280, _tl('r', .96)), .96, u, kiri=(-98, 262), kanan=(178, 118 + 3 * math.sin(u * 2)), tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(28, -10), m=M.m('tamu_anak'), alis=.7, rot=.06)); debu(im, cam, u, 12, 3, (480, 420, 460, 900)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 290, 960), 620, .84 * lampu(u), HANGAT), (*layar(cam, 694, 740), 540, .66, FOTO)), biru=.92, jenuh=.68, terang=1.16)
def pulang(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.90, 694, 610), (2.02, 694, 600)), batas=BR); s = .74; y = LTG + 20 - 944 * s; w = eio((u - .35) / .5); im = lorong(cam, u, buka=1, kunci=0, kursi=False); karto(im, cam, 'kh', (694, y), s, u, kiri=(-120, 420), kanan=(120, 420), senyum=w > .5, kepala=dict(lirik=(-18, 12), sipit=campur(.36, .55, w), alis=.8, m=0, rot=-.05)); debu(im, cam, u, 16, 5, (480, 300, 460, 700)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 694, 590), 720, .86, FOTO)), biru=.86, jenuh=.66, terang=1.16)
# 10. lemari kelas, dikunci dari luar
def kelas(u, T, p, M):
    g = ketuk(u, (.35, .62, .9, 1.25, 1.5), 9); cam, _ = bidik(u, T, (0, (1.03, 540, 975), (1.18, 600, 930)), batas=BR); im = lorong(cam, u, lemari=True, kunci=0, gx=g, dalam=samar(di_lubang('dn', cam, u, dy=-30, lirik=(-16, 6), sipit=.05, alis=1.5, m=0, mulut='bp_murung'), .42)); return cahaya(im, u, [(*layar(cam, 420, 500), 940, 1.0, PAGI), (*layar(cam, 700, 900), 600, .40, HANGAT)], biru=1.0, jenuh=.62, terang=1.12)
def terkunci(u, T, p, M):
    k = eio((u - p['kunci']) / .32); cam, _ = bidik(u, T, (0, (2.35, 500, 900), (2.55, 500, 905)), batas=BR); im = lorong(cam, u, lemari=True, kunci=k, dalam=samar(di_lubang('dn', cam, u, dy=-30, lirik=(-18, 10), sipit=.05, alis=1.5, m=0, mulut='bp_murung'), .5), gx=ketuk(u, (p['kunci'] + .34, p['kunci'] + .8), 7)); _geser(u, k, cam, im, 'tw'); return cahaya(im, u, [(*layar(cam, 420, 860), 820, .96, PAGI), (*layar(cam, 420, 940), 420, .40, FOTO)], biru=.98, jenuh=.62, terang=1.12)
# 11. "Buka! Saya di dalam!" = bingkai pertama, orangnya lain
def dalam_(u, T, p, M):
    g = ketuk(u, (.05, .4, .75, 1.1, 1.5), 6); cam = jaga((2.8 + .10 * u, 700, 575, 540, 930), BR); im = lorong(cam, u, lemari=True, gx=g, dalam=di_lubang('dn', cam, u, dy=-34, lirik=(16 * math.sin(u * 2.6), 5), sipit=.02, alis=1.6, m=M.m('tamu_pria'), mulut='bp_murung', rot=.03 * math.sin(u * 5))); return cahaya(im, u, [(540, 880, 760, 1.10 * lampu(u, 2), HANGAT), (140, 300, 620, .50, PAGI), (940, 1600, 600, .34, DINGIN)], biru=.96, jenuh=.64, terang=1.14)
# 13. Ratih: masih ada yang menunggu dibuka
def radio(u, T, p, M):
    c = (1.0, 540, 960, 540, 960); isi = lorong(c, u, lemari=True, gx=ketuk(u, (.5, .85, 2.0, 2.35, 3.4), 6), dalam=di_lubang('dn', c, u, dy=-30, lirik=(-18, 6), sipit=.05, alis=1.5, m=0, mulut='bp_murung')); karto(isi, c, 'kh', (XK, _tl('kh', SK)), SK, u, kiri=(-122, 424), kanan=TGG(u * .5), depan=('kiri', 'kanan'), senyum=True, kepala=dict(lirik=(2, 6), m=0, alis=.4, sipit=.16 + kedip(u, 1, 2.4), rot=.02)); isi = cahaya(isi, u, [(320, 740, 620, 1.0, FOTO), (700, 600, 460, .86, HANGAT), (540, 1500, 800, .56, HANGAT)], biru=.96, jenuh=.66, terang=1.20); KAM.clear(); return panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8), redup=.92 - .30 * eio((u - T + 2.25) / .55))
ADEGAN = dict(awal=awal, getar=getar_, tanya=tanya, salah=salah, malam=malam, suara=suara, panggil=panggil, kenal=kenal, kosong=kosong_, lalu=lalu, geser=geser, janji=janji, bel=bel, lupa=lupa, buka=buka_, pulang=pulang, kelas=kelas, terkunci=terkunci, dalam=dalam_, balas=balas, radio=radio)
def sampul():
    cam = jaga((2.75, 700, 520, 540, 960), BR); im = lorong(cam, 1.6, nama=False, dalam=di_lubang('kh', cam, 1.6, lirik=(0, 5), sipit=.08, alis=.8, m=0)); return cahaya(im, .9, [(540, 1060, 780, 1.10, FOTO), (140, 420, 620, .60, HANGAT), (940, 1660, 620, .48, HANGAT)], biru=.94, jenuh=.70, terang=1.18)
SAMPUL = dict(teks=('MASIH', 'DI DALAM'), y=392)
