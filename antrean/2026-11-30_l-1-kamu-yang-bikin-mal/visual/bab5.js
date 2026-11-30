/* bab5.js — API DI DAPUR → SPRINKLER (naskah.json adegan 81–99). Pemilik: Kiki (30 Nov 2026). Hanya ubah file ini.
 * Semua waktu = waktu kata (kursor berurutan di W.kata mulai awal bab), jadi bab tetap pas bila batas bab bergeser.
 * Satu dunia "lantai 3": warung makan (x 0–1700) + toko baju sebelah (x 1760–3300), plafon dengan pipa & kepala sprinkler.
 * Dibungkus IIFE supaya nama lokal tidak bentrok dengan file bab lain. */
(() => {
  // kamera "napas": dorong pelan terus-menerus (hanya zoom-in 0-9%) supaya layar tidak monoton/tersendat (cek_mulus)
  const KP = Object.assign({}, window.KP, { jalur: (T, a, s) => { const v = window.KP.jalur(T, a, s); v.z = (v.z ?? 1) * (1.07 + 0.04 * Math.sin(T * 1.3) + 0.025 * Math.sin(T * 2.1 + 1)); return v; } });
  const N = 5, C = M.C;
  const f1 = (v) => (Math.round(v * 10) / 10).toString();
  const nm = (s) => s.toLowerCase().replace(/[^a-z0-9\-]/g, "");
  const kursor = (t0) => { let i = 0; while (i < W.kata.length && W.kata[i].m < t0 - 0.05) i++;
    return (w) => { for (let j = i; j < W.kata.length; j++) if (nm(W.kata[j].kata) === nm(w)) { i = j + 1; return W.kata[j]; } return { m: t0, s: t0, hilang: w }; }; };
  const acak = (b) => { let s = b; return () => (s = (s * 9301 + 49297) % 233280) / 233280; };
  const oExp = KP.oExp, mix = KP.mix;
  const svgW = (s) => `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;overflow:visible">${s}</svg>`;

  // ---------- aset lokal ----------
  const KEPALA = [420, 820, 1220, 2050, 2450, 2850], WAJAN = 820, PLAF = 230;
  function semburan(x, y0, y1, T, k, lebar = 150, seed = 3) {
    if (k <= 0.01) return ""; const r = acak(seed); let s = `<path d="M${x - 20} ${y0} L${x - lebar} ${y1} L${x + lebar} ${y1} L${x + 20} ${y0}Z" fill="${C.air}" opacity="${(0.16 * k).toFixed(3)}"/>`;
    for (let i = 0; i < 34; i++) { const a = r() * 2 - 1, per = 0.42 + r() * 0.25, u = ((T + r() * 3) % per) / per, yy = y0 + (y1 - y0) * u, xx = x + a * (20 + (lebar - 20) * u);
      s += `<line x1="${f1(xx)}" y1="${f1(yy)}" x2="${f1(xx + a * 6)}" y2="${f1(yy + 26)}" stroke="${C.airT}" stroke-width="4" stroke-linecap="round" opacity="${(k * 0.85 * (1 - u * 0.5)).toFixed(3)}"/>`; }
    return s;
  }
  function uap(x, y, s, T, k) {
    if (k <= 0.01) return ""; let o = "";
    for (let i = 0; i < 7; i++) { const u = (T * 0.55 + i / 7) % 1; o += `<circle cx="${f1(x + Math.sin(i * 2.3 + T) * 50 * s)}" cy="${f1(y - u * 260 * s)}" r="${f1((26 + u * 50) * s)}" fill="#F4F7FB" opacity="${(k * (1 - u) * 0.55).toFixed(3)}"/>`; }
    return o;
  }
  const cincin = (x, y, r, k, warna = C.teal, T = 0) => (k <= 0.01 ? "" : `<circle cx="${x}" cy="${y}" r="${f1(r * (0.85 + 0.15 * k))}" fill="none" stroke="${warna}" stroke-width="7" stroke-dasharray="18 12" stroke-dashoffset="${f1(-T * 40)}" opacity="${(0.9 * k).toFixed(3)}"/>`);
  function koki(x, y, s, T, o = {}) {
    const hy = y - 124 * s;
    return M.pengunjung(x, y, s, T, { warna: 2, jalan: o.jalan || 0, arah: o.arah || 1 })
      + `<g transform="translate(${f1(x)} ${f1(hy)}) scale(${s})"><rect x="-13" y="-38" width="26" height="22" rx="4" fill="#FFFFFF"/><circle cx="-9" cy="-40" r="10" fill="#FFFFFF"/><circle cx="2" cy="-46" r="11" fill="#FFFFFF"/><circle cx="11" cy="-39" r="9" fill="#FFFFFF"/></g>`;
  }
  function wajanKompor(T, panas, api, padam) {
    let s = `<rect x="560" y="770" width="640" height="130" fill="#8C6A52"/><rect x="545" y="752" width="670" height="22" rx="6" fill="#A9826A"/>`;
    s += `<rect x="720" y="734" width="200" height="20" rx="4" fill="${C.karet}"/>`;
    if (api < 0.05 && padam < 0.5) s += `<path d="M770 734 q8 -16 16 0 q8 -18 16 0 q8 -16 16 0 q8 -18 16 0 q8 -16 16 0 q8 -18 16 0" fill="#5FB3F0" opacity=".9"/>`;
    s += `<path d="M725 712 Q820 790 915 712 Z" fill="#2E2F38"/><rect x="905" y="706" width="90" height="10" rx="5" fill="#2E2F38"/>`;
    s += `<ellipse cx="820" cy="716" rx="78" ry="8" fill="${mix("#E8B04A", "#FF6A2A", panas)}" opacity="${padam > 0.5 ? 0.4 : 1}"/>`;
    if (panas > 0.05 && api < 0.2) s += M.gelombangPanas(760, 600, 880, 700, T, panas) + M.asap(820, 690, 0.45, T, panas * 0.7);
    return s;
  }
  function tombolMerah(x, y, T, sarang) {
    let s = `<rect x="${x - 60}" y="${y - 70}" width="120" height="140" rx="14" fill="${C.merahG}"/><circle cx="${x}" cy="${y}" r="38" fill="${C.merah}"/><circle cx="${x - 10}" cy="${y - 10}" r="12" fill="#fff" opacity=".35"/>`;
    if (sarang > 0) s += `<g opacity="${sarang.toFixed(3)}" stroke="#FFFFFF" stroke-width="2.5" fill="none">${[0, 1, 2, 3, 4, 5].map((i) => `<line x1="${x - 60}" y1="${y - 70}" x2="${f1(x - 60 + Math.cos(i * 0.31) * 90)}" y2="${f1(y - 70 + Math.sin(i * 0.31) * 90)}"/>`).join("")}${[30, 55, 80].map((r) => `<path d="M${x - 60 + r} ${y - 70} Q${f1(x - 60 + r * 0.8)} ${f1(y - 70 + r * 0.45)} ${x - 60} ${y - 70 + r}"/>`).join("")}</g>`;
    return s;
  }
  function bajuRak(T, x0, x1) {
    let s = `<rect x="${x0}" y="520" width="${x1 - x0}" height="10" rx="5" fill="${C.logamG}"/><rect x="${x0 + 10}" y="520" width="10" height="380" fill="${C.logamG}"/><rect x="${x1 - 20}" y="520" width="10" height="380" fill="${C.logamG}"/>`;
    for (let i = 0; i < 6; i++) { const x = x0 + 70 + i * ((x1 - x0 - 140) / 5), gy = Math.sin(T * 1.6 + i) * 2.5, w = C.toko[(i + 1) % C.toko.length];
      s += `<g transform="rotate(${f1(gy)} ${f1(x)} 525)"><path d="M${x} 525 l0 14" stroke="${C.logamG}" stroke-width="4"/><path d="M${x - 50} 560 l30 -20 h40 l30 20 l-16 26 l-14 -8 v120 h-60 v-120 l-14 8z" fill="${w}"/></g>`; }
    return s;
  }
  // dunia lantai 3. o: {api, padam, panas[], pecah[], pipa 0..1, kepala 0..1 (muncul), cincin:[k..], cincinW, koki:{x,y}, lampu, basah, sarang}
  function dunia(T, o = {}) {
    let s = `<rect x="-1200" y="-900" width="5800" height="3200" fill="${C.dinding}"/>`;
    s += `<rect x="-1200" y="-900" width="2900" height="2900" fill="${C.dinding}"/><rect x="1760" y="-900" width="2800" height="2900" fill="${mix(C.toko[4], "#FFFFFF", 0.72)}"/>`;
    for (let r = 0; r < 4; r++) for (let c = 0; c < 18; c++) s += `<rect x="${-20 + c * 96 + (r % 2) * 48}" y="${560 + r * 48}" width="90" height="42" rx="3" fill="${C.dinding2}" opacity=".8"/>`;
    s += `<rect x="1700" y="-900" width="60" height="2900" fill="${C.dindingG}"/>`;
    s += `<rect x="1880" y="380" width="260" height="110" rx="10" fill="${mix(C.toko[4], "#FFFFFF", 0.4)}"/>`; // cermin/papan toko tanpa tulisan
    s += bajuRak(T, 1950, 2700);
    s += `<rect x="60" y="430" width="380" height="16" rx="4" fill="${C.dindingG}"/>` + [0, 1, 2].map((i) => `<path d="M${110 + i * 120} 430 q0 -70 50 -70 q50 0 50 70z" fill="${C.logamG}"/>`).join("");
    // lantai
    s += `<rect x="-1200" y="900" width="5800" height="1100" fill="#CDB89A"/><rect x="1760" y="900" width="2800" height="1100" fill="#DCCBB8"/>`;
    if (o.basah > 0) s += `<ellipse cx="${WAJAN}" cy="935" rx="${f1(330 * o.basah)}" ry="${f1(40 * o.basah)}" fill="${C.air}" opacity=".55"/><ellipse cx="${WAJAN - 60}" cy="930" rx="${f1(120 * o.basah)}" ry="${f1(10 * o.basah)}" fill="${C.airT}" opacity=".6"/>`;
    s += tombolMerah(300, 640, T, o.sarang || 0);
    // koki & pelanggan (koki di balik meja)
    const kk = o.koki || { x: 1050, y: 900 };
    s += koki(kk.x, kk.y, 2.3, T, { arah: kk.arah || 1, jalan: kk.jalan });
    s += M.pengunjung(1420, 905, 2.3, T, { warna: 5, arah: -1, tas: true });
    if (o.ngobrol) s += [0, 1, 2].map((i) => `<circle cx="${1300 + i * 26}" cy="${f1(560 - Math.abs(Math.sin(T * 5 + i)) * 8)}" r="9" fill="#fff" opacity="${(0.9 * o.ngobrol).toFixed(3)}"/>`).join("") + `<path d="M1270 530 h110 a26 26 0 0 1 0 60 h-70 l-20 18 v-18 h-20 a30 30 0 0 1 0 -60z" fill="#fff" opacity="${(0.0 + 0.35 * o.ngobrol).toFixed(3)}"/>`;
    // penjaga toko baju (di balik meja) menyeruput teh
    s += M.pengunjung(3010, 900, 2.0, T, { warna: 6, arah: -1 });
    const cangkir = o.teh || 0, cy0 = 900 - 2.0 * 75, cy = cy0 - cangkir * 80;
    s += `<rect x="${f1(2965)}" y="${f1(cy)}" width="30" height="30" rx="5" fill="#FFFFFF"/><path d="M2995 ${f1(cy + 6)} q14 2 0 18" stroke="#fff" stroke-width="5" fill="none"/>` + uap(2980, cy - 6, 0.25, T, 1);
    s += `<rect x="2820" y="780" width="380" height="120" fill="${mix(C.toko[3], "#000", 0.15)}"/><rect x="2805" y="765" width="410" height="20" rx="6" fill="${C.toko[3]}"/>`;
    s += wajanKompor(T, o.panasMinyak || 0, o.api || 0, o.padam || 0);
    if ((o.api || 0) > 0.01) s += M.api(WAJAN, 718, 2.6, T, { k: o.api, padam: o.padam || 0 });
    else if (o.padam > 0) s += M.asap(WAJAN, 700, 0.8, T, o.padam * 0.5);
    s += uap(WAJAN, 680, 1.2, T, o.uap || 0);
    // plafon + jelaga
    s += `<rect x="-1200" y="-900" width="5800" height="${900 + PLAF}" fill="#E9DCC8"/><rect x="-1200" y="${PLAF - 14}" width="5800" height="14" fill="${C.dindingG}"/>`;
    if (o.jelaga > 0) s += `<ellipse cx="${WAJAN}" cy="${PLAF - 10}" rx="260" ry="70" fill="#5A4A44" opacity="${(0.35 * o.jelaga).toFixed(3)}"/>`;
    // lampu plafon
    const lp = o.lampu ?? 1;
    for (const lx of [620, 1420, 2250, 3050]) {
      const on = lx === 1420 ? lp : 1;
      s += `<rect x="${lx - 80}" y="${PLAF}" width="160" height="16" rx="6" fill="${mix("#8C8478", "#FFF6D8", on)}"/>` + (on > 0.05 ? `<path d="M${lx - 80} ${PLAF + 16} L${lx - 220} 900 L${lx + 220} 900 L${lx + 80} ${PLAF + 16}Z" fill="#FFF6D8" opacity="${(0.12 * on).toFixed(3)}"/>` : "");
    }
    // pipa merah + kepala sprinkler
    const pp = o.pipa ?? 1;
    if (pp > 0) s += `<rect x="-1200" y="${PLAF + 4}" width="${f1(5800 * pp)}" height="14" rx="7" fill="#C94A3A"/>`;
    KEPALA.forEach((x, i) => {
      const mk = o.kepala == null ? 1 : KP.cl((o.kepala - i * 0.16) / 0.2); if (mk <= 0.01) return;
      const pn = (o.panas || [])[i] || 0, pc = (o.pecah || [])[i] || 0;
      const sb = halus(pc) * (o.sembur ?? 1);
      s += `<g opacity="${mk.toFixed(3)}" transform="translate(${x} ${PLAF + 90}) scale(${(0.6 + 0.4 * halus(mk)).toFixed(3)}) translate(${-x} ${-(PLAF + 90)})">${M.sprinkler(x, PLAF + 88, 0.5, T, { panas: pn, pecah: pc, semprot: sb })}</g>`;
      if (sb > 0.02) s += semburan(x, PLAF + 130, 760, T, sb, 190, i + 2);
      if (o.cincin && o.cincin[i]) s += cincin(x, PLAF + 96, 64, o.cincin[i], o.cincinW || C.teal, T);
    });
    if (o.lingkarPanas > 0) s += `<circle cx="${WAJAN}" cy="${PLAF + 120}" r="${f1(230 * o.lingkarPanas)}" fill="${C.panas}" opacity="${(0.22 * o.lingkarPanas).toFixed(3)}"/><circle cx="${WAJAN}" cy="${PLAF + 120}" r="${f1(230 * o.lingkarPanas)}" fill="none" stroke="${C.api}" stroke-width="6" stroke-dasharray="14 10" opacity="${(0.8 * o.lingkarPanas).toFixed(3)}"/>`;
    return s;
  }
  function tangga(x, yAtas) {
    return `<path d="M${x - 80} 905 L${x - 40} ${yAtas} M${x + 80} 905 L${x + 40} ${yAtas}" stroke="${C.logamG}" stroke-width="14" stroke-linecap="round"/>` +
      [0.18, 0.4, 0.62, 0.84].map((k) => `<line x1="${f1(x - 80 + 40 * (1 - k) * 0 + 40 * k)}" y1="${f1(905 - (905 - yAtas) * k)}" x2="${f1(x + 80 - 40 * k)}" y2="${f1(905 - (905 - yAtas) * k)}" stroke="${C.logam}" stroke-width="10"/>`).join("") +
      `<rect x="${x - 60}" y="${yAtas - 12}" width="120" height="20" rx="6" fill="${C.logam}"/>`;
  }
  function termometer(x, y0, y1, suhu, T) {
    const k = KP.cl((suhu - 20) / 60), tinggi = y1 - y0, yIsi = y1 - k * tinggi, y68 = y1 - ((68 - 20) / 60) * tinggi;
    let s = `<rect x="${x - 34}" y="${y0 - 30}" width="68" height="${tinggi + 60}" rx="34" fill="#FFFFFF" opacity=".95"/><circle cx="${x}" cy="${y1 + 40}" r="58" fill="#FFFFFF"/>`;
    s += `<rect x="${x - 16}" y="${f1(yIsi)}" width="32" height="${f1(y1 - yIsi + 30)}" fill="${C.merah}"/><circle cx="${x}" cy="${y1 + 40}" r="42" fill="${C.merah}"/>`;
    for (let i = 0; i <= 6; i++) { const yy = y1 - (i / 6) * tinggi; s += `<rect x="${x + 40}" y="${f1(yy - 2)}" width="${i % 3 === 0 ? 30 : 18}" height="5" fill="#FFFFFF" opacity=".7"/>`; }
    s += `<rect x="${x - 70}" y="${f1(y68 - 4)}" width="140" height="8" rx="4" fill="${C.kuning}"/><text x="${x + 90}" y="${f1(y68 + 22)}" font-family="Poppins" font-weight="800" font-size="64" fill="${C.kuning}" stroke="#1E1E1E" stroke-width="8" paint-order="stroke">±68°C</text>`;
    s += `<text x="${x}" y="${y0 - 60}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="72" fill="#FFFFFF" stroke="#1E1E1E" stroke-width="8" paint-order="stroke">${Math.round(suhu)}°C</text>`;
    return s;
  }
  // gelembung pikiran Nadia: seluruh mal menyembur + banjir
  function gelembung(T, cx, cy, rx, ry, o) {
    const id = "b5gel";
    let isi = `<rect x="${cx - rx}" y="${cy - ry}" width="${rx * 2}" height="${ry * 2}" fill="${mix(C.langit[1], "#fff", 0.35)}"/>`;
    isi += M.gedungMal(cx, cy + ry * 0.86, 0.74, T, { lantai: 3, maks: 3, tinggiLantai: 170, lebar: 1320, penampang: 1, ramai: 0.9, atap: 1 });
    for (let i = 0; i < 3; i++) for (let j = 0; j < 7; j++) {
      const x = cx - 420 + j * 140, y = cy + ry * 0.86 - (i + 1) * 170 * 0.74 + 34;
      isi += M.sprinkler(x, y, 0.16, T, { panas: 1, pecah: o.sembur, semprot: o.sembur }) + semburan(x, y + 18, y + 96, T, o.sembur, 46, i * 7 + j);
    }
    if (o.banjir > 0) {
      const ya = lerp(cy + ry, cy - ry * 0.25, o.banjir);
      isi += `<rect x="${cx - rx}" y="${f1(ya)}" width="${rx * 2}" height="${f1(cy + ry - ya + 10)}" fill="${C.air}" opacity=".78"/>`;
      isi += `<path d="M${cx - rx} ${f1(ya)} ${Array.from({ length: 16 }, (_, i) => `q${f1(rx / 16)} ${f1(Math.sin(T * 3 + i) * 10)} ${f1(rx / 8)} 0`).join(" ")}" stroke="${C.airT}" stroke-width="6" fill="none"/>`;
      const px = cx - rx * 0.7 + o.apung * rx * 1.2, py = ya + 10 + Math.sin(T * 2.4) * 8;
      isi += `<g transform="rotate(${f1(Math.sin(T * 1.7) * 6)} ${f1(px)} ${f1(py)})"><ellipse cx="${f1(px)}" cy="${f1(py + 6)}" rx="62" ry="22" fill="${C.toko[4]}"/><ellipse cx="${f1(px)}" cy="${f1(py)}" rx="28" ry="9" fill="${C.air}"/>` +
        M.pengunjung(px, py + 4, 1.4, T, { warna: 3, tas: true }) + `<rect x="${f1(px - 46)}" y="${f1(py - 70)}" width="26" height="30" rx="4" fill="${C.toko[2]}"/></g>`;
    }
    const awan = `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}"/>` + [-0.7, -0.25, 0.25, 0.7].map((q) => `<circle cx="${f1(cx + q * rx)}" cy="${f1(cy - ry * 0.86)}" r="${f1(ry * 0.32)}"/><circle cx="${f1(cx + q * rx * 0.95)}" cy="${f1(cy + ry * 0.88)}" r="${f1(ry * 0.28)}"/>`).join("");
    return `<defs><clipPath id="${id}">${awan}</clipPath></defs><g fill="#FFFFFF">${awan.replace(/\/>/g, ' stroke="#FFFFFF" stroke-width="36"/>')}</g><g clip-path="url(#${id})">${isi}</g>`;
  }
  function denah(T, basah, sorot) {
    let s = `<rect x="-400" y="-300" width="2720" height="1680" fill="#BFC6D6"/><rect x="160" y="160" width="1600" height="760" rx="20" fill="#D9DEE8"/>`;
    const toko = [[200, 200], [520, 200], [840, 200], [1160, 200], [1480, 200], [200, 640], [520, 640], [840, 640], [1160, 640], [1480, 640]];
    toko.forEach(([x, y], i) => { s += `<rect x="${x}" y="${y}" width="280" height="240" rx="14" fill="${mix(C.toko[i % C.toko.length], "#FFFFFF", 0.55)}"/>`;
      for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) s += `<circle cx="${x + 70 + a * 140}" cy="${y + 60 + b * 120}" r="9" fill="#C94A3A"/>`; });
    // warung (i=2) dengan api kecil
    if (basah > 0) s += `<circle cx="980" cy="320" r="${f1(185 * basah)}" fill="${C.dingin}" opacity=".5"/><circle cx="980" cy="320" r="${f1(185 * basah)}" fill="none" stroke="${C.dingin}" stroke-width="10" opacity=".9"/>` + [0, 1, 2].map((i) => { const u = (T * 0.8 + i / 3) % 1; return `<circle cx="980" cy="320" r="${f1(185 * basah * u)}" fill="none" stroke="#FFFFFF" stroke-width="4" opacity="${(0.6 * (1 - u) * basah).toFixed(3)}"/>`; }).join("");
    s += `<g transform="translate(980 360)">${M.api(0, 0, 0.6, T, { k: 1 - sorot * 0.55 })}</g>`;
    s += M.kerumunan(240, 1700, 560, 0.5, T, { n: 7, seed: 11 });
    return s;
  }

  // ---------- adegan ----------
  function susun(B) {
    const q = kursor(B);
    const k = {}; // waktu kata penting (detik global)
    k.diWarung = q("Di"); k.lantai = q("lantai"); k.tiga = q("tiga,"); k.wajan = q("wajan"); k.kompor = q("kompor.");
    k.minyak = q("Minyaknya"); k.wush = q("Wush!"); k.apinya = q("Apinya"); k.langit = q("langit-langit.");
    k.jadi = q("Jadi"); k.pasang = q("pasang"); k.keran = q("keran"); k.kecil = q("kecil-kecil.");
    k.tiap = q("Tiap"); k.kaca = q("kaca"); k.cairan = q("cairan."); k.kena = q("Kena"); k.memuai = q("memuai."); k.krek = q("Krek!"); k.pecah = q("pecah.");
    k.kerannya = q("Kerannya"); k.air = q("air"); k.nyiram = q("nyiram"); k.nggak = q("Nggak"); k.tombol = q("tombol."); k.dia = q("Dia"); k.sendiri = q("sendiri.");
    k.yang = q("Yang"); k.merah = q("merah,"); k.enam = q("enam"); k.derajat = q("derajat."); k.ini = q("Ini"); k.sprinkler = q("sprinkler.");
    k.n1 = q("Terus"); k.nyembur = q("nyembur"); k.film = q("film!"); k.kalau = q("Kalau"); k.seluruh = q("seluruh"); k.banjir = q("kebanjiran.");
    k.aslinya = q("Aslinya"); k.tiap2 = q("Tiap"); k.kerja = q("kerja"); k.cuma = q("Cuma"); k.panas2 = q("panas"); k.pecah2 = q("pecah.");
    k.sebelah = q("Sprinkler"); k.rapat = q("rapat."); k.bajunya = q("Bajunya"); k.kering = q("kering."); k.basah = q("basah"); k.apinya2 = q("apinya.");
    k.n2 = q("Berarti"); k.rokok = q("ngerokok,"); k.juga = q("juga?"); k.tidak = q("Nggak."); k.asap = q("Asap"); k.harus = q("Harus"); k.panasT = q("panas.");
    k.ooh = q("Ooh..."); k.ternyata = q("ternyata"); k.begitu = q("begitu."); k.api = q("Api"); k.tapi = q("Tapi");
    const m = (x) => x.m, u = (x) => x - B;
    const shift = (keys) => keys.map((x) => ({ ...x, t: x.t - B, bicara: x.bicara && x.bicara.map((v) => v - B) }));
    const tebeA = tebeAnimasi(shift([
      { t: B, pose: "netral" }, { t: m(k.pasang) - 0.8, pose: "sorak", jalan: [m(k.pasang) - 0.8, m(k.pasang) - 0.1] }, { t: m(k.tiap) - 0.4, pose: "bangga" },
      { t: m(k.ini) - 0.3, pose: "bangga", loncat: true }, { t: m(k.kalau) - 0.4, pose: "curiga", bicara: [m(k.kalau), k.banjir.s] }, { t: m(k.aslinya), pose: "menjelaskan" },
      { t: m(k.tidak) - 0.5, pose: "menjelaskan", bicara: [m(k.tidak), k.panasT.s] }, { t: m(k.harus), pose: "menghitung" },
      { t: m(k.api) - 0.4, pose: "bangga" }, { t: m(k.tapi), pose: "penasaran" },
    ]), { benih: 5 });
    const tb = (T, over) => { const p = tebeA(T - B); return over ? Object.assign({}, p, over) : p; };
    const nadA = KP.nadiaAnimasi([
      { t: m(k.n1) - 0.6, ekspresi: "yakin", bicara: [m(k.n1), k.film.s] }, { t: m(k.aslinya) - 0.1, ekspresi: "kaget" }, { t: m(k.kerja), ekspresi: "malu" },
      { t: m(k.n2) - 0.6, ekspresi: "yakin", bicara: [m(k.n2), k.juga.s] }, { t: m(k.tidak) + 0.05, ekspresi: "kaget" },
      { t: m(k.ooh) - 0.15, ekspresi: "kaget", bicara: [m(k.ooh), k.ooh.s - 0.3] }, { t: m(k.ternyata) - 0.1, ekspresi: "paham", bicara: [m(k.ternyata), k.begitu.s] }, { t: k.begitu.s + 0.4, ekspresi: "senang" },
    ]);
    const getar = (T, t0, amp = 14, lama = 0.5) => { const x = (T - t0) / lama; if (x < 0 || x > 1) return { dx: 0, dy: 0 }; const a = amp * (1 - x) * (1 - x); return { dx: 0, dy: -0.6 * amp * Math.sin(Math.PI * x) }; };  // hentakan mulus 1 arah (tanpa getar per frame)
    const kam = (isi, c, g = { dx: 0, dy: 0 }) => KP.kamera(isi, { ...c, cx: c.cx - g.dx, cy: c.cy - g.dy });

    const A = [];
    // 1. mal penampang → zoom ke lantai 3, satu warung disorot
    A.push({ t: B, f: (T) => {
      const c = KP.jalur(T, { cx: 960, cy: 560, z: 0.95 }, [[B, m(k.tiga) + 0.4, { cx: 742, cy: 668, z: 2.3 }]]);
      const sor = halus(lin(T, m(k.lantai) - 0.2, m(k.tiga)));
      const tr = `<rect x="${630}" y="${614}" width="232" height="132" rx="10" fill="none" stroke="${C.kuning}" stroke-width="${f1(5 + 3 * Math.sin(T * 6))}" opacity="${sor.toFixed(3)}"/>`;
      const lt = `<rect x="365" y="${1000 - 0.85 * 450}" width="1190" height="${0.85 * 150}" fill="${C.kuning}" opacity="${(0.18 * halus(lin(T, m(k.lantai) - 0.3, m(k.lantai) + 0.2)) * (1 - 0.6 * sor)).toFixed(3)}"/>`;
      return svgW(M.langitKota(1920, 1080, T, { senja: 0.5 })) + kam(svgW(M.gedungMal(960, 1000, 0.85, T, { lantai: 5, maks: 5, tinggiLantai: 150, penampang: 1, ramai: 0.8 }) + lt + tr), c);
    } });
    // 2. dapur: wajan kelupaan → kepanasan → WUSH api ke plafon
    A.push({ t: m(k.wajan) - 0.35, f: (T) => {
      const wu = m(k.wush), api = oExp(lin(T, wu, wu + 0.45)), lompat = halus(lin(T, wu + 0.05, wu + 0.6));
      const c = KP.jalur(T, { cx: 980, cy: 600, z: 1.08 }, [[m(k.wajan) - 0.3, m(k.kompor), { cx: 900, cy: 620, z: 1.22 }], [m(k.minyak) - 0.2, wu - 0.1, { cx: 840, cy: 660, z: 1.55 }], [wu + 0.1, m(k.langit), { cx: 860, cy: 470, z: 1.05 }]]);
      const kokiX = lerp(1050, 1300, lompat), kokiY = 900 - Math.sin(Math.PI * lin(T, wu + 0.05, wu + 0.6)) * 70;
      const isi = svgW(dunia(T, { api, panasMinyak: lin(T, m(k.minyak) - 0.2, wu), koki: { x: kokiX, y: kokiY, arah: 1 }, ngobrol: 1 - lompat, jelaga: lin(T, wu + 0.5, m(k.langit) + 0.6) }));
      return kam(isi, c, getar(T, wu, 16)) + KP.efekKata(T, wu, "WUSH!", 1260, 330, { uk: 140, warna: "#FFD25A", rot: -8 });
    } });
    // 3. rewind → Tebe naik tangga pasang keran kecil di plafon
    A.push({ t: m(k.jadi) - 0.1, tr: "silang", d: 0.4, f: (T) => {
      const t0 = m(k.jadi) - 0.3, rw = 1 - halus(lin(T, t0, t0 + 0.75)), pipa = halus(lin(T, m(k.jadi) + 0.4, m(k.pasang) + 0.2)), kp = lin(T, m(k.keran) - 0.15, m(k.kecil) + 0.5) * 1.8;
      const c = KP.jalur(T, { cx: 860, cy: 470, z: 1.05 }, [[t0 + 0.6, m(k.keran), { cx: 1060, cy: 430, z: 1.12 }], [m(k.keran), m(k.tiap) + 0.2, { cx: 1180, cy: 420, z: 1.35 }]]);
      const tebeX = 1300, kaki = 905 - lerp(0, 405, halus(lin(T, m(k.pasang) - 0.8, m(k.pasang) - 0.1)));
      let isi = svgW(dunia(T, { api: rw, koki: { x: lerp(1050, 1300, rw), y: 900 }, ngobrol: 1 - rw, pipa, kepala: kp, jelaga: rw }) + tangga(tebeX, 508));
      isi += KP.tebe(tb(T), tebeX, kaki, 270);
      let ov = "";
      if (rw > 0.01) ov = `<div style="position:absolute;inset:0;background:rgba(40,50,90,${(0.35 * rw).toFixed(3)})"></div>${svgW(`<g opacity="${rw.toFixed(3)}" fill="#FFFFFF"><path d="M820 470 l70 -40 v80z M900 470 l70 -40 v80z"/></g>` + Array.from({ length: 9 }, (_, i) => `<rect x="0" y="${((i * 130 + T * 900) % 1170) - 90}" width="1920" height="6" fill="#FFFFFF" opacity="${(0.18 * rw).toFixed(3)}"/>`).join(""))}`;
      return `<div style="position:absolute;inset:0;filter:saturate(${(1 - 0.7 * rw).toFixed(3)})">${KP.kamera(isi, c)}</div>` + ov;
    } });
    // 4–5. makro: bohlam kaca berisi cairan → memuai → KREK pecah (gerak lambat)
    A.push({ t: m(k.tiap) - 0.2, f: (T) => {
      const pn = halus(lin(T, m(k.kena) + 0.1, m(k.krek) - 0.1)), pc = lin(T, m(k.krek), m(k.pecah) + 0.9);
      const c = KP.jalur(T, { cx: 960, cy: 520, z: 1.0 }, [[m(k.tiap) - 0.2, m(k.kena) + 0.2, { cx: 960, cy: 470, z: 1.32 }, (x) => x], [m(k.kena), m(k.krek), { cx: 960, cy: 500, z: 1.45 }], [m(k.krek), m(k.pecah) + 0.8, { cx: 960, cy: 600, z: 1.0 }]]);
      let s = `<defs><linearGradient id="b5mk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B3F5E"/><stop offset=".55" stop-color="#5A5470"/><stop offset="1" stop-color="${mix("#6A5A5A", "#E8603C", pn)}"/></linearGradient></defs><rect x="-400" y="-400" width="2720" height="1880" fill="url(#b5mk)"/>`;
      s += `<rect x="-400" y="-400" width="2720" height="580" fill="#E9DCC8" opacity=".25"/><rect x="-400" y="150" width="2720" height="46" fill="#C94A3A"/>`;
      s += `<ellipse cx="960" cy="1200" rx="900" ry="${f1(200 + 300 * pn)}" fill="${C.api}" opacity="${(0.45 * pn).toFixed(3)}"/>`;
      s += M.gelombangPanas(700, 700, 1220, 1100, T, pn) + M.api(760, 1130, 1.6, T, { k: pn }) + M.api(1160, 1140, 1.3, T, { k: pn }) + M.api(960, 1150, 1.9, T, { k: pn });
      s += M.sprinkler(960, 540, 2.5, T, { panas: pn, pecah: pc, semprot: halus(lin(T, m(k.krek) + 0.1, m(k.pecah) + 1.0)) });
      s += cincin(960, 545, 120, halus(lin(T, m(k.kaca) - 0.1, m(k.kaca) + 0.3)) * (1 - lin(T, m(k.kena), m(k.kena) + 0.4)), C.kuning, T);
      const cr = halus(lin(T, m(k.cairan) - 0.3, m(k.cairan) + 0.2)) * (1 - lin(T, m(k.kena), m(k.kena) + 0.4));
      s += cr > 0.01 ? `<circle cx="960" cy="545" r="${f1(70 + 10 * Math.sin(T * 6))}" fill="${C.merah}" opacity="${(0.25 * cr).toFixed(3)}"/>` : "";
      if (pc > 0 && pc < 0.25) s += `<circle cx="960" cy="545" r="${f1(60 + pc * 900)}" fill="#FFFFFF" opacity="${(0.6 * (1 - pc * 4)).toFixed(3)}"/>`;
      // denyut hawa panas dari bawah (cahaya api berdenyut pelan) supaya layar tidak diam saat penjelasan kaca
      const dny = (0.16 + 0.11 * Math.sin(T * 2.6)) * (1 - halus(lin(T, m(k.krek) - 0.2, m(k.krek) + 0.4)));
      const hawa = dny > 0.002 ? `<div style="position:absolute;inset:0;pointer-events:none;background:linear-gradient(to top, rgba(232,96,60,${dny.toFixed(3)}), rgba(232,96,60,${(dny * 0.35).toFixed(3)}))"></div>` : "";
      return kam(svgW(s), c, getar(T, m(k.krek), 18, 0.45)) + hawa + KP.efekKata(T, m(k.krek), "KREK!", 1380, 360, { uk: 130, rot: 8 });
    } });
    // 6–7. air nyiram api; tombol merah tak tersentuh (sarang laba-laba); nyala sendiri
    A.push({ t: m(k.kerannya) - 0.25, f: (T) => {
      const pd = halus(lin(T, m(k.nyiram), m(k.nyiram) + 2.0)), uapK = halus(lin(T, m(k.nyiram) - 0.1, m(k.nyiram) + 0.4)) * (1 - halus(lin(T, m(k.dia), m(k.sendiri) + 1.2)));
      const c = KP.jalur(T, { cx: 820, cy: 380, z: 1.45 }, [[m(k.kerannya), m(k.air), { cx: 860, cy: 560, z: 1.05 }], [m(k.nggak) - 0.2, m(k.tombol) - 0.2, { cx: 380, cy: 600, z: 1.6 }], [m(k.dia) - 0.1, m(k.sendiri) + 0.3, { cx: 840, cy: 430, z: 1.25 }]]);
      const isi = svgW(dunia(T, { api: 1 - 0.0 * pd, padam: pd, pecah: [0, 1, 0, 0, 0, 0], panas: [0, 1], koki: { x: 1300, y: 900 }, uap: uapK, sarang: 1, basah: halus(lin(T, m(k.nyiram), m(k.sendiri))), jelaga: 1,
        cincin: [0, halus(lin(T, m(k.dia) - 0.1, m(k.dia) + 0.3)) * (1 - lin(T, m(k.sendiri) + 0.6, m(k.sendiri) + 1.0))], cincinW: C.kuning }));
      const aK = m(k.kerannya) + 0.3, bK = m(k.yang) - 0.55, opK = halus(lin(T, aK, aK + 0.4)) * (1 - halus(lin(T, bK - 0.4, bK)));
      // pesan keselamatan (QC Dimas): zona aman atas-tengah, tidak menutupi wajan/sprinkler
      const aman = opK > 0.002 ? `<div style="position:absolute;left:50%;top:96px;transform:translateX(-50%) translateY(${(10 * (1 - opK)).toFixed(1)}px);opacity:${opK.toFixed(3)};background:rgba(20,26,48,.82);color:#FFF4DC;border:3px solid #FFC93C;border-radius:22px;padding:14px 30px;font:700 34px/1.3 Poppins,'Baloo 2',sans-serif;text-align:center;white-space:nowrap">Minyak terbakar di rumah? <span style="color:#FFC93C">JANGAN disiram air.</span><br>Matikan kompor, tutup wajan.</div>` : "";
      return kam(isi, c) + KP.efekKata(T, m(k.nyiram) + 0.05, "CESSS!", 1150, 380, { warna: "#BFE8FF", uk: 100 }) + aman;
    } });
    // 8. termometer: kaca merah pecah di ±68 °C
    A.push({ t: m(k.yang) - 0.25, f: (T) => {
      const suhu = lerp(30, 68, halus(lin(T, m(k.merah) - 0.2, m(k.derajat) + 0.05))), pn = KP.cl((suhu - 30) / 38), pc = lin(T, m(k.derajat) + 0.05, m(k.derajat) + 0.9);
      const c = KP.jalur(T, { cx: 960, cy: 540, z: 1.06 }, [[m(k.yang), m(k.derajat) + 0.6, { cx: 990, cy: 520, z: 1.14 }]]);
      let s = `<rect x="-400" y="-400" width="2720" height="1880" fill="#3A4170"/><circle cx="740" cy="560" r="420" fill="#4E5690" opacity=".7"/>`;
      s += `<rect x="-400" y="120" width="2720" height="40" fill="#C94A3A"/>` + M.sprinkler(740, 540, 2.0, T, { panas: pn, pecah: pc, semprot: halus(pc) });
      s += termometer(1300, 250, 800, suhu, T);
      return kam(svgW(s), c, getar(T, m(k.derajat) + 0.05, 10, 0.4));
    } });
    // 9. "Ini namanya sprinkler." — hero shot, Tebe hormat
    A.push({ t: m(k.ini) - 0.25, f: (T) => {
      const c = KP.jalur(T, { cx: 960, cy: 540, z: 1.0 }, [[m(k.ini) - 0.2, m(k.n1) - 0.1, { cx: 940, cy: 500, z: 1.1 }]]);
      let s = `<rect x="-400" y="-400" width="2720" height="1880" fill="#E9DCC8"/><rect x="-400" y="-400" width="2720" height="560" fill="#F3E4CF"/><rect x="-400" y="160" width="2720" height="26" fill="${C.dindingG}"/><rect x="-400" y="190" width="2720" height="30" rx="15" fill="#C94A3A"/>`;
      s += `<g opacity=".5">${Array.from({ length: 10 }, (_, i) => `<path d="M1000 360 L${f1(1000 + Math.cos(i * 0.628 + T * 0.3) * 1400)} ${f1(360 + Math.sin(i * 0.628 + T * 0.3) * 1400)} L${f1(1000 + Math.cos(i * 0.628 + 0.2 + T * 0.3) * 1400)} ${f1(360 + Math.sin(i * 0.628 + 0.2 + T * 0.3) * 1400)}Z" fill="#FFF6D8"/>`).join("")}</g>`;
      s += M.sprinkler(1000, 360, 1.25, T, {}) + cincin(1000, 365, 150, halus(lin(T, m(k.sprinkler) - 0.2, m(k.sprinkler) + 0.3)), C.kuning, T);
      return kam(svgW(s) + KP.tebe(tb(T, { tanganN: [276, 186], bentukN: "buka", tekukN: 1 }), 640, 1010, 430), c);
    } });
    // 10–11. Nadia: "semua nyembur bareng kayak di film" → banjir satu mal → POP
    A.push({ t: m(k.n1) - 0.3, f: (T) => {
      const pop = m(k.aslinya) + 0.05, gb = halus(lin(T, m(k.n1) - 0.1, m(k.n1) + 0.45)) * (1 - lin(T, pop, pop + 0.25)), skala = 0.6 + 0.4 * halus(lin(T, m(k.n1) - 0.1, m(k.n1) + 0.5)) + 0.12 * lin(T, pop, pop + 0.25);
      const c = KP.jalur(T, { cx: 1650, cy: 540, z: 0.6 }, [[m(k.n1), m(k.aslinya) + 2, { cx: 1600, cy: 520, z: 0.64 }, (x) => x]]);
      const bg = `<div style="position:absolute;inset:0;filter:blur(6px) brightness(.8)">${KP.kamera(svgW(dunia(T, { koki: { x: 1300, y: 900 }, basah: 1, jelaga: 1, padam: 1, pecah: [0, 1], panas: [0, 1] })), c)}</div>`;
      const sembur = halus(lin(T, m(k.nyembur) - 0.1, m(k.nyembur) + 0.4)), banjir = halus(lin(T, m(k.kalau), m(k.banjir) + 0.3));
      const gel = gb > 0.01 ? svgW(`<g opacity="${gb.toFixed(3)}" transform="translate(1050 470) scale(${skala.toFixed(4)}) translate(-1050 -470)">${gelembung(T, 1050, 470, 560, 330, { sembur, banjir, apung: lin(T, m(k.kalau), pop) })}<circle cx="560" cy="760" r="26" fill="#fff"/><circle cx="500" cy="820" r="16" fill="#fff"/></g>`) : "";
      const nd = KP.masuk(T, m(k.n1) - 0.45, m(k.kerja) + 0.3, { dari: "kiri", jarak: 600 });
      const td = KP.masuk(T, m(k.kalau) - 0.6, null, { dari: "kanan", jarak: 500 });
      return bg + gel + tokoh(KP.nadia(nadA(T), 300, 1070, 600), nd) + tokoh(KP.tebe(tb(T), 1700, 1060, 420), td)
        + KP.efekKata(T, m(k.nyembur), "BYUR!", 1050, 200, { warna: "#9FE3FF", uk: 96 }) + KP.efekKata(T, pop, "POP!", 1080, 470, { uk: 150 });
    } });
    // 12–14. kenyataan: tiap kepala kerja sendiri; cuma yang di atas api pecah; toko sebelah kering
    A.push({ t: m(k.tiap2) - 0.3, f: (T) => {
      const lp = halus(lin(T, m(k.panas2) - 0.4, m(k.pecah2) - 0.1)), pc = lin(T, m(k.pecah2) - 0.05, m(k.pecah2) + 0.5);
      const api = halus(lin(T, m(k.cuma) - 0.3, m(k.cuma) + 0.3)), pd = halus(lin(T, m(k.pecah2) + 0.4, m(k.bajunya) + 0.5));
      const urut = (i) => halus(lin(T, m(k.kerja) - 0.6 + i * 0.22, m(k.kerja) - 0.3 + i * 0.22)) * (1 - lin(T, m(k.cuma) - 0.3, m(k.cuma)));
      const hijau = halus(lin(T, m(k.rapat) - 0.4, m(k.rapat) + 0.1));
      const cin = KEPALA.map((_, i) => (i >= 3 ? Math.max(urut(i), hijau) : urut(i)));
      const c = KP.jalur(T, { cx: 1650, cy: 470, z: 0.6 }, [[m(k.cuma) - 0.4, m(k.panas2) + 0.3, { cx: 900, cy: 440, z: 0.95 }], [m(k.sebelah) - 0.3, m(k.rapat) - 0.2, { cx: 2450, cy: 560, z: 0.95 }], [m(k.bajunya) - 0.2, m(k.kering) + 0.4, { cx: 2650, cy: 640, z: 1.2 }]]);
      const isi = svgW(dunia(T, { api, padam: pd, panas: [0, lp, 0, 0, 0, 0], pecah: [0, pc, 0, 0, 0, 0], koki: { x: 1300, y: 900 }, lingkarPanas: lp * (1 - pc * 0.5), basah: pc, jelaga: 1, uap: pc * (1 - pd * 0.6),
        cincin: cin, cincinW: hijau > 0.2 ? C.hijau : C.teal, teh: halus(lin(T, m(k.bajunya), m(k.kering) - 0.1)) * (1 - halus(lin(T, m(k.kering) + 0.3, m(k.kering) + 0.9))) }));
      return kam(isi, c);
    } });
    // 15. tampak atas: yang basah cuma lingkaran kecil di warung
    A.push({ t: m(k.basah) - 0.55, f: (T) => {
      const bs = halus(lin(T, m(k.basah) - 0.1, m(k.apinya2)));
      const c = KP.jalur(T, { cx: 960, cy: 560, z: 0.95 }, [[m(k.basah) - 0.5, m(k.n2), { cx: 980, cy: 420, z: 1.12, r: -3 }]]);
      return KP.kamera(svgW(denah(T, bs, bs)), c);
    } });
    // 16–17. Nadia: rokok bikin nyembur? → asap doang nggak; harus panas
    A.push({ t: m(k.n2) - 0.3, f: (T) => {
      const asp = halus(lin(T, m(k.n2) - 0.2, m(k.rokok))), putar = lin(T, m(k.tidak), m(k.harus)), pn = 0.75 * halus(lin(T, m(k.harus) - 0.1, m(k.panasT) + 0.3));
      const c = KP.jalur(T, { cx: 960, cy: 520, z: 1.0 }, [[m(k.n2), m(k.juga), { cx: 1040, cy: 500, z: 1.06 }], [m(k.tidak), m(k.panasT) + 0.5, { cx: 900, cy: 480, z: 1.1 }]]);
      const bg = `<div style="position:absolute;inset:0;filter:blur(7px) brightness(.93)">${KP.kamera(svgW(dunia(T, { koki: { x: 1050, y: 900 } })), { cx: 2350, cy: 640, z: 1.25 })}</div>`;
      let s = `<rect x="-400" y="-400" width="2720" height="560" fill="#E9DCC8"/><rect x="-400" y="160" width="2720" height="26" fill="${C.dindingG}"/><rect x="-400" y="190" width="2720" height="30" rx="15" fill="#C94A3A"/>`;
      // asap tipis naik & berputar mengelilingi bohlam
      for (let i = 0; i < 10; i++) { const a = i * 0.63 + T * (0.8 + putar * 1.2), r0 = lerp(260, 120, asp), x = 960 + Math.cos(a) * r0 * (0.6 + 0.4 * putar) + (1 - asp) * (i - 5) * 30, y = lerp(900, 380, asp) + Math.sin(a) * r0 * 0.35 + (1 - asp) * i * 30;
        s += `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(40 + (i % 3) * 14)}" fill="#8E92A4" opacity="${(0.35 * Math.max(asp, 0.2)).toFixed(3)}"/>`; }
      s += M.gelombangPanas(820, 520, 1100, 900, T, pn * 1.3) + (pn > 0 ? `<circle cx="960" cy="380" r="${f1(110 + 10 * Math.sin(T * 7))}" fill="${C.api}" opacity="${(0.35 * pn).toFixed(3)}"/>` : "");
      s += M.sprinkler(960, 380, 1.3, T, { panas: pn }) + cincin(960, 385, 120, halus(lin(T, m(k.asap), m(k.asap) + 0.4)) * (1 - lin(T, m(k.harus) - 0.2, m(k.harus))), C.hijau, T);
      const nd = KP.masuk(T, m(k.n2) - 0.5, m(k.ooh) + 0.2, { dari: "kanan", jarak: 600 }), td = KP.masuk(T, m(k.tidak) - 0.7, m(k.ooh) + 0.2, { dari: "kiri", jarak: 600 });
      return bg + kam(svgW(s), c) + tokoh(KP.nadia(nadA(T), 1560, 1070, 600), nd) + tokoh(KP.tebe(tb(T), 380, 1060, 430), td);
    } });
    // 18. PUNCAK: "Ooh… ternyata begitu." — Nadia close-up, mata lebar → angguk pelan, jari di dagu
    A.push({ t: m(k.ooh) - 0.2, f: (T) => {
      const t0 = m(k.ooh) - 0.2, ang = Math.sin(lin(T, m(k.ternyata) - 0.1, k.begitu.s + 0.4) * Math.PI * 2) * 16, z = lerp(1.0, 1.08, halus(lin(T, t0, k.begitu.s + 1)));
      let s = `<defs><radialGradient id="b5oo" cx=".5" cy=".42" r=".7"><stop offset="0" stop-color="#FFE6A8"/><stop offset=".5" stop-color="#F2A77E"/><stop offset="1" stop-color="#6C5FA8"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#b5oo)"/>`;
      s += `<g opacity=".35">${Array.from({ length: 14 }, (_, i) => { const a = i * 0.449 + T * 0.15; return `<path d="M960 420 L${f1(960 + Math.cos(a) * 1500)} ${f1(420 + Math.sin(a) * 1500)} L${f1(960 + Math.cos(a + 0.18) * 1500)} ${f1(420 + Math.sin(a + 0.18) * 1500)}Z" fill="#FFF6D8"/>`; }).join("")}</g>`;
      const kil = halus(lin(T, m(k.ternyata), m(k.ternyata) + 0.4));
      s += Array.from({ length: 6 }, (_, i) => { const a = i * 1.047 + T * 0.6, r = 430 + 20 * Math.sin(T * 3 + i); return `<path d="M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7Z" fill="#FFFFFF" transform="translate(${f1(960 + Math.cos(a) * r)} ${f1(430 + Math.sin(a) * r * 0.75)}) scale(${(kil * (0.7 + 0.3 * Math.sin(T * 5 + i))).toFixed(3)})"/>`; }).join("");
      return svgW(s) + `<div style="position:absolute;inset:0;transform:scale(${z.toFixed(4)});transform-origin:960px 420px">${KP.nadia(nadA(T), 960, 1470 + ang, 1480)}</div>`;
    } });
    // 19. Api beres; Tebe santai, lampu plafon mulai berkedip
    A.push({ t: m(k.api) - 0.3, f: (T) => {
      const kd = halus(lin(T, m(k.tapi) - 0.3, m(k.tapi) + 0.3));  // redup mulus 18 frame (tanpa kedip biner)
      const lampu = 1 - 0.5 * halus(lin(T, m(k.tapi) - 0.3, m(k.tapi) + 1.2));
      const c = KP.jalur(T, { cx: 1120, cy: 560, z: 1.05 }, [[m(k.api), m(k.tapi) + 0.3, { cx: 1260, cy: 520, z: 1.12 }], [m(k.tapi) - 0.4, m(k.tapi) + 3, { cx: 1380, cy: 360, z: 1.3 }]]);
      const isi = svgW(dunia(T, { padam: 1, pecah: [0, 1], panas: [0, 1], koki: { x: 1050, y: 900 }, basah: 1, jelaga: 1, lampu, sembur: 1 - halus(lin(T, m(k.api) - 0.3, m(k.api) + 0.9)) })) + KP.tebe(tb(T), 1420, 905, 340);
      return kam(isi, c) + `<div style="position:absolute;inset:0;background:#10152B;opacity:${((1 - lampu) * 0.25).toFixed(3)}"></div>`;
    } });
    return { A, k };
  }

  let _s = null;
  const siap = () => (_s || (_s = susun(babA(N))));
  BABF[N] = {
    judul: "Api di dapur", sorot: "Api",
    get fase() { const B = babA(N), k = siap().k; return [{ u: 0, label: "MASALAH" }, { u: k.jadi.m - B, label: "SOLUSI", judul: "Keran di atas", sorot: "atas" }, { u: k.sprinkler.m - B, label: "SOLUSI", judul: "Sprinkler", sorot: "Sprinkler" }]; },
    get adegan() { const B = babA(N); return siap().A.map((a) => ({ u: a.t - B, tr: a.tr, d: a.d, f: (T) => a.f(T) })); },
    get efek() { const B = babA(N), k = siap().k; return [
      { u: k.wush.m - B - 0.1, sfx: "fwoosh", vol: 0.55 }, { u: k.krek.m - B - 0.02, sfx: "kres", vol: 0.6 }, { u: k.nyiram.m - B, sfx: "desis", vol: 0.4 },
      { u: k.aslinya.m - B + 0.03, sfx: "pop", vol: 0.55 }, { u: k.ternyata.m - B, sfx: "cring", vol: 0.3 }, { u: k.tapi.m - B, sfx: "bzzt", vol: 0.35 },
    ]; },
  };
})();
