/* bab6.js — PLN PADAM → GENSET & BATERAI (naskah.json bab 6, mulai ±5:58). Pemilik: (isi nama editor). Hanya ubah file ini.
 * u = detik RELATIF awal bab. Waktu kata: W.cari("kata").m (detik video global) → relatif: W.cari("kata").m - babA(6).
 * Aset: studio-aset/aset-mal.js (MAL.* = M.*) · tokoh: KP.tebe(anim(T), x, y, tinggi) · KP.nadia(KP.nadiaAnimasi([...])(T), x, y, tinggi)
 * Kamera: KP.kamera(isi, KP.jalur(u, {cx,cy,z}, [[u0,u1,{cx,cy,z}]])) · efek komik: KP.efekKata(T, t0, "BRUK!", x, y) · masuk tokoh: tokoh(html, KP.masuk(u, a, b))
 * fase.u SOLUSI = SEMENTARA (40 dtk) → ganti dengan waktu kata "Jadi kamu…". STUB di bawah hanya pratinjau aset; ganti seluruh adegan. */
BABF[6] = {
  judul: "Pln padam", sorot: "",
  fase: [{ u: 0, label: "MASALAH" }, { u: 40, label: "SOLUSI", judul: "Genset & baterai" }],
  adegan: [
    { u: 0, f: (T, u) => svg(M.langitKota(1920, 1080, T, { senja: 0.5 }) + M.gelapPLN(1920, 1080, 0.8) + M.genset(500, 900, 1, T, { nyala: 1 }) + M.panelATS(1000, 900, 1, T, { pindah: 1 }) + M.lampuDarurat(1500, 200, 1, T, { nyala: 1 })) + kartuSementara("bab6 (stub)", u) },
  ],
  efek: [],
};
