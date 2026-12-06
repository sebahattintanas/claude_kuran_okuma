# E5 (md. 55l): mercek_kayit.json'daki aralik anahtarli notlar icin ayet -> aralik indeksi. Kaynak degismez.
import json,re
m=json.load(open('notlar/mercek_kayit.json',encoding='utf-8'))
idx={}; araliklar=[]
def walk(o,yol):
    if isinstance(o,dict):
        for k,v in o.items():
            r=re.match(r'^(\d+):(\d+)-(\d+)$',str(k))
            if r:
                araliklar.append({'aralik':k,'yol':yol+[k],'not':v})
                for a in range(int(r[2]),int(r[3])+1): idx.setdefault('%s:%d'%(r[1],a),[]).append(k)
            else: walk(v,yol+[k])
walk(m,[])
out={'_meta':{'karar':'KARARLAR md. 55l (E5)','kaynak':'notlar/mercek_kayit.json (değişmedi)','aralik_sayisi':len(araliklar),'ayet_sayisi':len(idx)},
     'ayet':dict(sorted(idx.items(),key=lambda x:tuple(map(int,x[0].split(':'))))),'aralik':araliklar}
json.dump(out,open('tablolar/mercek_aralik_indeks.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(araliklar),len(idx))
