/* bab1.js — LAPAK KEHUJANAN → TOKO SATU GEDUNG (naskah.json bab 1, mulai ±0:00). Pemilik: (isi nama editor). Hanya ubah file ini.
 * u = detik RELATIF awal bab. Waktu kata: W.cari("kata").m (detik video global) → relatif: W.cari("kata").m - babA(1).
 * Aset: studio-aset/aset-mal.js (MAL.* = M.*) · tokoh: KP.tebe(anim(T), x, y, tinggi) · KP.nadia(KP.nadiaAnimasi([...])(T), x, y, tinggi)
 * Kamera: KP.kamera(isi, KP.jalur(u, {cx,cy,z}, [[u0,u1,{cx,cy,z}]])) · efek komik: KP.efekKata(T, t0, "BRUK!", x, y) · masuk tokoh: tokoh(html, KP.masuk(u, a, b))
 * fase.u SOLUSI = SEMENTARA (40 dtk) → ganti dengan waktu kata "Jadi kamu…". STUB di bawah hanya pratinjau aset; ganti seluruh adegan. */
BABF[1] = {
  judul: "Lapak kehujanan", sorot: "",
  fase: [{ u: 0, label: "MASALAH" }, { u: 40, label: "SOLUSI", judul: "Toko satu gedung" }],
  adegan: [
    { u: 0, f: (T, u) => svg(M.langitKota(1920, 1080, T, { senja: 0.5 }) + M.lapakHujan(960, 880, 1, T, { basah: 0.6, angin: 1, bocor: 1 }) + M.hujan(1920, 1080, T)) + kartuSementara("bab1 (stub)", u) },
  ],
  efek: [],
};
