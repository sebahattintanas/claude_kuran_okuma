import json
P='/home/claude/e2_tur/parti_10/'
g=json.load(open(P+'girdi.json'))
M=lambda k:{"karar":"meşru","secim":"","gerekce":k,"degisiklik":[],"emin":True}
o={}
o["'zeyyene' / 'zeyyennâ' / 'zuyyine'"]={"karar":"birlestir","secim":"süslü göster-",
 "gerekce":"zeyyene li- hep 'çekici/güzel göstermek' anlamında; 'süsle-' okura gerçek süsleme (bezeme) gibi ayrı kavram düşündürür. Çoğunluk karşılığı 'süslü göster-'.",
 "degisiklik":[{"ayet":"6:108","eski":"amelini süsledik","yeni":"amelini süslü gösterdik"},
  {"ayet":"2:212","eski":"dünya hayatı süslendi","yeni":"dünya hayatı süslü gösterildi"},
  {"ayet":"3:14","eski":"sevgi süslendi","yeni":"sevgi süslü gösterildi"}],"emin":True}
o["'zikrâ'"]={"karar":"birlestir","secim":"hatırlatma (6:68 'hatırladıktan sonra' gibi fiilimsi bağlamda 'hatırlama' meşru)",
 "gerekce":"'hatırlama'/'hatırlatma' ayrımı bağlamdan (meşru). Ancak aynı 'zikrâ' 38:43, 40:54, 77:5'te 'öğüt' verilmiş; 'öğüt' mev'ize karşılığıyla karışır, okur ayrı kavram sanar. 2:200 'zikr' (anış) bu lemma değil, dokunulmadı.",
 "degisiklik":[{"ayet":"38:43","eski":"bir öğüt olarak","yeni":"bir hatırlatma olarak"},
  {"ayet":"40:54","eski":"bir öğüt olarak","yeni":"bir hatırlatma olarak"},
  {"ayet":"77:5","eski":"öğüt bırakanlara","yeni":"hatırlatma bırakanlara"}],"emin":False}
o["'zkur' / 'zkurû'"]=M("Allah'ı anma emri 'an-', nimet/geçmişi hatırlama emri 'hatırla-'; nesneye göre bağlam karşılığı.")
o["'zkuru' / 'zkurû' / 'zukira'"]=M("8:2 edilgen 'anıl-', 8:26 geçmişi 'hatırla-', 8:45 Allah'ı 'an-'; her biri bağlama doğru.")
o["'zkurû'"]=M("Anma (Allah'ı) / hatırlama (nimet, geçmiş olay) nesneye bağlı bağlam karşılığı.")
o["'zkurû' / 'zukira'"]=M("8:2 'anıl-' (Allah'ın adı anılması), 8:26 'hatırla-' (geçmiş durum); bağlam karşılığı.")
o["'âbâ''"]=M("Soy/gelenek bağlamında 'ata', miras ve aile bağlamında 'baba'; Türkçede doğru ayrım.")
o["'âmentum' / 'âmenû'"]={"karar":"birlestir","secim":"iman et-",
 "gerekce":"Aynı hitap ('yâ eyyuhellezîne âmenû') 8:15/8:45'te 'Ey iman edenler', 8:20/4:59/47:33'te 'Ey inananlar'; okur iki ayrı topluluk/kavram sanabilir. Değişiklik 4:59 ve 47:33'e de uygulanınca 8:20 alıntı bayt eşliği korunur. 'âmenû' anahtarı aynı değişiklikleri paylaşır (orada tekrar yazılmadı, çift uygulama olmasın).",
 "degisiklik":[{"ayet":"8:20","eski":"Ey inananlar!","yeni":"Ey iman edenler!"},
  {"ayet":"47:33","eski":"Ey inananlar!","yeni":"Ey iman edenler!"},
  {"ayet":"4:59","eski":"Ey inananlar,","yeni":"Ey iman edenler,"},
  {"ayet":"4:59","eski":"gününe inanıyorsanız","yeni":"gününe iman ediyorsanız"}],"emin":True}
o["'âmenû'"]={"karar":"birlestir","secim":"iman et-",
 "gerekce":"'âmentum' / 'âmenû' anahtarıyla aynı çakışma; değişiklikler (8:20, 47:33, 4:59) orada listelendi, çift uygulanmasın diye burada boş.",
 "degisiklik":[],"emin":True}
o["'âxar'"]=M("'başka' (5:106-107 başka iki kişi) ile 'öteki' (karşıtlı ikili) bağlam karşılığı.")
o["'âxir'"]={"karar":"birlestir","secim":"ahiret (yazım birliği); 'sonraki' kuşak anlamında meşru",
 "gerekce":"'ahiret'/'âhiret' aynı kelimenin iki yazımı; tek yazıma indirilmeli (girdideki meallerde çoğunluk 'ahiret': 4:59, 6:150). 5:114 'sonrakilerimiz' kuşak anlamı, doğru.",
 "degisiklik":[{"ayet":"2:200","eski":"âhirette","yeni":"ahirette"}],"emin":True}
o["'ğayr'"]=M("'başka' / 'olmaksızın' / '-sız' / 'olmayan' / 'haksız' — ğayr'ın edat ve sıfat işlevleri; 5:106 'sizden olmayan' doğru.")
o["'ğıll'"]=M("Tekil ğıll 'kin' (7:43), çoğul ağlâl 'zincir' (7:157); anlamlar gerçekten ayrı, ayrım doğru.")
o["'şehidnâ' / 'şehidû'"]={"karar":"birlestir","secim":"şahitlik et-",
 "gerekce":"Aynı fiil 6:130'da 'şahitlik ettik', 7:172'de 'şahit olduk'; 'şahit ol-' Türkçede 'görmek, tanık olmak' da anlatır, ikrar/tanıklık anlamı 'şahitlik et-' ile net. 4:15'teki 'tanık/tanıklık' aynı kökün ikinci karşılığı, 'şahit' ile birleştirildi.",
 "degisiklik":[{"ayet":"7:172","eski":"Evet, şahit olduk.","yeni":"Evet, şahitlik ettik."},
  {"ayet":"4:15","eski":"dört tanık getirin","yeni":"dört şahit getirin"},
  {"ayet":"4:15","eski":"Tanıklık ederlerse","yeni":"Şahitlik ederlerse"}],"emin":True}
o["'şehâde'"]=M("'ğayb ve şehâde' karşıtlığında 'görünen', tanıklık bağlamında 'şahitlik'; anlam farkı gerçek.")
o["'şehîd'"]={"karar":"birlestir","secim":"şahit",
 "gerekce":"Aynı 'şehîd' 5:117'de 'şahit', 50:21 ve 85:9'da 'tanık'; aynı sıfat (85:9 ile 5:117 'her şeye şahit/tanık' birebir aynı ifade) iki kelimeyle verilmiş.",
 "degisiklik":[{"ayet":"50:21","eski":"bir tanıkla","yeni":"bir şahitle"},
  {"ayet":"85:9","eski":"her şeye tanıktır","yeni":"her şeye şahittir"}],"emin":True}
o["'şî'a'"]=M("İsim 'bölük' (6:159), hâl 'gruplar hâlinde' (6:65); sözdizimsel bağlam karşılığı.")
o["bırak- — 'elqâ' / 'terake'"]={"karar":"ayir","secim":"terake → 'bırak-'; elqâ → 'at-' / 'bırak-' yerine bağlamda 'sun-' (selam/barış), 'ilet-' (kelime)",
 "gerekce":"terake miras bırakma/geride bırakma (4:11, 4:12, 4:176, 2:180, 2:248 doğru). elqâ 'atmak, yöneltmek' anlamlı ayrı lemma; 'bırak-' ile verilince terake ile karışır. elqâ'lı ayetlerin meali girdide yok, değişiklik yazılmadı.",
 "degisiklik":[],"emin":False}
o["erkek — 'ricâl' / 'zeker'"]=M("ricâl/nisâ 'erkekler/kadınlar', zeker/unsâ 'erkek/dişi' çiftleriyle karşıtı zaten ayırt ediyor; Türkçede 'erkek' ikisi için de doğal, ayrı karşılık zorlama olur.")
o["göster- — 'erâ' / 'hedâ'"]=M("hedâ bileşik 'yol göster-' (7:30), erâ yalın 'göster-'; bileşik biçim ayrımı zaten koruyor.")
o["iste- — 'erâde' / 'se'ele'"]=M("erâde 'iste-' (dilemek), se'ele talep anlamında '-dan iste-', soru anlamında 'sor-' (70:1); Türkçe 'iste-' çatı/ekle ayrışıyor, okuru yanıltmıyor.")
o["söyle- / de- — 'qavl' masdarı"]=M("'söyle-' ve 'de-' Türkçede aynı fiilin sözdizimsel varyantları (alıntı öncesi 'de-', nesneli 'söyle-'); ayrı kavram algısı doğurmaz.")
o["söz — 'qavl' / 'hadîs'"]={"karar":"meşru","secim":"",
 "gerekce":"hadîs 'söz/haber' ile qavl 'söz' çoğu bağlamda örtüşüyor; ayrı karşılık (ör. 'haber') bazı ayetlerde zorlama olur. Meal görülmedi; ayırma ihtiyacı tam okumada yeniden değerlendirilmeli.",
 "degisiklik":[],"emin":False}
o["yol — 'sebîl' / 'tarîq' / 'sırât'"]={"karar":"ayir","secim":"sebîl → 'yol'; sırât → 'sırat' (mustakîm ile 'dosdoğru sırat'); tarîq → 'yol' (seyrek, sebîl ile anlamca eş)",
 "gerekce":"sırât Kur'an'da terimleşmiş ana yol kavramı; sebîl ile aynı 'yol' kelimesi bu ayrımı siler (talimattaki örnek). tarîq ile sebîl arasında anlam farkı küçük. Girdide meal yok, değişiklik yazılmadı.",
 "degisiklik":[],"emin":False}
# dogrulama
G={x['anahtar']:x for x in g}
assert set(o)==set(G) and len(o)==len(g), (set(G)-set(o), set(o)-set(G))
for k,v in o.items():
  for d in v['degisiklik']:
    m=G[k]['mealler'].get(d['ayet']) or next((x['mealler'][d['ayet']] for x in g if d['ayet'] in x['mealler']),None)
    assert m and m.count(d['eski'])==1,(k,d)
json.dump(o,open(P+'cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open(P+'cikti.json'))
from collections import Counter
print(len(g),len(r),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
