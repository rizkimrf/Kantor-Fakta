/* bab6.js — PLN PADAM → GENSET + SAKELAR OTOMATIS + BATERAI (naskah.json adegan 99 akhir–116). Pemilik: Kiki (30 Nov 2026). Hanya ubah file ini.
 * Waktu = kursor kata berurutan di W.kata mulai awal bab. Gelap tetap terbaca: siluet biru dengan mata, cahaya sorot.
 * Sesuai riset: TIDAK menampilkan eskalator saat padam, TIDAK menampilkan AC dari genset (genset hanya → lampu).
 * Dibungkus IIFE supaya nama lokal tidak bentrok dengan file bab lain. */
(() => {
  // kamera "napas": dorong pelan terus-menerus (hanya zoom-in 0-9%) supaya layar tidak monoton/tersendat (cek_mulus)
  const KP = Object.assign({}, window.KP, { jalur: (T, a, s) => { const v = window.KP.jalur(T, a, s); v.z = (v.z ?? 1) * (1.07 + 0.04 * Math.sin(T * 1.3) + 0.025 * Math.sin(T * 2.1 + 1)); return v; } });
  const N = 6, C = M.C;
  const f1 = (v) => (Math.round(v * 10) / 10).toString(), fx = (v) => v.toFixed(3);
  const nm = (s) => s.toLowerCase().replace(/[^a-z0-9\-]/g, "");
  const kursor = (t0) => { let i = 0; while (i < W.kata.length && W.kata[i].m < t0 - 0.05) i++;
    return (w) => { for (let j = i; j < W.kata.length; j++) if (nm(W.kata[j].kata) === nm(w)) { i = j + 1; return W.kata[j]; } return { m: t0, s: t0, hilang: w }; }; };
  const acak = (b) => { let s = b; return () => (s = (s * 9301 + 49297) % 233280) / 233280; };
  const oExp = KP.oExp, mix = KP.mix;
  const svgW = (s) => `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;overflow:visible">${s}</svg>`;
  const GELAP = "#141A33", SIL = "#34407A";

  // ---------- aset lokal ----------
  function siluet(x, y, s, T, o = {}) { // orang dalam gelap: badan biru, mata putih berkedip
    const w = o.warna || SIL, jl = o.jalan || 0, f = T * 7 + (o.fase || 0), ay = jl * Math.abs(Math.sin(f)) * -4, kk = jl * Math.sin(f) * 9, rot = o.rot || 0;
    const kd = ((T * 0.37 + (o.fase || 0) * 0.13) % 1) > 0.96 ? 0.15 : 1, mx = o.lihat || 0;
    let g = `<ellipse cx="0" cy="0" rx="22" ry="5" fill="#000" opacity=".25"/><rect x="${f1(-9 + kk * 0.4)}" y="-52" width="8" height="52" rx="4" fill="${mix(w, "#000", 0.15)}"/><rect x="${f1(1 - kk * 0.4)}" y="-52" width="8" height="52" rx="4" fill="${mix(w, "#000", 0.25)}"/>`;
    g += `<rect x="-15" y="${f1(-108 + ay)}" width="30" height="62" rx="12" fill="${w}"/><circle cx="0" cy="${f1(-124 + ay)}" r="15" fill="${w}"/>`;
    if (o.tangan) g += `<path d="M10 ${f1(-98 + ay)} L${o.tangan[0]} ${o.tangan[1]}" stroke="${w}" stroke-width="7" stroke-linecap="round"/>`;
    const mb = o.mataBesar ? 1.5 : 1;
    if (o.mata !== 0) g += `<ellipse cx="${f1(-5 + mx)}" cy="${f1(-126 + ay)}" rx="${f1(3.2 * mb)}" ry="${f1(4 * kd * mb)}" fill="#FFFFFF"/><ellipse cx="${f1(6 + mx)}" cy="${f1(-126 + ay)}" rx="${f1(3.2 * mb)}" ry="${f1(4 * kd * mb)}" fill="#FFFFFF"/>`;
    return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(rot)}) scale(${(o.arah === -1 ? -s : s).toFixed(3)} ${s.toFixed(3)})">${g}</g>`;
  }
  function manekin(x, y, s, rot) {
    const w = "#5E5A7A";
    return `<g transform="translate(${x} ${y}) rotate(${f1(rot)} 0 0) scale(${s})"><rect x="-4" y="-60" width="8" height="60" fill="${w}"/><ellipse cx="0" cy="0" rx="30" ry="6" fill="${w}"/><path d="M-22 -150 q22 -14 44 0 l-6 40 q-16 8 -32 0z" fill="${w}"/><path d="M-16 -112 h32 l8 52 h-48z" fill="${w}"/><rect x="-4" y="-168" width="8" height="18" fill="${w}"/><circle cx="0" cy="-182" r="15" fill="${w}"/></g>`;
  }
  function atrium(T, o = {}) { // interior mal; terang 0 = padam (gelap biru), 1 = normal
    const t = o.terang || 0, cw = (a, b) => mix(a, b, t);
    let s = `<rect x="-800" y="-600" width="3600" height="2400" fill="${cw("#1A2244", "#F3E4CF")}"/>`;
    for (let i = 0; i < 6; i++) { const x = -200 + i * 420, wn = C.toko[i % C.toko.length];
      s += `<rect x="${x}" y="260" width="360" height="560" fill="${cw("#1F2850", mix(wn, "#FFFFFF", 0.55))}"/><path d="M${x} 260 h360 l-12 40 h-336z" fill="${cw("#262F5C", wn)}"/><rect x="${x + 26}" y="330" width="308" height="470" fill="${cw("#121733", mix("#FFF3D6", wn, 0.2))}" opacity="${0.85}"/>`;
      if (t > 0.05) for (let k = 0; k < 3; k++) s += `<rect x="${x + 50 + k * 95}" y="${380 + (k % 2) * 30}" width="60" height="${80 + k * 10}" rx="6" fill="${C.toko[(i + k + 2) % C.toko.length]}" opacity="${fx(t * 0.8)}"/>`; }
    for (let i = 0; i < 7; i++) s += `<rect x="${-240 + i * 420}" y="200" width="44" height="640" fill="${cw("#232C58", C.dindingG)}"/>`;
    s += `<rect x="-800" y="160" width="3600" height="60" fill="${cw("#202A55", C.plat)}"/>`;
    for (let i = 0; i < 8; i++) s += `<rect x="${-100 + i * 300}" y="220" width="120" height="12" rx="5" fill="${cw("#3A4370", "#FFF6D8")}"/>`;
    s += `<rect x="-800" y="820" width="3600" height="1000" fill="${cw("#10152B", "#CDB89A")}"/>`;
    if (t < 1) s += `<path d="M700 -100 L520 900 L1400 900 L1220 -100Z" fill="#6A7BC8" opacity="${fx(0.08 * (1 - t))}"/>`; // cahaya bulan dari skylight
    return s;
  }
  function tiangPLN(x, y, T, o = {}) {
    let s = `<rect x="${x - 10}" y="${y}" width="20" height="${900 - y}" fill="#5A607A"/><rect x="${x - 70}" y="${y + 10}" width="140" height="14" rx="5" fill="#5A607A"/>`;
    s += [-55, 0, 55].map((d) => `<rect x="${x + d - 5}" y="${y - 4}" width="10" height="16" rx="3" fill="#C9CFDA"/>`).join("");
    if (o.percik > 0) s += Array.from({ length: 8 }, (_, i) => { const a = i * 0.785 + T * 3; return `<path d="M${x + 55} ${y} L${f1(x + 55 + Math.cos(a) * 60 * o.percik)} ${f1(y + Math.sin(a) * 60 * o.percik)}" stroke="${C.kuning}" stroke-width="6" stroke-linecap="round" opacity="${fx(o.percik)}"/>`; }).join("") + `<circle cx="${x + 55}" cy="${y}" r="${f1(30 * o.percik)}" fill="#FFFFFF" opacity="${fx(o.percik)}"/>`;
    return s;
  }
  function stopwatch(x, y, r, dtk, T) {
    const a = (dtk / 10) * 360 - 90, ra = (a * Math.PI) / 180;
    let s = `<circle cx="${x}" cy="${y}" r="${r + 26}" fill="${C.karet}"/><rect x="${x - 24}" y="${y - r - 64}" width="48" height="40" rx="8" fill="${C.logam}"/><circle cx="${x}" cy="${y}" r="${r}" fill="${C.krem}"/>`;
    s += `<path d="M${x} ${y} L${x} ${y - r + 6} A${r - 6} ${r - 6} 0 0 1 ${f1(x + Math.cos(-90 * Math.PI / 180 + 2 * Math.PI * 0.999) * (r - 6))} ${f1(y + Math.sin(-Math.PI / 2 + 2 * Math.PI * 0.999) * (r - 6))}" fill="none"/>`;
    s += `<path d="M${x} ${y} L${f1(x + Math.cos(-Math.PI / 2 + 2 * Math.PI * 0.9) * (r - 8))} ${f1(y + Math.sin(-Math.PI / 2 + 2 * Math.PI * 0.9) * (r - 8))} A${r - 8} ${r - 8} 0 0 1 ${x} ${y - r + 8}Z" fill="${C.merah}" opacity=".35"/>`;
    for (let i = 0; i < 10; i++) { const q = -Math.PI / 2 + (i / 10) * 2 * Math.PI; s += `<line x1="${f1(x + Math.cos(q) * (r - 14))}" y1="${f1(y + Math.sin(q) * (r - 14))}" x2="${f1(x + Math.cos(q) * (r - 40))}" y2="${f1(y + Math.sin(q) * (r - 40))}" stroke="${C.karet}" stroke-width="7" stroke-linecap="round"/>`; }
    s += `<line x1="${x}" y1="${y}" x2="${f1(x + Math.cos(ra) * (r - 30))}" y2="${f1(y + Math.sin(ra) * (r - 30))}" stroke="${C.merah}" stroke-width="10" stroke-linecap="round"/><circle cx="${x}" cy="${y}" r="14" fill="${C.merah}"/>`;
    s += `<text x="${x}" y="${f1(y + r * 0.55)}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="${f1(r * 0.42)}" fill="${C.karet}">${Math.floor(dtk)}</text>`;
    return s;
  }
  function baterai(x, y, s, lvl, T, cahaya) {
    let g = `<rect x="-60" y="-30" width="120" height="60" rx="10" fill="${C.karet}"/><rect x="60" y="-12" width="12" height="24" rx="3" fill="${C.karet}"/>`;
    for (let i = 0; i < 4; i++) { const on = lvl > i / 4 + 0.05 ? 1 : 0.18; g += `<rect x="${-50 + i * 27}" y="-20" width="22" height="40" rx="4" fill="${C.hijau}" opacity="${on}"/>`; }
    if (cahaya > 0) g += `<rect x="-74" y="-44" width="160" height="88" rx="18" fill="none" stroke="${C.hijau}" stroke-width="6" opacity="${fx(cahaya * (0.5 + 0.5 * Math.sin(T * 6)))}"/>`;
    return `<g transform="translate(${x} ${y}) scale(${s})">${g}</g>`;
  }
  const mata = (x, y, s, T, o = {}) => { // ikon mata di panel (tanpa huruf): pupil melirik ke PLN, bisa merah
    const kd = ((T * 0.3) % 1) > 0.95 ? 0.15 : 1, w = o.merah ? mix("#FFFFFF", C.merah, o.merah) : "#FFFFFF";
    return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-46 0 Q0 ${f1(-40 * kd)} 46 0 Q0 ${f1(40 * kd)} -46 0Z" fill="${w}" stroke="${C.karet}" stroke-width="6"/><circle cx="${f1(-14 + (o.lirik || 0))}" cy="0" r="${f1(15 * kd)}" fill="${C.karet}"/></g>`;
  };
  // dunia ruang mesin (x 0..2600). o: {pln 0..1 aliran, panel 0..1 muncul, pindah, nyala, gensetX, mallTerang, mataMerah, garisAwas, percik}
  function ruangMesin(T, o = {}) {
    const mt = o.mallTerang ?? 1;
    let s = `<rect x="-900" y="-900" width="1290" height="2900" fill="${mix("#1B2246", "#2E3A78", 0.5)}"/>` + `<g opacity=".8">${M.langitKota(1290, 1080, T, { malam: 1 }).replace(/<svg[^>]*>|<\/svg>/g, "")}</g>`.replace("<g", `<g transform="translate(-900 0)"`);
    s += tiangPLN(150, 230, T, { percik: o.percik || 0 }) + `<rect x="-900" y="900" width="1290" height="1000" fill="#3A3F55"/>`;
    // gedung: dinding beton, ruang mesin bawah, lantai mal di atas
    s += `<rect x="390" y="-900" width="2600" height="2900" fill="#8E96AE"/><rect x="420" y="330" width="2540" height="570" fill="#A9B0C4"/>`;
    s += `<rect x="420" y="-200" width="2540" height="480" fill="${mix("#1A2244", "#F3E4CF", mt)}"/>`;
    for (let i = 0; i < 5; i++) { const x = 470 + i * 500, wn = C.toko[(i + 2) % C.toko.length];
      s += `<rect x="${x}" y="40" width="420" height="230" fill="${mix("#1F2850", mix(wn, "#FFFFFF", 0.5), mt)}"/><path d="M${x} 40 h420 l-10 26 h-400z" fill="${mix("#262F5C", wn, mt)}"/>`;
      s += `<rect x="${x + 150}" y="-10" width="120" height="10" rx="4" fill="${mix("#3A4370", "#FFF6D8", mt)}"/>` + (mt > 0.05 ? `<path d="M${x + 150} 0 L${x + 60} 270 L${x + 360} 270 L${x + 270} 0Z" fill="#FFF6D8" opacity="${fx(0.14 * mt)}"/>` : ""); }
    s += M.kerumunan(470, 2900, 270, 0.75, T, { n: 7, seed: 4, jalan: 1 });
    if (mt < 1) s += `<rect x="420" y="-200" width="2540" height="480" fill="${GELAP}" opacity="${fx(0.75 * (1 - mt))}"/>` + (mt < 0.5 ? Array.from({ length: 7 }, (_, i) => `<ellipse cx="${560 + i * 340}" cy="${210 + (i % 2) * 8}" rx="3.5" ry="4.5" fill="#FFFFFF"/><ellipse cx="${572 + i * 340}" cy="${210 + (i % 2) * 8}" rx="3.5" ry="4.5" fill="#FFFFFF"/>`).join("") : "");
    s += `<rect x="390" y="280" width="2600" height="50" fill="#6E7690"/><rect x="390" y="900" width="2600" height="1000" fill="#6E7690"/><rect x="390" y="-900" width="30" height="2800" fill="#6E7690"/>`;
    // kabel
    const pln = o.pln ?? 1, pd = o.pindah || 0, ny = o.nyala || 0, pnl = o.panel || 0;
    s += M.kabelAlir([[205, 240], [470, 240], [470, 560], [pnl > 0.5 ? 820 : 900, 560]], T, { k: pln, warna: C.kuning, lebar: 12 });
    s += M.kabelAlir([[900, 560], [900, 300]], T, { k: pnl > 0.5 ? Math.max(pln * (1 - halus(pd)), halus(pd) * ny) : pln, warna: pd > 0.5 ? C.hijau : C.kuning, lebar: 12 });
    if (pnl > 0.01) s += M.kabelAlir([[980, 560], [1500, 560], [1500, 640]], T, { k: halus(pd) * ny, warna: C.hijau, lebar: 12 });
    // genset + saklar starter + satpam ngantuk
    s += M.genset(o.gensetX ?? 1500, 900, 1.0, T, { nyala: ny });
    s += `<rect x="1990" y="560" width="110" height="150" rx="10" fill="${C.logam}"/><circle cx="2045" cy="640" r="30" fill="${mix("#3A8A4A", C.hijau, ny)}"/>`;
    const zz = o.tidur ?? 1, ang = Math.sin(T * 1.6) * 5 + 12;
    s += `<rect x="2150" y="800" width="120" height="16" rx="6" fill="#6B5A4E"/><rect x="2160" y="816" width="12" height="84" fill="#6B5A4E"/><rect x="2248" y="816" width="12" height="84" fill="#6B5A4E"/>`;
    s += `<g transform="translate(2210 800)"><rect x="-26" y="0" width="52" height="16" rx="8" fill="#3A3F55"/><rect x="-30" y="-110" width="60" height="112" rx="22" fill="#44507A"/><g transform="rotate(${f1(ang)} 0 -110)"><circle cx="0" cy="-138" r="28" fill="${C.kulit[1]}"/><path d="M-30 -150 q30 -34 60 0z" fill="#2B3550"/><rect x="-34" y="-154" width="68" height="10" rx="4" fill="#2B3550"/><path d="M-14 -136 q6 4 12 0 M6 -136 q6 4 12 0" stroke="#3A2418" stroke-width="3" fill="none"/></g><rect x="-34" y="0" width="14" height="100" rx="6" fill="#2B3550"/><rect x="20" y="0" width="14" height="100" rx="6" fill="#2B3550"/></g>`;
    if (zz > 0) s += [0, 1, 2].map((i) => { const u = (T * 0.45 + i / 3) % 1; return `<text x="${f1(2250 + u * 60 + Math.sin(u * 6) * 10)}" y="${f1(640 - u * 160)}" font-family="Poppins" font-weight="800" font-size="${f1(34 + u * 26)}" fill="#FFFFFF" stroke="#44507A" stroke-width="5" paint-order="stroke" opacity="${fx(zz * Math.sin(Math.PI * u))}">z</text>`; }).join("");
    // panel sakelar otomatis (ATS) + mata pengawas
    if (pnl > 0.01) {
      const sc = 0.7 + 0.3 * halus(pnl);
      s += `<g opacity="${fx(Math.min(1, pnl * 2))}" transform="translate(900 900) scale(${fx(sc)}) translate(-900 -900)">${M.panelATS(900, 900, 1.15, T, { pindah: pd, pln: pln * (1 - halus(pd)) })}${mata(900, 900 - 1.15 * 300 - 52, 1, T, { lirik: -8 * (o.lirik ?? 1), merah: o.mataMerah || 0 })}</g>`;
      if (o.garisAwas > 0) s += `<path d="M850 492 Q700 420 480 300" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="14 12" stroke-dashoffset="${f1(T * 60)}" fill="none" opacity="${fx(0.8 * o.garisAwas)}"/>`;
    }
    return s;
  }
  function koridor(T, o = {}) { // perspektif lorong gelap ke tanda keluar, lantai diterangi lampu darurat
    const vx = 960, vy = 420;
    let s = `<rect x="-400" y="-400" width="2720" height="1880" fill="${GELAP}"/>`;
    s += `<path d="M-200 1180 L${vx - 150} 520 L${vx + 150} 520 L2120 1180Z" fill="#171D38"/><path d="M-200 -100 L${vx - 150} 330 L${vx + 150} 330 L2120 -100Z" fill="#11162C"/>`;
    s += `<rect x="${vx - 150}" y="330" width="300" height="190" fill="#1B2246"/>`;
    const dd = [0, 0.38, 0.6, 0.74, 0.84, 0.9];
    const L = (d, yy) => [lerp(-200, vx - 150, d), lerp(yy, yy === -100 ? 330 : 520, d)];
    for (let i = 0; i < dd.length - 1; i++) for (const sisi of [-1, 1]) {
      const a = dd[i] + 0.03, b = dd[i + 1] - 0.03, X = (d) => (sisi < 0 ? lerp(-200, vx - 150, d) : lerp(2120, vx + 150, d)), Yt = (d) => lerp(-100, 330, d), Yb = (d) => lerp(1180, 520, d);
      s += `<path d="M${f1(X(a))} ${f1(Yt(a) + (Yb(a) - Yt(a)) * 0.25)} L${f1(X(b))} ${f1(Yt(b) + (Yb(b) - Yt(b)) * 0.25)} L${f1(X(b))} ${f1(Yb(b))} L${f1(X(a))} ${f1(Yb(a))}Z" fill="#1E2650"/>`;
      s += `<path d="M${f1(X(a) + sisi * -10)} ${f1(Yt(a) + (Yb(a) - Yt(a)) * 0.32)} L${f1(X(b))} ${f1(Yt(b) + (Yb(b) - Yt(b)) * 0.32)} L${f1(X(b))} ${f1(Yb(b) - 6)} L${f1(X(a) + sisi * -10)} ${f1(Yb(a) - 10)}Z" fill="#141933"/>`;
    }
    // jalur terang di lantai + lampu darurat di plafon
    const k = o.nyala ?? 1;
    s += `<path d="M560 1180 L${vx - 50} 520 L${vx + 50} 520 L1360 1180Z" fill="#FFF3C4" opacity="${fx(0.22 * k)}"/>`;
    for (const d of [0.25, 0.55, 0.75]) { const y = lerp(-100, 330, d) + 30, sc = lerp(1, 0.35, d); s += `<g opacity="${fx(k)}">${M.lampuDarurat(vx, y, 0.55 * sc, T, { nyala: k })}</g>`; }
    s += M.tandaKeluar(vx, 390, 0.6, T, { nyala: k }) + `<circle cx="${vx}" cy="390" r="${f1(110 + 8 * Math.sin(T * 4))}" fill="${C.hijau}" opacity="${fx(0.12 * k)}"/>`;
    // pengunjung berjalan tenang menuju keluar
    const org = [];
    for (let i = 0; i < 6; i++) { const u = ((T - (o.t0 || 0)) * 0.05 + i / 6) % 1, d = lerp(0.05, 0.82, u), sc = lerp(2.6, 0.5, d), y = lerp(1120, 525, d), x = vx + (i % 2 ? 1 : -1) * lerp(300, 30, d) * (0.4 + (i % 3) * 0.3);
      org.push({ y, s: siluet(x, y, sc, T, { jalan: 1, fase: i, warna: mix(SIL, "#6A78B8", 0.35 * k), mata: 0 }) }); }
    s += org.sort((a, b) => a.y - b.y).map((p) => p.s).join("");
    return s;
  }

  function susun(B) {
    const q = kursor(B), k = {};
    k.listrik = q("listriknya?"); k.malam = q("Malam"); k.penuh = q("penuh."); k.tiba = q("Tiba-tiba..."); k.pe = q("pe"); k.padam = q("padam.");
    k.gelap = q("Gelap"); k.orang = q("Orang"); k.nabrak = q("nabrak"); k.manekin = q("manekin,"); k.anak = q("anak"); k.nangis = q("nangis.");
    k.kasir = q("Kasir"); k.mesin = q("mesin"); k.mati = q("mati,"); k.antrean = q("antrean"); k.bubar = q("bubar.");
    k.tenang = q("Tenang!"); k.senter = q("senter"); k.aja = q("aja!"); k.ribuan = q("Ribuan"); k.nyorot = q("nyorot"); k.malah = q("Malah"); k.silau = q("silau.");
    k.jadi = q("Jadi"); k.siapin = q("siapin"); k.gedungmu = q("gedungmu."); k.ini = q("Ini"); k.genset = q("genset."); k.tapi = q("Tapi"); k.nunggu = q("nunggu"); k.orang2 = q("orang.");
    k.jadi2 = q("Jadi"); k.sakelar = q("sakelar"); k.ngawasin = q("ngawasin"); k.en = q("en."); k.begitu = q("Begitu"); k.putus = q("putus,"); k.ngerasa = q("ngerasa.");
    k.gensetnya = q("Gensetnya"); k.dinyalain = q("dinyalain."); k.terus = q("Terus"); k.dipindah = q("dipindah"); k.tanpa = q("Tanpa"); k.manusia = q("manusia.");
    k.standar = q("Standar"); k.sepuluh = q("sepuluh"); k.detik = q("detik."); k.tapi2 = q("Tapi"); k.lama = q("lama."); k.jadi3 = q("Jadi"); k.satu = q("satu"); k.lagi = q("lagi.");
    k.lampu = q("Lampu"); k.darurat = q("darurat"); k.eksit = q("eksit"); k.baterai = q("baterai"); k.begitu2 = q("Begitu"); k.putus2 = q("putus,"); k.nyala = q("nyala"); k.baterainya = q("baterainya.");
    k.jalan = q("Jalan"); k.kelihatan = q("kelihatan,"); k.walaupun = q("walaupun"); k.semua = q("semua."); k.makanya = q("Makanya"); k.gelap2 = q("gelap"); k.lama2 = q("lama.");
    k.cahayanya = q("Cahayanya"); k.dirancang = q("dirancang"); k.detik2 = q("detik.");
    const m = (x) => x.m;
    const shift = (keys) => keys.map((x) => ({ ...x, t: x.t - B, bicara: x.bicara && x.bicara.map((v) => v - B), jalan: x.jalan && x.jalan.map((v) => v - B) }));
    const tebeA = tebeAnimasi(shift([
      { t: B, pose: "penasaran" }, { t: m(k.ribuan), pose: "kaget" }, { t: m(k.jadi) - 0.5, pose: "menarikTuas", jalan: [m(k.jadi) + 0.1, m(k.gedungmu) + 0.2] }, { t: m(k.ini) - 0.2, pose: "menjelaskan" },
      { t: m(k.tapi), pose: "curiga" }, { t: m(k.jadi2) - 0.1, pose: "netral", jalan: [m(k.jadi2), m(k.sakelar) - 0.1] }, { t: m(k.sakelar), pose: "menjelaskan" },
      { t: m(k.putus) - 0.1, pose: "kaget" }, { t: m(k.gensetnya), pose: "semangat" }, { t: m(k.tanpa), pose: "bangga" },
      { t: m(k.tapi2), pose: "berpikir" }, { t: m(k.satu) - 0.2, pose: "menjelaskan" },
      { t: m(k.cahayanya) - 0.6, pose: "bangga" }, { t: m(k.dirancang), pose: "sorak", tanda: "!" },
    ]), { benih: 7 });
    const tb = (T, over) => { const p = tebeA(T - B); return over ? Object.assign({}, p, over) : p; };
    const nadA = KP.nadiaAnimasi([{ t: m(k.tenang) - 0.6, ekspresi: "yakin", bicara: [m(k.tenang), k.aja.s] }, { t: m(k.malah), ekspresi: "kaget" }, { t: k.silau.s + 0.15, ekspresi: "malu" }]);
    const getar = (T, t0, amp = 14, lama = 0.5) => { const x = (T - t0) / lama; if (x < 0 || x > 1) return { dx: 0, dy: 0 }; const a = amp * (1 - x) * (1 - x); return { dx: 0, dy: -0.6 * amp * Math.sin(Math.PI * x) }; };  // hentakan mulus 1 arah (tanpa getar per frame)
    const kam = (isi, c, g = { dx: 0, dy: 0 }) => KP.kamera(isi, { ...c, cx: c.cx - g.dx, cy: c.cy - g.dy });
    const padamT = m(k.padam), cahayaRuang = (dalamGelap) => `<div style="position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 60%, rgba(0,0,0,0) 30%, rgba(5,8,20,${dalamGelap}) 100%)"></div>`;
    const A = [];

    // 0. lampu plafon berkedip, Tebe mendongak
    A.push({ t: B, f: (T) => {
      const lp = 0.5 + 0.4 * halus(lin(T, B - 1.2, k.listrik.s + 0.35));  // lampu meredup-terang mulus (tanpa kedip biner)
      const c = KP.jalur(T, { cx: 960, cy: 520, z: 1.0 }, [[B, m(k.malam), { cx: 960, cy: 470, z: 1.12 }, (x) => x]]);
      let s = `<rect x="-400" y="-400" width="2720" height="1880" fill="${mix("#3A3F5E", "#F3E4CF", lp)}"/><rect x="-400" y="-400" width="2720" height="640" fill="${mix("#2E3350", "#E9DCC8", lp)}"/>`;
      s += `<rect x="760" y="240" width="400" height="34" rx="10" fill="${mix("#8C8478", "#FFF6D8", lp)}"/><path d="M760 274 L420 1180 L1500 1180 L1160 274Z" fill="#FFF6D8" opacity="${fx(0.22 * lp)}"/><circle cx="960" cy="257" r="${f1(60 + 40 * lp)}" fill="#FFF6D8" opacity="${fx(0.35 * lp)}"/>`;
      return kam(svgW(s) + KP.tebe(tb(T), 960, 1320, 760), c);
    } });
    // 1. malam Minggu, mal penuh → percik di tiang → JEGLEG! gelap
    A.push({ t: m(k.malam) - 0.3, f: (T) => {
      const g = halus(lin(T, padamT - 0.15, padamT + 0.4)), pr = Math.sin(Math.PI * lin(T, m(k.pe) - 0.1, padamT + 0.1));
      const c = KP.jalur(T, { cx: 1000, cy: 560, z: 0.92 }, [[m(k.malam), m(k.penuh) + 0.3, { cx: 1060, cy: 540, z: 1.0 }], [m(k.tiba) - 0.1, m(k.pe), { cx: 640, cy: 470, z: 1.15 }], [padamT + 0.2, m(k.gelap) + 0.4, { cx: 900, cy: 520, z: 1.05 }]]);
      let s = M.langitKota(2400, 1300, T, { malam: 1 }).replace("<svg", "<g").replace("</svg>", "") + `<rect x="-400" y="900" width="3200" height="600" fill="#2A2F45"/>`;
      s = `<g transform="translate(-240 -110)">${M.langitKota(2400, 1300, T, { malam: 1 })}</g><rect x="-600" y="900" width="3400" height="700" fill="#2A2F45"/>`;
      s += tiangPLN(330, 380, T, { percik: pr }) + `<path d="M385 380 Q560 430 690 470" stroke="#1E2236" stroke-width="5" fill="none"/>`;
      s += M.gedungMal(1150, 910, 0.8, T, { lantai: 4, maks: 4, tinggiLantai: 160, lebar: 1100, penampang: 1, ramai: 1, gelap: g, diam: g });
      if (g > 0.3) s += Array.from({ length: 12 }, (_, i) => { const x = 760 + (i % 6) * 150 + (i * 37) % 50, y = 900 - Math.floor(i / 6) * 128 * 2 - 75; return `<ellipse cx="${x}" cy="${y}" rx="3" ry="4" fill="#FFFFFF" opacity="${fx(g)}"/><ellipse cx="${x + 10}" cy="${y}" rx="3" ry="4" fill="#FFFFFF" opacity="${fx(g)}"/>`; }).join("");
      return kam(svgW(s), c, getar(T, padamT, 16)) + `<div style="position:absolute;inset:0;background:${GELAP};opacity:${fx(0.35 * g)}"></div>` + KP.efekKata(T, padamT, "JEGLEG!", 1200, 300, { uk: 130, warna: "#FFFFFF" });
    } });
    // 2. gelap total: siluet, nabrak manekin, anak nangis
    A.push({ t: m(k.gelap) - 0.25, tr: "silang", d: 0.4, f: (T) => {
      const tb1 = m(k.nabrak) + 0.25, maju = halus(lin(T, m(k.orang) - 0.5, tb1)), mund = halus(lin(T, tb1, tb1 + 0.5)), oleng = Math.sin(lin(T, tb1, tb1 + 1.6) * Math.PI * 3) * 12 * (1 - lin(T, tb1, tb1 + 1.6));
      const c = KP.jalur(T, { cx: 860, cy: 600, z: 1.1 }, [[m(k.gelap), m(k.nabrak), { cx: 760, cy: 620, z: 1.25 }], [m(k.anak) - 0.3, m(k.nangis), { cx: 1260, cy: 640, z: 1.3 }]]);
      let s = atrium(T, {});
      s += siluet(380, 900, 2.4, T, { fase: 1, lihat: 2 }) + siluet(1500, 900, 2.3, T, { fase: 2, arah: -1 }) + siluet(1650, 905, 2.4, T, { fase: 3, lihat: -2 });
      s += manekin(880, 900, 2.4, oleng) + siluet(lerp(560, 760, maju) - 40 * mund, 905, 2.5, T, { jalan: maju < 1 ? 1 : 0, fase: 4, mataBesar: T > tb1, rot: -6 * mund });
      // anak kecil menangis
      const nangis = halus(lin(T, m(k.anak) - 0.2, m(k.nangis)));
      s += siluet(1270, 905, 1.5, T, { fase: 5, warna: "#3D4A8A" }) + siluet(1150, 900, 2.5, T, { fase: 6, lihat: 3 });
      if (nangis > 0) s += [0, 1].map((i) => { const u = (T * 1.6 + i * 0.5) % 1; return `<ellipse cx="${1270 + (i ? 12 : -12) * 1.5}" cy="${f1(905 - 186 + u * 60)}" rx="5" ry="8" fill="${C.airT}" opacity="${fx(nangis * (1 - u))}"/>`; }).join("") + `<ellipse cx="1270" cy="${905 - 175}" rx="7" ry="${f1(5 + 3 * Math.abs(Math.sin(T * 9)))}" fill="#0A0E1E" opacity="${fx(nangis)}"/>`;
      return kam(svgW(s), c, getar(T, tb1, 10, 0.4)) + cahayaRuang(0.6) + KP.efekKata(T, tb1, "DUK!", 760, 330, { uk: 110, warna: "#FFFFFF" }) + KP.efekKata(T, m(k.nangis) - 0.2, "HUAAA!", 1260, 300, { uk: 90, warna: "#BFE8FF", rot: 5, lama: 1.4 });
    } });
    // 3. kasir panik, mesin kasir mati, antrean bubar
    A.push({ t: m(k.kasir) - 0.3, f: (T) => {
      const bub = halus(lin(T, m(k.antrean) - 0.1, m(k.bubar) + 0.5)), ketuk = Math.abs(Math.sin(T * 11)) * (T > m(k.mesin) - 0.2 ? 1 : 0);
      const c = KP.jalur(T, { cx: 860, cy: 600, z: 1.0 }, [[m(k.kasir), m(k.mati), { cx: 760, cy: 580, z: 1.2 }], [m(k.antrean) - 0.2, m(k.bubar) + 0.4, { cx: 960, cy: 600, z: 1.0 }]]);
      let s = atrium(T, {});
      s += siluet(620, 840, 2.3, T, { fase: 2, mataBesar: true, tangan: [32, f1(-96 + ketuk * 12)] });
      s += `<rect x="420" y="760" width="560" height="160" rx="10" fill="#273063"/><rect x="400" y="745" width="600" height="22" rx="6" fill="#323C74"/><rect x="660" y="660" width="150" height="96" rx="8" fill="#2B3260"/><rect x="672" y="672" width="126" height="64" rx="4" fill="#06080F"/><rect x="690" y="756" width="90" height="14" fill="#2B3260"/>`;
      s += `<text x="740" y="620" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="70" fill="#FFFFFF" opacity="${fx(halus(lin(T, m(k.mati) - 0.2, m(k.mati) + 0.2)))}">?</text>`;
      for (let i = 0; i < 5; i++) { const x0 = 1140 + i * 150, arah = i % 2 ? 1 : -1, x = x0 + bub * arah * (300 + i * 120) * (i === 0 ? -0.2 : 1), y = 905 + bub * (i % 3) * 10;
        s += siluet(x, y, 2.3, T, { fase: i + 7, jalan: bub > 0.02 && bub < 0.98 ? 1 : 0, arah: bub > 0.02 ? arah : -1, mataBesar: bub > 0.3 }); }
      return kam(svgW(s), c) + cahayaRuang(0.6);
    } });
    // 4. Nadia: "Tenang! Semua nyalain senter HP aja!" — HP diangkat, sorot menerangi wajah
    A.push({ t: m(k.tenang) - 0.35, f: (T) => {
      const X = 760, Y = 1070, H = 640, hx = X + (330 - 200) * H / 520, hy = Y + (230 - 500) * H / 520, sn = halus(lin(T, m(k.senter) - 0.1, m(k.senter) + 0.25));
      const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.0 }, [[m(k.tenang), k.aja.s + 0.4, { cx: 900, cy: 520, z: 1.08 }]]);
      let s = atrium(T, {}) + siluet(1350, 900, 2.3, T, { fase: 1, lihat: -3 }) + siluet(1560, 905, 2.4, T, { fase: 2, lihat: -3 }) + siluet(220, 905, 2.3, T, { fase: 3, lihat: 3 });
      const sorot = `<path d="M${f1(hx)} ${f1(hy)} L${f1(hx + 700)} ${f1(hy - 520)} L${f1(hx + 900)} ${f1(hy - 140)}Z" fill="#FFF8D8" opacity="${fx(0.35 * sn)}"/><circle cx="${f1(hx)}" cy="${f1(hy)}" r="${f1(40 + 50 * sn)}" fill="#FFFFFF" opacity="${fx(0.5 * sn)}"/>`;
      const hp = `<g transform="translate(${f1(hx)} ${f1(hy)}) rotate(-20)"><rect x="-18" y="-34" width="36" height="64" rx="7" fill="${C.karet}"/><circle cx="0" cy="-22" r="6" fill="${mix("#555", "#FFFFFF", sn)}"/></g>`;
      return kam(svgW(s), c) + cahayaRuang(0.55) + kam(KP.nadia(nadA(T), X, Y, H, { gelap: 0.3 }) + svgW(`<ellipse cx="${X}" cy="${f1(Y - H * 0.62)}" rx="${f1(H * 0.3)}" ry="${f1(H * 0.25)}" fill="#FFF3C4" opacity="${fx(0.18 * sn)}"/>` + hp + sorot), c);
    } });
    // 5. ribuan senter nyorot ke segala arah → tambah silau, Tebe menyipit
    A.push({ t: m(k.ribuan) - 0.3, f: (T) => {
      const nb = halus(lin(T, m(k.ribuan) - 0.2, m(k.nyorot) + 0.3)), silau = halus(lin(T, m(k.malah) - 0.2, m(k.silau) + 0.2));
      const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.05 }, [[m(k.ribuan), m(k.silau) + 0.5, { cx: 960, cy: 600, z: 1.22 }]]);
      let s = atrium(T, {}), sinar = "";
      const r = acak(17);
      for (let i = 0; i < 14; i++) {
        const x = 80 + r() * 1760, y = 760 + r() * 160, sc = 1.6 + r() * 1.0, sp = 0.6 + r() * 1.4, ph = r() * 6, show = KP.cl(nb * 14 - i);
        if (i < 9) s += siluet(x, y + 140, sc, T, { fase: i, tangan: [26, -150], mata: 1 });
        if (show <= 0) continue;
        const hx = x + 26 * sc * 0.0 + 14 * sc, hy = y + 140 - 150 * sc, a = -Math.PI / 2 + Math.sin(T * sp + ph) * 1.1, L = 1500;
        sinar += `<path d="M${f1(hx)} ${f1(hy)} L${f1(hx + Math.cos(a - 0.12) * L)} ${f1(hy + Math.sin(a - 0.12) * L)} L${f1(hx + Math.cos(a + 0.12) * L)} ${f1(hy + Math.sin(a + 0.12) * L)}Z" fill="#FFF8D8" opacity="${fx(0.16 * show)}"/><circle cx="${f1(hx)}" cy="${f1(hy)}" r="12" fill="#FFFFFF" opacity="${fx(show)}"/>`;
      }
      const kilat = silau * (0.35 + 0.25 * Math.max(0, Math.sin(T * 9)) + 0.2 * Math.max(0, Math.sin(T * 5.3 + 1)));
      const td = KP.masuk(T, m(k.ribuan) - 0.4, null, { dari: "bawah", jarak: 400 }), nd = KP.masuk(T, m(k.ribuan) - 0.6, m(k.jadi) + 0.1, { dari: "kanan", jarak: 500 });
      const tbp = T > m(k.nyorot) ? { mataBuka: 0.18, alisK: -0.4, alisN: -0.4, senyum: -0.5, tanganN: [250, 150], bentukN: "buka", tekukN: 1 } : null;
      return kam(svgW(s + sinar), c) + tokoh(KP.tebe(tb(T, tbp), 900, 1080, 520), td) + tokoh(KP.nadia(nadA(T), 1640, 1075, 520, { gelap: 0.3 }), nd)
        + `<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 40%, rgba(255,250,225,${fx(kilat)}) 0%, rgba(255,250,225,${fx(kilat * 0.4)}) 45%, rgba(255,250,225,0) 80%)"></div>`;
    } });
    // 6–10. ruang mesin: Tebe dorong genset → satpam ngantuk → sakelar otomatis + mata pengawas → PLN putus → genset nyala → aliran pindah
    A.push({ t: m(k.jadi) - 0.3, f: (T) => {
      const gx = lerp(300, 1500, halus(lin(T, m(k.jadi) + 0.1, m(k.gedungmu) + 0.2))), pnl = halus(lin(T, m(k.sakelar) - 0.1, m(k.sakelar) + 0.45));
      const putus = m(k.putus), pln = 1 - halus(lin(T, putus - 0.2, putus + 0.35)), mm = halus(lin(T, m(k.ngerasa) - 0.1, m(k.ngerasa) + 0.15)) * (1 - halus(lin(T, m(k.dipindah) + 0.6, m(k.dipindah) + 1)));
      const ny = halus(lin(T, m(k.gensetnya) + 0.15, m(k.dinyalain) + 0.1)), pd = lin(T, m(k.dipindah) - 0.05, m(k.dipindah) + 0.45), mt = Math.max(pln, halus(lin(T, m(k.dipindah) + 0.45, m(k.dipindah) + 0.9)));
      const c = KP.jalur(T, { cx: 700, cy: 560, z: 1.0 }, [
        [m(k.jadi), m(k.gedungmu) + 0.3, { cx: 1300, cy: 560, z: 1.0 }], [m(k.ini) - 0.1, m(k.genset), { cx: 1480, cy: 640, z: 1.25 }], [m(k.tapi) + 0.1, m(k.nunggu) + 0.2, { cx: 2020, cy: 640, z: 1.25 }],
        [m(k.jadi2) - 0.1, m(k.sakelar) + 0.2, { cx: 860, cy: 520, z: 1.15 }], [m(k.ngawasin) - 0.2, m(k.en) + 0.1, { cx: 660, cy: 450, z: 1.0 }],
        [m(k.ngerasa) - 0.3, m(k.ngerasa) + 0.2, { cx: 900, cy: 480, z: 1.25 }], [m(k.gensetnya) - 0.2, m(k.dinyalain), { cx: 1300, cy: 600, z: 1.05 }],
        [m(k.terus) - 0.2, m(k.dipindah), { cx: 920, cy: 520, z: 1.3 }], [m(k.tanpa) - 0.2, m(k.manusia) + 0.2, { cx: 1900, cy: 600, z: 1.1 }]]);
      const tx = T < m(k.jadi2) ? gx - 330 : lerp(gx - 330 - 0, 1120, halus(lin(T, m(k.jadi2), m(k.sakelar) - 0.1)));
      const isi = svgW(ruangMesin(T, { gensetX: gx, panel: pnl, pln, percik: Math.sin(Math.PI * lin(T, putus - 0.1, putus + 0.35)), mataMerah: mm, garisAwas: halus(lin(T, m(k.ngawasin) - 0.2, m(k.ngawasin) + 0.3)) * (1 - lin(T, putus - 0.2, putus)), lirik: 1,
        nyala: ny, pindah: pd, mallTerang: mt, tidur: 1 }) + M.asap(1660, 600, 1.2, T, Math.sin(Math.PI * lin(T, m(k.gensetnya) + 0.2, m(k.dinyalain) + 1.4)) * 1.2)
        + (T > m(k.ini) - 0.2 && T < m(k.tapi) ? `<circle cx="1500" cy="780" r="${f1(250 + 8 * Math.sin(T * 5))}" fill="none" stroke="${C.kuning}" stroke-width="8" stroke-dasharray="20 14" stroke-dashoffset="${f1(-T * 50)}" opacity="${fx(halus(lin(T, m(k.ini), m(k.genset))) * (1 - lin(T, m(k.tapi) - 0.3, m(k.tapi))))}"/>` : ""))
        + KP.tebe(tb(T), tx, 905, 330);
      return kam(isi, c, getar(T, m(k.gensetnya) + 0.2, 8, 0.6)) + KP.efekKata(T, m(k.ngerasa) - 0.05, "!", 1040, 250, { uk: 140, warna: C.merah, rot: 0 })
        + KP.efekKata(T, m(k.gensetnya) + 0.25, "BRRRM!", 1350, 260, { uk: 110 }) + KP.efekKata(T, m(k.dipindah) + 0.15, "KLAK!", 1180, 300, { uk: 100, warna: "#FFFFFF" });
    } });
    // 11. stopwatch: lampu balik sebelum 10 detik
    A.push({ t: m(k.standar) - 0.3, f: (T) => {
      const t0 = m(k.standar), dtk = 8.6 * lin(T, t0, k.detik.s - 0.2), balik = halus(lin(T, k.detik.s - 0.6, k.detik.s - 0.1));
      const c = KP.jalur(T, { cx: 900, cy: 560, z: 1.0 }, [[t0, k.detik.s + 0.3, { cx: 960, cy: 540, z: 1.06 }, (x) => x]]);
      let s = `<g transform="translate(-240 -110)">${M.langitKota(2400, 1300, T, { malam: 1 })}</g><rect x="-600" y="900" width="3400" height="700" fill="#2A2F45"/>`;
      s += M.gedungMal(700, 910, 0.75, T, { lantai: 4, maks: 4, tinggiLantai: 160, lebar: 1000, penampang: 1, ramai: 0.9, gelap: 1 - balik, diam: 1 - balik });
      const sw = svgW(stopwatch(1450, 520, 230, dtk, T));
      return kam(svgW(s), c) + `<div style="position:absolute;inset:0;background:${GELAP};opacity:${fx(0.3 * (1 - balik))}"></div>` + sw;
    } });
    // 12. sepuluh detik gelap tetap lama → orang tersandung bangku; Tebe angkat satu jari
    A.push({ t: m(k.tapi2) - 0.3, f: (T) => {
      const t0 = m(k.tapi2), jatuh = m(k.lama) - 0.2, j = halus(lin(T, jatuh, jatuh + 0.35)), dtk = 2 + 0.9 * (T - t0);
      const c = KP.jalur(T, { cx: 960, cy: 600, z: 1.08 }, [[t0, jatuh + 0.3, { cx: 1100, cy: 640, z: 1.22 }], [m(k.jadi3) - 0.2, m(k.satu), { cx: 820, cy: 560, z: 1.1 }]]);
      let s = atrium(T, {}) + `<rect x="1040" y="840" width="300" height="24" rx="8" fill="#2C356A"/><rect x="1060" y="864" width="18" height="44" fill="#2C356A"/><rect x="1302" y="864" width="18" height="44" fill="#2C356A"/>`;
      s += siluet(lerp(880, 1110, halus(lin(T, t0, jatuh))), 905 - 30 * j, 2.4, T, { jalan: T < jatuh ? 1 : 0, rot: 70 * j, fase: 3, mataBesar: j > 0.1 }) + siluet(1600, 905, 2.3, T, { fase: 5, lihat: -3 });
      const td = KP.masuk(T, t0 - 0.2, null, { dari: "kiri", jarak: 500 });
      const jari = T > m(k.satu) - 0.15 ? { tanganN: [282, 140], bentukN: "tunjuk", tekukN: 1 } : null;
      return kam(svgW(s), c, getar(T, jatuh + 0.3, 10, 0.4)) + cahayaRuang(0.6) + tokoh(svgW(`<ellipse cx="520" cy="820" rx="260" ry="300" fill="#FFF3C4" opacity=".12"/>`) + KP.tebe(tb(T, jari), 520, 1050, 440), td)
        + svgW(`<g opacity="${fx(halus(lin(T, t0 - 0.2, t0 + 0.3)))}">${stopwatch(1680, 250, 110, dtk, T)}</g>`) + KP.efekKata(T, jatuh + 0.3, "GUBRAK!", 1200, 430, { uk: 110, warna: "#FFFFFF" });
    } });
    // 13–14. lampu darurat & tanda keluar tembus pandang: baterai di dalam → listrik putus → langsung nyala
    A.push({ t: m(k.lampu) - 0.3, f: (T) => {
      const pt = m(k.putus2), pl = 1 - halus(lin(T, pt - 0.2, pt + 0.3)), ny = halus(lin(T, pt - 0.05, pt + 0.45)), bt = halus(lin(T, m(k.baterai) - 0.2, m(k.baterai) + 0.3));
      const c = KP.jalur(T, { cx: 960, cy: 460, z: 1.0 }, [[m(k.lampu) - 0.3, m(k.darurat) + 0.2, { cx: 720, cy: 400, z: 1.35 }], [m(k.eksit) - 0.2, m(k.baterai) - 0.1, { cx: 1250, cy: 420, z: 1.35 }], [m(k.baterai) + 0.4, m(k.begitu2) + 0.2, { cx: 960, cy: 460, z: 1.1 }], [pt + 0.3, m(k.baterainya) + 0.3, { cx: 960, cy: 520, z: 1.0 }], [m(k.baterainya) + 0.1, m(k.baterainya) + 5, { cx: 920, cy: 500, z: 1.22 }, (x) => x]]);
      let s = `<rect x="-400" y="-400" width="2720" height="1880" fill="${C.dinding}"/><rect x="-400" y="-400" width="2720" height="560" fill="#E9DCC8"/><rect x="-400" y="860" width="2720" height="800" fill="#CDB89A"/>`;
      s += M.kabelAlir([[-300, 120], [620, 120], [620, 250]], T, { k: pl, warna: C.kuning }) + M.kabelAlir([[620, 120], [1300, 120], [1300, 280]], T, { k: pl, warna: C.kuning });
      const gel = `<rect x="-400" y="-400" width="2720" height="1880" fill="${GELAP}" opacity="${fx(0.82 * (1 - pl))}"/>`;
      let lampu = M.lampuDarurat(620, 330, 2.2, T, { nyala: ny }) + M.tandaKeluar(1300, 400, 1.6, T, { nyala: 0.35 + 0.65 * Math.max(pl * 0.6, ny) });
      lampu += `<rect x="${620 - 154}" y="${330 - 88}" width="308" height="96" rx="18" fill="#BFE8FF" opacity="${fx(0.35 * bt)}"/><rect x="${1300 - 128}" y="${400 - 70}" width="256" height="140" rx="16" fill="#BFE8FF" opacity="${fx(0.3 * bt)}"/>`;
      const lvl = 1 - 0.25 * lin(T, pt, pt + 4);
      lampu += `<g opacity="${fx(bt)}">${baterai(620, 300, 1.0 * (0.8 + 0.2 * bt), lvl, T, ny)}${baterai(1300, 420, 0.8 * (0.8 + 0.2 * bt), lvl, T, ny)}</g>`;
      const cin = bt * (1 - lin(T, m(k.begitu2) - 0.3, m(k.begitu2)));
      lampu += cin > 0.01 ? `<circle cx="620" cy="300" r="120" fill="none" stroke="${C.teal}" stroke-width="7" stroke-dasharray="18 12" opacity="${fx(cin)}"/><circle cx="1300" cy="420" r="110" fill="none" stroke="${C.teal}" stroke-width="7" stroke-dasharray="18 12" opacity="${fx(cin)}"/>` : "";
      if (ny > 0) lampu += `<ellipse cx="620" cy="900" rx="520" ry="60" fill="#FFF6D0" opacity="${fx(0.25 * ny)}"/>`;
      return kam(svgW(s + gel + lampu), c) + KP.efekKata(T, pt + 0.05, "KLIK!", 960, 230, { uk: 100, warna: "#FFFFFF" });
    } });
    // 15. lorong gelap, jalur terang ke tanda keluar
    A.push({ t: m(k.jalan) - 0.3, f: (T) => {
      const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.0 }, [[m(k.jalan) - 0.3, m(k.makanya), { cx: 1000, cy: 470, z: 1.42 }, (x) => x]]);
      const sor = halus(lin(T, m(k.walaupun) - 0.1, m(k.semua))) * 0.6;
      return kam(svgW(koridor(T, { nyala: 1, t0: m(k.jalan) - 2 }) + `<g opacity="${fx(sor)}"><path d="M60 300 L700 420 L700 900 L60 1080Z" fill="none" stroke="${C.merah}" stroke-width="6" stroke-dasharray="16 12"/><path d="M1860 300 L1220 420 L1220 900 L1860 1080Z" fill="none" stroke="${C.merah}" stroke-width="6" stroke-dasharray="16 12"/></g>`), c);
    } });
    // 16. mal hampir nggak pernah gelap lama: lampu balik lantai demi lantai
    A.push({ t: m(k.makanya) - 0.3, f: (T) => {
      const c = KP.jalur(T, { cx: 960, cy: 600, z: 1.08 }, [[m(k.makanya), m(k.cahayanya), { cx: 960, cy: 540, z: 1.0 }, (x) => x]]);
      let s = `<g transform="translate(-240 -110)">${M.langitKota(2400, 1300, T, { malam: 1 })}</g><rect x="-600" y="900" width="3400" height="700" fill="#2A2F45"/>`;
      s += M.gedungMal(960, 930, 0.85, T, { lantai: 4, maks: 4, tinggiLantai: 160, lebar: 1300, penampang: 1, ramai: 1 });
      const t0 = m(k.hampir || k.makanya) + 0.6;
      for (let i = 0; i < 4; i++) { const g = 1 - halus(lin(T, t0 + i * 0.4, t0 + i * 0.4 + 0.35)); if (g > 0.01) s += `<rect x="${960 - 0.85 * 660}" y="${930 - 0.85 * 160 * (i + 1)}" width="${0.85 * 1320}" height="${0.85 * 160}" fill="${GELAP}" opacity="${fx(0.85 * g)}"/>`;
        const kl = Math.sin(Math.PI * lin(T, t0 + i * 0.4, t0 + i * 0.4 + 0.5)); if (kl > 0.01) s += `<rect x="${960 - 0.85 * 660}" y="${930 - 0.85 * 160 * (i + 1)}" width="${0.85 * 1320}" height="${0.85 * 160}" fill="#FFF6D8" opacity="${fx(0.3 * kl)}"/>`; }
      return kam(svgW(s), c);
    } });
    // 17. atrium terang lagi, Tebe "!" dan pengunjung lega
    A.push({ t: m(k.cahayanya) - 0.3, f: (T) => {
      const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.0 }, [[m(k.cahayanya) - 0.3, m(k.cahayanya) + 4, { cx: 960, cy: 600, z: 1.1 }, (x) => x]]);
      let s = atrium(T, { terang: 1 }) + M.kerumunan(-100, 2000, 905, 2.1, T, { n: 7, seed: 9, jalan: 0.6 });
      return kam(svgW(s) + KP.tebe(tb(T), 1180, 980, 400), c);
    } });
    k.hampir = null;
    return { A, k };
  }

  let _s = null;
  const siap = () => (_s || (_s = susun(babA(N))));
  BABF[N] = {
    judul: "PLN padam", sorot: "padam",
    get fase() { const B = babA(N), k = siap().k; return [{ u: 0, label: "MASALAH" }, { u: k.jadi.m - B, label: "SOLUSI", judul: "Mesin listrik sendiri", sorot: "sendiri" },
      { u: k.genset.m - B, label: "SOLUSI", judul: "Genset & sakelar otomatis", sorot: "otomatis" }, { u: k.jadi3.m - B, label: "SOLUSI", judul: "Baterai sendiri", sorot: "Baterai" }]; },
    get adegan() { const B = babA(N); return siap().A.map((a) => ({ u: a.t - B, tr: a.tr, d: a.d, f: (T) => a.f(T) })); },
    get efek() { const B = babA(N), k = siap().k; return [
      { u: k.padam.m - B - 0.03, sfx: "dug", vol: 0.6 }, { u: k.nabrak.m - B + 0.22, sfx: "brak", vol: 0.45 }, { u: k.gensetnya.m - B + 0.2, sfx: "bzzt", vol: 0.4 },
      { u: k.dipindah.m - B + 0.12, sfx: "klang", vol: 0.45 }, { u: k.putus2.m - B + 0.03, sfx: "klik", vol: 0.5 }, { u: k.dirancang.m - B, sfx: "ding", vol: 0.35 },
    ]; },
  };
})();
