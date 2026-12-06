import json
g=json.load(open('girdi.json'))
M={x['anahtar']:x['mealler'] for x in g}
def m(gerekce,emin=True): return {"karar":"meşru","secim":"","gerekce":gerekce,"degisiklik":[],"emin":emin}
def b(secim,gerekce,d,emin=True,karar="birlestir"): return {"karar":karar,"secim":secim,"gerekce":gerekce,"degisiklik":[{"ayet":a,"eski":e,"yeni":y} for a,e,y in d],"emin":emin}
AM="Kayıt metni kesik; meallerde 'âmenû' (ve yu'minûna) bir yerde 'iman et-', bir yerde 'inan-' ile verilmiş (4:43, 4:59, 5:6 'Ey iman edenler'). Tek karşılık: 'iman et-'."
o={
"E4-121":b("Kitap (el-kitâb, belirli)","Kayıt kesik ('ûne' 1), ayet içi karşılıklar tutarlı. Belirli 'el-kitâb' 4:127'de 'Kitap'ta' iken 4:105'te 'kitabı' (küçük harf) — aynı gönderge, tek yazım.",[("4:105","sana kitabı","sana Kitab'ı")]),
"E4-122":b("dışında (mâ dûne zâlike)","4:116 ile 4:48 Arapçada birebir aynı ifade ('ve yağfiru mâ dûne zâlike'); 4:48 'bunun dışındakini', 4:116 'bundan başkasını'. Paralel ayette tek karşılık.",[("4:116","bundan başkasını","bunun dışındakini")]),
"E4-123":m("Kayıt kesik ('ûne' 22); 4:127-129 meallerinde aynı lemmaya farklı karşılık bulunmadı. (qist 'adaleti ayakta tut-' / 'adl 'adaletli davran-' ayrı lemmalar; ikisi de 'adalet' — ayrım için korpus genelinde karar gerekir.)",False),
"E4-124":m("Kayıt kesik ('ûne' 5); 4:105-111 meallerinde çakışma yok (4:105 düzeltmesi E4-121'de).",False),
"E4-125":b("iman et-",AM,[("4:94","Ey inananlar","Ey iman edenler")]),
"E4-126":b("iman et-",AM,[("4:76","İnananlar Allah yolunda","İman edenler Allah yolunda")]),
"E4-127":m("Sıralama notu ('li-meni'ttaqâ' öne); 'sakınan için' 4:128 'sakınırsanız' ile tutarlı. 4:76 değişikliği E4-126'da."),
"E4-128":m("Sıralama notu ('mutlaka edin-' sona); karşılık sorunu değil."),
"E4-129":m("Sıralama notu (fail öne, fiil sona); karşılık sorunu değil."),
"E4-130":m("Sıralama notu (fiil sona); karşılık sorunu değil. 4:116 değişikliği E4-122'de."),
"E4-131":b("iman et-",AM,[("4:71","Ey inananlar","Ey iman edenler")]),
"E4-132":m("Sıralama notu (mef'ûl öne) — meşru. Not: 'yüz çevir-' üç lemmaya verilmiş (sadde 4:61, a'raḍa 4:63/4:81/4:128, tevellâ 4:80); 'ayir' adayı ama korpus geneli seçimi görülmeden değişiklik önerilmedi.",False),
"E4-133":b("iman et-",AM,[("4:60","inandıklarını iddia","iman ettiklerini iddia")]),
"E4-134":m("''alâ' → '-da' (5:6 'yolculukta'), 4:43 ile aynı; bağlamsal ek karşılığı."),
"E4-135":b("iman et-",AM+" (Kayıttaki karşılıksız 've' tespit edilemedi.)",[("4:51","tâğûta inanıyorlar","tâğûta iman ediyorlar"),("4:51","inananlardan daha","iman edenlerden daha")]),
"E4-136":m("Edat '-a' ile verilmiş; 'hakkında'/'karşı' okunabilir — bağlamsal, okuru yanıltmıyor. 4:51 değişikliği E4-135'te."),
"E4-137":b("Elçi (er-resûl, belirli)","'ayak yolu' (ğâ'it, kinaye) 5:6 ile tutarlı — meşru. Ayrıca belirli 'er-resûl' 4:42'de 'elçiye' (küçük harf), diğer ayetlerde 'Elçi'ye' — tek yazım.",[("4:42","elçiye isyan","Elçi'ye isyan")]),
"E4-138":m("'-mayın' — 'meyledip … bırakmayın': nehiy bağlamsal karşılık."),
"E4-139":m("'etâ'a' → 'itaat et-' tutarlı (4:59, 4:64, 4:80); '-miş olur' bağlamsal."),
"E4-140":m("'fî enfusihim' → 'kendileri hakkında' ('içlerine' de okunabilir) bağlamsal; 'nefs' → 'kendi' meşru."),
}
for k,v in o.items():
  for d in v["degisiklik"]:
    t=M[k][d["ayet"]]; assert t.count(d["eski"])==1,(k,d)
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json')); assert set(r)==set(M) and len(r)==len(g)
from collections import Counter
print(len(r),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
