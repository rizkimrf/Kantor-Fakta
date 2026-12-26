"""CERITA 13 'Cuma Masuk Angin' (Malang 1994). Susunan 'janji' (Nenek duduk di dipan, Bapak berdiri memegang koin) = susunan 'balas' (Bapak duduk di dipan, Nenek berdiri memegang koin yang sama): SAMA, orangnya bertukar.
Denah: KAMAR NENEK = jendela kiri atas, dipan di kiri, foto Nenek berpita di tengah (hanya sesudah ia tiada), ambalan koin + balsem di kanan. KAMAR RARA = sandaran kayu, ambalan weker kanan; sebagian dilihat dari atas.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from bantal import *
BR = (0, 0, W, H)
def _tl(n, s): return KAKI - (676 if n == 'r' else 928 if n == 'n' else 944) * s
def _isak(u, w=1.25): v = (u % w) / w; return math.sin(min(1, v / .34) * math.pi) ** 1.4 if v < .34 else 0.0          # bahu/wajah tersentak kecil saat terisak
def _sinar(cam, u, *L, malam=True): return [(*layar(cam, 275, 480), 520 * cam[0] ** .5, .46 if malam else 1.0, DINGIN if malam else PAGI), *L]
# ---------------------------------------------------------------- dari atas: satu bantal, wajah di noda basahnya
BX, BY = 540, 700
def _atas(cam, u, noda=1.0, lebar=True): im = kasur(cam); bantal(im, cam, (BX, BY), 1.0, noda, 0, lebar); return im
# 1a. detik 0: noda di bantal membuka mata
def awal(u, T, p, M):
    cam = jaga((1.02 + .022 * u, 540, 960, 540, 960), BR); c2 = di(cam, (BX, BY), (540, 900), 1.42); im = kosong('ka_latar', cam); bantal(im, c2, (BX, BY), 1.0, 1, 0, True); b = 1 - eio((u + .12) / .5); k = kedip(u + .5, 0, 2.1)
    muka_b(im, cam, (540, 1300), 1.78, u, .93, lirik=(3 * math.sin(u * 1.3), 5), melek=True, melotot=.55, tutup=max(b, k), m=0, rot=.012 * math.sin(u * 2), air=u + .9)
    return cahaya(im, u, [(540, 900, 720, .98, FOTO), (140, 420, 560, .34, HANGAT), (940, 1560, 600, .34, HANGAT)], biru=.84, jenuh=.66, terang=1.16)
# 1b. paginya: Rara membawa bantalnya ke Bapak (kamar Nenek sekarang kosong, fotonya berpita)
def _peluk_bantal(im, cam, xy, s, u, kepala, noda=1.0, bs=.30, maju=0.0, bx=0, by=236, **k):
    """Rara memegang bantal dengan dua tangan di depan badan"""
    orang(im, cam, 'r', xy, s, u, kiri=(-96, 220), kanan=(96, 220), depan=(), tanpa=('kiri', 'kanan'), kepala=kepala, **k); b = (xy[0] + bx * s, xy[1] + by * s); bantal(im, cam, b, bs, noda, .02 * math.sin(u * 1.7)); q = 482 * bs / s
    for sd, sg in (('kiri', -1), ('kanan', 1)): orang_lengan(im, cam, 'r', xy, s, u, sd, (bx + sg * (q - 26), by + 10), siku=(None, None))
    return b
def tanya(u, T, p, M):
    a = p['nangis']; cam, _ = bidik(u, T, (0, (1.16, 560, 1010), (1.24, 566, 1000)), batas=BR); im = kamar_nenek(cam, u, pagi=True); orang(im, cam, 'bp', (800, _tl('bp', .82)), .82, u + 1, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(-22, 12), m=0, alis=.2, sipit=.72, rot=.02, mulut='bp_murung'))
    b = _peluk_bantal(im, cam, (400, _tl('r', .90)), .90, u, dict(lirik=(26, -8), m=M.m('tamu_anak'), alis=.9, rot=.05 + .05 * math.sin((u - a) * 9) * (0 < u - a < .7)), bs=.36); return cahaya(im, u, _sinar(cam, u, (*layar(cam, 560, 900), 900, .86, PAGI), malam=False), biru=1.0, jenuh=.74, terang=1.10)
# 2. "Bocor itu." matanya ke atap yang kering, lalu menghindar
def salah(u, T, p, M):
    sd = p['sudah']; cam, n = bidik(u, T, (0, (1.50, 720, 890), (1.60, 726, 875)), (sd - .10, (1.34, 610, 965), (1.40, 606, 955)), batas=BR); im = kamar_nenek(cam, u, pagi=True); s = .82; y = _tl('bp', s); j = n == 0
    h = orang(im, cam, 'bp', (800, y), s, u, kiri=(-206, 20 + 5 * math.sin(u * 5)) if j else (-196, 210 + 14 * math.sin(u * 6)), kanan=(118, 424), tkiri=None if j else 'buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(-4, -14) if j else (campur(-20, 22, eio((u - sd - .45) / .3)), 6), m=M.m('tamu_pria'), alis=.5 if j else .1, sipit=.5 if j else .8, rot=-.03 if j else .02, mulut='bp_murung'))
    j and TG.tangan(im, cam, 'tp', h['kiri'][:2], .24, -.06, .3, [.0, .95, 1.0, 1.0, .8], u, potong=1266, cermin=-1); n and _peluk_bantal(im, cam, (400, _tl('r', .90)), .90, u, dict(lirik=(26, -6), m=0, alis=.5, rot=.04), bs=.36); return cahaya(im, u, _sinar(cam, u, (*layar(cam, 700, 860), 860, .90, PAGI), malam=False), biru=1.0, jenuh=.72, terang=1.10)
# 3. langit cerah, jam dua, lalu yang terisak
def malam(u, T, p, M):
    a, b = p['jam'], p['isak']; cam, n = bidik(u, T, (0, (2.05, 275, 520), (2.25, 275, 510)), (a - .10, (2.7, 900, 478), (3.0, 900, 474)), (b - .10, (1.30, 540, 800), (1.46, 500, 770)), batas=BR)
    if n == 0: im = kamar_nenek(cam, u, jemur=True); return cahaya(im, u, [(*layar(cam, 350, 400), 620, .90, DINGIN), (*layar(cam, 275, 560), 460, .55, FOTO)], biru=1.25, jenuh=.66, terang=1.20)
    if n == 1: im = kamar_rara(cam, u); return cahaya(im, u, [(*layar(cam, 900, 478), 620, .98 * lampu(u), HANGAT), (140, 300, 620, .42, DINGIN)], biru=.95, jenuh=.62, terang=1.12)
    im = _atas(cam, u); g = _isak(u - b); muka_b(im, cam, (300, 950 - 7 * g), 1.0, u, .93, lirik=(20, 3), melek=True, melotot=.35, m=.30 * g, rot=.05 + .025 * g, air=u - b + 1.0); orang(im, cam, 'r', (748, 960), .88, u, kaki=None, depan=(), kepala=dict(lirik=(campur(-2, -30, eio((u - p['samping']) / .5)), 4), m=0, alis=.9, rot=-.03)); selimut(im, cam, -110)
    return cahaya(im, u, [(*layar(cam, 300, 760), 520, .86, FOTO), (*layar(cam, 760, 780), 520, .70 * lampu(u), HANGAT)], biru=1.0, jenuh=.62, terang=1.14)
# 4. "Sakit." -> menerkam
def sakit(u, T, p, M):
    lj = eio((u - T + .40) / .18); cam = (1.02, 540, 960, 540, 960); c2 = di(cam, (BX, BY), (540, 900), 1.7); im = kosong('ka_latar', cam); bantal(im, c2, (BX, BY), 1.0, 1, 0, True); im = (im * (1 - .55 * lj)).astype(np.uint8); m = max(M.m('tamu_tua'), .95 * lj); s = 2.05 + .08 * eio(u / T) + 1.15 * lj
    muka_b(im, cam, (540, 1390 + 330 * lj), s, u, .94 + .06 * lj, lirik=(0, 4), melek=True, melotot=.9 * lj, tutup=.30 * (1 - lj), m=m, rot=.014 * math.sin(u * 15) * (1 - lj), air=(u + 1) * (1 - lj) if lj < .5 else None); return cahaya(im, u, [(540, 930, 820, 1.12, FOTO), (900, 1640, 560, .22, HANGAT)], biru=.76, jenuh=.62, terang=1.12)
# 5. Rara duduk, menatap bantalnya
def _tegak(cam, u, kuat=1.0, tanpa_muka=False, **kp): im = kamar_rara(cam, u); bantal(im, cam, (318, 1000), .62, 1, -.05, True); tanpa_muka or muka_b(im, cam, (318, 1150), .74, u, .93 * kuat, melek=True, **kp); return im
def kenal(u, T, p, M):
    k = p['kok']; cam, _ = bidik(u, T, (0, (1.22, 520, 1000), (1.34, 500, 1000)), batas=BR); im = _tegak(cam, u, lirik=(20, 2), melotot=.5, tutup=kedip(u, 1, 2.6), m=0, air=u + .4); q = eio((u - k) / .7)
    orang(im, cam, 'r', (740, 1010), .96, u, kaki=None, kiri=(-184 - 6 * q, 112 - 8 * q + 3 * math.sin(u * 2.2)), kanan=(112, 268), tkiri='buka', depan=('kanan', 'kiri'), condong=-.05, kepala=dict(lirik=(-28, campur(4, 10, q)), m=M.m('tamu_anak'), alis=campur(1.1, .7, q), rot=-.08)); selimut(im, cam, 10); return cahaya(im, u, [(*layar(cam, 740, 900), 640, 1.0 * lampu(u), HANGAT), (*layar(cam, 318, 960), 460, .84, FOTO)], biru=.84, jenuh=.68, terang=1.14)
# 6. bantal Nenek sudah penuh
def penuh(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.0, 330, 960), (2.2, 326, 955)), batas=BR); im = _tegak(cam, u, lirik=(18, 3), melotot=.5, m=M.m('tamu_tua'), air=u + .8); return cahaya(im, u, [(*layar(cam, 318, 990), 700, 1.02, FOTO), (900, 1500, 620, .42, HANGAT)], biru=.80, jenuh=.64, terang=1.14)
def bantal_penuh(u, T, p, M):
    e = u; cam, _ = bidik(u, T, (0, (1.50, 330, 1190), (1.66, 300, 1200)), batas=BR); im = kamar_nenek(cam, u, bantal_=False); kucur(im, cam, .34 * eio(e / 1.0)); tempel(im, S['genangan'], dx=300 - 540, dy=1530 - 966, sx=.42 + .10 * eio(e / 1.4), sy=.5, cam=cam, alpha=.85); bantal(im, cam, (270, 1010 + 8 * eio(e / .8)), .52, 1, -.04, True); tetes(im, cam, u, ((150, 1290, .1, 230), (330, 1280, .9, 240), (470, 1284, 1.5, 236)), .9); return cahaya(im, u, [(*layar(cam, 280, 1060), 620, .96, FOTO), (*layar(cam, 330, 1500), 560, .52, DINGIN)], biru=.98, jenuh=.56, terang=1.18)
# 7. seminggu ia minta: silang di kalender, lalu Bapak yang tidak menoleh
_SL = {}
def _silang():
    if not _SL: K = Sprite(); K.datar(banyak(G(8, (522, 942), (558, 978)), G(8, (558, 942), (522, 978))), kertas('#a8332a', .05), kasar=1.0, alpha=.92); _SL['x'] = K.jadi((540, 960))
    return _SL['x']
XN, XB, SN, SB_, SD = 330, 775, .80, .84, .76                             # susunan janji & balas: yang duduk, yang berdiri, ukurannya
def _nenek_sakit(im, cam, u, m=0, **kp): return nenek_duduk(im, cam, XN, SN, u, kiri=(-70, 372), kanan=(26, 150 + 6 * math.sin(u * 3)), depan=('kiri', 'kanan'), kepala=dict(m=m, **kp))
def seminggu(u, T, p, M):
    b = p['minta']; cam, n = bidik(u, T, (0, (1.30, 540, 960), (1.40, 540, 970)), (b - .10, (1.34, 540, 955), (1.40, 535, 945)), batas=BR)
    if n == 0:
        im = kosong('bg_foto', cam); tempel(im, kalender('MALANG', '1994'), dy=-60, sx=1.12, cam=cam); k = int(8 * min(1, max(0, (u - .08) / max(.3, b - .35))))
        for i in range(min(7, k)): tempel(im, _silang(), dx=1.12 * (362 + i * 52 + 19 - 540), dy=640 - 60 + 1.12 * (806 + 62 + 20 - 640) - 960, sx=.92, rot=.2 * math.sin(i * 7), cam=cam)
        return cahaya(im, u, [(540, 900, 860, 1.10 * lampu(u), HANGAT)], biru=.74, jenuh=.52, terang=1.10)
    im = kamar_nenek(cam, u, foto=False); _nenek_sakit(im, cam, u, hitung_(u) if u > b + .2 else 0, lirik=(20, 2), melotot=.6, rot=.06); orang(im, cam, 'bp', (XB, _tl('bp', SB_)), SB_, u, kiri=(-122, 424), kanan=(118, 424), kepala=dict(lirik=(campur(-16, 24, eio((u - b - .5) / .35)), 8), m=0, alis=-.1, sipit=.85, mulut='bp_murung')); return cahaya(im, u, _sinar(cam, u, (*layar(cam, 560, 900), 900, 1.08 * lampu(u), HANGAT)), biru=.80, jenuh=.48, terang=1.12)
def hitung_(u, w=.8): v = (u % w) / w; return .5 * math.sin(min(1, v / .5) * math.pi) ** 1.3 if v < .5 else 0.0
# 8 & 12. janji = balas
K1, K2 = ((1.34, 540, 955), (1.40, 545, 945)), ((1.74, 690, 775), (1.84, 686, 765))
def _pegang_koin(im, cam, h, s, n_, u): x, y, r = h['kiri']; koin(im, cam, (x - 58 * s * math.sin(r), y + 58 * s * math.cos(r)), .50 * s, .05 * math.sin(u * 5))      # di tengah telapak
def janji(u, T, p, M):
    b = p['dikerok']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = kamar_nenek(cam, u, foto=False, koin_=False); _nenek_sakit(im, cam, u, 0, lirik=(20, 3), melotot=.6, rot=.05)
    h = orang(im, cam, 'bp', (XB, _tl('bp', SB_)), SB_, u, kiri=(-318, 128 + 7 * math.sin(u * 5)), kanan=(118, 424), tkiri='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(campur(-20, 24, eio((u - b - .7) / .3)) if n else -20, 8), m=M.m('tamu_pria'), alis=.1, sipit=.66, rot=-.03)); _pegang_koin(im, cam, h, SB_, 'bp', u); return cahaya(im, u, _sinar(cam, u, (*layar(cam, 600, 900), 900, 1.12 * lampu(u), HANGAT)), biru=.80, jenuh=.50, terang=1.12)
def balas(u, T, p, M):
    b = p['dikerok']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = kamar_nenek(cam, u, koin_=False, air_=1.0); _genang(im, cam, u, 1.0); _bapak_sakit(im, cam, u, 0, lirik=(22, -12), alis=1.4, sipit=.10, rot=.05)
    h = nenek_b(im, cam, (XB, _tl('n', SB_)), SB_, u, kiri=(-318, 128 + 7 * math.sin(u * 2.4)), kanan=(116, 420), tkiri='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(campur(-20, 0, eio((u - b - .8) / .35)) if n else -20, 6), m=M.m('tamu_tua'), melek=True, melotot=.35, senyum=True, rot=-.03, air=u + 1.2)); _pegang_koin(im, cam, h, SB_, 'n', u); return cahaya(im, u, _sinar(cam, u, (*layar(cam, 740, 780), 560 * cam[0] ** .5, 1.0, FOTO), (*layar(cam, 330, 860), 520 * cam[0] ** .5, .74, HANGAT), (*layar(cam, 960, 1300), 420, .34, HANGAT)), biru=.84, jenuh=.58, terang=1.16)
def _bapak_sakit(im, cam, u, m=0, **kp): return bapak_dipan(im, cam, XN, SD, u, kiri=(-128, 424), kanan=(26, 158 + 7 * math.sin(u * 7)), depan=('kiri', 'kanan'), kepala=dict(m=m, mulut='bp_murung', **kp))
def _genang(im, cam, u, q): tempel(im, S['genangan'], dx=330 - 540, dy=1536 - 966, sx=.30 + .72 * q, sy=.30 + .42 * q, cam=cam, alpha=.85 * min(1, 3 * q)); q > .3 and tetes(im, cam, u, ((92, 1330, .1, 190), (262, 1340, .8, 190), (420, 1326, 1.3, 200), (540, 1336, .4, 190)), .9)
# 9. Rara memberikan bantalnya, lalu tidur di guling
def beri(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.20, 550, 985), (1.28, 550, 980)), batas=BR); q = eio((u - .15) / .6); im = kamar_nenek(cam, u); nenek_duduk(im, cam, XN, SN, u, True, kiri=(-70, 372), kanan=(70, 372), depan=('kiri', 'kanan'), kepala=dict(lirik=(20, campur(2, 10, q)), melek=True, melotot=.35, m=0, rot=.06, air=u + .6)); _peluk_bantal(im, cam, (770, _tl('r', .90)), .90, u, dict(lirik=(-28, 6), m=M.m('tamu_anak'), alis=.7, rot=-.06), noda=.55, bs=.34, bx=campur(-20, -96, q), by=campur(232, 210, q), condong=-.03)
    return cahaya(im, u, _sinar(cam, u, (*layar(cam, 760, 960), 640, 1.02 * lampu(u), HANGAT), (*layar(cam, 330, 860), 480, .80, FOTO)), biru=.86, jenuh=.68, terang=1.14)
def guling(u, T, p, M):
    e = u; cam, _ = bidik(u, T, (0, (1.24, 540, 800), (1.36, 540, 790)), batas=BR); im = kasur(cam); tempel(im, S['bt_guling'], dx=0, dy=690 - 965, cam=cam); v = eio((e - .1) / .4); orang(im, cam, 'r', (560, 960), .96, u, kaki=None, depan=(), kepala=dict(lirik=(-8, -6), m=M.m('tamu_anak'), alis=.4, tutup=eio((e - .95) / .4), senyum=True, rot=.05)); selimut(im, cam, -90); a = .10 * math.sin(e * 2.6)
    with basah(): tempel(im, S['tl_n'], dx=1010 - NX, dy=250 - NY, rot=.98 + a * .35, sx=.98, cam=cam, p=(NX, NY))
    r = .98 + a * .35; TG.tangan(im, cam, 'tw', (1010 - 376 * math.sin(r), 250 + 376 * math.cos(r)), .42, r + math.pi, .5, [.10, .10, .14, .2, .3], u, potong=1262, gerak=.6); return cahaya(im, u, [(*layar(cam, 540, 780), 760, 1.0 * lampu(u), HANGAT), (*layar(cam, 860, 420), 420, .66, FOTO)], biru=.86, jenuh=.68, terang=1.12)
# 10. giliran Bapak
def sesak(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.30, 540, 900), (1.42, 540, 905)), batas=BR); g = .5 + .5 * math.sin(u * 5.2); q = eio((u - p['dada'] + .2) / .4); im = _atas(cam, u, eio(u / 2.2)); orang(im, cam, 'bp', (540, 990), .98, u, kaki=None, kiri=(-128, 420), kanan=(campur(124, 34, q), campur(330, 150, q) - 6 * g), depan=('kiri', 'kanan'), kepala=dict(lirik=(6 * math.sin(u * 2.2), -6), m=.34 * g, alis=1.3, sipit=.24, rot=.02 * math.sin(u * 5.2), mulut='bp_murung')); selimut(im, cam, 90); return cahaya(im, u, [(*layar(cam, 540, 900), 720, .86 * lampu(u, 2), HANGAT), (*layar(cam, 200, 500), 640, .50, DINGIN)], biru=.98, jenuh=.56, terang=1.14)
def seprai(u, T, p, M):
    e = u; q = eio(e / 1.1); cam, _ = bidik(u, T, (0, (1.44, 370, 1190), (1.56, 372, 1240)), batas=BR); im = kamar_nenek(cam, u, air_=q); bapak_baring(im, cam, u, .3 * abs(math.sin(u * 2.6)), q); _genang(im, cam, u, eio((e - .55) / 1.3)); return cahaya(im, u, [(*layar(cam, 330, 1180), 720, .84 * lampu(u, 2), HANGAT), (*layar(cam, 330, 1500), 560, .70, DINGIN)], biru=1.05, jenuh=.54, terang=1.18)
# 11. "Tolong..." di depannya ada yang berdiri
def tolong(u, T, p, M):
    a = p['antar']; cam, _ = bidik(u, T, (0, (1.42, 540, 940), (1.52, 545, 930)), batas=BR); im = kamar_nenek(cam, u, air_=1.0); _genang(im, cam, u, 1.0); v = eio((u - .45) / .9); lp = im.copy(); nenek_b(lp, cam, (XB, _tl('n', SB_)), SB_, u, kiri=(-116, 420), kanan=(116, 420), kepala=dict(lirik=(-20, 8), m=0, melek=True, melotot=.35, air=u + .5)); im = cv2.addWeighted(lp, v, im, 1 - v, 0)
    _bapak_sakit(im, cam, u, M.m('tamu_pria'), lirik=(campur(10, 24, eio((u - a) / .3)), -8), alis=1.5, sipit=.06, rot=.02 * math.sin(u * 6)); return cahaya(im, u, [(*layar(cam, 330, 860), 620, .92 * lampu(u, 2), HANGAT), (*layar(cam, 760, 740), 460, .74 * v, FOTO), (*layar(cam, 275, 480), 520, .5, DINGIN)], biru=.90, jenuh=.56, terang=1.14)
# 13. Ratih: di bantal itu masih ada yang menunggu
def radio(u, T, p, M):
    c = (1.0, 540, 960, 540, 960); isi = _atas(c, u); muka_b(isi, c, (540, 980), 1.16, u, .93, lirik=(0, 4), melek=True, tutup=kedip(u, 1, 2.4), m=0, air=u + .4); selimut(isi, c, -20); isi = cahaya(isi, u, [(540, 800, 620, 1.0, FOTO), (540, 1500, 800, .74, HANGAT)], biru=.90, jenuh=.66, terang=1.20); KAM.clear(); return panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8), redup=.92 - .30 * eio((u - T + 2.25) / .55))
ADEGAN = dict(awal=awal, tanya=tanya, salah=salah, malam=malam, sakit=sakit, kenal=kenal, penuh=penuh, bantal_penuh=bantal_penuh, guling=guling, seprai=seprai, seminggu=seminggu, janji=janji, beri=beri, sesak=sesak, tolong=tolong, balas=balas, radio=radio)
def sampul():
    cam = (1.02, 540, 960, 540, 960); c2 = di(cam, (BX, BY), (540, 1110), 1.42); im = kosong('ka_latar', cam); bantal(im, c2, (BX, BY), 1.0, 1, 0, True); muka_b(im, cam, (540, 1520), 1.72, .9, .95, lirik=(0, 4), melek=True, m=0, air=1.6); return cahaya(im, .9, [(540, 1140, 760, 1.02, FOTO), (140, 420, 620, .50, HANGAT), (940, 1660, 620, .44, HANGAT)], biru=.88, jenuh=.68, terang=1.12)
SAMPUL = dict(teks=('BANTAL INI', 'MENANGIS'), y=396)
