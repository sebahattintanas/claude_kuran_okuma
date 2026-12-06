import json
G=json.load(open('girdi.json'))
M=lambda k,s,g,d=None,e=True:{"karar":k,"secim":s,"gerekce":g,"degisiklik":d or [],"emin":e}
o={
"E4-001":M("meşru","","Harf-i cerler ('alâ/bi/ilâ) fiilin istediği Türkçe hal ekiyle konumuna göre verilmiş; edatın bağlama göre farklı ek alması meşru."),
"E4-002":M("birlestir","bilgi","'ilm' iki ayette aynı anlam (bilgi); 'bilgi'/'ilim' eşanlamlı ama okur ayrı kavram sanabilir. Tek karşılık 'bilgi'.",
  [{"ayet":"4:162","eski":"ilimde derinleşenler","yeni":"bilgide derinleşenler"}]),
"E4-003":M("meşru","","'ibtiğâ' düşman topluluk bağlamında takip/peşine düşme anlamında; 'izle-' bağlamdan geliyor, 'ara-' burada yanıltır."),
"E4-004":M("meşru","","'axz' özne/nesneye göre: yıldırımın 'yakalaması' ile ahit/ribâ 'almak' Türkçede ayrı fiil ister; anlam doğru."),
"E4-005":M("meşru","","'cemî'' 4:139'da izzetin tamamı (bütünüyle), 4:140'ta toplananların hepsi (hep birlikte); bağlamsal zarf seçimi."),
"E4-006":M("birlestir","ödül","Aynı 'ecr' (ecran azîmâ) kalıbı 4:74/48:10'da 'ödül', 4:162'de 'ecir'; okur iki ayrı kavram sanabilir. Çoğunluk ve Türkçe karşılık 'ödül'.",
  [{"ayet":"4:162","eski":"büyük bir ecir","yeni":"büyük bir ödül"}]),
"E4-007":M("meşru","","Kayıt 'li' ve 'men'in blokta bulunmadığını söylüyor; çakışma yok, karar gerektiren karşılık farkı yok."),
"E4-008":M("meşru","","'ma'a' 4:69'da tek karşılık 'birlikte'; çakışma yok."),
"E4-009":M("meşru","","Kayıt metni kesik; 'kâne'nin 'ol-' yerine bağlama göre ('bulun-', ek-fiil) verilmesi ve 'fî'nin konumuna göre ek alması talimattaki meşru örnekle uyumlu. Lemma tam teyit edilemedi.",e=False),
"E4-010":M("meşru","","'qavl' isim olarak 'söz'; mastar-fiil olarak doğrudan alıntı öncesi 'de-', isim nesneyle ('iftira') 'söyle-'. Türkçe sözdizimi gereği; anlam tek."),
"E4-011":M("meşru","","E4-010 ile aynı çakışma (4:157 'demeleri' de doğrudan alıntı); aynı gerekçe, değişiklik yok."),
"E4-012":M("meşru","","'el-cehr bi's-sû'i mine'l-qavl' Türkçede sıfat okumasıyla 'kötü söz'; 4:149'da bağımsız isim 'kötülük'. Aynı kavram, dilbilgisel uyarlama."),
"E4-013":M("meşru","","Mef'ûl-i mutlak (teklîmen) pekiştirme işlevi 'gerçekten' ile karşılanmış; yerleşik çeviri tekniği."),
"E4-014":M("meşru","","4:103 'kitâben mevkûten': 'kitâb' burada yazılı/farz kılınmış hüküm; 'farz' bağlamsal anlamı doğru veriyor."),
"E4-015":M("birlestir","iman et-","Aynı 'âmene' fiili 'inan-' ve 'iman et-' ile verilmiş (talimattaki birlestir örneği). Tek karşılık 'iman et-'.",
  [{"ayet":"4:51","eski":"tâğûta inanıyorlar","yeni":"tâğûta iman ediyorlar"},
   {"ayet":"4:51","eski":"inananlardan","yeni":"iman edenlerden"},
   {"ayet":"4:55","eski":"ona inandı","yeni":"ona iman etti"},
   {"ayet":"4:60","eski":"inandıklarını iddia","yeni":"iman ettiklerini iddia"}]),
"E4-016":M("meşru","","Kayıt metni kesik, hangi lemmanın iki karşılık aldığı belirlenemiyor; değişiklik önerilmedi.",e=False),
"E4-017":M("meşru","","Kayıt metni kesik, hangi edat/lemma olduğu belirlenemiyor; değişiklik önerilmedi.",e=False),
"E4-018":M("meşru","","Kayıt metni kesik, lemma belirlenemiyor; değişiklik önerilmedi.",e=False),
"E4-019":M("meşru","","Kayıt metni kesik, lemma belirlenemiyor; değişiklik önerilmedi.",e=False),
"E4-020":M("meşru","","'-dır/-dir' aynı ek-fiilin ünlü uyumu varyantı (kâne + sıfat kalıbı); karşılık farkı değil."),
}
ml={}
for x in G: ml[x["anahtar"]]=x["mealler"]
allm={}
for v in ml.values(): allm.update(v)
for k,v in o.items():
  for d in v["degisiklik"]:
    t=allm[d["ayet"]]; assert t.count(d["eski"])==1,(k,d)
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
print(len(r),len(G),set(r)==set(ml))
from collections import Counter
print(Counter(v["karar"] for v in r.values()),sum(len(v["degisiklik"]) for v in r.values()),sum(not v["emin"] for v in r.values()))
