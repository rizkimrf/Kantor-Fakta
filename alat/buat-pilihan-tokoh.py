"""Lembar pilihan 3 set tokoh Radio Kentongan -> aset/brand-rk/pilihan-set-tokoh.png (untuk dipilih Bos)."""
import importlib.util
from pathlib import Path
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("kit", R / "alat" / "buat-kit-kentongan.py")
kit = importlib.util.module_from_spec(spec); spec.loader.exec_module(kit)
ALT = (R / "studio-aset" / "tokoh-kentongan-alt.js").read_text(encoding="utf-8")

SET = [
    ("A", "Studio Klasik", "Penyiar muda, produser skeptis, kakek Banjar penjual wedang, cucu dengan kaset.", "Hangat, sedikit lucu",
     [("TOKOH_RK.juna", "Bang Juna", "Penyiar"), ("TOKOH_RK.sekar", "Sekar", "Produser"), ("TOKOH_RK.kai", "Kai Amat", "Penjaga malam"), ("TOKOH_RK.bintang", "Bintang", "Cucu")]),
    ("B", "Kampung Hangat", "Penyiar perempuan berhijab, produser kutu laptop, nenek berkebaya pembawa lentera, gadis kecil dengan radio saku.", "Paling dekat dengan keluarga Indonesia",
     [("TOKOH_ALT.B.penyiar", "Kak Ratih", "Penyiar"), ("TOKOH_ALT.B.produser", "Dodi", "Produser"), ("TOKOH_ALT.B.penjaga", "Nek Ijah", "Penjual wedang"), ("TOKOH_ALT.B.anak", "Upik", "Cucu")]),
    ("C", "Misteri Klasik", "Penyiar senior berkumis, produser pemburu fakta, mbah ronda berblangkon pembawa kentongan, bocah bertopi merah.", "Paling serius dan seram",
     [("TOKOH_ALT.C.penyiar", "Pak Seno", "Penyiar"), ("TOKOH_ALT.C.produser", "Mira", "Produser"), ("TOKOH_ALT.C.penjaga", "Mbah Karto", "Penjaga ronda"), ("TOKOH_ALT.C.anak", "Ucok", "Cucu")]),
]

W, BARIS = 2400, 700
H = 150 + BARIS * 3 + 60
isi = f"""<div class=malam></div>
<div style='position:absolute;left:60px;top:44px'><span class=onair style='font-size:26px;padding:5px 16px'>101,3 FM</span>
<span class=judul style='font-size:60px;margin-left:22px;vertical-align:middle'>Pilih set tokoh Radio Kentongan</span></div>
<div class=sub style='position:absolute;right:60px;top:66px;font-size:24px;color:#9FB4BA'>Penelepon 01.13 sama di semua set</div>"""
for i, (kode, nama, konsep, nuansa, tok) in enumerate(SET):
    y = 150 + i * BARIS
    isi += f"""<div style='position:absolute;left:40px;top:{y}px;width:{W-80}px;height:{BARIS-30}px;border:3px solid rgba(232,145,58,.45);border-radius:28px;background:rgba(10,20,24,.35)'></div>
    <div style='position:absolute;left:80px;top:{y+40}px;width:520px'>
      <div class=frek style='font-size:120px;line-height:1'>{kode}</div>
      <div class=judul style='font-size:56px;margin-top:6px'>{nama}</div>
      <div style='font-family:P,sans-serif;color:#EDE6D6;font-size:26px;line-height:1.4;margin-top:14px;opacity:.9'>{konsep}</div>
      <div class=sub style='font-size:26px;margin-top:16px'>Nuansa: {nuansa}</div></div>"""
    for j, (fn, n, peran) in enumerate(tok):
        x = 660 + j * 430
        isi += f"""<div class=tok data-f="{fn}" style='left:{x+95}px;top:{y+20}px;width:220px;height:550px'></div>
        <div style='position:absolute;left:{x}px;top:{y+585}px;width:410px;text-align:center'>
          <div class=judul style='font-size:38px'>{n}</div><div class=sub style='font-size:22px'>{peran}</div></div>"""
SKRIP = f"""<script>{kit.JS}{ALT}
document.querySelectorAll('[data-f]').forEach(d=>{{d.innerHTML=eval(d.dataset.f)();const s=d.querySelector('svg');s.setAttribute('width','100%');s.setAttribute('height','100%')}});</script>"""
html = f"<!doctype html><meta charset=utf-8><style>{kit.BASE_CSS}</style><body style='width:{W}px;height:{H}px;position:relative'>{isi}{SKRIP}"
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
    pg.set_content(html, wait_until="load"); pg.wait_for_timeout(400)
    pg.screenshot(path=str(kit.OUT / "pilihan-set-tokoh.png")); b.close()
print("✓ pilihan-set-tokoh.png")
