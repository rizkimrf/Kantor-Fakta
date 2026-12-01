"""Tangkap sampul cetakan Shorts: visual/video.html#sampul → thumbnail.png (1080x1920, PNG).
Pemakaian: python studio-aset/cetakan-shorts/sampul.py antrean/<folder> [--keluar file.png]
Memakai persiapan HTML yang sama dengan scripts/render_html.py (path studio-aset, font Poppins, WAKTU_KATA)."""
import argparse, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from render_html import siapkan_html, FONTS  # noqa: E402

JS = r"""
const { chromium } = require("playwright");
const [url, out, fonts] = [process.argv[1], process.argv[2], JSON.parse(process.argv[3])];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const galat = []; p.on("pageerror", (e) => galat.push(e.message));
  await p.goto(url + "#sampul", { waitUntil: "load" });
  await p.evaluate(async (f) => { await Promise.all(f.map((x) => document.fonts.load(x).catch(() => null))); await document.fonts.ready; }, fonts);
  await p.evaluate(() => window.render(0));
  await p.screenshot({ path: out });
  await b.close();
  if (galat.length) { console.error("galat halaman: " + galat.join(" ; ")); process.exit(1); }
})();
"""

ap = argparse.ArgumentParser()
ap.add_argument("folder")
ap.add_argument("--keluar", default=None)
a = ap.parse_args()
folder = Path(a.folder).resolve()
out = Path(a.keluar).resolve() if a.keluar else folder / "thumbnail.png"
tmp = siapkan_html(folder / "visual/video.html")
try:
    r = subprocess.run(["node", "-e", JS, tmp.as_uri(), str(out), json.dumps(FONTS)], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("Sampul gagal: " + (r.stderr or r.stdout)[-800:])
    print(f"Sampul: {out}")
finally:
    tmp.unlink(missing_ok=True)
