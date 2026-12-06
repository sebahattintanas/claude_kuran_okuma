# md. 55n (denetim sonrası, kullanıcı "A"): E1 (de3d36a, 1d0fad1) ve R2 (c6b8813) transliterasyon eşitlemelerinin
# ◇ satırı dışındaki değişiklikleri geri alınır (kayıtlar geriye dönük yeniden yazılmaz). Ters sırayla, satır düzeyinde.
import json,subprocess,sys
P='notlar/okuma_metni.json'
def load(c): return json.loads(subprocess.run(['git','show',f'{c}:{P}'],capture_output=True,check=True).stdout)
def flat(o,p=()):
    if isinstance(o,dict):
        for k,v in o.items(): yield from flat(v,p+(k,))
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from flat(v,p+(i,))
    else: yield p,o
def get(o,p):
    for k in p: o=o[k]
    return o
def put(o,p,v):
    for k in p[:-1]: o=o[k]
    o[p[-1]]=v
cur=json.load(open(P,encoding='utf-8'))
gunluk=[]; hata=[]; korunan=0
for c in ['c6b8813','1d0fad1','de3d36a']:
    a=dict(flat(load(c+'~1'))); b=dict(flat(load(c)))
    for p in b:
        if p not in a or a[p]==b[p] or not isinstance(b[p],str): continue
        ol=a[p].split('\n'); nl=b[p].split('\n')
        if len(ol)!=len(nl): hata.append((c,p,'satir sayisi')); continue
        v=get(cur,p)
        for x,y in zip(ol,nl):
            if x==y: continue
            if y.lstrip().startswith('◇'): korunan+=1; continue
            if v.count(y)!=1: hata.append((c,list(p),'eslesme %d'%v.count(y))); continue
            v=v.replace(y,x); gunluk.append({'commit':c,'yol':list(p),'geri':x[:200]})
        put(cur,p,v)
json.dump({'_meta':{'karar':'KARARLAR md. 55n','geri_alinan_satir':len(gunluk),'korunan_romb_satiri':korunan,'hata':len(hata)},'hata':hata,'geri':gunluk},
          open('ciktilar/e_geri_al_gunluk.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
if '--yaz' in sys.argv: open(P,'w',encoding='utf-8').write(json.dumps(cur,ensure_ascii=False,separators=(',',':')))
import collections
print(len(gunluk),korunan,len(hata),collections.Counter(g['commit'] for g in gunluk)); print(hata[:8])
