/* KERANGKA PANJANG 16:9 — mesin bersama VIDEO PANJANG "Ternyata Begitu" (Kiki, 30 Nov 2026; pertama dipakai L-1 "Kamu yang Bikin Mal").
 * Muat SETELAH tebe-rig.js, tokoh-nadia.js, aset-set.js, kerangka-shorts.js (memakai KS.waktu, KS.teks, easing KS).
 * Viewport 1920x1080, pasang window.LEBAR = true di HTML. Semua fungsi murni (fungsi waktu kontinu) untuk kontrak window.render(T).
 *
 *  KP.W, KP.H                          → 1920, 1080
 *  KP.kamera(isi, {cx, cy, z, r})      → dunia digeser supaya titik (cx,cy) ada di tengah layar, zoom z, putar r derajat
 *  KP.jalur(T, awal, [[a,b,{cx,cy,z},ease], ...]) → keyframe kamera/objek dengan easing (ioS bawaan), tanpa lompatan
 *  KP.goyang(T, amp)                   → {dx, dy} napas kamera genggam halus (kontinu)
 *  KP.komposisi(T, ADEGAN)             → set per adegan + transisi 0,6 dtk ("dorong" | "geser" | "silang" | "tanpa"), lebar 1920
 *  KP.chipBab(T, BAB, {akhir})         → chip kiri atas: "BAB n" + label MASALAH (koral) / SOLUSI (teal) + judul, 1 kata disorot.
 *        BAB: [{n, a, b, kartu (false = tanpa kartu besar), judul, sorot, fase:[{t, label:"MASALAH"|"SOLUSI", judul?, sorot?}]}]. Warna & teks berganti dengan silang 0,35 dtk
 *        (tidak pernah hilang/berkedip di dalam bab). Kartu besar di tengah 0–1,6 dtk awal bab lalu mengecil ke chip (transisi bab ber-easing).
 *  KP.subtitle(T, grup, {y, akhir, durasi}) → subtitle kecil 46 px tengah bawah (y 958), 2–4 kata dari KS.teks, kata kunci dalam kotak teal.
 *        20 dtk terakhir (zona end screen) subtitle otomatis naik ke y 150 bila {durasi} diisi.
 *  KP.tebe(param, x, y, tinggi, {cermin, gelap, op})  · KP.nadia(state, x, y, tinggi, {cermin, gelap, op}) → tokoh, (x,y) = telapak kaki
 *  KP.nadiaAnimasi([{t, ekspresi, bicara:[a,b]}]) → t => state (ekspresi silang 0,22 dtk, kedip otomatis, napas, mulut bicara)
 *  KP.masuk(T, a, b, {dari:"kanan"|"kiri"|"bawah", jarak, d}) → {dx, dy, op} tokoh masuk/keluar layar dengan easing
 *  KP.watermark(T, tampil) → logo kecil kanan ATAS (aman dari end screen) · KP.logoYT(T,a,b) → pil YouTube kecil di tengah atas
 *  KP.vinyet(T, kuat) · KP.efekKata(T, t0, teks, x, y, {warna, rot, uk}) → efek komik BRUK!/BYUR! (muncul 0,18 dtk, hilang halus)
 *  KP.zonaAman() → garis bantu (HANYA untuk uji): pita merah = zona end screen kanan bawah 20 dtk terakhir & tepi 5%.
 * Zona aman 16:9: teks penting di x 96–1824, y 54–1026; JANGAN taruh teks penting di kanan bawah (x > 1150, y > 620) — end screen.
 * Cara kerja paralel per bab: lihat antrean/2026-11-30_l-1-kamu-yang-bikin-mal/visual/video.html (window.BABF[n] dari visual/babN.js).
 */
(function (root) {
  const K = root.KS;
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lin = (t, a, b) => cl((t - a) / (b - a));
  const ioS = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2), sinIO = (x) => 0.5 - 0.5 * Math.cos(Math.PI * cl(x));
  const halus = (x) => { x = cl(x); return x * x * x * (x * (x * 6 - 15) + 10); }, oExp = (x) => (x >= 1 ? 1 : 1 - Math.pow(2, -10 * x));
  const lerp = (a, b, k) => a + (b - a) * k;
  const mix = (a, b, k) => { const p = (h) => { if (h.length === 4) h = "#" + h[1] + h[1] + h[2] + h[2] + h[3] + h[3]; return [1, 3, 5].map((i) => parseInt(h.substr(i, 2), 16)); }; const A = p(a), B = p(b); k = cl(k); return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * k).toString(16).padStart(2, "0")).join(""); };
  const W = 1920, H = 1080;
  const WARNA = { MASALAH: "#F2836B", SOLUSI: "#1F8A8A", kuning: "#FFC93C", krem: "#FFF4DC", hitam: "#1E1E1E", sorot: "#2F7FD8" };

  // ---------- kamera ----------
  function kamera(isi, c) {
    const cx = c.cx ?? 960, cy = c.cy ?? 540, z = c.z ?? 1;
    return `<div style="position:absolute;left:0;top:0;width:${W}px;height:${H}px;transform:translate(${(960 - cx).toFixed(2)}px,${(540 - cy).toFixed(2)}px) rotate(${(c.r || 0).toFixed(3)}deg) scale(${z.toFixed(5)});transform-origin:${cx.toFixed(2)}px ${cy.toFixed(2)}px">${isi}</div>`;
  }
  function jalur(T, awal, segs) {
    const v = Object.assign({}, awal);
    for (const [a, b, tgt, ease] of segs) { const k = (ease || ioS)(lin(T, a, b)); if (k <= 0) continue; for (const key in tgt) v[key] = lerp(v[key], tgt[key], k); }
    return v;
  }
  const goyang = (T, amp = 6) => ({ dx: amp * (Math.sin(T * 0.53) * 0.6 + Math.sin(T * 0.91 + 1.3) * 0.4), dy: amp * 0.6 * (Math.sin(T * 0.67 + 0.4) * 0.6 + Math.sin(T * 1.13) * 0.4) });

  // ---------- komposisi adegan + transisi ----------
  const lapis = (html, gaya) => `<div style="position:absolute;inset:0;overflow:hidden;${gaya}">${html}</div>`;
  function komposisi(T, AD) {
    let i = 0; while (i + 1 < AD.length && AD[i + 1].a <= T) i++;
    const kini = AD[i], lanjut = AD[i + 1], dur = (b) => b.d || 0.6;
    let dari = null, ke = null, u = 0, jenis = "tanpa";
    if (lanjut && lanjut.tr !== "tanpa" && T > lanjut.a - dur(lanjut) / 2) { dari = kini; ke = lanjut; u = (T - (lanjut.a - dur(lanjut) / 2)) / dur(lanjut); jenis = lanjut.tr || "dorong"; }
    else if (i > 0 && kini.tr !== "tanpa" && T < kini.a + dur(kini) / 2) { dari = AD[i - 1]; ke = kini; u = (T - (kini.a - dur(kini) / 2)) / dur(kini); jenis = kini.tr || "dorong"; }
    if (!dari) return lapis(kini.f(T), "");
    const e = sinIO(u);
    if (jenis === "geser") {
      const bl = (Math.sin(Math.PI * cl(u)) * 10).toFixed(1);
      return lapis(dari.f(T), `transform:translateX(${(-e * W).toFixed(1)}px);filter:blur(${bl}px)`) + lapis(ke.f(T), `transform:translateX(${((1 - e) * W).toFixed(1)}px);filter:blur(${bl}px)`);
    }
    if (jenis === "silang") return lapis(dari.f(T), "") + lapis(ke.f(T), `opacity:${e.toFixed(3)}`);
    return lapis(dari.f(T), `transform:scale(${(1 + 0.14 * e).toFixed(4)});filter:blur(${(e * 7).toFixed(1)}px)`)
      + lapis(ke.f(T), `opacity:${e.toFixed(3)};transform:scale(${(1.12 - 0.12 * e).toFixed(4)});filter:blur(${((1 - e) * 6).toFixed(1)}px)`);
  }

  // ---------- chip bab (tidak berkedip) ----------
  function judulSorot(judul, sorot, uk, warnaSorot) {
    if (!sorot || judul.indexOf(sorot) < 0) return judul;
    return judul.replace(sorot, `<span style="display:inline-block;background:${warnaSorot};color:#fff;border-radius:${Math.round(uk * 0.22)}px;padding:0 ${Math.round(uk * 0.28)}px;margin:0 2px">${sorot}</span>`);
  }
  function faseBab(b, T) {
    const F = b.fase && b.fase.length ? b.fase : [{ t: b.a, label: "MASALAH" }];
    let i = 0; while (i + 1 < F.length && F[i + 1].t <= T) i++;
    return { kini: F[i], lalu: i > 0 ? F[i - 1] : null, k: i > 0 ? halus(lin(T, F[i].t, F[i].t + 0.35)) : 1 };
  }
  function chipIsi(b, f, uk, op) {
    const lab = f.label || "MASALAH", judul = f.judul || b.judul || "", sorot = f.sorot || b.sorot;
    return `<div style="position:absolute;left:0;top:0;opacity:${op.toFixed(3)};white-space:nowrap">
<div style="display:inline-flex;align-items:center;gap:${Math.round(uk * 0.4)}px;padding:${Math.round(uk * 0.32)}px ${Math.round(uk * 0.55)}px ${Math.round(uk * 0.32)}px ${Math.round(uk * 0.32)}px;border-radius:${Math.round(uk * 0.5)}px;background:rgba(18,22,36,.78);box-shadow:0 ${Math.round(uk * 0.18)}px ${Math.round(uk * 0.5)}px rgba(0,0,0,.25)">
<span style="font:800 ${Math.round(uk * 0.62)}px/1 Poppins;letter-spacing:${(uk * 0.08).toFixed(1)}px;color:${WARNA.hitam};background:${WARNA.kuning};border-radius:${Math.round(uk * 0.3)}px;padding:${Math.round(uk * 0.22)}px ${Math.round(uk * 0.34)}px ${Math.round(uk * 0.16)}px">BAB ${b.n}</span>
<span style="font:700 ${Math.round(uk * 0.62)}px/1 Poppins;letter-spacing:${(uk * 0.12).toFixed(1)}px;color:${WARNA[lab] || WARNA.MASALAH}">${lab}</span>
<span style="font:700 ${uk}px/1.1 Poppins;color:${WARNA.krem};letter-spacing:-.5px">${judulSorot(judul, sorot, uk, WARNA.sorot)}</span></div></div>`;
  }
  function chipBab(T, BAB, o = {}) {
    const b = BAB.find((x) => T >= x.a && T < x.b);
    if (!b) return "";
    const kartu = b.kartu === false ? 1 : halus(lin(T, b.a + 1.15, b.a + 1.75)); // 0 = kartu besar di tengah, 1 = chip kiri atas (kartu:false → langsung chip, mis. frame 0)
    const masuk = b.kartu === false && b.a <= 0 ? 1 : oExp(lin(T, b.a, b.a + 0.45)), keluar = 1 - halus(lin(T, b.b - 0.4, b.b));
    const f = faseBab(b, T);
    const uk = lerp(54, 30, kartu), x = lerp(960, 96, kartu), y = lerp(470, 54, kartu);
    const isi = (f.lalu && f.k < 1 ? chipIsi(b, f.lalu, uk, 1 - f.k) : "") + chipIsi(b, f.kini, uk, f.k);
    // kartu besar dipusatkan lewat translateX(-50%) yang memudar ke 0 bersama kartu
    const geser = (-50 * (1 - kartu)).toFixed(2);
    return `<div style="position:absolute;left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;opacity:${(masuk * keluar).toFixed(3)};transform:translateX(${geser}%) scale(${(0.94 + 0.06 * masuk).toFixed(4)});transform-origin:0 0">
<div style="position:relative;visibility:hidden;white-space:nowrap">${chipIsi(b, f.kini, uk, 1).replace("position:absolute;left:0;top:0;", "")}</div>
<div style="position:absolute;left:0;top:0">${isi}</div></div>`;
  }

  // ---------- subtitle kecil ----------
  function subtitle(T, grup, o = {}) {
    const g = grup.find((x) => T >= x.a && T < x.b);
    if (!g) return "";
    const ujung = o.durasi && T > o.durasi - 20;
    const op = lin(T, g.a, g.a + 0.12) * (1 - lin(T, g.b - 0.1, g.b)), k = halus(lin(T, g.a, g.a + 0.14));
    const uk = o.ukuran || 46, y = ujung ? 150 : (o.y ?? 958);
    const kata = g.kata.map((w) => {
      const sudah = T >= w.m - 0.04;
      return w.tekan
        ? `<span style="display:inline-block;margin:0 6px;padding:2px 12px 0;border-radius:10px;background:${WARNA.SOLUSI};color:#fff;transform:scale(${sudah ? 1 + 0.05 * (1 - lin(T, w.m, w.m + 0.25)) : 1})">${w.teks}</span>`
        : `<span style="display:inline-block;margin:0 6px;color:#fff;opacity:${sudah ? 1 : 0.9}">${w.teks}</span>`;
    }).join("");
    return `<div style="position:absolute;left:260px;width:1400px;top:${y}px;text-align:center;white-space:nowrap;opacity:${op.toFixed(3)};transform:translateY(${((1 - k) * 10).toFixed(1)}px);font:700 ${uk}px/1.2 Poppins;letter-spacing:-.3px;-webkit-text-stroke:${Math.round(uk * 0.14)}px rgba(14,20,34,.85);paint-order:stroke fill;text-shadow:0 4px 10px rgba(0,0,0,.35)">${kata}</div>`;
  }

  // ---------- tokoh ----------
  function tokohDiv(svg, x, y, tinggi, o = {}) {
    const w = tinggi * 400 / 520, g = o.gelap || 0;
    return `<div style="position:absolute;left:${(x - w / 2).toFixed(1)}px;top:${(y - tinggi * 500 / 520).toFixed(1)}px;width:${w.toFixed(1)}px;opacity:${(o.op ?? 1).toFixed(3)};filter:brightness(${(1 - g * 0.12).toFixed(3)}) saturate(${(1 - g * 0.1).toFixed(3)});${o.cermin ? "transform:scaleX(-1);" : ""}">${svg.replace(/width="400" height="520"/, 'width="100%"')}</div>`;
  }
  const tebe = (p, x, y, tinggi, o) => tokohDiv(root.tebeRigSVG(p), x, y, tinggi, o);
  function nadia(s, x, y, tinggi, o = {}) {
    const dy = (s.napas || 0) * tinggi * 0.006;
    const satu = (ek, op) => op <= 0.001 ? "" : tokohDiv(root.nadiaSVG({ ekspresi: ek, bicara: s.bicara, kedip: s.kedip }), x, y + dy, tinggi, { ...o, op: (o.op ?? 1) * op });
    return (s.lalu && s.k < 1 ? satu(s.lalu, 1 - s.k) : "") + satu(s.ekspresi, s.lalu ? s.k : 1);
  }
  function nadiaAnimasi(kunci) {
    kunci = [...kunci].sort((a, b) => a.t - b.t);
    return (t) => {
      let i = 0; while (i + 1 < kunci.length && kunci[i + 1].t <= t) i++;
      const k = kunci[i], lalu = i > 0 && kunci[i - 1].ekspresi !== k.ekspresi ? kunci[i - 1].ekspresi : null;
      const bicara = kunci.some((q) => q.bicara && t >= q.bicara[0] && t <= q.bicara[1]) ? 0.5 + 0.5 * Math.abs(Math.sin(t * 13.7) * Math.sin(t * 5.3 + 0.7)) : 0;
      const fk = (t * 0.31) % 1, kedip = fk > 0.955 && fk < 0.985;
      return { ekspresi: k.ekspresi || "yakin", lalu, k: lalu ? halus(lin(t, k.t, k.t + 0.22)) : 1, bicara, kedip, napas: Math.sin(t * 2.1) };
    };
  }
  function masuk(T, a, b, o = {}) {
    const d = o.d || 0.55, j = o.jarak || 520, kIn = ioS(lin(T, a, a + d)), kOut = b == null ? 0 : ioS(lin(T, b - d, b));
    const geser = (1 - kIn) - kOut, arah = o.dari === "kiri" ? -1 : 1;
    if (o.dari === "bawah") return { dx: 0, dy: geser * j, op: cl(kIn * 1.6) * (1 - kOut) };
    return { dx: arah * geser * j, dy: 0, op: cl(kIn * 1.6) * (1 - kOut) };
  }

  // ---------- watermark, logo, vinyet, efek kata ----------
  const ikon = K.ikon;
  function watermark(T, tampil = 1) {
    const a = 0.62 * tampil * lin(T, 0.3, 0.9);
    if (a <= 0.001) return "";
    return `<div style="position:absolute;right:96px;top:58px;opacity:${a.toFixed(3)};display:flex;align-items:center;gap:10px;font:700 26px Poppins;color:#FFF;text-shadow:0 2px 6px rgba(0,0,0,.55)">${ikon.replace(/width="40" height="40"/, 'width="34" height="34"')}TernyataBegitu</div>`;
  }
  const logoYT = (T, a, b, o = {}) => K.logoYT(T, a, b, { x: o.x ?? 960, y: o.y ?? 120, uk: o.uk || 40 }).replace("width:800px", "width:800px");
  function vinyet(T, kuat = 0.32) {
    return `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0;pointer-events:none"><defs><radialGradient id="kpvg" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="${kuat}"/></radialGradient></defs><rect width="${W}" height="${H}" fill="url(#kpvg)"/></svg>`;
  }
  function efekKata(T, t0, teks, x, y, o = {}) {
    const u = T - t0, dur = o.lama || 1.1;
    if (u < 0 || u > dur) return "";
    const k = oExp(lin(u, 0, 0.18)), op = 1 - halus(lin(u, dur - 0.3, dur)), uk = o.uk || 110;
    return `<div style="position:absolute;left:${x}px;top:${y}px;transform:translate(-50%,-50%) rotate(${o.rot ?? -6}deg) scale(${(0.6 + 0.4 * k + 0.04 * lin(u, 0.18, dur)).toFixed(3)});opacity:${op.toFixed(3)};font:800 ${uk}px/1 Poppins;letter-spacing:-2px;color:${o.warna || WARNA.kuning};-webkit-text-stroke:${Math.round(uk * 0.1)}px ${WARNA.hitam};paint-order:stroke fill;text-shadow:${Math.round(uk * 0.06)}px ${Math.round(uk * 0.08)}px 0 rgba(0,0,0,.35);white-space:nowrap">${teks}</div>`;
  }
  function zonaAman() {
    return `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0;pointer-events:none"><rect x="96" y="54" width="1728" height="972" fill="none" stroke="#ff3355" stroke-width="3" stroke-dasharray="14 10"/><rect x="1150" y="620" width="770" height="460" fill="#ff3355" opacity=".18"/></svg>`;
  }

  root.KP = { W, H, WARNA, cl, lin, ioS, sinIO, halus, oExp, lerp, mix, kamera, jalur, goyang, komposisi, chipBab, subtitle, tebe, nadia, nadiaAnimasi, masuk, watermark, logoYT, vinyet, efekKata, zonaAman, waktu: K.waktu, teks: K.teks };
})(typeof window !== "undefined" ? window : globalThis);
