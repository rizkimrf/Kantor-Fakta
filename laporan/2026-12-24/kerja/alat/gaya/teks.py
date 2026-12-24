# teks.py <prompt.json> <keluar.npz> : sandi teks SDXL (dua penyandi), lalu memori dilepas
import sys,json,numpy as np,openvino as ov
from transformers import CLIPTokenizer
M='/tmp/ev/lukis/m/ds/'; P=json.load(open(sys.argv[1])); core=ov.Core(); core.set_property({'INFERENCE_NUM_THREADS':2})
t1=CLIPTokenizer.from_pretrained(M+'tokenizer'); t2=CLIPTokenizer.from_pretrained(M+'tokenizer_2'); out={}
def jalan(nm,tok,semua):
    c=core.compile_model(M+nm+'/openvino_model.xml','CPU',{'INFERENCE_PRECISION_HINT':'f32','PERFORMANCE_HINT':'LATENCY'}); r={}
    for s in semua:
        i=tok(s,padding='max_length',max_length=77,truncation=True,return_tensors='np').input_ids.astype(np.int64); o=c({c.inputs[0]:i}); d={k.get_any_name():v for k,v in o.items()}
        h=sorted([k for k in d if k.startswith('hidden_states')],key=lambda k:int(k.split('.')[-1])); r[s]=(d[h[-2]],d.get('text_embeds'))
    return r
S=sorted({p[k] for p in P for k in ('prompt','negatif')}); a=jalan('text_encoder',t1,S); b=jalan('text_encoder_2',t2,S)
for n,p in enumerate(P):
    for k in ('prompt','negatif'): s=p[k]; out[f'{n}_{k}_e']=np.concatenate([a[s][0],b[s][0]],-1).astype(np.float32); out[f'{n}_{k}_p']=b[s][1].astype(np.float32)
np.savez(sys.argv[2],**out); print('teks ok',len(S), 'token terpanjang',max(len(t1(s).input_ids) for s in S))
