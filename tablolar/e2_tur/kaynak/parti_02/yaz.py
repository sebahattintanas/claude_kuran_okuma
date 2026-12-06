import json
P='/home/claude/e2_tur/parti_02/'
d=json.load(open(P+'girdi.json'))
K=[x['anahtar'] for x in d]
M={x['anahtar']:x['mealler'] for x in d}
def c(ayet,eski,yeni): return {"ayet":ayet,"eski":eski,"yeni":yeni}
ETA="'etâ' fiili: yalın 'gel-', 'bi' ile 'getir-'; 7:53'teki 'işleyelim' 'amel karşılığıdır. Karşılıklar edat/nesne yapısından geliyor, okur yanlış kavram kurmuyor."
CE_M="ce'ale çok anlamlı: iki nesneli 'kıl-', tek nesneli 'var et-', 'alâ ile 'koy-', lâm+pay ile 'ver-'/'ayır-'. Bu gruptaki mealler bu ayrımla uyumlu; tek nesneli 'kıl-' sapmaları (6:97, 6:125, 40:79, 8:10) diğer anahtarlarda düzeltildi."
R={}
R[K[0]]={"karar":"meşru","secim":"","gerekce":ETA,"degisiklik":[],"emin":True}
R[K[1]]={"karar":"meşru","secim":"","gerekce":ETA,"degisiklik":[],"emin":True}
R[K[2]]={"karar":"meşru","secim":"","gerekce":ETA,"degisiklik":[],"emin":True}
R[K[3]]={"karar":"meşru","secim":"","gerekce":"Üç ayrı anlam: 'bi-rabbihim ya'dilûn' = denk tutmak (6:1, 6:150), 'ta'dil kulle 'adl' = fidye ödemek (6:70), 'bihî ya'dilûn' = adaletle davranmak (7:159, 7:181). Karşılıklar anlamı doğru veriyor.","degisiklik":[],"emin":True}
R[K[4]]={"karar":"meşru","secim":"","gerekce":"'aqîmû es-salâte' 'kıl-'; 7:29 'aqîmû vucûhekum' yüzü doğrultmak — nesne farklı anlam veriyor.","degisiklik":[],"emin":True}
R[K[5]]={"karar":"meşru","secim":"","gerekce":"'gökler ve yer' ikilisinde 'yer', yerleşme/gezme bağlamında 'yeryüzü'; aynı kavramın Türkçede doğal bağlam karşılıkları, okur ayrı kavram sanmaz.","degisiklik":[],"emin":True}
R[K[6]]={"karar":"birlestir","secim":"düzelt-","gerekce":"'asleha/aslih' aynı anlam (düzeltmek, ıslah etmek); mealin çoğu 'düzelt-' (5:39, 6:54, 7:35) ve 'bozguncu' karşıtlığıyla örtüşüyor. 'ıslah et-' ayrı kavram izlenimi veriyor.","degisiklik":[c("7:142","ve ıslah et;","ve düzelt;")],"emin":True}
R[K[7]]={"karar":"birlestir","secim":"'ağnâ 'an' = 'yarar sağla-'; 'ğaniye fî' = 'yaşa-' (7:92) ve 'ağnâ' = 'zengin et-' (53:48) bağlam karşılığı olarak kalır","gerekce":"'fayda ver-'/'yaşa-' ayrımı meşru (aynı kök, ayrı anlam). Ama 'mâ ağnâ 'an' üç biçimde verilmiş: 'fayda ver-' (7:48), 'fayda sağla-' (40:82), 'yarar sağla-' (69:28, 111:2). 'fayda ver-' meal genelinde nefa'a karşılığı (6:71, 6:158); çakışmayı önlemek için ağnâ 'an = 'yarar sağla-'.","degisiklik":[c("7:48","size fayda vermedi","size yarar sağlamadı"),c("40:82","hiçbir fayda sağlamadı","hiçbir yarar sağlamadı")],"emin":True}
BA="ba'ase iki ayrı anlam taşır: elçi/temsilci 'gönder-' (5:12, 7:103), ölüleri 'dirilt-' (yevmi yub'asûn: 7:14, 37:144, 38:79). Karşılıklar bağlamı doğru veriyor."
R[K[8]]={"karar":"meşru","secim":"","gerekce":BA,"degisiklik":[],"emin":True}
R[K[9]]={"karar":"meşru","secim":"","gerekce":BA,"degisiklik":[],"emin":True}
R[K[10]]={"karar":"meşru","secim":"","gerekce":"beddele: 'X'in yerine Y'yi getir-' (7:95, mekâne yapısı) ile 'benzerleriyle değiştir-' (76:28) aynı 'yerine koyma' anlamının yapıya bağlı Türkçe karşılıkları.","degisiklik":[],"emin":True}
R[K[11]]={"karar":"meşru","secim":"","gerekce":"'eriş-' ve 'ulaş-' eş anlamlı; 'rüşde eriş-' (6:152) ve 'ecele/kimseye ulaş-' (6:19, 6:128) Türkçe deyimsel kullanım. Birleştirme 'ulaş-'ın w-s-l (6:136) ile çakışmasını artırır.","degisiklik":[],"emin":True}
R[K[12]]={"karar":"meşru","secim":"","gerekce":"'beyt' genel ev; 'el-Beyt' Kâbe özel adı. Özel ad ayrımı okura doğru bilgi veriyor. Meal verilmedi, değişiklik yok.","degisiklik":[],"emin":True}
R[K[13]]={"karar":"birlestir","secim":"açık kanıt","gerekce":"beyyine tek kavram; 'apaçık delil' / 'delil' / 'açık kanıt' ayrı kavram izlenimi veriyor, ayrıca 'apaçık' mubîn karşılığı (5:110 'apaçık bir büyü'). 2:87 ve 5:110 'açık kanıt' ile zaten uyumlu; 'apaçık delil'/'delil' geçen ayetlerin meali girdide yok, onlarda değişiklik yazılmadı.","degisiklik":[],"emin":False}
for i in (14,15,17,18,19,20,21,22):
    R[K[i]]={"karar":"meşru","secim":"","gerekce":CE_M,"degisiklik":[],"emin":True}
R[K[16]]={"karar":"birlestir","secim":"tek nesne: 'var et-'; 'alâ ile: 'koy-'; iki nesne: 'kıl-'","gerekce":"Okumanın kendi ölçütü (nesne yapısı) 6:1, 7:10, 7:189'da tek nesneli ce'ale'yi 'var et-', 6:25'te 'alâ ile 'koy-' veriyor. 6:97 (yıldızları) tek nesneli ve 6:125 (er-ricse 'alâ) 'alâ yapılı olduğu hâlde 'kıl-' almış; Türkçede de yüklemsiz 'kıl-' bozuk.","degisiklik":[c("6:97","size yıldızları kılandır","size yıldızları var edendir"),c("6:125","pisliği böyle kılar","pisliği böyle koyar")],"emin":True}
R[K[23]]={"karar":"birlestir","secim":"iki nesne: 'kıl-'; tek nesne: 'var et-'","gerekce":"8:10 'ce'alehu bushrâ' iki nesneli, 8:29 'yec'al lekum furqânâ' ile aynı yapı; 'yap-' ayrı fiil izlenimi veriyor, 'kıl-' olmalı. 40:79 'ce'ale lekumu l-en'âm' tek nesneli; 'kılan' yüklemsiz kalıyor, 6:1/7:189 gibi 'var et-'.","degisiklik":[c("8:10","bir müjde olarak yaptı","bir müjde olarak kıldı"),c("40:79","Davarları sizin için kılan","Davarları sizin için var eden")],"emin":True}
R[K[24]]={"karar":"birlestir","secim":"iki nesne: 'kıl-'; 'alâ/fî ile: 'koy-'","gerekce":"8:10 'yap-' → 'kıl-' (değişiklik çift uygulanmasın diye yalnız 'ce'ale' / 'yec'al' anahtarında). 8:37 'ba'dahu 'alâ ba'd' ve 'fî cehennem' yapısı 'koy-' ile meşru.","degisiklik":[],"emin":True}
# dogrulama
for k,v in R.items():
    for ch in v['degisiklik']:
        m=M[k][ch['ayet']]; assert m.count(ch['eski'])==1,(k,ch)
json.dump(R,open(P+'cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open(P+'cikti.json'))
assert set(r)==set(K) and len(r)==len(K)==len(set(K))
from collections import Counter
print(len(r),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(1 for v in r.values() if not v['emin']))
