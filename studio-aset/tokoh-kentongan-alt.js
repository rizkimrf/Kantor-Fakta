/* SET TOKOH ALTERNATIF Radio Kentongan (untuk dipilih Bos, 5 Des 2026).
 * Peran sama dengan set A (tokoh-kentongan.js): penyiar, produser, penjaga malam, anak, Penelepon 01.13.
 * Pemakaian: TOKOH_ALT.B.penyiar() -> string SVG viewBox 0 0 400 1000.
 */
(function (root) {
  const K = "#0A1418";
  const G = `stroke="${K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"`;
  const g = (w = 5) => `stroke="${K}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
  const svg = (isi, defs = "") => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 1000"><defs>${defs}</defs>${isi}</svg>`;
  const bayang = (w = 110) => `<ellipse cx="200" cy="978" rx="${w}" ry="16" fill="rgba(0,0,0,.28)"/>`;

  function mata(cx, cy, s, e, kaca) {
    // e boleh berakhiran "@1"/"@2" (mulut terbuka untuk gerak bicara) dan/atau "!" (mata berkedip)
    let buka = 0, kedip = false;
    e = e || "tenang";
    if (e.endsWith("!")) { kedip = true; e = e.slice(0, -1); }
    if (e.includes("@")) { buka = +e.split("@")[1]; e = e.split("@")[0]; }
    if (e === "tidur") kedip = true;   // mata terpejam terus (tidur pulas)
    const ox = cx - 22 * s, kx = cx + 22 * s;
    let m = kedip
      ? `<path d="M${ox - 7 * s} ${cy} h${14 * s} M${kx - 7 * s} ${cy} h${14 * s}" ${g(5)}/>`
      : e === "takut"
      ? `<ellipse cx="${ox}" cy="${cy}" rx="${9 * s}" ry="${10 * s}" fill="#fff" ${g(3.5)}/><ellipse cx="${kx}" cy="${cy}" rx="${9 * s}" ry="${10 * s}" fill="#fff" ${g(3.5)}/><circle cx="${ox - 3.5 * s}" cy="${cy - 1 * s}" r="${2.6 * s}" fill="${K}"/><circle cx="${kx - 3.5 * s}" cy="${cy - 1 * s}" r="${2.6 * s}" fill="${K}"/>`
      : e === "kaget"
      ? `<circle cx="${ox}" cy="${cy}" r="${8 * s}" fill="#fff" ${g(3.5)}/><circle cx="${kx}" cy="${cy}" r="${8 * s}" fill="#fff" ${g(3.5)}/><circle cx="${ox}" cy="${cy}" r="${3 * s}" fill="${K}"/><circle cx="${kx}" cy="${cy}" r="${3 * s}" fill="${K}"/>`
      : `<ellipse cx="${ox}" cy="${cy}" rx="${5.5 * s}" ry="${7.5 * s}" fill="${K}"/><ellipse cx="${kx}" cy="${cy}" rx="${5.5 * s}" ry="${7.5 * s}" fill="${K}"/><circle cx="${ox + 2 * s}" cy="${cy - 3 * s}" r="${1.8 * s}" fill="#fff"/><circle cx="${kx + 2 * s}" cy="${cy - 3 * s}" r="${1.8 * s}" fill="#fff"/>`;
    const ay = cy - 20 * s;
    if (e === "takut") m += `<path d="M${ox - 13 * s} ${ay + 2 * s} Q${ox - 2 * s} ${ay + 1 * s} ${ox + 11 * s} ${ay - 9 * s}" fill="none" ${g(5)}/><path d="M${kx + 13 * s} ${ay + 2 * s} Q${kx + 2 * s} ${ay + 1 * s} ${kx - 11 * s} ${ay - 9 * s}" fill="none" ${g(5)}/>`;
    else m += `<path d="M${ox - 12 * s} ${ay} Q${ox} ${ay - 6 * s} ${ox + 12 * s} ${ay}" fill="none" ${g(5)}/><path d="M${kx - 12 * s} ${ay} Q${kx} ${ay - 6 * s} ${kx + 12 * s} ${ay}" fill="none" ${g(5)}/>`;
    if (kaca === "kotak") m += `<rect x="${ox - 17 * s}" y="${cy - 12 * s}" width="${34 * s}" height="${24 * s}" rx="${4 * s}" fill="rgba(255,255,255,.12)" ${g(5)}/><rect x="${kx - 17 * s}" y="${cy - 12 * s}" width="${34 * s}" height="${24 * s}" rx="${4 * s}" fill="rgba(255,255,255,.12)" ${g(5)}/><path d="M${ox + 17 * s} ${cy} h${10 * s}" ${g(5)}/>`;
    m += `<path d="M${cx + 2 * s} ${cy + 6 * s} Q${cx - 6 * s} ${cy + 22 * s} ${cx + 4 * s} ${cy + 24 * s}" fill="none" ${g(4)}/>`;
    const my = cy + 42 * s;
    m += buka ? `<ellipse cx="${cx}" cy="${my + 3 * s}" rx="${(buka > 1 ? 11 : 10) * s}" ry="${(buka > 1 ? 11 : 6) * s}" fill="#5A1E24" ${g(5)}/><path d="M${cx - 6 * s} ${my + (buka > 1 ? 10 : 6) * s} q${6 * s} ${-3 * s} ${12 * s} 0" fill="none" stroke="#C8505A" stroke-width="${3 * s}"/>`
      : e === "kaget" ? `<ellipse cx="${cx}" cy="${my + 4 * s}" rx="${9 * s}" ry="${12 * s}" fill="#5A1E24" ${g(5)}/>`
      : e === "takut" ? `<path d="M${cx - 13 * s} ${my + 2 * s} q${4.3 * s} ${-5 * s} ${8.6 * s} 0 q${4.3 * s} ${5 * s} ${8.6 * s} 0 q${4.3 * s} ${-5 * s} ${8.6 * s} 0" fill="none" ${g(5)}/>`
      : e === "senyum" ? `<path d="M${cx - 16 * s} ${my - 3 * s} Q${cx} ${my + 12 * s} ${cx + 16 * s} ${my - 3 * s}" fill="none" ${g(5)}/>`
      : `<path d="M${cx - 13 * s} ${my} Q${cx} ${my + 4 * s} ${cx + 13 * s} ${my - 2 * s}" fill="none" ${g(5)}/>`;
    return m;
  }

  // ---------- kepala dewasa (pusat wajah 200,160 setelah geser) ----------
  function kepala(o) {
    const k = o.kulit, r = o.rambut || "#1B1512";
    let belakang = "", depan = "", topi = "";
    const T = o.tua;
    if (o.gaya === "hijab") {
      belakang = `<path d="M128 150 Q124 52 200 50 Q276 52 272 150 L286 300 Q200 330 114 300 Z" fill="${o.hijab}" ${G}/>`;
      depan = `<path d="M146 112 Q150 70 200 68 Q250 70 254 112 Q232 92 200 92 Q168 92 146 112 Z" fill="${o.hijab}" ${g(5)}/>`;
    } else if (o.gaya === "sanggul") {
      belakang = `<circle cx="200" cy="58" r="30" fill="${r}" ${G}/><path d="M138 140 Q130 64 200 58 Q270 64 262 140 L262 186 L138 186 Z" fill="${r}" ${G}/>`;
      depan = `<path d="M144 126 Q142 70 200 64 Q258 70 256 126 Q240 88 200 88 Q160 88 144 126 Z" fill="${r}" ${g(6)}/>`;
    } else if (o.gaya === "bob") {
      belakang = `<path d="M132 140 Q124 56 200 54 Q276 56 268 140 L270 214 Q240 224 226 210 L174 210 Q160 224 130 214 Z" fill="${r}" ${G}/>`;
      depan = `<path d="M142 132 Q140 66 200 64 Q262 66 258 130 Q250 96 214 92 Q196 110 170 104 Q150 112 142 132 Z" fill="${r}" ${g(6)}/>`;
    } else if (o.gaya === "uban") {
      depan = `<path d="M142 140 Q140 96 152 82 M258 140 Q260 96 248 82" fill="none" stroke="#CFCAC0" stroke-width="14" stroke-linecap="round"/>
               <path d="M150 92 Q160 60 200 58 Q240 60 250 92 Q228 78 200 80 Q172 78 150 92 Z" fill="${r}" ${g(5)}/>`;
    } else if (o.gaya === "pendekRapi") {
      depan = `<path d="M136 128 Q130 60 200 52 Q270 60 264 128 Q258 100 240 92 L160 92 Q142 100 136 128 Z" fill="${r}" ${G}/><path d="M170 92 Q200 70 236 90" fill="none" stroke="#3A2E28" stroke-width="4"/>`;
    }
    if (o.topi === "blangkon") topi = `<path d="M138 112 Q138 52 200 50 Q262 52 262 112 Q200 98 138 112 Z" fill="#5A3A22" ${G}/><path d="M150 72 Q200 58 250 72 M146 92 Q200 80 254 92" fill="none" stroke="#C9A24A" stroke-width="5"/><path d="M252 112 q26 6 22 34 q-22 4 -30 -20 Z" fill="#5A3A22" ${G}/>`;
    const garisWajah = T ? `<path d="M170 104 q30 -6 60 0" fill="none" stroke="#6E4630" stroke-width="3.5" opacity=".7"/><path d="M156 156 q-6 8 -2 16 M244 156 q6 8 2 16" fill="none" stroke="#6E4630" stroke-width="3.5" opacity=".7"/>` : "";
    const kumis = o.kumis ? `<path d="M172 182 Q186 170 200 176 Q214 170 228 182 Q214 190 200 184 Q186 190 172 182 Z" fill="${o.kumis}" ${g(3.5)}/>` : "";
    const telinga = o.gaya === "hijab" ? "" : `<ellipse cx="140" cy="140" rx="12" ry="18" fill="${k}" ${G}/><ellipse cx="260" cy="140" rx="12" ry="18" fill="${k}" ${G}/>`;
    return `<g transform="translate(0,22)">${belakang}${telinga}
      <path d="M142 122 Q142 62 200 62 Q258 62 258 122 L256 170 Q250 216 200 218 Q150 216 144 170 Z" fill="${k}" ${G}/>
      ${garisWajah}${depan}${topi}${mata(200, 142, 0.95, o.ekspresi || "tenang", o.kaca)}${kumis}</g>`;
  }

  // ---------- badan dewasa ----------
  function dewasa(o) {
    const k = o.kulit;
    let kaki = "", badan = "", lengan = "", benda = "", defs = "";
    // bawahan
    if (o.bawah === "celana") kaki = `<path d="M146 560 L140 940 L196 940 L201 600 L206 940 L262 940 L256 560 Z" fill="${o.warnaBawah}" ${G}/>`;
    else kaki = `<path d="M136 540 L124 950 L276 950 L264 540 Z" fill="${o.motifBawah ? `url(#${o.motifBawah.match(/id="([^"]+)"/)[1]})` : o.warnaBawah}" ${G}/>`;
    if (o.motifBawah) defs += o.motifBawah;
    kaki += `<path d="M130 944 h68 v16 q0 14 -12 14 h-56 q-10 0 -8 -14 Z M204 944 h68 q4 20 -8 30 h-56 q-6 0 -4 -14 Z" fill="${o.sepatu || "#2A2A2A"}" ${G}/>`;
    // atasan
    const a = o.atas, c1 = o.warnaAtas, c2 = o.warnaAtas2 || "#EDE6D6";
    lengan = `<path d="M122 262 Q94 300 98 420 L102 540 L136 540 L142 420 L150 300 Z" fill="${c1}" ${G}/>`;
    let lenganKanan = `<path d="M278 262 Q306 300 302 420 L298 540 L264 540 L258 420 L250 300 Z" fill="${c1}" ${G}/>`;
    let tangan = `<ellipse cx="119" cy="560" rx="19" ry="23" fill="${k}" ${G}/><ellipse cx="281" cy="560" rx="19" ry="23" fill="${k}" ${G}/>`;
    if (a === "terbuka") badan = `<path d="M128 252 Q200 236 272 252 L262 580 L138 580 Z" fill="${c2}" ${G}/><path d="M128 252 Q160 244 182 246 L176 580 L138 580 Z M272 252 Q240 244 218 246 L224 580 L262 580 Z" fill="${c1}" ${G}/>`;
    else if (a === "hoodie") badan = `<path d="M126 252 Q200 236 274 252 L266 590 L134 590 Z" fill="${c1}" ${G}/><path d="M160 248 Q200 300 240 248" fill="${c2}" ${G}/><path d="M150 470 h100 v60 h-100 Z" fill="none" ${g(5)}/><path d="M186 270 v60 M214 270 v60" ${g(4)}/>`;
    else if (a === "kebaya") badan = `<path d="M128 252 Q200 240 272 252 L270 600 L130 600 Z" fill="${c1}" ${G}/><path d="M168 250 L200 380 L232 250" fill="${c2}" ${G}/><circle cx="200" cy="410" r="6" fill="#C9A24A" ${g(3)}/><circle cx="200" cy="450" r="6" fill="#C9A24A" ${g(3)}/><path d="M132 560 Q200 580 268 560" fill="none" stroke="#C9A24A" stroke-width="4"/>`;
    else if (a === "rompi") { badan = `<path d="M128 252 Q200 238 272 252 L262 580 L138 580 Z" fill="#F2EFE6" ${G}/><path d="M138 262 L184 262 L196 580 L138 580 Z M262 262 L216 262 L204 580 L262 580 Z" fill="${c1}" ${G}/><path d="M184 250 L200 290 L216 250" fill="#F2EFE6" ${g(4)}/>`; lengan = `<path d="M122 262 Q94 300 98 400 L136 400 L150 300 Z" fill="#F2EFE6" ${G}/><path d="M100 380 h36 l-2 22 h-34 Z" fill="#E2DED2" ${g(4)}/><path d="M104 400 L102 540 L134 540 L136 400 Z" fill="${k}" ${G}/>`; lenganKanan = `<path d="M278 262 Q306 300 302 400 L264 400 L250 300 Z" fill="#F2EFE6" ${G}/><path d="M264 380 h36 l2 22 h-34 Z" fill="#E2DED2" ${g(4)}/><path d="M266 400 L266 540 L298 540 L296 400 Z" fill="${k}" ${G}/>`; }
    else if (a === "lurik") { defs += `<pattern id="lurik" width="18" height="40" patternUnits="userSpaceOnUse"><rect width="18" height="40" fill="${c1}"/><rect width="5" height="40" fill="${c2}"/><rect x="10" width="2" height="40" fill="${c2}" opacity=".6"/></pattern>`; badan = `<path d="M124 270 Q200 252 276 270 L270 580 L130 580 Z" fill="url(#lurik)" ${G}/><path d="M200 266 v314" ${g(5)}/>`; lengan = lengan.replace(`fill="${c1}"`, `fill="url(#lurik)"`); lenganKanan = lenganKanan.replace(`fill="${c1}"`, `fill="url(#lurik)"`); }
    else if (a === "jeans") badan = `<path d="M128 252 Q200 236 272 252 L262 580 L138 580 Z" fill="${c2}" ${G}/><path d="M128 252 Q160 244 182 246 L178 580 L138 580 Z M272 252 Q240 244 218 246 L222 580 L262 580 Z" fill="${c1}" ${G}/><rect x="146" y="330" width="28" height="30" fill="none" ${g(4)}/><rect x="226" y="330" width="28" height="30" fill="none" ${g(4)}/>`;
    // benda
    if (o.benda === "headphone") benda = `<path d="M150 252 Q200 300 250 252" fill="none" stroke="${K}" stroke-width="16" stroke-linecap="round"/><path d="M150 252 Q200 300 250 252" fill="none" stroke="#3A3A3A" stroke-width="8"/><rect x="128" y="236" width="34" height="46" rx="12" fill="#D7263D" ${G}/><rect x="238" y="236" width="34" height="46" rx="12" fill="#D7263D" ${G}/>`;
    if (o.benda === "headphoneKepala") benda = `<path d="M134 150 Q134 42 200 42 Q266 42 266 150" fill="none" stroke="${K}" stroke-width="16"/><path d="M134 150 Q134 42 200 42 Q266 42 266 150" fill="none" stroke="#3A3A3A" stroke-width="8"/><rect x="114" y="132" width="34" height="56" rx="12" fill="#D7263D" ${G}/><rect x="252" y="132" width="34" height="56" rx="12" fill="#D7263D" ${G}/>`;
    if (o.benda === "laptop") { lenganKanan = `<path d="M278 262 Q306 320 296 420 L240 444 L236 412 L262 396 L260 320 Z" fill="${c1}" ${G}/>`; tangan = `<ellipse cx="119" cy="560" rx="19" ry="23" fill="${k}" ${G}/>`; benda = `<path d="M150 430 L300 430 L320 470 L170 470 Z" fill="#9AA3A8" ${G}/><path d="M160 430 L176 330 L306 330 L300 430 Z" fill="#5A6066" ${G}/><circle cx="238" cy="378" r="10" fill="#EDE6D6"/><ellipse cx="236" cy="446" rx="18" ry="15" fill="${k}" ${G}/>`; }
    if (o.benda === "lentera") benda = `<path d="M296 600 L380 975 L220 975 Z" fill="#E8913A" opacity=".15"/><path d="M284 560 v20" ${g(5)}/><path d="M262 580 h44 l-6 18 h-32 Z" fill="#3A3A3A" ${G}/><path d="M266 598 h36 l4 60 h-44 Z" fill="#FFD58A" ${G}/><path d="M262 658 h44 l4 16 h-52 Z" fill="#3A3A3A" ${G}/><circle cx="284" cy="628" r="12" fill="#E8913A"/>`;
    if (o.benda === "catatan") { lenganKanan = `<path d="M278 262 Q306 320 300 400 Q292 420 250 412 L246 384 Q270 384 270 366 L262 320 Z" fill="${c1}" ${G}/>`; tangan = `<ellipse cx="119" cy="560" rx="19" ry="23" fill="${k}" ${G}/>`; benda = `<g transform="rotate(-10 230 380)"><rect x="196" y="330" width="76" height="100" rx="6" fill="#B23A3A" ${G}/><path d="M206 330 v100" ${g(4)}/></g><rect x="88" y="520" width="34" height="56" rx="6" fill="#3A3A3A" ${G}/><circle cx="105" cy="538" r="6" fill="#D7263D"/><ellipse cx="246" cy="400" rx="18" ry="16" fill="${k}" ${G}/>`; }
    if (o.benda === "kentongan") benda = `<rect x="262" y="520" width="44" height="150" rx="20" fill="#C9A24A" ${G}/><rect x="278" y="550" width="12" height="90" rx="6" fill="${K}"/><path d="M118 540 L80 470" stroke="#8A6A2E" stroke-width="10" stroke-linecap="round"/>`;
    const leher = `<path d="M182 200 L182 252 Q200 264 218 252 L218 200 Z" fill="${k}" ${G}/>`;
    return svg(`${bayang()}<g transform="rotate(${o.miring || 0} 200 975)">${kaki}${lengan}${lenganKanan}${tangan}${badan}${leher}${kepala(o)}${benda}</g>`, defs);
  }

  // ---------- anak ----------
  function anak(o) {
    const k = o.kulit, r = o.rambut || "#1B1512";
    let rambut = "";
    if (o.gaya === "kuncir") rambut = `<path d="M128 440 Q124 370 200 364 Q276 370 272 440 Q262 398 200 394 Q138 398 128 440 Z" fill="${r}" ${G}/><path d="M120 420 q-46 20 -30 80 q20 -10 40 -50 Z M280 420 q46 20 30 80 q-20 -10 -40 -50 Z" fill="${r}" ${G}/><circle cx="128" cy="426" r="9" fill="#D7263D" ${g(4)}/><circle cx="272" cy="426" r="9" fill="#D7263D" ${g(4)}/>`;
    if (o.gaya === "topi") rambut = `<path d="M128 436 Q126 368 200 364 Q274 368 272 436 Q240 420 200 420 Q160 420 128 436 Z" fill="${o.warnaTopi}" ${G}/><path d="M250 400 q60 -10 66 20 q-34 10 -66 4 Z" fill="${o.warnaTopi}" ${G}/><circle cx="200" cy="366" r="7" fill="${o.warnaTopi}" ${g(4)}/>`;
    const baju = o.atas === "jaket"
      ? `<path d="M134 580 Q200 560 266 580 L276 800 L124 800 Z" fill="${o.warnaAtas}" ${G}/><path d="M200 574 v226" ${g(5)}/><path d="M134 580 Q106 640 108 720 L142 722 L150 640 Z M266 580 Q294 640 292 720 L258 722 L250 640 Z" fill="${o.warnaAtas}" ${G}/>`
      : `<path d="M140 580 Q200 562 260 580 L270 790 L130 790 Z" fill="${o.warnaAtas}" ${G}/><path d="M140 580 Q114 620 112 690 L144 694 L152 630 Z M260 580 Q286 620 288 690 L256 694 L248 630 Z" fill="${o.warnaAtas}" ${G}/><path d="M176 600 q24 14 48 0" fill="none" stroke="#EDE6D6" stroke-width="5"/>`;
    const bawah = o.rok
      ? `<path d="M164 840 L166 944 L192 944 L192 850 Z M208 850 L208 944 L234 944 L236 840 Z" fill="${k}" ${G}/><path d="M140 780 L124 870 L276 870 L260 780 Z" fill="${o.warnaBawah}" ${G}/>`
      : `<path d="M164 840 L166 944 L192 944 L192 850 Z M208 850 L208 944 L234 944 L236 840 Z" fill="${k}" ${G}/><path d="M146 790 L142 866 L198 868 L200 822 L202 868 L258 866 L254 790 Z" fill="${o.warnaBawah}" ${G}/>`;
    let benda = "";
    if (o.benda === "kaset") benda = `<path d="M150 586 Q210 640 268 700" fill="none" stroke="#2A2A2A" stroke-width="6"/><rect x="236" y="684" width="96" height="62" rx="8" fill="#F2C14E" ${G}/><rect x="248" y="696" width="50" height="26" rx="4" fill="#2A2A2A" ${g(3.5)}/><circle cx="262" cy="709" r="7" fill="#EDE6D6"/><circle cx="286" cy="709" r="7" fill="#EDE6D6"/><circle cx="316" cy="700" r="6" fill="#D7263D" ${g(3)}/><ellipse cx="284" cy="716" rx="16" ry="14" fill="${k}" ${G}/>`;
    if (o.benda === "radio") benda = `<rect x="240" y="660" width="80" height="104" rx="10" fill="#F2C14E" ${G}/><circle cx="280" cy="726" r="24" fill="#2A2A2A" ${g(4)}/><path d="M304 660 l20 -70" ${g(5)}/><rect x="254" y="672" width="52" height="16" rx="3" fill="#2A2A2A"/><path d="M318 676 Q340 690 338 720" fill="none" stroke="#D7263D" stroke-width="4"/><rect x="329" y="718" width="18" height="42" rx="8" fill="#C9A24A" ${g(4)}/><rect x="335" y="727" width="6" height="24" rx="3" fill="${K}"/><ellipse cx="248" cy="740" rx="16" ry="14" fill="${k}" ${G}/>`;  /* 11 Des: gantungan kentongan benang merah (kanon) */
    if (o.benda === "senter") benda = `<path d="M300 700 L390 975 L250 975 Z" fill="#E8913A" opacity=".16"/><rect x="270" y="640" width="36" height="66" rx="7" fill="#2A2A2A" ${G}/><rect x="264" y="696" width="48" height="18" rx="5" fill="#FFD58A" ${G}/><ellipse cx="288" cy="650" rx="16" ry="14" fill="${k}" ${G}/>`;
    return svg(`${bayang(88)}${bawah}<path d="M150 944 h46 v14 q0 12 -12 12 h-34 q-8 0 -6 -12 Z M204 944 h46 q4 18 -8 26 h-34 q-6 0 -4 -12 Z" fill="#E8E2D4" ${G}/>
      ${baju}<path d="M118 694 v54" stroke="${k}" stroke-width="26" stroke-linecap="round"/><ellipse cx="118" cy="752" rx="16" ry="18" fill="${k}" ${G}/>
      <path d="M186 540 L186 584 Q200 592 214 584 L214 540 Z" fill="${k}" ${G}/>
      <ellipse cx="128" cy="452" rx="13" ry="19" fill="${k}" ${G}/><ellipse cx="272" cy="452" rx="13" ry="19" fill="${k}" ${G}/>
      <ellipse cx="200" cy="456" rx="72" ry="88" fill="${k}" ${G}/>${rambut}
      <circle cx="160" cy="486" r="10" fill="#D9705F" opacity=".35"/><circle cx="240" cy="486" r="10" fill="#D9705F" opacity=".35"/>
      ${mata(200, 456, 1.1, o.ekspresi || "senyum")}${benda}`);
  }

  const batik = `<pattern id="motifBatik" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="44" height="44" fill="#6B3F24"/><circle cx="22" cy="22" r="12" fill="none" stroke="#C9A24A" stroke-width="3"/><circle cx="0" cy="0" r="8" fill="#3E2416"/><circle cx="44" cy="44" r="8" fill="#3E2416"/><circle cx="22" cy="22" r="3" fill="#C9A24A"/></pattern>`;
  const sarungAbu = `<pattern id="motifSarungAbu" width="34" height="34" patternUnits="userSpaceOnUse"><rect width="34" height="34" fill="#3A4652"/><rect width="17" height="34" fill="#22303A" opacity=".6"/><rect width="34" height="17" fill="#22303A" opacity=".5"/><path d="M0 8h34M8 0v34" stroke="#9FB4BA" stroke-width="2" opacity=".5"/></pattern>`;

  const B = {
    penyiar: (e) => dewasa({ kulit: "#C68A5E", gaya: "hijab", hijab: "#7A2A3A", atas: "terbuka", warnaAtas: "#C9963A", warnaAtas2: "#EDE6D6", bawah: "kain", warnaBawah: "#2B2B33", benda: "headphone", ekspresi: e || "senyum" }),
    produser: (e) => dewasa({ kulit: "#D9A27A", gaya: "pendekRapi", atas: "hoodie", warnaAtas: "#5E6B73", warnaAtas2: "#3E4950", bawah: "celana", warnaBawah: "#2B2B33", sepatu: "#E8E2D4", benda: "laptop", kaca: "kotak", ekspresi: e }),
    penjaga: (e) => dewasa({ kulit: "#A9714B", gaya: "sanggul", rambut: "#CFCAC0", tua: true, atas: "kebaya", warnaAtas: "#7A4A2A", warnaAtas2: "#EDE6D6", bawah: "kain", motifBawah: batik, sepatu: "#3A2A20", benda: "lentera", miring: 3, ekspresi: e || "senyum" }),
    anak: (e) => anak({ kulit: "#C68A5E", gaya: "kuncir", atas: "kaus", warnaAtas: "#C8323C", rok: true, warnaBawah: "#2F5D8A", benda: "radio", ekspresi: e }),
  };
  const C = {
    penyiar: (e) => dewasa({ kulit: "#B9805A", gaya: "uban", rambut: "#2A2420", kumis: "#2A2420", atas: "rompi", warnaAtas: "#6B4A2E", bawah: "celana", warnaBawah: "#3A3A44", benda: "headphoneKepala", ekspresi: e }),
    produser: (e) => dewasa({ kulit: "#D9A27A", gaya: "bob", rambut: "#1E1410", atas: "jeans", warnaAtas: "#3F5F86", warnaAtas2: "#2A2A2A", bawah: "celana", warnaBawah: "#1E1E24", sepatu: "#D7263D", benda: "catatan", ekspresi: e }),
    penjaga: (e) => dewasa({ kulit: "#A9714B", topi: "blangkon", tua: true, kumis: "#CFCAC0", atas: "lurik", warnaAtas: "#4A3A2A", warnaAtas2: "#2A1E16", bawah: "sarung", motifBawah: sarungAbu, sepatu: "#3A2A20", benda: "kentongan", miring: 3, ekspresi: e || "senyum" }),
    anak: (e) => anak({ kulit: "#B9805A", gaya: "topi", warnaTopi: "#D7263D", atas: "jaket", warnaAtas: "#4F5A3A", warnaBawah: "#2B2B33", benda: "senter", ekspresi: e }),
  };
  const TOKOH_ALT = { B, C };
  root.TOKOH_ALT = TOKOH_ALT;
  if (typeof module !== "undefined" && module.exports) module.exports = TOKOH_ALT;
})(typeof window !== "undefined" ? window : globalThis);
