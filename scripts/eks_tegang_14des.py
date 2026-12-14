"""Ken 14 Des — wajah tidak boleh tersenyum di dalam kasus (kentongan-inti §Visual; QC Dimas berulang).
Untuk tiap baris tegang (tag suara nervous/scared/sad/trembling/gasps/shouting/flat atau tegang >= 0,3): eks 'tenang' -> 'takut'
di baris & semua potongnya, dan potong tanpa eks mewarisi eks baris. Pakai: python3 scripts/eks_tegang_14des.py antrean/<f> [--cek]"""
import json, re, sys
from pathlib import Path
F = Path(sys.argv[1]); CEK = "--cek" in sys.argv
TEGANG = re.compile(r"\[(nervous|scared|sad|trembling|gasps|shouting|flat|whisper)", re.I)
L = json.loads((F / "linimasa.json").read_text()); naskah = (F / "naskah_suara.txt").read_text().splitlines()
ubah = 0
for b, ln in zip(L["baris"], naskah):
    if not (TEGANG.search(ln) or b.get("tegang", 0) >= .3): continue
    E = b.get("eks") or {}
    for k, v in list(E.items()):
        if v == "tenang": E[k] = "takut"; ubah += 1
    if E: b["eks"] = E
    for P in b.get("potong", []):
        if "eks" not in P and E: P["eks"] = dict(E); ubah += 1
        for k, v in list((P.get("eks") or {}).items()):
            if v == "tenang": P["eks"][k] = "takut"; ubah += 1
print(F.name[11:], "ubah", ubah)
if not CEK and ubah: (F / "linimasa.json").write_text(json.dumps(L, ensure_ascii=False, indent=1))
