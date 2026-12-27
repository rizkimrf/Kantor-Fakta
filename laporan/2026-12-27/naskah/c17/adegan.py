"""CERITA 17 'Udah Makan Kok' (Purwokerto 1996). Susunan 'janji' (Paman berdiri di telepon, Mbah duduk di meja dengan piring kosong) = susunan 'balas' (Mbah berdiri di telepon, Paman duduk di meja dengan piring kosong): SAMA, orangnya bertukar.
Denah: DAPUR = jendela kiri atas, rak panci tengah, telepon dinding kanan, meja makan depan kiri. RUANG DEPAN = pintu bertirai ke dapur di tengah.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from dapur import *
BR = (0, 0, W, H); XM, XT = 300, 742; SM, ST = .86, .84; YM = 850                 # yang duduk (x, skala, pangkal leher), yang berdiri di telepon
PIR = (XM + 10, MEJA - 6)
def _tl(n, s): return KAKI - (676 if n == 'r' else 944) * s
def _malam(cam, u, *L): return [(*layar(cam, 220, 500), 460 * cam[0] ** .5, .42, DINGIN), *L]
def _pagi(cam, *L): return [(*layar(cam, 220, 500), 640 * cam[0] ** .5, .95, PAGI), *L]
# 1a. detik 0: Mbah berpupil sendok di depan piring kosong
def awal(u, T, p, M):
    cam = jaga((1.0 + .022 * u, 540, 960, 540, 960), BR); im = (dapur(jaga((1.5, 440, 860, 540, 960), BR), u) * .74).astype(np.uint8); mbah(im, cam, 'mx', (540, 1150), 1.50, u, kepala=dict(lirik=(3 * math.sin(u * 1.3), 4), sipit=.16 + kedip(u + .6, 0, 2.2), alis=1.1, rot=.02 * math.sin(u * 1.6)), kaki=None, kiri=(-186, 372), kanan=(186, 372))
    tempel(im, S['pb_kosong'], dy=1760 - 1010, sx=1.05, cam=cam); k = ketukan(u, (.12, .55, .98, 1.4)); sendok(im, cam, (830, 1560 - 70 * k), .95, -2.35 + .10 * k); return cahaya(im, u, [(540, 820, 720, .98, FOTO), (540, 1640, 560, .62, HANGAT), (140, 420, 560, .34, HANGAT)], biru=.88, jenuh=.72, terang=1.14)
# 1b. sendok mengetuk sendiri, tidak ada orangnya
def _dekat(cam, u, waktu, tangan_=0.0):
    im = kosong('mj17', cam); tempel(im, S['pb_kosong'], dy=1000 - 1010, sx=1.25, cam=cam); k = ketukan(u, waktu, .22); x, y = 690, 738 - 104 * k; r = -2.45 + .16 * k; sendok(im, cam, (x + 170, y - 40), 1.05, r)
    if tangan_ > .02: lp = im.copy(); TG.tangan(lp, cam, 'tw', (x + 282, y - 232), .92, math.pi + .50, .2, [.72, .80, .86, .9, .5], u, gerak=.4); im = cv2.addWeighted(lp, tangan_, im, 1 - tangan_, 0)
    return im
def bunyi(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.10, 540, 930), (1.20, 540, 940)), batas=BR); im = _dekat(cam, u, (.2, .62, 1.04, 1.46)); return cahaya(im, u, [(540, 900, 780, .82 * lampu(u), HANGAT), (160, 300, 560, .40, DINGIN)], biru=.95, jenuh=.68, terang=1.14)
# 1c. ruang depan: Rara menunjuk dapur, Paman tidak peduli
def tanya(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.06, 540, 985), (1.12, 540, 980)), batas=BR); im = ruang_depan17(cam, u); orang(im, cam, 'pm', (850, _tl('pm', .82)), .82, u + 1, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(campur(-20, 20, eio((u - .8) / .3)), 6), m=0, alis=.2, sipit=.7, rot=.02)); h = orang(im, cam, 'r', (236, _tl('r', .96)), .96, u, kiri=(-98, 262), kanan=(170, 98 + 3 * math.sin(u * 3)), tkanan=None, depan=('kiri', 'kanan'), kepala=dict(lirik=(28, -6), m=M.m('tamu_anak'), alis=.9, rot=.05)); hx, hy, r = h['kanan']; TG.tangan(im, cam, 'tr', (hx, hy), .34, r + math.pi, .3, [.0, .95, 1.0, 1.0, .8], u, potong=1266)
    return cahaya(im, u, [(*layar(cam, 545, 700), 460, .74, HANGAT), (*layar(cam, 300, 950), 640, .92 * lampu(u), HANGAT), (*layar(cam, 850, 760), 560, .86, HANGAT)], biru=.98, jenuh=.72, terang=1.14)
# 2. "Cicak itu, Ra. Tidur sana."
def salah(u, T, p, M):
    b = p['tidur']; cam, n = bidik(u, T, (0, (1.62, 742, 720), (1.70, 742, 712)), (b - .08, (1.90, 760, 670), (1.98, 760, 664)), batas=BR); im = ruang_depan17(cam, u); orang(im, cam, 'pm', (800, _tl('pm', .84)), .84, u, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(-20 if n == 0 else campur(-18, 22, eio((u - b - .5) / .3)), 6), m=M.m('tamu_pria'), alis=.1, sipit=.74, rot=-.02)); return cahaya(im, u, [(*layar(cam, 800, 700), 780, 1.04 * lampu(u), HANGAT), (*layar(cam, 545, 700), 420, .60, HANGAT)], biru=.92, jenuh=.72, terang=1.12)
# 3. Rara mengintip; sendoknya makin cepat dan tangannya terlihat
def intip(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.60, 545, 760), (1.70, 545, 764)), batas=BR); im = kosong('bg_ruang', cam); tempel(im, S['pt_isi'], cam=cam); q = eio((u + .1) / .6); x, y, w, h = PT17; im = (im * .55).astype(np.uint8); lp = im.copy(); orang(lp, cam, 'r', (campur(630, 600, q), 846), .565, u, kiri=(-96, 262), kanan=(96, 262), kepala=dict(lirik=(-14, 10), m=0, rot=-.05, alis=1.1)); a, b = layar(cam, x, y), layar(cam, x + w, y + h); s = np.s_[max(0, int(a[1])):max(0, int(b[1])), max(0, int(a[0])):max(0, int(b[0]))]; im[s] = lp[s]
    tempel(im, S['pt_tirai'], dx=-150 * q, sx=1 - .28 * q, sy=1, cam=cam); return cahaya(im, u, [(*layar(cam, 560, 760), 640, 1.10 * lampu(u), HANGAT), (900, 400, 560, .34, DINGIN)], biru=1.0, jenuh=.68, terang=1.18)
def ting(u, T, p, M):
    a, b, c, d = p['piring'], p['ting1'], p['ting2'], p['makin']; w = [a, (a + b) / 2, b, (b + c) / 2, c, c + .5, *[d + .24 * i for i in range(9)]]; cam, _ = bidik(u, T, (0, (1.10, 540, 930), (1.34, 580, 880)), batas=BR); im = _dekat(cam, u, w, .96 * eio((u - c - .2) / 1.0)); return cahaya(im, u, [(540, 900, 780, .80 * lampu(u, 2), HANGAT), (900, 340, 560, .44 * eio((u - c) / 1.0), FOTO), (160, 300, 560, .36, DINGIN)], biru=.98, jenuh=.64, terang=1.14)
# 4. "Lapar." -> menerkam
def lapar(u, T, p, M):
    lj = eio((u - T + .40) / .18); cam = (1, 540, 960, 540, 960); im = (dapur(jaga((1.6, 440, 860, 540, 960), BR), u) * (.72 - .5 * lj)).astype(np.uint8); s = 1.74 + .08 * eio(u / T) + 1.10 * lj; mbah(im, cam, 'mx', (540, 1270 + 300 * lj), s, u, sendok_=lj <= 0, kepala=dict(lirik=(0, 4), sipit=campur(.24, 0, lj), alis=1.0 + .4 * lj, m=max(M.m('kakek'), .95 * lj), rot=.04 * (1 - lj)), kaki=None, kiri=(-120, 420), kanan=(120, 420)); return cahaya(im, u, [(540, 900, 820, 1.10, FOTO), (180, 300, 560, .34, HANGAT)], biru=.82, jenuh=.66, terang=1.14)
# 5. Rara mengenalinya
def _di_meja(im, cam, u, n, isi='kosong', tg=((-96, 262), (96, 262)), **k):
    """orang duduk di belakang meja, piring di depannya"""
    f = mbah if n in ('mb', 'mx') else orang; o = f(im, cam, n, (XM, YM), SM, u, kiri=tg[0], kanan=tg[1], kaki=None, depan=('kiri', 'kanan'), **k); meja(im, cam); isi and piring(im, cam, PIR, isi); return o
def kenal(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.22, 548, 900), (1.29, 548, 890)), batas=BR); im = dapur(cam, u); _di_meja(im, cam, u, 'mx', kepala=dict(lirik=(18, 8), sipit=.36, alis=1.1, rot=.04)); orang(im, cam, 'r', (762, _tl('r', .96)), .96, u, kiri=(-168, 104 + 4 * math.sin(u * 2)), kanan=(98, 262), tkiri='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(-28, campur(-8, 12, eio((u - p['piring']) / .4))), m=M.m('tamu_anak'), alis=.9, rot=-.07)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 760, 960), 620, 1.0 * lampu(u), HANGAT), (*layar(cam, 300, 760), 520, .86, FOTO)), biru=.90, jenuh=.70, terang=1.14)
# 6. "Belum dikasih, Nduk. Dari kemarin."
def belum(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.82, 304, 740), (1.98, 304, 732)), batas=BR); im = dapur(cam, u); _di_meja(im, cam, u, 'mx', kepala=dict(lirik=(14, 4), m=M.m('kakek'), sipit=.44, alis=1.3, rot=.04 + .02 * math.sin(u * 1.6))); return cahaya(im, u, [(*layar(cam, 304, 700), 760, 1.0, FOTO), (900, 1540, 620, .46, HANGAT)], biru=.86, jenuh=.68, terang=1.16)
def kemarin(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.5, 316, 1215), (2.7, 316, 1212)), batas=BR); im = dapur(cam, u); _di_meja(im, cam, u, 'mx', kepala=dict(lirik=(0, 14))); return cahaya(im, u, [(*layar(cam, 316, 1100), 760, .78 * lampu(u), HANGAT), (540, 300, 560, .40, FOTO)], biru=.92, jenuh=.66, terang=1.14)
# 7. dulu: telepon dari Ibu
LAMA = dict(biru=.80, jenuh=.50, terang=1.14)
def telepon(u, T, p, M):
    g = 2.2 * math.sin(u * 75) * (1 if (u % 1.1) < .72 else 0); cam, _ = bidik(u, T, (0, (2.0, 800, 620), (2.2, 820, 610)), batas=BR); im = dapur(cam, u, pagi=True, getar_=g); return cahaya(im, u, [(*layar(cam, 940, 580), 720, 1.06, HANGAT), (120, 500, 560, .5, PAGI)], **LAMA)
def _di_telepon(im, cam, u, n, m, lirik, **kp):
    """berdiri di telepon, gagang di telinga kanan"""
    y = _tl(n, ST); tempel(im, S['dp_gantung'], cam=cam); tg = (178, -96 + 3 * math.sin(u * 2)); f = mbah if n in ('mb', 'mx') else orang; sy = kp.pop('senyum', None); ex = dict(senyum=True) if sy else {}; f(im, cam, n, (XT, y), ST, u, kiri=(-122, 424), kanan=tg, depan=('kiri',), tanpa=('kanan',), kepala=dict(m=m, lirik=lirik, rot=.05, **kp), **ex); gagang(im, cam, (XT + 176 * ST, y - 232 * ST), .74, .10); orang_lengan(im, cam, n, (XT, y), ST, u, 'kanan', tg, siku=(None, None))
def angkat(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.12, 572, 930), (1.17, 574, 925)), batas=BR); im = dapur(cam, u, pagi=True, gagang=False); _di_telepon(im, cam, u, 'pm', 0, (campur(20, -20, eio((u - .5) / .3)), 4), sipit=.6, alis=.2); _di_meja(im, cam, u, 'mb', tg=((-96, 262), (236, 92 + 3 * math.sin(u * 2.2))), tkanan='buka', kepala=dict(lirik=(20, -6), sipit=.4, alis=1.2, rot=.05)); return cahaya(im, u, _pagi(cam, (*layar(cam, 600, 800), 860, .84, HANGAT)), **LAMA)
# 8 & 12. janji = balas
K1, K2 = ((1.18, 572, 900), (1.23, 576, 892)), ((1.66, 742, 700), (1.76, 746, 690))
def janji(u, T, p, M):
    b = p['tadi']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = dapur(cam, u, pagi=True, gagang=False); _di_telepon(im, cam, u, 'pm', M.m('tamu_pria'), (-18 if n == 0 else campur(-16, 20, eio((u - b - .7) / .3)), 6), sipit=.6, alis=.3); _di_meja(im, cam, u, 'mb', kepala=dict(lirik=(18, 2), sipit=.42, alis=1.3, rot=-.04)); return cahaya(im, u, _pagi(cam, (*layar(cam, 600, 800), 860, .88, HANGAT)), **LAMA)
def balas(u, T, p, M):
    b = p['tadi']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = dapur(cam, u, pagi=True, gagang=False); _di_telepon(im, cam, u, 'mx', M.m('kakek'), (-18 if n == 0 else campur(-16, 0, eio((u - b - .7) / .35)), 5), sipit=.22, alis=.4, senyum=True); _di_meja(im, cam, u, 'pm', kepala=dict(lirik=(22, -6), m=0, mulut='bp_murung', sipit=.10, alis=1.5, rot=.05))
    return cahaya(im, u, _pagi(cam, (*layar(cam, 742, 700), 560 * cam[0] ** .5, .78, FOTO), (*layar(cam, 300, 800), 520 * cam[0] ** .5, .50, HANGAT)), biru=.96, jenuh=.64, terang=1.12)
# 9. nasi Rara
def nasi(u, T, p, M):
    q = eio((u - .1) / .7); cam, _ = bidik(u, T, (0, (1.22, 548, 900), (1.29, 548, 895)), batas=BR); im = dapur(cam, u); mbah(im, cam, 'mx', (XM, YM), SM, u, kiri=(-96, 262), kanan=(96, 262), kaki=None, depan=('kiri', 'kanan'), kepala=dict(lirik=(campur(16, 8, q), 12), sipit=.30, alis=1.2, rot=.04)); s = .96; x, y = 762, _tl('r', s); orang(im, cam, 'r', (x, y), s, u, kiri=(-96, 220), kanan=(98, 262), tanpa=('kiri',), depan=('kanan',), kepala=dict(lirik=(-28, 8), m=M.m('tamu_anak'), alis=.7, rot=-.06)); meja(im, cam)
    pxy = (campur(560, 432, q), campur(1010, MEJA - 6, q)); tg = ((pxy[0] + 96 - x) / s, (pxy[1] - 34 - y) / s); piring(im, cam, pxy, 'nasi', 1.0); uap(im, cam, u, (pxy[0], pxy[1] - 130), .8); orang_lengan(im, cam, 'r', (x, y), s, u, 'kiri', (max(-262, tg[0]), tg[1]), siku=(None, None)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 760, 960), 640, 1.02 * lampu(u), HANGAT), (*layar(cam, 300, 760), 500, .80, FOTO)), biru=.90, jenuh=.72, terang=1.14)
def hangat(u, T, p, M):
    w = eio((u - .15) / .5); cam, _ = bidik(u, T, (0, (1.50, 340, 935), (1.57, 336, 940)), batas=BR); im = dapur(cam, u); _di_meja(im, cam, u, 'mx', 'nasi', senyum=w > .5, kepala=dict(lirik=(campur(0, 12, w), campur(14, 6, w)), sipit=campur(.34, .55, w), alis=.8, rot=.03)); uap(im, cam, u, (PIR[0], PIR[1] - 120), .8); return cahaya(im, u, [(*layar(cam, 312, 780), 720, .96, FOTO), (*layar(cam, 312, 1130), 460, .74 * lampu(u), HANGAT)], biru=.88, jenuh=.72, terang=1.14)
# 10. suapan Paman hilang
def _suap(im, cam, u, q, isi, sisa=1.0, **kp):
    """q 0 = sendok di piring, 1 = di depan mulut; isi = nasi di sendok 0..1"""
    tg = (campur(74, 62, q), campur(236, 132, q)); orang(im, cam, 'pm', (XM, YM), SM, u, kiri=(-96, 262), kanan=tg, kaki=None, tanpa=('kanan',), depan=('kiri',), kepala=kp); meja(im, cam); kos = im.copy() if sisa < .99 else None; kos is not None and piring(kos, cam, PIR, 'kosong', 1.0); piring(im, cam, PIR, 'nasi', 1.0)
    if sisa < .99: im[:] = cv2.addWeighted(im, sisa, kos, 1 - sisa, 0)
    hx, hy = XM + tg[0] * SM, YM + tg[1] * SM; r = campur(-2.2, -.52, q); sendok(im, cam, (hx + 4, hy + 6), .47, r); ux, uy = hx + 4 + 400 * .47 * math.sin(r), hy + 6 - 400 * .47 * math.cos(r); isi > .02 and tempel(im, S['dp_suap'], dx=ux - 540, dy=uy - 14 - 960, sx=1.0, cam=cam, alpha=isi); orang_lengan(im, cam, 'pm', (XM, YM), SM, u, 'kanan', tg, siku=(None, None))
def suapan(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.36, 410, 900), (1.46, 400, 890)), batas=BR); im = dapur(cam, u, pagi=True); q = eio((u - .45) / 1.0); _suap(im, cam, u, q, 1.0, lirik=(campur(6, -4, q), 14), m=.55 * eio((u - 1.0) / .4), mulut='bp_murung', alis=.4, sipit=.45); return cahaya(im, u, _pagi(cam, (*layar(cam, 320, 900), 760, .80, HANGAT)), biru=1.0, jenuh=.70, terang=1.10)
def hilang(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.0, 290, 790), (2.16, 290, 784)), batas=BR); im = dapur(cam, u, pagi=True); a = 1 - eio((u - .35) / .35); e = eio((u - .75) / .3); _suap(im, cam, u, 1.0, a, 1 - eio((u - 1.1) / .7), lirik=(-6, campur(14, 12, e)), m=.55 * (1 - e), mulut='bp_murung', alis=campur(.4, 1.5, e), sipit=campur(.45, .06, e)); return cahaya(im, u, _pagi(cam, (*layar(cam, 290, 780), 760, .84, HANGAT)), biru=1.0, jenuh=.68, terang=1.10)
# 11. "Mbak, saya lapar! Tolong!" gagangnya sudah dipegang orang lain
def tolong(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.18, 572, 900), (1.22, 574, 895)), batas=BR); im = dapur(cam, u, pagi=True, gagang=False); lp = im.copy(); v = eio((u - .02) / .45); _di_telepon(lp, cam, u, 'mx', 0, (-18, 6), sipit=.24, alis=.6); im = cv2.addWeighted(lp, v, im, 1 - v, 0); v < .98 and gagang(im, cam, (XT + 176 * ST, _tl('pm', ST) - 232 * ST), .74, .10)
    g = math.sin(u * 7); _di_meja(im, cam, u, 'pm', tg=((-96, 262), (226, 92 + 8 * g)), tkanan='buka', kepala=dict(lirik=(22, -10), m=M.m('tamu_pria'), mulut='bp_murung', sipit=.04, alis=1.6, rot=.05 + .015 * g)); return cahaya(im, u, _pagi(cam, (*layar(cam, 300, 800), 620, .82, HANGAT), (*layar(cam, 742, 700), 480, .66 * v, FOTO)), biru=1.0, jenuh=.64, terang=1.10)
# 13. Ratih: piringnya masih kosong
def radio(u, T, p, M):
    c = (1.18, 470, 930, 540, 960); isi = dapur(c, u); k = ketukan(u, (.4, 1.0, 1.6, 2.6, 3.2, 3.8)); tg = (118, 172 - 24 * k); mbah(isi, c, 'mx', (XM + 60, YM), SM, u, kiri=(-96, 262), kanan=tg, kaki=None, tanpa=('kanan',), depan=('kiri',), kepala=dict(lirik=(0, 6), sipit=.24 + kedip(u, 1, 2.4), alis=1.1, m=0, rot=.02)); meja(isi, c); piring(isi, c, (XM + 60, MEJA - 6), 'kosong'); hx, hy = XM + 60 + tg[0] * SM, YM + tg[1] * SM; sendok(isi, c, (hx + 6, hy + 4), .34, -2.35 + .1 * k); orang_lengan(isi, c, 'mx', (XM + 60, YM), SM, u, 'kanan', tg, siku=(None, None))
    isi = cahaya(isi, u, [(*layar(c, 360, 760), 640, .74, FOTO), (*layar(c, 360, 1140), 520, .46, HANGAT), (880, 500, 560, .40, HANGAT)], biru=.96, jenuh=.70, terang=1.12); KAM.clear(); return panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8), redup=.92 - .30 * eio((u - T + 2.25) / .55))
ADEGAN = dict(awal=awal, bunyi=bunyi, tanya=tanya, salah=salah, intip=intip, ting=ting, lapar=lapar, kenal=kenal, belum=belum, kemarin=kemarin, telepon=telepon, angkat=angkat, janji=janji, nasi=nasi, hangat=hangat, suapan=suapan, hilang=hilang, tolong=tolong, balas=balas, radio=radio)
def sampul():
    cam = (1.0, 540, 960, 540, 960); im = (dapur(jaga((1.5, 440, 860, 540, 960), BR), 1.6) * .80).astype(np.uint8); mbah(im, cam, 'mx', (540, 1400), 1.42, 1.6, kepala=dict(lirik=(0, 4), sipit=.12, alis=1.1, rot=.02), kaki=None); return cahaya(im, 1.6, [(540, 1100, 760, 1.0, FOTO), (140, 420, 620, .52, HANGAT), (940, 1660, 620, .46, HANGAT)], biru=.92, jenuh=.74, terang=1.16)
SAMPUL = dict(teks=('DARI KEMARIN', 'BELUM MAKAN'), y=392)
