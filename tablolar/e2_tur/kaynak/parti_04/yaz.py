import json
d=json.load(open('girdi.json'))
K=[x['anahtar'] for x in d]
M=lambda i:d[i]['mealler']
def m(g,s=""): return {"karar":"meşru","secim":"","gerekce":g,"degisiklik":[],"emin":True}
irade=[{"ayet":"3:108","eski":"zulüm dilemez","yeni":"zulüm istemez"}]
irade_g="'dile-' projede şâe (meşîet) karşılığı (ör. 5:17 'dilediğini yaratır'); erâde'nin 3:108'de 'dile-' alması iki ayrı lemmayı (irade/meşîet) okura tek kavram gibi gösteriyor, erâde'nin baskın karşılığı 'iste-' (5:6, 5:91, 5:113, 2:185, 4:27...). Tek karşılık 'iste-'."
axz="axaza tek çekirdek 'el koy-/al-'; ceza/azap öznesiyle (7:94, 7:130, 8:52) ve fiziksel kavramada (7:150) 'yakala-', nesne alma/ahit-misak almada (5:70, 7:172, 7:169, 8:68) 'al-', edilgen 'alın-' (6:70, 8:70) bağlamdan geliyor; okur doğru anlamı alıyor."
axz2=axz+" Ayrı not: aynı 'bi-quvva' kalıbı 7:145'te 'kuvvetle al', 7:171 ve 2:93'te 'sıkıca tutun' — kalıp düzeyinde tekleştirme ayrıca düşünülebilir (lemma kararı değil)."
o={}
o[K[0]]=m("Aynı enfeqa fiili; 'infak et-' Türkçede aynı kökün yerleşik karşılığı ve okur 'harcamak' anlamını alıyor. Allah yolundaki/inananların verişinde 'infak et-' (8:3, 8:60), inkârcıların harcaması (8:36) ve 8:63'teki varsayımsal harcamada 'harca-' doğal. Karşılık farkı bağlam rengi; okur iki ayrı Arapça kavram sanmaz.")
o[K[1]]=m("nazara: görsel 'bak-' (7:143, 7:185, 7:198, 42:45, 50:6) ile 'hel yenzurûne illâ...' kalıbında 'bekle-' (7:53, 2:210, 6:158, 43:66, 47:18) yerleşik iki anlam; bağlam ayırıyor.")
o[K[2]]=m("nazara: görsel 'bak-' (7:143, 7:198, 42:45, 88:17) ile 'hel yenzurûne illâ...' kalıbında 'bekle-' (7:53, 2:210, 6:158, 43:66, 47:18) yerleşik iki anlam; bağlam ayırıyor.")
o[K[3]]=m("qâle: 'de-' ve 'söyle-' Türkçede eşanlamlı ve sözdizimsel tercih (doğrudan alıntı önünde 'de-', 'şeyi söylemek' nesneli yapıda 'söyle-'); okur farklı kavram sanmaz.")
o[K[4]]=m("ra'â: algısal 'gör-' ile 'e-ra'eytum/ e-ra'eyte' soru deyiminde 'haber ver-' (bana söyleyin) yerleşik deyim karşılığı; bağlam ayırıyor.")
o[K[5]]=m("ra'â: algısal 'gör-' ile 'e-ra'eytum/ e-ra'eyte' soru deyiminde 'haber ver-' yerleşik deyim karşılığı; bağlam ayırıyor.")
o[K[6]]={"karar":"birlestir","secim":"iste-","gerekce":irade_g,"degisiklik":irade,"emin":True}
o[K[7]]={"karar":"birlestir","secim":"iste-","gerekce":irade_g+" (3:108 değişikliği önceki anahtarla aynı; bir kez uygulanmalı.)","degisiklik":irade,"emin":True}
o[K[8]]=m("Kayıt 'bağlam karşılığı'; meal verilmemiş. esâbe isabet/eriştirme/musibet anlamları bağlama bağlı, değişiklik önerilmiyor.")
o[K[9]]=m("esâbe: 7:156 'azabımı dilediğime eriştiririm' (usîbu bihi) nesne-araç yapısında 'eriştir-', başka yerde 'isabet et-'/'musibete uğrat-' bağlamdan; aynı çekirdek 'ulaştır-/isabet et-' korunuyor.")
o[K[10]]=m("esâbe: 'isabet et-' (5:106, 64:11), 'dokun-' ve 'musibete uğrat-' hepsi 'gelip çatmak' çekirdeğinin bağlam karşılıkları; okur doğru anlamı alıyor.")
o[K[11]]={"karar":"birlestir","secim":"itaat et-","gerekce":"atâa 'itaat et-'; 6:116'da 'uy-' aynı ayetteki ittebea'nın ('zanna uyuyor') karşılığıyla çakışıyor, okur iki lemmayı tek kavram sanıyor. 68:10 ve 76:24'teki 'boyun eğ-' üçüncü bir karşılık; hepsi 'itaat et-'.","degisiklik":[
 {"ayet":"6:116","eski":"çoğuna uyarsan","yeni":"çoğuna itaat edersen"},
 {"ayet":"68:10","eski":"hiçbirine boyun eğme","yeni":"hiçbirine itaat etme"},
 {"ayet":"76:24","eski":"nanköre boyun eğme","yeni":"nanköre itaat etme"}],"emin":True}
o[K[12]]=m("evfâ: 'ölçü ve tartıyı tam yap-' (eksiksiz verme) ile 'ahdi/akitleri yerine getir-' aynı 'tam ifa et-' çekirdeğinin nesneye göre doğal karşılıkları; okur doğru anlamı alıyor.")
o[K[13]]=m("evrase: 'mirasçı kıl-/miras kıl-' (Allah öznesi, 40:53) ile 'miras bırak-' bakış açısı farkı; aynı kavram, okur ayrı kavram sanmaz.")
o[K[14]]=m("evvel: 'evvelki' (zaman) ile 7:143 'inananların öncüsü' (evvelü'l-mü'minîn) bağlamdan; meal bu anahtar için verilmediğinden değişiklik yok ('ilki' daha harfî bir alternatif olabilir).")
for i in (15,16,17,22,23): o[K[i]]=m(axz2)
for i in (18,19,20,21,24): o[K[i]]=m(axz if i!=24 else axz2)
# doğrula
for i,x in enumerate(d):
  for c in o[x['anahtar']]['degisiklik']:
    t=x['mealler'].get(c['ayet']); assert t and t.count(c['eski'])==1,(i,c)
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
from collections import Counter
print(len(K),len(set(K)),len(r),set(K)==set(r))
print(Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
