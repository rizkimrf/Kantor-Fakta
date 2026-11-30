/* bab2.js — LANTAI ATAS SEPI → ESKALATOR (naskah.json bab 2, mulai ±1:26). Pemilik: (isi nama editor). Hanya ubah file ini.
 * u = detik RELATIF awal bab. Waktu kata: W.cari("kata").m (detik video global) → relatif: W.cari("kata").m - babA(2).
 * Aset: studio-aset/aset-mal.js (MAL.* = M.*) · tokoh: KP.tebe(anim(T), x, y, tinggi) · KP.nadia(KP.nadiaAnimasi([...])(T), x, y, tinggi)
 * Kamera: KP.kamera(isi, KP.jalur(u, {cx,cy,z}, [[u0,u1,{cx,cy,z}]])) · efek komik: KP.efekKata(T, t0, "BRUK!", x, y) · masuk tokoh: tokoh(html, KP.masuk(u, a, b))
 * fase.u SOLUSI = SEMENTARA (40 dtk) → ganti dengan waktu kata "Jadi kamu…". STUB di bawah hanya pratinjau aset; ganti seluruh adegan. */
BABF[2] = {
  judul: "Lantai atas sepi", sorot: "",
  fase: [{ u: 0, label: "MASALAH" }, { u: 40, label: "SOLUSI", judul: "Eskalator" }],
  adegan: [
    { u: 0, f: (T, u) => svg(M.langitKota(1920, 1080, T, { senja: 0.5 }) + M.gedungMal(960, 960, 0.9, T, { lantai: 5, maks: 5, sepiAtas: 1 }) + M.eskalator(560, 820, 0.9, T, { penampang: 1, orang: 1 })) + kartuSementara("bab2 (stub)", u) },
  ],
  efek: [],
};
