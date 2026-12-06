import json
d=json.load(open('girdi.json'))
K=[x['anahtar'] for x in d]
M={}
for x in d: M.update(x['mealler'])
def m(kar,sec,ger,deg=(),emin=True): return {"karar":kar,"secim":sec,"gerekce":ger,"degisiklik":[dict(ayet=a,eski=e,yeni=y) for a,e,y in deg],"emin":emin}
ata=m("meşru","","'bi' ile 'getir-', yalın 'gel-'; 'yap-' (fiil nesnesiyle işleme) ve 'yönel-' (kişiye yönelme) yapıdan doğan ayrı anlamlar; görülen meallerde tutarlı.")
cea_mesru="Ce'ale çok anlamlı: iki nesneli 'kıl-', tek nesneli yaratma 'var et-', yerleştirme 'koy-', 'li' ile pay 'ayır-'/'ver-'; bağlam karşılığı. Tek nesneli 'kıl-' sapmaları 6:97/6:125 için ayrı öğede (6 b24-26) önerildi."
R={
K[0]:ata, K[1]:ata, K[2]:ata,
K[3]:m("meşru","","Üç ayrı anlam: Rabbe 'denk tut-' (6:1, 6:150), fidye 'öde-' (6:70), hakla 'adaletle davran-' (7:159, 7:181)."),
K[4]:m("meşru","","'aqîmû es-salâh' → 'kıl-'; 7:29 'aqîmû vucûhakum' → 'doğrult-' (yüzleri yöneltme); farklı nesne, farklı anlam."),
K[5]:m("meşru","","'gökler ve yer' ikilisinde 'yer', yolculuk/gezme/yerleşmede 'yeryüzü', madde olarak 'toprak'; okura doğru anlam veriyor."),
K[6]:m("birlestir","düzelt-","Aynı 'aslaha' (durumu düzeltme) bir yerde 'düzelt-', 7:142'de 'ıslah et-'; okur ayrı kavram sanabilir. Çoğunluk ve sade karşılık 'düzelt-'.",[("7:142","ve ıslah et;","ve düzelt;")]),
K[7]:m("birlestir","fayda ver-","'ağnâ 'an' (fayda verme) tek karşılık 'fayda ver-' olmalı; 40:82/69:28/111:2'de 'fayda sağla-'/'yarar sağla-' çeşitlemesi birleştirildi. 7:92 'ğaniye fîhâ' ('yaşa-') ve 53:48 'zengin et-' ayrı anlam, meşru kalır.",
  [("40:82","hiçbir fayda sağlamadı","hiçbir fayda vermedi"),("69:28","bir yarar sağlamadı","bir fayda vermedi"),("111:2","yarar sağlamadı","fayda vermedi")]),
K[8]:m("meşru","","Ba'ase iki anlamlı: elçi/temsilci 'gönder-' (7:103, 5:12), kıyamette 'dirilt-' (7:14, 37:144, 38:79); bağlam belirleyici."),
K[9]:m("meşru","","Ba'ase: 'gönder-' (elçi) / 'dirilt-' (yub'asûn, kıyamet); bağlamdan gelen meşru ayrım."),
K[10]:m("meşru","","7:95 'kötülüğün yerine iyiliği getirdik' ve 76:28 'değiştiririz' aynı yerine koyma anlamını Türkçe kurulumla veriyor; okur yanılmaz."),
K[11]:m("birlestir","ulaş-","'beleğa' aynı 'ulaşma' anlamı; 6:19 ve 6:128 'ulaş-', 6:152 'eriş-'. Tek karşılık 'ulaş-'.",[("6:152","rüşdüne erişinceye","rüşdüne ulaşıncaya")]),
K[12]:m("meşru","","Cins ad 'ev', Kâbe için özel ad 'Beyt'/'Ev'; özel ad ayrımı okura doğru anlam veriyor (meal görülmedi)."),
K[13]:m("birlestir","açık kanıt","Aynı 'beyyine' 'apaçık delil' / 'açık kanıt' / 'delil' ile verilmiş; 2:87 ve 5:110 'açık kanıt'. Diğer ayetlerin meali girdide yok, değişiklik oralarda uygulanmalı."),
K[14]:m("meşru","",cea_mesru),
K[15]:m("meşru","",cea_mesru),
K[16]:m("birlestir","iki nesneli 'kıl-'; tek nesneli yaratma 'var et-'; 'alâ ile yerleştirme 'koy-'","Ce'ale karşılıkları nesne yapısına göre meşru; ancak 6:97 (tek nesne, 'yıldızları kılan') ve 6:125 ('pisliği ... kılar', 'alâ ile koyma) kuralı bozuyor, 8:37 'koy-' ile hizalandı.",
  [("6:97","yıldızları kılandır","yıldızları var edendir"),("6:125","pisliği böyle kılar","pisliği böyle koyar")]),
K[17]:m("meşru","",cea_mesru+" 6:136 'pay ayır-', 6:124 'koy-' bağlam karşılığı."),
K[18]:m("meşru","",cea_mesru),
K[19]:m("meşru","","7:69 'sizi halifeler kıldı' iki nesneli 'kıl-'; 7:10/7:189 tek nesneli 'var et-'; nesne yapısına göre meşru."),
K[20]:m("meşru","",cea_mesru),
K[21]:m("meşru","",cea_mesru),
K[22]:m("meşru","","İki nesneli 'kıl-' (5:97, 5:103), 'li' ile verme 'ver-' (4:91, 5:20); bağlam karşılığı."),
K[23]:m("birlestir","kıl- (iki nesneli)","8:10 'ce'alehu bushrâ' iki nesneli, 8:29 'furkan kılar' ile aynı yapı; 'yap-' okura ayrı fiil izlenimi veriyor. 40:79 tek nesneli 'davarları kılan' → 'var eden'.",
  [("8:10","bir müjde olarak yaptı","bir müjde olarak kıldı"),("40:79","Davarları sizin için kılan","Davarları sizin için var eden")]),
K[24]:m("birlestir","kıl- (iki nesneli); 8:37 'koy-' bağlam karşılığı kalır","8:10 'yap-' → 'kıl-' (değişiklik 'ce'ale / yec'al' öğesinde verildi); 8:37 üst üste koyma 'koy-' meşru."),
}
for k,v in R.items():
  for c in v['degisiklik']:
    n=M[c['ayet']].count(c['eski']); assert n==1,(c,n)
json.dump(R,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
assert set(r)==set(K) and len(r)==len(set(K))
from collections import Counter
print(len(K),len(r),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
