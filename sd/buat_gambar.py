"""BUAT GAMBAR Radio Kentongan dengan Stable Diffusion — GRATIS (Bos 15 Des 2026: tanpa biaya apa pun).
Jalan di Google Colab (GPU gratis) atau di laptop (prosesor, lebih lambat). Tidak memakai token Claude.

Model (semua berlisensi boleh dipakai untuk YouTube komersial):
  - stabilityai/stable-diffusion-xl-base-1.0      CreativeML Open RAIL++-M
  - latent-consistency/lcm-lora-sdxl              Open RAIL++-M   (6 langkah: cepat, juga di prosesor)
  - h94/IP-Adapter (sdxl_models, ViT-H)           Apache-2.0      (wajah & pakaian tokoh tetap sama antar-gambar)
  - rembg isnet-general-use                       MIT/Apache-2.0  (memotong tokoh dari latar -> PNG transparan)

Pemakaian:  python buat_gambar.py <gambar.json> <folder_keluaran> [--ulang nama1,nama2]
gambar.json: {"gaya": "...", "negatif": "...", "gambar": [{"nama", "jenis": latar|tokoh|benda, "prompt", "ukuran": [w, h],
              "seed", "acuan": "nama gambar lain (wajah/pakaian sama)", "potong": true, "langkah": 6}]}
Gambar yang sudah ada dilewati (aman dijalankan ulang bila terputus).
"""
import json, sys, time
from pathlib import Path

import torch
from diffusers import StableDiffusionXLPipeline, LCMScheduler
from PIL import Image

PJ = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
ULANG = set(sys.argv[sys.argv.index("--ulang") + 1].split(",")) if "--ulang" in sys.argv else set()
GPU = torch.cuda.is_available(); dtype = torch.float16 if GPU else torch.float32
if not GPU: torch.set_num_threads(max(1, (__import__("os").cpu_count() or 4)))
print(f"[info] {'GPU ' + torch.cuda.get_device_name(0) if GPU else 'prosesor (tanpa GPU) - lambat, biarkan berjalan'}", flush=True)

pipe = StableDiffusionXLPipeline.from_pretrained("stabilityai/stable-diffusion-xl-base-1.0", torch_dtype=dtype,
                                                 variant="fp16" if GPU else None, use_safetensors=True)
pipe.load_lora_weights("latent-consistency/lcm-lora-sdxl"); pipe.fuse_lora()
pipe.scheduler = LCMScheduler.from_config(pipe.scheduler.config)
butuh_acuan = any(g.get("acuan") for g in PJ["gambar"])
if butuh_acuan:
    from transformers import CLIPVisionModelWithProjection
    enc = CLIPVisionModelWithProjection.from_pretrained("h94/IP-Adapter", subfolder="models/image_encoder", torch_dtype=dtype)
    pipe.image_encoder = enc
    pipe.load_ip_adapter("h94/IP-Adapter", subfolder="sdxl_models", weight_name="ip-adapter-plus_sdxl_vit-h.safetensors")
pipe = pipe.to("cuda" if GPU else "cpu")
if GPU: pipe.enable_vae_slicing()
else: pipe.enable_attention_slicing()

sesi_rembg = None
def potong(im):
    global sesi_rembg
    from rembg import remove, new_session
    if sesi_rembg is None: sesi_rembg = new_session("isnet-general-use")
    return remove(im, session=sesi_rembg, alpha_matting=True)

gaya, negatif = PJ.get("gaya", ""), PJ.get("negatif", "")
urut = sorted(PJ["gambar"], key=lambda g: 1 if g.get("acuan") else 0)   # gambar acuan (lembar tokoh) dibuat dulu
for n, g in enumerate(urut, 1):
    f = OUT / f"{g['nama']}.png"
    if f.exists() and g["nama"] not in ULANG: print(f"[lewat] {f.name} sudah ada"); continue
    w, h = g.get("ukuran", [1344, 768]); t0 = time.time()
    arg = dict(prompt=f"{g['prompt']}, {gaya}", negative_prompt=negatif, width=w, height=h,
               num_inference_steps=int(g.get("langkah", 6)), guidance_scale=float(g.get("panduan", 1.5)),
               generator=torch.Generator("cpu").manual_seed(int(g.get("seed", 1013 + n))))
    if butuh_acuan:
        if g.get("acuan"):
            ref = Image.open(OUT / f"{g['acuan']}_asli.png" if (OUT / f"{g['acuan']}_asli.png").exists() else OUT / f"{g['acuan']}.png").convert("RGB")
            pipe.set_ip_adapter_scale(float(g.get("kuat_acuan", .65))); arg["ip_adapter_image"] = ref
        else:
            pipe.set_ip_adapter_scale(0.0); arg["ip_adapter_image"] = Image.new("RGB", (224, 224), (40, 40, 40))
    im = pipe(**arg).images[0]
    if g.get("potong", g.get("jenis") in ("tokoh", "benda")):
        im.save(OUT / f"{g['nama']}_asli.png"); im = potong(im)
    im.save(f)
    print(f"[{n}/{len(urut)}] {f.name}  {time.time() - t0:.0f} dtk", flush=True)
print(f"[ok] selesai: {OUT}")
