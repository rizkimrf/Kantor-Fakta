"""SEKALI SAJA, dijalankan Bos di LAPTOP: membuat izin unggah TikTok (mode Sandbox) untuk kantor cloud.
Tanpa paket tambahan (hanya Python bawaan).

1. python scripts/login_tiktok.py
2. Tempel Client key & Client secret (developers.tiktok.com -> Ternyata Begitu Uploader -> Sandbox "Kantor Uploader"
   -> Credentials, klik ikon mata). Ketikan secret tidak ditampilkan.
3. Browser terbuka -> login @ternyatabegitu_official -> Izinkan.
4. Skrip menulis tiktok_refresh_token.txt. Salin isinya ke pengaturan environment claude.ai/code:
   TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET, TIKTOK_REFRESH_TOKEN (dan TIKTOK_MODE=inbox).
   Lalu HAPUS file tersebut. Jangan kirim isinya lewat chat."""
import getpass, hashlib, http.server, json, secrets, urllib.parse, urllib.request, webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REDIRECT = "http://localhost:8765/callback/"
key = input("Client key   : ").strip()
secret = getpass.getpass("Client secret (tempel dengan KLIK KANAN, layar memang tetap kosong, lalu Enter): ").strip()
while len(secret) < 20:
    print(f"  Secret yang diterima hanya {len(secret)} huruf - sepertinya belum tertempel. Coba lagi (klik kanan lalu Enter).")
    secret = getpass.getpass("Client secret: ").strip()
print(f"  Client secret diterima ({len(secret)} huruf).")
verifier = secrets.token_urlsafe(48)
challenge = hashlib.sha256(verifier.encode()).hexdigest()  # TikTok desktop: SHA256 dalam heksadesimal
state = secrets.token_urlsafe(16)
url = "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode({
    "client_key": key, "scope": "user.info.basic,user.info.stats,video.list,video.upload,video.publish", "response_type": "code",
    "redirect_uri": REDIRECT, "state": state, "code_challenge": challenge, "code_challenge_method": "S256"})
hasil = {}


class Penangkap(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        hasil.update({k: v[0] for k, v in q.items()})
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
        self.wfile.write("<h2>Selesai. Tutup tab ini dan kembali ke jendela PowerShell.</h2>".encode())

    def log_message(self, *a): pass


print("\n=== SALIN LINK DI BAWAH INI, tempel di kolom alamat Chrome, lalu Enter ===\n")
print(url)
print("\n(Biarkan jendela PowerShell ini tetap terbuka sampai muncul tulisan Selesai.)")
# Buka di Google Chrome (bukan Edge/browser bawaan) karena Chrome yang sudah login TikTok & dipakai Ken
import os, subprocess
chrome = next((c for c in [os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
                           os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
                           os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe")] if os.path.exists(c)), None)
try:
    if chrome: subprocess.Popen([chrome, url])
    else: webbrowser.open(url)
except Exception:
    pass
srv = http.server.HTTPServer(("localhost", 8765), Penangkap)
while "code" not in hasil and "error" not in hasil:
    srv.handle_request()
if "error" in hasil or hasil.get("state") != state:
    raise SystemExit(f"Login dibatalkan/gagal: {hasil.get('error_description') or hasil.get('error') or 'state tidak cocok'}")

data = urllib.parse.urlencode({"client_key": key, "client_secret": secret, "code": hasil["code"],
                               "grant_type": "authorization_code", "redirect_uri": REDIRECT,
                               "code_verifier": verifier}).encode()
req = urllib.request.Request("https://open.tiktokapis.com/v2/oauth/token/", data=data,
                             headers={"Content-Type": "application/x-www-form-urlencoded"})
tok = json.loads(urllib.request.urlopen(req, timeout=60).read())
if "refresh_token" not in tok:
    raise SystemExit(f"Gagal menukar kode: {tok.get('error')} - {tok.get('error_description')} (log_id {tok.get('log_id')})")
(Path.cwd() / "tiktok_refresh_token.txt").write_text(tok["refresh_token"], encoding="utf-8")
print(f"Selesai. Berlaku {tok.get('refresh_expires_in', 0) // 86400} hari.")
print(f"File: {Path.cwd() / 'tiktok_refresh_token.txt'}")
print("Salin isi tiktok_refresh_token.txt ke TIKTOK_REFRESH_TOKEN (pengaturan environment), lalu hapus filenya.")
