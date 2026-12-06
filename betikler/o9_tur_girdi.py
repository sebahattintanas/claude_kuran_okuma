import json,re,collections,os,random
KL=json.load(open('tablolar/kok_lemma_turkce.json',encoding='utf-8'))
G=json.load(open('tablolar/kok_turkce.json',encoding='utf-8')); A=json.load(open('tablolar/kok_adlar.json',encoding='utf-8'))
TR=json.load(open('ciktilar/o9_gloss_tarama.json',encoding='utf-8'))['kokler']
om=json.load(open('notlar/okuma_metni.json',encoding='utf-8'))
MEAL={}
for s in om:
    if not s.isdigit(): continue
    for k,v in om[s].items():
        m=re.match(r'(\d+):(\d+)(?:-(\d+))?$',k)
        if m and isinstance(v,dict):
            a1=int(m[2]); a2=int(m[3] or a1)
            for a in range(a1,a2+1): MEAL[(int(m[1]),a)]=v.get('meal','')
v=json.load(open('veri/kuran_veri.json',encoding='utf-8'))
AR={(s['no'],a['no']):a.get('ar_saf') or a.get('ar') for s in v['sureler'] for a in s['ayetler']}
pos=collections.defaultdict(list); kokpos=collections.defaultdict(set)
for l in open('veri/morph.txt',encoding='utf-8'):
    p=l.split('\t'); r=re.search(r'ROOT:([^|]+)',p[3]); m=re.search(r'LEM:([^|\n]+)',p[3])
    if r and m:
        s,a,w,g=map(int,p[0].split(':')); k=f"{r.group(1)}|{m.group(1)}"
        if (s,a) not in {x[:2] for x in pos[k]}: pos[k].append((s,a,p[1]))
        kokpos[r.group(1)].add((s,a,m.group(1)))
def ornek(lst,n):
    lst=sorted(lst); sec=lst if len(lst)<=n else random.Random(len(lst)).sample(lst,n)
    return [{'ayet':f'{s}:{a}','kelime_ya_da_lemma':w,'ar':(AR.get((s,a)) or '')[:220],'meal':MEAL.get((s,a),'')[:220]} for s,a,w in sec]
bykok=collections.defaultdict(dict)
for k,e in KL.items():
    if not k.startswith('_'): bykok[k.split('|')[0]][k.split('|')[1]]=e
items=[]
for k,e in KL.items():
    if k.startswith('_') or e['kaynak']!='kok_miras': continue
    r,L=k.split('|'); ad=A.get(r); ad=ad.get('ad') if isinstance(ad,dict) else ad
    items.append({'tur':'lemma','anahtar':k,'kok':r,'lemma':L,'n':e['n'],'kok_karsiligi':G.get(r,''),'kok_adi':ad,
      'kardes_lemmalar':{LL:ee['karsilik'] for LL,ee in bykok[r].items() if LL!=L and ee['kaynak']!='kok_miras'},'ornekler':ornek(pos[k],2)})
for x in TR:
    r=x['kok']; lems=collections.Counter(L for s,a,L in kokpos[r])
    items.append({'tur':'kok','kok':r,'kok_karsiligi':x['kok_turkce'],'kok_adi':x['kok_adlar'],'lemmalar':dict(lems.most_common()),'ornekler':ornek(kokpos[r],3)})
items.sort(key=lambda x:(x['kok'],x['tur']))
parti=[];cur=[];curk=None
for it in items:
    if len(cur)>=80 and it['kok']!=curk: parti.append(cur); cur=[]
    cur.append(it); curk=it['kok']
if cur: parti.append(cur)
base = os.environ.get('TUR_DIZIN') or os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'o9_tur')  # md. 55o: depo kardeşi dizin; os.makedirs(base,exist_ok=True)
for i,p in enumerate(parti,1):
    d=f'{base}/parti_{i:02d}'; os.makedirs(d,exist_ok=True)
    json.dump(p,open(f'{d}/girdi.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
oz=sorted(random.Random(20261206).sample(range(1,len(parti)+1),4))
for j,i in enumerate(oz,1):
    d=f'{base}/ornek_{j}'; os.makedirs(d,exist_ok=True)
    json.dump(parti[i-1],open(f'{d}/girdi.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    open(f'{d}/KAYNAK.txt','w').write(f'parti_{i:02d}\n')
print(len(items),'öğe',len(parti),'parti',[len(p) for p in parti],'uyum',oz, 'boş meal',sum(1 for it in items for o in it['ornekler'] if not o['meal']))
