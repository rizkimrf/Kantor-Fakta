"""VIDEO DEMO AUDIT TIKTOK - dijalankan Bos di LAPTOP sambil merekam layar (Win + Shift + R).
Satu skrip menunjukkan alur lengkap yang diminta TikTok, memakai SANDBOX:
  1) Login Kit      : halaman izin TikTok terbuka di Chrome -> Izinkan
  2) Content Posting: info kreator (nama, pilihan privasi, pengaturan komentar/duet/stitch) -> unggah video + caption, privasi "Hanya saya"
  3) Display API    : statistik akun & daftar video akun sendiri
Hasil ditampilkan di halaman Chrome "Ternyata Begitu Uploader - hasil" (bukti untuk peninjau).

Pemakaian (folder Downloads):  python demo_tiktok.py demo.mp4
Tidak menyimpan token apa pun. Hanya Python bawaan."""
import getpass, hashlib, html, http.server, json, os, secrets, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, webbrowser
from pathlib import Path

if len(sys.argv) < 2 or not Path(sys.argv[1]).exists():
    raise SystemExit("Pemakaian: python demo_tiktok.py demo.mp4   (unduh dulu video dari Kantor Visual, simpan sebagai demo.mp4)")
VIDEO = Path(sys.argv[1])
CAPTION = "Layar HP, kok mati sendiri pas nelpon? Ternyata ada sensor kecil di dekat kamera depan. #TernyataBegitu #faktaunik"
REDIRECT = "http://localhost:8765/callback/"
API = "https://open.tiktokapis.com"
SCOPE = "user.info.basic,user.info.stats,video.list,video.upload,video.publish"


def chrome(url):
    c = next((p for p in [os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
                          os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
                          os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe")] if os.path.exists(p)), None)
    try:
        subprocess.Popen([c, url]) if c else webbrowser.open(url)
    except Exception:
        print("Buka manual di Chrome:", url)


def panggil(path, body=None, tok=None, metode=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=metode or ("POST" if data is not None else "GET"),
                                 headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8"})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=120).read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b"{}")


print("=== Ternyata Begitu Uploader - demo alur lengkap (SANDBOX) ===\n")
key = input("Client key (Sandbox, diawali sb): ").strip()
secret = getpass.getpass("Client secret (KLIK KANAN untuk tempel, layar tetap kosong, lalu Enter): ").strip()
while len(secret) < 20:
    print(f"  Secret yang diterima hanya {len(secret)} huruf. Coba lagi.")
    secret = getpass.getpass("Client secret: ").strip()

# ---- 1) Login Kit ----
verifier = secrets.token_urlsafe(48)
challenge = hashlib.sha256(verifier.encode()).hexdigest()
state = secrets.token_urlsafe(16)
url = "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode({
    "client_key": key, "scope": SCOPE, "response_type": "code", "redirect_uri": REDIRECT,
    "state": state, "code_challenge": challenge, "code_challenge_method": "S256"})
hasil = {}


class Penangkap(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        hasil.update({k: v[0] for k, v in urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query).items()})
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
        self.wfile.write("<h2>Login TikTok berhasil. Kembali ke jendela PowerShell.</h2>".encode())

    def log_message(self, *a): pass


print("\n[1/3] LOGIN KIT - membuka halaman izin TikTok di Chrome. Klik IZINKAN.")
chrome(url)
srv = http.server.HTTPServer(("localhost", 8765), Penangkap)
while "code" not in hasil and "error" not in hasil:
    srv.handle_request()
if "error" in hasil or hasil.get("state") != state:
    raise SystemExit(f"Login dibatalkan/gagal: {hasil.get('error_description') or hasil.get('error') or 'state tidak cocok'}")
data = urllib.parse.urlencode({"client_key": key, "client_secret": secret, "code": hasil["code"], "grant_type": "authorization_code",
                               "redirect_uri": REDIRECT, "code_verifier": verifier}).encode()
tok = json.loads(urllib.request.urlopen(urllib.request.Request(API + "/v2/oauth/token/", data=data,
                 headers={"Content-Type": "application/x-www-form-urlencoded"}), timeout=60).read())
if "access_token" not in tok:
    raise SystemExit(f"Gagal menukar kode: {tok.get('error')} - {tok.get('error_description')}")
akses = tok["access_token"]
print("  Izin diberikan untuk:", tok.get("scope"))

# ---- 2) Content Posting API ----
print("\n[2/3] CONTENT POSTING API")
ci = panggil("/v2/post/publish/creator_info/query/", {}, akses).get("data", {})
print(f"  Akun tujuan      : {ci.get('creator_nickname')} (@{ci.get('creator_username')})")
print(f"  Pilihan privasi  : {', '.join(ci.get('privacy_level_options', []))}")
print(f"  Komentar/Duet/Stitch dimatikan akun: {ci.get('comment_disabled')}/{ci.get('duet_disabled')}/{ci.get('stitch_disabled')}")
print(f"  Durasi maksimal  : {ci.get('max_video_post_duration_sec')} detik")
privasi = "SELF_ONLY" if "SELF_ONLY" in ci.get("privacy_level_options", []) else (ci.get("privacy_level_options") or ["SELF_ONLY"])[0]
print(f"  Caption          : {CAPTION}")
print(f"  Privasi dipakai  : {privasi} (Hanya saya - aplikasi belum diaudit)")
print("  Dengan memposting, Anda menyetujui Music Usage Confirmation TikTok. Konten ditandai sebagai konten AI.")
input("  Tekan Enter untuk MEMPOSTING video...")
isi = VIDEO.read_bytes()
init = panggil("/v2/post/publish/video/init/", {
    "post_info": {"title": CAPTION, "privacy_level": privasi, "disable_comment": bool(ci.get("comment_disabled")),
                  "disable_duet": bool(ci.get("duet_disabled")), "disable_stitch": bool(ci.get("stitch_disabled")),
                  "video_cover_timestamp_ms": 1000, "is_aigc": True},
    "source_info": {"source": "FILE_UPLOAD", "video_size": len(isi), "chunk_size": len(isi), "total_chunk_count": 1}}, akses)
if "data" not in init or "upload_url" not in init.get("data", {}):
    raise SystemExit(f"Gagal memulai unggahan: {init.get('error')}")
pid = init["data"]["publish_id"]
urllib.request.urlopen(urllib.request.Request(init["data"]["upload_url"], data=isi, method="PUT",
                       headers={"Content-Type": "video/mp4", "Content-Range": f"bytes 0-{len(isi) - 1}/{len(isi)}"}), timeout=300)
status = {}
for _ in range(30):
    status = panggil("/v2/post/publish/status/fetch/", {"publish_id": pid}, akses).get("data", {})
    print("  Status:", status.get("status"))
    if status.get("status") in ("PUBLISH_COMPLETE", "FAILED"): break
    time.sleep(5)

# ---- 3) Display API ----
print("\n[3/3] DISPLAY API")
u = panggil("/v2/user/info/?fields=open_id,display_name,avatar_url,follower_count,following_count,likes_count,video_count", tok=akses).get("data", {}).get("user", {})
vl = panggil("/v2/video/list/?fields=id,title,view_count,like_count,comment_count,share_count,create_time", {"max_count": 10}, akses).get("data", {}).get("videos", [])
print(f"  {u.get('display_name')}: {u.get('follower_count')} follower, {u.get('likes_count')} suka, {u.get('video_count')} video")

baris = "".join(f"<tr><td>{html.escape((v.get('title') or '')[:70])}</td><td>{v.get('view_count')}</td><td>{v.get('like_count')}</td>"
                f"<td>{v.get('comment_count')}</td><td>{v.get('share_count')}</td></tr>" for v in vl)
hal = Path("demo_hasil.html")
hal.write_text(f"""<!doctype html><meta charset=utf-8><title>Ternyata Begitu Uploader - hasil</title>
<style>body{{font:16px system-ui;max-width:860px;margin:30px auto;padding:0 16px}}td,th{{border-bottom:1px solid #ddd;padding:6px;text-align:left}}</style>
<h1>Ternyata Begitu Uploader</h1>
<h2>1. Login Kit</h2><p>Akun: <b>{html.escape(str(u.get('display_name')))}</b> · izin: {html.escape(str(tok.get('scope')))}</p>
<h2>2. Content Posting API</h2><p>Akun tujuan: <b>{html.escape(str(ci.get('creator_nickname')))}</b> · privasi: <b>{privasi}</b> · konten AI: ya</p>
<p>Caption: {html.escape(CAPTION)}</p><p>Status posting: <b>{html.escape(str(status.get('status')))}</b></p>
<h2>3. Display API</h2><p>Follower {u.get('follower_count')} · suka {u.get('likes_count')} · video {u.get('video_count')}</p>
<table><tr><th>Video</th><th>Views</th><th>Suka</th><th>Komentar</th><th>Share</th></tr>{baris}</table>""", encoding="utf-8")
chrome(hal.resolve().as_uri())
print("\nSelesai. Halaman hasil terbuka di Chrome. Lanjut buka profil TikTok untuk menunjukkan video 'Hanya saya'.")
