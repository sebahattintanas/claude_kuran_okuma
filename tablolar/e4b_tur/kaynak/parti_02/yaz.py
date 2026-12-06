import json
items=json.load(open('girdi.json'))
M=lambda s,g,e=True:{"karar":"meşru","secim":"","gerekce":g,"degisiklik":[],"emin":e}
o={
"E4B-020":M("", "4:59 'ruddû' 'götür-' bağlamsal (anlaşmazlığı Allah'a ve Elçi'ye havale); 4:83 'raddûhu' da 'götür-' — tutarlı, çakışma yok."),
"E4B-021":M("", "'tma'nentum' 'güvene kavuş-' korku/sefer bağlamına uygun (tek geçiş); 4:102 'kıldır-' (aqamta lahum = imamlık) ile 4:103 'dosdoğru kıl-' bağlamdan gelen ayrım."),
"E4B-022":M("", "'ulî'l-emr' deyiminde 'emir sahipleri' yerleşik; 4:83 de aynı. 47:33 'işlerinizi' 'a'mâl' karşılığı, 'emr' değil — çakışma yok."),
"E4B-023":M("", "4:83 'câ'ehum emrun' 'haber' bağlamsal (güvenlik/korku haberi); aynı ayetteki 'ulî'l-emr' 'emir sahipleri' deyim — okur için ayrı anlamlar doğru."),
"E4B-024":M("", "'yetehâkemû ile't-tâğût' 'başvur-' (hüküm için başvurma) anlamı doğru veriyor; tek geçiş, başka karşılıkla çakışma yok."),
"E4B-025":M("", "'kifl' 'yük' — aynı ayetteki 'nasîb' 'pay' ile ayrı lemma ayrı karşılık zaten; 'pay' seçilirse iki lemma birleşir. Mevcut hâl doğru."),
"E4B-026":M("", "'vaqa'a ecruhû 'ale'llâh' — 'ödülü Allah'a düşmüştür' Türkçede 'Allah'a ait/üzerine sabit olmuştur' anlamını veriyor; başka karşılıkla çakışma yok."),
"E4B-027":{"karar":"ayir","secim":"tasaddaqa → 'sadaka olarak bırak-'; ğafara → 'bağışla-'",
  "gerekce":"4:92 'yessaddaqû' (s-d-q, diyeti sadaka sayıp bırakma) 'bağışla-' ile verilmiş; 'bağışla-' projede 'ğafara/ğafûr' (4:99, 4:116) karşılığı — okur günah bağışlamasıyla karıştırabilir.",
  "degisiklik":[{"ayet":"4:92","eski":"meğer ki bağışlasınlar","yeni":"meğer ki sadaka olarak bıraksınlar"}],"emin":True},
"E4B-028":{"karar":"ayir","secim":"aslâ (s-l-y) → 'ateşte yak-'; adxala → 'sok-'",
  "gerekce":"4:56 'nuslîhim nâran' 'sok-' ile verilmiş; 'sok-' 4:122'de 'nudxiluhum' (cennetlere sok-) karşılığı. s-l-y ateşte yanma/kavrulma; ayrı lemma ayrı karşılık. Diğer s-l-y ayetlerinin (ör. 4:10, 4:30) meali görülmedi, onlar da aynı şekilde güncellenmeli.",
  "degisiklik":[{"ayet":"4:56","eski":"bir ateşe sokacağız","yeni":"bir ateşte yakacağız"}],"emin":False},
"E4B-029":M("", "'darabtum fî sebîli'llâh' 'sefere çık-' bağlamsal deyim; 4:101 'darabtum fi'l-ard' de 'sefere çık-' — tutarlı."),
"E4B-030":M("", "4:98 'lâ yehtedûne sebîlâ' fiziksel çıkış yolu ('bir yol bulamayan'); hidâyet 'doğru yola ilet-' (geçişli) ile ayrı yapı — bağlamdan gelen karşılık."),
"E4B-031":M("", "'ulî'd-darar' 'engel sahibi' (özür/engellilik) bağlamda doğru anlam; 'zarar' burada yanıltıcı olurdu."),
"E4B-032":M("", "'ğayra musma'in' kasıtlı çift anlamlı söz; 'dinletilmeyesice' bu iki yönlülüğü koruyor. Lemma çakışması yok."),
"E4B-033":M("", "4:85 'şefâ'a' insanlar arası iyi/kötü aracılık; 'kötü bir şefaat' Türkçede terim olarak yanıltıcı — 'aracılık' bağlamdan gelen meşru karşılık."),
"E4B-034":M("", "4:69 'şuhedâ' 'şahit' — önceki tur tanık→şahit birliğine uygun; 'şehit' ancak bir yorum, karşılık değiştirilmez."),
"E4B-035":M("", "'el-câri'l-cunub' 'uzak komşu' (yan/yabancı tarafta olan) ve 'es-sâhibi bi'l-cenb' 'yanınızdaki arkadaş' — kök anlamı 'yan, taraf' her iki bağlamda doğru yansıyor."),
"E4B-036":M("", "'murâğam' tek geçiş; 'gidecek yer' bağlamda (hicret edilecek yer) doğru anlam; çakışma yok."),
"E4B-037":M("", "4:72 'lem ekun ma'ahum şehîdâ' — olayda hazır bulunma; 'şahit' (tanıklık) karşılığı yerine 'hazır bulun-' bağlamsal ve okura doğru anlam veriyor."),
"E4B-038":M("", "'min dûni' deyiminde 'bırak-' / tek 'dûn' 'başka' bağlamsal; 'qîl' ve 'qavl' aynı kök, ikisi de 'söz' anlamında; 'veliyy'/'xalîl' zaten ayrı. Birleştirme/ayırma gerektiren çakışma yok."),
}
# check eski matches
mm={x['anahtar']:x['mealler'] for x in items}
for k,v in o.items():
  for d in v['degisiklik']:
    t=mm[k][d['ayet']]; assert t.count(d['eski'])==1,(k,d)
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
print(len(items),len(r),set(x['anahtar'] for x in items)==set(r))
from collections import Counter;print(Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
