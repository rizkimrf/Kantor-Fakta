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

# ---------------------------------------------------------------- bidikan (rumus gerak bersama: blender/gerak.py)
sys.path.insert(0, str(SINI)); from gerak import Rencana   # noqa: E402
RC = Rencana(P); BID = RC.BID; LANGKAH = 3                 # sampel kunci gerak tiap 3 frame (linear, tanpa patah)


def kunci_out(sock, nilai, f):
    sock.default_value = nilai; sock.keyframe_insert("default_value", frame=f)


def bahan_boneka(m, tex, vn, vp, px, aspek):
    """UV gambar dilengkungkan di shader: kepala miring di poros leher, dada mengembang (napas). Kembali soket (sudut, napas)."""
    nt = m.node_tree; N, Lk = nt.nodes, nt.links
    def M(op, a, b=None):
        n = N.new("ShaderNodeMath"); n.operation = op
        for k, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[k].default_value = float(v)
            else: Lk.new(v, n.inputs[k])
        return n.outputs[0]
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); Lk.new(tc.outputs["UV"], sp.inputs[0])
    u, v = sp.outputs[0], sp.outputs[1]
    sud = N.new("ShaderNodeValue"); nap = N.new("ShaderNodeValue"); sud.outputs[0].default_value = 0; nap.outputs[0].default_value = 0
    mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"; Lk.new(v, mr.inputs["Value"])
    mr.inputs["From Min"].default_value = vn - .035; mr.inputs["From Max"].default_value = vn + .035
    ang = M("MULTIPLY", M("MULTIPLY", sud.outputs[0], mr.outputs[0]), -1.0)
    c, s_ = M("COSINE", ang), M("SINE", ang)
    du = M("MULTIPLY", M("SUBTRACT", u, px), aspek); dv = M("SUBTRACT", v, vn)
    u1 = M("ADD", M("DIVIDE", M("SUBTRACT", M("MULTIPLY", du, c), M("MULTIPLY", dv, s_)), aspek), px)
    v1 = M("ADD", M("ADD", M("MULTIPLY", du, s_), M("MULTIPLY", dv, c)), vn)
    wb = M("DIVIDE", M("SUBTRACT", v1, vp), max(.05, vn - vp)); wb = M("MINIMUM", M("MAXIMUM", wb, 0.0), 1.0)
    v2 = M("ADD", M("DIVIDE", M("SUBTRACT", v1, vp), M("ADD", M("MULTIPLY", nap.outputs[0], wb), 1.0)), vp)
    cb = N.new("ShaderNodeCombineXYZ"); Lk.new(u1, cb.inputs[0]); Lk.new(v2, cb.inputs[1]); Lk.new(cb.outputs[0], tex.inputs["Vector"])
    return sud.outputs[0], nap.outputs[0]


fokus_kunci = []
for i, b in enumerate(BID):
    f0, f1 = b["_f0"], b["_f1"]; X = i * 400.0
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
        cx, cy, cz = X + W * float(L.get("x", 0)), H * float(L.get("y", 0)), -d + j * 1e-3
        ob.location = (cx, cy, cz)
        m, kuat_cahaya, alfa, tex = bahan_gambar(f"m{i:03d}_{j}", img, sat, terang, tint)
        ob.data.materials.append(m); tampil_hanya(ob, f0, f1); cahaya.append(kuat_cahaya)
        hidup = L.get("jalan") or L.get("boneka") or L.get("goyang")
        if L.get("ayun"):   # benda tergantung tersentak tiap dipukul lalu meluruh (tanpa bolak-balik): {"mulai", "derajat", "poros"}
            A = L["ayun"]; px_, py_ = A.get("poros", [.5, 0])
            poros = bpy.data.objects.new(ob.name + "_poros", None); KOL.objects.link(poros)
            poros.location = (cx + (px_ - .5) * w, cy + (.5 - py_) * h, cz); ob.parent = poros; ob.location = (-(px_ - .5) * w, -(.5 - py_) * h, 0)
            fa = fr(A["mulai"])
            for s_ in range(0, int(FPS * 2.6), 2):
                poros.rotation_euler = (0, 0, math.radians(RC.ayun(A, s_ / FPS))); poros.keyframe_insert("rotation_euler", frame=fa + s_)
        elif hidup:         # tokoh lukisan hidup: poros di kaki (jalan, goyang), kepala & napas di shader
            poros = bpy.data.objects.new(ob.name + "_poros", None); KOL.objects.link(poros)
            poros.location = (cx, cy - h / 2, cz); ob.parent = poros; ob.location = (0, h / 2, 0)
            sud = nap = None
            if L.get("boneka"):
                B = L["boneka"]; sud, nap = bahan_boneka(m, tex, 1 - float(B.get("leher", .2)), 1 - float(B.get("pinggang", .5)), float(B.get("x", .5)), iw / ih)
            for f in sorted(set(list(range(f0, f1, LANGKAH)) + [f1 - 1])):
                dx, dy, putar, kepala, napas = RC.gerak_lapisan(L, f)
                poros.location = (cx + dx * W, cy - h / 2 + dy * H, cz); poros.rotation_euler = (0, 0, math.radians(putar))
                poros.keyframe_insert("location", frame=f); poros.keyframe_insert("rotation_euler", frame=f)
                if sud is not None:
                    kunci_out(sud, math.radians(kepala), f); kunci_out(nap, napas, f)
    # kamera: jalur dasar + guncang + genggam, sampel tiap 3 frame (2 frame saat guncang)
    langkah = 2 if b.get("kamera") == "guncang" else LANGKAH
    for f in sorted(set(list(range(f0, f1, langkah)) + [max(f0, f1 - 1)])):
        CAM.location = RC.kamera(f); CAM.keyframe_insert("location", frame=f)
    for f, v in b["_c"]:
        for c in cahaya: kunci(c, v, f)
    fokus_kunci.append((f0, RC.fokus(i)))
    sn = b.get("sinar")   # sinar lampu menembus kabut: {"x", "y", "jarak", "kuat"}
    if sn:
        d = float(sn.get("jarak", 10)); W = lebar_di(d); H = W * ASPEK
        ld = bpy.data.lights.new(f"sinar{i}", "SPOT"); ld.energy = float(sn.get("kuat", 900)); ld.color = (1, .72, .42)
        coba(lambda: setattr(ld, "spot_size", math.radians(55)), "spot_size"); coba(lambda: setattr(ld, "spot_blend", .6), "spot_blend")
        lo = bpy.data.objects.new(f"sinar{i}", ld); KOL.objects.link(lo)
        lo.location = (X + W * float(sn.get("x", 0)), H * float(sn.get("y", .3)), -d); lo.rotation_euler = (math.radians(-90), 0, 0)
        tampil_hanya(lo, f0, f1)

# fokus kamera per bidikan (tokoh tajam, latar kabur)
coba(lambda: setattr(cam_data.dof, "use_dof", True), "dof")
bpy.context.preferences.edit.keyframe_new_interpolation_type = "CONSTANT"
for f0, (jarak, fst) in fokus_kunci:
    cam_data.dof.focus_distance = jarak; cam_data.dof.keyframe_insert("focus_distance", frame=f0)
    cam_data.dof.aperture_fstop = fst; cam_data.dof.keyframe_insert("aperture_fstop", frame=f0)
# kabut: volume dunia, kerapatan per bidikan
if any(v > 0 for _, v in RC.KABUT):
    wn = ADEGAN.world.node_tree; vol = wn.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (.55, .62, .7, 1); coba(lambda: setattr(vol.inputs["Anisotropy"], "default_value", .35), "anisotropy")
    wo = next(n for n in wn.nodes if n.type == "OUTPUT_WORLD"); wn.links.new(vol.outputs[0], wo.inputs["Volume"])
    for f0, v in RC.KABUT: vol.inputs["Density"].default_value = .035 * v; vol.inputs["Density"].keyframe_insert("default_value", frame=f0)
    for atr, val in (("volumetric_start", .1), ("volumetric_end", 40), ("volumetric_tile_size", "8"), ("volumetric_samples", 48)):
        coba(lambda: setattr(ADEGAN.eevee, atr, val), atr)
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"

# ---------------------------------------------------------------- lapisan di depan kamera: hujan, vinyet, kilat, tirai, butir film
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


rnd = random.Random(7)
garis = {}
for _ in range(260):
    x0, y0, pj, a = rnd.randrange(256), rnd.randrange(512), rnd.randrange(18, 46), rnd.uniform(.18, .45)
    for s in range(pj): garis[(x0, (y0 + s) % 512)] = a * (1 - s / pj)
img_h = gambar_buatan("hujan", 256, 512, lambda x, y: (.8, .85, .95, garis.get((x, y), 0.0)))
_, _, alfa_h, tex_h, m_h = di_depan_kamera("hujan", .6, img_h, ulang=True)
nt = m_h.node_tree; mp = nt.nodes.new("ShaderNodeMapping"); tc = nt.nodes.new("ShaderNodeTexCoord")
nt.links.new(tc.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tex_h.inputs["Vector"])
mp.inputs["Scale"].default_value = (3.2, 1.6, 1)
kunci(mp.inputs["Location"], (0, 0, 0), 1); kunci(mp.inputs["Location"], (.05, NF / FPS * 2.6, 0), NF)   # lokasi UV naik = hujan TURUN
bpy.context.preferences.edit.keyframe_new_interpolation_type = "CONSTANT"
kunci(alfa_h, 0.0, 1)
for f, v in RC.HUJAN: kunci(alfa_h, v, f)
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"

vk = float(WARNA.get("vinyet", .45))
img_v = gambar_buatan("vinyet", 192, 108, lambda x, y: (0, 0, 0, min(1, max(0, (math.hypot((x / 191 - .5) * 1.25, (y / 107 - .5)) - .32) * 2.2)) * vk))
di_depan_kamera("vinyet", .55, img_v)

img_k = gambar_buatan("kilat", 4, 4, lambda x, y: (1, 1, 1, 1))
_, _, alfa_k, _, _ = di_depan_kamera("kilat", .48, img_k, skala=1.2)
for f, v in RC.KL: kunci(alfa_k, v, f)

img_t = gambar_buatan("tirai", 4, 4, lambda x, y: (0, 0, 0, 1))
_, _, alfa_t, _, _ = di_depan_kamera("tirai", .5, img_t, skala=1.2)
for f, v in RC.TK: kunci(alfa_t, v, f)

# butir film: derau prosedural 4D yang berganti tiap frame, sangat tipis
bt = float(P.get("butir", .06))
if bt > 0:
    W = lebar_di(.42) * 1.06; ob = bidang("butir", W, W * ASPEK); ob.parent = CAM; ob.location = (0, 0, -.42)
    m = bpy.data.materials.new("m_butir"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, Lk = nt.nodes, nt.links
    nz = N.new("ShaderNodeTexNoise"); coba(lambda: setattr(nz, "noise_dimensions", "4D"), "noise 4D")
    nz.inputs["Scale"].default_value = 900.0; coba(lambda: setattr(nz.inputs["Detail"], "default_value", 0.0), "detail")
    em = N.new("ShaderNodeEmission"); tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); out = N.new("ShaderNodeOutputMaterial")
    Lk.new(nz.outputs["Fac"], em.inputs["Color"]); mx.inputs[0].default_value = bt
    Lk.new(tr.outputs[0], mx.inputs[1]); Lk.new(em.outputs[0], mx.inputs[2]); Lk.new(mx.outputs[0], out.inputs["Surface"])
    transparan(m); ob.data.materials.append(m)
    w4 = nz.inputs.get("W")
    if w4 is not None: kunci(w4, 0.0, 1); kunci(w4, NF * .37, NF)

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
