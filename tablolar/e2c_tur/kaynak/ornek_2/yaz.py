import json
D='/home/claude/e2c_tur/ornek_2/'
g=json.load(open(D+'girdi.json'))
def m(s,gr,deg=None,emin=True,karar="meşru"): return {"karar":karar,"secim":s,"gerekce":gr,"degisiklik":deg or [],"emin":emin}
o={}
o["'ricâl'"]=m("","Kadınlarla karşıtlıkta 'erkek', A'râf sahnesinde (7:46, 7:48) cinsiyet vurgusu olmadan 'adam'; bağlam ayrımı doğru.")
o["'skun' / 'skunû' / 'yeskune'"]=m("","Mekânda yerleşme 'otur-' (2:35, 7:19, 7:161, 14:45), eşte huzur bulma 'ısınıp yatış-' (7:189); iki ayrı anlam alanı.")
o["'sû''"]=m("","'sû' el-azâb' kalıbı 'azabın kötüsü', bağımsız ad 'kötülük'; Türkçe yapı farkı, kavram aynı kalıyor.")
o["'ta'âm'"]=m("","'yemek' / 'yiyecek' Türkçede eşanlamlı; okur ayrı kavram sanmaz, bağlama göre doğal olan seçilmiş.")
o["'teveffe' / 'yeteveffevne'"]=m("vefat ettir-","Kayıttaki 'dua/anlatı' ayrımı meallerde tutmuyor: dua 3:193 'vefat ettir', 7:126 'canımızı al'; meleklerin öldürmesi 6:61, 7:37 'vefat ettir', 4:97 'canlarını al'. 6:60 (uyku) yalnız 'vefat ettir-' ile karşılanabildiği için o seçildi. 'ölüp' (2:234, 2:240) ve 'ölüm onları alıncaya' (4:15) deyimleri olduğu gibi kalır.",
 [{"ayet":"7:126","eski":"canımızı müslümanlar olarak al","yeni":"bizi müslümanlar olarak vefat ettir"},
  {"ayet":"4:97","eski":"meleklerin canlarını aldığı kimselere","yeni":"meleklerin vefat ettirdiği kimselere"}],karar="birlestir")
o["'verisu' / 'yerisûne'"]=m("","Ağırlık 'vâris ol-'; 7:100'deki 'miras alanlar' aynı kavramın şeffaf eşanlamlısı, okuru yanıltmaz.")
o["'xalefe' / 'xaleftum' / 'xluf'"]=m("","'yerine geç-' (7:142, 7:150, 43:60) halef olma; 'bir nesil geldi' (7:169, 19:59) 'xalefe … xalf' kalıbının doğal Türkçesi; 9:118 'geri bırakılan' ayrı anlam.")
o["'xalf'"]=m("","'xalf' iki ayrı ad: 'arka' (mekân) ve 'nesil/ardıl kuşak' (7:169, 19:59); anlam farklı.")
o["'yeb'asu'"]=m("","Ölüden diriltme 'dirilt-', uykudan kaldırma 'uyandır-' (6:60, 18:12, 18:19), elçi/azap için 'gönder-'; anlamlar bağlamdan geliyor.")
zk=[{"ayet":"2:40","eski":"nimetimi anın","yeni":"nimetimi hatırlayın"},
    {"ayet":"2:47","eski":"kıldığımı anın","yeni":"kıldığımı hatırlayın"}]
o["'zkur' / 'zkurû'"]=m("hatırla- (nimet ve geçmiş olay); an- (Allah'ı / adını anma, 'içindekini anın')","Aynı 'uzkurû ni'mete' kalıbı 2:40, 2:47'de 'anın', 7:69, 7:74'te 'hatırlayın'. Nimet ve 'hani … zamanı' kalıbı 'hatırla-'ya çekilir; Allah'ı anma (7:205, 2:114) 'an-' kalır.",zk,karar="birlestir")
o["'zkurû'"]=m("hatırla- (nimet ve geçmiş olay); an- (Allah'ı / adını anma, 'içindekini anın')","'zkur' / 'zkurû' öğesiyle aynı lemma ve aynı mealler; aynı karar. Değişiklikler o öğede, çift uygulanmasın diye burada tekrar edilmedi.",karar="birlestir")
o["'âbâ''"]=m("","Soy ve gelenek bağlamında 'ata' (2:170, 5:104, 7:28), miras ve nikâh hükmünde 'baba' (4:11, 4:22); bağlam ayrımı doğru.")
o["'ğıll'"]=m("ğıll → kin; ağlâl → (demir) halka; selâsil → zincir","'kin' / 'halka' ayrımı meşru, çünkü bunlar ayrı kelimeler. Sorun şu: 40:71 ve 76:4'te ağlâl 'demir halka', selâsil 'zincir' diye ayrılırken 7:157'de ağlâl 'zincir' verilmiş ve selâsil ile çakışıyor.",
 [{"ayet":"7:157","eski":"olan zincirleri","yeni":"olan demir halkaları"}],karar="ayir")
o["'şehâde'"]=m("","'gayb ve şehâde' karşıtlığında 'görünen', hukuk ve tanıklıkta 'şahitlik'; iki ayrı anlam.")
o["'şî'a'"]=m("bölük","Aynı 'şiya'an' 6:159, 28:4, 30:32'de 'bölük bölük', 6:65'te 'gruplar hâlinde'. 'grup' 30:32'de hizb için kullanılıyor, 'hizip' de hizb'in karşılığı; şî'a 'bölük'e çekilir. 28:15 'taraf', 37:83 'yolundakiler', eşya' 'benzer' bağlam olarak kalır.",
 [{"ayet":"6:65","eski":"gruplar hâlinde karıştırıp","yeni":"bölük bölük karıştırıp"},
  {"ayet":"19:69","eski":"her gruptan","yeni":"her bölükten"},
  {"ayet":"15:10","eski":"öncekilerin hizipleri","yeni":"öncekilerin bölükleri"}],karar="birlestir")
o["erkek — 'ricâl' / 'zeker'"]=m("","Ayrım Türkçede eş kelimeyle zaten görünüyor: zeker 'erkek/dişi' (4:11, 4:124, 4:176), ricâl 'erkekler/kadınlar' (4:7, 4:32, 4:34, 4:75). 'erkek' için başka doğal karşılık yok.")
o["söyle- / de- — 'qavl' masdarı"]=m("","Masdar Türkçe cümle yapısına göre 'söz söyle-' (4:5, 4:8, 4:9, 4:63) ya da 'de-' (4:155, 4:157) olmuş; anlam aynı ve kavram karışmıyor.")
o["söz — 'qavl' / 'hadîs'"]=m("","Görülen 10 mealin hepsi qavl; hadîs taşıyan meal örnekte yok, bu yüzden ayırma önerilemiyor. Hadîs meallerine bakılmalı ('söz' mü, 'haber/konuşma' mı).",emin=False)
o["yol — 'sebîl' / 'tarîq' / 'sırât'"]=m("","Görülen meallerde sırât yalnız 4:68 'dosdoğru bir yol' kalıbında; bu kalıp sırât'ı fiilen ayırıyor. 'sırat' karşılığı Türkçede köprü çağrışımı yapar. tarîq meali görülmedi. 4:51'de sebîl için 'doğru yol' kalıba yakın; tam korpusla yeniden bakılmalı.",emin=False)
o["'yûrisu' / 'ûristumû'"]=m("miras kıl- (nesne şey/yer); mirasçı kıl- (nesne kişi)","Aynı 'evrase' beş ayrı biçimle verilmiş: miras bırak-, miras kıl-, mîras ver-, mirasçı kıl-, vâris kıl-. 'miras bırak-' Türkçede ölenin bırakması demek, Allah için yanıltıcı. Fark yalnız nesneye göre olsun: şey için 'miras kıl-', kişi için 'mirasçı kıl-'.",
 [{"ayet":"7:128","eski":"dilediğine miras bırakır","yeni":"dilediğine miras kılar"},
  {"ayet":"35:32","eski":"miras bıraktık","yeni":"miras kıldık"},
  {"ayet":"19:63","eski":"mîras vereceğimiz","yeni":"miras kılacağımız"},
  {"ayet":"39:74","eski":"yere vâris kılan","yeni":"yere mirasçı kılan"}],karar="birlestir")
keys=[x['anahtar'] for x in g]
assert set(keys)==set(o) and len(keys)==len(o), (set(keys)^set(o))
M={x['anahtar']:x['mealler'] for x in g}
for k,v in o.items():
    for d in v['degisiklik']:
        t=M[k][d['ayet']]; assert t.count(d['eski'])==1,(k,d)
json.dump({k:o[k] for k in keys},open(D+'cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open(D+'cikti.json'))
from collections import Counter
print(len(keys),len(r),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
