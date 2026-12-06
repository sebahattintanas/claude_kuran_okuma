import json
g=json.load(open('girdi.json'))
M={}
for x in g: M.update(x['mealler'])
def m(g_): return {"karar":"meşru","secim":"","gerekce":g_,"degisiklik":[],"emin":True}
o={}
o["E4-021"]=m("ṭabaʿa: 16:108 'mühürle-', 4:155 'mühür vur-'; ikisi de 'mühür' kavramı, okur tek kavram görür.")
o["E4-022"]=m("lâ yuẓlamûn: 'haksızlığa uğramazlar' / 'haksızlık edilmez' / 'haksızlığa uğratılmazlar' aynı 'haksızlık' kelimesiyle, kip farkı bağlamdan. fetîl 'kıl', naqîr 'çekirdek oyuğu' ayrımı da tutarlı.")
o["E4-023"]=m("qaddamat aydîhim 4:62 ve 28:47'de aynı deyimle 'kendi elleriyle yaptıkları'; tutarlı, deyimsel karşılık.")
o["E4-024"]={"karar":"birlestir","secim":"arındırılmış (azwâj muṭahhara)","gerekce":"Aynı kalıp 2:25'te 'arındırılmış eşler', 4:57'de 'temizlenmiş eşler'; formül tek karşılıkla verilmeli.","degisiklik":[{"ayet":"4:57","eski":"temizlenmiş eşler","yeni":"arındırılmış eşler"}],"emin":True}
o["E4-025"]=m("qawl → 'de-' (demeleri) mastar yapısında doğal; ğulf 'perdeli' tutarlı.")
o["E4-026"]=m("ar-râsiḫûna fi'l-ʿilm → 'ilimde derinleşenler' yerleşik terim; karşılaştırılacak çakışan meal yok.")
o["E4-027"]={"karar":"birlestir","secim":"ödül (ajr)","gerekce":"ajr ʿaẓîm 4:67, 4:74, 4:95, 48:10'da 'büyük ödül', 4:162'de 'büyük bir ecir'; okur iki kavram sanabilir.","degisiklik":[{"ayet":"4:162","eski":"büyük bir ecir","yeni":"büyük bir ödül"}],"emin":True}
o["E4-028"]=m("kuffû aydiyakum → 'ellerinizi çekin' deyimsel; kaff bağlama göre 'çek-'/'durdur-' meşru.")
o["E4-029"]=m("4:138-141 bağlama göre karşılıklar (müjdele ironik, awliyâ 'dost edin-', sabîl 'yol') okura doğru anlam veriyor.")
o["E4-030"]=m("wa antum ḥurum: ḥâl vâvı 'iken' ile verilmiş; bağlamsal edat karşılığı.")
o["E4-031"]=m("5:3 sayım vâvı 've' / virgül; edat karşılığı bağlamsal.")
o["E4-032"]={"karar":"meşru","secim":"","gerekce":"4:61-64 edat/lemma farkları bağlamsal. Not: ṣadda (4:61) ve aʿraḍa (4:63) ikisi de 'yüz çevir'; ayrım istenirse aʿraḍa için 'aldırma' düşünülebilir, şimdilik değişiklik yok.","degisiklik":[],"emin":False}
o["E4-033"]=m("4:122-126: walî 'dost' / ḫalîl 'candan dost' ayrımı korunmuş; ṣâliḥât 'iyi işler' / muḥsin 'iyilik eden' ayrı; 'inanıp' / 'mü'min olarak' biçim farkı.")
o["E4-034"]=m("4:33-35: qânitât 'gönülden itaat eden' / aṭâʿa 'itaat et-' 'gönülden' ile ayrışıyor; waʿaẓa 'öğüt ver', ḫâfa 'kork-' tutarlı.")
o["E4-035"]=m("ṣadda ʿanhu 4:55 'ondan yüz çevirdi'; 4:61 ile tutarlı, 'alıkoy-' okuması da mümkün ama mevcut karşılık doğru anlam veriyor.")
o["E4-036"]=m("lâ yajidû fî anfusihim ḥarajan → 'sıkıntı duymadan' Türkçe deyim gereği; diğer yerlerde wajada 'bul-'.")
o["E4-037"]={"karar":"ayir","secim":"addâ → 'edâ et-'; aslama/sallama → 'teslim'","gerekce":"4:58 'teslim etmenizi' (addâ) 4:65 'teslim ol-' (sallama) ve 4:125 'Allah'a teslim eden' (aslama) ile aynı kelimeye düşüyor; islâm kökü çağrışımı ayrılmalı.","degisiklik":[{"ayet":"4:58","eski":"ehline teslim etmenizi","yeni":"ehline edâ etmenizi"}],"emin":False}
o["E4-038"]=m("lâ yastawî → 'bir olmaz' doğal ve doğru. (Kapsam dışı not: 4:94 'Ey inananlar' / 4:59, 5:1 'Ey iman edenler' ayrı ele alınmalı.)")
o["E4-039"]={"karar":"ayir","secim":"fatana → 'fitneye düşür-'; sû'/sayyi'a → 'kötülük'","gerekce":"4:101 'an yaftinakum' 'kötülük etmesinden' verilmiş; 'kötülük' 4:79, 4:123'te sayyi'a/sû' karşılığı, fitne kavramı kayboluyor.","degisiklik":[{"ayet":"4:101","eski":"size kötülük etmesinden","yeni":"sizi fitneye düşürmesinden"}],"emin":True}
o["E4-040"]=m("radda ilâ → 4:59 ve 4:83'te aynı 'götür-' ile tutarlı; 'geri döndür-' gerekmez.")
for k,v in o.items():
    for d in v["degisiklik"]:
        assert M[d["ayet"]].count(d["eski"])==1,(k,d)
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
c=json.load(open('cikti.json'))
assert set(c)=={x['anahtar'] for x in g} and len(c)==len(g)
from collections import Counter
print(len(c),Counter(v['karar'] for v in c.values()),sum(len(v['degisiklik']) for v in c.values()),sum(not v['emin'] for v in c.values()))
