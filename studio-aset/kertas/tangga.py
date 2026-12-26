"""CERITA 12 'Besok Aja' (Solo 1995): tangga kayu 12 anak tangga bernomor kapur, Mbah Sum (hidup & hantu hitam-putih berserat kayu), kaleng paku.
Cacatnya punya sebab: ia jatuh di anak tangga yang goyang, lalu menjadi anak tangganya. Serat kayu mengalir di wajahnya, matanya seperti dua mata kayu. Tanpa luka, tanpa darah.
Denah: tangga dilihat dari ruang bawah; di atasnya lantai atas dengan pintu kamar (kiri), ambalan berisi kaleng PAKU (kanan). Anak tangga paling atas (12) yang goyang."""
from nanti import *
import nanti as _nt, pagar as _pg, tokoh as _tk
from pagar import IB, _ibu_badan, _ibu_kepala, orang_ibu, ibu
from tokoh import _leher, _redup
FOTO = (.96, .92, .86)
# ---------------------------------------------------------------- Mbah Sum: ms = hidup, mg = hantu berserat kayu. Letak mata & mulut sama dengan Ibu, jadi memakai ibu()/orang_ibu()
IB.update(ms=dict(kulit='#a87a5c', gelap='#7d5640', rambut='#8f8a82', baju=('#55583a', '#8b8a5c'), bawah=('#4a3527', '#8a6a48'), kerah='#cdbd8f', mata='#efe8d6', bibir='#80483f'), mg=dict(kulit='#b0a999', gelap='#7d766a', rambut='#77736b', baju=('#7e786c', '#5f594f'), bawah=('#6b655a', '#514c43'), kerah='#a69f90', mata='#ece7db', bibir='#4d4843'))
for _n in ('ms', 'mg'): UK[_n] = dict(hip=430, bahu=(100, 66), L=(192, 186), kulit=IB[_n]['kulit'])
def _alur(x, y, kuat=1.0):
    """garis serat kayu: tegak di wajah, membelok mengitari kedua mata dan mulut seperti serat mengitari mata kayu"""
    d = 0
    for cx, cy, a, b, w in ((464, 786, 78, 70, 46), (616, 786, 78, 70, 46), (540, 948, 86, 44, 24)): q = x - cx; d += (1 if q >= 0 else -1) * w * math.exp(-(q / a) ** 2) * math.exp(-((y - cy) / b) ** 2)
    return x + d * kuat + 5 * math.sin(y / 61 + x / 37)
def _lukis(sp, f, w_='#3a342b', alpha=.6, kasar=1.0):
    """gambar garis di atas sprite, hanya di dalam bentuknya"""
    K = Sprite(); K.datar(f, kertas(w_, .05), kasar=kasar, alpha=alpha); t = K.jadi(sp['p']); im = sp['im'].copy(); a, b = t['x'] - sp['x'], t['y'] - sp['y']; h, w = t['im'].shape[:2]; y0, x0, y1, x1 = max(0, b), max(0, a), min(im.shape[0], b + h), min(im.shape[1], a + w); r = im[y0:y1, x0:x1].astype(np.float32); q = t['im'][y0 - b:y1 - b, x0 - a:x1 - a].astype(np.float32); m = r[:, :, 3:] / 255; al = q[:, :, 3:] / 255 * m; r[:, :, :3] = r[:, :, :3] * (1 - al) + q[:, :, :3] * m; im[y0:y1, x0:x1] = r.astype(np.uint8); return dict(sp, im=im)
def _garis2(fx, xs, y0, y1, lw=3.4, benih=3):
    r = np.random.default_rng(benih); o = []
    for x in xs:
        a, b = y0 + r.uniform(-30, 40), y1 + r.uniform(-60, 30); ys = np.arange(a, b, 12); w = r.uniform(.7, 1.35) * lw
        o.append(lambda c, x=x, ys=ys, w=w: (c.set_line_width(w), c.set_line_cap(cairo.LINE_CAP_ROUND), c.move_to(fx(x, ys[0]), ys[0]), [c.line_to(fx(x, y), y) for y in ys[1:]], c.stroke()))
    return banyak(*o)
def _mbah_kepala(n):
    """poros dagu (540,1015): rambut kelabu disisir ke belakang, cepol rendah di samping tengkuk, pipi berkerut, tahi lalat di pipi kanan"""
    q = IB[n]; h = n == 'mg'; o = {}; rb = kertas(q['rambut'], .10, .15); K = Sprite()
    K.lapis(E(678, 958, 74, 66, .4), rb, by=10, bl=12); K.datar(banyak(*[G(4, (622, 930 + 13 * i), (660, 900 + 16 * i, 710, 906 + 18 * i, 738, 936 + 13 * i)) for i in range(5)]), kertas('#5c5852'), alpha=.7); o[n + '_belakang'] = K.jadi((540, 1015))
    K = Sprite()
    for s in (-1, 1): K.lapis(E(540 + s * 166, 812, 28, 46, s * .10), kertas(q['gelap']), by=6, bl=8); K.lapis(E(540 + s * 174, 866, 8, 11), kertas('#c9ab74' if not h else '#c9c3b6'), by=3, bl=3)
    K.lapis(P(('M', 380, 770), ('C', 372, 610, 446, 520, 540, 520), ('C', 634, 520, 708, 610, 700, 770), ('C', 700, 880, 640, 1002, 540, 1018), ('C', 440, 1002, 380, 880, 380, 770), ('Z',)), kertas(q['kulit'], .06, .03), by=14, bl=16, dalam=.36)
    for cx in (464, 616): K.datar(E(cx, 792, 62, 54), kertas('#74483d' if not h else '#5b554b', .05), alpha=.55 if not h else .8); K.lapis(E(cx, 784, 40, 36), kertas(q['mata'], .035), by=5, bl=5, ba=.6, tepi=.25, dalam=.3, kasar=.6)
    if not h:
        for y, l in ((640, 130), (668, 156), (694, 120)): K.datar(G(4.5, (540 - l / 2, y + 6), (540 - l / 4, y - 6, 540 + l / 4, y - 6, 540 + l / 2, y + 6)), kertas(q['gelap']), alpha=.8)
    K.lapis(P(('M', 530, 796), ('C', 520, 846, 502, 866, 514, 884), ('C', 528, 896, 554, 896, 567, 883), ('C', 577, 866, 558, 846, 548, 796), ('Z',)), kertas(q['gelap'] if not h else '#938c7e'), by=5, bl=6, ba=.5, dalam=.1)
    for s in (-1, 1): K.datar(banyak(G(4.5, (540 + s * 46, 880), (540 + s * 78, 902, 540 + s * 86, 932, 540 + s * 74, 966)), G(3.5, (540 + s * 120, 792), (540 + s * 134, 786), (540 + s * 146, 776)), G(3.5, (540 + s * 120, 806), (540 + s * 136, 808), (540 + s * 148, 806))), kertas(q['gelap']), alpha=.8)
    K.lapis(E(646, 884, 8, 8), kertas('#4a2f24' if not h else '#3a352d'), by=2, bl=2, ba=.4)      # tahi lalat: tanda yang sama waktu hidup dan jadi hantu
    K.lapis(P(('M', 540, 540), ('C', 470, 566, 412, 640, 388, 762), ('C', 378, 800, 372, 830, 366, 846), ('C', 344, 770, 346, 690, 372, 620), ('C', 408, 530, 470, 488, 540, 488), ('C', 610, 488, 672, 530, 708, 620), ('C', 734, 690, 736, 770, 714, 846), ('C', 708, 830, 702, 800, 692, 762), ('C', 668, 640, 610, 566, 540, 540), ('Z',)), rb, by=10, bl=11)
    K.datar(banyak(*[G(3.4, (540 + s * 6, 494 + 6 * i), (540 + s * (80 - 6 * i), 506 + 10 * i, 540 + s * (150 - 10 * i), 580 + 10 * i, 540 + s * (176 - 9 * i), 740 - 14 * i)) for s in (-1, 1) for i in range(5)]), kertas('#5c5852' if h else '#6c6760'), alpha=.8); sp = K.jadi((540, 1015))
    if h: sp = _lukis(sp, banyak(_garis2(_alur, np.arange(352, 740, 15), 500, 1030), *[(lambda c, cx=cx, k=k: (c.save(), c.translate(cx, 786), c.scale(56 + 11 * k, 48 + 10 * k), c.arc(0, 0, 1, .2 + k, 5.6 + k), c.restore(), c.set_line_width(3.2), c.stroke())) for cx in (464, 616) for k in (0, 1)]), alpha=.62)
    o[n + '_kepala'] = sp
    for k, cx in (('_pki', 464), ('_pka', 616)): K = Sprite(); K.datar(E(cx, 786, 10.5, 10.5), kertas('#120d10', .03), kasar=.4); o[n + k] = K.jadi((cx, 786))
    for k, cx in (('_kki', 464), ('_kka', 616)):
        K = Sprite(); K.lapis(P(('M', cx - 46, 740), ('L', cx + 46, 740), ('L', cx + 44, 774), ('C', cx + 22, 784, cx - 22, 784, cx - 44, 774), ('Z',)), kertas(_redup(q['kulit'], .90), .06), by=5, bl=5, ba=.5); s_ = K.jadi((cx, 740)); o[n + k] = _lukis(s_, banyak(*[G(3, (cx + a, 738), (cx + a * 1.05, 784)) for a in (-30, -14, 2, 17, 32)]), alpha=.6) if h else s_
    K = Sprite(); K.lapis(banyak(G(6, (424, 738), (448, 716, 484, 718, 502, 732)), G(6, (578, 732), (596, 718, 632, 716, 656, 738))), kertas('#77726a' if not h else '#55504a'), by=3, bl=3, ba=.3, tepi=0, dalam=0); o[n + '_alis'] = K.jadi((540, 734))
    K = Sprite(); K.lapis(P(('M', 494, 950), ('C', 514, 938, 530, 940, 540, 945), ('C', 550, 940, 566, 938, 586, 950), ('C', 566, 964, 514, 964, 494, 950), ('Z',)), kertas(q['bibir'], .06), by=2, bl=3, ba=.4, tepi=.1, dalam=0, kasar=.5); K.datar(G(4, (496, 952), (526, 948, 554, 948, 584, 952)), kertas('#2a1614' if not h else '#1d1b19')); o[n + '_m0'] = K.jadi((540, 946))
    K = Sprite(); K.lapis(E(540, 948, 36, 26), kertas(q['bibir'], .05), by=3, bl=3, ba=.4, tepi=.2, dalam=0, kasar=.5); K.datar(E(540, 949, 28, 18), kertas('#160a0a')); o[n + '_m1'] = K.jadi((540, 936))
    K = Sprite(); K.datar(G(7, (480, 930), (506, 962, 574, 962, 600, 930)), kertas(q['bibir'])); o[n + '_ms'] = K.jadi((540, 946)); return o
def _mbah_badan(n):
    o = _ibu_badan(n)
    if n == 'mg':
        f = lambda x, y: x + 7 * math.sin(y / 74 + x / 41)
        for k in ('tb_mg', 'tk_mg', 'tl_mg'): o[k] = _lukis(o[k], _garis2(f, np.arange(360, 740, 21), 300, 1270, 3.2, 7), alpha=.42)
    return o
def _daf(nm, f, isi, dasar): f.kunci, f.sumber = nm, dasar; sprite(*isi)(f)
for _n in ('ms', 'mg'):
    _s = str(IB[_n]) + _pg.inspect.getsource(_ibu_badan) + _pg.inspect.getsource(_tk._tgn); _daf(f'mbb_{_n}', (lambda n=_n: _mbah_badan(n)), [f'tb_{_n}', f'tk_{_n}', f'tl_{_n}'], _s + 'b'); _daf(f'mbt_{_n}', (lambda n=_n: _tk._tgn(n)), [f'tt_{_n}_bulat', f'tt_{_n}_buka'], _s + 't'); _daf(f'mbk_{_n}', (lambda n=_n: _mbah_kepala(n)), [f'{_n}_{q}' for q in ('belakang', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1', 'ms')], _s + 'k')
def mbah(im, cam, n, xy, s, t, kepala=None, **k):
    kp = dict(kepala or {}); n == 'ms' and kp.setdefault('tutup', kedip(t, 4, 3.8)); return orang_ibu(im, cam, n, xy, s, t, kepala=kp, **k)
def baring(im, cam, xy, s, t, kepala=None, arah=-1, kaki=True, wajah=True, n='mg', **k):
    """Mbah Sum terbaring lurus sebagai anak tangga. xy = pinggul di dunia; arah -1 = kepala di kiri, 1 = kepala di kanan"""
    th = arah * math.pi / 2; h = UK[n]['hip']; p0 = (xy[0], xy[1] - h * s); kaki and tempel(im, S[f'tk_{n}'], dx=xy[0] - NX, dy=xy[1] - NY - h, rot=th, sx=s, cam=cam); kp = dict(kepala or {}); kp['rot'] = th + kp.get('rot', 0)
    k = {**dict(kiri=(-118, 414), kanan=(118, 414), depan=('kiri', 'kanan')), **k}; hd = (xy[0] + arah * (h + 10) * s, xy[1]); wajah and ibu(im, cam, n, hd, s, t, rot=kp['rot'], belakang=True); orang(im, cam, n, p0, s, t, kepala='kosong', kaki=None, condong=th, **k); wajah and ibu(im, cam, n, hd, s, t, **kp); return hd
# ---------------------------------------------------------------- tangga dari ruang bawah
NA = 12; TB = [1930.0]
for _i in range(1, NA + 1): TB.append(TB[-1] - (104 - 3.2 * _i))    # TB[i] = tinggi injakan anak tangga ke-i
LA = 848                                                        # tepi lantai atas
hw = lambda y: 330 + (y - TB[NA]) / (TB[0] - TB[NA]) * 140
ANG = {}
def angka(n):
    """angka kapur tulisan Rara, sedikit miring"""
    if n not in ANG: K = Sprite(); K.datar(tulis(str(n), 540, 960, 150, putar=(-6, 5, -3, 7)[n % 4]), kertas('#e9e4d4', .10), kasar=3.0, alpha=.88); ANG[n] = K.jadi((540, 960))
    return ANG[n]
def _anak(K, y, y1, a, b, w1, w2):
    """satu anak tangga: papan tegak dari injakan y sampai y1, bibir injakan di atasnya"""
    K.lapis(poli((540 - a, y), (540 + a, y), (540 + b, y1 + 4), (540 - b, y1 + 4)), kertas(w1, .08, .15), by=4, bl=6, ba=.5, tepi=.1, dalam=.12); K.lapis(poli((540 - a - 7, y - 15), (540 + a + 7, y - 15), (540 + a + 9, y + 9), (540 - a - 9, y + 9)), kertas(w2, .08, .16), by=11, bl=11, ba=.75, tepi=.45, dalam=.08)
@sprite('tg_latar', 'tg_bawah')
def _tangga():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#2c3a35', .07, .05), ba=0, tepi=0, dalam=0); W_ = ['#46584f', '#41524a', '#4b5e55', '#3d4e46']
    for i in range(9): x = -20 + i * 130; K.lapis(poli((x, -40), (x + 127, -40), (x + 125, 830), (x + 2, 830)), kertas(W_[i % 4], .07, .09), by=6, bl=8, ba=.5, tepi=.15, dalam=.16)
    K.lapis(kotak(66, 250, 240, 584), kertas('#33241a', .08, .13), by=9, bl=11); K.lapis(kotak(92, 278, 188, 556), kertas('#12110f', .05), by=-4, bl=7, tepi=0)      # pintu kamar, gelap
    for i in range(4): K.lapis(P(('M', 90 + i * 34, 276), ('L', 128 + i * 34, 276), ('C', 132 + i * 34, 500, 116 + i * 30, 640, 122 + i * 28, 800), ('L', 90 + i * 28, 800), ('Z',)), pola(parang(48), ('#6d4a2c', '#765233')[i % 2], '#a98452'), by=4, bl=6, ba=.5, dalam=.2)
    K.lapis(kotak(790, 560, 250, 20), kertas('#6b4a30', .08, .14), by=12, bl=12); [K.lapis(poli((x, 578), (x + 16, 578), (x + 12, 624)), kertas('#4b3322', .07), by=4, bl=5) for x in (812, 1000)]       # ambalan kaleng paku
    K.lapis(kotak(-20, 800, 1120, 50), kertas('#5b4230', .08, .15), by=0, ba=0, tepi=.15); K.lapis(kotak(-20, LA - 6, 1120, 92), kertas('#3f2b1e', .08, .15), by=8, bl=10, ba=.6, tepi=.4)      # lantai atas & balok tepinya
    for i in range(9): x = -20 + i * 130; K.lapis(poli((x, 934), (x + 127, 934), (x + 125, 1960), (x + 2, 1960)), kertas(('#6a6350', '#625b49', '#716a56', '#5d5645')[i % 4], .07, .08), by=6, bl=8, ba=.5, tepi=.14, dalam=.16)
    K.lapis(poli((540 - 352, 932), (540 + 352, 932), (540 + 500, 1960), (540 - 500, 1960)), kertas('#1a130e', .06), by=4, bl=16, ba=.6, tepi=0)
    for i in range(NA, 0, -1): _anak(K, TB[i], TB[i - 1], hw(TB[i]), hw(TB[i - 1]), ('#5e432e', '#573d2a')[i % 2], ('#8a6343', '#80593b')[i % 2])
    for s in (-1, 1):                                           # pipi tangga & tiang pegangan
        X_ = lambda v: 540 + s * v; K.lapis(poli((X_(330), 900), (X_(366), 900), (X_(520), 1960), (X_(472), 1960)), kertas('#4a3221', .08, .14), by=9, bl=10, ba=.6, tepi=.35)
        for y in (1010, 1190, 1410, 1680): x = 350 + (y - 900) * .146; z = .55 + (y - 900) / 1700; K.lapis(kotak(X_(x) - 12 * z, y - 250 * z, 24 * z, 256 * z, 5), kertas('#6f4d32', .08, .14), by=6, bl=7, ba=.5, tepi=.35)
        K.lapis(kotak(X_(350) - 17, 660, 34, 260, 6), kertas('#6f4d32', .08, .14), by=8, bl=9, tepi=.35); K.lapis(E(X_(350), 652, 25, 25), kertas('#8a6343', .08, .1), by=6, bl=7); K.lapis(G(24, (X_(352), 712), (X_(372), 860), (X_(560), 1560)), kertas('#805a3b', .08, .14), by=9, bl=10, ba=.6, tepi=.45)
    o = dict(tg_latar=opak(K)); q = o['tg_latar']['im'].copy(); m = topeng(poli((540 - 326, TB[NA] - 15), (540 + 326, TB[NA] - 15), (540 + 460, 1960), (540 - 460, 1960)), .6); q = (q.astype(np.float32) * m[..., None]).astype(np.uint8); y0 = int(TB[NA] - 24); o['tg_bawah'] = dict(im=q[y0:].copy(), x=0, y=y0, p=(540, 960)); return o
@sprite('tg_pecah', 'tg_papan', 'kl_paku', 'paku1', 'kapur')
def _benda12():
    o = {}; y = TB[NA]; K = Sprite(); r = np.random.default_rng(4)      # papan injakan nomor 12 yang patah: pecahan kayu berdiri di sekitar lubang
    for x0, w, t, m in ((-172, 60, 34, -12), (-120, 44, 64, 10), (-74, 40, 40, -8), (64, 42, 46, 10), (108, 48, 70, -10), (156, 58, 36, 14)): K.lapis(poli((540 + x0, y + 14), (540 + x0 + 4, y - t * .5), (540 + x0 + w * .4 + m, y - t), (540 + x0 + w * .6, y - t * .55), (540 + x0 + w, y - t * .3), (540 + x0 + w, y + 14)), kertas(('#9b7350', '#8a6343')[x0 % 2], .08, .16), by=7, bl=7, ba=.7, tepi=.5)
    o['tg_pecah'] = K.jadi((540, y))
    K = Sprite(); K.lapis(poli((203, 917), (877, 917), (880, 942), (200, 942)), kertas('#96704c', .08, .16), by=10, bl=9, ba=.8, tepi=.5); K.datar(banyak(*[E(x, 929, 5, 5) for x in (232, 262, 820, 848)]), kertas('#140e0a')); o['tg_papan'] = K.jadi((236, 930))
    K = Sprite()                                                # kaleng PAKU: penuh, paku menyembul; poros dasar tengah (540,1100)
    for i in range(26): x = 470 + (i * 37) % 142; a = (x - 540) / 200 + r.uniform(-.25, .25); l = r.uniform(70, 120); yy = 912; xe, ye = x + l * math.sin(a), yy - l * math.cos(a) * r.uniform(.6, 1); K.lapis(G(6.5, (x, yy + 14), (xe, ye)), kertas('#a4a7a2', .06, .08), by=3, bl=4, ba=.6, tepi=.4, dalam=0); K.lapis(E(xe, ye, 12, 7, a), kertas('#c0c2bb', .05), by=2, bl=3, ba=.6, tepi=.4, dalam=0)
    K.lapis(P(('M', 440, 910), ('L', 640, 910), ('L', 632, 1096), ('C', 600, 1112, 480, 1112, 448, 1096), ('Z',)), kertas('#9a4a35', .08, .08), by=12, bl=13); K.lapis(kotak(434, 900, 212, 22, 8), kertas('#b9b3a2', .06, .08), by=5, bl=6, tepi=.5); K.lapis(kotak(452, 964, 176, 82, 4), kertas('#e6dcc0', .05), by=3, bl=4, ba=.5); K.datar(tulis('PAKU', 540, 1006, 60), kertas('#2b2019'), kasar=.4); o['kl_paku'] = K.jadi((540, 1100))
    K = Sprite(); K.lapis(G(9, (540, 900), (540, 1000)), kertas('#a4a7a2', .06), by=4, bl=4); K.lapis(E(540, 898, 17, 8), kertas('#c0c2bb'), by=3, bl=3); o['paku1'] = K.jadi((540, 960)); K = Sprite(); K.lapis(kotak(530, 930, 20, 60, 7), kertas('#efeadb', .05), by=4, bl=5); o['kapur'] = K.jadi((540, 975)); return o
def tangga(cam, t=0, sampai=NA, tigabelas=None, kaleng=True, papan=0.0):
    """im tangga lengkap. sampai = angka kapur yang sudah tertulis; tigabelas = dict kepala Mbah bila anak tangga ke-13 ada; papan = miring papan nomor 12 (goyang)"""
    im = kosong('tg_latar', cam)
    for i in range(1, sampai + 1): y = (TB[i] + TB[i - 1]) / 2 + 6; tempel(im, angka(i), dx=(-34 if i % 2 else -6) * (hw(y) / 400), dy=y - 960, sx=(TB[i - 1] - TB[i]) / 150 * .84, cam=cam)
    if kaleng: tempel(im, S['kl_paku'], dx=930 - 540, dy=562 - 1100, sx=.62, cam=cam)
    if papan is not None and abs(papan) > 1e-4: tempel(im, S['tg_papan'], rot=papan, cam=cam)
    if tigabelas is not None: ke13(im, cam, t, tigabelas)
    return im
def ke13(im, cam, t, kepala, s=.355, dy=0.0): return baring(im, cam, (560, 886 + dy), s, t, kepala=kepala)
# ---------------------------------------------------------------- anak tangga dari dekat: bibir injakan ke-n di y = DY(n), papan tegak di bawahnya
DY = lambda n: 1560 - 300 * (n - 9)
@sprite('td_anak')
def _dekat():
    K = Sprite(); K.lapis(kotak(-60, 988, 1200, 200), kertas('#5e432e', .08, .15), ba=0, tepi=0, dalam=.1); K.datar(banyak(*[G(5, (x, 990), (x + 6, 1184)) for x in (196, 640, 930)]), kertas('#3a281b'), alpha=.6)
    K.lapis(poli((-60, 876), (1140, 876), (1140, 964), (-60, 964)), kertas('#7d5a3c', .08, .17), by=0, ba=0, tepi=.1, dalam=.12); K.lapis(poli((-60, 958), (1140, 954), (1140, 990), (-60, 994)), kertas('#9b7350', .08, .16), by=14, bl=13, ba=.85, tepi=.5); K.datar(banyak(*[E(x, 916, 7, 6) for x in (96, 1002)]), kertas('#23180f')); return dict(td_anak=K.jadi((540, 960)))
@sprite('kaki_blk')
def _kaki_belakang():
    """kaki Rara dari belakang: betis, tumit, sol sandal; poros tumit (540,1500)"""
    K = Sprite(); K.lapis(P(('M', 486, 1512), ('C', 484, 1486, 500, 1470, 540, 1468), ('C', 580, 1470, 596, 1486, 594, 1512), ('C', 580, 1528, 500, 1528, 486, 1512), ('Z',)), kertas('#2b1c14', .06), by=9, bl=9, ba=.75, tepi=.3); K.lapis(P(('M', 470, -40), ('C', 462, 500, 470, 760, 478, 860), ('C', 478, 900, 478, 980, 500, 1160), ('C', 512, 1270, 514, 1340, 506, 1420), ('C', 498, 1470, 510, 1500, 540, 1500), ('C', 570, 1500, 582, 1470, 574, 1420), ('C', 566, 1340, 568, 1270, 580, 1160), ('C', 602, 980, 602, 900, 602, 860), ('C', 610, 760, 618, 500, 610, -40), ('Z',)), kertas('#bd8963', .06, .03), by=12, bl=14, dalam=.28); K.datar(banyak(G(4, (524, 1240), (520, 1330), (522, 1420)), G(4, (556, 1240), (560, 1330), (558, 1420))), kertas('#8f6245'), alpha=.6); K.lapis(P(('M', 502, 1440), ('C', 520, 1424, 560, 1424, 578, 1440), ('L', 576, 1456), ('C', 560, 1442, 520, 1442, 504, 1456), ('Z',)), kertas('#2b1c14'), by=4, bl=5); return dict(kaki_blk=K.jadi((540, 1500)))
def tangga_dekat(cam, n0=7, n1=14, k=1.0, goyang=0.0, tigabelas=None, tn=0):
    im = np.zeros((H, W, 3), np.uint8); im[:] = (24, 19, 17)
    for n in range(n1, n0 - 1, -1):
        if n > 13: continue
        y = DY(n)
        if n == 13:
            tempel(im, S['tg_atas'], dy=y - 960 - 630, cam=cam); tempel(im, S['tg_atas'], dy=y - 960, cam=cam); tigabelas and tigabelas(im); continue
        tempel(im, S['td_anak'], dy=y - 960, rot=goyang if n == 12 else 0, cam=cam, p=(120, 960)); tempel(im, angka(n), dx=250 - 540, dy=y + 122 - 960, sx=1.15, cam=cam, rot=goyang if n == 12 else 0)
    return im
@sprite('tg_atas')
def _atas():                                                    # lantai atas dilihat dari dekat, di belakang anak tangga ke-13
    K = Sprite(); K.lapis(kotak(-60, -20, 1200, 1300), kertas('#2a2019', .08, .1), ba=0, tepi=0, dalam=0)
    for i in range(6): x = -40 + i * 200; K.lapis(poli((x, -30), (x + 196, -30), (x + 194, 650), (x + 2, 650)), kertas(('#46584f', '#41524a', '#4b5e55')[i % 3], .07, .09), by=6, bl=8, ba=.5, tepi=.15, dalam=.14)
    K.lapis(kotak(-60, 640, 1200, 60), kertas('#5b4230', .08, .15), by=12, bl=14, ba=.7, tepi=.4); return dict(tg_atas=K.jadi((540, 960)))
