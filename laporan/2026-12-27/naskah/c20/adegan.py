"""CERITA 20 'Bukan Aku' (Bogor 1997). Susunan 'tuduh' (Mas Danu di kiri menunjuk Pak Min yang memegang sapu di depan kaca) = susunan 'balas' (Pak Min di kiri menunjuk Mas Danu yang memegang sapu di dalam kaca): SAMA, orangnya bertukar.
Denah: kaca besar di kanan, meja bunga dan lukisan di kiri. Yang tampak di kaca: dinding seberang (pintu, lampu gantung). Pak Min HANTU hanya ada di dalam kaca sampai ada yang menggantikannya.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from kaca20 import *
BR = (0, 0, W, H); C1 = (1.0, 540, 960, 540, 960)
def _y(n, s): return berdiri('r' if n == 'r' else 'om', s)
_yk = lambda n, s: 1376 - (676 if n == 'r' else 944) * s         # telapak kaki di lantai yang tampak di dalam kaca
def _malam(cam, u, *L): return [(*layar(cam, 200, 700), 760 * cam[0] ** .5, .60 * lampu(u), HANGAT), (*layar(cam, 705, 760), 620 * cam[0] ** .5, .48, FOTO), (980, 260, 520, .28, DINGIN), *L]
def _pagi(cam, u, *L): return [(*layar(cam, 160, 420), 900 * cam[0] ** .5, .90, PAGI), (*layar(cam, 705, 900), 700, .60, HANGAT), *L]
def _ayun(u): return .15 * math.sin(u * 3.2)
def _min(q, cam, u, x=760, y=700, s=.60, a=None, **kp): pakmin(q, cam, 'mh', (x, y), s, u, sapu_=_ayun(u) if a is None else a, kepala=kp)
# 1a. detik 0: punggung Rara; di pantulannya ada Pak Min tepat di belakangnya, menatap keluar
CA = (1.92, 705, 730, 540, 960)
def _cermin(cam, u, r=(625, 850, .50), pm=(790, 700, .60), kp=None, kr=None, a=None):
    def isi(q): _min(q, cam, u, *pm, a, **(kp or {})); rara_pantul(q, cam, r[:2], r[2], u, kepala=dict(**(kr or {})))
    return ruang20(cam, u, isi, meja=False)
def awal(u, T, p, M):
    cam = jaga((CA[0] + .03 * u, 705, 730, 540, 960), BR); im = _cermin(cam, u, kp=dict(lirik=(campur(-18, 0, eio((u - .3) / .35)), 4), sipit=.22, alis=.8), kr=dict(lirik=(22, -10), m=M.m('tamu_anak'), alis=1.3)); rara_punggung(im, C1, (250, 1660), 1.05, u, .02); return cahaya(im, u, [(620, 820, 780, 1.0, FOTO), (180, 1500, 560, .62, HANGAT), (960, 300, 520, .28, DINGIN)], biru=.96, jenuh=.80, terang=1.18)
# 1b. Mas Danu membelakangi kaca
def tanya(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.015, 540, 962), (1.045, 540, 958)), batas=BR); im = ruang20(cam, u, lambda q: _min(q, cam, u, 815, _y('om', .60) - 70, .60, lirik=(-6, 6), sipit=.4), meja=False); s = .76; yd = _y('om', s); bola(im, cam, (506 + 150 * s, yd + 456 * s), .80 * s, .04 * math.sin(u * 2)); danu(im, cam, (506, yd), s, u + 1, kiri=(-120, 420), kanan=(116, 392), kepala=dict(lirik=(-22, 8), m=0, alis=.8, sipit=.36, rot=-.03)); orang(im, cam, 'r', (212, _y('r', .78)), .78, u, kiri=(-98, 262), kanan=(136, 96 + 3 * math.sin(u * 4)), tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(28, -6), m=M.m('tamu_anak'), alis=1.2, rot=.05)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 300, 900), 620, .40, HANGAT)), biru=.98, jenuh=.80, terang=1.16)
# 2. Rara mundur, yang di kaca maju
def mundur(u, T, p, M):
    q = eio((u - T * .30) / .45); cam, _ = bidik(u, T, (0, (1.30, 560, 880), (1.34, 560, 880)), batas=BR); s = campur(.92, 1.10, q); yr = campur(700, 690, q); im = ruang20(cam, u, lambda l: (_min(l, cam, u, 836, _yk('om', .66), .66, 0.0, lirik=(-10, 6), sipit=.3), rara_pantul(l, cam, (campur(640, 652, q), _yk('r', campur(.74, .64, q))), campur(.74, .64, q), u, kepala=dict(lirik=(24, -8), m=0, alis=1.4))), meja=False); rara_belakang(im, cam, (campur(340, 316, q), campur(800, 880, q)), s, u, kiri=(-98, 266), kanan=(98, 266)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 320, 980), 620, .56, HANGAT)), biru=1.0, jenuh=.76, terang=1.18)
def maju(u, T, p, M):
    q = eio((u - p['maju']) / .30); q2 = eio((u - p['maju'] - .55) / .30); s = .60 + .20 * q + .16 * q2; cam, _ = bidik(u, T, (0, (1.80, 705, 800), (1.94, 705, 790)), batas=BR); im = ruang20(cam, u, lambda l: _min(l, cam, u, 720 - 10 * q, 690 + 50 * q + 62 * q2, s, .05 * (1 - q), lirik=(0, 6), sipit=.26, alis=.9), meja=False); return cahaya(im, u, [(*layar(cam, 705, 720), 760, 1.0, FOTO), (140, 1500, 600, .50, HANGAT), (980, 260, 520, .30, DINGIN)], biru=1.0, jenuh=.74, terang=1.18)
# 3. "Bukan saya, Non." -> wajahnya menempel di kaca
def terkam(u, T, p, M):
    lj = eio((u - T + .42) / .18); cam = jaga((2.3 + .1 * eio(u / T) + .5 * lj, 705, 700, 540, 930), BR); im = ruang20(cam, u, None, meja=False, redup=1 - .6 * lj); s = 1.45 + .10 * eio(u / T) + 1.25 * lj; b = im.copy(); pakmin(im, C1, 'mh', (540, 1284 + 352 * lj), s, u, tanpa=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(0, 4), sipit=campur(.30, 0, lj), alis=1.0 + .4 * lj, m=max(M.m('kakek'), .95 * lj), rot=.03 * math.sin(u * 1.4) * (1 - lj))); [orang_lengan(im, C1, 'mh', (540, 1284 + 352 * lj), s, u, q, (sg * campur(268, 206, lj), campur(36, -6, lj)), **{'t' + q: 'buka'}) for q, sg in (('kiri', -1), ('kanan', 1))]
    x0, x1 = (int(max(0, min(W, layar(cam, q, 0)[0]))) for q in (KC[0], KC[0] + KC[2])); b[:, x0:x1] = im[:, x0:x1]; tempel(b, S['k20_kilat'], cam=cam, alpha=.8); return cahaya(b, u, [(540, 900, 860, 1.10, FOTO), (540, 1640, 560, .40, HANGAT)], biru=.88, jenuh=.74, terang=1.12)
# 4. Rara mengenalinya
def kenal(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.30, 540, 860), (1.38, 540, 855)), batas=BR); im = ruang20(cam, u, lambda l: _min(l, cam, u, 740, 740, .80, 0.0, lirik=(-20, 6), sipit=.34, alis=1.2, rot=-.03), meja=False); orang(im, cam, 'r', (300, 820), .94, u, kaki=None, kiri=(-98, 262), kanan=(178, 80 + 3 * math.sin(u * 2)), tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(28, campur(-4, 4, eio((u - 1.0) / .4))), m=M.m('tamu_anak'), alis=1.1, rot=.05)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 300, 800), 620, .38 * lampu(u), HANGAT)), biru=.96, jenuh=.80, terang=1.18)
# 5. "Saya cuma nyapu pecahannya. Sumpah."
def nyapu(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.44, 700, 960), (1.54, 705, 985)), batas=BR)
    def isi(l): _min(l, cam, u, 700, 700, .72, .22 * math.sin(u * 3.6), lirik=(-4, 14), sipit=.5, alis=1.0, m=M.m('kakek')); tempel(l, S['k20_pecah'], dx=10 * math.sin(u * 3.6), dy=-190, sx=.8, cam=cam)
    im = ruang20(cam, u, isi, meja=False); return cahaya(im, u, [(*layar(cam, 705, 900), 860, 1.02, FOTO), (140, 1500, 560, .40, HANGAT)], biru=1.0, jenuh=.74, terang=1.18)
def sumpah(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.20, 705, 700), (2.32, 705, 694)), batas=BR); im = ruang20(cam, u, lambda l: _min(l, cam, u, 705, 780, .84, 0.0, lirik=(-16, 4), sipit=.24, alis=1.5, m=M.m('kakek'), rot=.03), meja=False); return cahaya(im, u, [(540, 880, 800, 1.04, FOTO), (160, 1600, 560, .40, HANGAT)], biru=.94, jenuh=.76, terang=1.18)
# 6 & 12. tuduh = balas
XA, SA, XB, SB = 292, .84, 740, .78
K1, K2 = ((1.06, 540, 965), (1.11, 540, 960)), ((1.60, 390, 700), (1.68, 392, 694))
LAMA = dict(biru=.80, jenuh=.56, terang=1.14)
def _lama(cam, u, *L): return [(*layar(cam, 160, 460), 900 * cam[0] ** .5, .92, PAGI), (*layar(cam, 640, 900), 760, .74, HANGAT), *L]
def tuduh(u, T, p, M):
    b = p['tuh']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = ruang20(cam, u, None, retak=True, meja=False); tempel(im, S['k20_pecah'], cam=cam); pakmin(im, cam, 'mn', (XB, _y('om', SB)), SB, u, sapu_=.04 * math.sin(u * 2), kepala=dict(lirik=(-20, 4), sipit=.26, alis=1.4, m=0)); y = _y('om', SA); bola(im, cam, (XA - 146 * SA, y + 452 * SA), .80 * SA); q = 0 if n == 0 else .97 + .03 * math.sin(u * 2.6)
    h = danu(im, cam, (XA, y), SA, u, tkanan='bulat' if n == 0 else None, kiri=(-116, 392), kanan=(campur(180, 330, q), campur(300, 96, q)), depan=('kiri', 'kanan'), kepala=dict(lirik=(0 if n == 0 else campur(0, 22, eio((u - b - .5) / .3)), 4), m=M.m('tamu_pria'), alis=.4, sipit=.52, rot=.02)); n and tunjuk(im, cam, h, 'tdn', .34, u); return cahaya(im, u, _lama(cam, u), **LAMA)
def balas(u, T, p, M):
    b = p['tuh']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR)
    def isi(l): danu(l, cam, (XB - 20, 660), .74, u, tanpa=('kiri', 'kanan'), kepala=dict(lirik=(-20, 2), alis=1.6, sipit=.03, m=0, mulut='bp_murung', rot=.02 * math.sin(u * 5))); pegang_sapu(l, cam, 'dn', (XB - 20, 660), .74, u, .05 * math.sin(u * 6))
    im = ruang20(cam, u, isi, meja=False); y = _y('om', SA); q = 0 if n == 0 else .97 + .03 * math.sin(u * 2.6); h = pakmin(im, cam, 'mh', (XA, y), SA, u, senyum=True, tkanan='bulat' if n == 0 else None, kiri=(-120, 420), kanan=(campur(180, 330, q), campur(300, 96, q)), depan=('kiri', 'kanan'), kepala=dict(lirik=(16 if n == 0 else campur(20, 0, eio((u - b - .5) / .3)), 5), m=M.m('kakek'), alis=.4, sipit=.30, rot=.02)); n and tunjuk(im, cam, h, 'tw', .34, u)
    return cahaya(im, u, [(*layar(cam, XA, 720), 600 * cam[0] ** .5, .72, FOTO), (*layar(cam, 720, 760), 560 * cam[0] ** .5, .74, HANGAT), (120, 260, 560, .50, PAGI)], biru=.96, jenuh=.76, terang=1.14)
# 7. bolanya masih di tangan Mas Danu
def bolanya(u, T, p, M):
    b = p['mas']; x, y, s = 540, 700, 1.0; cam, n = bidik(u, T, (0, (2.20, 420, 1150), (2.45, 414, 1152)), (b - .10, (1.62, 540, 560), (1.72, 540, 552)), batas=BR); im = kosong('k20_ruang', cam); bola(im, cam, (x - 152, y + 470), .92, .05 * math.sin(u * 2)); danu(im, cam, (x, y), s, u, kiri=(-118, 396), kanan=(120, 420), depan=('kiri', 'kanan'), kepala=dict(lirik=(campur(0, -22, eio((u - b - .3) / .3)), campur(4, 12, eio((u - b - .3) / .3))), alis=.3, sipit=.6, m=0)); return cahaya(im, u, [(*layar(cam, 440, 1140 if n == 0 else 560), 760, .98, HANGAT), (140, 300, 620, .56, PAGI)], biru=.84, jenuh=.66, terang=1.16)
# 8. "Rara percaya, Pak. Keluar, ya."
def percaya(u, T, p, M):
    q = 1; w = 3 * math.sin(u * 1.6); cam, _ = bidik(u, T, (0, (1.34, 525, 830), (1.44, 520, 822)), batas=BR); im = ruang20(cam, u, lambda l: pakmin(l, cam, 'mh', (745, 740), .80, u, kiri=(-232, 86 - w), kanan=(120, 420), tkiri='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(-20, 6), sipit=campur(.3, .44, q), alis=1.3, m=0, rot=-.04)), meja=False); orang(im, cam, 'r', (330, 800), .94, u, kaki=None, kiri=(-98, 262), kanan=(184, 66 + w), tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(28, 0), m=M.m('tamu_anak'), alis=.7, rot=.05)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 330, 780), 620, .34 * lampu(u), HANGAT)), biru=.94, jenuh=.82, terang=1.18)
# 9. "Harus ada yang gantiin, Non." matanya pindah ke Mas Danu
def harus(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.05, 705, 690), (2.20, 705, 684)), batas=BR); im = ruang20(cam, u, lambda l: _min(l, cam, u, 705, 770, .82, 0.0, lirik=(campur(0, -24, eio((u - T + .55) / .3)), 4), sipit=.30, alis=.8, m=M.m('kakek')), meja=False); return cahaya(im, u, [(540, 880, 780, 1.02, FOTO), (140, 1600, 560, .36, HANGAT)], biru=.96, jenuh=.72, terang=1.16)
def ganti(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.05, 540, 965), (1.12, 545, 955)), batas=BR); im = ruang20(cam, u, lambda l: _min(l, cam, u, 770, _y('om', .62) - 70, .62, 0.0, lirik=(-24, 4), sipit=.26, alis=.6, m=M.m('kakek')), meja=False); s = .82; y = _y('om', s); k = abs(math.sin(u * 3.6 + .6)); bola(im, cam, (400, 1440 - 330 * k), .74, u * 2); danu(im, cam, (270, y), s, u, kiri=(-120, 420), kanan=(150, 268 - 46 * k), depan=('kiri', 'kanan'), kepala=dict(lirik=(20, campur(16, -2, k)), alis=.5, sipit=.36, m=0)); return cahaya(im, u, _malam(cam, u, (*layar(cam, 280, 900), 620, .36 * lampu(u, 2), HANGAT)), biru=1.0, jenuh=.76, terang=1.18)
# 10. paginya: kacanya bersih
def pagi(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.12, 600, 960), (1.24, 640, 940)), batas=BR); im = ruang20(cam, u, None, meja=False, redup=1.18); sapu(im, cam, (452, 1130), .92, .14); return cahaya(im, u, _pagi(cam, u, (*layar(cam, 705, 800), 620, .60, PAGI)), biru=1.02, jenuh=.80, terang=1.16)
def hilang(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.36, 580, 850), (1.46, 585, 842)), batas=BR); q = eio((u - .3) / .4); g = 14 * math.sin(eio((u - .7) / .9) * math.tau); im = ruang20(cam, u, lambda l: rara_pantul(l, cam, (735 + g * .4, _yk('r', .80)), .80, u, kepala=dict(lirik=(-10 - g, 4), alis=.8, m=0, senyum=u > .9)), meja=False, redup=1.15); rara_punggung(im, cam, (285 + g, 1190), 1.20, u, .02); return cahaya(im, u, _pagi(cam, u, (*layar(cam, 700, 780), 620, .36, PAGI)), biru=1.0, jenuh=.84, terang=1.14)
# 11. "Ra! Kok aku yang di dalam?" = susunan bingkai pertama
def dalam_(u, T, p, M):
    g = sum(5 * math.exp(-10 * e) * math.sin(50 * e) for w in (.02, .5, 1.0, 1.5) for e in [u - w] if e > 0); cam = jaga((1.80 + .04 * u, 705 + g / 2, 740, 540, 960), BR); im = ruang20(cam, u, lambda l: danu(l, cam, (725, 760), .86, u + 1.1, kiri=(-236, 64 + g), kanan=(236, 64 - g), tkiri='buka', tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(-18, 8), m=M.m('tamu_pria'), alis=1.7, sipit=.02, mulut='bp_murung', rot=.03 * math.sin(u * 6))), meja=False, redup=1.08); rara_punggung(im, C1, (210, 1680), 1.0, u, .02); return cahaya(im, u, [(620, 820, 800, 1.0, HANGAT), (120, 300, 620, .50, PAGI), (180, 1560, 520, .50, HANGAT)], biru=.98, jenuh=.80, terang=1.14)
ADEGAN = dict(awal=awal, tanya=tanya, mundur=mundur, maju=maju, terkam=terkam, kenal=kenal, nyapu=nyapu, sumpah=sumpah, tuduh=tuduh, bolanya=bolanya, percaya=percaya, harus=harus, ganti=ganti, pagi=pagi, hilang=hilang, dalam=dalam_, balas=balas)
def sampul():
    cam = jaga((1.92, 705, 640, 540, 960), BR); im = _cermin(cam, 1.7, r=(600, 860, .50), pm=(785, 730, .66), kp=dict(lirik=(0, 4), sipit=.14, alis=.8), kr=dict(lirik=(22, -10), alis=1.3), a=.05); rara_punggung(im, C1, (205, 1790), 1.0, .9, .02); return cahaya(im, .9, [(620, 1100, 800, 1.04, FOTO), (180, 1600, 560, .60, HANGAT), (200, 420, 620, .50, HANGAT)], biru=.98, jenuh=.84, terang=1.18)
SAMPUL = dict(teks=('JANGAN', 'NENGOK'), y=392)
