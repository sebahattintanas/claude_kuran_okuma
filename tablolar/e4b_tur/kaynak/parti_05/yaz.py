import json
d=json.load(open('girdi.json'))
M=lambda o:{a:m for a,m in (o['mealler'].items() if isinstance(o['mealler'],dict) else [(x.get('ayet'),x.get('meal')) for x in o['mealler']])}
c={}
def k(a,karar,secim,g,deg=(),emin=True): c[a]={"karar":karar,"secim":secim,"gerekce":g,"degisiklik":list(deg),"emin":emin}
k("E4B-077","birlestir","topluluk","qavm 4:78 'topluluk' (4:90'da da 'topluluk'), 18:93'te 'kavim': aynı lemma iki karşılık. Çoğunluk 'topluluk'. Kehf'in geri kalanı görülmediği için emin değil.",
  [{"ayet":"18:93","eski":"bir kavim buldu","yeni":"bir topluluk buldu"}],False)
k("E4B-078","meşru","","Ertelenen 'tehdû' → 'doğru yola ilet-' önceki tur birleştirmesiyle uyumlu; 4:88-90'da 'sebîl' tutarlı 'yol'.")
k("E4B-079","meşru","","Ertelenen 'berazû' → 'çık-' tek kullanım. Bağlamda işaretlenen ''ind' 4:81 'yan' / 4:78 'kat': Elçi'nin fiziksel huzuru ile Allah katı; bağlamsal fark meşru.")
k("E4B-080","meşru","","'qadaytum' (qadâ) namaz bağlamında 'bitir-'; qadâ'nın hüküm anlamından bağlamla ayrışıyor.")
k("E4B-081","meşru","","'hafîz' → 'bekçi' (4:80); görülen meallerde başka karşılıkla çakışma yok.",(),False)
k("E4B-082","meşru","","'şehîd' → 'şahit' (4:79); 4:69 'şahitler' ve önceki tanık → şahit birleştirmesiyle tutarlı.")
k("E4B-083","meşru","","'qâle' PERF → geniş zaman 'der' ve 'iz' → 'çünkü' sözdizimsel/bağlamsal; lemma çakışması yok.")
k("E4B-084","meşru","","'eşedd' 4:66 'daha güçlü', 4:84 'daha çetin/ağır', 4:77 'daha şiddetli': karşılaştırma sıfatı nitelediği isme göre değişiyor; 'tesbît' 2:265 'sağlamlaştırma' ile tutarlı. (Aynı bağlamdaki 'izen' o zaman / o takdirde ayrı madde.)")
k("E4B-085","birlestir","mü'min","Ertelenen 'tukellefu' → 'sorumlu tutul-' meşru. Ancak aynı bağlamda 'mu'minîn' 4:84'te 'İnananlar'; başka yerlerde (4:93, 4:103, 4:115) 'mü'min' ve önceki tur inan- → iman et- birleştirmesi var.",
  [{"ayet":"4:84","eski":"İnananları teşvik et","yeni":"Mü'minleri teşvik et"}])
k("E4B-086","meşru","","'harastum' → 'iste-' ('ne kadar' takdiriyle yoğunluk veriliyor); 4:127 'istediğiniz' farklı lemma (rağiba) ama ayrım okura anlam kaybettirmiyor.")
k("E4B-087","meşru","","'mustad'af' → 'güçsüz bırakıl-' 4:75 ve 4:127'de tutarlı.")
k("E4B-088","meşru","","'buhtân' → 'iftira' (4:112); görülen meallerde çakışma yok.",(),False)
k("E4B-089","meşru","","'sıddîq' → 'dosdoğru' (4:69); 'namazı dosdoğru kılın' (iqâme) ile yüzeysel benzerlik var, görülen meallerde lemma çakışması tespit edilemedi.",(),False)
k("E4B-090","meşru","","'tevellâ' 4:115'te 'yönel-' (nuvellihî mâ tevellâ: yöneldiğine yöneltmek), 4:80/4:89'da 'yüz çevir-': yön bağlamdan geliyor; 'nusli' → 'sok-' tek kullanım.")
k("E4B-091","meşru","","'veliyy/evliyâ' → 'dost' 4:75, 4:76, 4:89, 4:119'da tutarlı.")
k("E4B-092","meşru","","'na'am' → 'hayvan' (4:119), 'umenniye' → 'kuruntulara düşür-' 4:119/4:120 tutarlı; görülen meallerde çakışma yok.",(),False)
k("E4B-093","meşru","","'ecel' → 'süre' (4:77); görülen meallerde başka karşılık yok.",(),False)
k("E4B-094","meşru","","'qarye' → 'şehir' (4:75); görülen meallerde başka karşılık yok.",(),False)
k("E4B-095","meşru","","'yestexfûne' → 'gizlen-' 4:108'de iki kez tutarlı; başka çakışma görülmedi.",(),False)
keys=[o['anahtar'] for o in d]; assert set(keys)==set(c) and len(keys)==len(c)
for o in d:
  mm=M(o)
  for x in c[o['anahtar']]['degisiklik']:
    assert mm[x['ayet']].count(x['eski'])==1,x
json.dump(c,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'));print(len(r),len(d))
from collections import Counter;print(Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
