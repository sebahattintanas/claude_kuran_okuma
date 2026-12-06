# md. 55o (denetim sonrası 2, kullanıcı "a"): meal Türkçe düzeltmeleri. Yalnız meal alanı.
import json,re,sys
P='notlar/okuma_metni.json'
D={
'10:40':[("iman eden da var, iman etmeyen da.","iman eden de var, iman etmeyen de.")],
'11:53':[("iman edecek da değiliz","iman edecek de değiliz")],
'16:72':[("iman edip da","iman edip de")],
'21:30':[("iman etmeyecekler mı?","iman etmeyecekler mi?")],
'28:44':[("şahitlerden da","şahitlerden de")],
'2:260':[("'İman etmedin mı?'","'İman etmedin mi?'")],
'2:282':[("şahit da zarara","şahit de zarara")],
'2:285':[("iman edenler da.","iman edenler de.")],
'2:75':[("iman edeceklerini mı","iman edeceklerini mi")],
'43:19':[("şahit mı oldular","şahit mi oldular")],
'47:3':[("iman edenlerin da","iman edenlerin de")],
'66:11':[("iman edenlere da","iman edenlere de")],
'7:30':[("Bir bölüğe doğru yola iletti","Bir bölüğü doğru yola iletti")],
'5:38':[("Hırsız erkek ve hırsız kadının, kazandıklarına","Hırsız erkek ve hırsız kadın: kazandıklarına")],
'20:123':[("İkiniz oradan inin","İkiniz birlikte oradan inin")],
'28:35':[("siz ikiniz ve size uyanlar","siz ikiniz ve ikinize uyanlar")],
}
om=json.load(open(P,encoding='utf-8')); log=[]
for k,R in D.items():
    v=om[k.split(':')[0]][k]; m=v['meal']
    for a,b in R:
        assert m.count(a)==1,(k,a); m=m.replace(a,b)
    log.append({'ayet':k,'eski':v['meal'],'yeni':m}); v['meal']=m
# ünlü uyumu taraması (yalnız rapor): ince ünlülü sözcük + ' da' / ' mı'
ince=set('eiöüEİÖÜ'); kalin=set('aıouâûAIOU')
def son(w):
    for c in reversed(w):
        if c in ince: return 'i'
        if c in kalin or c=='î': return 'k' if c!='î' else 'i'
kalan=[]
for s in om:
    if not s.isdigit(): continue
    for k,v in om[s].items():
        if isinstance(v,dict) and isinstance(v.get('meal'),str):
            for m in re.finditer(r"(\w+) (da|mı|mısın|mıdır|mısınız)\b",v['meal']):
                if son(m.group(1))=='i': kalan.append((k,m.group(0)))
json.dump({'_meta':{'karar':'KARARLAR md. 55o'},'degisen':log,'unlu_uyumu_tarama_kalan':kalan},open('tablolar/e_denetim_meal.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
if '--yaz' in sys.argv: open(P,'w',encoding='utf-8').write(json.dumps(om,ensure_ascii=False,separators=(',',':')))
print(len(log),'kalan',kalan[:20],len(kalan))
