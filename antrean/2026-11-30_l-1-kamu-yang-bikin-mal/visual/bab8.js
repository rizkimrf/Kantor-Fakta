/* bab8.js — KOTA KECIL (naskah.json bab 8, mulai ±7:48). Pemilik: (isi nama editor). Hanya ubah file ini.
 * u = detik RELATIF awal bab. Waktu kata: W.cari("kata").m (detik video global) → relatif: W.cari("kata").m - babA(8).
 * Aset: studio-aset/aset-mal.js (MAL.* = M.*) · tokoh: KP.tebe(anim(T), x, y, tinggi) · KP.nadia(KP.nadiaAnimasi([...])(T), x, y, tinggi)
 * Kamera: KP.kamera(isi, KP.jalur(u, {cx,cy,z}, [[u0,u1,{cx,cy,z}]])) · efek komik: KP.efekKata(T, t0, "BRUK!", x, y) · masuk tokoh: tokoh(html, KP.masuk(u, a, b))
 * fase.u SOLUSI = SEMENTARA (40 dtk) → ganti dengan waktu kata "Jadi kamu…". STUB di bawah hanya pratinjau aset; ganti seluruh adegan. */
BABF[8] = {
  judul: "Kota kecil", sorot: "",
  fase: [{ u: 0, label: "SOLUSI" }],
  adegan: [
    { u: 0, f: (T, u) => svg(M.langitKota(1920, 1080, T, { senja: 0.5 }) + M.gedungMal(960, 960, 0.9, T, { lantai: 6, maks: 6, penampang: 0.6, lampu: 1 })) + kartuSementara("bab8 (stub)", u) },
  ],
  efek: [],
};
