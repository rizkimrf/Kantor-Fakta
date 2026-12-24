# gambar.py <prompt.json> <teks.npz> <folder keluar> : SDXL turbo int8 di CPU (AMX), gratis
import sys,json,time,numpy as np,openvino as ov,os
from PIL import Image
from diffusers import DPMSolverMultistepScheduler
import torch
M='/tmp/ev/lukis/m/ds/'; P=json.load(open(sys.argv[1])); E=np.load(sys.argv[2]); O=sys.argv[3]; os.makedirs(O,exist_ok=True); core=ov.Core(); core.set_property({'CACHE_DIR':'/tmp/ev/lukis/cache'})
t0=time.time(); U=core.compile_model(M+'unet/openvino_model.xml','CPU',{'INFERENCE_PRECISION_HINT':'bf16','INFERENCE_NUM_THREADS':2,'PERFORMANCE_HINT':'LATENCY'}); nm=[i.get_any_name() for i in U.inputs]; print('unet siap',round(time.time()-t0,1),nm,flush=True)
VE=None
for n,p in enumerate(P):
    f=f"{O}/{p['nama']}.png"
    if os.path.exists(f) or os.path.exists(f[:-3]+'npy'): continue
    w,h=p.get('ukuran',[832,1216]); st=p.get('langkah',7); g=p.get('cfg',2.0); t=time.time(); sc=DPMSolverMultistepScheduler.from_config(json.load(open(M+'scheduler/scheduler_config.json')),algorithm_type='sde-dpmsolver++' if p.get('sde',1) else 'dpmsolver++',use_karras_sigmas=True); sc.set_timesteps(st)
    G=torch.Generator().manual_seed(p.get('seed',1)); x=torch.randn((1,4,h//8,w//8),generator=G); T=sc.timesteps
    if p.get('dari'):   # gambar ke gambar: identitas tetap, raut/cahaya berubah
        if VE is None: VE=core.compile_model(M+'vae_encoder/openvino_model.xml','CPU',{'INFERENCE_PRECISION_HINT':'f32'})
        im=Image.open(p['dari'] if os.path.exists(p['dari']) else f"{O}/{p['dari']}.png").convert('RGB').resize((w,h)); a=np.asarray(im).astype(np.float32)[None].transpose(0,3,1,2)/127.5-1; r=VE({0:a}); z=list(r.values())[0]; z=z[:,:4] if z.shape[1]==8 else z; z=torch.from_numpy(z)*.13025; k=max(1,int(round(st*(1-p.get('kuat',.6))))); T=T[k:]; x=sc.add_noise(z,x,T[:1]); sc.set_begin_index(k) if hasattr(sc,'set_begin_index') else None
    else: x=x*sc.init_noise_sigma
    ee=np.concatenate([E[f'{n}_negatif_e'],E[f'{n}_prompt_e']]) if g>1 else E[f'{n}_prompt_e']; pp=np.concatenate([E[f'{n}_negatif_p'],E[f'{n}_prompt_p']]) if g>1 else E[f'{n}_prompt_p']; ti=np.tile(np.array([[h,w,0,0,h,w]],np.float32),(ee.shape[0],1))
    for tt in T:
        xi=sc.scale_model_input(torch.cat([x]*ee.shape[0]),tt).numpy().astype(np.float32); d={}
        for i in U.inputs:
            q=i.get_any_name(); d[q]={'sample':xi,'timestep':np.array(float(tt),np.float32) if len(i.get_partial_shape())==0 else np.array([float(tt)],np.float32),'encoder_hidden_states':ee,'text_embeds':pp,'time_ids':ti}[q]
        e=torch.from_numpy(U(d)[0]).float()
        if g>1: a,b=e.chunk(2); e=a+g*(b-a)
        x=sc.step(e,tt,x,generator=G).prev_sample
    np.save(f[:-3]+'npy',(x/.13025).numpy().astype(np.float32)); print(p['nama'],w,h,'langkah',len(T),round(time.time()-t,1),'dtk',flush=True)
