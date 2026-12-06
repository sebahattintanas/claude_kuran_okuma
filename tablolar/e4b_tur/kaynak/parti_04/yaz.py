import json
d=json.load(open('girdi.json'))
M=lambda g,e=True,s="",dg=None,k="meşru":{"karar":k,"secim":s,"gerekce":g,"degisiklik":dg or [],"emin":e}
o={
"E4B-058":M("İşaretli seçim 'iddia et-' (yez'umûne) tek geçiş; 'te'vîl' 17:35 ile tutarlı ('sonuç bakımından'), 'âmenû' mealde zaten 'iman et-'. Bağlamda iki karşılık çakışması görünmüyor.",False),
"E4B-059":M("İşaretli seçim 'iyilik' (ma'rûf), 4:114. Bağlamda bu lemmanın ikinci karşılığı görünmüyor. Not: 4:128'de 'iyilik et-' ihsân için de kullanılmış; ma'rûf/ihsân ayrımı tam derlem görülerek değerlendirilmeli.",False),
"E4B-060":M("İşaretli seçim 'geçimsizlik' (nuşûz), 4:128; 'ev' tutarlı biçimde 'ya da'. Bağlamda çakışma görünmüyor (4:34 nuşûz meali girdide yok).",False),
"E4B-061":M("'kâne bikum ezâ' → 'eziyet görürseniz': 'kâne'nin bağlama bağlı açılımı (talimattaki 'kâne' örneği gibi); okura doğru anlam veriyor."),
"E4B-062":M("İşaretli seçim 'saldırarak' (ta'n) tek geçiş; çakışma görünmüyor. Not: aynı ayette 'saptır-' tahrîf (yuharrifûne) için, 4:88/4:119'da idlâl için kullanılıyor — ayrı bir 'ayir' maddesi olarak tam okumada bakılmalı.",False),
"E4B-063":M("'savaş-' yalnız qâtele (III. bab) için, qatl 'öldür-' ile ayrılmış (4:74 'savaşır da öldürülür'); doğru ayrım. Not: fevz fiili 33:71'de 'ulaş-', 4:73'te 'er-' görünüyor; 4:73 meali girdide yok."),
"E4B-064":M("İşaretli 'daral-' (hasirat) tek geçiş. Aynı ayetteki 'ev' → 'ya da' / 'veya' farkı iç içe seçenekleri (üst düzey 'ya da', iç düzey 'veya') ayırıyor; okur için anlamı netleştiriyor."),
"E4B-065":M("'hainlik et-' (yextânûne) ve 'çok hain' (xavvân) aynı kökten, tutarlı; mübalağa kalıbı 'çok' ile verilmiş."),
"E4B-066":M("'kuruntulara düşür-' (umenniye) 4:119 ve 4:120'de aynı; tutarlı."),
"E4B-067":M("İşaretli 'canını al-' (teveffâ) bu ayette tek; başka geçişlerin meali girdide yok, çakışma görünmüyor.",False),
"E4B-068":M("'tersine çevir-' (erkese, 4:88) ile 4:91 'tersine çevrilirler' (urkisû) aynı kök, aynı karşılık; tutarlı."),
"E4B-069":M("elqâ: 4:171'de kelimenin Meryem'e 'bırak-'ılması, 4:90/4:91/4:94'te barış/selam 'sun-'ulması; nesneye bağlı meşru ayrım."),
"E4B-070":M("tevellâ: 4:115'te 'mâ tevellâ' → 'yöneldiği' (nuvellihi ile eş kök 'yönelt-'), 4:89'da tek başına 'yüz çevir-'; yön bağlamdan geliyor. 'sok-' (nusli) tek seçim."),
"E4B-071":M("reddû 4:59 ve 4:83'te 'götür-' ile tutarlı; 'geri döndür-' alternatifi gereksiz. 'sonuç çıkar-' tek geçiş."),
"E4B-072":M("'sun-' (elqav) 4:90 ve 4:91'de aynı ('barış sunarlarsa' / 'barış sunmaz'); tutarlı."),
"E4B-073":M("Bağlamda 4:84 'İnananları teşvik et' — mu'min 'inanan' olarak verilmiş; mealde başka yerlerde 'mü'min' (4:94, 4:103, 4:115) ve önceki tur inan- → iman et-. Tek karşılık 'mü'min'. 4:84 meali girdide yok; değişiklik yazılmadı — mealde hâlâ 'İnananları' varsa 'Mü'minleri' yapılmalı. ('durdur-'/'çek-' kaff farkı nesneye bağlı, meşru.)",True,"mü'min",None,"birlestir"),
"E4B-074":M("Aynı 'hizr' 4:71'de 'korunma tedbiri', 4:102'de iki kez 'ihtiyat tedbiri'; okur iki ayrı kavram sanabilir. Çoğunluk karşılığı 'ihtiyat tedbiri' seçildi.",True,"ihtiyat tedbiri",
  [{"ayet":"4:71","eski":"korunma tedbirinizi","yeni":"ihtiyat tedbirinizi"}],"birlestir"),
"E4B-075":M("4:94 selâm 'selam', 4:90/4:91 selem 'barış': ayrı lemmalar (eş kök), farklı karşılık anlamı doğru veriyor ('selam sunana' selamlaşma/teslim, 'barış sunmak' savaşı bırakma)."),
"E4B-076":M("'dile-' 4:89'da vedd (veddû) için, 4:90'da meşî'e ('Allah dileseydi') için kullanılmış; vedd 4:102'de ise 'iste-' (o da irâde karşılığı, 4:88 'iletmek istiyorsunuz'). Ayrım: meşî'e → 'dile-', irâde → 'iste-', vedd → 'arzu et-'. Önceki surelerdeki vedd geçişleri görülmediği için emin değil.",False,
  "vedd → arzu et-; meşî'e → dile-; irâde → iste-",
  [{"ayet":"4:89","eski":"olmanızı dilediler","yeni":"olmanızı arzu ettiler"},
   {"ayet":"4:102","eski":"İnkâr edenler isterdi ki","yeni":"İnkâr edenler arzu ederdi ki"}],"ayir"),
}
# doğrula
mealler={}
for it in d: mealler.update(it['mealler'])
for k,v in o.items():
  for c in v['degisiklik']:
    assert mealler[c['ayet']].count(c['eski'])==1,(k,c)
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
print(len(r),len(d),set(r)==set(i['anahtar'] for i in d))
from collections import Counter
print(Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
