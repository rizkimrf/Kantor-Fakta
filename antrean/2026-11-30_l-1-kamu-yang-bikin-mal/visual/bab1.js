/* bab1.js — HOOK + BAB 1: LAPAK KEHUJANAN → TOKO → LORONG → MAL (naskah.json adegan bab 1, 0:00–1:30). Pemilik: Kiki. Hanya ubah file ini.
 * Semua waktu = penanda kata dari audio/waktu_kata.json (kt("kata", perkiraan) → kemunculan kata terdekat). f(T,u) memakai T global.
 * Semua helper di dalam IIFE (tidak bentrok dengan file bab lain). Tanpa tulisan/merek di gambar; Tunjungan Plaza = siluet generik + label "ilustrasi". */
(() => {
  // kamera "napas": dorong pelan terus-menerus (hanya zoom-in 0-10%) supaya layar tidak monoton > 3 dtk (cek_mulus)
  const KP = Object.assign({}, window.KP, { jalur: (T, a, s) => { const v = window.KP.jalur(T, a, s); v.z = (v.z ?? 1) * (1.05 + 0.05 * Math.sin(T * 1.1)); return v; } });
  const NB = 1, C = M.C, mix = M.mix;
  const norm = (s) => s.toLowerCase().replace(/[^a-z0-9\-]/g, "");
  const kt = (w, kira) => { const n = norm(w); let b = null; for (const q of W.kata) if (norm(q.kata) === n && (!b || Math.abs(q.m - kira) < Math.abs(b.m - kira))) b = q; return b && Math.abs(b.m - kira) < 2.5 ? b.m : kira; };
  const relU = (o, abs) => Object.defineProperty(o, "u", { get: () => abs - babA(NB), enumerable: true });
  const f1 = (v) => Math.round(v * 10) / 10, f3 = (v) => v.toFixed(3);
  const R = (x, y, w, h, fill, ex = "") => `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(Math.max(0, w))}" height="${f1(Math.max(0, h))}" fill="${fill}" ${ex}/>`;
  const G = (x, y, s, isi, rot = 0) => `<g transform="translate(${f1(x)} ${f1(y)})${rot ? ` rotate(${f1(rot)})` : ""} scale(${(+s).toFixed(4)})">${isi}</g>`;
  const OP = (v, isi) => (v <= 0.002 ? "" : `<g opacity="${f3(Math.min(1, v))}">${isi}</g>`);
  const nk = (T, a, d = 0.45) => halus(lin(T, a, a + d));                       // 0→1 halus mulai a
  const kd = (T, a, b, d = 0.35) => nk(T, a, d) * (1 - nk(T, b - d, d));      // muncul a, hilang b
  let _id = 0; const uid = (p) => `b1${p}${++_id}`;
  const dunia = (s, w = 5200, h = 3400) => `<svg width="${w}" height="${h}" style="position:absolute;left:-1600px;top:-1200px;overflow:visible"><g transform="translate(1600 1200)">${s}</g></svg>`;

  // ---------- Tebe (+ helm proyek, jambul "?" tetap tembus di atas helm) ----------
  const HELM = `<path d="M86 150 Q84 56 200 52 Q316 56 314 150 Z" fill="#F28C28" stroke="#1E1E1E" stroke-width="6" stroke-linejoin="round"/><path d="M182 56 Q200 52 218 56 L216 140 L184 140 Z" fill="#FFB866"/><path d="M64 146 Q200 124 336 146 L334 164 Q200 144 66 164 Z" fill="#D9700F" stroke="#1E1E1E" stroke-width="6" stroke-linejoin="round"/>`;
  function pakaiHelm(html) {
    const m = html.match(/<g transform="rotate\([-\d.]+ 204 84\)">/); if (!m) return html;
    const b = html.indexOf('<path d="M88 190', m.index); if (b < 0) return html;
    const jambul = html.slice(m.index, b), tanda = 'opacity=".8"/>', hl = html.indexOf(tanda, b); if (hl < 0) return html;
    return html.slice(0, hl + tanda.length) + HELM + jambul + html.slice(hl + tanda.length);
  }
  // animasi dengan waktu lokal (pegas jambul disimulasikan dari awal adegan, bukan dari 0:00)
  const animasi = (t0, kunci) => {
    const f = tebeAnimasi(kunci.map((q) => ({ ...q, t: q.t - t0, bicara: q.bicara && q.bicara.map((v) => v - t0), jalan: q.jalan && q.jalan.map((v) => v - t0) })));
    return (T) => f(Math.max(0, T - t0));
  };
  const tebe = (p, x, y, h, o = {}) => { const s = KP.tebe(p, x, y, h, o); return o.helm ? pakaiHelm(s) : s; };
  const posTangan = (x, y, h, hv, cermin) => [x + (cermin ? -1 : 1) * (hv[0] - 200) * h / 520, y - h * 500 / 520 + hv[1] * h / 520];

  // ---------- benda kecil lokal ----------
  const IKON = {
    kaos: (w) => `<path d="M-38 -34 L-14 -44 Q0 -34 14 -44 L38 -34 L48 -10 L30 -4 L30 40 L-30 40 L-30 -4 L-48 -10 Z" fill="${w}"/>`,
    sepatu: (w) => `<path d="M-50 22 L-46 -18 Q-30 -22 -20 -10 Q0 4 30 4 Q50 6 52 22 Z" fill="${w}"/><rect x="-52" y="20" width="106" height="10" rx="5" fill="#FFF4DC"/><path d="M-26 -8 l8 10 M-14 -2 l8 10" stroke="#FFF4DC" stroke-width="4" stroke-linecap="round"/>`,
    hp: (w) => `<rect x="-24" y="-44" width="48" height="88" rx="10" fill="#2B2F3A"/><rect x="-18" y="-36" width="36" height="66" rx="4" fill="${w}"/><circle cx="0" cy="37" r="3" fill="#777"/>`,
    mangkuk: (w) => `<path d="M-48 -4 L48 -4 Q44 40 0 42 Q-44 40 -48 -4 Z" fill="${w}"/><rect x="-52" y="-10" width="104" height="10" rx="5" fill="#FFF4DC"/><path d="M-18 -18 q-8 -12 0 -22 q8 -10 0 -22 M2 -18 q-8 -12 0 -22 q8 -10 0 -22 M22 -18 q-8 -12 0 -22 q8 -10 0 -22" stroke="#FFFFFF" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>`,
  };
  // toko depan (dipakai toko pertama & tetangga): (x,y) = dasar tengah. o.tembok 0..1 (bata naik), o.atap 0..1 (seng turun), o.papan, o.terang
  function tokoDepan(x, y, w, h, warna, ikon, T, o = {}) {
    const tb = o.tembok ?? 1, at = o.atap ?? 1, L = -w / 2, id = uid("tk");
    let isi = `<ellipse cx="0" cy="6" rx="${f1(w * 0.56)}" ry="14" fill="${C.bayang}"/>`;
    let dd = R(L, -h, w, h, o.dinding || C.dinding) + R(L, -h, 14, h, C.dinding2) + R(-L - 14, -h, 14, h, C.dinding2);
    for (let r = 0; r * 24 < h; r++) dd += `<path d="M${L} ${f1(-r * 24)} h${w}" stroke="${C.dindingG}" stroke-width="2" opacity=".35"/>` + Array.from({ length: Math.ceil(w / 48) }, (_, j) => `<path d="M${f1(L + j * 48 + (r % 2) * 24)} ${f1(-r * 24)} v-24" stroke="${C.dindingG}" stroke-width="2" opacity=".3"/>`).join("");
    const bx = L + w * 0.14, bw = w * 0.72, bh = h * 0.62;
    dd += R(bx, -bh, bw, bh, mix("#FFF3D6", warna, 0.22)) + R(bx, -bh, bw, 10, mix(warna, "#000", 0.15), 'opacity=".4"');
    if (o.terang) dd += R(bx, -bh, bw, bh, "#FFF6C8", `opacity="${f3(0.45 * o.terang)}"`);
    if (o.isi) dd += o.isi(bx, bw, bh); else if (ikon) dd += G(0, -bh * 0.5, Math.min(bw, bh) / 130, IKON[ikon](warna));
    dd += R(bx - 8, -10, bw + 16, 10, C.dindingG);
    // kanopi bergelombang warna toko (tanpa tulisan)
    let kn = `<path d="M${f1(L - 12)} ${f1(-h * 0.8)} h${f1(w + 24)} v18 h${f1(-(w + 24))}z" fill="${warna}"/>`;
    for (let j = 0; j < 6; j++) kn += `<path d="M${f1(L - 12 + j * (w + 24) / 6)} ${f1(-h * 0.8 + 18)} q${f1((w + 24) / 12)} 22 ${f1((w + 24) / 6)} 0z" fill="${j % 2 ? mix(warna, "#fff", 0.35) : warna}"/>`;
    dd += kn;
    if (tb < 1) dd = `<defs><clipPath id="${id}"><rect x="${L - 40}" y="${f1(-h * tb)}" width="${w + 80}" height="${f1(h * tb + 20)}"/></clipPath></defs><g clip-path="url(#${id})">${dd}</g>`
      + (tb > 0.01 ? R(L, -h * tb - 4, w, 6, C.kuning, 'opacity=".8"') : "");
    isi += dd;
    // atap seng (turun dari atas)
    if (at > 0.001) {
      const ay = -h - 22 - (1 - at) * 260;
      let s = `<path d="M${L - 30} ${ay + 26} L${L - 8} ${ay} L${-L + 8} ${ay} L${-L + 30} ${ay + 26} Z" fill="${C.logam}"/>`;
      for (let j = 0; j < 14; j++) s += `<path d="M${f1(L - 20 + j * (w + 40) / 14)} ${ay + 2} v22" stroke="${C.logamG}" stroke-width="3" opacity=".6"/>`;
      isi += OP(Math.min(1, at * 3), s);
    }
    if ((o.papan ?? 0) > 0.001) { // papan nama kosong (tanpa tulisan), bergoyang lalu diam
      const p = o.papan, ay = -h + 4 - (1 - p) * 60, sw = Math.sin(T * 5) * 6 * (1 - lin(T, o.papanT || 0, (o.papanT || 0) + 1.6));
      isi += OP(p * 1.6, G(0, ay, 1, `<line x1="-50" y1="-34" x2="-50" y2="0" stroke="${C.rangka}" stroke-width="3"/><line x1="50" y1="-34" x2="50" y2="0" stroke="${C.rangka}" stroke-width="3"/><rect x="-80" y="0" width="160" height="40" rx="8" fill="${warna}"/><rect x="-62" y="12" width="124" height="16" rx="6" fill="#FFF4DC" opacity=".55"/>`, sw));
    }
    return G(x, y, o.s || 1, isi);
  }
  function kerupuk(x, y, s, T, lem, goy) { // kantong kerupuk tergantung, lem 0..1 = melempem
    let isi = `<line x1="0" y1="-24" x2="0" y2="0" stroke="${C.karet}" stroke-width="3"/>`;
    const w = 72, h = 150 + 30 * lem;
    isi += `<path d="M${-w / 2} 0 L${w / 2} 0 L${f1(w / 2 + 10 * lem)} ${f1(h * 0.8)} Q0 ${f1(h + 22 * lem)} ${f1(-w / 2 - 10 * lem)} ${f1(h * 0.8)} Z" fill="#EAF6FF" opacity=".5"/>`;
    for (let i = 0; i < 5; i++) { const cy = 24 + i * 25 + lem * i * 7; isi += `<ellipse cx="${f1((i % 2 ? 6 : -6) * (1 - lem))}" cy="${f1(cy)}" rx="${f1(27 + lem * 5)}" ry="${f1(11 * (1 - 0.6 * lem))}" fill="${mix("#F6E3B0", "#B7A06A", lem)}" transform="rotate(${f1(lem * (i % 2 ? 22 : -22))} 0 ${f1(cy)})"/>`; }
    isi += `<rect x="-16" y="-6" width="32" height="11" rx="4" fill="${C.toko[0]}"/>`;
    return G(x, y, s, isi, Math.sin(T * 2.2) * 3 * goy);
  }
  const tetes = (x, y, T, n, rentang, ph = 0) => { let s = ""; for (let i = 0; i < n; i++) { const u = ((T * 1.4 + i / n + ph) % 1); s += `<ellipse cx="${f1(x + (i - n / 2) * 18)}" cy="${f1(y + u * rentang)}" rx="4" ry="7" fill="${C.airT}" opacity="${f3(0.9 * (1 - u))}"/>`; } return s; };
  function lahanKosong(x, y) { // tanah becek kosong di belakang lapak
    let s = `<path d="M${x - 420} ${y} Q${x} ${y - 40} ${x + 520} ${y} L${x + 560} ${y + 40} L${x - 460} ${y + 40} Z" fill="#7A604C"/>`;
    s += `<ellipse cx="${x - 120}" cy="${y + 12}" rx="120" ry="14" fill="${C.air}" opacity=".45"/><ellipse cx="${x + 230}" cy="${y + 20}" rx="80" ry="10" fill="${C.air}" opacity=".4"/>`;
    s += `<line x1="${x + 40}" y1="${y - 10}" x2="${x + 40}" y2="${y - 150}" stroke="#8A5A30" stroke-width="8"/><path d="M${x + 44} ${y - 150} l80 22 l-80 22 z" fill="${C.kuning}"/>`;
    for (let i = 0; i < 6; i++) s += `<path d="M${x - 340 + i * 150} ${y - 6} q6 -26 12 0 q6 -18 12 0" fill="#6E8F4E"/>`;
    return s;
  }
  const jalanan = (x0, x1, y) => R(x0, y, x1 - x0, 40, C.jalanB) + R(x0, y + 40, x1 - x0, 1400, C.jalan) + Array.from({ length: Math.ceil((x1 - x0) / 240) }, (_, i) => R(x0 + i * 240 + 40, y + 170, 120, 12, C.marka, 'opacity=".5"')).join("");
  const latarKota = (T, cx, o) => `<g transform="translate(${f1(-300 - (cx - 960) * 0.12)} 0)">${M.langitKota(2600, 1080, T, o)}</g>`;

  // ================= ADEGAN 1: lapak kehujanan (0 – 15,4) =================
  const t = {
    angin: kt("anginnya", 6.56), byur: kt("Byur!", 8.11), kaos: kt("Kaos", 8.8), kerupuk: kt("kerupuknya", 10.4), gimana: kt("Gimana", 12.29), mal1: kt("mal,", 14.2),
    sambil: kt("Sambil", 15.41), cara: kt("cara", 17.16), dan: kt("Dan", 19.84), gelap: kt("gelap.", 23.68), walau: kt("Walaupun", 24.28), padam: kt("padam.", 25.44),
    oke: kt("Oke,", 26.16), atap: kt("atap", 27.92), tembok: kt("tembok", 29.16), hujan2: kt("Hujan", 30.53), dagangan: kt("dagangan", 31.47), resmi: kt("resmi", 32.8), toko1: kt("toko.", 33.44),
    tapi1: kt("Tapi", 34.16), pergi: kt("pergi.", 37.12), gampang: kt("Gampang!", 37.95), diskon: kt("diskon", 39.43), aja: kt("aja!", 40.27), diskon2: kt("Diskon", 42.22), kamu2: kt("Kamu", 43.82), bangkrut: kt("bangkrut", 44.38),
    masalah: kt("Masalahnya,", 45.82), jauh: kt("jauh-jauh", 47.62), doang: kt("doang.", 48.94), ajak: kt("ajak", 50.54), sepatu: kt("sepatu,", 51.9), ha: kt("ha", 53.02), warung: kt("warung", 53.82), jejerin: kt("jejerin", 55.9), atapP: kt("atap", 58.06),
    sekarang: kt("Sekarang", 59.26), pulang: kt("pulangnya", 61.63), nenteng: kt("nenteng", 62.02), tiga: kt("tiga.", 62.34), kecipratan: kt("kecipratan", 63.9), semua: kt("Semua", 65.66),
    tapi3: kt("Tapi", 67.18), mentok: kt("mentok", 69.74), jadi3: kt("Jadi", 71.18), tumpuk: kt("tumpuk", 71.9), satu: kt("Satu", 73.5), dua: kt("dua,", 74.54), lima: kt("lima.", 75.58), ini: kt("Ini", 76.3), mal2: kt("mal.", 77.18),
    banyak: kt("Banyak", 77.98), gedung: kt("gedung,", 79.18), atap3: kt("atap.", 80.06), tunjungan: kt("Tunjungan", 80.94), langsung: kt("langsung", 82.74), tumbuh: kt("tumbuh", 84.38), enam: kt("enam", 86.3), gedung6: kt("gedung.", 86.54),
    tapi4: kt("Tapi", 87.42), sepi: kt("sepi", 89.74),
  };

  const A1 = 0;
  const tebe1 = animasi(A1, [
    { t: 0, pose: "menarikTuas" }, { t: 1.5, pose: "semangat", transisi: 0.25 }, { t: 2.0, pose: "menarikTuas", transisi: 0.25 }, { t: 3.75, pose: "bangga" },
    { t: 4.6, pose: "melambai" }, { t: 5.7, pose: "bangga" }, { t: t.angin + 0.25, pose: "kaget", loncat: true }, { t: t.byur + 0.12, pose: "sedih" },
    { t: t.gimana, pose: "tutupHidung", transisi: 0.3 }, { t: t.gimana + 0.9, pose: "berpikir", jalan: [t.gimana + 0.95, t.gimana + 1.95] }, { t: t.mal1, pose: "semangat", loncat: true, tanda: "!" },
  ]);
  function adegan1(T) {
    const c = KP.jalur(T, { cx: 1120, cy: 640, z: 1.42 }, [
      [0, 3.6, { cx: 1150, cy: 650, z: 1.55 }, (x) => x],
      [4.1, 6.0, { cx: 960, cy: 620, z: 1.0 }],
      [t.kaos - 0.3, t.kaos + 0.6, { cx: 830, cy: 700, z: 1.65 }],
      [t.kerupuk - 0.4, t.kerupuk + 0.5, { cx: 690, cy: 690, z: 1.85 }],
      [t.gimana - 0.1, t.gimana + 0.8, { cx: 1180, cy: 640, z: 1.3 }],
      [t.gimana + 0.9, t.sambil, { cx: 1760, cy: 620, z: 1.0 }],
    ]);
    const angin = 1 + 2.4 * nk(T, t.angin, 0.6), sudut = 12 + 30 * nk(T, t.angin, 0.8), basah = 0.15 + 0.85 * nk(T, t.byur, 0.5);
    const lem = nk(T, t.kerupuk, 1.0);
    const tx = 1290 + 330 * halus(lin(T, t.gimana + 0.95, t.gimana + 1.95)), cermin = T < t.gimana + 0.9;
    const p = tebe1(T), [hx, hy] = posTangan(tx, 905, 300, p.tanganN, cermin);
    let w = jalanan(-1200, 3400, 880) + lahanKosong(2150, 880) + M.riak(-200, 2600, 930, T, { n: 22 });
    w += M.lapakHujan(900, 880, 1, T, { basah, angin, bocor: 1, lampu: 1 });
    for (let i = 0; i < 3; i++) w += kerupuk(620 + i * 46, 640, 0.62, T + i, lem, angin);
    // tali terpal: dari sudut terpal ke tangan Tebe (mengencang saat ditarik)
    const tarik = 1 - nk(T, 3.5, 0.5);
    if (tarik > 0.01) w += OP(tarik, `<path d="M1210 ${f1(600)} Q${f1((1210 + hx) / 2)} ${f1((600 + hy) / 2 + 18 + Math.sin(T * 9) * 6)} ${f1(hx)} ${f1(hy)}" stroke="#E9DCC0" stroke-width="5" fill="none"/>`);
    w += OP(nk(T, 3.4, 0.3) * (1 - nk(T, 5, 0.6)), `<circle cx="1206" cy="602" r="${f1(10 + 4 * Math.sin(T * 6))}" fill="${C.kuning}" opacity=".8"/>`);
    // tetes dari kaos basah & tubuh Tebe
    if (T > t.byur) w += OP(nk(T, t.byur + 0.3, 0.5), tetes(760, 770, T, 5, 100) + tetes(980, 770, T, 4, 100, 0.4));
    let tk = tebe(p, tx, 905, 300, { cermin, gelap: 0.25 + 0.35 * nk(T, t.byur, 0.4) });
    if (T > t.byur) tk += svg(OP(nk(T, t.byur, 0.3) * (1 - nk(T, t.gimana + 0.4, 0.6)), tetes(tx, 640, T, 4, 220, 0.2)));
    // hembusan angin dari samping
    let hb = ""; const kA = kd(T, t.angin, t.byur + 1.2, 0.4);
    for (let i = 0; i < 6 && kA > 0; i++) { const u = (T * 1.3 + i / 6) % 1; hb += `<path d="M${f1(300 + u * 1200)} ${640 + i * 34} q60 -18 120 0 q60 18 120 0" stroke="#FFFFFF" stroke-width="5" fill="none" stroke-linecap="round" opacity="${f3(kA * Math.sin(Math.PI * u) * 0.7)}"/>`; }
    // cipratan BYUR (gelombang air dari samping)
    const ub = lin(T, t.byur - 0.05, t.byur + 0.8); let by = "";
    if (ub > 0 && ub < 1) { const x = 420 + ub * 760, o = Math.sin(Math.PI * ub); by = `<g opacity="${f3(o * 0.9)}"><path d="M${f1(x - 260)} 860 Q${f1(x - 120)} ${f1(620 - 40 * o)} ${f1(x)} ${f1(700)} Q${f1(x + 80)} 620 ${f1(x + 150)} 760 L${f1(x + 120)} 880 Z" fill="${C.air}"/>${Array.from({ length: 9 }, (_, i) => `<circle cx="${f1(x - 120 + i * 40)}" cy="${f1(640 - Math.sin(i * 1.7) * 60 - ub * 80)}" r="${8 + (i % 3) * 4}" fill="${C.airT}"/>`).join("")}</g>`; }
    return svg(latarKota(T, c.cx, { senja: 0.55, hujan: 1 })) + KP.kamera(dunia(w + hb + by) + tk, c) + svg(M.hujan(1920, 1080, T, { deras: 1, sudut }));
  }

  // ================= ADEGAN 2: kilas cara kerja mal (15,4 – 19,8) =================
  const tebe2 = animasi(t.sambil, [{ t: t.sambil, pose: "semangat", loncat: true, tanda: "!" }, { t: t.cara - 0.2, pose: "menjelaskan" }, { t: t.cara + 1.3, pose: "sorak" }]);
  function kartu(isiFn, T, a, i) {
    const k = lin(T, a, a + 2.7); if (k <= 0 || k >= 1) return "";
    const x = lerp(2250, -330, KP.sinIO(k) * 0.35 + k * 0.65), y = 300 + (i % 2) * 70, rot = lerp(14, -14, k), sc = 0.85 + 0.15 * Math.sin(Math.PI * k);
    return G(x, y, sc * 1.2, `<rect x="-235" y="-165" width="470" height="330" rx="28" fill="#1D2752"/><rect x="-235" y="-165" width="470" height="330" rx="28" fill="none" stroke="#3B4C8F" stroke-width="6"/><g>${isiFn(T)}</g>`, rot * 0.3);
  }
  const KARTU = [
    (T) => M.eskalator(-150, 92, 0.42, T, { naik: 300, laju: 2.4, penampang: 1 }),
    (T) => M.kipas(-70, 0, 82, T, { laju: 2.2 }) + M.hembus(30, -10, 1, T, 1) + M.hembus(30, 40, 1, T + 0.4, 1),
    (T) => M.gedungParkir(0, 110, 0.34, T, { lantai: 2, slot: 6, isi: (i, j) => (i * 3 + j * 5 + Math.floor(T * 1.5)) % 4 !== 0 }),
    (T) => M.sprinkler(0, 30, 0.85, T, { panas: 1, pecah: (T * 0.6) % 1 > 0.5 ? 1 : 0.2 }),
  ];
  function adegan2(T) {
    const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.06 }, [[t.sambil, t.dan, { cx: 960, cy: 540, z: 0.98 }, (x) => x]]);
    let bg = `<defs><radialGradient id="b1m" cx=".5" cy=".55" r=".7"><stop offset="0" stop-color="#3C4C9A"/><stop offset="1" stop-color="#1A2148"/></radialGradient></defs><rect x="-200" y="-200" width="2320" height="1480" fill="url(#b1m)"/>`;
    for (let i = 0; i < 14; i++) bg += `<path d="M${-200 + i * 170} -200 v1480" stroke="#5D6FC0" stroke-width="2" opacity=".18"/><path d="M-200 ${-200 + i * 110} h2320" stroke="#5D6FC0" stroke-width="2" opacity=".18"/>`;
    let kk = ""; KARTU.forEach((f, i) => (kk += kartu(f, T, t.sambil - 0.5 + i * 1.05, i)));
    return KP.kamera(svg(bg + kk) + tebe(tebe2(T), 960, 1010, 470, { helm: 1 }), c);
  }

  // ================= ADEGAN 3: teaser mal gelap + PLN padam (19,8 – 26,1) =================
  function blokKota(x, base, w, h, nyala, seed) {
    let s = R(x - w / 2, base - h, w, h, mix("#2F3566", "#161B36", 1 - nyala)) + R(x - w / 2 - 6, base - h - 10, w + 12, 12, "#262B55");
    let r = seed; const ac = () => (r = (r * 9301 + 49297) % 233280) / 233280;
    for (let jy = base - h + 22; jy < base - 20; jy += 34) for (let jx = x - w / 2 + 16; jx < x + w / 2 - 20; jx += 30) if (ac() > 0.4) s += R(jx, jy, 14, 18, C.jendelaKota, `opacity="${f3((0.25 + 0.6 * ac()) * nyala)}"`);
    return s;
  }
  function adegan3(T) {
    const c = KP.jalur(T, { cx: 960, cy: 690, z: 1.32 }, [[t.dan, t.walau - 0.2, { cx: 960, cy: 700, z: 1.5 }, (x) => x], [t.walau - 0.1, t.walau + 1.3, { cx: 960, cy: 640, z: 0.74 }]]);
    const uKd = halus(lin(T, t.gelap - 1.1, t.gelap + 0.1)), kedip = (1 - uKd) * (1 - 0.3 * Math.sin(Math.PI * uKd) * (0.5 + 0.5 * Math.sin(T * 12)));  // redup mulus (tanpa kedip biner per frame)
    let w = R(-1800, 940, 5600, 1400, "#1E2240");
    const urut = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5];
    urut.forEach((i, n) => { const d = Math.abs(i); const ny = 1 - nk(T, t.walau + 0.25 + (5 - d) * 0.16, 0.18); w += blokKota(960 + i * 330, 940, 250 + (n % 3) * 30, 240 + ((n * 7) % 5) * 60, ny, 11 + n); });
    w += M.gedungMal(960, 940, 0.62, T, { lantai: 5, maks: 5, penampang: 1, gelap: 1 - kedip, ramai: 0.7, diam: 1 });
    w += M.tandaKeluar(760, 940 - 2 * 150 * 0.62 - 60, 0.42, T, { nyala: 1 });
    // tiang listrik memercik saat padam
    const pc = kd(T, t.walau + 0.1, t.walau + 0.9, 0.12);
    w += `<line x1="1820" y1="940" x2="1820" y2="560" stroke="#4A4E70" stroke-width="12"/><line x1="1760" y1="590" x2="1880" y2="590" stroke="#4A4E70" stroke-width="8"/><path d="M1760 590 Q1500 640 1260 600 M1880 590 Q2100 640 2400 600" stroke="#2A2E48" stroke-width="3" fill="none"/>`;
    if (pc > 0) w += `<g opacity="${f3(pc * (0.6 + 0.4 * Math.sin(T * 60)))}">${Array.from({ length: 8 }, (_, i) => { const a = i * 0.8 + T * 9; return `<line x1="1820" y1="580" x2="${f1(1820 + Math.cos(a) * 60)}" y2="${f1(580 + Math.sin(a) * 60)}" stroke="#FFE27A" stroke-width="5" stroke-linecap="round"/>`; }).join("")}<circle cx="1820" cy="580" r="22" fill="#FFF3B0"/></g>`;
    const gl = 0.55 * nk(T, t.gelap - 0.2, 0.5) + 0.3 * nk(T, t.padam, 0.6);
    return svg(M.langitKota(1920, 1080, T, { malam: 1, senja: 0 })) + KP.kamera(dunia(w), c) + svg(M.gelapPLN(1920, 1080, gl));
  }

  // ================= ADEGAN 4: bikin toko → pembeli lewat → Nadia diskon (26,1 – 45,6) =================
  const tebe4 = animasi(t.oke, [
    { t: t.oke, pose: "semangat", loncat: true }, { t: t.atap - 0.1, pose: "sorak" }, { t: t.tembok - 0.1, pose: "menarikTuas" }, { t: t.tembok + 0.35, pose: "semangat", transisi: 0.2 },
    { t: t.tembok + 0.7, pose: "menarikTuas", transisi: 0.2 }, { t: t.tembok + 1.05, pose: "semangat", transisi: 0.2 }, { t: t.hujan2, pose: "bangga" }, { t: t.resmi, pose: "menarikTuas", tanda: "!" },
    { t: t.toko1 + 0.3, pose: "bangga" }, { t: t.tapi1 + 0.4, pose: "melambai" }, { t: t.pergi + 0.1, pose: "sedih" }, { t: t.gampang + 0.3, pose: "penasaran" },
    { t: t.diskon2, pose: "curiga", bicara: [t.diskon2, t.diskon2 + 1.2] }, { t: t.kamu2, pose: "menghitung", bicara: [t.kamu2, t.kamu2 + 1.5] }, { t: t.bangkrut + 0.8, pose: "sedih" },
  ]);
  const nadia4 = KP.nadiaAnimasi([{ t: 0, ekspresi: "yakin", bicara: [t.gampang, t.aja + 0.7] }, { t: t.bangkrut, ekspresi: "kaget" }, { t: t.bangkrut + 0.75, ekspresi: "malu" }]);
  const raks = (bx, bw, bh) => { let s = `<line x1="${f1(bx + 20)}" y1="${f1(-bh + 30)}" x2="${f1(bx + bw - 20)}" y2="${f1(-bh + 30)}" stroke="${C.rangka}" stroke-width="5"/>`; const kaos = ["#E97B5F", "#F2B84B", "#5FB3A8", "#8C7BD1", "#E56B8A"]; for (let i = 0; i < 5; i++) s += G(bx + 50 + i * (bw - 100) / 4, -bh + 80, 0.8, IKON.kaos(kaos[i])); return s + R(bx + 10, -70, bw - 20, 60, "#A8703F"); };
  const lewat = (T, a, x0, v, warna, lirik) => { const tau = T - a - 0.42 * halus(lin(T, lirik, lirik + 0.9)); return { x: x0 - v * tau, jalan: 1 - 0.8 * kd(T, lirik, lirik + 0.9, 0.3) }; };
  function adegan4(T) {
    const c = KP.jalur(T, { cx: 1020, cy: 640, z: 1.15 }, [
      [t.atap - 0.3, t.atap + 0.6, { cx: 980, cy: 560, z: 1.0 }], [t.dagangan - 0.3, t.dagangan + 0.5, { cx: 900, cy: 690, z: 1.6 }], [t.resmi - 0.2, t.resmi + 0.6, { cx: 960, cy: 600, z: 1.2 }],
      [t.tapi1, t.tapi1 + 1.2, { cx: 1000, cy: 650, z: 1.02 }], [t.gampang - 0.3, t.gampang + 0.5, { cx: 1270, cy: 640, z: 1.1 }],
      [t.kamu2 - 0.2, t.kamu2 + 0.6, { cx: 1240, cy: 660, z: 1.55 }], [t.bangkrut + 0.5, t.masalah + 0.2, { cx: 1300, cy: 650, z: 1.2 }],
    ]);
    const hujan = 0.8 * (1 - nk(T, t.hujan2 + 1.3, 1.6));
    const tembok = halus(lin(T, t.tembok - 0.3, t.tembok + 1.3)), atap = halus(lin(T, t.atap, t.atap + 0.6)) * 0.35 + 0.65 * halus(lin(T, t.tembok + 1.2, t.tembok + 1.8));
    let w = jalanan(-1200, 3400, 880) + lahanKosong(2150, 880);
    w += OP(1 - nk(T, t.atap, 0.8), M.lapakHujan(900, 880, 1, T, { basah: 0.9, angin: 0.6, bocor: 0.5 }));
    w += OP(nk(T, t.atap - 0.2, 0.5), tokoDepan(900, 880, 560, 360, C.toko[0], null, T, { tembok, atap, papan: nk(T, t.resmi, 0.7), papanT: t.resmi, isi: raks, terang: 0.6 * kd(T, t.dagangan, t.resmi + 0.4) }));
    // bata beterbangan dari tangan Tebe ke tembok
    for (let i = 0; i < 6; i++) { const a = t.tembok - 0.3 + i * 0.25, u = lin(T, a, a + 0.45); if (u > 0 && u < 1) w += G(lerp(1250, 700 + i * 110, u), lerp(700, 880 - 360 * tembok, u) - Math.sin(Math.PI * u) * 120, 1, `<rect x="-20" y="-10" width="40" height="20" rx="3" fill="#C9744F"/>`, u * 360); }
    // hujan memantul di atap seng
    const pt = kd(T, t.hujan2 - 0.2, t.hujan2 + 2.2, 0.4);
    for (let i = 0; i < 12 && pt > 0; i++) { const u = (T * 2.2 + i / 12) % 1; w += `<circle cx="${f1(640 + i * 48 + u * 20)}" cy="${f1(495 - Math.sin(Math.PI * u) * 40)}" r="4" fill="${C.airT}" opacity="${f3(pt * (1 - u))}"/>`; }
    // pejalan lewat & daun kering
    const org = [[t.tapi1 - 0.4, 2200, 300, 1, t.tapi1 + 2.4], [t.tapi1 + 0.4, 2500, 320, 4, t.tapi1 + 3.4], [t.tapi1 + 1.6, 2400, 290, 6, t.pergi + 0.6]];
    for (const [a, x0, v, wr, lr] of org) { const q = lewat(T, a, x0, v, wr, lr); if (T > a - 0.5 && q.x > -600 && q.x < 2800) w += M.pengunjung(q.x, 900, 1.25, T, { warna: wr, jalan: q.jalan, arah: -1, tas: wr === 4 }); }
    const ud = lin(T, t.tapi1 + 1.0, t.pergi + 1.5); if (ud > 0 && ud < 1) w += G(lerp(2000, -200, ud), 905 - Math.abs(Math.sin(ud * 18)) * 18, 1, `<path d="M-18 0 Q0 -22 18 0 Q0 10 -18 0Z" fill="#C9933F"/><line x1="-18" y1="0" x2="18" y2="0" stroke="#8A5A30" stroke-width="2"/>`, ud * 900);
    // kotak uang kosong di meja
    w += OP(nk(T, t.kamu2, 0.4), G(760, 812, 1, `<rect x="-60" y="-30" width="120" height="44" rx="6" fill="#5A6D8C"/><path d="M-60 -30 L-50 -70 L70 -70 L60 -30Z" fill="#7C8FAE"/><rect x="-48" y="-24" width="96" height="30" fill="#2E3A55"/>`));
    const p = tebe4(T), tx = 1250 + 20 * Math.sin(T * 0.6), ty = 905;
    let tk = tebe(p, tx, ty, 290, { helm: 1, cermin: T > t.gampang && T < t.masalah });
    // dompet kosong + ngengat keluar
    const dk = nk(T, t.kamu2 + 0.1, 0.4);
    if (dk > 0.01) {
      const cm = T > t.gampang, [ax, ay] = posTangan(tx, ty, 290, p.tanganK, cm), [bx, by] = posTangan(tx, ty, 290, p.tanganN, cm), mx = (ax + bx) / 2, my = (ay + by) / 2 - 10, buka = nk(T, t.kamu2 + 0.3, 0.4);
      let dp = `<rect x="-46" y="-20" width="46" height="40" rx="6" fill="#6B4A2E" transform="rotate(${f1(-buka * 28)} 0 20)"/><rect x="0" y="-20" width="46" height="40" rx="6" fill="#7E5A38" transform="rotate(${f1(buka * 28)} 0 20)"/>`;
      const um = lin(T, t.kamu2 + 0.5, t.kamu2 + 2.4);
      if (um > 0) { const nx = Math.sin(um * 14) * 30 + um * 40, ny = -um * 220, sy = Math.abs(Math.sin(T * 26)); dp += `<g transform="translate(${f1(nx)} ${f1(ny)})" opacity="${f3(1 - lin(um, 0.8, 1))}"><ellipse cx="0" cy="0" rx="5" ry="10" fill="#5B5246"/><ellipse cx="-12" cy="-2" rx="13" ry="${f1(3 + 8 * sy)}" fill="#C9BBA2"/><ellipse cx="12" cy="-2" rx="13" ry="${f1(3 + 8 * sy)}" fill="#C9BBA2"/></g>`; }
      tk += svg(OP(dk, G(mx, my, 1.2, dp)));
    }
    // Nadia + toa + spanduk merah
    const dn = KP.masuk(T, t.gampang - 0.35, null, { dari: "kanan", jarak: 620 });
    let nd = "";
    if (dn.op > 0.01) {
      const nx = 1640, ny = 912, nh = 330, rh = posTangan(nx, ny, nh, [330, 230]), lh = posTangan(nx, ny, nh, [146, 386]);
      const jatuh = nk(T, t.bangkrut, 0.9), bu = nk(T, t.diskon - 0.1, 0.5);
      let sp = `<line x1="0" y1="20" x2="0" y2="-300" stroke="${C.rangka}" stroke-width="7"/><path d="M0 -300 h170 v${f1(230 * bu)} h-170z" fill="#E8453C"/>`;
      if (bu > 0.5) sp += `<path d="M14 ${f1(-280)} h142 M14 ${f1(-252)} h142" stroke="#FFF4DC" stroke-width="8" opacity="${f3((bu - 0.5) * 1.6)}"/><circle cx="85" cy="-170" r="${f1(46 * bu)}" fill="#FFC93C"/><path d="M68 -150 L102 -190" stroke="#E8453C" stroke-width="8" stroke-linecap="round"/><circle cx="68" cy="-186" r="8" fill="#E8453C"/><circle cx="102" cy="-154" r="8" fill="#E8453C"/>`;
      const toa = `<path d="M0 -10 L60 -34 L60 34 L0 10 Z" fill="#F2F2F2"/><rect x="-24" y="-12" width="26" height="24" rx="4" fill="#E8453C"/><rect x="-10" y="8" width="10" height="26" fill="#444"/>`;
      nd = svg(G(rh[0], rh[1], 1, sp, jatuh * 64) + G(lh[0] + 14, lh[1] - 10, 1.7, toa, -18 + jatuh * 62)) ;
      nd = tokoh(KP.nadia(nadia4(T), nx, ny, nh) + `<div style="position:absolute;inset:0;opacity:${f3(1 - jatuh * 0.6)}">${nd}</div>`, dn);
    }
    return svg(latarKota(T, c.cx, { senja: lerp(0.55, 0.25, nk(T, t.hujan2, 2)), hujan: hujan })) + KP.kamera(dunia(w) + tk + nd, c) + svg(M.hujan(1920, 1080, T, { deras: hujan, sudut: 14 }));
  }

  // ================= ADEGAN 5: rumah jauh, satu toko doang (45,8 – 49,8) =================
  const tebe5 = animasi(t.masalah, [{ t: t.masalah, pose: "sedih" }, { t: t.doang - 0.2, pose: "angkatBahu" }]);
  function rumah(x, y) { return G(x, y, 1, `<rect x="-120" y="-150" width="240" height="150" fill="#F3E4CF"/><path d="M-150 -146 L0 -250 L150 -146Z" fill="#E97B5F"/><rect x="-30" y="-90" width="60" height="90" fill="#8A5A30"/><rect x="-100" y="-120" width="50" height="40" fill="#8FD3D6"/><rect x="50" y="-120" width="50" height="40" fill="#8FD3D6"/>`); }
  function adegan5(T) {
    const c = KP.jalur(T, { cx: 420, cy: 720, z: 1.35 }, [[t.masalah + 0.4, t.jauh + 0.6, { cx: 1080, cy: 700, z: 0.82 }], [t.doang - 0.3, t.ajak, { cx: 1000, cy: 720, z: 0.95 }]]);
    let w = R(-1200, 880, 4600, 1400, "#8FB86A") + R(-1200, 880, 4600, 26, "#7AA457") + R(300, 900, 1600, 46, "#C9B48A");
    for (let i = 0; i < 21; i++) w += R(330 + i * 76, 919, 40, 8, "#FFF4DC", 'opacity=".6"');
    w += rumah(200, 885) + tokoDepan(1960, 885, 300, 230, C.toko[0], "kaos", T, {});
    for (let i = 0; i < 5; i++) w += G(640 + i * 260, 860, 1, `<circle cx="0" cy="-60" r="44" fill="#6E9F52"/><rect x="-7" y="-30" width="14" height="30" fill="#7A5A3A"/>`);
    // pembeli berangkat, ngos-ngosan, balik badan
    const balik = t.doang - 0.4, maju = 330 + 470 * halus(lin(T, t.masalah + 0.5, balik)), x = T < balik ? maju : 800 - 300 * halus(lin(T, balik + 0.3, balik + 2.0));
    w += M.pengunjung(x, 910, 1.3, T, { warna: 2, jalan: T < balik ? 0.9 : kd(T, balik + 0.3, balik + 2.0, 0.2), arah: T < balik + 0.25 ? 1 : -1 });
    w += OP(kd(T, t.jauh - 0.2, balik + 0.6, 0.3), `<path d="M${f1(x + 24)} 724 q8 14 0 22 q-8 -8 0 -22z" fill="${C.airT}"/><path d="M${f1(x + 40)} 742 q8 14 0 22 q-8 -8 0 -22z" fill="${C.airT}"/>`);
    return svg(M.langitKota(1920, 1080, T, { senja: 0.1 })) + KP.kamera(dunia(w) + tebe(tebe5(T), 2160, 900, 230, { helm: 1, cermin: 1 }), c);
  }

  // ================= ADEGAN 6: ajak tetangga → lorong satu atap → nenteng tiga → mentok jalan raya (49,8 – 71,2) =================
  const TOKO = [ // urutan dari kiri: sepatu, toko-mu (kaos), hp, warung makan
    { ikon: "sepatu", w: C.toko[5], x0: -900, x1: 420, a: () => t.sepatu - 0.35 },
    { ikon: "kaos", w: C.toko[0], x0: 780, x1: 780, a: () => -99 },
    { ikon: "hp", w: C.toko[3], x0: 3000, x1: 1140, a: () => t.ha - 0.45 },
    { ikon: "mangkuk", w: C.toko[2], x0: 3300, x1: 1500, a: () => t.warung - 0.4 },
  ];
  const tebe6 = animasi(t.ajak - 0.7, [
    { t: t.ajak - 0.7, pose: "melambai" }, { t: t.sepatu, pose: "menjelaskan" }, { t: t.jejerin, pose: "semangat" }, { t: t.sekarang, pose: "bangga" },
    { t: t.semua, pose: "sorak", loncat: true }, { t: t.tapi3, pose: "kaget" }, { t: t.mentok - 0.2, pose: "kaget", loncat: true }, { t: t.mentok + 0.6, pose: "bingung" },
  ]);
  function adegan6(T) {
    const pemb = lin(T, t.sekarang, t.kecipratan - 0.1), px = lerp(-100, 1700, pemb);
    const ikut = nk(T, t.sekarang - 0.2, 0.6) * (1 - nk(T, t.kecipratan - 0.3, 0.6));
    let c = KP.jalur(T, { cx: 780, cy: 640, z: 1.35 }, [
      [t.ajak - 0.4, t.sepatu, { cx: 650, cy: 640, z: 1.1 }], [t.ha - 0.3, t.warung + 0.6, { cx: 1000, cy: 640, z: 0.95 }], [t.jejerin, t.atapP + 0.4, { cx: 960, cy: 600, z: 0.9 }],
      [t.kecipratan - 0.4, t.kecipratan + 0.4, { cx: 960, cy: 620, z: 0.92 }], [t.tapi3 - 0.2, t.mentok - 0.3, { cx: 1280, cy: 620, z: 0.76 }],
    ]);
    const cp = { cx: lerp(c.cx, Math.max(500, Math.min(1500, px)), ikut), cy: lerp(c.cy, 700, ikut), z: lerp(c.z, 1.35, ikut) }; c = cp;
    const rapat = nk(T, t.jejerin - 0.2, 0.9), atapP = nk(T, t.atapP - 0.5, 0.8);
    let w = jalanan(-1200, 4200, 880);
    // jalan raya di ujung kanan + mobil lewat
    w += R(1980, 860, 2400, 1500, "#3A3F55") + R(1980, 860, 18, 1500, "#F2E3B6") + Array.from({ length: 8 }, (_, i) => R(2200, 700 + i * 160, 14, 90, C.marka, 'opacity=".6"')).join("");
    w += R(1700, 520, 2000, 360, "#2E3A78", 'opacity="0"');
    // atap panjang (satu atap) di atas semua toko
    if (atapP > 0.001) { const ax = lerp(-1200, 200, atapP); w += OP(atapP, `<path d="M${f1(ax)} 500 L${f1(ax + 1560)} 500 L${f1(ax + 1600)} 536 L${f1(ax - 40)} 536 Z" fill="${C.kacaG}"/><rect x="${f1(ax)}" y="490" width="1560" height="12" fill="${C.kacaT}" opacity=".8"/>`); }
    // toko-toko
    const terang = (i) => 0.8 * kd(T, t.semua + i * 0.18, t.tapi3 + 0.2, 0.25);
    TOKO.forEach((k, i) => {
      const a = k.a(), m = i === 1 ? 1 : halus(lin(T, a, a + 0.8)); if (m <= 0.001 && i !== 1) return;
      const xLepas = lerp(k.x0, k.x1, m), gap = (i - 1.5) * 50 * (1 - rapat), x = xLepas + gap;
      w += tokoDepan(x, 880, 360, 330, k.w, k.ikon, T, { terang: terang(i) });
      const ck = kd(T, t.semua + i * 0.18, t.semua + 1.6 + i * 0.1, 0.25);
      if (ck > 0) w += G(x, 500 - 40 * ck, 1, `<circle r="26" fill="${C.kuning}" opacity="${f3(ck)}"/><circle r="16" fill="#E5A91A" opacity="${f3(ck)}"/>`);
    });
    // koin "kecipratan": dari warung makan ke toko sepatu
    for (let i = 0; i < 5; i++) { const u = lin(T, t.kecipratan + i * 0.12, t.kecipratan + 0.9 + i * 0.12); if (u > 0 && u < 1) w += G(lerp(1500, 420, u), lerp(640, 700, u) - Math.sin(Math.PI * u) * 260, 1, `<circle r="18" fill="${C.kuning}"/><circle r="11" fill="#E5A91A"/>`); }
    // pembeli lewat lorong, kantong belanjanya bertambah
    if (T > t.sekarang - 0.3 && T < t.kecipratan + 0.4) {
      const n = (T > t.pulang ? 1 : 0) + (T > t.nenteng ? 1 : 0) + (T > t.tiga ? 1 : 0);
      w += OP(kd(T, t.sekarang - 0.3, t.kecipratan + 0.4, 0.3), M.pengunjung(px, 915, 1.4, T, { warna: 5, jalan: 1, arah: 1 }) + Array.from({ length: n }, (_, j) => G(px + 26 + j * 16, 820 - j * 6, 1, `<rect x="0" y="0" width="30" height="36" rx="4" fill="${[C.toko[5], C.toko[3], C.toko[2]][j]}"/><path d="M5 0 q10 -16 20 0" stroke="#333" stroke-width="3" fill="none"/>`)).join(""));
    }
    // mobil lewat di jalan raya
    for (let i = 0; i < 3; i++) { const u = ((T - 60 + i * 2.1) / 3.2) % 1; if (T > t.tapi3 - 1) w += M.mobil(2300 + 180 * (i % 2), lerp(1500, 560, u), 1.1, T, { warna: C.toko[(i * 2 + 1) % 7], putar: T * 8 }).replace(/scale\(([\d.]+)\)/, "scale($1) rotate(-90)"); }
    // modul toko baru didorong Tebe → mentok
    const dorong = halus(lin(T, t.tapi3 + 0.5, t.mentok)), mx = 1860 + 60 * dorong - 18 * kd(T, t.mentok, t.mentok + 0.5, 0.15);
    w += OP(nk(T, t.tapi3 + 0.2, 0.4), `<g opacity=".85">${tokoDepan(mx, 880, 260, 300, "#9AA3B6", null, T, { tembok: 1 })}</g>`);
    const tx = T < t.tapi3 ? lerp(1000, 300, nk(T, t.ajak - 0.6, 1.2)) * 1 : 1640 + 60 * dorong;
    const txx = T < t.sekarang ? lerp(1000, 600, nk(T, t.ajak - 0.6, 1.0)) : T < t.tapi3 ? lerp(600, 1000, nk(T, t.sekarang, 2)) : lerp(1000, 1660 + 60 * dorong, nk(T, t.tapi3, 0.6));
    const tk = tebe(tebe6(T), txx, 910, 270, { helm: 1, cermin: T < t.sepatu || T > t.tapi3 ? 0 : 0 });
    void tx;
    return svg(latarKota(T, c.cx, { senja: 0.15 })) + KP.kamera(dunia(w) + tk, c);
  }

  // ================= ADEGAN 7: tumpuk ke atas → MAL (71,2 – 80,9) =================
  const tebe7 = animasi(t.jadi3, [
    { t: t.jadi3, pose: "berpikir" }, { t: t.tumpuk, pose: "menjelaskan" }, { t: t.satu, pose: "menghitung" }, { t: t.ini, pose: "sorak", loncat: true, tanda: "!" }, { t: t.banyak, pose: "menjelaskan" }, { t: t.atap3, pose: "bangga" },
  ]);
  function adegan7(T) {
    const n = 1 + halus(lin(T, t.dua - 0.25, t.dua + 0.3)) + 3 * halus(lin(T, t.lima - 0.45, t.lima + 0.45));
    const c = KP.jalur(T, { cx: 960, cy: 850, z: 1.25 }, [[t.tumpuk - 0.3, t.satu, { cx: 960, cy: 700, z: 1.0 }], [t.dua - 0.2, t.lima + 0.5, { cx: 960, cy: 600, z: 0.86 }], [t.banyak - 0.2, t.atap3 + 0.6, { cx: 960, cy: 590, z: 0.9 }]]);
    const pen = 1 - 0.85 * kd(T, t.ini, t.banyak + 0.2, 0.5);
    let w = jalanan(-1200, 3400, 1000);
    // rencana tumpukan (garis putus) muncul saat "tumpuk"
    const ghost = kd(T, t.tumpuk - 0.2, t.lima + 0.6, 0.4);
    if (ghost > 0) for (let i = 1; i < 5; i++) w += OP(ghost * (n > i + 0.9 ? 0 : 1), `<rect x="${960 - 665}" y="${f1(1000 - (i + 1) * 142.5)}" width="1330" height="138" fill="#FFFFFF" fill-opacity=".06" stroke="#FFF4DC" stroke-width="4" stroke-dasharray="18 14"/>`);
    w += M.gedungMal(960, 1000, 0.95, T, { lantai: n, maks: 5, penampang: pen, ramai: 0.85, atap: nk(T, t.lima + 0.2, 0.5) });
    // sorot: banyak toko → satu gedung → satu atap
    const kb = kd(T, t.banyak, t.gedung, 0.25);
    if (kb > 0) for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) { const q = kd(T, t.banyak + (i * 5 + j) * 0.03, t.gedung, 0.2); w += R(960 + (-700 + 26 + j * 272 + 10) * 0.95, 1000 + (-i * 150 - 96) * 0.95, 240 * 0.95, 90 * 0.95, C.kuning, `opacity="${f3(q * 0.35)}"`); }
    const kg = kd(T, t.gedung - 0.05, t.gedung + 0.9, 0.25); if (kg > 0) w += `<rect x="${960 - 700 * 0.95 - 24}" y="${1000 - 750 * 0.95 - 50}" width="${1400 * 0.95 + 48}" height="${750 * 0.95 + 56}" fill="none" stroke="${C.kuning}" stroke-width="12" rx="14" opacity="${f3(kg)}"/>`;
    const ka = kd(T, t.atap3 - 0.4, t.atap3 + 0.9, 0.25); if (ka > 0) w += `<rect x="${960 - 700 * 0.95 - 40}" y="${1000 - 750 * 0.95 - 50}" width="${1400 * 0.95 + 80}" height="44" fill="${C.kuning}" opacity="${f3(ka * 0.75)}" rx="10"/>`;
    // denyut lantai saat dihitung
    for (const [tt, i] of [[t.satu, 0], [t.dua, 1], [t.lima, 4]]) { const q = kd(T, tt, tt + 0.7, 0.15); if (q > 0) w += R(960 - 665, 1000 - (i + 1) * 142.5, 1330, 138, "#FFF6C8", `opacity="${f3(q * 0.3)}"`); }
    return svg(M.langitKota(1920, 1080, T, { senja: 0.35 })) + KP.kamera(dunia(w) + tebe(tebe7(T), 250, 1015, 260, { helm: 1 }), c);
  }

  // ================= ADEGAN 8: Tunjungan Plaza tumbuh bertahap sampai 6 gedung (ilustrasi) (80,9 – 87,4) =================
  const GED = [[0, 360, 300], [-420, 300, 420], [420, 320, 380], [-800, 260, 300], [790, 280, 520], [0, 260, 600]]; // [x, lebar, tinggi]; urutan tumbuh
  function blokMal(x, base, w, h, k, i, T) {
    if (k <= 0.001) return "";
    const hh = h * halus(k), warna = ["#E4CDAE", "#F3E4CF", "#D9C2A2", "#EBD8BC", "#E0C8A8", "#F1DFC6"][i];
    let s = R(x - w / 2, base - hh, w, hh, warna) + R(x - w / 2, base - hh, w, 14, C.dindingG);
    for (let y = base - hh + 40; y < base - 30; y += 60) s += R(x - w / 2 + 18, y, w - 36, 26, C.kacaG, 'opacity=".75"') + R(x - w / 2 + 18, y, w - 36, 8, C.kacaT, 'opacity=".5"');
    return OP(cl(k * 3), s);
  }
  const tebe8 = animasi(t.tunjungan, [{ t: t.tunjungan, pose: "penasaran" }, { t: t.tumbuh, pose: "kaget" }, { t: t.enam, pose: "menghitung" }]);
  function adegan8(T) {
    const c = KP.jalur(T, { cx: 960, cy: 640, z: 1.35 }, [[t.tunjungan, t.langsung, { cx: 960, cy: 620, z: 1.2 }, (x) => x], [t.tumbuh - 0.3, t.gedung6, { cx: 960, cy: 600, z: 0.86 }]]);
    let w = R(-1200, 960, 4400, 1400, "#3B3F63");
    const urutan = [0, 1, 2, 3, 4, 5];
    const munc = [t.tunjungan - 0.3, t.tumbuh + 0.1, t.tumbuh + 0.55, t.tumbuh + 1.0, t.tumbuh + 1.45, t.enam - 0.1];
    // bayangan "langsung segede sekarang" (garis putus, lalu hilang)
    const hantu = kd(T, t.langsung - 0.2, t.tumbuh - 0.2, 0.3);
    if (hantu > 0) GED.forEach(([gx, gw, gh]) => (w += `<rect x="${960 + gx - gw / 2}" y="${960 - gh}" width="${gw}" height="${gh}" fill="none" stroke="#FFF4DC" stroke-width="5" stroke-dasharray="16 12" opacity="${f3(hantu * 0.8)}"/>`));
    urutan.forEach((i) => { const [gx, gw, gh] = GED[i]; w += blokMal(960 + gx, 960, gw, gh, lin(T, munc[i], munc[i] + 0.55), i, T); const pip = nk(T, munc[i] + 0.3, 0.2); if (pip > 0) w += `<circle cx="${960 + gx}" cy="1000" r="12" fill="${C.kuning}" opacity="${f3(pip)}"/>`; });
    const lbl = `<div style="position:absolute;left:100px;top:880px;font:600 24px Poppins;color:#FFF4DC;opacity:${f3(0.75 * kd(T, t.tunjungan, t.tapi4, 0.3))}">ilustrasi</div>`;
    return svg(M.langitKota(1920, 1080, T, { senja: 0.75 })) + KP.kamera(dunia(w) + tebe(tebe8(T), 1720, 990, 210, { helm: 1, cermin: 1 }), c) + lbl;
  }

  // ================= ADEGAN 9: makin tinggi, makin sepi lantai atas (87,4 – 90) → bab 2 menyambung =================
  function adegan9(T) {
    const c = KP.jalur(T, { cx: 960, cy: 640, z: 0.95 }, [[t.tapi4, babA(2) + 0.2, { cx: 960, cy: 470, z: 1.2 }]]);
    let w = jalanan(-1200, 3400, 1000) + M.gedungMal(960, 1000, 0.95, T, { lantai: 5, maks: 5, penampang: 1, ramai: 0.85 - 0.35 * nk(T, t.sepi - 0.4, 0.9), sepiAtas: nk(T, t.sepi - 0.4, 0.9) });
    return svg(M.langitKota(1920, 1080, T, { senja: 0.35 })) + KP.kamera(dunia(w), c);
  }

  const AD = [
    [0, adegan1, "tanpa"], [t.sambil - 0.05, adegan2, "geser"], [t.dan - 0.02, adegan3, "silang"], [t.oke - 0.02, adegan4, "dorong"],
    [t.masalah - 0.2, adegan5, "geser"], [t.ajak - 0.75, adegan6, "dorong"], [t.jadi3 - 0.1, adegan7, "dorong"], [t.tunjungan - 0.2, adegan8, "silang"], [t.tapi4 - 0.15, adegan9, "silang"],
  ];
  const FASE = [
    [0, "MASALAH", "Lapak kehujanan", "kehujanan"], [t.oke + 1.2, "SOLUSI", "Atap + tembok", "tembok"], [t.tapi1, "MASALAH", "Pembeli lewat aja", "lewat"],
    [t.ajak - 0.7, "SOLUSI", "Ajak tetangga", "tetangga"], [t.tapi3, "MASALAH", "Tanahmu habis", "habis"], [t.jadi3, "SOLUSI", "Tumpuk ke atas", "atas"],
  ];
  const EF = [
    [0, "hujan", 0.22, 15.2], [t.angin, "wus", 0.4], [t.byur, "fwoosh", 0.5], [t.sambil - 0.1, "whoosh", 0.3], [t.gelap - 0.9, "bzzt", 0.3], [t.walau + 0.1, "bzzt", 0.35],
    [t.oke, "hujan", 0.14, 7], [t.tembok - 0.2, "tok", 0.35], [t.tembok + 0.4, "tok", 0.35], [t.resmi + 0.5, "tek", 0.35], [t.gampang - 0.3, "pop", 0.4], [t.kamu2 + 0.6, "srek", 0.35],
    [t.masalah - 0.2, "whoosh", 0.25], [t.sepatu - 0.2, "pop", 0.3], [t.ha - 0.3, "pop", 0.3], [t.warung - 0.3, "pop", 0.3], [t.kecipratan, "cring", 0.35], [t.semua, "receh", 0.3],
    [t.mentok, "tuut", 0.3], [t.satu, "dug", 0.35], [t.dua, "dug", 0.35], [t.lima - 0.2, "dug", 0.35], [t.ini, "ding", 0.35], [t.tumbuh + 0.1, "pop", 0.25], [t.enam - 0.1, "pop", 0.3],
  ];
  BABF[1] = {
    judul: "Lapak kehujanan", sorot: "kehujanan",
    fase: FASE.map(([a, label, judul, sorot]) => relU({ label, judul, sorot }, a)),
    adegan: AD.map(([a, fn, tr]) => relU({ tr, d: tr === "geser" ? 0.5 : 0.6, f: (T) => fn(T) }, a)),
    efek: EF.map(([a, sfx, vol, durasi]) => relU(durasi ? { sfx, vol, durasi } : { sfx, vol }, a)),
    // efek kata komik (dipanggil dari adegan lewat overlay di bawah)
  };
  // efek kata komik ditempel di atas adegan terkait (BYUR!, TIIN!) — lewat pembungkus f
  const bungkus = (i, extra) => { const ad = BABF[1].adegan[i], f = ad.f; ad.f = (T, u) => f(T, u) + extra(T); };
  bungkus(0, (T) => KP.efekKata(T, t.byur, "BYUR!", 700, 360, { warna: "#9FE3FF", uk: 130 }));
  bungkus(5, (T) => KP.efekKata(T, t.mentok, "TIIN!", 1380, 360, { warna: "#FFC93C", uk: 110 }));
})();
