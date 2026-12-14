"""Alat bersama VIDEO PANJANG (Kiki, 15 Des 2026): ekspor gambar set & tokoh ke PNG, teks layar (subtitle, judul,
kartu bab, merek) sebagai PNG berhuruf persis, dan jadwal akting tokoh (ekspresi, gerak bibir, kedip).
Dipakai scripts/siapkan_paket_panjang.py dan blender/prototipe/buat_prototipe.py.
"""
import base64, json, random, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = Path(__file__).resolve().parents[1]
FONT_P = R / "aset/font/Poppins-Bold.ttf"
FONT_L = R / "aset/font/Lora-Bold.ttf"
WARNA_TOKOH = {"dodi": (120, 200, 255), "nek": (201, 162, 74), "upik": (232, 145, 58), "penelepon": (255, 154, 164),
               "tamu_tua": (201, 162, 74), "tamu_pria": (150, 190, 150), "tamu_anak": (232, 145, 58)}
# kode tokoh -> fungsi gambar (studio-aset/tokoh-kentongan-alt.js); tamu memakai set C
GAMBAR_TOKOH = {"ratih": "TOKOH_ALT.B.penyiar", "dodi": "TOKOH_ALT.B.produser", "nek": "TOKOH_ALT.B.penjaga",
                "upik": "TOKOH_ALT.B.anak", "tamu_tua": "TOKOH_ALT.C.penjaga", "tamu_pria": "TOKOH_ALT.C.penyiar",
                "tamu_anak": "TOKOH_ALT.C.anak"}


def _font_css():
    def u(p): return "data:font/ttf;base64," + base64.b64encode(Path(p).read_bytes()).decode()
    mono = next((p for p in (Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"),) if p.exists()), None)
    css = f"@font-face{{font-family:P;src:url({u(FONT_P)})}}@font-face{{font-family:L;src:url({u(FONT_L)})}}"
    if mono: css += f"@font-face{{font-family:M;src:url({u(mono)})}}"
    return css


def ekspor(daftar, keluar: Path):
    """daftar: [(nama_file, ekspresi_js, lebar, tinggi, css_filter)] -> PNG transparan di folder keluar.
    ekspresi_js dievaluasi di halaman yang sudah memuat set-panjang.js + tokoh-kentongan-alt.js dan harus menghasilkan <svg>."""
    from playwright.sync_api import sync_playwright
    keluar.mkdir(parents=True, exist_ok=True)
    js = (R / "studio-aset/tokoh-kentongan-alt.js").read_text() + "\n" + (R / "blender/aset/set-panjang.js").read_text()
    html = f"<html><head><style>{_font_css()}*{{margin:0}}html,body{{background:transparent}}#k svg{{display:block}}</style></head><body><div id=k></div><script>{js}</script></body></html>"
    exe = next(iter(sorted(Path("/opt/pw-browsers").glob("chromium-*/chrome-linux*/chrome"))), None)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=str(exe) if exe else None)
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        pg.set_content(html); pg.evaluate("document.fonts.ready")
        for nama, expr, w, h, filt in daftar:
            pg.set_viewport_size({"width": w, "height": h})
            pg.evaluate("""([e,w,h,f])=>{const k=document.getElementById('k');k.innerHTML=eval(e);const s=k.querySelector('svg');
                s.setAttribute('width',w);s.setAttribute('height',h);s.style.filter=f||''}""", [expr, w, h, filt or ""])
            pg.wait_for_timeout(30)
            pg.screenshot(path=str(keluar / nama), omit_background=True, clip={"x": 0, "y": 0, "width": w, "height": h})
        b.close()


def daftar_sprite(kode, ekspresi, lebar=1200):
    """Semua keadaan satu tokoh: ekspresi x (diam, mulut @1, mulut @2, kedip !). Kembali (daftar ekspor, {kunci: file})."""
    fn = GAMBAR_TOKOH[kode]; d, peta = [], {}
    for e in ekspresi:
        for suf in ("", "@1", "@2", "!", "@1!", "@2!"):
            k = e + suf; f = f"{kode}_{e}{suf.replace('@', '_m').replace('!', '_k')}.png"
            # 15 Des QC Dimas: garis lidah merah muda di mulut terbuka terbaca "melet" di close-up -> warna rongga mulut
            d.append((f, f"{fn}('{k}').replace(/#C8505A/g,'#3A1418')", lebar, int(lebar * 2.5), ""))
            peta[k] = f"gambar/{f}"
    return d, peta


def _bayang(im, r=10, a=200):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: min(255, v * a // 255)))
    sh = Image.merge("RGBA", (*[Image.new("L", im.size, 0)] * 3, sh.split()[3])).filter(ImageFilter.GaussianBlur(r))
    return sh


def tulis(teks_baris, keluar, ukuran=(1920, 200), huruf=56, y=None, warna=(255, 255, 255), aksen=(255, 181, 71),
          garis=9, rata="tengah", x=None, font=FONT_P, jarak_baris=1.1, chip=None, kotak=None):
    """Teks bergaris tepi + bayangan lembut. teks_baris: list baris; '*kata*' = warna aksen. chip = (nama, warna_rgb) di atas teks."""
    W, H = ukuran; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(str(font), huruf)
    tinggi = int(huruf * jarak_baris) * len(teks_baris); yy = (H - tinggi) // 2 if y is None else y
    if kotak:   # latar gelap transparan di belakang teks (kontras kartu bab)
        lw = max(d.textlength(b.replace("*", ""), font=f) for b in teks_baris)
        x0 = (W - lw) / 2 if rata == "tengah" else (x or 0)
        d.rounded_rectangle((x0 - 28, yy - 16, x0 + lw + 28, yy + tinggi + 10), 14, fill=kotak)
    if chip:
        fc = ImageFont.truetype(str(FONT_P), int(huruf * .66)); nm, wc = chip; tw = d.textlength(nm, font=fc)
        cx = W / 2 if rata == "tengah" else (x or 0) + tw / 2 + 26
        d.rounded_rectangle((cx - tw / 2 - 26, yy - huruf * 1.12, cx + tw / 2 + 26, yy - huruf * .2), 12, fill=wc + (255,), outline=(5, 9, 11, 255), width=5)
        d.text((cx - tw / 2, yy - huruf * 1.1), nm, font=fc, fill=(10, 20, 24))
    for b in teks_baris:
        bag = [(p.strip("*"), p.startswith("*")) for p in re.split(r"(\*[^*]+\*)", b) if p]
        lw = sum(d.textlength(t, font=f) for t, _ in bag)
        xx = (W - lw) / 2 if rata == "tengah" else (x or 0)
        for t, ak in bag:
            d.text((xx, yy), t, font=f, fill=(aksen if ak else warna) + (255,), stroke_width=garis, stroke_fill=(4, 7, 11, 255))
            xx += d.textlength(t, font=f)
        yy += int(huruf * jarak_baris)
    out = Image.alpha_composite(_bayang(im, 12, 170), im); Path(keluar).parent.mkdir(parents=True, exist_ok=True); out.save(keluar)
    return out


def subtitle_png(teks, keluar, nama=None, kode=None):
    chip = (nama.upper(), WARNA_TOKOH.get(kode, (201, 162, 74))) if nama else None
    return tulis([teks], keluar, (1920, 230), 56, y=120, chip=chip)


def jadwal_tokoh(ekspresi, bicara, t_awal, t_akhir, mulut=None, seed=3):
    """ekspresi: [(detik, eks)]; bicara: [(t0, t1)] saat tokoh ini bicara; mulut(t)->0/1/2 opsional (dari RMS suara).
    Tanpa suara (prototipe): bibir bergantian @1/@2/diam ~9x per detik dengan pola suku kata.
    Kedip ('!') tiap 2,6-4,8 dtk saat tidak bicara. Kembali [[detik, kunci]] berurutan."""
    rnd = random.Random(seed); ev = []
    def eks_pada(t):
        e = ekspresi[0][1]
        for tt, ee in ekspresi:
            if tt <= t: e = ee
        return e
    # 15 Des QC: kedip 2,6-4,8 dtk SELALU (juga saat bicara: keadaan "@1!"), tidak pernah di 1 dtk pertama bidikan
    t = t_awal; langkah = 1 / 9; kedip_berikut = t_awal + rnd.uniform(1.0, 2.4); sisa_kedip = 0
    while t < t_akhir:
        e = eks_pada(t); ngomong = any(a <= t < b for a, b in bicara)
        lv = (mulut(t) if mulut else rnd.choice((1, 2, 2, 1, 0))) if ngomong else 0
        kd = False
        if sisa_kedip > 0: kd = True; sisa_kedip -= 1
        elif t >= kedip_berikut: kd = True; sisa_kedip = 1; kedip_berikut = t + rnd.uniform(2.6, 4.6)
        k = e + ("" if lv == 0 else f"@{lv}") + ("!" if kd else "")
        if not ev or ev[-1][1] != k: ev.append([round(t, 3), k])
        t += langkah
    return ev
