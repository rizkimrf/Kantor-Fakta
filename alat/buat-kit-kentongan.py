"""Kit identitas RADIO KENTONGAN 101,3 FM (Bos setuju 5 Des 2026).
Hasil di aset/brand-rk/: logo-ikon-1000.png, header-youtube-2560x1440.png, banner-tiktok-3000x1200.png,
lembar-karakter-2400x1350.png, tokoh/<nama>.png (latar transparan).
Pemakaian: python alat/buat-kit-kentongan.py   (butuh playwright + chromium)
"""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parents[1]
OUT = R / "aset" / "brand-rk"
(OUT / "tokoh").mkdir(parents=True, exist_ok=True)
JS = (R / "studio-aset" / "tokoh-kentongan.js").read_text(encoding="utf-8") + (R / "studio-aset" / "tokoh-kentongan-alt.js").read_text(encoding="utf-8")
# SET TERPILIH (Bos 5 Des 2026): B "Kampung Hangat"
PILIH = {"penyiar": "TOKOH_ALT.B.penyiar", "produser": "TOKOH_ALT.B.produser", "penjaga": "TOKOH_ALT.B.penjaga", "anak": "TOKOH_ALT.B.anak", "penelepon": "TOKOH_RK.penelepon"}
F = lambda n: "data:font/ttf;base64," + base64.b64encode(Path(n).read_bytes()).decode()
GF = "/usr/share/fonts/truetype/google-fonts/"
FONTS = f"""@font-face{{font-family:P;src:url({F(GF+'Poppins-Bold.ttf')})}}
@font-face{{font-family:L;src:url({F(GF+'Lora-Bold.ttf') if Path(GF+'Lora-Bold.ttf').exists() else F(next(Path(GF).glob('Lora*')).as_posix())})}}
@font-face{{font-family:M;src:url({F('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf')})}}"""

BASE_CSS = FONTS + """
*{margin:0;padding:0;box-sizing:border-box} body{overflow:hidden;background:#0F2A33}
.malam{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 115%,#1F4B5E 0%,#16384A 40%,#0F2A33 72%,#0A1C23 100%)}
.bintang i{position:absolute;width:3px;height:3px;border-radius:50%;background:#EDE6D6}
.statis b{position:absolute;height:3px;background:#DDE6E8}
.judul{font-family:L,serif;color:#EDE6D6;letter-spacing:.04em;text-shadow:0 0 30px rgba(232,145,58,.35),0 6px 0 #0A1418}
.frek{font-family:M,monospace;color:#D7263D}
.sub{font-family:P,sans-serif;color:#E8913A}
.chip{font-family:P,sans-serif;display:inline-block;color:#EDE6D6;border:3px solid #E8913A;border-radius:40px;background:rgba(10,20,24,.55)}
.onair{display:inline-flex;align-items:center;gap:.4em;font-family:P,sans-serif;color:#fff;background:#D7263D;border-radius:10px;
  box-shadow:0 0 40px rgba(215,38,61,.8),0 0 0 4px #0A1418}
.onair:before{content:"";width:.55em;height:.55em;border-radius:50%;background:#fff;box-shadow:0 0 10px #fff}
.tok{position:absolute;filter:drop-shadow(0 18px 18px rgba(0,0,0,.45))}
"""

KENTONGAN = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 300 520'>
<path d='M150 10 L150 70' stroke='#0A1418' stroke-width='10'/><path d='M120 18 Q150 -6 180 18' fill='none' stroke='#C9A24A' stroke-width='9' stroke-linecap='round'/>
<rect x='80' y='60' width='140' height='440' rx='60' fill='#C9A24A' stroke='#0A1418' stroke-width='12'/>
<path d='M100 120 Q150 104 200 120 M100 470 Q150 486 200 470' fill='none' stroke='#8A6A2E' stroke-width='8'/>
<rect x='136' y='150' width='28' height='260' rx='14' fill='#0A1418'/>
<path d='M104 160 v240 M196 160 v240' stroke='#E2C06A' stroke-width='8' stroke-linecap='round' opacity='.6'/>
</svg>"""
KENT_URI = "data:image/svg+xml;base64," + base64.b64encode(KENTONGAN.encode()).decode()


def langit(w, h, n=160, seed=7, kosong=None):
    import random
    random.seed(seed)
    s = ""
    for _ in range(n):
        x, y = random.randint(0, w), random.randint(0, int(h * .7))
        if kosong and kosong[0] < x < kosong[2] and kosong[1] < y < kosong[3]:
            continue
        s += f"<i style='left:{x}px;top:{y}px;opacity:{random.uniform(.15,.8):.2f};transform:scale({random.uniform(.6,1.6):.1f})'></i>"
    st = ""
    for _ in range(26):
        st += f"<b style='left:{random.randint(0,w)}px;top:{random.randint(0,h)}px;width:{random.randint(80,420)}px;opacity:{random.uniform(.03,.09):.2f}'></b>"
    return f"<div class=malam></div><div class=bintang>{s}</div><div class=statis>{st}</div>"


def kota(w, h, skala=1.0):
    """Siluet gedung tua bekas kantor pos + menara radio + tiang lampu, menempel di bawah."""
    s = skala
    return f"""<svg style='position:absolute;left:0;bottom:0' width='{w}' height='{int(520*s)}' viewBox='0 0 {w} {int(520*s)}'>
    <defs><radialGradient id='lmp' cx='50%' cy='50%' r='50%'><stop offset='0' stop-color='#E8913A' stop-opacity='.55'/><stop offset='1' stop-color='#E8913A' stop-opacity='0'/></radialGradient></defs>
    <g fill='#0A1418'>
      <rect x='0' y='{int(380*s)}' width='{w}' height='{int(140*s)}'/>
      <path d='M{int(w*.05)} {int(380*s)} v-{int(120*s)} h{int(160*s)} v{int(120*s)} Z M{int(w*.12)} {int(380*s)} v-{int(190*s)} h{int(90*s)} v{int(190*s)} Z'/>
      <path d='M{int(w*.78)} {int(380*s)} v-{int(150*s)} l{int(60*s)} -{int(50*s)} l{int(60*s)} {int(50*s)} h{int(140*s)} v{int(150*s)} Z'/>
      <path d='M{int(w*.9)} {int(380*s)} v-{int(110*s)} h{int(200*s)} v{int(110*s)} Z'/>
      <!-- menara radio -->
      <path d='M{int(w*.86)} {int(240*s)} L{int(w*.86)+int(20*s)} {int(30*s)} L{int(w*.86)+int(40*s)} {int(240*s)} Z' fill='none' stroke='#0A1418' stroke-width='{max(3,int(6*s))}'/>
    </g>
    <circle cx='{int(w*.86)+int(20*s)}' cy='{int(26*s)}' r='{int(9*s)}' fill='#D7263D'/>
    <circle cx='{int(w*.86)+int(20*s)}' cy='{int(26*s)}' r='{int(30*s)}' fill='#D7263D' opacity='.25'/>
    <g fill='#E8913A' opacity='.75'>
      <rect x='{int(w*.05)+int(30*s)}' y='{int(300*s)}' width='{int(26*s)}' height='{int(34*s)}'/><rect x='{int(w*.12)+int(34*s)}' y='{int(230*s)}' width='{int(22*s)}' height='{int(30*s)}'/>
      <rect x='{int(w*.78)+int(90*s)}' y='{int(290*s)}' width='{int(26*s)}' height='{int(34*s)}'/>
    </g>
    <!-- tiang lampu -->
    <circle cx='{int(w*.17)}' cy='{int(150*s)}' r='{int(150*s)}' fill='url(#lmp)'/>
    <path d='M{int(w*.17)-int(4*s)} {int(380*s)} V{int(150*s)} h{int(40*s)}' fill='none' stroke='#0A1418' stroke-width='{max(4,int(10*s))}'/>
    <rect x='{int(w*.17)+int(26*s)}' y='{int(142*s)}' width='{int(34*s)}' height='{int(18*s)}' rx='{int(6*s)}' fill='#FFD58A'/>
    </svg>"""


def tok(nama, x, y, h, ekspresi=None):
    arg = f"{{ekspresi:'{ekspresi}'}}" if ekspresi else ""
    return f"<div class=tok style='left:{x}px;top:{y}px;width:{h*0.4}px;height:{h}px' data-t=\"{nama}\" data-a=\"{arg}\"></div>"


SKRIP = f"""<script>{JS}
const PILIH={__import__('json').dumps(PILIH)};
document.querySelectorAll('[data-t]').forEach(d=>{{const a=d.dataset.a?eval('('+d.dataset.a+')'):{{}};d.innerHTML=eval(PILIH[d.dataset.t])(a.ekspresi);
const s=d.querySelector('svg');s.setAttribute('width','100%');s.setAttribute('height','100%')}});</script>"""


def halaman(w, h, isi, css=""):
    return f"<!doctype html><meta charset=utf-8><style>{BASE_CSS}{css}</style><body style='width:{w}px;height:{h}px;position:relative'>{isi}{SKRIP}"


def logo():
    w = h = 1000
    isi = f"""<div style='position:absolute;inset:0;background:radial-gradient(circle at 50% 46%,#2A5566 0%,#16384A 45%,#0A1C23 100%)'></div>
    <div style='position:absolute;left:500px;top:470px;width:760px;height:760px;margin:-380px;border-radius:50%;background:radial-gradient(circle,rgba(232,145,58,.35),transparent 62%)'></div>
    <svg style='position:absolute;left:0;top:0' width='1000' height='1000'>
      <g fill='none' stroke='#E8913A' stroke-linecap='round'>
        <path d='M300 300 Q240 450 300 600' stroke-width='22' opacity='.95'/><path d='M230 250 Q140 450 230 650' stroke-width='20' opacity='.6'/><path d='M165 205 Q45 450 165 695' stroke-width='18' opacity='.3'/>
        <path d='M700 300 Q760 450 700 600' stroke-width='22' opacity='.95'/><path d='M770 250 Q860 450 770 650' stroke-width='20' opacity='.6'/><path d='M835 205 Q955 450 835 695' stroke-width='18' opacity='.3'/>
      </g></svg>
    <img src='{KENT_URI}' style='position:absolute;left:385px;top:215px;width:215px'>
    <div style='position:absolute;left:0;right:0;top:92px;text-align:center'><span class=onair style='font-size:44px;padding:10px 26px'>ON AIR</span></div>
    <div class=frek style='position:absolute;left:0;right:0;top:760px;text-align:center;font-size:96px;text-shadow:0 0 24px rgba(215,38,61,.6),0 5px 0 #0A1418'>101,3</div>"""
    return w, h, halaman(w, h, isi)


def header_youtube():
    w, h = 2560, 1440
    # area aman 1546x423 di tengah: x 507-2053, y 508-931
    isi = langit(w, h, 220, kosong=(700, 480, 1860, 960)) + kota(w, h, 1.4) + f"""
    <div style='position:absolute;left:1280px;top:720px;width:1500px;height:700px;margin:-350px -750px;background:radial-gradient(ellipse,rgba(10,20,24,.75),transparent 70%)'></div>
    {tok('penyiar', 560, 512, 418)}{tok('produser', 700, 520, 410)}
    {tok('penjaga', 1690, 514, 416)}{tok('anak', 1830, 520, 410)}
    <div style='position:absolute;left:880px;top:540px;width:800px;text-align:center'>
      <span class=onair style='font-size:30px;padding:6px 18px'>ON AIR · 101,3 FM</span>
      <div class=judul style='font-size:112px;line-height:1.05;margin-top:18px'>RADIO<br>KENTONGAN</div>
      <div class=sub style='font-size:36px;margin-top:14px'>Siaran untuk kamu yang belum tidur.</div>
    </div>
    <div style='position:absolute;left:0;right:0;top:968px;text-align:center'>
      <span class=chip style='font-size:27px;padding:9px 24px;margin:0 6px'>Ceritamu Jadi Animasi</span>
      <span class=chip style='font-size:27px;padding:9px 24px;margin:0 6px'>Misteri Buat Kamu Tebak</span>
      <span class=chip style='font-size:27px;padding:9px 24px;margin:0 6px'>Kamu Pendengar Terakhir</span>
      <div class=sub style='font-size:30px;margin-top:22px;color:#EDE6D6;opacity:.85'>Ceritamu kami putar tiap malam · 18.30 WITA</div>
    </div>"""
    return w, h, halaman(w, h, isi)


def banner_tiktok():
    w, h = 3000, 1200
    # isi penting di pita tengah atas (y 120-640); bawah polos untuk nama & foto profil
    isi = langit(w, h, 240, seed=3, kosong=(900, 100, 2100, 660)) + f"""
    <div style='position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(transparent,#0A1418 70%)'></div>
    {tok('penyiar', 700, 150, 470)}{tok('produser', 870, 160, 460)}
    {tok('penjaga', 1960, 150, 470)}{tok('anak', 2130, 170, 450)}
    <div style='position:absolute;left:1080px;top:170px;width:840px;text-align:center'>
      <span class=onair style='font-size:30px;padding:6px 18px'>ON AIR · 101,3 FM</span>
      <div class=judul style='font-size:116px;line-height:1.05;margin-top:16px'>RADIO<br>KENTONGAN</div>
      <div class=sub style='font-size:38px;margin-top:14px'>Siaran untuk kamu yang belum tidur.</div>
    </div>"""
    return w, h, halaman(w, h, isi)


TOKOH = [
    ("penyiar", "Kak Ratih", "Penyiar · 30", "\"Masih ada yang belum tidur?\"", "Hijab marun, headphone merah"),
    ("produser", "Dodi", "Produser & operator · 27", "\"Cek dulu, baru percaya.\"", "Laptop, kacamata kotak, hoodie"),
    ("penjaga", "Nek Ijah", "Penjual wedang · ±75", "\"Pamali, Nak. Jangan dijawab.\"", "Kebaya, kain batik, lentera"),
    ("anak", "Upik", "Cucu Nek Ijah · 9", "\"Kak, radionya nyala sendiri!\"", "Radio saku kuning"),
    ("penelepon", "Penelepon 01.13", "Tidak pernah terlihat", "\"…\"", "Telepon putar merah"),
]


def lembar():
    w, h = 2400, 1350
    kol = ""
    for i, (k, n, peran, kal, benda) in enumerate(TOKOH):
        x = 60 + i * 460
        kol += f"""{tok(k, x + 40, 170, 860)}
        <div style='position:absolute;left:{x}px;top:1040px;width:440px;text-align:center'>
          <div class=judul style='font-size:46px'>{n}</div>
          <div class=sub style='font-size:24px;margin-top:4px'>{peran}</div>
          <div style='font-family:L,serif;font-style:italic;color:#EDE6D6;font-size:24px;margin-top:10px;opacity:.9'>{kal}</div>
          <div style='font-family:P,sans-serif;color:#9FB4BA;font-size:19px;margin-top:10px'>Benda khas: {benda}</div>
        </div>"""
    isi = f"""<div class=malam></div>
    <div style='position:absolute;left:60px;top:46px'><span class=onair style='font-size:26px;padding:5px 16px'>101,3 FM</span>
      <span class=judul style='font-size:64px;margin-left:22px;vertical-align:middle'>RADIO KENTONGAN — Lembar Tokoh</span></div>
    <div class=sub style='position:absolute;right:60px;top:70px;font-size:24px;color:#9FB4BA'>Set B Kampung Hangat · Musim 1 · 5 Des 2026</div>
    {kol}"""
    return w, h, halaman(w, h, isi)


def tokoh_png(k):
    w, h = 800, 2000
    isi = f"<div data-t='{k}' style='position:absolute;inset:0'></div>"
    return w, h, f"<!doctype html><meta charset=utf-8><style>*{{margin:0}}body{{background:transparent;width:{w}px;height:{h}px}}</style><body>{isi}{SKRIP}"


if __name__ == "__main__":
    kerja = [("logo-ikon-1000.png", logo(), False), ("header-youtube-2560x1440.png", header_youtube(), False),
             ("banner-tiktok-3000x1200.png", banner_tiktok(), False), ("lembar-karakter-2400x1350.png", lembar(), False)]
    kerja += [(f"tokoh/{k}.png", tokoh_png(k), True) for k, *_ in TOKOH]
    with sync_playwright() as p:
        b = p.chromium.launch()
        for nama, (w, h, html), transparan in kerja:
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.set_content(html, wait_until="load")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / nama), omit_background=transparan)
            pg.close()
            print("✓", nama)
        b.close()
