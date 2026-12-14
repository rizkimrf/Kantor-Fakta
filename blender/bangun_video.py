"""RADIO KENTONGAN — perakit VIDEO PANJANG 16:9 di Blender (Ken & Kiki, 14 Des 2026; keputusan Bos 14 Des 23.48).

Pembagian kerja:
  Cloud (Claude): cerita, naskah, suara ElevenLabs, campuran audio, subtitle, daftar bidikan + gambar lapisan
                  -> folder paket (paket.json + campuran.mp3 + gambar) lewat scripts/siapkan_paket_panjang.py
  Laptop (Blender, tanpa token): membangun adegan 2,5D (lapisan gambar berjarak = paralaks), gerak kamera,
                  kedip lampu, kilat, hujan, noir, vinyet, transisi, subtitle, lalu merender final_panjang.mp4.

Pemakaian (Windows: cukup seret folder paket ke render-panjang.bat):
  blender -b -P bangun_video.py -- <folder_paket>                 render penuh -> <folder_paket>/final_panjang.mp4
  blender -b -P bangun_video.py -- <folder_paket> --cek 5 120 600  gambar uji PNG di detik tsb (cepat)
  blender -b -P bangun_video.py -- <folder_paket> --dari 0 --sampai 300   render sebagian (laptop RAM kecil)
  blender -b -P bangun_video.py -- <folder_paket> --simpan         simpan proyek.blend untuk dibuka & diubah manual
  blender -b -P bangun_video.py -- --uji                           paket contoh buatan sendiri (tes pemasangan)
Diuji untuk Blender 4.2 LTS ke atas (termasuk 5.x); setiap API yang berubah antar versi dibungkus cadangan.
Format paket.json: lihat blender/README.md.
"""
import bpy, json, math, random, sys, wave, struct
from pathlib import Path

ARG = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
SINI = Path(__file__).resolve().parent
LENSA, SENSOR = 50.0, 36.0          # lebar terlihat pada jarak d = d * SENSOR / LENSA
MARGIN = 1.22                        # lapisan penuh dibuat lebih besar dari layar: geser/guncang tanpa tepi kosong


def peringatan(msg): print(f"[peringatan] {msg}")


def opsi(nama, bawaan=None, banyak=False):
    if nama not in ARG: return bawaan
    i = ARG.index(nama)
    if banyak:
        out = []
        for x in ARG[i + 1:]:
            if x.startswith("--"): break
            out.append(float(x))
        return out
    return ARG[i + 1]


def coba(fn, label):
    try: fn(); return True
    except Exception as e: peringatan(f"{label}: {e}"); return False


# ---------------------------------------------------------------- paket uji (tanpa file luar)
def buat_paket_uji(d: Path):
    d.mkdir(parents=True, exist_ok=True); (d / "gambar").mkdir(exist_ok=True)

    def simpan(nama, w, h, fpx):
        img = bpy.data.images.new(nama, w, h, alpha=True)
        px = [0.0] * (w * h * 4)
        for y in range(h):
            for x in range(w):
                r, g, b, a = fpx(x / (w - 1), y / (h - 1)); k = (y * w + x) * 4
                px[k:k + 4] = (r, g, b, a)
        img.pixels.foreach_set(px)
        img.filepath_raw = str(d / "gambar" / f"{nama}.png"); img.file_format = "PNG"; img.save()
        bpy.data.images.remove(img)

    simpan("latar", 320, 180, lambda u, v: (.05 + .25 * v, .07 + .2 * v, .12 + .3 * v, 1))                      # langit malam
    simpan("rumah", 320, 180, lambda u, v: ((.02, .02, .03, 1) if v < .35 + .15 * math.sin(u * 9) * (u > .5) else (0, 0, 0, 0)))
    simpan("sosok", 120, 240, lambda u, v: ((.9, .85, .7, 1) if (u - .5) ** 2 / .08 + (v - .45) ** 2 / .16 < 1 or
                                             (u - .5) ** 2 + (v - .85) ** 2 < .02 else (0, 0, 0, 0)))
    sr, dur = 44100, 12.0                                                                                         # dengung + 3 ketukan
    with wave.open(str(d / "campuran.wav"), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        fr = bytearray()
        for i in range(int(sr * dur)):
            t = i / sr; s = .12 * math.sin(2 * math.pi * 55 * t) * (.6 + .4 * math.sin(t * 1.3))
            for tk in (1.0, 4.2, 8.4):
                if 0 <= t - tk < .25: s += .6 * math.sin(2 * math.pi * 420 * t) * math.exp(-(t - tk) * 18)
            fr += struct.pack("<h", int(max(-1, min(1, s)) * 32000))
        w.writeframes(bytes(fr))
    p = {"judul": "Uji Blender Radio Kentongan", "fps": 30, "durasi": dur, "audio": [{"file": "campuran.wav"}],
         "warna": {"noir": True, "vinyet": .5},
         "bab": [{"detik": .3, "teks": "UJI · RADIO KENTONGAN", "durasi": 2.2}],
         "subtitle": [{"mulai": 1.0, "selesai": 3.6, "teks": "Malam itu hujan tidak berhenti."},
                      {"mulai": 4.2, "selesai": 7.6, "teks": "Ada yang berdiri di ujung gang.", "nama": "Tamu"},
                      {"mulai": 8.4, "selesai": 11.2, "teks": "Kalau semua bergerak, Blender siap."}],
         "bidikan": [
             {"mulai": 0, "selesai": 4.2, "kamera": "dorong", "hujan": .8, "transisi": "pudar",
              "lapisan": [{"file": "gambar/latar.png", "jarak": 14, "isi": "penuh"}, {"file": "gambar/rumah.png", "jarak": 7, "isi": "penuh"}]},
             {"mulai": 4.2, "selesai": 8.4, "kamera": "geser_kanan", "lampu": "kedip", "hujan": .5,
              "lapisan": [{"file": "gambar/latar.png", "jarak": 14, "isi": "penuh"}, {"file": "gambar/rumah.png", "jarak": 8, "isi": "penuh"},
                          {"file": "gambar/sosok.png", "jarak": 5, "tinggi": .55, "x": .18, "y": -.12}]},
             {"mulai": 8.4, "selesai": 12.0, "kamera": "guncang", "kilat": [9.2], "hangat": True,
              "lapisan": [{"file": "gambar/latar.png", "jarak": 12, "isi": "penuh"}, {"file": "gambar/sosok.png", "jarak": 4, "tinggi": .8}]}]}
    (d / "paket.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
    return d


# ---------------------------------------------------------------- persiapan
if "--uji" in ARG:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    PAKET = buat_paket_uji(SINI / "_uji")
else:
    if not ARG or ARG[0].startswith("--"): sys.exit("Pakai: blender -b -P bangun_video.py -- <folder_paket>   (atau -- --uji)")
    PAKET = Path(ARG[0]).resolve()
    if (PAKET / "paket").is_dir() and not (PAKET / "paket.json").exists(): PAKET = PAKET / "paket"
    if not (PAKET / "paket.json").exists(): sys.exit(f"paket.json tidak ditemukan di {PAKET}")
P = json.loads((PAKET / "paket.json").read_text(encoding="utf-8"))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"

FPS = int(P.get("fps", 30)); LEBAR, TINGGI = P.get("ukuran", [1920, 1080]); ASPEK = TINGGI / LEBAR
def fr(t): return 1 + int(round(float(t) * FPS))
DURASI = float(P.get("durasi") or max(b["selesai"] for b in P["bidikan"]))
NF = fr(DURASI)
WARNA = {"noir": True, "vinyet": .45, **P.get("warna", {})}

RAKIT = bpy.context.scene; RAKIT.name = "Rakit"                       # scene aktif: VSE (adegan + subtitle + suara)
ADEGAN = bpy.data.scenes.new("Adegan")                                # scene 3D
for sc in (RAKIT, ADEGAN):
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = LEBAR, TINGGI, 100
    sc.render.fps, sc.frame_start, sc.frame_end = FPS, 1, NF
    coba(lambda: setattr(sc.view_settings, "view_transform", "Standard"), "view_transform")   # warna PNG apa adanya
    coba(lambda: setattr(sc.view_settings, "look", "None"), "look")
for e in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
    try: ADEGAN.render.engine = e; break
    except TypeError: pass
coba(lambda: setattr(ADEGAN.eevee, "taa_render_samples", 8), "sampel eevee")
coba(lambda: setattr(ADEGAN.render, "filter_size", 1.0), "filter_size")
ADEGAN.render.use_motion_blur = False
ADEGAN.world = bpy.data.worlds.new("Gelap"); ADEGAN.world.use_nodes = True
coba(lambda: ADEGAN.world.node_tree.nodes["Background"].inputs[0].__setattr__("default_value", (0, 0, 0, 1)), "latar dunia")
KOL = ADEGAN.collection

cam_data = bpy.data.cameras.new("Kamera"); cam_data.lens, cam_data.sensor_width = LENSA, SENSOR
cam_data.clip_start, cam_data.clip_end = .05, 500
CAM = bpy.data.objects.new("Kamera", cam_data); KOL.objects.link(CAM); ADEGAN.camera = CAM


def lebar_di(d): return d * SENSOR / LENSA


def bidang(nama, w, h):
    me = bpy.data.meshes.new(nama)
    me.from_pydata([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name="UVMap")
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = c
    me.update(); ob = bpy.data.objects.new(nama, me); KOL.objects.link(ob); return ob


def transparan(m):
    if not coba(lambda: setattr(m, "surface_render_method", "BLENDED"), "surface_render_method"):
        coba(lambda: setattr(m, "blend_method", "BLEND"), "blend_method")
    coba(lambda: setattr(m, "use_backface_culling", False), "backface")


def bahan_gambar(nama, img, sat, terang, tint, ulang=False):
    """Gambar tanpa bayangan (emission) + alfa. Kembali: (material, soket kekuatan cahaya, soket alfa-kali)."""
    m = bpy.data.materials.new(nama); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes, nt.links
    tex = N.new("ShaderNodeTexImage"); tex.image = img; tex.extension = "REPEAT" if ulang else "CLIP"
    hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = sat; hs.inputs["Value"].default_value = terang
    tn = N.new("ShaderNodeVectorMath"); tn.operation = "MULTIPLY"; tn.inputs[1].default_value = tint
    em = N.new("ShaderNodeEmission"); tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
    ak = N.new("ShaderNodeMath"); ak.operation = "MULTIPLY"; ak.inputs[1].default_value = 1.0; ak.use_clamp = True
    out = N.new("ShaderNodeOutputMaterial")
    L.new(tex.outputs["Color"], hs.inputs["Color"]); L.new(hs.outputs["Color"], tn.inputs[0]); L.new(tn.outputs[0], em.inputs["Color"])
    L.new(tex.outputs["Alpha"], ak.inputs[0]); L.new(ak.outputs[0], mx.inputs[0])
    L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs["Surface"])
    transparan(m)
    return m, em.inputs["Strength"], ak.inputs[1], tex


def kunci(sock, nilai, f):
    sock.default_value = nilai; sock.keyframe_insert("default_value", frame=f)


def warna_bidikan(b):
    if b.get("hangat") or not WARNA.get("noir"): return 1.0, 1.0, (1, 1, 1)
    return WARNA.get("saturasi", .6), WARNA.get("terang", .93), tuple(WARNA.get("dingin", (.86, .92, 1.0)))


GAMBAR = {}
def muat(rel):
    p = (PAKET / rel).resolve()
    if p not in GAMBAR:
        if not p.exists(): sys.exit(f"Gambar tidak ada: {p}")
        GAMBAR[p] = bpy.data.images.load(str(p), check_existing=True)
    return GAMBAR[p]


def tampil_hanya(ob, f0, f1):
    """Objek hanya ikut dirender di bidikannya (hemat memori & waktu)."""
    if f0 > 1: ob.hide_render = True; ob.keyframe_insert("hide_render", frame=1)
    ob.hide_render = False; ob.keyframe_insert("hide_render", frame=f0)
    if f1 <= NF: ob.hide_render = True; ob.keyframe_insert("hide_render", frame=f1)



def rentang_tampil(ob, rentang):
    """Objek terlihat hanya di rentang frame [(a, b), ...] (b eksklusif)."""
    ob.hide_render = True; ob.keyframe_insert("hide_render", frame=1)
    for a, z in rentang:
        if z <= a: continue
        ob.hide_render = False; ob.keyframe_insert("hide_render", frame=a)
        ob.hide_render = True; ob.keyframe_insert("hide_render", frame=z)


def tokoh_sprite(nama, L, X, j, f0, f1, sat, terang, tint):
    """Tokoh berakting: satu bidang per keadaan (ekspresi, mulut @1/@2, kedip '!'), ganti sesuai jadwal; napas halus.
    L = {"sprite": {"keadaan": {kunci: file}, "jadwal": [[detik, kunci], ...]}, "jarak", "tinggi", "x", "y", "napas"}"""
    S = L["sprite"]; d = float(L.get("jarak", 5)); W = lebar_di(d); H = W * ASPEK
    jad = sorted(([fr(t), k] for t, k in S["jadwal"]), key=lambda x: x[0])
    rent = {}
    for n, (a, k) in enumerate(jad):
        z = jad[n + 1][0] if n + 1 < len(jad) else f1
        a, z = max(a, f0), min(z, f1)
        if z > a: rent.setdefault(k, []).append((a, z))
    if not rent: rent = {next(iter(S["keadaan"])): [(f0, f1)]}
    contoh = muat(next(iter(S["keadaan"].values()))); ia = contoh.size[1] / max(contoh.size[0], 1)
    h = H * float(L.get("tinggi", .8)); w = h / ia
    poros = bpy.data.objects.new(nama + "_poros", None); KOL.objects.link(poros)          # poros di kaki: napas dari bawah
    poros.location = (X + W * float(L.get("x", 0)), H * float(L.get("y", 0)) - h / 2, -d + j * 1e-3)
    out = []
    for k, rr in rent.items():
        ob = bidang(f"{nama}_{k}", w, h); ob.parent = poros; ob.location = (0, h / 2, 0)
        m, kc, _, _ = bahan_gambar(f"m_{nama}_{k}", muat(S["keadaan"][k]), sat, terang, tint)
        ob.data.materials.append(m); rentang_tampil(ob, rr); out.append(kc)
    if L.get("napas", True):
        bpy.context.preferences.edit.keyframe_new_interpolation_type = "BEZIER"
        per = int(FPS * 1.8)
        for f in range(f0, f1 + per, per):
            naik = ((f - f0) // per) % 2 == 1
            poros.scale = (1, 1.008 if naik else 1.0, 1); poros.keyframe_insert("scale", frame=min(f, f1))
        bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
    return out

# ---------------------------------------------------------------- bidikan
rnd = random.Random(1013)
BID = sorted(P["bidikan"], key=lambda b: b["mulai"])
for i, b in enumerate(BID):
    b["_f0"] = fr(b["mulai"]); b["_f1"] = fr(BID[i + 1]["mulai"]) if i + 1 < len(BID) else NF + 1
    if isinstance(b.get("gambar"), str) and not b.get("lapisan"): b["lapisan"] = [{"file": b["gambar"], "jarak": 10, "isi": "penuh"}]

TIRAI_KUNCI = []          # (frame, alfa) untuk tirai hitam (pudar)
KILAT_KUNCI = []          # frame kilat
HUJAN_KUNCI = []          # (frame, kuat)
for i, b in enumerate(BID):
    f0, f1 = b["_f0"], b["_f1"]; X = i * 400.0; kuat = float(b.get("kuat", 1.0))
    sat, terang, tint = warna_bidikan(b); cahaya = []
    for j, L in enumerate(b["lapisan"]):
        if "sprite" in L:
            cahaya += tokoh_sprite(f"b{i:03d}_l{j}", L, X, j, f0, f1, sat, terang, tint); continue
        img = muat(L["file"]); d = float(L.get("jarak", 10 - 2 * j)); iw, ih = img.size; ia = ih / max(iw, 1)
        W = lebar_di(d); H = W * ASPEK
        if L.get("isi", "penuh" if j == 0 else "asli") == "penuh":
            w = max(W * MARGIN, H * MARGIN / ia); h = w * ia
        else:
            h = H * float(L.get("tinggi", .8)); w = h / ia
        ob = bidang(f"b{i:03d}_l{j}", w, h)
        ob.location = (X + W * float(L.get("x", 0)), H * float(L.get("y", 0)), -d + j * 1e-3)
        m, kuat_cahaya, alfa, _ = bahan_gambar(f"m{i:03d}_{j}", img, sat, terang, tint)
        ob.data.materials.append(m); tampil_hanya(ob, f0, f1); cahaya.append(kuat_cahaya)
        if L.get("ayun"):   # benda tergantung berayun saat dipukul: {"mulai": detik, "derajat": 3, "poros": [fx, fy]}
            A = L["ayun"]; px, py = A.get("poros", [.5, 0])
            poros = bpy.data.objects.new(ob.name + "_poros", None); KOL.objects.link(poros)
            poros.location = (ob.location.x + (px - .5) * w, ob.location.y + (.5 - py) * h, ob.location.z)
            ob.parent = poros; ob.location = (-(px - .5) * w, -(.5 - py) * h, 0)
            fa = fr(A["mulai"])
            for s_ in range(0, int(FPS * 2.6), 2):
                u = s_ / FPS; poros.rotation_euler = (0, 0, math.radians(A.get("derajat", 3)) * math.exp(-u / .9) * math.sin(2 * math.pi * 1.6 * u))
                poros.keyframe_insert("rotation_euler", frame=fa + s_)

    # gerak kamera (posisi dalam ruang bidikan ini)
    k = b.get("kamera", "napas"); n = f1 - f0
    awal, akhir = [X, 0, 0], [X, 0, 0]
    if k == "dorong": akhir[2] = -1.1 * kuat
    elif k == "tarik": awal[2] = -1.1 * kuat
    elif k == "napas": akhir[2] = -.3 * kuat
    elif k in ("geser_kiri", "geser_kanan", "geser"):
        s = (.55 if k != "geser_kiri" else -.55) * kuat; awal[0] -= s / 2; akhir[0] += s / 2
    elif k == "naik": awal[1] -= .3 * kuat; akhir[1] += .3 * kuat
    elif k == "guncang": akhir[2] = -.4 * kuat
    CAM.location = awal; CAM.keyframe_insert("location", frame=f0)
    if k == "guncang":                                                   # sentakan yang meluruh (tanpa bolak-balik lambat)
        for s in range(2, min(n - 1, int(FPS * 2.2)), 2):
            u = s / max(n - 1, 1); a = .09 * kuat * math.exp(-s / (FPS * .7))
            CAM.location = (awal[0] + (1 if (s // 2) % 2 else -1) * a * rnd.uniform(.6, 1), awal[1] + (1 if (s // 4) % 2 else -1) * a * rnd.uniform(.4, .7), awal[2] + (akhir[2] - awal[2]) * u)
            CAM.keyframe_insert("location", frame=f0 + s)
    CAM.location = akhir; CAM.keyframe_insert("location", frame=max(f0, f1 - 1))

    # cahaya: dasar, redup, kedip, padam, kilat
    dasar = float(b.get("terang", 1.0)) * (.72 if b.get("lampu") == "redup" else 1.0)
    for c in cahaya: kunci(c, dasar, f0); kunci(c, dasar, max(f0, f1 - 1))
    if b.get("lampu") == "kedip":
        f = f0 + int(FPS * rnd.uniform(.6, 1.4))
        while f < f1 - 22:
            for c in cahaya:
                kunci(c, dasar, f - 1); kunci(c, dasar * .55, f + 4); kunci(c, dasar * .8, f + 8); kunci(c, dasar * .5, f + 12); kunci(c, dasar, f + 20)
            f += int(FPS * rnd.uniform(2.4, 4.5))
    if b.get("padam") is not None:
        fp = fr(b["padam"])
        for c in cahaya: kunci(c, dasar, fp); kunci(c, dasar * .25, fp + int(FPS * .4)); kunci(c, dasar * .25, max(fp + int(FPS * .4), f1 - 1))
    for t in b.get("kilat", []):   # 15 Des QC: kilat = cahaya putih rata seluruh layar (bukan memutihkan lapisan depan saja)
        fk = fr(t); KILAT_KUNCI.append(fk)
        for c in cahaya: kunci(c, dasar, fk - 1); kunci(c, dasar * 1.25, fk); kunci(c, dasar, fk + 9)

    if b.get("transisi") == "pudar":
        h = int(FPS * .35)
        TIRAI_KUNCI += [(max(1, f0 - h), 0.0), (f0, .88), (f0 + h, 0.0)] if f0 > 1 else [(1, .88), (1 + 2 * h, 0.0)]
    HUJAN_KUNCI.append((f0, float(b.get("hujan", 0))))

# ---------------------------------------------------------------- lapisan di depan kamera: hujan, vinyet, tirai
def gambar_buatan(nama, w, h, fpx):
    img = bpy.data.images.new(nama, w, h, alpha=True); px = [0.0] * (w * h * 4)
    for y in range(h):
        for x in range(w):
            k = (y * w + x) * 4; px[k:k + 4] = fpx(x, y)
    img.pixels.foreach_set(px); img.pack(); return img


def di_depan_kamera(nama, z, img, ulang=False, skala=1.0):
    W = lebar_di(z) * 1.04 * skala; ob = bidang(nama, W, W * ASPEK); ob.parent = CAM; ob.location = (0, 0, -z)
    m, kc, alfa, tex = bahan_gambar("m_" + nama, img, 1.0, 1.0, (1, 1, 1), ulang)
    ob.data.materials.append(m); return ob, kc, alfa, tex, m


# hujan: garis tipis acak, tekstur diulang & digulir turun
garis = {}
for _ in range(260):
    x0, y0, pj, a = rnd.randrange(256), rnd.randrange(512), rnd.randrange(18, 46), rnd.uniform(.18, .45)
    for s in range(pj): garis[(x0, (y0 + s) % 512)] = a * (1 - s / pj)
img_h = gambar_buatan("hujan", 256, 512, lambda x, y: (.8, .85, .95, garis.get((x, y), 0.0)))
_, _, alfa_h, tex_h, m_h = di_depan_kamera("hujan", .6, img_h, ulang=True)
nt = m_h.node_tree; mp = nt.nodes.new("ShaderNodeMapping"); tc = nt.nodes.new("ShaderNodeTexCoord")
nt.links.new(tc.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tex_h.inputs["Vector"])
mp.inputs["Scale"].default_value = (3.2, 1.6, 1)
kunci(mp.inputs["Location"], (0, 0, 0), 1); kunci(mp.inputs["Location"], (.05, NF / FPS * 2.6, 0), NF)
bpy.context.preferences.edit.keyframe_new_interpolation_type = "CONSTANT"
kunci(alfa_h, 0.0, 1)
for f, v in HUJAN_KUNCI: kunci(alfa_h, v, f)
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"

# vinyet
vk = float(WARNA.get("vinyet", .45))
img_v = gambar_buatan("vinyet", 192, 108, lambda x, y: (0, 0, 0, min(1, max(0, (math.hypot((x / 191 - .5) * 1.25, (y / 107 - .5)) - .32) * 2.2)) * vk))
di_depan_kamera("vinyet", .55, img_v)

# kilat: bidang putih di depan kamera, terang rata seluruh layar
img_k = gambar_buatan("kilat", 4, 4, lambda x, y: (1, 1, 1, 1))
_, _, alfa_k, _, _ = di_depan_kamera("kilat", .48, img_k, skala=1.2)
kunci(alfa_k, 0.0, 1)
for fk in KILAT_KUNCI: kunci(alfa_k, 0.0, fk - 1); kunci(alfa_k, .55, fk); kunci(alfa_k, .3, fk + 2); kunci(alfa_k, 0.0, fk + 9)

# tirai hitam: pudar antar-bidikan + pudar ke hitam di akhir
img_t = gambar_buatan("tirai", 4, 4, lambda x, y: (0, 0, 0, 1))
_, _, alfa_t, _, _ = di_depan_kamera("tirai", .5, img_t, skala=1.2)
kunci(alfa_t, 0.0, 1)
for f, v in sorted(TIRAI_KUNCI + ([(max(1, NF - FPS), 0.0), (NF, 1.0)] if P.get("pudar_akhir") else [])): kunci(alfa_t, v, f)

# overlay PNG (judul pembuka, subtitle, kartu bab, logo, end screen): {file, mulai, selesai, pudar, x, y, skala}
for k, o in enumerate(P.get("overlay", [])):
    img = muat(o["file"]); iw, ih = img.size; z = .45 - k * 2e-5
    sk = float(o.get("skala", iw / LEBAR)); Wz = lebar_di(z)
    ob = bidang(f"ov{k:04d}", Wz * sk, Wz * sk * ih / iw); ob.parent = CAM
    ob.location = (Wz * float(o.get("x", 0)), Wz * ASPEK * float(o.get("y", 0)), -z)
    m, _, alfa, _ = bahan_gambar(f"m_ov{k:04d}", img, 1.0, 1.0, (1, 1, 1)); ob.data.materials.append(m)
    a, zf = fr(o["mulai"]), fr(o["selesai"]); rentang_tampil(ob, [(a, zf)])
    pd = int(FPS * float(o.get("pudar", 0)))
    if pd:
        kunci(alfa, 1.0 if o.get("masuk") is False else 0.0, a); kunci(alfa, 1.0, a + pd); kunci(alfa, 1.0, max(a + pd, zf - pd))
        kunci(alfa, 1.0 if o.get("keluar") is False else 0.0, zf)

# ---------------------------------------------------------------- RAKIT: adegan + subtitle + kartu bab + suara
se = RAKIT.sequence_editor_create()
STRIPS = se.strips if hasattr(se, "strips") else se.sequences
s_adegan = STRIPS.new_scene("Adegan", ADEGAN, 1, 1)
coba(lambda: setattr(s_adegan, "frame_final_duration", NF), "durasi adegan")
coba(lambda: setattr(s_adegan, "scene_input", "CAMERA"), "scene_input")

FONT = None
for cand in (PAKET / "Poppins-Bold.ttf", SINI.parent / "aset/font/Poppins-Bold.ttf"):
    if cand.exists(): FONT = bpy.data.fonts.load(str(cand)); break


def teks(nama, isi, t0, t1, kanal, ukuran, y, warna=(1, 1, 1, 1), jangkar="BOTTOM"):
    a, z = fr(t0), max(fr(t0) + 1, fr(t1))
    try: s = STRIPS.new_effect(name=nama, type="TEXT", channel=kanal, frame_start=a, frame_end=z)
    except TypeError: s = STRIPS.new_effect(name=nama, type="TEXT", channel=kanal, frame_start=a, length=z - a)
    s.text = isi
    for atr, v in (("font_size", ukuran), ("color", warna), ("use_outline", True), ("outline_color", (0, 0, 0, 1)),
                   ("outline_width", .12), ("use_shadow", True), ("shadow_color", (0, 0, 0, .8)), ("wrap_width", .82),
                   ("location", (.5, y)), ("anchor_x", "CENTER"), ("anchor_y", jangkar),
                   ("align_x", "CENTER"), ("alignment_x", "CENTER")):
        try: setattr(s, atr, v)
        except (AttributeError, TypeError, ValueError): pass
    if FONT is not None: coba(lambda: setattr(s, "font", FONT), "font")
    return s


subs = P.get("subtitle", [])
if isinstance(subs, str):                    # boleh berupa file .srt
    import re
    raw = (PAKET / subs).read_text(encoding="utf-8").replace("\r", "")
    def ds(x): h, m, s = x.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)
    subs = [{"mulai": ds(a), "selesai": ds(b), "teks": " ".join(t.split("\n")).strip()}
            for a, b, t in re.findall(r"(\S+) --> (\S+)\n(.*?)(?:\n\n|\Z)", raw, re.S)]
if P.get("subtitle_bakar", True):
    for k, s in enumerate(subs):
        teks(f"sub{k:04d}", s["teks"], s["mulai"], s["selesai"], 3 + k % 2, int(P.get("ukuran_sub", 54)), .075)
        if s.get("nama"): teks(f"nama{k:04d}", s["nama"].upper(), s["mulai"], s["selesai"], 5, 30, .165, (1, .72, .2, 1))
for k, c in enumerate(P.get("bab", [])):
    teks(f"bab{k}", c["teks"], c["detik"], c["detik"] + c.get("durasi", 2.5), 6, int(c.get("ukuran", 84)), .5, (1, 1, 1, 1), "CENTER")

kanal = 8
for a in P.get("audio", []):
    p = (PAKET / a["file"]).resolve()
    if not p.exists(): sys.exit(f"Audio tidak ada: {p}")
    s = STRIPS.new_sound(Path(a["file"]).stem, str(p), kanal, fr(a.get("mulai", 0))); kanal += 1
    s.volume = float(a.get("volume", 1.0))
for k, x in enumerate(P.get("sfx", [])):
    s = STRIPS.new_sound(f"sfx{k}", str((PAKET / x["file"]).resolve()), kanal + k % 4, fr(x["detik"]))
    s.volume = float(x.get("volume", 1.0))


# ---------------------------------------------------------------- keluaran
def format_video():
    r = RAKIT.render; im = r.image_settings
    if hasattr(im, "media_type"): coba(lambda: setattr(im, "media_type", "VIDEO"), "media_type")
    im.file_format = "FFMPEG"; f = r.ffmpeg
    for atr, v in (("format", "MPEG4"), ("codec", "H264"), ("constant_rate_factor", "HIGH"), ("ffmpeg_preset", "GOOD"),
                   ("gopsize", FPS * 2), ("audio_codec", "AAC"), ("audio_bitrate", 192), ("audio_channels", "STEREO"),
                   ("audio_mixrate", 48000)):
        coba(lambda: setattr(f, atr, v), f"ffmpeg.{atr}")


def format_gambar():
    im = RAKIT.render.image_settings
    if hasattr(im, "media_type"): coba(lambda: setattr(im, "media_type", "IMAGE"), "media_type")
    im.file_format = "PNG"


if "--simpan" in ARG:
    bpy.ops.wm.save_as_mainfile(filepath=str(PAKET / "proyek.blend")); print(f"[ok] {PAKET / 'proyek.blend'}")

cek = opsi("--cek", banyak=True)
if cek:
    format_gambar()
    for t in cek:
        RAKIT.frame_set(fr(t)); RAKIT.render.filepath = str(PAKET / f"cek_{t:07.1f}.png")
        bpy.ops.render.render(write_still=True)
    print(f"[ok] {len(cek)} gambar uji di {PAKET}")
elif "--simpan" not in ARG or "--render" in ARG:
    a, z = opsi("--dari"), opsi("--sampai")
    if a is not None: RAKIT.frame_start = fr(a)
    if z is not None: RAKIT.frame_end = min(NF, fr(z))
    nama = "final_panjang.mp4" if a is None and z is None else f"final_{float(a or 0):06.0f}-{float(z or DURASI):06.0f}.mp4"
    format_video(); RAKIT.render.filepath = str(PAKET / nama); RAKIT.render.use_file_extension = False
    print(f"[mulai] {RAKIT.frame_end - RAKIT.frame_start + 1} frame, {FPS} fps -> {PAKET / nama}")
    bpy.ops.render.render(animation=True)
    print(f"[ok] selesai: {PAKET / nama}")
