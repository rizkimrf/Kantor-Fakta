"""CERITA 12 'Besok Aja' (Solo 1995). Susunan 'janji' (Bapak di lantai atas dekat kaleng paku, Mbah Sum di tangga) = susunan 'balas' (Mbah Sum di lantai atas, Bapak di tangga): SAMA, orangnya bertukar.
Denah: pintu kamar kiri atas, ambalan + kaleng PAKU kanan atas, papan goyang = anak tangga 12 (paling atas); anak tangga ke-13 = Mbah Sum terbaring di tepi lantai atas.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from tangga import *
import tangan as TG_
BR = (0, 0, W, H); ATAS = 846                                    # telapak kaki di lantai atas
# 1a. detik 0: anak tangga paling atas membuka mata
def _papan_muka(cam, k=1.0):
    im = tangga_dekat((1.0, 540, 480, 540, 960), 10, 13); return (im * k).astype(np.uint8)
def _muka(im, cam, u, xy, s, **kp):
    """wajah Mbah Sum terbaring, memenuhi satu anak tangga"""
    return baring(im, cam, xy, s, u, kepala=kp, kaki=True)
def awal(u, T, p, M):
    cam = jaga((1.0 + .02 * u, 540, 960, 540, 960), BR); im = _papan_muka(cam, .92); b = 1 - eio((u + .10) / .55); k = kedip(u + .6, 0, 2.2); _muka(im, cam, u, (1400, 860), 1.58, lirik=(4 * math.sin(u * 1.4), 6), sipit=max(.10, 1.15 * b, 1.3 * k), alis=.3)
    return cahaya(im, u, [(470, 880, 720, .92, FOTO), (900, 1500, 760, .46, HANGAT), (160, 1500, 560, .30, HANGAT)], biru=.84, jenuh=.66, terang=1.16)
# 1b. di bawah tangga: Rara menunjuk ke atas, angkanya sampai 12
def _bpk(im, cam, xy, s, t, **k): return orang(im, cam, 'bp', xy, s, t, **k)
def tanya(u, T, p, M):
    d = p['dua']; cam, n = bidik(u, T, (0, (1.04, 540, 1010), (1.10, 540, 990)), batas=BR); im = tangga(cam, u, tigabelas=dict(sipit=1.35)); q = eio((u - .05) / .4)
    _bpk(im, cam, (886, 1190), .80, u + 1, kiri=(-122, 424), kanan=(116, 424), kepala=dict(lirik=(-20, 2), m=0, alis=-.3, sipit=.75, rot=-.03, mulut='bp_murung'))
    orang(im, cam, 'r', (236, 1300), .84, u, kiri=(-96, 268), kanan=(campur(176, 186, q), campur(4, -22, q)), tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(campur(18, 26, eio((u - d) / .3)), campur(-20, -4, eio((u - d) / .3))), m=M.m('tamu_anak'), alis=.9, rot=.05)); return cahaya(im, u, [(*layar(cam, 540, 1400), 900, 1.0 * lampu(u), HANGAT), (*layar(cam, 560, 880), 380, .55, FOTO), (*layar(cam, 860, 420), 520, .30, DINGIN)], biru=.80, jenuh=.68, terang=1.10)
# 2. Bapak tidak menoleh ke tangga
def salah(u, T, p, M):
    sd = p['sudah']; cam, _ = bidik(u, T, (0, (1.52, 700, 1010), (1.66, 712, 1000)), batas=BR); im = tangga(cam, u, tigabelas=dict(sipit=.12, lirik=(0, 10))); g = eio((u - sd) / .4)
    _bpk(im, cam, (740, 1130), .98, u, kiri=(campur(-122, -196, g), campur(424, 150, g) + 6 * math.sin(u * 5) * g), kanan=(118, 424), depan=('kanan', 'kiri'), tkiri='buka' if g > .3 else 'bulat', kepala=dict(lirik=(campur(-18, 20, eio((u - .7) / .3)), 6), m=M.m('tamu_pria'), alis=.1, sipit=.72, rot=.02)); return cahaya(im, u, [(*layar(cam, 760, 960), 760, 1.06 * lampu(u), HANGAT), (*layar(cam, 400, 890), 300, .70, FOTO)], biru=.74, jenuh=.68, terang=1.08)
# 3. kaki Rara naik satu-satu: 11, 12, lalu yang ketiga belas
def _kaki(im, cam, x, n): tempel(im, S['kaki_blk'], dx=x - 540, dy=n - 1500, cam=cam)
def naik(u, T, p, M):
    a, b, c, e = p['sebelas'], p['duabelas'], p['ketiga'], p['empuk']; pj = .52
    def lk(q0, dari, ke): v = (u - q0 + pj) / pj; w = eio(v); return campur(DY(dari), DY(ke), eio(min(1, v * 1.15))) - 26 - 90 * math.sin(math.pi * min(1, max(0, v))) if v > 0 else DY(dari) - 26
    ki = lk(e, 11, 13) if u > a + .02 else lk(a, 9, 11); ka = lk(b, 10, 12) if u > 1.25 else lk(1.2, 8, 10); tk = eio((u - e) / .16) * (1 - .35 * eio((u - e - .3) / .5))
    cam, n = bidik(u, T, (0, (1.0, 540, 1330), (1.05, 540, 1240)), (a - pj + .12, (1.0, 540, 830), (1.08, 540, 760)), (c - .10, (1.12, 540, 520), (1.26, 540, 470)), batas=(0, -2000, W, 2600)); y13 = DY(13)
    im = tangga_dekat(cam, 6, 13, tigabelas=(lambda q: baring(q, cam, (400, y13 - 6 + 20 * tk), .98, u, wajah=False)) if n else None); ki += 20 * tk
    if n < 2: y_ = int(max(0, layar(cam, 0, DY(12) - 90)[1])); q_ = np.clip(np.arange(y_, dtype=np.float32) / max(1, y_), 0, 1)[:, None, None]; im[:y_] = (im[:y_] * (.16 + .20 * q_)).astype(np.uint8)   # di atas anak tangga 12 masih gelap
    if n < 2: _kaki(im, cam, 640, ka); _kaki(im, cam, 430, ki)
    else: _kaki(im, cam, 700, ka); _kaki(im, cam, 430, ki)
    y = {0: 1330, 1: 800, 2: 480}[n]; return cahaya(im, u, [(*layar(cam, 420, y), 760, 1.02 * lampu(u), HANGAT)] + ([(*layar(cam, 640, y13), 520, .60, FOTO)] if n == 2 else [(*layar(cam, 900, y - 500), 600, .34, DINGIN)]), biru=.82, jenuh=.66, terang=1.16)
# 4. "Aduh." -> menerkam
def aduh(u, T, p, M):
    a = p['aduh']; lj = eio((u - T + .40) / .18); cam = (1, 540, 960, 540, 960); im = _papan_muka(cam, .55 * (1 - .6 * lj)); s = 1.72 + .10 * eio(u / T); kr = eio((u - a + .05) / .12) * (1 - eio((u - a - .55) / .4)); m = M.m('buyut')
    if lj < .02: _muka(im, cam, u, (1470, 870), s, lirik=(0, 8), m=m, sipit=max(.06, .75 * kr), alis=-.6 * kr + .4)
    else: r = -math.pi / 2 * (1 - lj); s2 = campur(1.82, 2.9, lj); x, y = campur(1470 - 440 * 1.82, 540, lj), campur(870, 1560, lj); ibu(im, cam, 'mg', (x, y), s2, u, rot=r, belakang=True); lj > .12 and mbah_badan_depan(im, cam, (x, y), s2); ibu(im, cam, 'mg', (x, y), s2, u, rot=r, m=.85 * lj, sipit=0, lirik=(0, 4), alis=1.0)
    return cahaya(im, u, [(campur(470, 540, lj), 880, 820, 1.08, FOTO), (900, 1560, 560, .24, HANGAT)], biru=.70, jenuh=.62, terang=1.12)
def mbah_badan_depan(im, cam, xy, s): tempel(im, S['tb_mg'], cam=di(cam, (540, 300), (xy[0], xy[1] + 10 * s), s), alpha=1)
# 5. Rara mengenalinya: kepala Mbah di kanan, Rara di tangga sebelah kiri
def _dekat13(cam, u, kepala, terangnya=1.0, y=1210, s=.92, x=420):
    im = tangga_dekat(di(cam, (540, DY(13)), (540, y + 30), .92), 9, 13); im = (im * terangnya).astype(np.uint8); baring(im, cam, (x, y), s, u, kepala=kepala, arah=1); return im
def kenal(u, T, p, M):
    k = p['kok']; cam, _ = bidik(u, T, (0, (1.12, 540, 960), (1.21, 550, 985)), batas=BR); q = eio((u - k) / .5); im = _dekat13(cam, u, dict(lirik=(6, 12), sipit=max(.18, 1.3 * kedip(u, 1, 2.6)), alis=.5, m=0), .84, 1250, .80, 380)
    orang(im, cam, 'r', (300, 1010), .98, u, kiri=(-96, 268), kanan=(campur(98, 178, q), campur(262, 92, q)), tkanan='buka', depan=('kiri', 'kanan'), condong=.05, kepala=dict(lirik=(26, campur(10, 20, q)), m=M.m('tamu_anak'), alis=.7, rot=.09)); return cahaya(im, u, [(*layar(cam, 320, 860), 700, 1.02 * lampu(u), HANGAT), (*layar(cam, 860, 1230), 460, .82, FOTO)], biru=.78, jenuh=.68, terang=1.12)
# 6. Mbah bercerita; papannya goyang sendiri
def jatuh(u, T, p, M):
    a = p['anak']; cam, n = bidik(u, T, (0, (1.0, 540, 960), (1.08, 520, 950)), (a - .10, (1.02, 540, 690), (1.14, 540, 700)), batas=(0, -2000, W, 2600)); g = p['goyang']
    if n == 0: im = _papan_muka(cam, .70); _muka(im, cam, u, (1340, 880), 1.40, lirik=(-10 + 8 * math.sin(u * 1.6), 12), m=M.m('buyut'), sipit=.42, alis=1.1); return cahaya(im, u, [(*layar(cam, 480, 880), 700, 1.0, FOTO), (900, 1540, 640, .40, HANGAT)], biru=.78, jenuh=.64, terang=1.14)
    e = max(0, u - a); im = tangga_dekat(cam, 9, 13, tigabelas=lambda q: baring(q, cam, (400, DY(13) - 6), .98, u, wajah=False), goyang=-.032 * abs(math.sin(e * 5.2)) * eio(e / .3) * (1 + .5 * eio((u - g) / .2))); return cahaya(im, u, [(*layar(cam, 420, 760), 760, 1.0 * lampu(u, 2), HANGAT), (*layar(cam, 960, 300), 560, .44, DINGIN)], biru=.84, jenuh=.52, terang=1.16)
# 7. sebulan ia minta: silang di kalender, lalu telunjuknya ke papan itu
_SL = {}
def _silang():
    if not _SL: K = Sprite(); K.datar(banyak(G(8, (522, 942), (558, 978)), G(8, (558, 942), (522, 978))), kertas('#a8332a', .05), kasar=1.0, alpha=.92); _SL['x'] = K.jadi((540, 960))
    return _SL['x']
MA, BA = (408, 470), (706, ATAS - 944 * .50)                      # susunan janji & balas: yang di tangga, yang di lantai atas
def _minta(im, cam, u, m, q, tunjuk):
    j = tunjuk > .25; h = mbah(im, cam, 'ms', MA, .50, u, kiri=(-112, 420), kanan=(campur(112, 196, tunjuk), campur(420, 322, tunjuk) + 8 * math.sin(u * 6) * tunjuk), tkanan=None if j else 'bulat', depan=('kiri', 'kanan'), kepala=dict(lirik=(20, -14), m=m, alis=1.0, rot=.05)); j and TG_.tangan(im, cam, 'tn', h['kanan'][:2], .23, math.pi - .45, .3, [.0, .95, 1.0, 1.0, .8], u, potong=1266)   # telunjuknya ke papan nomor 12
def sebulan(u, T, p, M):
    b, g = p['mbah'], p['tangga']; cam, n = bidik(u, T, (0, (1.30, 540, 960), (1.40, 540, 970)), (b - .10, (1.62, 500, 640), (1.76, 500, 650)), batas=BR)
    if n == 0:
        im = kosong('bg_foto', cam); tempel(im, kalender('SOLO', '1995'), dy=-40, sx=1.12, cam=cam); k = int(35 * min(1, max(0, (u - .15) / max(.3, b - .55))))
        for i in range(min(30, k)): j, l = divmod(i, 7); tempel(im, _silang(), dx=1.12 * (362 + l * 52 + 19 - 540), dy=640 - 40 + 1.12 * (806 + j * 62 + 20 - 640) - 960, sx=.92, rot=.2 * math.sin(i * 7), cam=cam)
        return cahaya(im, u, [(540, 900, 860, 1.10 * lampu(u), HANGAT)], biru=.74, jenuh=.52, terang=1.10)
    w = eio((u - g + .2) / .4); im = tangga(cam, u, sampai=0, papan=-.012 * abs(math.sin(u * 6)) * w); _minta(im, cam, u, 0, 0, w); _bpk(im, cam, BA, .50, u, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(-22, 12), m=0, alis=-.3, sipit=.8, mulut='bp_murung')); return cahaya(im, u, [(*layar(cam, 540, 560), 860, 1.14 * lampu(u), HANGAT)], biru=.80, jenuh=.42, terang=1.12)
# 8 & 12. janji = balas
K1, K2 = ((1.62, 540, 620), (1.72, 548, 615)), ((2.75, 822, 430), (2.98, 828, 428))
def janji(u, T, p, M):
    b = p['paku']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = tangga(cam, u, sampai=0); g = .5 + .5 * math.sin(u * 5.5); _minta(im, cam, u, 0, 0, .3 * (1 - eio((u - .5) / .6)))
    _bpk(im, cam, BA, .50, u, kiri=(-190, 120 + 16 * g) if n == 0 else (-122, 424), kanan=(120, 424), tkiri='buka' if n == 0 else 'bulat', depan=('kanan', 'kiri'), kepala=dict(lirik=(campur(-20, 24, eio((u - b - .15) / .25)) * (1 - 1.9 * eio((u - b - .85) / .25)), 6), m=M.m('tamu_pria'), alis=.1, sipit=.62, rot=.03)); return cahaya(im, u, [(*(layar(cam, 620, 540) if n == 0 else layar(cam, 790, 420)), 860, (1.14 + .12 * n) * lampu(u), HANGAT)], biru=.86, jenuh=.46, terang=1.16)
def _terjepit(im, cam, u, dalam, m=0, xy=None, pucat_=False, **kp):
    """Bapak dengan kaki masuk ke papan nomor 12 yang patah: badannya digambar lalu tertutup anak tangga di depannya"""
    x, y = xy or (MA[0], campur(ATAS - 944 * .50 + 30, 650, dalam)); tr = 3 * math.sin(u * 17) * dalam; h = _bpk(im, cam, (x + tr * .4, y), .50, u, kiri=(-176, campur(330, 380, dalam)), kanan=(176, campur(330, 380, dalam)), depan=('kiri', 'kanan'), kepala=dict(m=m, **kp)); return h
def balas(u, T, p, M):
    b = p['paku']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = tangga(cam, u, sampai=NA); _terjepit(im, cam, u, 1, 0, lirik=(22, -12), alis=1.4, sipit=.10, rot=.05, mulut='bp_murung'); tempel(im, S['tg_bawah'], cam=cam); _nomor(im, cam); tempel(im, S['tg_pecah'], dx=MA[0] - 540, cam=cam); g = .5 + .5 * math.sin(u * 2.4)
    mbah(im, cam, 'mg', (BA[0], ATAS - 920 * .50), .50, u, kiri=(-190, 120 + 16 * g) if n == 0 else (-112, 420), kanan=(112, 420), tkiri='buka' if n == 0 else 'bulat', depan=('kanan', 'kiri'), kepala=dict(lirik=(campur(-20, 24, eio((u - b - .15) / .25)) * (1 - 1.0 * eio((u - b - .95) / .25)), 6), m=M.m('buyut'), sipit=.22, alis=.3, rot=.03, senyum=True)); return cahaya(im, u, [(*layar(cam, 680, 500), 560 * cam[0] ** .5, .98, FOTO), (*layar(cam, 420, 700), 420 * cam[0] ** .5, .56, DINGIN), (*layar(cam, 930, 520), 260 * cam[0] ** .5, .42, HANGAT)], biru=.84, jenuh=.60, terang=1.16)
def _nomor(im, cam):
    for i in range(1, NA + 1): y = (TB[i] + TB[i - 1]) / 2 + 6; tempel(im, angka(i), dx=(-34 if i % 2 else -6) * (hw(y) / 400), dy=y - 960, sx=(TB[i - 1] - TB[i]) / 150 * .84, cam=cam)
# 9. Rara melompatinya
def lompat(u, T, p, M):
    l, b = p['lompat'], p['biar']; cam, n = bidik(u, T, (0, (1.16, 500, 980), (1.24, 505, 985)), (l - .12, (1.46, 540, 760), (1.58, 540, 740)), batas=BR)
    if n == 0: im = _dekat13(cam, u, dict(lirik=(-14, 14), sipit=.4, alis=.8), .84, 1250, .80, 380); orang(im, cam, 'r', (290, 1010), .98, u, kiri=(-96, 268), kanan=(98, 262), depan=('kiri', 'kanan'), condong=.03, kepala=dict(lirik=(24, 16), m=M.m('tamu_anak'), alis=.6, rot=.06)); return cahaya(im, u, [(*layar(cam, 360, 860), 740, 1.02 * lampu(u), HANGAT), (*layar(cam, 860, 1230), 460, .80, FOTO)], biru=.78, jenuh=.68, terang=1.12)
    v = (u - l) / .75; e = eio(v); hop = math.sin(math.pi * min(1, max(0, v))); s = campur(.54, .48, e); x = campur(430, 560, e); kaki = campur(TB[NA - 1] - 6, ATAS - 26, e) - 185 * hop ** .7; y = kaki - 676 * s; tn = eio((u - b) / .4); im = tangga(cam, u); sn = eio((u - b - .2) / .4)
    r_ = lambda: orang(im, cam, 'r', (x, y), s, u, kiri=(-128 - 50 * hop, 256 - 230 * hop), kanan=(campur(128 + 50 * hop, 186, tn), campur(256 - 230 * hop, 6, tn) + 8 * math.sin(u * 8) * tn), tkiri='buka', tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(-6, 24), m=M.m('tamu_anak'), alis=.7, senyum=True, rot=-.04)); m_ = lambda: ke13(im, cam, u, dict(lirik=(14, 4), sipit=.30, senyum=sn > .4, alis=.4))
    (m_(), r_()) if e < .55 else (r_(), m_()); return cahaya(im, u, [(*layar(cam, 580, 640), 760, 1.08 * lampu(u), HANGAT), (*layar(cam, 420, 890), 360, .74, FOTO)], biru=.80, jenuh=.70, terang=1.12)
# 10. malam itu kaki Bapak
def kejepit(u, T, p, M):
    k = p['kejepit']; cam, n = bidik(u, T, (0, (1.50, 500, 700), (1.60, 480, 720)), (k + .85, (2.2, 430, 800), (2.35, 428, 805)), batas=BR); im = tangga(cam, u, kaleng=True); j = eio((u - .3) / max(.5, k - .6)); d = eio((u - k) / .24); x = campur(620, MA[0], j); y = ATAS - 944 * .50 - 6 * abs(math.sin(u * 5.2)) * (0 < j < 1) + 40 * eio((u - k + .28) / .24); y = campur(y, 650, d) if d > 0 else y
    _terjepit(im, cam, u, d, .55 * eio((u - k) / .15) * (1 - eio((u - k - .5) / .3)), (x, y), lirik=(campur(6, 0, d), campur(14, 16, d)), alis=campur(0, 1.5, d), sipit=campur(.6, .08, d), mulut='bp_murung')
    if u > k - .05: tempel(im, S['tg_bawah'], cam=cam); _nomor(im, cam); q = eio((u - k) / .12); tempel(im, S['tg_pecah'], dx=MA[0] - 540, sy=.05 + .95 * q, cam=cam)
    im2 = im; return cahaya(getar_(im2, u - k), u, [(*layar(cam, 460, 640), 760, .92 * lampu(u, 2), HANGAT), (*layar(cam, 900, 500), 640, .50, DINGIN)], biru=.98, jenuh=.52, terang=1.16)
def getar_(im, e): return im if e < 0 or e > .9 else cv2.warpAffine(im, np.float32([[1.02, 0, -10.8 + 9 * math.exp(-5 * e) * math.sin(44 * e)], [0, 1.02, -19.2 + 7 * math.exp(-5 * e) * math.sin(37 * e + 1)]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
# 11. "Tolong!" di belakangnya ada yang berdiri
def tolong(u, T, p, M):
    a = p['panggil']; cam, _ = bidik(u, T, (0, (1.86, 540, 590), (2.0, 545, 585)), batas=BR); im = tangga(cam, u); v = eio((u - .35) / .9); lp = im.copy(); mbah(lp, cam, 'mg', (BA[0], ATAS - 920 * .50), .50, u, kiri=(-112, 420), kanan=(112, 420), kepala=dict(lirik=(-20, 14), m=0, sipit=.25)); im = cv2.addWeighted(lp, v, im, 1 - v, 0)
    _terjepit(im, cam, u, 1, M.m('tamu_pria'), lirik=(16 * math.sin(u * 2.6) - 4, -10), alis=1.5, sipit=.06, rot=.03 * math.sin(u * 5), mulut='bp_murung'); tempel(im, S['tg_bawah'], cam=cam); _nomor(im, cam); tempel(im, S['tg_pecah'], dx=MA[0] - 540, cam=cam); return cahaya(im, u, [(*layar(cam, 420, 620), 700, 1.0, DINGIN), (*layar(cam, 420, 640), 420, .50 * lampu(u, 2), HANGAT), (*layar(cam, 720, 420), 420, .70 * v, FOTO)], biru=.80, jenuh=.56, terang=1.16)
# 13. Ratih: tangga itu sekarang berisi tiga belas
def radio(u, T, p, M):
    c = (1.0, 540, 960, 540, 960); isi = tangga(c, u, tigabelas=dict(sipit=.12 + 1.2 * kedip(u, 1, 2.4), lirik=(0, 6))); isi = cahaya(isi, u, [(540, 1300, 900, 1.0, HANGAT), (480, 880, 420, .95, FOTO)], biru=.84, jenuh=.66, terang=1.18); KAM.clear(); return panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8), redup=.92 - .30 * eio((u - T + 2.25) / .55))
ADEGAN = dict(awal=awal, tanya=tanya, salah=salah, naik=naik, aduh=aduh, kenal=kenal, jatuh=jatuh, sebulan=sebulan, janji=janji, lompat=lompat, kejepit=kejepit, tolong=tolong, balas=balas, radio=radio)
def sampul():
    cam = (1.0, 540, 960, 540, 960); im = _papan_muka(cam, .92); _muka(im, cam, .9, (1500, 880), 1.52, lirik=(0, 6), sipit=.12, alis=.4); return cahaya(im, .9, [(520, 880, 760, .98, FOTO), (900, 1500, 760, .52, HANGAT), (180, 1500, 560, .34, HANGAT)], biru=.86, jenuh=.68, terang=1.22)
SAMPUL = dict(teks=('ANAK TANGGA', 'KE-13'), y=396)
