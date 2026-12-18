# Adegan kasus per file (Ken, 18 Des 2026)
Satu file per kasus: `kasusNN.html` (atau `btNN.html`). Isinya div adegan biasa:
`<div class=L id=S_kasus02_kebun><div class=cam> ...svg 1200x2040... <div class=vign></div></div></div>`
Disisipkan otomatis oleh `mesin.py` dan `scripts/sampul.py` di penanda `<!--KASUS-->` cetakan.html (sebelum lapisan #padam),
jadi tim bisa membuat kasus berbeda bersamaan tanpa bentrok di cetakan.html.
Animasi per adegan (opsional) — taruh `<script>` di file yang sama:
`window.ANIM_KASUS=window.ANIM_KASUS||{}; ANIM_KASUS['kasus02_kebun']=(el,t,lt,u,teg)=>{ /* t detik video, lt detik sejak bidikan mulai, u 0-1, teg 0-1 */ }`
Dipanggil setiap bingkai oleh gambarAdegan setelah kamera diatur. Fungsi bantu cetakan (radioKecil, kentonganKecil, dll.) belum ada saat file ini diurai: pakai SVG statis.
