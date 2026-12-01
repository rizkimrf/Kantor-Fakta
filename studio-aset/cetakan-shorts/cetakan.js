/* CETAKAN SHORTS — modul bersama Shorts "Ternyata Begitu" (Kiki, 1 Des 2026; aturan HEMAT KUOTA Bos 30 Nov).
 * DIEKSTRAK (bukan ditulis ulang) dari dua video yang sudah lulus cek_mulus + QC:
 *   antrean/2026-11-30_s-1-eskalator/visual/video.html (format A) · antrean/2026-11-29_b4-02-cegukan/visual/video.html (format B).
 * Muat SETELAH tebe-rig.js, tokoh-nadia.js, kerangka-shorts.js (+ aset-set.js bila memakai CS.duniaJalan / ASET lain).
 * Perbaikan di file ini berlaku untuk SEMUA Shorts berikutnya — ubah dengan hati-hati, uji di cetakan-shorts/README.md §Uji.
 *
 *  CS.mulai({musik, ekor, cadangan})  → {W,KK,M,S,cel,AKHIR,D}; memasang window.JEDA, DURASI, MUSIK dari audio/waktu_kata.json
 *  CS.tema({...})                     → palet teks/chip (aksen, label, labelTeks, gelap, gelapRGB, nadia, nadiaTeks, kuning, oranye, krem)
 *  CS.tebeDi(p,cx,yKaki,w,{topi,cermin}) Tebe (tebe-rig) di dunia SVG, kaki di yKaki; topi = svg string (CS.helm(), dll.)
 *  CS.nadiaDi(e,cx,yKaki,w,{e2,k,bicara,rot,sy,a,cermin})  Nadia di dunia SVG; ekspresi yakin|katanya|kaget|malu|paham|senang
 *  CS.nadiaBicara(T) · CS.ngadu(T,e1,e2,a,d)   mulut Nadia ikut waktu kata pembicara 'nadia' · silang-pudar ekspresi
 *  CS.jalur(T,awal,[[a,b,{target},ease]]) · CS.pegas · CS.kick · CS.sentak · CS.f1
 *  CS.dunia(isi,cam,bg)                svg 1080x1920 dengan kamera {cx,cy,z,r} (koordinat dunia)
 *  CS.duniaJalan(T,o)                  SET UMUM jalan raya/gerbang (langit, bukit, jalan, marka bergerak, pagar) — isi o.belakang/o.depan
 *  CS.chip(T,CHIP) · CS.header(T,HDR) · CS.grup({ganti,gabung,tekan,maks}) · CS.subtitle(T,GRUP)
 *  CS.efekKata(teks,x,y,s,k,warna,rot) · CS.efek(T,[[teks,x,y,s,t0,t1,warna,rot]]) · CS.watermark(T,a)
 *  CS.pasang({BABAK, CHIP, HDR, GRUP, KATA, sisip, sampul, vinyet, logo})  → memasang window.render (+ #sampul)
 * Zona aman: chip y 246, kata kunci besar y 384–600, subtitle y 1318–1440, logo YT y 1405; x 56–900.
 */
(function (root) {
  const KS = root.KS;
  const { cl, lin, oBack, ioS, halus, lerp } = KS;
  const f1 = (v) => Math.round(v * 10) / 10;
  const CS = {};
  const TM = { aksen: "#2EC4B6", label: "#FFC93C", labelTeks: "#1B1530", gelap: "#1B1530", gelapRGB: "27,21,48",
    nadia: "#FF8A3D", nadiaTeks: "#FFD7B8", kuning: "#FFC93C", oranye: "#FF8A3D", krem: "#FFF4DC", merah: "#E8483B", teal: "#2EC4B6" };
  CS.T = TM;
  CS.tema = (o) => Object.assign(TM, o || {});
  let ST = { KK: [], AKHIR: 56 };

  // ---------- waktu (dari audio/waktu_kata.json; render_html.py mengisi window.WAKTU_KATA) ----------
  CS.mulai = function (o = {}) {
    const W = KS.waktu(root.WAKTU_KATA || [], []);
    root.JEDA = W.JEDA;
    const KK = W.kata, sela = o.selaCadangan || 0.44, KI = (i) => KK[i] || { m: i * sela, s: i * sela + 0.3 };
    const M = (i) => KI(i).m, S = (i) => KI(i).s;
    const cel = (i) => (KK[i] && KK[i - 1] ? (KK[i - 1].s + KK[i].m) / 2 : i * sela - 0.05);
    const AKHIR = KK.length ? KK[KK.length - 1].s : (o.cadangan || 56);
    root.DURASI = +(AKHIR + (o.ekor ?? 1.3)).toFixed(2);
    if (o.musik) root.MUSIK = o.musik;
    // cari indeks kata (untuk naskah baru tanpa menghitung manual): CS.i('gerbang', ke=1)
    const i = (w, ke = 1) => { let n = 0; for (let j = 0; j < KK.length; j++) if (KS.norm(KK[j].kata) === KS.norm(w) && ++n === ke) return j; console.warn("kata tidak ada:", w); return 0; };
    ST = { W, KK, M, S, cel, AKHIR, D: () => root.DURASI, i };
    CS.ST = ST;
    return ST;
  };

  // ---------- gerak ----------
  CS.f1 = f1;
  CS.jalur = (T, awal, segs) => { const v = Object.assign({}, awal); for (const [a, b, tgt, ease] of segs) { const k = (ease || ioS)(lin(T, a, b)); if (k <= 0) continue; for (const key in tgt) v[key] = lerp(v[key], tgt[key], k); } return v; };
  CS.pegas = (T, a, f = 9, r = 6) => (T < a ? 0 : Math.exp(-(T - a) * r) * Math.sin((T - a) * f * Math.PI));
  CS.kick = (T, a, r = 6) => (T < a ? 0 : T < a + 0.05 ? halus((T - a) / 0.05) : Math.exp(-(T - a - 0.05) * r));
  CS.sentak = (T, a) => { if (T < a - 0.07) return 0; const u = T - a; return u < 0 ? halus((u + 0.07) / 0.07) : Math.exp(-u * 9); };
  CS.LIN = (x) => x;
  CS.nadiaBicara = (T) => { for (const w of ST.KK) { if (w.pembicara !== "nadia") continue; if (T > w.m && T < w.s + 0.05) { const n = 0.5 + 0.5 * Math.sin(T * 19) * Math.sin(T * 7.3 + 1) + 0.25 * Math.sin(T * 31); return cl(n) * Math.min(1, (T - w.m) / 0.06, (w.s + 0.05 - T) / 0.06); } } return 0; };
  CS.ngadu = (T, e1, e2, a, d = 0.16) => ({ e: e1, e2, k: halus(lin(T, a, a + d)) });

  // ---------- tokoh ----------
  CS.helm = (warna = "#FF8A3D", gelap = "#E06A22") => `<g><path d="M96 168 Q96 76 200 70 Q304 76 304 168 Z" fill="${warna}" stroke="#1E1E1E" stroke-width="6" stroke-linejoin="round"/>
 <path d="M188 72 L188 166 M212 72 L212 166" stroke="${gelap}" stroke-width="10"/><path d="M76 170 Q200 152 324 170" fill="none" stroke="#1E1E1E" stroke-width="22" stroke-linecap="round"/><path d="M76 170 Q200 152 324 170" fill="none" stroke="${warna}" stroke-width="11" stroke-linecap="round"/></g>`;
  CS.tebeDi = function (p, cxx, yKaki, w, o = {}) {
    let s = root.tebeRigSVG(p);
    const topi = o.topi === true ? CS.helm() : o.topi || (o.helm ? CS.helm() : "");
    if (topi) { const i = s.lastIndexOf(" </g>\n</g></svg>"); if (i > 0) s = s.slice(0, i) + topi + s.slice(i); }
    s = s.replace(/<ellipse cx="200" cy="502"[^>]*\/>/, "");
    const h = w * 1.3, cy = yKaki - 0.6 * w, x = cxx - w / 2, y = cy - h / 2;
    s = s.replace(/<svg [^>]*>/, `<svg x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" viewBox="0 0 400 520" overflow="visible">`);
    if (o.cermin) s = `<g transform="translate(${f1(2 * cxx)} 0) scale(-1 1)">${s}</g>`;
    if (o.rot) s = `<g transform="rotate(${f1(o.rot)} ${f1(cxx)} ${f1(yKaki)})">${s}</g>`;
    return s;
  };
  // titik rig Tebe (400x520) → dunia, untuk menempel benda di tangan: CS.titikTebe(p.tanganN[0],p.tanganN[1],cx,yKaki,w)
  CS.titikTebe = (px, py, cxx, yKaki, w) => [cxx - w / 2 + (px * w) / 400, yKaki - 0.6 * w - 0.65 * w + (py * w) / 400];
  function nadiaSatu(e, cx, cy, w, o, a) {
    let s = root.nadiaSVG({ ekspresi: e, bicara: o.bicara || 0, kedip: !!o.kedip });
    if (o.tanpaBayang !== false) s = s.replace(/<ellipse cx="200" cy="504"[^>]*\/>/, "");
    const h = w * 1.3, x = cx - w / 2, y = cy - h / 2;
    s = s.replace(/<svg [^>]*>/, `<svg x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" viewBox="0 0 400 520" overflow="visible">`);
    if (o.cermin) s = `<g transform="translate(${f1(2 * cx)} 0) scale(-1 1)">${s}</g>`;
    const r = o.rot || 0, sy = o.sy || 1;
    return `<g opacity="${a.toFixed(3)}" transform="rotate(${f1(r)} ${f1(cx)} ${f1(cy + h * 0.45)}) translate(${f1(cx)} ${f1(cy + h * 0.45)}) scale(${(2 - sy).toFixed(3)} ${sy.toFixed(3)}) translate(${f1(-cx)} ${f1(-cy - h * 0.45)})">${s}</g>`;
  }
  // kaki di yKaki (sama dengan tebeDi). o.e2 + o.k = silang-pudar ekspresi (pakai CS.ngadu)
  CS.nadiaDi = function (e, cx, yKaki, w, o = {}) {
    const cy = yKaki - 0.605 * w, a = o.a ?? 1, k = cl(o.k || 0);
    if (!o.e2 || k <= 0.001) return nadiaSatu(e, cx, cy, w, o, a);
    if (k >= 0.999) return nadiaSatu(o.e2, cx, cy, w, o, a);
    return nadiaSatu(e, cx, cy, w, o, a * (1 - k)) + nadiaSatu(o.e2, cx, cy, w, o, a * k);
  };

  // ---------- kamera & set ----------
  CS.dunia = (isi, c, bg) => `<svg class="abs" width="1080" height="1920" style="left:0;top:0;background:${bg}"><g transform="translate(540 960) rotate(${f1(c.r || 0)}) scale(${c.z.toFixed(4)}) translate(${f1(-c.cx)} ${f1(-c.cy)})">${isi}</g></svg>`;
  // SET UMUM JALAN RAYA (jalur L-C "di jalan": e-toll, rem, lampu lalu lintas, SPBU…). Koordinat dunia: permukaan jalan y=0, x −3000..6000.
  // o: {P: ASET.PALET.siang|senja|malam, laju (px/dtk marka bergerak, 0 = diam), lajur:2, belakang, depan, tanpaBukit, warnaJalan}
  // Benda topik (gerbang tol, kartu, pembaca) ada di studio-aset/aset-<topik>.js dan diselipkan lewat o.belakang (di atas jalan) / o.depan.
  CS.duniaJalan = function (T, o = {}) {
    const A = root.ASET || {}, P = o.P || (A.PALET ? A.PALET.siang : { langit: ["#8FC6D8", "#DCEFEA"], jauh: "#A9C9C3", tengah: "#86B29D", jalan: "#A3A39B", jalanB: "#8C8C84", bayang: "rgba(40,50,40,.16)" });
    const jalan = o.warnaJalan || "#5E6573", bahu = "#7C8392", marka = "#F4EEDC";
    let s = A.langit ? `<g transform="translate(-3000 -2600)">${A.langit(P, 9000, 2600, T, { suryaX: o.suryaX ?? 3700, suryaY: o.suryaY ?? 900 })}</g>` : `<rect x="-3000" y="-2600" width="9000" height="2600" fill="${P.langit[0]}"/>`;
    if (!o.tanpaBukit && A.bukit) s += `<g transform="translate(-3000 0)">${A.bukit(9000, -40, 420, 7, P.jauh, 0)}${A.bukit(9000, -10, 220, 3, P.tengah, 0)}</g>`;
    s += `<rect x="-3000" y="-60" width="9000" height="70" fill="${P.tengah || "#86B29D"}"/>`;
    s += `<rect x="-3000" y="0" width="9000" height="2400" fill="${jalan}"/><rect x="-3000" y="0" width="9000" height="26" fill="${bahu}"/>`;
    const lajur = o.lajur || 2, lebar = 360, geser = ((T * (o.laju || 0)) % 260 + 260) % 260;
    for (let l = 1; l < lajur; l++) { const y = 26 + l * lebar; for (let x = -3000 - geser; x < 6000; x += 260) s += `<rect x="${f1(x)}" y="${y - 7}" width="140" height="14" rx="7" fill="${marka}" opacity=".85"/>`; }
    s += `<rect x="-3000" y="${26 + lajur * lebar}" width="9000" height="16" fill="${marka}" opacity=".7"/>`;
    if (A.pagar && o.pagar !== false) s += A.pagar(-3000, 6000, -40, Object.assign({ batang: "#9AA3B0" }, P));
    if (o.belakang) s += o.belakang;
    if (o.depan) s += o.depan;
    return s;
  };

  // ---------- chip bab kiri atas: [{a,b,lbl,isi:['teks ',['disorot']]}] ----------
  CS.chip = function (T, CHIP) {
    let h = "";
    for (const c of CHIP) {
      const k = (c.a <= 0 ? 1 : halus(lin(T, c.a, c.a + 0.22))) * (c.b < 90 ? 1 - halus(lin(T, c.b - 0.12, c.b + 0.1)) : 1) * (1 - halus(lin(T, ST.AKHIR + 0.1, ST.AKHIR + 0.4)));
      if (k <= 0.001) continue;
      const judul = c.isi.map((x) => (Array.isArray(x) ? `<span style="display:inline-block;background:${TM.aksen};color:#fff;border-radius:10px;padding:0 12px 2px;margin-left:2px">${x[0]}</span>` : `<span>${x}</span>`)).join("");
      h += `<div class="abs" style="left:56px;top:246px;opacity:${k.toFixed(3)};transform:translateX(${((1 - k) * -24).toFixed(1)}px);display:flex;flex-direction:column;gap:8px;align-items:flex-start">
  <span style="font:700 24px Poppins;letter-spacing:3px;color:${TM.labelTeks};background:${TM.label};padding:6px 14px 4px;border-radius:8px">${c.lbl}</span>
  <span style="font:700 40px/1.1 Poppins;color:#fff;background:rgba(${TM.gelapRGB},.74);padding:6px 16px 8px;border-radius:14px;letter-spacing:-.5px">${judul}</span></div>`;
    }
    return h;
  };
  // ---------- KATA KUNCI BESAR (format B: baris kecil putih + kata besar berwarna): [[a,b,'baris kecil','KATA BESAR',warna,'baris bawah']] ----------
  CS.header = function (T, HDR) {
    let h = "";
    for (const [a, b, kc, bs, wr, bawah] of HDR) {
      const k = (a <= 0 ? 1 : halus(lin(T, a, a + 0.16))) * (1 - halus(lin(T, b - 0.14, b)));
      if (k <= 0.001) continue;
      const uk = bs.length > 15 ? 74 : bs.length > 12 ? 88 : bs.length > 9 ? 100 : 112;
      h += `<div class="abs" style="left:60px;width:840px;top:388px;text-align:center;opacity:${k.toFixed(3)};transform:scale(${(a <= 0 ? 1 : 0.88 + 0.12 * oBack(lin(T, a, a + 0.22))).toFixed(3)});transform-origin:420px 60px">
  ${kc ? `<div style="font:700 38px Poppins;color:#fff;letter-spacing:1px;-webkit-text-stroke:9px ${TM.gelap};paint-order:stroke fill">${kc}</div>` : ""}
  <div style="font:700 ${uk}px/1.02 Poppins;letter-spacing:-2px;color:${wr || TM.kuning};-webkit-text-stroke:${Math.round(uk * 0.17)}px ${TM.gelap};paint-order:stroke fill;text-shadow:0 8px 0 rgba(${TM.gelapRGB},.45)">${bs}</div>
  ${bawah ? `<div style="margin-top:4px;font:700 40px Poppins;color:#fff;-webkit-text-stroke:8px ${TM.gelap};paint-order:stroke fill">${bawah}</div>` : ""}</div>`;
    }
    return h;
  };
  // ---------- subtitle kecil 2–4 kata, kata kunci disorot; baris Nadia berwarna lain ----------
  CS.grup = function (o = {}) {
    const WS = { kata: ST.W.kata.map((k) => Object.assign({}, k, { kata: k.kata.replace(/^Ooh\.\.\.$/, "Ooh…") })) };
    const G = KS.teks(WS, { maks: 3, ...o });
    for (const [awal, n] of o.satukan || []) { // gabung grup pendek: [['soalnya',1]]
      const i = G.findIndex((g) => KS.norm(g.kata[0].teks) === awal); if (i < 0) continue;
      const ikut = G.splice(i + 1, n); for (const g of ikut) G[i].kata.push(...g.kata); if (ikut.length) G[i].b = ikut[ikut.length - 1].b;
    }
    const NAD = new Set(ST.KK.filter((k) => k.pembicara === "nadia").map((k) => k.m.toFixed(3)));
    for (const g of G) g.nadia = NAD.has(g.kata[0].m.toFixed(3));
    return G;
  };
  CS.subtitle = function (T, GRUP) {
    const g = GRUP.find((x) => T >= x.a && T < x.b); if (!g) return "";
    const pjg = g.kata.map((w) => w.teks).join(" ").length, dua = pjg > 24, uk = dua ? 46 : 50;
    const k = lin(T, g.a, g.a + 0.12), op = k * (1 - lin(T, g.b - 0.1, g.b)) * (1 - halus(lin(T, ST.AKHIR + 0.1, ST.AKHIR + 0.3)));
    const nd = g.nadia;
    const isi = g.kata.map((w) => { const t = w.teks.toUpperCase(); return w.tekan ? `<span style="display:inline-block;background:${nd ? TM.nadia : TM.aksen};border-radius:10px;padding:0 10px 3px;margin:0 6px">${t}</span>` : `<span style="display:inline-block;margin:0 6px;color:${nd ? TM.nadiaTeks : "#fff"};-webkit-text-stroke:7px rgba(${TM.gelapRGB},.9);paint-order:stroke fill">${t}</span>`; }).join("");
    return `<div class="abs" style="left:80px;width:800px;top:${dua ? 1318 : 1372}px;text-align:center;white-space:${dua ? "normal" : "nowrap"};opacity:${op.toFixed(3)};transform:scale(${(0.9 + 0.1 * oBack(k)).toFixed(3)});font:700 ${uk}px/1.22 Poppins;color:#fff;text-shadow:0 4px 10px rgba(0,0,0,.4)">${isi}</div>`;
  };
  // ---------- efek kata komik (BRUK!, TIT!, KLAK!) ----------
  CS.efekKata = function (teks, x, y, s, k, warna, rot = -8) {
    if (k <= 0.001 || k >= 1) return "";
    const m = k < 0.25 ? 0.6 + 0.6 * halus(k / 0.25) : 1.2 - 0.2 * halus(cl((k - 0.25) / 0.2)), a = cl(k * 6) * (1 - halus(cl((k - 0.8) / 0.2)));
    return `<div style="position:absolute;left:${f1(x - 300)}px;width:600px;top:${f1(y - 60)}px;text-align:center;opacity:${a.toFixed(3)};transform:rotate(${rot}deg) scale(${(m * s).toFixed(3)});font:700 104px/1 Poppins;letter-spacing:-2px;color:${warna || TM.krem};-webkit-text-stroke:16px ${TM.gelap};paint-order:stroke fill;text-shadow:0 10px 0 rgba(${TM.gelapRGB},.55)">${teks}</div>`;
  };
  CS.efek = (T, daftar) => (daftar || []).map(([teks, x, y, s, t0, t1, warna, rot]) => CS.efekKata(teks, x, y, s, lin(T, t0, t1), warna, rot)).join("");
  CS.watermark = (T, a) => (a <= 0.001 ? "" : `<div class="abs" style="right:200px;top:240px;opacity:${(0.7 * a).toFixed(3)};display:flex;align-items:center;gap:8px;font:700 26px Poppins;color:#FFF;text-shadow:0 2px 6px rgba(0,0,0,.55)">${KS.ikon.replace('width="40" height="40"', 'width="34" height="34"')}TernyataBegitu</div>`);

  // ---------- pemasang render ----------
  // o: {BABAK:[{a,f,tr:'dorong'|'geser'|'silang',d:.5}], CHIP, HDR, GRUP, KATA (daftar efek kata), sisip(T) (jendela/penampang di atas set),
  //     atas(T) (lapisan teks tambahan), sampul() (html #sampul), vinyet (0.2), logo {y,x,uk}, wmMulai (2)}
  CS.pasang = function (o) {
    const V = () => document.getElementById("V");
    root.render = function (T) {
      root.__T = T;
      if (location.hash === "#sampul" && o.sampul) { V().innerHTML = o.sampul(); return; }
      let h = KS.komposisi(T, o.BABAK);
      h += KS.vinyet(T, o.vinyet ?? 0.2);
      let lap = o.sisip ? o.sisip(T) : "";
      lap += CS.chip(T, o.CHIP || []) + CS.header(T, o.HDR || []) + CS.subtitle(T, o.GRUP || []) + CS.efek(T, o.KATA) + (o.atas ? o.atas(T) : "");
      const wm = o.wmMulai ?? 2;
      lap += CS.watermark(T, halus(lin(T, wm, wm + 0.6)) * (1 - halus(lin(T, ST.AKHIR - 0.4, ST.AKHIR))));
      const lg = Object.assign({ y: 1405, x: 480, uk: 40 }, o.logo || {});
      lap += KS.logoYT(T, ST.AKHIR + 0.2, root.DURASI + 0.3, lg);
      h += `<div class="abs" style="inset:0">${lap}</div>`;
      V().innerHTML = h;
    };
    root.render(0);
  };

  root.CS = CS;
})(typeof window !== "undefined" ? window : globalThis);
