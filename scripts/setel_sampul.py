"""Ken 14 Des 2026 — setel cahaya sampul sampai gerbang C3 (terang), C4 (kontras), C6 (putih) lulus. Jalankan SEBELUM render video,
karena bidikan pembuka memakai cahaya sampul (kontras sampul ikut ke video). Pakai: python3 scripts/setel_sampul.py antrean/<f>"""
import json, re, subprocess, sys
from pathlib import Path

F = Path(sys.argv[1]); R = Path(__file__).resolve().parents[1]
for putaran in range(7):
    out = subprocess.run([sys.executable, str(R / "scripts/sampul.py"), str(F)], capture_output=True, text=True).stdout
    baris = next((x for x in out.splitlines() if "C3" in x and "C4" in x), out.strip().splitlines()[-1] if out.strip() else "")
    gagal = set(re.findall(r"X (C\d)", baris))
    print(f"putaran {putaran}: {baris.split(': ', 1)[-1]}")
    if not gagal & {"C3", "C4", "C6"}:
        break
    L = json.loads((F / "linimasa.json").read_text()); S = L["sampul"]
    if "C3" in gagal: S["terang"] = round(min(2.1, S.get("terang", 1.3) + .08), 2)
    if "C4" in gagal: S["kontras"] = round(min(1.5, S.get("kontras", 1.12) + .06), 2)
    if "C6" in gagal or "C3" in gagal:
        if S.get("sorot"): S["sorot"][3] = round(min(.8, S["sorot"][3] + .05), 2)
        elif "C6" in gagal: S["terang"] = round(min(2.1, S.get("terang", 1.3) + .05), 2)
    (F / "linimasa.json").write_text(json.dumps(L, ensure_ascii=False, indent=1))
