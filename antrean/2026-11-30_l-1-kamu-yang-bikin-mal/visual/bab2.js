/* bab2.js — BAB 2: LANTAI ATAS SEPI → ESKALATOR (penampang: rantai anak tangga muter lewat perut) → JALUR ZIG-ZAG LEWAT TOKO (1:30–2:47). Pemilik: Kiki.
 * Semua waktu = penanda kata dari audio/waktu_kata.json (kt("kata", perkiraan)). f(T,u) memakai T global. Helper di dalam IIFE. */
(() => {
  // kamera "napas": dorong pelan terus-menerus (hanya zoom-in 0-10%) supaya layar tidak monoton > 3 dtk (cek_mulus)
  const KP = Object.assign({}, window.KP, { jalur: (T, a, s) => { const v = window.KP.jalur(T, a, s); v.z = (v.z ?? 1) * (1.05 + 0.05 * Math.sin(T * 1.1)); return v; } });
  const NB = 2, C = M.C, mix = M.mix;
  const norm = (s) => s.toLowerCase().replace(/[^a-z0-9\-]/g, "");
  const kt = (w, kira) => { const n = norm(w); let b = null; for (const q of W.kata) if (norm(q.kata) === n && (!b || Math.abs(q.m - kira) < Math.abs(b.m - kira))) b = q; return b && Math.abs(b.m - kira) < 2.5 ? b.m : kira; };
  const relU = (o, abs) => Object.defineProperty(o, "u", { get: () => abs - babA(NB), enumerable: true });
  const f1 = (v) => Math.round(v * 10) / 10, f3 = (v) => v.toFixed(3);
  const R = (x, y, w, h, fill, ex = "") => `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(Math.max(0, w))}" height="${f1(Math.max(0, h))}" fill="${fill}" ${ex}/>`;
  const G = (x, y, s, isi, rot = 0) => `<g transform="translate(${f1(x)} ${f1(y)})${rot ? ` rotate(${f1(rot)})` : ""} scale(${(+s).toFixed(4)})">${isi}</g>`;
  const OP = (v, isi) => (v <= 0.002 ? "" : `<g opacity="${f3(Math.min(1, v))}">${isi}</g>`);
  const nk = (T, a, d = 0.45) => halus(lin(T, a, a + d));
  const kd = (T, a, b, d = 0.35) => nk(T, a, d) * (1 - nk(T, b - d, d));
  const dunia = (s, w = 5200, h = 3400) => `<svg width="${w}" height="${h}" style="position:absolute;left:-1600px;top:-1200px;overflow:visible"><g transform="translate(1600 1200)">${s}</g></svg>`;
  const HELM = `<path d="M86 150 Q84 56 200 52 Q316 56 314 150 Z" fill="#F28C28" stroke="#1E1E1E" stroke-width="6" stroke-linejoin="round"/><path d="M182 56 Q200 52 218 56 L216 140 L184 140 Z" fill="#FFB866"/><path d="M64 146 Q200 124 336 146 L334 164 Q200 144 66 164 Z" fill="#D9700F" stroke="#1E1E1E" stroke-width="6" stroke-linejoin="round"/>`;
  function pakaiHelm(html) {
    const m = html.match(/<g transform="rotate\([-\d.]+ 204 84\)">/); if (!m) return html;
    const b = html.indexOf('<path d="M88 190', m.index); if (b < 0) return html;
    const jambul = html.slice(m.index, b), tanda = 'opacity=".8"/>', hl = html.indexOf(tanda, b); if (hl < 0) return html;
    return html.slice(0, hl + tanda.length) + HELM + jambul + html.slice(hl + tanda.length);
  }
  const animasi = (t0, kunci) => {
    const f = tebeAnimasi(kunci.map((q) => ({ ...q, t: q.t - t0, bicara: q.bicara && q.bicara.map((v) => v - t0), jalan: q.jalan && q.jalan.map((v) => v - t0) })));
    return (T) => f(Math.max(0, T - t0));
  };
  const tebe = (p, x, y, h, o = {}) => pakaiHelm(KP.tebe(p, x, y, h, o));
  const SEPATU = (w) => `<path d="M-50 22 L-46 -18 Q-30 -22 -20 -10 Q0 4 30 4 Q50 6 52 22 Z" fill="${w}"/><rect x="-52" y="20" width="106" height="10" rx="5" fill="#FFF4DC"/><path d="M-26 -8 l8 10 M-14 -2 l8 10" stroke="#FFF4DC" stroke-width="4" stroke-linecap="round"/>`;

  const t = {
    orang: kt("Orang", 91.5), tangga: kt("tangga,", 93.22), balik: kt("balik", 94.06), lantai5: kt("Lantai", 95.18), yang: kt("Yang", 97.26), bengong: kt("bengong.", 98.74),
    jadi: kt("Jadi", 99.82), jalan: kt("jalan", 101.5), orang2: kt("Orang", 102.62), ini: kt("Ini", 105.9), esk: kt("eskalator.", 106.78), berarti: kt("Berarti", 107.92), dong: kt("dong!", 110.48),
    kalau: kt("Kalau", 111.15), banjir: kt("kebanjiran", 112.59), aslinya: kt("Aslinya,", 114.59), disambung: kt("disambung", 116.19), rantai: kt("rantai", 117.71), di: kt("Di", 118.83),
    roda: kt("roda", 120.43), rel: kt("rel.", 121.87), sampai: kt("Sampai", 122.43), rata: kt("rata,", 124.55), belok: kt("belok", 125.63), dia: kt("Dia", 126.67), muter: kt("Muter", 128.91),
    nggak: kt("Nggak", 131.23), anak: kt("Anak", 132.91), gudangnya: kt("Gudangnya", 134.83), tapi: kt("Tapi", 137.47), turun: kt("turun", 139.71), dua: kt("dua,", 143.55), tiga: kt("tiga,", 144.15),
    empat: kt("empat", 144.79), jadi2: kt("Jadi", 146.83), nyeberang: kt("nyeberang", 149.47), turun2: kt("Turun", 151.07), bukan: kt("Bukan", 154.75), biar: kt("Biar", 156.19), pantesan: kt("Pantesan!", 158.43),
    pernah: kt("Pernah", 159.55), sepatu: kt("sepatu?", 162.15), oke: kt("Oke,", 163.07), ramai: kt("ramai.", 164.79), tapi2: kt("Tapi", 165.47), gerah: kt("gerah.", 167.63),
  };
  const A0 = 90; // awal bab 2 (bab1 adegan terakhir memakai mal & kamera yang sama → silang tanpa terasa)

  // ================= ADEGAN 1: lantai atas sepi (90 – 99,8) =================
  const MX = 960, MY = 1000, MS = 0.95; // mal sama dengan bab 1
  function tanggaBiasa() { // tangga biasa di sisi kanan, zig-zag per lantai (koordinat lokal mal)
    let s = "";
    for (let i = 0; i < 5; i++) { const kiri = i % 2 === 0, y0 = -i * 150; for (let k = 0; k < 8; k++) { const x = kiri ? 470 + k * 26 : 690 - k * 26 - 26; s += R(x, y0 - (k + 1) * 18.75, 26, (k + 1) * 18.75, k % 2 ? "#B9C1CE" : "#A9B1C0"); } }
    return s;
  }
  const tebe1 = animasi(A0, [{ t: A0, pose: "sedih" }, { t: t.yang, pose: "sedih" }, { t: t.yang + 0.9, pose: "bingung" }, { t: t.bengong - 0.1, pose: "sedih" }]);
  function adegan1(T) {
    const c = KP.jalur(T, { cx: 960, cy: 470, z: 1.2 }, [[A0 + 0.6, t.orang + 0.6, { cx: 1290, cy: 880, z: 2.0 }], [t.lantai5 - 0.4, t.lantai5 + 0.6, { cx: 960, cy: 400, z: 1.5 }], [t.yang - 0.3, t.yang + 0.6, { cx: 730, cy: 385, z: 2.5 }]]);
    let isi = M.gedungMal(0, 0, 1, T, { lantai: 5, maks: 5, penampang: 1, ramai: 0.5, sepiAtas: 1 }) + tanggaBiasa();
    // pengunjung: masuk → lihat tangga → balik badan
    const maju = lerp(-640, 430, halus(lin(T, A0 + 0.3, t.tangga - 0.1))), x = T < t.balik ? maju : lerp(430, -420, halus(lin(T, t.balik + 0.1, t.lantai5 + 0.4)));
    isi += M.pengunjung(x, -6, 0.9, T, { warna: 3, jalan: T < t.tangga - 0.1 ? 1 : T > t.balik + 0.1 ? 1 : 0, arah: T < t.balik ? 1 : -1, tas: true });
    const tg = kd(T, t.tangga - 0.1, t.balik + 0.3, 0.2);
    if (tg > 0) isi += G(x, -150, tg, `<circle r="24" fill="#FFF4DC"/><text x="0" y="12" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="34" fill="#E8603C">?</text>`);
    // debu/daun bergulir di lantai 5
    const ud = lin(T, t.lantai5, t.lantai5 + 3.5); if (ud > 0 && ud < 1) isi += G(lerp(600, -600, ud), -606 - Math.abs(Math.sin(ud * 14)) * 10, 1, `<circle r="12" fill="none" stroke="#B5864F" stroke-width="3"/><circle r="6" fill="none" stroke="#B5864F" stroke-width="2"/>`, ud * 1400);
    // titik-titik bengong
    const bg = nk(T, t.bengong - 0.4, 0.3);
    let w = R(-1200, 1000, 4400, 1400, C.jalan) + G(MX, MY, MS, isi);
    const tx = MX + MS * -266, ty = MY + MS * -606;
    if (bg > 0) for (let i = 0; i < 3; i++) w += `<circle cx="${f1(tx + 40 + i * 14)}" cy="${f1(ty - 130 - i * 6)}" r="${f1(4 * nk(T, t.bengong - 0.4 + i * 0.25, 0.2))}" fill="#FFF4DC"/>`;
    return svg(M.langitKota(1920, 1080, T, { senja: 0.35 })) + KP.kamera(dunia(w) + tebe(tebe1(T), tx, ty, 112, {}), c);
  }

  // ================= ESKALATOR BESAR (99,8 – 118,7 & 122,3 – 137,4) =================
  const EX = 500, EY = 900, NAIK = 380, DATAR = 90, DALAM = 70, LAJU = 3, V = LAJU * 40;
  const P = [[0, 0], [DATAR, 0], [DATAR + NAIK * 1.73, -NAIK], [2 * DATAR + NAIK * 1.73, -NAIK], [2 * DATAR + NAIK * 1.73 + 22, -NAIK + DALAM / 2], [2 * DATAR + NAIK * 1.73, -NAIK + DALAM], [DATAR + NAIK * 1.73, -NAIK + DALAM], [DATAR, DALAM], [0, DALAM], [-22, DALAM / 2], [0, 0]];
  const CUM = [0]; for (let i = 1; i < P.length; i++) CUM.push(CUM[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
  const TOTAL = CUM[CUM.length - 1], NSTEP = Math.floor(TOTAL / 40), X1 = 2 * DATAR + NAIK * 1.73;
  const at = (d) => { d = ((d % TOTAL) + TOTAL) % TOTAL; let i = 1; while (CUM[i] < d) i++; const k = (d - CUM[i - 1]) / (CUM[i] - CUM[i - 1]); return { x: lerp(P[i - 1][0], P[i][0], k), y: lerp(P[i - 1][1], P[i][1], k), seg: i - 1 }; };
  const RA = t.jalan - 0.2, RD = 0.7, Fint = (x) => x * x * x * x * (x * x - 3 * x + 2.5);
  const tEsk = (T) => RD * Fint(cl((T - RA) / RD)) + Math.max(0, T - RA - RD);   // waktu-mesin: diam → mulai jalan halus
  const geserM = (T) => V * tEsk(T);
  const dm0 = (() => { let r = (((CUM[2] - geserM(t.sampai + 1.4)) % TOTAL) + TOTAL) % TOTAL; r = Math.round(r / 40) * 40; return r >= NSTEP * 40 ? r - 40 : r; })();
  const posMarker = (T) => at(dm0 + geserM(T));
  const tebeE = animasi(t.jadi - 0.3, [
    { t: t.jadi - 0.3, pose: "menarikTuas" }, { t: t.jalan - 0.6, pose: "semangat" }, { t: t.jalan - 0.2, pose: "netral", jalan: [t.jalan - 0.4, t.jalan + 0.15] }, { t: t.orang2, pose: "bangga" },
    { t: t.ini, pose: "sorak", tanda: "!", loncat: true }, { t: t.berarti + 0.4, pose: "penasaran" }, { t: t.kalau, pose: "curiga", bicara: [t.kalau, t.kalau + 2.8] }, { t: t.aslinya, pose: "menjelaskan" },
    { t: t.muter, pose: "menghitung" }, { t: t.nggak, pose: "menjelaskan", bicara: [t.nggak, t.nggak + 0.9] }, { t: t.gudangnya, pose: "tertawa", bicara: [t.gudangnya, t.gudangnya + 1.7] },
  ]);
  const nadiaE = KP.nadiaAnimasi([{ t: 0, ekspresi: "yakin", bicara: [t.berarti, t.dong + 0.5] }, { t: t.aslinya + 0.1, ekspresi: "kaget" }, { t: t.muter, ekspresi: "paham" }, { t: t.gudangnya + 0.2, ekspresi: "malu" }]);
  function gudang(T, banjir) { // isi gelembung pikiran Nadia: gudang penuh anak tangga
    let s = `<path d="M-120 60 L-120 -40 L0 -100 L120 -40 L120 60 Z" fill="#C9AE8C"/><rect x="-46" y="0" width="92" height="60" fill="#5A4A3E"/>`;
    const n = 6 + Math.floor(banjir * 14);
    for (let i = 0; i < n; i++) { const r = i % 6, k = Math.floor(i / 6), x = -90 + r * 36 + (k % 2) * 14, y = 40 - k * 22; const keluar = banjir > 0.4 && i >= 12 ? (i - 12) * 22 * banjir : 0; s += G(x + keluar * 0.6, y + keluar * 0.5 + (keluar ? 10 : 0), 1, `<rect x="-16" y="-8" width="32" height="14" fill="${C.tangga}"/><rect x="-16" y="-8" width="32" height="4" fill="${C.kuning}"/>`, keluar ? 20 : 0); }
    return s;
  }
  function rantaiSepeda(T) {
    let s = `<rect x="-200" y="-115" width="400" height="230" rx="24" fill="#1D2752" opacity=".92"/><rect x="-200" y="-115" width="400" height="230" rx="24" fill="none" stroke="${C.kuning}" stroke-width="5"/>`;
    const a = -100, b = 100, r1 = 56, r2 = 32, gs = T * 140;
    s += `<path d="M${a} ${-r1} L${b} ${-r2} A${r2} ${r2} 0 0 1 ${b} ${r2} L${a} ${r1} A${r1} ${r1} 0 0 1 ${a} ${-r1}Z" fill="none" stroke="#9AA3B6" stroke-width="12" stroke-dasharray="12 6" stroke-dashoffset="${f1(-gs)}"/>`;
    s += `<circle cx="${a}" cy="0" r="${r1 - 12}" fill="${C.logamG}"/><circle cx="${b}" cy="0" r="${r2 - 10}" fill="${C.logamG}"/><circle cx="${a}" cy="0" r="10" fill="${C.logamT}"/><circle cx="${b}" cy="0" r="7" fill="${C.logamT}"/>`;
    return s;
  }
  function eskalatorBesar(T) {
    const muncul = nk(T, t.jadi - 0.1, 0.8), pen = nk(T, t.aslinya, 0.8);
    // kamera
    let c = KP.jalur(T, { cx: 960, cy: 620, z: 1.0 }, [
      [t.orang2 - 0.2, t.ini, { cx: 900, cy: 600, z: 1.12 }], [t.berarti - 0.4, t.berarti + 0.5, { cx: 1100, cy: 580, z: 1.0 }], [t.aslinya, t.aslinya + 0.8, { cx: 920, cy: 640, z: 1.08 }],
      [t.rantai - 0.3, t.rantai + 0.4, { cx: 900, cy: 600, z: 1.0 }], [t.muter - 0.2, t.muter + 0.9, { cx: 960, cy: 600, z: 1.0 }], [t.nggak - 0.2, t.nggak + 0.6, { cx: 1100, cy: 600, z: 1.02 }],
    ]);
    const ikut = nk(T, t.sampai - 0.3, 0.8) * (1 - nk(T, t.muter - 0.3, 0.9));
    if (ikut > 0) { const p = posMarker(T); c = { cx: lerp(c.cx, EX + p.x, ikut), cy: lerp(c.cy, EY + p.y - 30, ikut), z: lerp(c.z, 1.75, ikut) }; }
    // set: dalam mal, lantai atas di kanan
    let w = R(-1200, -600, 4400, 2200, "#E9D8BE") + R(-1200, 900, 4400, 1400, "#CDB79A") + R(-1200, 900, 4400, 14, C.platG);
    for (let j = 0; j < 5; j++) w += G(-260 + j * 280, 900, 0.62, `<rect x="-200" y="-260" width="400" height="260" fill="${mix("#FFF3D6", C.toko[j], 0.3)}"/><path d="M-210 -270 h420 v26 h-420z" fill="${C.toko[j]}"/>`);
    w += R(EX + X1 - 10, EY - NAIK - 4, 2400, 40, C.plat) + R(EX + X1 - 10, EY - NAIK + 36, 2400, 8, C.platG);
    for (let j = 0; j < 3; j++) w += G(EX + X1 + 300 + j * 340, EY - NAIK, 0.5, `<rect x="-260" y="-300" width="520" height="300" fill="${mix("#FFF3D6", C.toko[j + 3], 0.3)}"/><path d="M-270 -310 h540 v30 h-540z" fill="${C.toko[j + 3]}"/>`);
    const tE = tEsk(T) * 1;
    const esk = M.eskalator(EX, EY, 1, tE, { naik: NAIK, datar: DATAR, laju: LAJU, penampang: pen, orang: nk(T, t.orang2 - 0.2, 0.5) * (1 - nk(T, t.di - 0.5, 0.5)) });
    w += `<g transform="translate(0 ${f1((1 - muncul) * 80)})" opacity="${f3(muncul)}">${esk}</g>`;
    // rantai disorot (disambung satu-satu)
    const sr = kd(T, t.disambung - 0.6, t.di + 0.2, 0.3) + kd(T, t.muter - 0.1, t.nggak + 0.6, 0.4) * 0.8;
    if (sr > 0) w += G(EX, EY, 1, `<polyline points="${P.map((p) => `${f1(p[0])},${f1(p[1] + 8)}`).join(" ")}" fill="none" stroke="${C.kuning}" stroke-width="12" stroke-dasharray="26 14" stroke-dashoffset="${f1(-geserM(T))}" opacity="${f3(Math.min(1, sr) * 0.85)}"/>`);
    // penanda satu anak tangga (dari atas, belok ke bawah, balik lewat perut)
    const mk = kd(T, t.sampai - 0.2, t.anak + 1.2, 0.4);
    if (mk > 0) { const p = posMarker(T); w += G(EX + p.x, EY + p.y, 1, `<rect x="-30" y="-34" width="60" height="44" rx="10" fill="none" stroke="#FF4D8A" stroke-width="7" opacity="${f3(mk)}"/><circle cx="0" cy="-12" r="${f1(46 + 6 * Math.sin(T * 7))}" fill="#FF4D8A" opacity="${f3(mk * 0.18)}"/>`); }
    // Tebe: pasang → naik eskalator → turun di lantai atas
    const dT = 40 + geserM(T), naik = T > RA - 0.1;
    let tx, ty;
    if (!naik) { tx = lerp(240, EX + 40, halus(lin(T, RA - 0.5, RA - 0.1))); ty = EY - 6; }
    else if (dT < CUM[3] - 30) { const p = at(dT); tx = EX + p.x; ty = EY + p.y - (p.seg === 1 ? 20 : 8); }
    else { const lebih = dT - (CUM[3] - 30); tx = EX + X1 - 30 + Math.min(150, lebih * 0.8); ty = EY - NAIK - 4; }
    const tk = tebe(tebeE(T), tx, ty, 210, { cermin: T > t.berarti + 0.4 && T < t.muter ? 0 : 0 });
    // Nadia + gelembung pikiran
    const dn = KP.masuk(T, t.berarti - 0.45, null, { dari: "kanan", jarak: 600 });
    let nd = "";
    if (dn.op > 0.01) {
      const nx = 1640, ny = 1000, nh = 300;
      const bub = halus(lin(T, t.berarti + 0.5, t.berarti + 1.0)) * (1 - halus(lin(T, t.aslinya, t.aslinya + 0.5)));
      let b = "";
      if (bub > 0.01) {
        const banjir = halus(lin(T, t.kalau + 0.4, t.banjir + 0.6));
        b = `<g transform="translate(1600 330) scale(${f3(bub)})"><ellipse rx="230" ry="160" fill="#FFF4DC"/><circle cx="-90" cy="-120" r="70" fill="#FFF4DC"/><circle cx="90" cy="-120" r="70" fill="#FFF4DC"/>${G(0, 20, 1, gudang(T, banjir))}</g>`
          + `<circle cx="1640" cy="${f1(560)}" r="${f1(22 * bub)}" fill="#FFF4DC"/><circle cx="1660" cy="620" r="${f1(13 * bub)}" fill="#FFF4DC"/>`;
      }
      // gelembung kecil dicoret (nggak ada gudang) lalu masuk ke kepala Nadia
      const b2 = kd(T, t.nggak - 0.1, t.anak + 0.4, 0.3), b3 = kd(T, t.gudangnya, t.tapi + 0.1, 0.3), kecil = 1 - nk(T, t.gudangnya + 0.6, 1.0) * 0.75;
      if (b2 > 0) b += G(1600, 360, b2, `<ellipse rx="130" ry="95" fill="#FFF4DC"/>${G(0, 10, 0.6, gudang(T, 0))}<path d="M-70 -60 L70 60 M70 -60 L-70 60" stroke="${C.merah}" stroke-width="16" stroke-linecap="round"/>`);
      if (b3 > 0) b += G(1640, lerp(560, 690, nk(T, t.gudangnya + 0.6, 1.0)), b3 * kecil, `<ellipse rx="90" ry="64" fill="#FFF4DC"/>${G(0, 6, 0.42, gudang(T, 0))}`);
      nd = tokoh(KP.nadia(nadiaE(T), nx, ny, nh), dn) + svg(b);
    }
    // sisipan rantai sepeda
    const rs = kd(T, t.rantai - 0.25, t.di + 0.1, 0.3);
    const ins = rs > 0 ? svg(OP(rs, G(1500, 300, 0.9 + 0.1 * rs, rantaiSepeda(T)))) : "";
    return KP.kamera(dunia(w) + tk, c) + KP.kamera(nd, { cx: 960, cy: 540, z: 1 }) + ins;
  }

  // ================= CLOSE-UP: roda kecil di rel (118,7 – 122,3) =================
  const tebeR = animasi(t.di - 0.3, [{ t: t.di - 0.3, pose: "penasaran" }, { t: t.roda - 0.2, pose: "menjelaskan" }, { t: t.rel, pose: "kaget" }]);
  function rodaRel(T) {
    const c = KP.jalur(T, { cx: 980, cy: 560, z: 0.95 }, [[t.di - 0.3, t.rel + 0.6, { cx: 1000, cy: 540, z: 1.12 }, (x) => x]]);
    const ang = -30 * Math.PI / 180, ux = Math.cos(ang), uy = Math.sin(ang), v = 70, off = (T * v) % 300;
    let w = R(-1200, -600, 4400, 2200, "#262C4A");
    for (let i = 0; i < 12; i++) w += `<path d="M${-400 + i * 260} 1200 L${-400 + i * 260 + 700} -200" stroke="#323A60" stroke-width="40" opacity=".5"/>`;
    const glowRel = kd(T, t.rel - 0.1, t.sampai + 0.4, 0.25), glowRoda = kd(T, t.roda - 0.1, t.sampai + 0.4, 0.25);
    // dua rel sejajar kemiringan
    const rel = (dy, warna) => `<line x1="${f1(960 - ux * 1500)}" y1="${f1(560 + dy - uy * 1500)}" x2="${f1(960 + ux * 1500)}" y2="${f1(560 + dy + uy * 1500)}" stroke="${warna}" stroke-width="16" stroke-linecap="round"/>`;
    w += rel(150, C.logamG) + rel(60, C.logamG);
    if (glowRel > 0) w += OP(glowRel, rel(150, C.kuning) + rel(60, C.kuning));
    for (let k = -3; k <= 3; k++) {
      const s = k * 300 + off, x = 960 + ux * s, y = 560 + uy * s, rot = (T * v / 22) * 57.3;
      let st = `<path d="M-120 0 L120 0 L120 26 L-96 26 L-96 150 L-120 150 Z" fill="${C.tangga}"/><rect x="-120" y="0" width="240" height="10" fill="${C.kuning}"/><path d="M-96 26 L120 26 L-60 140 Z" fill="${C.tanggaT}" opacity=".8"/>`;
      for (let g2 = 0; g2 < 10; g2++) st += `<rect x="${-110 + g2 * 23}" y="10" width="10" height="14" fill="${C.logamG}"/>`;
      // roda: depan di rel bawah (dy 150 → lokal y 150-?) ; belakang di rel atas
      const roda = (rx, ry) => `<g transform="translate(${rx} ${ry}) rotate(${f1(rot)})"><circle r="22" fill="${C.karet}"/><circle r="9" fill="${C.logamT}"/><rect x="-2" y="-20" width="4" height="40" fill="${C.logamT}"/></g>` + (glowRoda > 0 ? `<circle cx="${rx}" cy="${ry}" r="34" fill="none" stroke="${C.kuning}" stroke-width="6" opacity="${f3(glowRoda)}"/>` : "");
      st += roda(-96, 150 - 22 - uy * 0) + roda(100, 60 - 22 + 120 * Math.tan(-ang) * 0);
      w += G(x, y, 1, st);
    }
    return KP.kamera(dunia(w), c) + tebe(tebeR(T), 230, 1010, 300, {});
  }

  // ================= MAL + ESKALATOR BERTUMPUK → NYEBERANG (137,4 – akhir bab) =================
  const GX = 960, GY = 990, GS = 0.9, LINC = Math.hypot(259.5, 150), LESK = 40 + LINC + 40;
  const xbEsk = (i, T) => { const m = halus(lin(T, t.jadi2 + 0.8, t.nyeberang + 0.7)); return lerp(i % 2 ? 170 : -170, i % 2 ? 640 : -640, m); };
  const naikEsk = (i, q, T) => { const dd = q * LESK, dir = i % 2 ? -1 : 1; let fx, fy; if (dd < 40) { fx = dd; fy = 0; } else if (dd < 40 + LINC) { fx = 40 + (dd - 40) * 259.5 / LINC; fy = -(dd - 40) * 150 / LINC; } else { fx = 299.5 + (dd - 40 - LINC); fy = -150; } return [xbEsk(i, T) + dir * fx, -i * 150 + fy]; };
  const TNAIK = [[t.turun - 0.3, 0], [t.turun + 0.95, 1], [t.turun + 2.2, 2], [t.dua - 0.1, 3]]; // [mulai, eskalator ke-]
  const JJ = [t.turun2 - 0.1, t.turun2 + 1.25];  // solusi: naik eskalator 0
  function posTebeMal(T) { // lokal mal
    if (T < TNAIK[0][0]) return { x: lerp(-560, -170, halus(lin(T, t.tapi - 0.1, TNAIK[0][0]))), y: 0, jalan: T > t.tapi - 0.1 && T < TNAIK[0][0], op: 1 };
    if (T < t.jadi2 - 0.2) {
      for (let k = TNAIK.length - 1; k >= 0; k--) { const [a, i] = TNAIK[k]; if (T >= a) { const nx = k + 1 < TNAIK.length ? TNAIK[k + 1][0] : a + 1.2, q = cl((T - a) / (nx - a)); const [x, y] = naikEsk(i, q, T); return { x, y, jalan: 0, op: 1 }; } }
    }
    if (T < JJ[0]) { const [x, y] = naikEsk(3, 1, T); return { x, y, jalan: 0, op: 1 - nk(T, t.jadi2 - 0.2, 0.4) + nk(T, JJ[0] - 0.8, 0.4), alt: T > JJ[0] - 0.8 }; }
    if (T < JJ[1]) { const [x, y] = naikEsk(0, cl((T - JJ[0]) / (JJ[1] - JJ[0])), T); return { x, y, jalan: 0, op: 1 }; }
    // jalan menyeberang lantai 2: berhenti saat "Bukan biar kamu capek", lanjut lewat depan toko
    const x0 = naikEsk(0, 1, T)[0], xa = lerp(x0, 60, halus(lin(T, JJ[1] + 0.05, t.bukan - 0.05))), xb = lerp(60, 560, halus(lin(T, t.biar - 0.1, t.pantesan - 0.1)));
    const x = T < t.biar - 0.1 ? xa : xb;
    return { x, y: -150, jalan: (T > JJ[1] + 0.05 && T < t.bukan - 0.05) || (T > t.biar - 0.1 && T < t.pantesan - 0.1), op: 1 };
  }
  const tebeM = animasi(t.tapi - 0.2, [
    { t: t.tapi - 0.2, pose: "netral" }, { t: t.turun - 0.3, pose: "bangga" }, { t: t.dua, pose: "bingung" }, { t: t.jadi2, pose: "berpikir" }, { t: t.turun2 - 0.2, pose: "semangat" },
    { t: JJ[1], pose: "netral", jalan: [JJ[1] + 0.05, t.bukan - 0.05] }, { t: t.bukan, pose: "mengipas" }, { t: t.biar - 0.1, pose: "penasaran", jalan: [t.biar - 0.1, t.pantesan - 0.1] },
    { t: t.pantesan, pose: "kaget", loncat: true, tanda: "!", bicara: [t.pantesan, t.pantesan + 0.9] }, { t: t.pernah, pose: "berpikir" }, { t: t.sepatu - 0.3, pose: "tertawa" }, { t: t.tapi2, pose: "mengipas" },
  ]);
  function malZigzag(T) {
    const pT = posTebeMal(T), TX = GX + GS * pT.x, TY = GY + GS * pT.y;
    // kamera mengikuti posisi Tebe yang dihaluskan (rata-rata ±0,3 dtk) supaya belokan zig-zag tidak patah
    let sX = 0, sY = 0; for (let j = -3; j <= 3; j++) { const q = posTebeMal(T + j * 0.1); sX += q.x; sY += q.y; } const CX = GX + GS * sX / 7, CY = GY + GS * sY / 7;
    let c = KP.jalur(T, { cx: 960, cy: 640, z: 0.98 }, [[t.dua - 0.4, t.dua + 0.5, { cx: 960, cy: 640, z: 0.98 }], [t.oke - 0.1, t.oke + 1.0, { cx: 960, cy: 620, z: 0.96 }]]);
    const ikut = nk(T, t.turun - 0.9, 1.4) * (1 - nk(T, t.dua - 0.4, 0.8)) + nk(T, t.turun2 - 0.6, 1.4) * (1 - nk(T, t.oke - 0.2, 1.0));
    const zI = T < t.jadi2 ? 1.7 : T < t.pantesan - 0.3 ? 2.0 : 2.0 + 0.4 * nk(T, t.pantesan - 0.3, 0.6);
    if (ikut > 0) c = { cx: lerp(c.cx, CX, ikut), cy: lerp(c.cy, CY - 60, ikut), z: lerp(c.z, zI * (1 + 0.12 * halus(lin(T, t.turun - 0.6, t.dua + 0.6))), ikut) };  // dorong pelan selama naik zig-zag (tanpa tersendat di belokan)
    const sepi = 0.6 * (1 - nk(T, t.oke, 1.2));
    let isi = M.gedungMal(0, 0, 1, T, { lantai: 5, maks: 5, penampang: 1, ramai: 0.7 + 0.3 * nk(T, t.oke, 1.2), sepiAtas: sepi });
    // toko yang dilewatin (lantai 2,3,4) meredup
    [[t.dua, 1], [t.tiga, 2], [t.empat, 3]].forEach(([a, i]) => { const q = kd(T, a - 0.1, t.jadi2 + 0.4, 0.3); if (q > 0) isi += R(-700, -i * 150 - 138, 1400, 136, "#1A1F3A", `opacity="${f3(q * 0.5)}"`); });
    // rute zig-zag (solusi)
    const rk = halus(lin(T, t.turun2 + 0.4, t.biar + 1.2)) * (1 - nk(T, t.oke, 0.8));
    if (rk > 0) { const pts = [[-640, -8], [-300, -150], [640, -150], [300, -300], [-640, -300], [-300, -450], [640, -450], [300, -600]]; let d = 0; const seg = []; for (let i = 1; i < pts.length; i++) seg.push(Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])); const L = seg.reduce((a, b) => a + b, 0); void d;
      isi += `<polyline points="${pts.map((p) => `${p[0]},${p[1] - 12}`).join(" ")}" fill="none" stroke="${C.kuning}" stroke-width="9" stroke-linejoin="round" stroke-dasharray="${f1(L)}" stroke-dashoffset="${f1(L * (1 - rk))}" opacity=".9"/>`; }
    // toko lantai 2 menyala saat Tebe lewat
    for (let j = 0; j < 5; j++) { const cx = -700 + 20 + j * 272 + 6 + 130; const q = T > t.biar - 0.2 ? cl((pT.x - cx + 120) / 80) * (1 - nk(T, t.oke, 0.6)) : 0; if (q > 0 && pT.y === -150) isi += R(cx - 120, -150 - 110, 240, 100, "#FFF6C8", `opacity="${f3(q * 0.35)}"`); }
    // eskalator
    for (let i = 0; i < 4; i++) { const xb = xbEsk(i, T), dir = i % 2 ? -1 : 1; isi += `<g transform="translate(${f1(xb)} ${-i * 150}) scale(${dir} 1)">${M.eskalator(0, 0, 1, T, { naik: 150, datar: 40, laju: 2, penampang: 0.85, orang: 0 })}</g>`; }
    // toko sepatu ketemu
    const sp = kd(T, t.sepatu - 0.5, t.oke + 0.3, 0.3); if (sp > 0) isi += G(420, -360, 0.9 + 0.3 * sp, OP(sp, `<circle r="70" fill="#FFF4DC"/>${SEPATU(C.toko[5])}`));
    // gerah: gelombang panas
    const gp = nk(T, t.tapi2, 0.8);
    if (gp > 0) for (let i = 0; i < 5; i++) isi += M.gelombangPanas(-650, -i * 150 - 140, 650, -i * 150 - 10, T + i * 0.3, gp);
    let w = R(-1200, 990, 4400, 1400, C.jalan) + G(GX, GY, GS, isi);
    if (gp > 0) w += R(-1200, -600, 4400, 2200, "#FF8A2A", `opacity="${f3(gp * 0.1)}"`);
    const tk = pT.op > 0.01 ? tebe(tebeM(T), TX, TY - 4, 100, { op: pT.op, cermin: false }) : "";
    return svg(M.langitKota(1920, 1080, T, { senja: 0.35 })) + KP.kamera(dunia(w) + tk, c);
  }

  const AD = [[A0, adegan1, "silang"], [t.jadi - 0.15, eskalatorBesar, "dorong"], [t.di - 0.2, rodaRel, "dorong"], [t.sampai - 0.15, eskalatorBesar, "dorong"], [t.tapi - 0.2, malZigzag, "dorong"]];
  const FASE = [[A0, "MASALAH", "Lantai atas sepi", "sepi"], [t.jadi, "SOLUSI", "Tangga jalan sendiri", "jalan"], [t.tapi, "MASALAH", "Toko dilewatin", "dilewatin"], [t.jadi2, "SOLUSI", "Eskalator nyeberang", "nyeberang"]];
  const EF = [
    [t.orang, "langkah", 0.25], [t.tangga, "pop", 0.3], [t.jadi - 0.2, "whoosh", 0.3], [t.jalan - 0.1, "klik", 0.4], [t.jalan + 0.1, "derit", 0.2], [t.esk, "ding", 0.35], [t.berarti + 0.5, "pop", 0.35],
    [t.banjir, "brak", 0.4], [t.aslinya, "srek", 0.3], [t.di - 0.25, "whoosh", 0.3], [t.roda, "tek", 0.35], [t.sampai - 0.2, "whoosh", 0.25], [t.nggak + 0.3, "plop", 0.4],
    [t.tapi - 0.25, "whoosh", 0.3], [t.jadi2 + 0.8, "srek", 0.35], [t.pantesan, "ding", 0.35], [t.sepatu - 0.4, "pop", 0.35], [t.oke - 0.1, "whoosh", 0.25],
  ];
  BABF[2] = {
    judul: "Lantai atas sepi", sorot: "sepi",
    fase: FASE.map(([a, label, judul, sorot]) => relU({ label, judul, sorot }, a)),
    adegan: AD.map(([a, fn, tr]) => relU({ tr, d: 0.6, f: (T) => fn(T) }, a)),
    efek: EF.map(([a, sfx, vol]) => relU({ sfx, vol }, a)),
  };
  const ad3 = BABF[2].adegan[3], f3a = ad3.f; ad3.f = (T, u) => f3a(T, u);
  const ad1 = BABF[2].adegan[1], f1a = ad1.f; ad1.f = (T, u) => f1a(T, u) + KP.efekKata(T, t.banjir, "BRUK!", 1560, 150, { warna: "#FFC93C", uk: 100 });
})();
