/* TOKOH RADIO KENTONGAN 101,3 FM — disetujui Bos 5 Des 2026.
 * Gaya: kartun 2D datar, garis tebal, proporsi semi-realistis (dewasa ±6,5 kepala), wajah sederhana.
 * Palet dunia: malam #0F2A33/#16384A, lampu natrium #E8913A, merah ON AIR #D7263D, bayangan #0A1418.
 * Pemakaian: TOKOH_RK.juna({ekspresi}) -> string SVG viewBox 0 0 400 1000 (kaki di y≈975).
 *   ekspresi: "tenang" | "kaget" | "senyum" | "takut"
 * Benda khas (JANGAN diubah): Juna headphone merah · Sekar papan klip + kacamata bulat ·
 *   Kai Amat kopiah putih, sarung kotak, termos + senter · Bintang perekam kaset kuning · Penelepon = telepon putar, tanpa wajah.
 */
(function (root) {
  const K = "#0A1418";                       // garis
  const G = `stroke="${K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"`;
  const g = (w = 5) => `stroke="${K}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;

  function wajah(cx, cy, s, e = "tenang", opt = {}) {
    // s = skala (1 dewasa). Mata, alis, hidung, mulut.
    const ex = 22 * s, ey = cy, mr = opt.kacamata;
    let mata, alis, mulut;
    const ox = cx - ex, kx = cx + ex;
    if (e === "kaget" || e === "takut") {
      mata = `<circle cx="${ox}" cy="${ey}" r="${8 * s}" fill="#fff" ${g(3.5)}/><circle cx="${kx}" cy="${ey}" r="${8 * s}" fill="#fff" ${g(3.5)}/>
              <circle cx="${ox}" cy="${ey}" r="${3.2 * s}" fill="${K}"/><circle cx="${kx}" cy="${ey}" r="${3.2 * s}" fill="${K}"/>`;
    } else {
      mata = `<ellipse cx="${ox}" cy="${ey}" rx="${5.5 * s}" ry="${7.5 * s}" fill="${K}"/><ellipse cx="${kx}" cy="${ey}" rx="${5.5 * s}" ry="${7.5 * s}" fill="${K}"/>
              <circle cx="${ox + 2 * s}" cy="${ey - 3 * s}" r="${1.8 * s}" fill="#fff"/><circle cx="${kx + 2 * s}" cy="${ey - 3 * s}" r="${1.8 * s}" fill="#fff"/>`;
    }
    const ay = ey - 20 * s, nk = e === "takut" ? 7 : e === "kaget" ? -4 : opt.alisTebal ? 2 : 0;
    alis = `<path d="M${ox - 12 * s} ${ay + nk * s} Q${ox} ${ay - 6 * s} ${ox + 12 * s} ${ay - nk * s * 0.3}" fill="none" ${g(opt.alisTebal ? 7 : 5)}/>
            <path d="M${kx - 12 * s} ${ay - nk * s * 0.3} Q${kx} ${ay - 6 * s} ${kx + 12 * s} ${ay + nk * s}" fill="none" ${g(opt.alisTebal ? 7 : 5)}/>`;
    const my = cy + 42 * s;
    if (e === "senyum") mulut = `<path d="M${cx - 16 * s} ${my - 3 * s} Q${cx} ${my + 12 * s} ${cx + 16 * s} ${my - 3 * s}" fill="none" ${g(5)}/>`;
    else if (e === "kaget") mulut = `<ellipse cx="${cx}" cy="${my + 2 * s}" rx="${8 * s}" ry="${11 * s}" fill="#5A1E22" ${g(4.5)}/>`;
    else if (e === "takut") mulut = `<path d="M${cx - 14 * s} ${my + 4 * s} Q${cx - 7 * s} ${my - 4 * s} ${cx} ${my + 4 * s} Q${cx + 7 * s} ${my - 4 * s} ${cx + 14 * s} ${my + 4 * s}" fill="none" ${g(4.5)}/>`;
    else mulut = `<path d="M${cx - 13 * s} ${my} Q${cx} ${my + 4 * s} ${cx + 13 * s} ${my - 2 * s}" fill="none" ${g(5)}/>`;
    const hidung = `<path d="M${cx + 2 * s} ${cy + 6 * s} Q${cx - 6 * s} ${cy + 22 * s} ${cx + 4 * s} ${cy + 24 * s}" fill="none" ${g(4)}/>`;
    let kaca = "";
    if (mr) kaca = `<circle cx="${ox}" cy="${ey}" r="${16 * s}" fill="rgba(255,255,255,.12)" ${g(5)}/><circle cx="${kx}" cy="${ey}" r="${16 * s}" fill="rgba(255,255,255,.12)" ${g(5)}/>
                    <path d="M${ox + 16 * s} ${ey} Q${cx} ${ey - 6 * s} ${kx - 16 * s} ${ey}" fill="none" ${g(5)}/>`;
    return mata + kaca + alis + hidung + mulut;
  }

  const svg = (isi, bg = "") => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 1000">${bg}${isi}</svg>`;
  const bayang = (w = 120) => `<ellipse cx="200" cy="978" rx="${w}" ry="16" fill="rgba(0,0,0,.28)"/>`;

  /* ---------- BANG JUNA: penyiar, 32 ---------- */
  function juna({ ekspresi = "tenang" } = {}) {
    const kulit = "#C68A5E", rambut = "#1B1512", kemeja = "#5B6E3A", kemejaG = "#46562C", kaos = "#EDE6D6", celana = "#22304A", merah = "#D7263D";
    return svg(`${bayang()}
    <!-- kaki -->
    <path d="M146 560 L140 940 L196 940 L201 600 L206 940 L262 940 L256 560 Z" fill="${celana}" ${G}/>
    <path d="M128 940 h70 v22 q0 12 -12 12 h-62 q-10 0 -8 -12 Z M206 940 h70 q4 22 -8 34 h-60 q-6 0 -4 -12 Z" fill="#2A2A2A" ${G}/>
    <!-- lengan belakang -->
    <path d="M120 262 Q92 300 96 420 L100 540 L134 540 L140 420 L150 300 Z" fill="${kemeja}" ${G}/>
    <path d="M280 262 Q308 300 304 420 L300 540 L266 540 L260 420 L250 300 Z" fill="${kemeja}" ${G}/>
    <ellipse cx="117" cy="560" rx="20" ry="24" fill="${kulit}" ${G}/><ellipse cx="283" cy="560" rx="20" ry="24" fill="${kulit}" ${G}/>
    <!-- badan: kaos + kemeja terbuka -->
    <path d="M128 252 Q200 236 272 252 L262 572 L138 572 Z" fill="${kaos}" ${G}/>
    <path d="M128 252 Q160 244 182 246 L176 572 L138 572 Z" fill="${kemeja}" ${G}/>
    <path d="M272 252 Q240 244 218 246 L224 572 L262 572 Z" fill="${kemeja}" ${G}/>
    <path d="M150 300 v270 M250 300 v270" stroke="${kemejaG}" stroke-width="4" opacity=".7"/>
    <path d="M150 330 h28 M150 380 h26 M250 330 h-28 M250 380 h-26" stroke="${kemejaG}" stroke-width="4" opacity=".7"/>
    <!-- leher -->
    <path d="M182 196 L182 250 Q200 262 218 250 L218 196 Z" fill="${kulit}" ${G}/>
    <!-- headphone di leher -->
    <path d="M150 252 Q200 300 250 252" fill="none" stroke="${K}" stroke-width="16" stroke-linecap="round"/>
    <path d="M150 252 Q200 300 250 252" fill="none" stroke="#3A3A3A" stroke-width="8" stroke-linecap="round"/>
    <rect x="128" y="236" width="34" height="46" rx="12" fill="${merah}" ${G}/><rect x="238" y="236" width="34" height="46" rx="12" fill="${merah}" ${G}/>
    <g transform="translate(0,22)"><!-- kepala -->
    <ellipse cx="138" cy="136" rx="12" ry="18" fill="${kulit}" ${G}/><ellipse cx="262" cy="136" rx="12" ry="18" fill="${kulit}" ${G}/>
    <path d="M140 120 Q140 52 200 52 Q260 52 260 120 L258 168 Q252 214 200 216 Q148 214 142 168 Z" fill="${kulit}" ${G}/>
    <path d="M168 196 Q200 214 232 196" fill="none" stroke="#7A5038" stroke-width="5" opacity=".45"/>
    <!-- rambut acak -->
    <path d="M134 128 Q124 60 172 42 Q190 22 214 36 Q252 28 266 76 Q276 104 264 130 Q258 100 236 92 Q228 108 206 98 Q196 112 174 100 Q156 112 148 98 Q140 112 134 128 Z" fill="${rambut}" ${G}/>
    <path d="M196 40 Q206 22 222 30" fill="none" ${g(6)}/>
    ${wajah(200, 138, 1, ekspresi, { alisTebal: true })}</g>
    `);
  }

  /* ---------- SEKAR: produser & operator, 26 ---------- */
  function sekar({ ekspresi = "tenang" } = {}) {
    const kulit = "#D9A27A", rambut = "#1E1410", kardi = "#3E6B73", kardiG = "#2E545B", baju = "#EDE6D6", celana = "#2B2B33", papan = "#B88A55";
    return svg(`${bayang(110)}
    <path d="M150 560 L148 940 L198 940 L201 610 L204 940 L254 940 L252 560 Z" fill="${celana}" ${G}/>
    <path d="M138 940 h62 v20 q0 14 -14 14 h-50 q-10 0 -8 -14 Z M204 940 h62 q4 22 -10 34 h-48 q-6 0 -4 -14 Z" fill="#E8E2D4" ${G}/>
    <!-- kardigan panjang -->
    <path d="M124 262 Q200 240 276 262 L284 640 L116 640 Z" fill="${kardi}" ${G}/>
    <path d="M178 254 L172 640 M222 254 L228 640" stroke="${kardiG}" stroke-width="5"/>
    <path d="M178 254 Q200 268 222 254 L228 640 L172 640 Z" fill="${baju}" ${G}/>
    <!-- lengan, tangan kanan memegang papan klip di dada -->
    <path d="M124 262 Q96 320 100 440 L104 560 L138 560 L142 440 L150 320 Z" fill="${kardi}" ${G}/>
    <ellipse cx="121" cy="578" rx="18" ry="22" fill="${kulit}" ${G}/>
    <path d="M276 262 Q306 320 300 400 Q298 380 286 380 L270 378 Q272 360 270 350 L262 320 Z" fill="${kardi}" ${G}/>
    <g transform="rotate(-8 230 400)">
      <rect x="186" y="330" width="96" height="128" rx="8" fill="${papan}" ${G}/>
      <rect x="198" y="346" width="72" height="100" fill="#F4F0E6" ${g(4)}/>
      <rect x="214" y="322" width="40" height="18" rx="4" fill="#9AA3A8" ${g(4)}/>
      <path d="M208 366 h52 M208 384 h44 M208 402 h52 M208 420 h30" stroke="#8A8A8A" stroke-width="4"/>
    </g>
    <ellipse cx="282" cy="392" rx="17" ry="20" fill="${kulit}" ${G}/>
    <path d="M182 196 L182 250 Q200 262 218 250 L218 196 Z" fill="${kulit}" ${G}/>
    <g transform="translate(0,22)"><!-- rambut belakang + sanggul -->
    <circle cx="200" cy="54" r="30" fill="${rambut}" ${G}/>
    <path d="M186 30 L222 62" stroke="#E8913A" stroke-width="7" stroke-linecap="round"/>
    <path d="M138 140 Q130 60 200 54 Q270 60 262 140 L262 190 L138 190 Z" fill="${rambut}" ${G}/>
    <ellipse cx="140" cy="140" rx="11" ry="17" fill="${kulit}" ${G}/><ellipse cx="260" cy="140" rx="11" ry="17" fill="${kulit}" ${G}/>
    <path d="M144 122 Q144 62 200 62 Q256 62 256 122 L254 170 Q248 214 200 216 Q152 214 146 170 Z" fill="${kulit}" ${G}/>
    <!-- poni belah samping -->
    <path d="M142 128 Q140 66 200 60 Q258 62 258 120 Q236 82 196 86 Q170 92 160 120 Q150 118 142 128 Z" fill="${rambut}" ${G}/>
    ${wajah(200, 140, 0.95, ekspresi, { kacamata: true })}</g>
    `);
  }

  /* ---------- KAI AMAT: penjaga malam & penjual wedang, ±70 ---------- */
  function kai({ ekspresi = "senyum" } = {}) {
    const kulit = "#A9714B", kopiah = "#F2EFE6", jaket = "#4F5A3A", jaketG = "#3C452B", sarung1 = "#7A2A2E", sarung2 = "#2F4B3A", rambut = "#E8E4DA";
    const kotak = `<pattern id="sarungKai" width="34" height="34" patternUnits="userSpaceOnUse">
      <rect width="34" height="34" fill="${sarung1}"/><rect width="17" height="34" fill="${sarung2}" opacity=".55"/>
      <rect width="34" height="17" fill="${sarung2}" opacity=".45"/><path d="M0 8h34M8 0v34" stroke="#C9A24A" stroke-width="2" opacity=".6"/></pattern>`;
    return svg(`<defs>${kotak}</defs>${bayang(120)}
    <g transform="rotate(3 200 975)">
    <!-- sarung -->
    <path d="M136 540 L124 950 L276 950 L264 540 Z" fill="url(#sarungKai)" ${G}/>
    <path d="M150 950 l-6 22 h50 l4 -22 M210 950 l2 22 h52 l-8 -22" fill="#3A2A20" ${G}/>
    <!-- jaket tua -->
    <path d="M122 280 Q200 258 278 280 L272 580 L128 580 Z" fill="${jaket}" ${G}/>
    <path d="M200 276 L200 580" stroke="${jaketG}" stroke-width="6"/>
    <rect x="144" y="420" width="40" height="36" fill="${jaketG}" ${g(4)}/><rect x="216" y="420" width="40" height="36" fill="${jaketG}" ${g(4)}/>
    <!-- lengan kiri: termos -->
    <path d="M122 280 Q90 340 96 460 L104 560 L138 556 L140 450 L150 330 Z" fill="${jaket}" ${G}/>
    <rect x="86" y="560" width="58" height="120" rx="10" fill="#B23A3A" ${G}/>
    <rect x="94" y="546" width="42" height="22" rx="5" fill="#E8E2D4" ${G}/>
    <path d="M86 600 h58 M86 640 h58" stroke="#F2D9B1" stroke-width="5" opacity=".7"/>
    <ellipse cx="118" cy="572" rx="20" ry="16" fill="${kulit}" ${G}/>
    <!-- lengan kanan: senter menyorot ke bawah -->
    <path d="M278 280 Q312 340 306 450 L300 540 L266 538 L262 440 L252 330 Z" fill="${jaket}" ${G}/>
    <path d="M296 600 L380 975 L240 975 Z" fill="#E8913A" opacity=".16"/>
    <rect x="268" y="540" width="44" height="78" rx="8" fill="#2A2A2A" ${G}/>
    <rect x="262" y="604" width="56" height="20" rx="5" fill="#FFD58A" ${G}/>
    <ellipse cx="284" cy="552" rx="20" ry="16" fill="${kulit}" ${G}/>
    <path d="M182 206 L182 270 Q200 282 218 270 L218 206 Z" fill="${kulit}" ${G}/>
    <g transform="translate(0,24)"><!-- kepala -->
    <ellipse cx="140" cy="150" rx="12" ry="18" fill="${kulit}" ${G}/><ellipse cx="260" cy="150" rx="12" ry="18" fill="${kulit}" ${G}/>
    <path d="M142 130 Q142 70 200 70 Q258 70 258 130 L256 178 Q250 226 200 228 Q150 226 144 178 Z" fill="${kulit}" ${G}/>
    <path d="M146 150 Q142 120 150 104 M254 150 Q258 120 250 104" fill="none" stroke="${rambut}" stroke-width="10" stroke-linecap="round"/>
    <!-- kerut -->
    <path d="M170 104 q30 -6 60 0 M176 116 q24 -4 48 0" fill="none" stroke="#6E4630" stroke-width="3.5" opacity=".7"/>
    <path d="M156 152 q-6 8 -2 16 M244 152 q6 8 2 16" fill="none" stroke="#6E4630" stroke-width="3.5" opacity=".7"/>
    <!-- kopiah putih -->
    <path d="M146 96 Q146 50 200 48 Q254 50 254 96 Z" fill="${kopiah}" ${G}/>
    <path d="M150 84 Q200 74 250 84" fill="none" stroke="#C8C2B2" stroke-width="4"/>
    <!-- kumis putih -->
    ${wajah(200, 148, 0.95, ekspresi)}
    <path d="M172 178 Q186 166 200 172 Q214 166 228 178 Q214 186 200 180 Q186 186 172 178 Z" fill="${rambut}" ${g(3.5)}/></g>
    </g>`);
  }

  /* ---------- BINTANG: cucu Kai Amat, 10 ---------- */
  function bintang({ ekspresi = "senyum" } = {}) {
    const kulit = "#C68A5E", rambut = "#1B1512", kaos1 = "#F2C14E", kaos2 = "#2F5D8A", celana = "#5A4A3A", kaset = "#F2C14E";
    return svg(`${bayang(90)}
    <path d="M164 840 L166 944 L192 944 L192 850 Z M208 850 L208 944 L234 944 L236 840 Z" fill="${kulit}" ${G}/>
    <path d="M150 770 L146 860 L198 864 L200 812 L202 864 L254 860 L250 770 Z" fill="${celana}" ${G}/>
    <path d="M150 940 h52 v16 q0 14 -12 14 h-40 q-8 0 -6 -12 Z M200 940 h52 q4 20 -8 30 h-40 q-6 0 -4 -12 Z" fill="#E8E2D4" ${G}/>
    <!-- kaos belang kebesaran -->
    <defs><pattern id="belang" width="40" height="36" patternUnits="userSpaceOnUse"><rect width="40" height="36" fill="${kaos1}"/><rect y="20" width="40" height="16" fill="${kaos2}"/></pattern></defs>
    <path d="M140 580 Q200 562 260 580 L270 790 L130 790 Z" fill="url(#belang)" ${G}/>
    <path d="M140 580 Q114 620 112 690 L144 694 L152 630 Z M260 580 Q286 620 288 690 L256 694 L248 630 Z" fill="url(#belang)" ${G}/>
    <path d="M118 694 v54 M282 694 v20" stroke="${kulit}" stroke-width="26" stroke-linecap="round"/>
    <ellipse cx="118" cy="752" rx="16" ry="18" fill="${kulit}" ${G}/>
    <!-- perekam kaset kuning dipegang -->
    <path d="M150 586 Q210 640 268 700" fill="none" stroke="#2A2A2A" stroke-width="6"/>
    <rect x="236" y="684" width="96" height="62" rx="8" fill="${kaset}" ${G}/>
    <rect x="248" y="696" width="50" height="26" rx="4" fill="#2A2A2A" ${g(3.5)}/>
    <circle cx="262" cy="709" r="7" fill="#EDE6D6"/><circle cx="286" cy="709" r="7" fill="#EDE6D6"/>
    <circle cx="316" cy="700" r="6" fill="#D7263D" ${g(3)}/>
    <rect x="246" y="730" width="12" height="10" fill="#2A2A2A"/><rect x="262" y="730" width="12" height="10" fill="#2A2A2A"/><rect x="278" y="730" width="12" height="10" fill="#2A2A2A"/>
    <ellipse cx="284" cy="716" rx="16" ry="14" fill="${kulit}" ${G}/>
    <path d="M186 540 L186 584 Q200 592 214 584 L214 540 Z" fill="${kulit}" ${G}/>
    <!-- kepala besar (anak) -->
    <ellipse cx="128" cy="452" rx="13" ry="19" fill="${kulit}" ${G}/><ellipse cx="272" cy="452" rx="13" ry="19" fill="${kulit}" ${G}/>
    <ellipse cx="200" cy="456" rx="72" ry="88" fill="${kulit}" ${G}/>
    <path d="M128 440 Q124 372 200 366 Q276 372 272 440 Q266 404 236 398 Q200 392 166 398 Q136 404 128 440 Z" fill="${rambut}" ${G}/>
    <path d="M150 380 l6 -10 M176 370 l4 -12 M204 366 l2 -12 M230 370 l-2 -12" fill="none" ${g(5)}/>
    <circle cx="160" cy="486" r="10" fill="#D9705F" opacity=".35"/><circle cx="240" cy="486" r="10" fill="#D9705F" opacity=".35"/>
    ${wajah(200, 456, 1.1, ekspresi)}
    `);
  }

  /* ---------- PENELEPON 01.13: tidak pernah terlihat, hanya telepon & siluet statis ---------- */
  function penelepon() {
    let statis = "";
    for (let i = 0; i < 26; i++) {
      const y = 120 + i * 30 + ((i * 37) % 13);
      statis += `<rect x="${60 + ((i * 53) % 90)}" y="${y}" width="${120 + ((i * 71) % 160)}" height="${3 + (i % 3)}" fill="#DDE6E8" opacity="${0.08 + (i % 4) * 0.05}"/>`;
    }
    return svg(`<defs>
      <radialGradient id="cahayaTelp" cx="50%" cy="60%" r="55%"><stop offset="0" stop-color="#D7263D" stop-opacity=".45"/><stop offset="1" stop-color="#D7263D" stop-opacity="0"/></radialGradient>
      <linearGradient id="silu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1418" stop-opacity=".95"/><stop offset="1" stop-color="#0A1418" stop-opacity="0"/></linearGradient></defs>
    <rect x="20" y="80" width="360" height="900" fill="url(#cahayaTelp)"/>
    <!-- siluet samar tanpa wajah -->
    <path d="M200 120 Q262 120 262 196 Q262 250 236 270 Q300 290 318 380 L330 620 L70 620 L82 380 Q100 290 164 270 Q138 250 138 196 Q138 120 200 120 Z" fill="url(#silu)" opacity=".9"/>
    ${statis}
    <!-- telepon putar merah -->
    <path d="M96 800 Q110 700 200 696 Q290 700 304 800 L314 900 Q200 930 86 900 Z" fill="#B21E30" ${G}/>
    <circle cx="200" cy="812" r="62" fill="#EDE6D6" ${G}/>
    <circle cx="200" cy="812" r="22" fill="#B21E30" ${g(5)}/>
    ${[0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(i => { const a = (-60 + i * 30) * Math.PI / 180; return `<circle cx="${200 + Math.cos(a) * 44}" cy="${812 + Math.sin(a) * 44}" r="9" fill="#0A1418"/>`; }).join("")}
    <!-- gagang terangkat, kabel menjuntai -->
    <path d="M84 676 Q70 640 104 628 L296 628 Q330 640 316 676 L290 690 Q276 664 250 664 L150 664 Q124 664 110 690 Z" fill="#B21E30" ${G}/>
    <path d="M312 690 q30 40 0 60 q-30 20 0 60 q30 20 0 60 q-24 20 -8 60" fill="none" stroke="${K}" stroke-width="7"/>
    <text x="200" y="560" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-weight="700" font-size="64" fill="#D7263D" opacity=".85">01.13</text>
    `);
  }

  const TOKOH_RK = { juna, sekar, kai, bintang, penelepon };
  root.TOKOH_RK = TOKOH_RK;
  if (typeof module !== "undefined" && module.exports) module.exports = TOKOH_RK;
})(typeof window !== "undefined" ? window : globalThis);
