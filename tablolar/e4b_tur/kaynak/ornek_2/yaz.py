import json
M="meşru"
def m(g,emin=True): return {"karar":M,"secim":"","gerekce":g,"degisiklik":[],"emin":emin}
o={
"E4B-020":m("'ruddû' 4:59'da 'götür-'; aynı lemma 4:83'te de 'götür-' — tutarlı. 'geri çevir-/döndür-' yalnız alternatif okuma, iki ayetli karşılık çakışması yok."),
"E4B-021":m("'tma'nentum' 'güvene kavuş-' (savaş sonrası güvenlik bağlamı) bağlama uygun; 'huzura er-' alternatifi. 4:103 meali görülmedi, başka ayetlerdeki itmi'nân karşılıkları kontrol edilemedi.",False),
"E4B-022":m("4:59 'ulî'l-emr' sabit deyim olarak 'emir sahipleri'; 4:83 'emr' 'haber' bağlamsal (E4B-023). 'iş' okuması deyimi bozar."),
"E4B-023":m("4:83 'emrun mine'l-emn' = güvenlikle ilgili bir mesele/haber; 'haber' bağlamdan geliyor. Aynı ayette 'emir sahipleri' deyimi ayrı anlam — okuru yanıltmaz."),
"E4B-024":m("'yetehâkemû ile't-tâğût' 4:60'ta 'başvur-' (hüküm için başvurmak) bağlamsal açılım, tek ayette tek karşılık; çakışma yok. Not: 2:256 mealindeki 'inanırsa' önceki inan- → iman et- birleştirmesinin kalıntısı (bu maddenin kapsamı dışı)."),
"E4B-025":m("4:85'te 'nasîb' 'pay', 'kifl' 'yük' — iki ayrı lemma iki ayrı karşılıkla; 'kifl'e 'pay' vermek ayrımı silerdi. Mevcut hâl doğru."),
"E4B-026":m("'vaqa'a ecruhû 'ale'llâh' → 'ödülü Allah'a düşmüştür' Türkçede 'üzerine düşen yükümlülük' deyimiyle anlamı doğru veriyor; çakışma yok."),
"E4B-027":{"karar":"ayir","secim":"'tasadduq' (yessaddaqû) → 'sadaka olarak bırak-'; 'ğafr' → 'bağışla-' kalır",
  "gerekce":"'bağışla-' projede 'ğafr' (Allah'ın bağışlaması; 4:99, 4:116) karşılığı; 4:92'de 'yessaddaqû' da 'bağışla-' verilmiş — okur diyetten vazgeçmeyi mağfiretle karıştırabilir, sadaka kökü de kaybolur.",
  "degisiklik":[{"ayet":"4:92","eski":"meğer ki bağışlasınlar","yeni":"meğer ki sadaka olarak bıraksınlar"}],"emin":True},
"E4B-028":m("'nuslî' 4:56'da 'sok-' (ateşe sokmak) tek ayette tek karşılık; 'yasla-/yak-' alternatif. Çakışma yok."),
"E4B-029":m("'darabtum' 4:94 'Allah yolunda sefere çık-' ve 4:101 'yeryüzünde sefere çık-' tutarlı; 'yeryüzünde yol al-' yalnız alternatif."),
"E4B-030":m("4:98 'lâ yehtedûne sebîlâ' fiziksel çıkış yolu: 'bir yol bulamayan' bağlamsal. Manevi hidâyet (doğru yola ilet-) birleştirmesiyle çelişmez; 'doğru yolu bul-' burada yanlış anlam verirdi."),
"E4B-031":m("4:95 'ulî'd-darar' = özür/engel sahipleri; 'engel' bağlamsal ve doğru, 'zarar' okuru yanıltır. 'yestevî' 'bir ol-' de anlamı veriyor."),
"E4B-032":m("'ğayra musma'in' 'dinletilmeyesice' iki yönlü anlamı (beddua/alay) koruyor; tek ayet, çakışma yok. Not: 2:104 'Ey inananlar' inan- → iman et- kalıntısı (kapsam dışı)."),
"E4B-033":m("4:85'te dünyevi aracılık bağlamı: 'aracılık yap-' bağlamsal. Başka ayetlerdeki (ahiret) 'şefaat' karşılıkları girdide görülmediğinden birleştirme/ayrım kesinleştirilemedi.",False),
"E4B-034":m("4:69 'şuhedâ' 'şahitler' — önceki tanık → şahit birleştirmesiyle uyumlu; 'şehit' yorum katar. Değişiklik yok."),
"E4B-035":m("Aynı kök (جنب) 4:36'da 'el-câri'l-cunub' 'uzak komşu', 'bi'l-cenb' 'yanınızdaki' — farklı türev ve deyimler, karşılıklar bağlamdan geliyor. Not: 4:38-39 'son gün' / 4:59 'ahiret günü' (el-yevmu'l-âxir) ve 'inan-' kalıntıları ayrı madde konusu."),
"E4B-036":m("'murâğam' 4:100'de tek geçiş, 'gidecek yer' bağlamsal açılım; çakışma yok."),
"E4B-037":m("4:72 'lem ekun ma'ahum şehîdâ' = orada bulunmamak; 'hazır bulun-' bağlamsal. 4:69 ad 'şahit' ile farklı kullanım (varlık/hazır olma), okuru yanıltmaz."),
"E4B-038":m("4:123 'lâ' 'de değildir' olarak 'leyse' olumsuzluğunu sürdürüyor (edat, meal karşılığı birliği sorunu değil); 'dûn' 'başka' / 'min dûni' 'bırak-' deyimsel. Not: 4:122 'İnanıp' inan- → iman et- kalıntısı (kapsam dışı)."),
}
g=json.load(open('girdi.json'))
keys=[x['anahtar'] for x in g]
assert set(keys)==set(o) and len(keys)==len(o)
for x in g:
  for d in o[x['anahtar']]['degisiklik']:
    assert x['mealler'][d['ayet']].count(d['eski'])==1
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
from collections import Counter
print(len(keys),len(r),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
