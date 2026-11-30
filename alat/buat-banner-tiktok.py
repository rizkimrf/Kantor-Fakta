import base64, random
from pathlib import Path
from playwright.sync_api import sync_playwright
R = Path("/home/claude/repo-kantor/aset/brand")
uri = lambda p: "data:image/png;base64," + base64.b64encode(Path(p).read_bytes()).decode()
tebe = uri(R / "maskot/tebe-menjelaskan.png")
NADIA = Path("/home/claude/repo-kantor/studio-aset/tokoh-nadia.js").read_text(encoding="utf-8")
ikon = uri(R / "logo-ikon-1000.png")
random.seed(7)
# pola ikon samar (hindari area teks tengah)
simbol = ["?", "!", "?", "!", "⚙", "?", "💡", "?", "!", "🔍"]
pola = ""
for i in range(46):
    x, y = random.randint(0, 1480), random.randint(0, 590)
    if 200 < x < 1180 and 30 < y < 340: continue
    s = random.choice(["?", "!", "?", "!"])
    pola += f"<span style='left:{x}px;top:{y}px;font-size:{random.randint(26,58)}px;transform:rotate({random.randint(-25,25)}deg)'>{s}</span>"
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1500px;height:600px;overflow:hidden;font-family:Poppins,sans-serif;font-weight:700}
.b{position:absolute;inset:0;background:linear-gradient(180deg,#1F8A8A 0%,#249896 40%,#5BBDB5 66%,#CFEDE7 88%,#EEF8F5 100%);overflow:hidden}
.ray{position:absolute;left:750px;top:190px;width:2400px;height:2400px;margin:-1200px;border-radius:50%;
 background:repeating-conic-gradient(rgba(255,255,255,.10) 0 6deg,transparent 6deg 14deg);
 -webkit-mask:radial-gradient(circle,#000 0 18%,transparent 48%)}
.glow{position:absolute;left:450px;top:-60px;width:620px;height:460px;border-radius:50%;background:radial-gradient(rgba(255,201,60,.32),transparent 65%)}
.pola span{position:absolute;color:#FFF4DC;opacity:.16;font-weight:700}
.tebe{position:absolute;left:360px;top:90px;height:250px;filter:drop-shadow(0 10px 14px rgba(0,0,0,.22))}
.teks{position:absolute;left:575px;top:52px;width:620px}
.l1{color:#fff;font-size:40px;line-height:1.1;text-shadow:0 3px 0 rgba(0,0,0,.18)}
.l2{color:#FFC93C;font-size:62px;line-height:1.05;letter-spacing:.5px;
 -webkit-text-stroke:3px #1E1E1E;paint-order:stroke fill;text-shadow:0 6px 0 #1E1E1E}
.l3{color:#fff;font-size:46px;line-height:1.15;text-shadow:0 3px 0 rgba(0,0,0,.18)}
.chip{display:inline-block;margin-top:16px;background:#FFF4DC;color:#1F8A8A;font-size:23px;padding:6px 18px 4px;white-space:nowrap;border-radius:40px;box-shadow:0 4px 0 rgba(0,0,0,.15)}
.chip b{color:#E0533D}
"""
BANNER = f"""<div class=b><div class=glow></div><div class=ray></div><div class=pola>{pola}</div>
<div id=nadia style="position:absolute;left:190px;top:96px;width:190px;height:247px;filter:drop-shadow(0 10px 14px rgba(0,0,0,.22))"></div><img class=tebe src="{tebe}">
<div class=teks><div class=l1>Yang kamu pakai tiap hari,</div><div class=l2>TERNYATA BEGITU</div>
<div class=l3>cara kerjanya!</div><div class=chip><b>▶</b> Video baru tiap hari bareng Tebe & Nadia</div></div></div><script>{NADIA}document.getElementById('nadia').innerHTML=nadiaSVG({{ekspresi:'katanya'}}).replace('<svg','<svg width=\"190\" height=\"247\"');</script>"""
# pratinjau: tiru tampilan profil TikTok (skala dari tangkapan layar Bos 1080 px → 1500 px)
UI = f"""<div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 52%,rgba(255,255,255,.85) 75%,#fff 92%)"></div>
<div style="position:absolute;left:62px;top:40px;font:600 44px Inter,sans-serif;color:#222">00.45</div>
<div style="position:absolute;left:49px;top:174px;width:115px;height:115px;border-radius:50%;background:rgba(40,40,40,.55)"></div>
<div style="position:absolute;left:1183px;top:174px;width:115px;height:115px;border-radius:50%;background:rgba(40,40,40,.55)"></div>
<div style="position:absolute;left:1336px;top:174px;width:115px;height:115px;border-radius:50%;background:rgba(40,40,40,.55)"></div>
<div style="position:absolute;left:58px;top:362px;font:700 86px Inter,sans-serif;color:#111;letter-spacing:-1px">Ternyata Begitu, Bray!</div>
<div style="position:absolute;left:60px;top:476px;font:500 40px Inter,sans-serif;color:#666">@ternyatabegitu_official</div>
<img src="{ikon}" style="position:absolute;left:1092px;top:356px;width:352px;height:352px;border-radius:50%;border:8px solid #fff">"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for nama, isi, skala in (("banner-tiktok-ternyata-begitu", BANNER, 2), ("pratinjau-di-profil", BANNER + UI, 1)):
        pg = b.new_page(viewport={"width": 1500, "height": 600 if skala == 2 else 760}, device_scale_factor=skala)
        pg.set_content(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><div style='position:relative;width:1500px;height:{600 if skala==2 else 760}px;background:#fff'>{isi}</div>")
        pg.wait_for_timeout(400)
        pg.screenshot(path=f"{nama}.png", clip={"x":0,"y":0,"width":1500,"height":600 if skala==2 else 760})
    b.close()
print("ok")
