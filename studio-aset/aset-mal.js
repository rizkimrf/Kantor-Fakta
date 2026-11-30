/* ASET MAL (Kiki, 30 Nov 2026; video panjang L-1 "Kamu yang Bikin Mal"). Mandiri (tidak butuh aset-set.js), muat sebelum visual/babN.js.
 * Gaya Tebe: datar TANPA garis hitam di set, 2–3 nada per benda, bayangan lembut. Semua GENERIK: tanpa logo/merek/nama mal/tulisan
 * (angka hanya di papan sisa slot parkir = parameter tampilan, bukan fakta). Palet MAL: indigo senja + salem + toska kaca + kuning brand.
 * Semua fungsi murni → potongan SVG (string), dipanggil di dalam <svg>. t = detik video (untuk gerak loop), k/progres 0..1.
 *
 *  MAL.C                                   palet (ubah di sini bila perlu, jangan hard-code di bab)
 *  langitKota(w,h,t,{senja 0..1, malam 0..1, hujan 0..1})     langit + siluet gedung kota berjendela (latar, lebar w)
 *  hujan(w,h,t,{deras 0..1, sudut, y0, y1}) · riak(x0,x1,y,t,{n})  garis hujan & riak genangan (taruh paling depan)
 *  lapakHujan(x,y,s,t,{basah 0..1, angin 0..1, bocor 0..1, lampu 0..1})  lapak terpal pinggir jalan + meja dagangan (kaos, kardus), tetes bocor; (x,y)=dasar tengah
 *  pengunjung(x,y,s,t,{warna, jalan 0..1, arah ±1, tas, payung}) · kerumunan(x0,x1,y,s,t,{n, jalan, seed})  orang tanpa wajah
 *  gedungMal(x,y,s,t,{lantai (boleh pecahan: tumbuh lantai demi lantai), maks 6, lebar, tinggiLantai, bawah 0..1 (basement), atap 0..1,
 *        lampu 0..1, ramai 0..1, sepiAtas 0..1 (lantai atas redup/sepi), penampang 0..1 (0 = fasad kaca, 1 = terbelah), gelap 0..1})
 *        (x,y) = tengah dasar lantai dasar. MAL.lantaiY(i,s,o) → y lokal lantai i (0 = lantai dasar, -1 = basement) untuk menaruh benda
 *  eskalator(x,y,s,t,{laju (anak tangga/dtk, 0 = mati), penampang 0..1, naik (tinggi), datar, warna, orang 0..1})
 *        penampang = rangka terbuka: rantai anak tangga MUTER (atas naik, bawah balik terbalik), gir atas & bawah, pegangan berjalan. (x,y)=ujung bawah
 *  jalurZigzag(x,y,s,t,{k 0..1, lantai, lebar, tinggiLantai}) · tanda panah rute pengunjung di depan toko (zig-zag menyeberang)
 *  acSentral(x,y,s,t,{alir 0..1, lantai, tinggiLantai, lebar, panas 0..1, uap 0..1})  chiller basement → pipa dingin (biru) naik & balik (jingga)
 *        → AHU + kipas berputar tiap lantai → hembusan dingin; cooling tower + kipas + uap di atap. Pakai di atas gedungMal(penampang:1) dg s sama
 *  kipas(x,y,r,t,{laju}) · gelombangPanas(x0,y0,x1,y1,t,k) · hembus(x,y,arah,t,k,warna)
 *  gedungParkir(x,y,s,t,{lantai, slot, isi:[bool...] | fungsi(i,j)→bool, sorot:[i,j], sisa (angka papan), papan 0..1, tumbuh 0..1})
 *        tampak penampang: tiap slot ada lampu kecil (hijau = kosong, merah = terisi) yang menyala/bersinar. MAL.slotXY(i,j,s,o)
 *  mobil(x,y,s,t,{warna, putar (rad roda), lampu 0..1, rem 0..1, arah ±1}) · papanSisa(x,y,s,t,{sisa, nyala})
 *  sprinkler(x,y,s,t,{panas 0..1, pecah 0..1, semprot 0..1})  CLOSE-UP bohlam kaca berisi cairan merah: memuai → retak → pecah, serpih jatuh, air menyembur
 *  barisSprinkler(x0,x1,y,s,t,{apiX, panas 0..1, n})  deret sprinkler di plafon: HANYA yang dekat apiX pecah (panas lokal), air turun
 *  api(x,y,s,t,{k 0..1 (besar), padam 0..1}) · asap(x,y,s,t,k)
 *  genset(x,y,s,t,{nyala 0..1}) — getar + asap knalpot + lampu panel · panelATS(x,y,s,t,{pindah 0..1 (tuas PLN → GENSET), pln 0..1})
 *  lampuDarurat(x,y,s,t,{nyala 0..1}) · kabelAlir(titik[[x,y]...], t, {k, warna, lebar})  aliran listrik garis putus bergerak
 *  gelapPLN(w,h,k) — selimut gelap kebiru-biruan saat padam (taruh di atas set, di bawah lampu darurat)
 *  denahLantai(x,y,s,t,{jalur 0..1, sorot:"foodcourt"|"toilet"|"eskalator"|null, terang 0..1}) tampak atas: pintu masuk kiri, deret toko,
 *        eskalator tengah, food court & toilet di UJUNG kanan; titik pengunjung berjalan & toko yang dilewati menyala
 *  tanggaDarurat(x,y,s,t,{lantai, turun 0..1, pintu 0..1}) penampang tangga darurat zig-zag + orang turun · tandaKeluar(x,y,s,t,{nyala}) piktogram tanpa huruf
 * Contoh pakai: antrean/2026-11-30_l-1-kamu-yang-bikin-mal/visual/uji.html
 */
(function (root) {
  const f1 = (v) => Math.round(v * 10) / 10, f2 = (v) => Math.round(v * 100) / 100, cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const lerp = (a, b, k) => a + (b - a) * k, lin = (t, a, b) => cl((t - a) / (b - a));
  const halus = (x) => { x = cl(x); return x * x * x * (x * (x * 6 - 15) + 10); }, oBack = (x, c = 1.4) => 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2);
  const mix = (a, b, k) => { const p = (h) => { if (h.length === 4) h = "#" + h[1] + h[1] + h[2] + h[2] + h[3] + h[3]; return [1, 3, 5].map((i) => parseInt(h.substr(i, 2), 16)); }; const A = p(a), B = p(b); k = cl(k); return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * k).toString(16).padStart(2, "0")).join(""); };
  const acak = (b) => { let s = b; return () => (s = (s * 9301 + 49297) % 233280) / 233280; };
  let _n = 0; const uid = (p) => `${p}M${++_n}`;
  const g = (x, y, s, isi, rot = 0) => `<g transform="translate(${f1(x)} ${f1(y)})${rot ? ` rotate(${f1(rot)})` : ""} scale(${f2(s)})">${isi}</g>`;
  const rect = (x, y, w, h, fill, o = "") => `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(Math.max(0, w))}" height="${f1(Math.max(0, h))}" fill="${fill}" ${o}/>`;

  const C = {
    langit: ["#2E3A78", "#6C5FA8", "#F2A77E"], langitMalam: ["#141B3D", "#27305E", "#3E4A80"], kota: "#3B3F73", kotaB: "#4A4E86", jendelaKota: "#FFD98A",
    dinding: "#F3E4CF", dinding2: "#E4CDAE", dindingG: "#C9AE8C", plat: "#7E86A6", platG: "#5E6688", kaca: "#8FD3D6", kacaT: "#CDF1EE", kacaG: "#5FAFB6",
    toko: ["#E97B5F", "#5FB3A8", "#F2B84B", "#8C7BD1", "#E56B8A", "#6FA8DC", "#9CC86A"], tenda: "#F7F1E6",
    logam: "#B9C1CE", logamT: "#DDE3EA", logamG: "#7D8798", rangka: "#4B5272", karet: "#2A2E40", tangga: "#9AA3B6", tanggaT: "#C3CAD6",
    dingin: "#4FB6F0", dinginT: "#BFE8FF", balik: "#F29A4A", panas: "#E8603C", uap: "#F4F7FB",
    hijau: "#3DDC84", hijauG: "#1E9E58", merah: "#FF4D57", merahG: "#B8243A", kuning: "#FFC93C", teal: "#1F8A8A", krem: "#FFF4DC",
    jalan: "#3A3F55", jalanB: "#4A5068", marka: "#F2E3B6", air: "#7CC6EA", airT: "#CDEBFA", terpal: "#3F8FD0", terpalG: "#2C6FA8",
    api: "#FF8A2A", apiT: "#FFD25A", apiM: "#E2452B", asap: "#6B6F82", gelap: "#10152B", bayang: "rgba(18,22,44,.22)",
    kulit: ["#F2C9A0", "#D9A27A", "#B9805A", "#8E5E3E"], baju: ["#E97B5F", "#5FB3A8", "#F2B84B", "#8C7BD1", "#E56B8A", "#6FA8DC", "#F3E4CF", "#44507A"],
  };

  // ---------- langit & kota ----------
  function langitKota(w, h, t, o = {}) {
    const id = uid("lk"), m = o.malam || 0, sj = o.senja ?? 1, hj = o.hujan || 0;
    const a = mix(mix("#7FB8E0", C.langit[0], sj), C.langitMalam[0], m), b = mix(mix("#CBE6F2", C.langit[1], sj), C.langitMalam[1], m), c = mix(mix("#EAF4F6", C.langit[2], sj), C.langitMalam[2], m);
    const abu = (x) => mix(x, "#5D6478", hj * 0.55);
    let s = `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${abu(a)}"/><stop offset=".6" stop-color="${abu(b)}"/><stop offset="1" stop-color="${abu(c)}"/></linearGradient></defs><rect width="${w}" height="${h}" fill="url(#${id})"/>`;
    const r = acak(7);
    for (let lap = 0; lap < 2; lap++) {
      const warna = lap ? mix(C.kotaB, "#2A2F55", m * 0.5) : mix(C.kota, "#1E2348", m * 0.5), dasar = h * (lap ? 0.86 : 0.8);
      let x = -40 - ((t * (lap ? 6 : 3)) % 1) * 0;
      while (x < w + 40) {
        const bw = 70 + r() * 120, bh = (lap ? 140 : 220) + r() * (lap ? 160 : 260);
        s += rect(x, dasar - bh, bw, bh + 4, warna);
        if (lap === 0) s += rect(x + bw * 0.42, dasar - bh - 26, 6, 26, warna);
        const nyala = 0.25 + 0.75 * Math.max(m, sj * 0.6);
        for (let jy = dasar - bh + 18; jy < dasar - 16; jy += 28) for (let jx = x + 12; jx < x + bw - 14; jx += 22)
          if (r() > 0.55) s += rect(jx, jy, 9, 12, C.jendelaKota, `opacity="${f2(nyala * (0.35 + 0.4 * r()))}"`);
        x += bw + 6 + r() * 20;
      }
    }
    return s;
  }
  function hujan(w, h, t, o = {}) {
    const d = o.deras ?? 1; if (d <= 0) return "";
    const sud = o.sudut ?? 12, y0 = o.y0 ?? -40, y1 = o.y1 ?? h, n = Math.round(160 * d), r = acak(31);
    let s = `<g opacity="${f2(0.55 * cl(d * 1.5))}" stroke="${C.airT}" stroke-width="2.4" stroke-linecap="round">`;
    const tan = Math.tan((sud * Math.PI) / 180), span = y1 - y0 + 120;
    for (let i = 0; i < n; i++) {
      const v = 900 + r() * 500, ph = r() * span, x = r() * (w + 200) - 100, y = y0 + ((ph + t * v) % span) - 60, L = 28 + r() * 26;
      s += `<line x1="${f1(x + (y - y0) * tan)}" y1="${f1(y)}" x2="${f1(x + (y - y0 + L) * tan)}" y2="${f1(y + L)}"/>`;
    }
    return s + "</g>";
  }
  function riak(x0, x1, y, t, o = {}) {
    const n = o.n || 10, r = acak(17); let s = "";
    for (let i = 0; i < n; i++) {
      const per = 0.7 + r() * 0.5, u = ((t + r() * per) % per) / per, x = x0 + r() * (x1 - x0), yy = y + (r() - 0.5) * (o.tebal || 30);
      s += `<ellipse cx="${f1(x)}" cy="${f1(yy)}" rx="${f1(4 + u * 30)}" ry="${f1(1.5 + u * 8)}" fill="none" stroke="${C.airT}" stroke-width="2" opacity="${f2((1 - u) * 0.7)}"/>`;
    }
    return s;
  }

  // ---------- orang tanpa wajah ----------
  function pengunjung(x, y, s, t, o = {}) {
    const i = o.warna ?? 0, kulit = C.kulit[i % C.kulit.length], baju = C.baju[(i * 3 + 1) % C.baju.length], celana = ["#3A3F55", "#5A4A6E", "#2F5D6E", "#6E5A4A"][i % 4];
    const jl = o.jalan || 0, fase = t * 7 + i, ay = jl * Math.abs(Math.sin(fase)) * -4, kk = jl * Math.sin(fase) * 9;
    let isi = `<ellipse cx="0" cy="0" rx="22" ry="5" fill="${C.bayang}"/>`;
    isi += `<rect x="${f1(-9 + kk * 0.4)}" y="-52" width="8" height="52" rx="4" fill="${celana}"/><rect x="${f1(1 - kk * 0.4)}" y="-52" width="8" height="52" rx="4" fill="${mix(celana, "#000", 0.15)}"/>`;
    isi += `<rect x="-15" y="${f1(-108 + ay)}" width="30" height="62" rx="12" fill="${baju}"/><circle cx="0" cy="${f1(-124 + ay)}" r="15" fill="${kulit}"/>`;
    isi += `<path d="M-15 ${f1(-128 + ay)} q15 -22 30 0 q-4 -8 -15 -9 q-11 1 -15 9z" fill="${["#2B1E16", "#4A2E1A", "#1E1E1E", "#6A4426"][i % 4]}"/>`;
    if (o.tas) isi += `<rect x="12" y="${f1(-80 + ay)}" width="16" height="22" rx="3" fill="${C.toko[(i + 2) % C.toko.length]}"/><path d="M14 ${f1(-80 + ay)} q6 -10 12 0" stroke="${C.dindingG}" stroke-width="2" fill="none"/>`;
    if (o.payung) isi += `<path d="M-46 ${f1(-150 + ay)} q46 -46 92 0z" fill="${C.toko[(i + 4) % C.toko.length]}"/><line x1="0" y1="${f1(-150 + ay)}" x2="0" y2="${f1(-100 + ay)}" stroke="${C.rangka}" stroke-width="3"/>`;
    return g(x, y, s * (o.arah === -1 ? -1 : 1) * 1, isi).replace(/scale\(-?[\d.]+\)/, `scale(${f2(o.arah === -1 ? -s : s)} ${f2(s)})`);
  }
  function kerumunan(x0, x1, y, s, t, o = {}) {
    const n = o.n || 8, r = acak(o.seed || 5), L = x1 - x0; let out = "";
    const org = [];
    for (let i = 0; i < n; i++) {
      const arah = r() > 0.5 ? 1 : -1, v = (o.jalan ?? 1) * (30 + r() * 30) * arah, x = x0 + ((((r() * L + t * v) % L) + L) % L);
      org.push({ x, yy: y + (r() - 0.5) * 16 * s, i, arah, tas: r() > 0.6 });
    }
    org.sort((a, b) => a.yy - b.yy).forEach((p) => { out += pengunjung(p.x, p.yy, s * (0.92 + 0.08 * ((p.i * 37) % 3)), t, { warna: p.i, jalan: o.jalan ?? 1, arah: p.arah, tas: p.tas }); });
    return out;
  }

  // ---------- lapak pinggir jalan kehujanan ----------
  function lapakHujan(x, y, s, t, o = {}) {
    const bs = o.basah || 0, an = o.angin || 0, sw = Math.sin(t * 2.3) * 10 * an + Math.sin(t * 5.1) * 3 * an;
    let isi = `<ellipse cx="0" cy="6" rx="300" ry="20" fill="${C.bayang}"/>`;
    isi += rect(-282, -300, 12, 300, C.rangka) + rect(270, -300, 12, 300, C.rangka) + rect(-262, -230, 8, 230, C.rangka, 'opacity=".6"') + rect(254, -230, 8, 230, C.rangka, 'opacity=".6"');
    // terpal melengkung tertiup angin
    isi += `<path d="M-320 ${f1(-300 + sw * 0.3)} Q0 ${f1(-360 + sw)} 320 ${f1(-300 - sw * 0.3)} L300 ${f1(-262 - sw * 0.2)} Q0 ${f1(-318 + sw * 0.8)} -300 ${f1(-262 + sw * 0.2)}Z" fill="${mix(C.terpal, C.terpalG, bs * 0.6)}"/>`;
    for (let i = -3; i <= 3; i++) isi += `<path d="M${i * 86 - 30} ${f1(-300 + sw * 0.2)} q30 ${f1(18 + sw * 0.2)} 60 0" fill="none" stroke="${C.terpalG}" stroke-width="5" opacity=".6"/>`;
    // meja + dagangan (kaos terlipat, kardus)
    isi += rect(-240, -112, 480, 18, "#A8703F") + rect(-226, -94, 16, 94, "#8A5A30") + rect(210, -94, 16, 94, "#8A5A30");
    const kaos = ["#E97B5F", "#F2B84B", "#5FB3A8", "#8C7BD1", "#E56B8A"];
    for (let i = 0; i < 5; i++) {
      const kx = -200 + i * 82, basah = cl(bs * 1.4 - i * 0.12);
      isi += `<path d="M${kx} -112 l0 -34 q34 -10 64 0 l0 34z" fill="${mix(kaos[i], "#3A4A6A", basah * 0.45)}"/><path d="M${kx} -132 q32 -8 64 0" stroke="${mix(kaos[i], "#000", 0.2)}" stroke-width="3" fill="none"/>`;
      if (basah > 0.2) isi += `<ellipse cx="${kx + 32}" cy="-124" rx="${f1(18 * basah)}" ry="${f1(7 * basah)}" fill="#2E3E60" opacity="${f2(basah * 0.35)}"/>`;
    }
    isi += rect(110, -200, 90, 80, "#C99A62") + rect(110, -200, 90, 14, "#B5864F") + rect(-260, -40, 110, 40, "#C99A62", `opacity="${f2(1 - bs * 0.3)}"`);
    // bohlam
    const L = o.lampu ?? 1;
    isi += `<line x1="0" y1="${f1(-330 + sw * 0.9)}" x2="0" y2="-262" stroke="${C.karet}" stroke-width="3"/><circle cx="0" cy="-252" r="13" fill="${mix("#A9A28E", "#FFE9A6", L)}"/>`;
    if (L > 0) isi += `<circle cx="0" cy="-252" r="70" fill="#FFE9A6" opacity="${f2(0.18 * L)}"/>`;
    // bocor: tetes dari lipatan terpal ke kaos
    const bc = o.bocor || 0;
    for (let i = 0; i < 3 && bc > 0; i++) {
      const per = 0.55 + i * 0.13, u = ((t + i * 0.21) % per) / per, dx = -160 + i * 150, yy = lerp(-300, -130, u * u);
      isi += `<ellipse cx="${dx}" cy="${f1(yy)}" rx="5" ry="8" fill="${C.airT}" opacity="${f2(bc * (u < 0.92 ? 1 : 0))}"/>`;
      if (u > 0.9) isi += `<ellipse cx="${dx}" cy="-132" rx="${f1(14 * (u - 0.9) * 10)}" ry="4" fill="none" stroke="${C.airT}" stroke-width="2" opacity="${f2(bc)}"/>`;
    }
    // genangan
    if (bs > 0) isi += `<ellipse cx="0" cy="14" rx="${f1(340 * bs)}" ry="${f1(22 * bs)}" fill="${C.air}" opacity="${f2(0.35 * bs)}"/>`;
    return g(x, y, s, isi);
  }

  // ---------- gedung mal penampang ----------
  const GM = (o) => ({ lebar: o.lebar || 1400, tl: o.tinggiLantai || 150, maks: o.maks || 6 });
  const lantaiY = (i, s = 1, o = {}) => -(i + 1) * GM(o).tl * 1 + 0 * s; // y lokal LANTAI (bawah plat) ke-i: 0 = dasar
  function toko(x0, w, h, i, t, o) {
    const r = acak(i * 13 + 3), warna = C.toko[i % C.toko.length], lampu = o.lampu ?? 1, sepi = o.sepi || 0, gelap = o.gelap || 0;
    let s = rect(x0, -h, w, h, mix(mix(C.dinding, C.dinding2, (i % 2) * 0.5), C.gelap, gelap * 0.75));
    s += rect(x0 + 10, -h + 34, w - 20, h - 34, mix(mix("#FFF3D6", warna, 0.25), C.gelap, Math.max(gelap * 0.85, sepi * 0.45)), `opacity="${f2(0.55 + 0.45 * lampu)}"`);
    // kanopi warna toko (tanpa tulisan)
    s += `<path d="M${f1(x0 + 4)} ${f1(-h + 10)} h${f1(w - 8)} l-10 28 h${f1(-(w - 28))}z" fill="${mix(warna, C.gelap, gelap * 0.7)}"/>`;
    for (let k = 0; k < 3; k++) s += rect(x0 + 22 + k * ((w - 50) / 3), -h + 58 + r() * 10, (w - 70) / 3, 8, mix(warna, "#fff", 0.3), `opacity="${f2((1 - gelap) * 0.8)}"`);
    for (let k = 0; k < 3; k++) { const bx = x0 + 26 + k * ((w - 50) / 3), bh = 14 + r() * 18; s += rect(bx, -h + 66 - bh + 0, 18 + r() * 10, bh, C.toko[(i + k + 2) % C.toko.length], `opacity="${f2((1 - gelap) * 0.85)}"`); }
    return s;
  }
  function gedungMal(x, y, s, t, o = {}) {
    const { lebar, tl, maks } = GM(o), n = cl(o.lantai ?? maks, 0, maks), pen = o.penampang ?? 1, gelap = o.gelap || 0, lampu = (o.lampu ?? 1) * (1 - gelap);
    const L = -lebar / 2, R = lebar / 2;
    let isi = `<ellipse cx="0" cy="8" rx="${f1(lebar * 0.56)}" ry="26" fill="${C.bayang}"/>`;
    // basement
    const bw = o.bawah || 0;
    if (bw > 0) {
      isi += `<g opacity="${f2(bw)}">` + rect(L - 40, 0, lebar + 80, tl * 1.25, "#6B5A4E") + rect(L, 10, lebar, tl * 1.1, mix("#3E4566", C.gelap, gelap * 0.6)) + rect(L, tl * 1.1 + 4, lebar, 12, C.platG) + `</g>`;
    }
    isi += rect(L - 120, -4, lebar + 240, 10, C.jalanB);
    const nn = Math.ceil(n);
    for (let i = 0; i < nn; i++) {
      const k = halus(cl(n - i)), hLantai = tl * k, y0 = -i * tl;
      if (k <= 0.001) continue;
      const sepi = (o.sepiAtas || 0) * cl((i - 1) / Math.max(1, maks - 2));
      let lt = rect(L, -tl + 12, lebar, tl - 12, mix(C.dinding2, C.gelap, gelap * 0.8));
      const nt = 5, tw = (lebar - 40) / nt;
      for (let j = 0; j < nt; j++) lt += `<g transform="translate(0 0)">${toko(L + 20 + j * tw + 6, tw - 12, tl - 20, i * nt + j, t, { lampu, sepi, gelap })}</g>`;
      // plat lantai + plafon
      lt += rect(L - 8, -tl, lebar + 16, 14, mix(C.plat, C.gelap, gelap * 0.5)) + rect(L - 8, -2, lebar + 16, 6, C.platG);
      // lampu plafon
      for (let j = 0; j < 8; j++) lt += rect(L + 60 + j * (lebar - 120) / 7 - 14, -tl + 14, 28, 5, "#FFF6D8", `opacity="${f2(0.3 + 0.7 * lampu * (1 - sepi * 0.7))}"`);
      // pengunjung
      const ramai = (o.ramai ?? 0.7) * (1 - sepi * 0.9) * (1 - gelap * 0.5);
      if (ramai > 0.05) lt += kerumunan(L + 30, R - 30, -6, 0.62, t, { n: Math.round(2 + ramai * 7), seed: i * 7 + 2, jalan: 1 - (o.diam || 0) });
      // fasad kaca (menutup penampang)
      if (pen < 1) lt += rect(L, -tl, lebar, tl, mix(C.kacaG, C.kaca, 0.4), `opacity="${f2(1 - pen)}"`) + `<g opacity="${f2((1 - pen) * 0.6)}">${[0.2, 0.45, 0.7].map((q) => `<path d="M${f1(L + q * lebar)} ${-tl} l90 0 l-140 ${tl} l-90 0z" fill="${C.kacaT}" opacity=".35"/>`).join("")}</g>`;
      isi += `<g transform="translate(0 ${f1(y0)}) translate(0 0) scale(1 ${f2(k)})" opacity="${f2(cl(k * 2))}">${lt}</g>`;
      if (i === nn - 1 && k < 1) isi += `<g opacity="${f2(Math.sin(Math.PI * k))}">${rect(L - 30, y0 - hLantai - 6, lebar + 60, 6, C.kuning)}</g>`;
    }
    // atap
    const at = o.atap ?? (n >= maks ? 1 : 0);
    if (at > 0) { const ya = -n * tl; isi += `<g opacity="${f2(at)}">${rect(L - 30, ya - 22, lebar + 60, 24, mix(C.plat, C.gelap, gelap * 0.5))}${rect(L - 10, ya - 40, lebar + 20, 18, C.dindingG)}</g>`; }
    // tiang struktur di tepi
    isi += rect(L - 18, -n * tl, 18, n * tl, C.dindingG) + rect(R, -n * tl, 18, n * tl, C.dindingG);
    return g(x, y, s, isi);
  }

  // ---------- eskalator penampang (rantai anak tangga muter) ----------
  function loopEsk(naik, datar, dalam) {
    const run = naik * 1.73; // ±30°
    const P = [[0, 0], [datar, 0], [datar + run, -naik], [2 * datar + run, -naik], [2 * datar + run + 22, -naik + dalam / 2], [2 * datar + run, -naik + dalam], [datar + run, -naik + dalam], [datar, dalam], [0, dalam], [-22, dalam / 2], [0, 0]];
    const cum = [0]; for (let i = 1; i < P.length; i++) cum.push(cum[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
    const at = (d) => { d = ((d % cum[cum.length - 1]) + cum[cum.length - 1]) % cum[cum.length - 1]; let i = 1; while (cum[i] < d) i++; const k = (d - cum[i - 1]) / (cum[i] - cum[i - 1]); return { x: lerp(P[i - 1][0], P[i][0], k), y: lerp(P[i - 1][1], P[i][1], k), seg: i - 1 }; };
    return { P, total: cum[cum.length - 1], at, run };
  }
  function eskalator(x, y, s, t, o = {}) {
    const naik = o.naik || 300, datar = o.datar || 90, dalam = 70, pen = o.penampang ?? 1, laju = o.laju ?? 1.2;
    const Lp = loopEsk(naik, datar, dalam), jarak = 40, n = Math.floor(Lp.total / jarak), geser = (t * laju * jarak) % Lp.total;
    const X1 = 2 * datar + Lp.run;
    let isi = `<ellipse cx="${f1(X1 / 2)}" cy="${dalam + 10}" rx="${f1(X1 * 0.6)}" ry="14" fill="${C.bayang}"/>`;
    // rangka (truss) belakang
    isi += `<path d="M-40 ${dalam + 20} L-40 -10 L${datar} -10 L${datar + Lp.run} ${-naik - 10} L${X1 + 40} ${-naik - 10} L${X1 + 40} ${-naik + dalam + 26} L${datar + Lp.run + 30} ${-naik + dalam + 26} L${datar + 30} ${dalam + 20}Z" fill="${C.rangka}" opacity="${f2(0.35 + 0.65 * pen)}"/>`;
    // rantai (garis putus bergerak)
    const d0 = Lp.P.map((p) => `${f1(p[0])},${f1(p[1] + 8)}`).join(" ");
    isi += `<polyline points="${d0}" fill="none" stroke="${C.logamG}" stroke-width="5" stroke-dasharray="10 8" stroke-dashoffset="${f1(-geser)}" opacity="${f2(pen)}"/>`;
    // gir atas (penggerak) & bawah
    const gir = (cx, cy, r) => { let tt = ""; for (let k = 0; k < 10; k++) { const a = (k / 10) * Math.PI * 2 + (geser / r); tt += `<rect x="${f1(cx + Math.cos(a) * r - 5)}" y="${f1(cy + Math.sin(a) * r - 5)}" width="10" height="10" fill="${C.logamG}" transform="rotate(${f1((a * 180) / Math.PI)} ${f1(cx + Math.cos(a) * r)} ${f1(cy + Math.sin(a) * r)})"/>`; } return `<g opacity="${f2(pen)}">${tt}<circle cx="${f1(cx)}" cy="${f1(cy)}" r="${r}" fill="${C.logam}"/><circle cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(r * 0.3)}" fill="${C.logamG}"/></g>`; };
    isi += gir(X1, -naik + dalam / 2 + 6, 30) + gir(0, dalam / 2 + 6, 30);
    // anak tangga
    for (let i = 0; i < n; i++) {
      const p = Lp.at(i * jarak + geser), atas = p.seg <= 3 && !(p.seg === 3 && p.x > X1 - 2);
      if (atas) {
        // di jalur miring anak tangga punya tinggi (riser) penuh, di datar rata
        const miring = p.seg === 1 ? 1 : 0, hr = miring ? 22 : 6 + 16 * (p.seg === 0 ? cl((p.x - datar + 40) / 40) : p.seg === 2 ? cl((datar + Lp.run + 40 - p.x) / 40) : 0);
        isi += rect(p.x - 20, p.y - hr, 40, hr + 6, C.tangga) + rect(p.x - 20, p.y - hr, 40, 5, C.kuning, 'opacity=".9"');
      } else {
        isi += `<g opacity="${f2(0.25 + 0.75 * pen)}">${rect(p.x - 18, p.y + 2, 36, 10, C.tanggaT)}</g>`;
      }
    }
    // pegangan tangan berjalan + kaca balustrade
    const hy = 120;
    isi += `<path d="M-10 ${-hy + 40} L${datar} ${-hy + 40} L${datar + Lp.run} ${-naik - hy + 40} L${X1 + 10} ${-naik - hy + 40} L${X1 + 10} -${naik} L${datar + Lp.run} ${-naik} L${datar} 0 L-10 0Z" fill="${C.kaca}" opacity=".28"/>`;
    isi += `<path d="M-30 ${-hy + 40} L${datar} ${-hy + 40} L${datar + Lp.run} ${-naik - hy + 40} L${X1 + 30} ${-naik - hy + 40}" fill="none" stroke="${C.karet}" stroke-width="12" stroke-linecap="round"/>`;
    isi += `<path d="M-30 ${-hy + 40} L${datar} ${-hy + 40} L${datar + Lp.run} ${-naik - hy + 40} L${X1 + 30} ${-naik - hy + 40}" fill="none" stroke="#5A607A" stroke-width="4" stroke-dasharray="6 14" stroke-dashoffset="${f1(-geser)}"/>`;
    // penutup samping (cladding) — hilang saat penampang
    if (pen < 1) isi += `<path d="M-40 ${dalam + 20} L-40 -4 L${datar} -4 L${datar + Lp.run} ${-naik - 4} L${X1 + 40} ${-naik - 4} L${X1 + 40} ${-naik + dalam + 26} L${datar + Lp.run + 30} ${-naik + dalam + 26} L${datar + 30} ${dalam + 20}Z" fill="${o.warna || C.logam}" opacity="${f2(1 - pen)}"/>`;
    // penumpang (berdiri di anak tangga, ikut naik)
    const org = o.orang || 0;
    for (let i = 0; i < 3 && org > 0; i++) {
      const d = ((i * Lp.total) / 9 + t * laju * jarak) % (datar * 2 + Lp.run * 1.15), p = Lp.at(d);
      if (p.seg <= 2) isi += `<g opacity="${f2(org)}">${pengunjung(p.x, p.y - 6, 0.7, t, { warna: i + 2, jalan: 0 })}</g>`;
    }
    return g(x, y, s, isi);
  }
  function jalurZigzag(x, y, s, t, o = {}) {
    const n = o.lantai || 4, tl = o.tinggiLantai || 150, lb = o.lebar || 700, k = o.k ?? 1;
    let d = "", px = -lb / 2;
    for (let i = 0; i < n; i++) { const ke = i % 2 ? -lb / 2 : lb / 2; d += `${i ? "L" : "M"}${f1(px)} ${f1(-i * tl - 20)} L${f1(ke)} ${f1(-i * tl - 20)} `; px = ke; }
    const pj = n * (lb + tl * 1.2);
    return g(x, y, s, `<path d="${d}" fill="none" stroke="${C.kuning}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="${f1(pj)}" stroke-dashoffset="${f1(pj * (1 - k))}" opacity=".95"/><path d="${d}" fill="none" stroke="${C.gelap}" stroke-width="4" stroke-dasharray="3 22" stroke-dashoffset="${f1(-t * 60)}" opacity="${f2(0.5 * k)}"/>`);
  }

  // ---------- AC sentral ----------
  function kipas(x, y, r, t, o = {}) {
    const a = t * 360 * (o.laju ?? 1.5); let s = `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="${C.logamG}"/>`;
    for (let k = 0; k < 4; k++) s += `<path d="M0 0 C${f1(r * 0.3)} ${f1(-r * 0.25)} ${f1(r * 0.85)} ${f1(-r * 0.25)} ${f1(r * 0.9)} 0 C${f1(r * 0.6)} ${f1(r * 0.2)} ${f1(r * 0.25)} ${f1(r * 0.15)} 0 0Z" fill="${C.logamT}" transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(a + k * 90)})"/>`;
    return s + `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r * 0.18)}" fill="${C.rangka}"/>`;
  }
  function gelombangPanas(x0, y0, x1, y1, t, k) {
    if (k <= 0) return ""; let s = "";
    for (let i = 0; i < 6; i++) { const x = lerp(x0, x1, (i + 0.5) / 6), u = (t * 0.6 + i * 0.37) % 1, yy = lerp(y1, y0, u); s += `<path d="M${f1(x)} ${f1(yy)} q10 -14 0 -28 q-10 -14 0 -28" fill="none" stroke="${C.panas}" stroke-width="4" stroke-linecap="round" opacity="${f2(k * Math.sin(Math.PI * u) * 0.8)}"/>`; }
    return s;
  }
  function hembus(x, y, arah, t, k, warna = C.dinginT) {
    if (k <= 0) return ""; let s = "";
    for (let i = 0; i < 4; i++) { const u = (t * 0.8 + i * 0.25) % 1; s += `<path d="M${f1(x + arah * u * 160)} ${f1(y + i * 10 - 15)} q${f1(arah * 30)} -12 ${f1(arah * 60)} 0" fill="none" stroke="${warna}" stroke-width="5" stroke-linecap="round" opacity="${f2(k * Math.sin(Math.PI * u))}"/>`; }
    return s;
  }
  function acSentral(x, y, s, t, o = {}) {
    const n = o.lantai || 5, tl = o.tinggiLantai || 150, lb = o.lebar || 1400, al = o.alir ?? 1, L = -lb / 2, px = L + 70;
    let isi = "";
    // chiller di basement
    isi += `<g>${rect(L + 30, 30, 260, 120, C.logam)}${rect(L + 40, 44, 240, 18, C.logamT)}${rect(L + 50, 74, 90, 64, C.dingin)}${rect(L + 160, 74, 110, 64, C.logamG)}`;
    for (let k = 0; k < 5; k++) isi += rect(L + 58 + k * 16, 80, 8, 52, C.dinginT, 'opacity=".6"');
    isi += kipas(L + 215, 106, 26, t, { laju: al * 2 }) + `</g>`;
    // pipa naik (dingin) & turun (balik)
    const yAtas = -n * tl - 60, aliran = (warna, xx, arah) => `<line x1="${xx}" y1="40" x2="${xx}" y2="${yAtas}" stroke="${mix(C.logamG, warna, 0.6)}" stroke-width="16"/><line x1="${xx}" y1="40" x2="${xx}" y2="${yAtas}" stroke="${warna}" stroke-width="8" stroke-dasharray="14 16" stroke-dashoffset="${f1(arah * t * 120 * al)}" opacity="${f2(0.3 + 0.7 * al)}"/>`;
    isi += aliran(C.dingin, px, 1) + aliran(C.balik, px + 34, -1);
    // AHU tiap lantai + cabang pipa + hembusan
    for (let i = 0; i < n; i++) {
      const yy = -i * tl - tl / 2 - 10, ax = px + 90;
      isi += `<line x1="${px}" y1="${yy}" x2="${ax}" y2="${yy}" stroke="${C.dingin}" stroke-width="8"/><line x1="${px + 34}" y1="${yy + 22}" x2="${ax}" y2="${yy + 22}" stroke="${C.balik}" stroke-width="8"/>`;
      isi += rect(ax, yy - 34, 110, 78, C.logam) + rect(ax + 6, yy - 28, 46, 66, C.dingin, 'opacity=".75"') + kipas(ax + 80, yy + 5, 24, t + i * 0.13, { laju: 1.8 * al });
      // saluran udara di plafon + hembusan dingin
      isi += rect(ax + 110, -i * tl - tl + 16, lb - 300, 16, C.logamT, 'opacity=".85"');
      for (let j = 0; j < 4; j++) isi += hembus(ax + 260 + j * 260, -i * tl - tl + 48, 1, t + j * 0.2 + i * 0.1, al * 0.9);
      isi += gelombangPanas(ax + 200, -i * tl - tl + 30, lb / 2 - 60, -i * tl - 20, t + i * 0.3, (o.panas || 0) * (1 - al));
    }
    // cooling tower di atap
    const ct = -n * tl - 40, cx = lb / 2 - 230;
    isi += `<path d="M${cx - 90} ${ct} L${cx - 70} ${ct - 150} L${cx + 70} ${ct - 150} L${cx + 90} ${ct}Z" fill="${C.logam}"/>` + rect(cx - 74, ct - 120, 148, 60, C.logamG, 'opacity=".5"');
    for (let k = 0; k < 6; k++) isi += rect(cx - 70 + k * 24, ct - 116, 12, 52, C.logamT, 'opacity=".5"');
    isi += `<ellipse cx="${cx}" cy="${ct - 152}" rx="68" ry="12" fill="${C.logamG}"/>` + `<g transform="translate(${cx} ${ct - 156}) scale(1 .28)">${kipas(0, 0, 60, t, { laju: 2 * al })}</g>`;
    for (let k = 0; k < 5; k++) { const u = (t * 0.35 + k * 0.2) % 1; isi += `<circle cx="${f1(cx + Math.sin(k * 2 + t) * 20 + (k - 2) * 18)}" cy="${f1(ct - 170 - u * 160)}" r="${f1(22 + u * 34)}" fill="${C.uap}" opacity="${f2((o.uap ?? al) * (1 - u) * 0.55)}"/>`; }
    isi += `<path d="M${px + 34} ${yAtas} L${px + 34} ${ct - 10} L${cx - 80} ${ct - 10}" fill="none" stroke="${C.balik}" stroke-width="10"/><path d="M${px} ${yAtas} L${px} ${ct - 30} L${cx - 80} ${ct - 30}" fill="none" stroke="${mix(C.dingin, C.logamG, 0.4)}" stroke-width="10"/>`;
    return g(x, y, s, isi);
  }

  // ---------- parkir ----------
  function mobil(x, y, s, t, o = {}) {
    const w = o.warna || C.toko[0], rd = o.putar || 0, lp = o.lampu || 0, rem = o.rem || 0;
    let isi = `<ellipse cx="0" cy="2" rx="96" ry="9" fill="${C.bayang}"/>`;
    isi += `<path d="M-92 -22 q0 -26 22 -30 l26 -4 q20 -28 56 -28 q34 0 52 28 l22 6 q14 4 14 28 l0 4z" fill="${w}"/>`;
    isi += `<path d="M-36 -58 q16 -20 42 -20 q26 0 40 20z" fill="${C.kacaT}" opacity=".9"/>` + rect(-2, -78, 6, 22, w);
    isi += rect(-92, -24, 184, 8, mix(w, "#000", 0.25));
    isi += `<circle cx="84" cy="-38" r="7" fill="${mix("#FFF2C6", "#FFFFFF", lp)}"/>` + (lp > 0 ? `<path d="M88 -38 l160 -30 l0 60z" fill="#FFF2C6" opacity="${f2(0.25 * lp)}"/>` : "");
    isi += `<rect x="-94" y="-44" width="8" height="12" rx="3" fill="${mix("#9A2A2A", C.merah, rem)}"/>`;
    for (const rx of [-54, 56]) isi += `<circle cx="${rx}" cy="-12" r="20" fill="${C.karet}"/><circle cx="${rx}" cy="-12" r="9" fill="${C.logam}"/><line x1="${rx}" y1="-12" x2="${f1(rx + Math.cos(rd) * 9)}" y2="${f1(-12 + Math.sin(rd) * 9)}" stroke="${C.logamG}" stroke-width="3"/>`;
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${f2((o.arah === -1 ? -1 : 1) * s)} ${f2(s)})">${isi}</g>`;
  }
  function papanSisa(x, y, s, t, o = {}) {
    const ny = o.nyala ?? 1, sisa = o.sisa ?? 0;
    let isi = rect(-8, 0, 16, 120, C.rangka) + `<rect x="-110" y="-90" width="220" height="96" rx="12" fill="${C.karet}"/>`;
    isi += `<text x="-24" y="-24" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="58" fill="${mix("#2A4A3A", sisa > 0 ? C.hijau : C.merah, ny)}">${sisa}</text>`;
    isi += `<path d="M40 -54 l40 12 l-40 12z" fill="${mix("#2A4A3A", C.hijau, ny)}"/><rect x="34" y="-50" width="12" height="16" fill="${mix("#2A4A3A", C.hijau, ny)}"/>`;
    if (ny > 0) isi += `<rect x="-110" y="-90" width="220" height="96" rx="12" fill="${C.hijau}" opacity="${f2(0.07 * ny)}"/>`;
    return g(x, y, s, isi);
  }
  const PK = (o) => ({ n: o.lantai || 3, slot: o.slot || 8, tl: o.tinggiLantai || 170, sw: o.lebarSlot || 200 });
  const slotXY = (i, j, s = 1, o = {}) => { const { slot, tl, sw } = PK(o); return [(-slot / 2 + j + 0.5) * sw * s, -i * tl * s]; };
  function gedungParkir(x, y, s, t, o = {}) {
    const { n, slot, tl, sw } = PK(o), lb = slot * sw, L = -lb / 2, tb = o.tumbuh ?? 1;
    const isiF = typeof o.isi === "function" ? o.isi : (i, j) => (o.isi ? !!o.isi[i * slot + j] : (i * 5 + j * 3) % 4 !== 0);
    let isi = `<ellipse cx="0" cy="8" rx="${f1(lb * 0.58)}" ry="22" fill="${C.bayang}"/>` + rect(L - 140, -4, lb + 280, 10, C.jalanB);
    for (let i = 0; i < n; i++) {
      const k = halus(cl(tb * n - i)); if (k <= 0.001) continue;
      let lt = rect(L, -tl, lb, tl, "#4C5470") + rect(L - 10, -tl, lb + 20, 16, C.plat) + rect(L - 10, -6, lb + 20, 8, C.platG);
      for (let j = 0; j < slot; j++) {
        const cx = L + (j + 0.5) * sw, ada = isiF(i, j), sorot = o.sorot && o.sorot[0] === i && o.sorot[1] === j;
        lt += rect(cx - sw / 2 + 4, -4, 6, 4, C.marka) ;
        if (ada) lt += mobil(cx, -4, 0.82, t, { warna: C.toko[(i * 3 + j) % C.toko.length] });
        const warna = ada ? C.merah : C.hijau, kedip = sorot ? 0.75 + 0.25 * Math.sin(t * 8) : 1;
        lt += rect(cx - 3, -tl + 16, 6, 14, C.rangka) + `<circle cx="${f1(cx)}" cy="${-tl + 36}" r="9" fill="${warna}"/><circle cx="${f1(cx)}" cy="${-tl + 36}" r="${sorot ? 34 : 22}" fill="${warna}" opacity="${f2(0.22 * kedip)}"/>`;
        lt += `<path d="M${f1(cx - 10)} ${-tl + 44} L${f1(cx - 60)} -6 L${f1(cx + 60)} -6 L${f1(cx + 10)} ${-tl + 44}Z" fill="${warna}" opacity="${f2(0.05 * kedip)}"/>`;
      }
      isi += `<g transform="translate(0 ${-i * tl}) scale(1 ${f2(k)})" opacity="${f2(cl(k * 2))}">${lt}</g>`;
    }
    isi += rect(L - 20, -n * tl * tb, 20, n * tl * tb, C.dindingG) + rect(L + lb, -n * tl * tb, 20, n * tl * tb, C.dindingG);
    if ((o.papan ?? 1) > 0) isi += `<g opacity="${f2(o.papan ?? 1)}">${papanSisa(L - 110, -120, 0.8, t, { sisa: o.sisa ?? 0 })}</g>`;
    return g(x, y, s, isi);
  }

  // ---------- sprinkler ----------
  function sprinkler(x, y, s, t, o = {}) {
    const pn = o.panas || 0, pc = o.pecah || 0, sp = o.semprot ?? pc;
    let isi = rect(-120, -150, 240, 26, C.logamG) + rect(-26, -128, 52, 44, C.logam) + `<path d="M-30 -84 h60 l-8 18 h-44z" fill="${C.logamG}"/>`;
    // rangka & deflektor
    isi += `<path d="M-30 -70 L-40 70 M30 -70 L40 70" stroke="${C.logam}" stroke-width="12" stroke-linecap="round"/><path d="M-90 80 q90 -26 180 0 l-10 10 q-80 -18 -160 0z" fill="${C.logam}"/>`;
    // bohlam kaca + cairan merah memuai (gelembung mengecil)
    if (pc < 1) {
      const sh = (1 - pc), gt = pn > 0.85 ? Math.sin(t * 60) * 1.5 * (pn - 0.85) * 6 : 0;
      isi += `<g opacity="${f2(sh)}" transform="translate(${f1(gt)} 0)"><rect x="-17" y="-64" width="34" height="122" rx="17" fill="${C.kacaT}" opacity=".7"/><rect x="-11" y="-58" width="22" height="110" rx="11" fill="${mix("#E2452B", "#FF2A2A", pn)}"/>`;
      isi += `<ellipse cx="0" cy="${f1(-30 + pn * 10)}" rx="${f1(7 * (1 - pn * 0.95))}" ry="${f1(11 * (1 - pn * 0.95))}" fill="#FFD7D0" opacity=".9"/><rect x="-9" y="-50" width="5" height="80" rx="2" fill="#fff" opacity=".35"/>`;
      if (pn > 0.8) isi += `<path d="M-6 -20 l8 14 l-6 10 l9 16 M4 -40 l-6 12" stroke="#fff" stroke-width="2.5" fill="none" opacity="${f2((pn - 0.8) * 5)}"/>`;
      isi += `</g>`;
    }
    // serpih kaca jatuh
    if (pc > 0) for (let k = 0; k < 9; k++) { const u = cl(pc * 1.4 - k * 0.03), a = (k / 9) * Math.PI * 2; isi += `<path d="M0 0 l8 -4 l-3 10z" fill="${C.kacaT}" transform="translate(${f1(Math.cos(a) * 90 * u)} ${f1(-10 + u * u * 420 + Math.sin(a) * 30 * u)}) rotate(${f1(u * 500 + k * 40)})" opacity="${f2(1 - u * 0.8)}"/>`; }
    // semburan air (kerucut payung dari deflektor)
    if (sp > 0) {
      const r = acak(9); isi += `<path d="M-60 86 L-${f1(260 * sp)} ${f1(86 + 420 * sp)} L${f1(260 * sp)} ${f1(86 + 420 * sp)} L60 86Z" fill="${C.air}" opacity="${f2(0.18 * sp)}"/>`;
      for (let k = 0; k < 40; k++) { const ang = lerp(-1.1, 1.1, r()), per = 0.5 + r() * 0.3, u = ((t + r()) % per) / per, d = u * 440 * sp; isi += `<ellipse cx="${f1(Math.sin(ang) * d)}" cy="${f1(86 + Math.cos(ang) * d)}" rx="3" ry="7" fill="${C.airT}" opacity="${f2(sp * (1 - u) * 0.9)}" transform="rotate(${f1(-ang * 57)} ${f1(Math.sin(ang) * d)} ${f1(86 + Math.cos(ang) * d)})"/>`; }
    }
    return g(x, y, s, isi);
  }
  function api(x, y, s, t, o = {}) {
    const k = (o.k ?? 1) * (1 - (o.padam || 0)); if (k <= 0.01) return o.padam ? asap(x, y, s, t, o.padam * 0.8) : "";
    const lidah = (w, h, ph, warna) => { const f = Math.sin(t * 9 + ph) * 0.12 + Math.sin(t * 14.3 + ph * 2) * 0.06; return `<path d="M${-w} 0 C${-w} ${f1(-h * 0.5)} ${f1(-w * 0.2 + f * 60)} ${f1(-h * 0.7)} ${f1(f * 50)} ${f1(-h * (1 + f))} C${f1(w * 0.3 + f * 40)} ${f1(-h * 0.6)} ${w} ${f1(-h * 0.45)} ${w} 0Z" fill="${warna}"/>`; };
    let isi = `<ellipse cx="0" cy="0" rx="${f1(90 * k)}" ry="14" fill="${C.api}" opacity=".3"/>`;
    isi += lidah(70 * k, 190 * k, 0, C.apiM) + lidah(52 * k, 150 * k, 1.7, C.api) + lidah(30 * k, 96 * k, 3.1, C.apiT);
    return (o.padam ? asap(x, y, s, t, o.padam) : "") + g(x, y, s, isi);
  }
  function asap(x, y, s, t, k) {
    if (k <= 0) return ""; let isi = "";
    for (let i = 0; i < 6; i++) { const u = (t * 0.4 + i / 6) % 1; isi += `<circle cx="${f1(Math.sin(i * 1.9 + t * 0.7) * 30)}" cy="${f1(-60 - u * 300)}" r="${f1(30 + u * 60)}" fill="${C.asap}" opacity="${f2(k * (1 - u) * 0.45)}"/>`; }
    return g(x, y, s, isi);
  }
  function barisSprinkler(x0, x1, y, s, t, o = {}) {
    const n = o.n || 6, ax = o.apiX ?? (x0 + x1) / 2, pn = o.panas || 0; let out = rect(x0 - 40, y - 150 * s * 0.4, x1 - x0 + 80, 26 * s * 0.4, C.logamG);
    for (let i = 0; i < n; i++) {
      const xx = lerp(x0, x1, n === 1 ? 0.5 : i / (n - 1)), jarak = n > 1 ? (x1 - x0) / (n - 1) : 400;
      const lokal = pn * cl(1 - Math.abs(xx - ax) / jarak);  // panas lokal: hanya kepala terdekat (≤ ½ jarak) yang melewati ambang
      const pc = cl((lokal - 0.45) / 0.1);
      out += sprinkler(xx, y, s * 0.4, t, { panas: cl(lokal / 0.45), pecah: pc, semprot: halus(pc) });
    }
    return out;
  }

  // ---------- listrik darurat ----------
  function genset(x, y, s, t, o = {}) {
    const ny = o.nyala || 0, gt = ny * (Math.sin(t * 47) * 1.6 + Math.sin(t * 31) * 1.0);
    let isi = `<ellipse cx="0" cy="6" rx="250" ry="18" fill="${C.bayang}"/>` + rect(-230, -14, 460, 16, C.rangka);
    let b = `<rect x="-210" y="-210" width="420" height="196" rx="14" fill="${C.teal}"/>` + rect(-210, -210, 420, 30, mix(C.teal, "#fff", 0.15));
    for (let k = 0; k < 9; k++) b += rect(-180 + k * 18, -160, 9, 110, mix(C.teal, "#000", 0.3));
    b += `<rect x="40" y="-170" width="140" height="120" rx="8" fill="${mix(C.teal, "#000", 0.35)}"/>` + kipas(110, -110, 48, t, { laju: ny * 3 });
    b += rect(150, -270, 22, 60, C.logamG) + `<circle cx="-150" cy="-190" r="8" fill="${mix("#3A4A3A", C.hijau, ny)}"/>` + (ny > 0 ? `<circle cx="-150" cy="-190" r="20" fill="${C.hijau}" opacity="${f2(0.3 * ny)}"/>` : "");
    for (let k = 0; k < 4 && ny > 0; k++) { const u = (t * 0.9 + k * 0.25) % 1; b += `<circle cx="${f1(161 + Math.sin(k + t * 3) * 8)}" cy="${f1(-280 - u * 120)}" r="${f1(10 + u * 26)}" fill="${C.asap}" opacity="${f2(ny * (1 - u) * 0.5)}"/>`; }
    isi += `<g transform="translate(${f1(gt * 0.6)} ${f1(Math.abs(gt) * -0.5)})">${b}</g>`;
    return g(x, y, s, isi);
  }
  function panelATS(x, y, s, t, o = {}) {
    const pd = halus(o.pindah || 0), pln = o.pln ?? 1 - pd;
    let isi = `<rect x="-90" y="-300" width="180" height="300" rx="10" fill="${C.logam}"/>` + rect(-76, -286, 152, 272, C.logamT);
    const lampu = (cx, cy, k, w) => `<circle cx="${cx}" cy="${cy}" r="14" fill="${mix("#555a66", w, k)}"/>` + (k > 0 ? `<circle cx="${cx}" cy="${cy}" r="30" fill="${w}" opacity="${f2(0.3 * k)}"/>` : "");
    isi += lampu(-40, -250, pln, C.kuning) + lampu(40, -250, pd, C.hijau);
    // ikon sumber tanpa huruf: tiang listrik (kiri) & mesin (kanan)
    isi += `<circle cx="0" cy="-130" r="44" fill="${C.logamG}"/><g transform="translate(0 -130) rotate(${f1(-50 + 100 * pd)})"><rect x="-8" y="-62" width="16" height="62" rx="8" fill="${C.merah}"/><circle cx="0" cy="-62" r="13" fill="${C.merahG}"/></g>`;
    isi += rect(-60, -60, 120, 30, C.karet, 'rx="6"');
    return g(x, y, s, isi);
  }
  function lampuDarurat(x, y, s, t, o = {}) {
    const ny = o.nyala || 0;
    let isi = "";
    if (ny > 0) isi += `<path d="M-40 10 L-260 520 L-20 520 Z" fill="#FFF6D0" opacity="${f2(0.16 * ny)}"/><path d="M40 10 L20 520 L260 520 Z" fill="#FFF6D0" opacity="${f2(0.16 * ny)}"/>`;
    isi += `<rect x="-70" y="-40" width="140" height="44" rx="8" fill="${C.krem}"/>` + `<circle cx="0" cy="-18" r="5" fill="${mix("#7a2a2a", C.merah, Math.max(0.3, ny))}"/>`;
    for (const sx of [-1, 1]) isi += `<g transform="translate(${sx * 52} 6) rotate(${sx * 25})"><rect x="-20" y="-8" width="40" height="28" rx="6" fill="${C.logamT}"/><ellipse cx="0" cy="20" rx="16" ry="6" fill="${mix("#B8B0A0", "#FFF6C8", ny)}"/></g>`;
    return g(x, y, s, isi);
  }
  function kabelAlir(titik, t, o = {}) {
    const k = o.k ?? 1, w = o.warna || C.kuning, pts = titik.map((p) => `${f1(p[0])},${f1(p[1])}`).join(" ");
    return `<polyline points="${pts}" fill="none" stroke="${C.karet}" stroke-width="${o.lebar || 10}" stroke-linejoin="round" stroke-linecap="round"/>` + (k > 0 ? `<polyline points="${pts}" fill="none" stroke="${w}" stroke-width="${f1((o.lebar || 10) * 0.5)}" stroke-dasharray="16 18" stroke-dashoffset="${f1(-t * 160)}" stroke-linecap="round" opacity="${f2(k)}"/>` : "");
  }
  const gelapPLN = (w, h, k) => (k <= 0 ? "" : `<rect width="${w}" height="${h}" fill="${C.gelap}" opacity="${f2(0.78 * k)}"/>`);

  // ---------- denah lantai (tampak atas) ----------
  function denahLantai(x, y, s, t, o = {}) {
    const W = 1500, H = 600, jl = o.jalur ?? 0, tr = o.terang ?? 1, so = o.sorot || null;
    let isi = `<rect x="${-W / 2 - 20}" y="${-H / 2 - 20}" width="${W + 40}" height="${H + 40}" rx="24" fill="${C.dindingG}"/>` + rect(-W / 2, -H / 2, W, H, C.dinding);
    isi += rect(-W / 2, -60, W, 120, mix(C.dinding, "#fff", 0.4));
    const nt = 6, tw = (W - 420) / nt, x0 = -W / 2 + 120;
    // jalur pengunjung (dari pintu kiri → ujung kanan)
    const px = lerp(-W / 2 + 40, W / 2 - 260, halus(jl)), py = Math.sin(jl * 18) * 18;
    for (let r = 0; r < 2; r++) for (let j = 0; j < nt; j++) {
      const tx = x0 + j * tw, ty = r ? 80 : -H / 2 + 10, nyala = cl((px - tx) / 60) * tr, w = C.toko[(j * 2 + r) % C.toko.length];
      isi += `<rect x="${f1(tx + 6)}" y="${f1(ty)}" width="${f1(tw - 12)}" height="${H / 2 - 90}" rx="10" fill="${mix(mix(w, C.dinding, 0.55), w, nyala)}"/>`;
      if (nyala > 0) isi += `<rect x="${f1(tx + 6)}" y="${f1(ty)}" width="${f1(tw - 12)}" height="${H / 2 - 90}" rx="10" fill="#fff" opacity="${f2(0.15 * Math.sin(Math.PI * nyala))}"/>`;
    }
    // eskalator di tengah (dua pita silang)
    const sE = so === "eskalator" ? 1 : 0;
    isi += `<g transform="translate(${f1(x0 + tw * 3 - 6)} 0)"><rect x="-70" y="-20" width="140" height="40" rx="8" fill="${mix(C.tangga, C.kuning, sE)}" transform="rotate(-12)"/><rect x="-70" y="-20" width="140" height="40" rx="8" fill="${mix(C.tanggaT, C.kuning, sE * 0.7)}" transform="rotate(12)" opacity=".9"/></g>`;
    // ujung kanan: food court (meja bundar) & toilet (piktogram)
    const xF = W / 2 - 230, sF = so === "foodcourt" ? 1 : 0, sT = so === "toilet" ? 1 : 0;
    isi += `<rect x="${xF}" y="${-H / 2 + 10}" width="220" height="${H / 2 - 30}" rx="14" fill="${mix("#F8D9A8", C.kuning, sF)}"/>`;
    for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) isi += `<circle cx="${xF + 60 + a * 100}" cy="${-H / 2 + 70 + b * 110}" r="26" fill="${mix("#E3B97E", "#fff", 0.3)}"/>`;
    isi += `<rect x="${xF}" y="40" width="220" height="${H / 2 - 50}" rx="14" fill="${mix("#CFE7F0", C.dingin, sT)}"/>`;
    for (const [dx, wr] of [[70, C.dingin], [150, C.toko[4]]]) isi += `<circle cx="${xF + dx}" cy="120" r="14" fill="${wr}"/><path d="M${xF + dx - 18} ${dx === 150 ? 180 : 180} L${xF + dx} 138 L${xF + dx + 18} 180z" fill="${wr}"/>`;
    const sor = (sF ? `<rect x="${xF - 8}" y="${-H / 2 + 2}" width="236" height="${H / 2 - 14}" rx="18" fill="none" stroke="${C.kuning}" stroke-width="8" opacity="${f2(0.6 + 0.4 * Math.sin(t * 5))}"/>` : "") + (sT ? `<rect x="${xF - 8}" y="32" width="236" height="${H / 2 - 34}" rx="18" fill="none" stroke="${C.kuning}" stroke-width="8" opacity="${f2(0.6 + 0.4 * Math.sin(t * 5))}"/>` : "");
    isi += sor;
    // pintu masuk kiri
    isi += rect(-W / 2 - 20, -70, 40, 140, C.kaca) + `<path d="M${-W / 2 - 80} 0 l40 -22 v44z" fill="${C.teal}"/>`;
    // jejak & pengunjung
    if (jl > 0) {
      isi += `<path d="M${-W / 2 + 40} 0 L${f1(px)} ${f1(py * 0)}" stroke="${C.kuning}" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round" stroke-dashoffset="${f1(-t * 40)}"/>`;
      isi += `<circle cx="${f1(px)}" cy="${f1(py)}" r="22" fill="${C.toko[3]}"/><circle cx="${f1(px)}" cy="${f1(py)}" r="9" fill="${C.kulit[1]}"/>`;
    }
    return g(x, y, s, isi);
  }
  function tandaKeluar(x, y, s, t, o = {}) {
    const ny = o.nyala ?? 1;
    let isi = `<rect x="-80" y="-44" width="160" height="88" rx="10" fill="${mix(C.hijauG, C.hijau, ny * 0.6)}"/>` + (ny > 0 ? `<rect x="-96" y="-60" width="192" height="120" rx="20" fill="${C.hijau}" opacity="${f2(0.18 * ny)}"/>` : "");
    isi += `<rect x="16" y="-32" width="44" height="64" fill="#fff" opacity=".9"/><rect x="22" y="-26" width="32" height="58" fill="${C.hijauG}"/>`;
    isi += `<circle cx="-22" cy="-24" r="9" fill="#fff"/><path d="M-26 -14 l-12 20 l14 4 l-8 22 M-26 -12 l14 12 l12 -6 M-30 -4 l-20 8" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`;
    return g(x, y, s, isi);
  }
  function tanggaDarurat(x, y, s, t, o = {}) {
    const n = o.lantai || 4, tl = 170, w = 380, turun = o.turun ?? 1;
    let isi = rect(-w / 2 - 20, -n * tl - 20, w + 40, n * tl + 40, C.dindingG) + rect(-w / 2, -n * tl, w, n * tl, mix(C.dinding, "#fff", 0.2));
    for (let i = 0; i < n; i++) {
      const y0 = -i * tl, kiri = i % 2 === 0;
      const p = kiri ? `M${-w / 2 + 20} ${y0} L${w / 2 - 70} ${y0 - tl / 2} L${w / 2 - 20} ${y0 - tl / 2}` : `M${w / 2 - 20} ${y0} L${-w / 2 + 70} ${y0 - tl / 2} L${-w / 2 + 20} ${y0 - tl / 2}`;
      const p2 = kiri ? `M${w / 2 - 20} ${y0 - tl / 2} L${-w / 2 + 70} ${y0 - tl} L${-w / 2 + 20} ${y0 - tl}` : `M${-w / 2 + 20} ${y0 - tl / 2} L${w / 2 - 70} ${y0 - tl} L${w / 2 - 20} ${y0 - tl}`;
      isi += `<path d="${p}" stroke="${C.tangga}" stroke-width="16" fill="none" stroke-linejoin="round"/><path d="${p2}" stroke="${C.tanggaT}" stroke-width="16" fill="none" stroke-linejoin="round"/>`;
      isi += rect(-w / 2 - 20, y0 - tl - 4, 26, 110, mix(C.toko[1], "#fff", 0.2)) + tandaKeluar(-w / 2 + 50, y0 - tl + 40, 0.34, t, { nyala: 1 });
    }
    // orang turun berurutan
    for (let k = 0; k < 4 && turun > 0; k++) {
      const u = ((t * 0.12 * turun + k * 0.25) % 1), lantaiF = (1 - u) * n, i = Math.floor(lantaiF), fr = lantaiF - i, y0 = -i * tl;
      const kiri = i % 2 === 0, setengah = fr > 0.5, q = setengah ? (fr - 0.5) * 2 : fr * 2;
      let xx, yy;
      if (!setengah) { xx = kiri ? lerp(-w / 2 + 20, w / 2 - 70, q) : lerp(w / 2 - 20, -w / 2 + 70, q); yy = lerp(y0, y0 - tl / 2, q); }
      else { xx = kiri ? lerp(w / 2 - 20, -w / 2 + 70, q) : lerp(-w / 2 + 20, w / 2 - 70, q); yy = lerp(y0 - tl / 2, y0 - tl, q); }
      isi += pengunjung(xx, yy - 6, 0.55, t, { warna: k + 1, jalan: 1, arah: (setengah ? !kiri : kiri) ? -1 : 1 });
    }
    return g(x, y, s, isi);
  }

  root.MAL = { C, mix, langitKota, hujan, riak, pengunjung, kerumunan, lapakHujan, gedungMal, lantaiY, eskalator, jalurZigzag, acSentral, kipas, gelombangPanas, hembus,
    gedungParkir, slotXY, mobil, papanSisa, sprinkler, barisSprinkler, api, asap, genset, panelATS, lampuDarurat, kabelAlir, gelapPLN, denahLantai, tandaKeluar, tanggaDarurat };
})(typeof window !== "undefined" ? window : globalThis);
