import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
FPS=30; DUR=15.0
out=Path("frames"); out.mkdir(exist_ok=True)
only=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file://"+str(Path("teaser.html").resolve())); pg.wait_for_timeout(500)
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
    ts = only or [i/FPS for i in range(int(DUR*FPS))]
    for i,t in enumerate(ts):
        pg.evaluate(f"render({t})")
        name = f"cek_{t:05.2f}.jpg" if only else f"f{i:04d}.jpg"
        pg.screenshot(path=str(out/name), type="jpeg", quality=90)
    print("errors:", errs); b.close()
