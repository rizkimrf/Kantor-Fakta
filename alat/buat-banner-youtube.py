import base64, random
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
R = Path("/home/claude/repo-kantor")
uri = lambda p: "data:image/png;base64," + base64.b64encode(Path(p).read_bytes()).decode()
tebe = uri(R / "aset/brand/maskot/tebe-menjelaskan.png")
nadia_js = (R / "studio-aset/tokoh-nadia.js").read_text(encoding="utf-8")
random.seed(11)
pola = ""
for i in range(140):
    x, y = random.randint(0, 2540), random.randint(0, 1420)
    if 700 < x < 1860 and 470 < y < 960: continue
    pola += f"<span style='left:{x}px;top:{y}px;font-size:{random.randint(40,96)}px;transform:rotate({random.randint(-25,25)}deg)'>{random.choice('??!')}</span>"
HTML = f"""<!doctype html><meta charset=utf-8><style>
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:2560px;height:1440px;overflow:hidden;font-family:Poppins,sans-serif;font-weight:700}}
.b{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,#2BA3A0 0%,#1F8A8A 45%,#155F63 100%);overflow:hidden}}
.ray{{position:absolute;left:1280px;top:720px;width:4000px;height:4000px;margin:-2000px;border-radius:50%;
background:repeating-conic-gradient(rgba(255,255,255,.09) 0 5deg,transparent 5deg 12deg);-webkit-mask:radial-gradient(circle,#000 0 14%,transparent 42%)}}
.glow{{position:absolute;left:830px;top:430px;width:900px;height:560px;border-radius:50%;background:radial-gradient(rgba(255,201,60,.30),transparent 66%)}}
.pola span{{position:absolute;color:#FFF4DC;opacity:.13}}
.tok{{position:absolute;filter:drop-shadow(0 12px 16px rgba(0,0,0,.28))}}
.bub{{position:absolute;background:#FFF4DC;color:#1E1E1E;font-size:34px;padding:10px 26px 8px;border-radius:34px;box-shadow:0 6px 0 rgba(0,0,0,.18);white-space:nowrap}}
.bub:after{{content:"";position:absolute;bottom:-18px;width:0;height:0;border:16px solid transparent;border-top:20px solid #FFF4DC}}
.kiri:after{{left:40px}} .kanan:after{{right:40px}}
.teks{{position:absolute;left:800px;top:545px;width:960px;text-align:center}}
.l1{{color:#fff;font-size:52px;line-height:1.1;text-shadow:0 4px 0 rgba(0,0,0,.2)}}
.l2{{color:#FFC93C;font-size:96px;line-height:1.08;-webkit-text-stroke:4px #1E1E1E;paint-order:stroke fill;text-shadow:0 8px 0 #1E1E1E}}
.l3{{color:#fff;font-size:60px;line-height:1.15;text-shadow:0 4px 0 rgba(0,0,0,.2)}}
.chips{{margin-top:22px;display:flex;gap:14px;justify-content:center}}
.chip{{background:rgba(255,244,220,.96);color:#1F8A8A;font-size:25px;padding:8px 18px 6px;white-space:nowrap;border-radius:40px;box-shadow:0 4px 0 rgba(0,0,0,.18)}}
.chip b{{color:#E0533D}}
</style><div class=b><div class=glow></div><div class=ray></div><div class=pola>{pola}</div>
<div id=nadia class=tok style="left:545px;top:600px;width:250px;height:325px"></div>
<div class="bub kiri" style="left:560px;top:528px">Katanya…</div>
<img class=tok src="{tebe}" style="left:1790px;top:608px;height:318px">
<div class="bub kanan" style="left:1700px;top:528px">Ternyata begitu!</div>
<div class=teks><div class=l1>Yang kamu pakai tiap hari,</div><div class=l2>TERNYATA BEGITU</div><div class=l3>cara kerjanya!</div>
<div class=chips><div class=chip><b>✓</b> Fakta bersumber</div><div class=chip><b>✓</b> Santai, nggak menggurui</div><div class=chip><b>✓</b> Video baru tiap hari</div></div></div>
</div><script>{nadia_js}
document.getElementById('nadia').innerHTML=nadiaSVG({{ekspresi:'katanya'}}).replace('<svg','<svg width="250" height="325"');</script>"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 2560, "height": 1440})
    pg.set_content(HTML); pg.wait_for_timeout(500)
    pg.screenshot(path="banner-youtube-2560x1440.png"); b.close()
im = Image.open("banner-youtube-2560x1440.png").convert("RGB")
# pratinjau: potongan HP (area aman) & desktop
hp = im.crop((507, 508, 2053, 931)); dt = im.crop((0, 508, 2560, 931))
W = 1600; pv = Image.new("RGB", (W, 40 + int(423 * W / 2560) + 30 + int(423 * 1000 / 1546) + 40), (20, 20, 20))
dtr = dt.resize((W, int(423 * W / 2560))); pv.paste(dtr, (0, 40))
hpr = hp.resize((1000, int(423 * 1000 / 1546))); pv.paste(hpr, ((W - 1000) // 2, 40 + dtr.height + 30))
pv.save("pratinjau-banner-youtube.png")
im.save("banner-youtube-2560x1440.jpg", quality=92)
print("ok")
