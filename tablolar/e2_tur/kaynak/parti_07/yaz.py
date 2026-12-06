import json
g=json.load(open('girdi.json'))
K=[x['anahtar'] for x in g]
nehy_deg=[
 {"ayet":"6:26","eski":"Onlar ondan alıkoyarlar","yeni":"Onlar ondan men ederler"},
 {"ayet":"6:28","eski":"kendilerine yasaklanan şeye","yeni":"men edildikleri şeye"},
 {"ayet":"3:104","eski":"kötülükten alıkoyan","yeni":"kötülükten men eden"},
 {"ayet":"3:114","eski":"kötülükten alıkoyarlar","yeni":"kötülükten men ederler"},
 {"ayet":"7:165","eski":"kötülüğü yasaklayanları","yeni":"kötülükten men edenleri"},
 {"ayet":"7:166","eski":"Yasaklandıkları şeyden","yeni":"Men edildikleri şeyden"},
]
M="meşru"
o={}
o[K[0]]=dict(karar="birlestir",secim="men et- / men edil-",gerekce="Tek nehy kavramı üç karşılıkla ('yasakla-/yasaklan-', 'men edil-', 'alıkoy-') verilmiş; 'alıkoy-' ayrıca kaff (5:110) için kullanılıyor. Etken ve edilgen 'men et-' ailesinde birleştirildi (6:56, 40:66, 58:8, 4:161 zaten uygun).",degisiklik=nehy_deg,emin=True)
o[K[1]]=dict(karar="birlestir",secim="men et- / men edil-",gerekce="Üst anahtarla aynı karar ('nuhîtu' / 'nuhû' / 'yenhevne'); değişiklikler ortak, bir kez uygulanmalı.",degisiklik=nehy_deg,emin=True)
o[K[2]]=dict(karar=M,secim="",gerekce="'geri döndürül-' dünyaya geri gönderilme (6:27, 6:28, 6:71, 7:53); 'döndürül-' Allah'a/fitneye yönelme (6:62, 4:91). Bağlam farkı.",degisiklik=[],emin=True)
o[K[3]]=dict(karar=M,secim="",gerekce="Yukarıdakine ek olarak 6:147 'yureddu' azabın savulması; 'geri çevril-' doğru karşılık.",degisiklik=[],emin=True)
for i in (4,5,6,7):
    o[K[i]]=dict(karar=M,secim="",gerekce="nazar: 'bak-' (görme/ibret, 'unzur' emri) ile 'hel yenzurûne illâ' kalıbında 'bekle-' ayrı anlamlar; bağlamdan geliyor.",degisiklik=[],emin=True)
o[K[8]]=dict(karar=M,secim="",gerekce="qadâ çok anlamlı: ecel takdiri (6:2), işin bitirilmesi (6:8, 2:210), 'kun' öncesi hükmetme (2:117, 3:47, 40:68), aralarında hükmedilme (39:69, 40:78). Bağlam karşılıkları.",degisiklik=[],emin=True)
o[K[9]]=dict(karar=M,secim="",gerekce="Ayrıca 'yuqdâ' ecelin tamamlanması; 'tamamlan-' bağlama uygun.",degisiklik=[],emin=True)
o[K[10]]=dict(karar="birlestir",secim="kasaba",gerekce="qarye için 'şehir' medîne'nin doğal karşılığıyla çakışır; okur iki kavramı karıştırabilir. 'kasaba' seçilmeli. 'şehir' geçen mealler girdide yok; değişiklik yazılmadı, ümmü'l-qurâ gibi kalıplar ayrıca denetlenmeli.",degisiklik=[],emin=False)
o[K[11]]=dict(karar=M,secim="",gerekce="Fiziksel kesme (el-ayak kesme) 'kes-', topluluğu bölüklere ayırma 'ayır-'; anlam farkı gerçek.",degisiklik=[],emin=True)
o[K[12]]=dict(karar="birlestir",secim="kavim",gerekce="Aynı kalıp 'el-qavme'l-fâsiqîn' 5:108'de 'fâsık kavim', 61:5'te 'fâsıklar topluluğu'. 'kavim'de birleştir. 49:11 (erkek topluluğu / kadınlar karşıtlığı) 'topluluk' bağlam istisnası olarak kalabilir.",degisiklik=[{"ayet":"61:5","eski":"fâsıklar topluluğunu","yeni":"fâsık kavmi"}],emin=True)
o[K[13]]=dict(karar=M,secim="",gerekce="'de-' doğrudan söz açılışında, 'söyle-' sıfat-fiil/sıla içinde, 'denil-' edilgen; Türkçe dilbilgisinin gereği.",degisiklik=[],emin=True)
o[K[14]]=dict(karar=M,secim="",gerekce="'de-' söz açılışı, 'söyle-' mevsûl sılası; dilbilgisel ayrım.",degisiklik=[],emin=True)
o[K[15]]=dict(karar=M,secim="",gerekce="Namaza kalkma (5:6) ile 'yaqûmâni maqâmehumâ' = onların yerine geçme (5:107) deyimsel; bağlam karşılığı.",degisiklik=[],emin=True)
o[K[16]]=dict(karar=M,secim="",gerekce="'bi-quvve' (kitabı kuvvetle tutma) için 'sıkıca' zarf karşılığı; ad olarak 'kuvvet'. Bağlam.",degisiklik=[],emin=True)
o[K[17]]=dict(karar="birlestir",secim="gücü yeten",gerekce="'kadir' ve 'gücü yeten' aynı sıfat; qadîr de 'güç yetiren' ile veriliyor, Türkçe karşılıkta tutarlılık için 'gücü yeten'. Anahtarın kendi meali girdide yok; 6:65 meali başka öğeden görüldü, öneri temkinli.",degisiklik=[{"ayet":"6:65","eski":"tattırmaya kadirdir","yeni":"tattırmaya gücü yetendir"}],emin=False)
o[K[18]]=dict(karar=M,secim="",gerekce="Aynı 'qîle lehum' kalıbı hikâyede çekimli fiil ('denmişti'), ad öbeği içinde sıfat-fiil ('denilen'); dilbilgisel.",degisiklik=[],emin=True)
for i in (19,20,21):
    o[K[i]]=dict(karar=M,secim="",gerekce="'gör-' asıl anlam; 'e-ra'eyte(kum)' soru deyimi 'bana haber verin' (6:46) anlamında; deyim karşılığı meşru.",degisiklik=[],emin=True)
o[K[22]]=dict(karar=M,secim="",gerekce="'radiya ʿan' = razı ol- (5:119, 98:8 eş); 5:3 'radîtu lekum ... dînen' = seçip beğenme; yapı farkı.",degisiklik=[],emin=True)
o[K[23]]=dict(karar=M,secim="",gerekce="Edilgen 'turhamûn' tüm görülen meallerde tutarlı 'merhamet olun-'; etken 'rahmet et-' aynı kökü açık tutuyor, Türkçe deyim gereği.",degisiklik=[],emin=True)
o[K[24]]=dict(karar=M,secim="",gerekce="Haber kipinde 'rızık olarak ver-', dua emrinde 'rızıklandır-' (5:114); aynı kök görünür, bağlam karşılığı.",degisiklik=[],emin=True)
# doğrula
mal={}
for x in g: 
    for a,t in x['mealler'].items(): mal[a]=t
for k,v in o.items():
    for d in v['degisiklik']:
        c=mal[d['ayet']].count(d['eski']); assert c==1,(k,d,c)
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
assert set(r)==set(K) and len(r)==len(K)==len(set(K))
from collections import Counter
print(len(r),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
