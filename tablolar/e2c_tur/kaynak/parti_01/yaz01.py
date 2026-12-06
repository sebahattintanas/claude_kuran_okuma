import json
D='/home/claude/e2c_tur/parti_01/'
g=json.load(open(D+'girdi.json'))
M={}
for it in g: M.update(it['mealler'])
def m(g_): return {"karar":"meşru","secim":"","gerekce":g_,"degisiklik":[],"emin":True}
def c(k,s,g_,d,e=True): return {"karar":k,"secim":s,"gerekce":g_,"degisiklik":[{"ayet":a,"eski":o,"yeni":n} for a,o,n in d],"emin":e}
o={}
o["''ayn'"]=m("'ayn çok anlamlı ad: organ (göz) ve su kaynağı (pınar) ayrı gönderimler; mealler bağlama doğru oturuyor.")
o["''ind'"]=m("Allah/Rab ile 'katında' (yüksek makam), mekânla (Beyt) 'yanında' — Türkçede doğal ayrım, okuru yanıltmıyor.")
o["''iveç'"]=m("'eğri göstermek' yalnız bğy + 'ivec kalıbında (Allah yolunu çarpıtmak), 'eğrilik' ad kullanımında; tutarlı ve bağlamsal.")
o["'beyt'"]=c("birlestir","Kâbe için 'Beyt' (genel ev anlamında 'ev' kalır)","Aynı gönderim (Kâbe) 2:125/2:127/3:97'de 'Ev', 2:158/8:35'te 'Beyt'; okur iki ayrı yer sanabilir. Genel 'evler' (2:189, 3:49, 8:5, 33:33) ve 3:96 'ilk ev' yüklemi dokunulmaz.",
 [("2:125","Hani o Evi insanlar","Hani o Beyt'i insanlar"),("2:127","İbrâhim Evin temellerini","İbrâhim Beyt'in temellerini"),("2:158","Beyti hac","Beyt'i hac"),("3:97","o evi haccetmesi","o Beyt'i haccetmesi")])
o["'ecel'"]=c("birlestir","ömür/varlık vadesi: 'ecel'; hukuki-ticari vade (iddet, borç): 'süre'","İddet/borç vadesi 'süre' bağlamsal ve meşru; ama 6:2 'ecel müsemmâ' = 'adı konmuş bir ecel' iken aynı kalıp 6:60'ta 'belirlenmiş bir süre' — aynı ömür vadesi iki karşılıkla.",
 [("6:60","belirlenmiş bir süre tamamlansın","belirlenmiş bir ecel tamamlansın")])
o["'ehl'"]=m("Kişiyle 'aile', kasaba/yer ile 'halk', kitapla 'ehl' — anlam bağlamdan geliyor, karışma riski yok.")
o["'esabnâ' / 'tusib'"]=m("'isabet et-', 'başına gel-', 'musibete uğrat-' öznenin/nesnenin türüne göre doğal Türkçe karşılıklar; anlam tek.")
o["'evvel'"]=c("birlestir","'ilk' ('evvelu'l-X' kalıbı)","Aynı kalıp 2:41'de 'inkâr edenlerin ilki', 6:14 ve 7:143'te 'öncüsü'; 'öncü' liderlik çağrıştırıp ayrı kavram sanılabilir. 'evvelki/önceki' (çoğul, geçmiş kuşak) eşanlamlı, dokunulmadı.",
 [("6:14","teslim olanların öncüsü olmam","teslim olanların ilki olmam"),("7:143","iman edenlerin öncüsüyüm","iman edenlerin ilkiyim")])
o["'insân' / 'unâs'"]=m("'kull unâs' = her grup; 'topluluk' doğru, 'insanlar' ise nâs için; ayrı lemma ve bağlam, okuru yanıltmıyor.")
o["'kâfir'"]=c("birlestir","'inkâr eden'","Aynı kâfir ad/sıfatı 'inkâr eden', 'kâfir', 'inkârcı' diye üç biçimde; fiil kafara 'inkâr et-' olduğundan kök bağı 'inkâr eden' ile görünür kalıyor. Not: 2:19 meali kâfir içeren cümleyi ('Allah inkâr edenleri kuşatmıştır') atlamış, 2:20 başını içeriyor gibi — ayrı denetlenmeli, burada değiştirilmedi.",
 [("6:122","kâfirlere yapmakta","inkâr edenlere yapmakta"),("6:130","kâfir olduklarına","inkâr edenler olduklarına"),("7:37","Ve kâfir olduklarına","Ve inkâr edenler olduklarına"),("7:50","ikisini kâfirlere haram","ikisini inkâr edenlere haram"),
  ("2:264","Allah kâfirler topluluğunu","Allah inkâr edenler topluluğunu"),("5:68","Artık kâfirler kavmi","Artık inkâr edenler kavmi"),("39:71","azap sözü kâfirlerin üzerine","azap sözü inkâr edenlerin üzerine"),("2:89","inkârcıların üzerinedir","inkâr edenlerin üzerinedir")])
o["'liqâ''"]=c("birlestir","nesneye göre sabit: 'liqâ' + gün' → 'karşılaşma'; 'liqâ' Allah/Rabb/âhiret' → 'kavuşma'","Aynı 'liqâ'e yevmi(kum/him) hâzâ' kalıbı 6:130 ve 39:71'de 'karşılaşma', 7:51'de 'kavuşma'. Allah'a kavuşma deyişi yerleşik, korunur; gün kalıbı tekleştirilir.",
 [("7:51","bu günlerine kavuşmayı unuttukları","bu günleriyle karşılaşmayı unuttukları")])
o["'misl'"]=m("'gibi' (benzetme edatı), 'benzer' (eşdeğer ürün), 'misil' (kat), 'denk' (karşılık) bağlamsal işlevler; okuru yanıltmıyor.")
o["'mursel'"]=c("birlestir","ad kullanımında 'elçi' (yüklem sıfat-fiilde 'gönderilmiş' kalır)","'mine'l-murselîn' 7:77'de 'elçilerden', 2:252'de 'gönderilenlerden'; aynı ad kullanımı. 7:75, 13:43 yüklem 'gönderilmiş' meşru.",
 [("2:252","Sen elbette gönderilenlerdensin","Sen elbette elçilerdensin")])
o["'musrif'"]=c("birlestir","'aşırı giden' (yeme-içme bağlamında 'israf eden' kalır)","6:141, 7:31 yeme-içme bağlamında 'israf eden' meşru; ama 10:83 'mine'l-musrifîn' üçüncü karşılık 'haddi aşan' almış (başka lemmalarla çakışabilir).",
 [("10:83","haddi aşanlardandı","aşırı gidenlerdendi")])
o["'nerzuqu' / 'razaqa'"]=m("'rızık olarak ver-' / 'rızıklandır-' aynı kökü açıkça taşıyor; okur ayrı kavram sanmaz, sözdizimine göre seçilmiş.")
o["'nezîdu' / 'zâde'"]=m("Soyut nesnede 'artır-', iyilik edenlere vaatte 'daha fazlasını ver-' Türkçe zorunluluğu; anlam tek ve görünür.")
o["'qatta'nâ' / 'uqatti'a'"]=m("Topluluğu bölmede 'ayır-' (7:160, 7:168), uzuv/kök için 'kes-' — fiziksel/sosyal bağlam ayrımı doğal.")
o["'quvve'"]=c("birlestir","'bi-quvve' (tutma deyimi) → 'sıkıca'; ad kullanımında 'kuvvet'","'khudhû/khudhhâ bi-quvve' 2:63, 2:93, 7:171'de 'sıkıca tutun', 7:145'te 'kuvvetle al' — aynı deyim iki karşılıkla. Ad kullanımındaki kuvvet/güç bağlamsal, dokunulmadı.",
 [("7:145","onları kuvvetle al","onları sıkıca tut")])
o["'qâdir'"]=c("birlestir","'gücü yeten'","Aynı qâdir sıfatı 6:37, 17:99, 86:8 vb.'de 'gücü yeten', 6:65 ve 36:81'de 'kadir'; kâfir kararıyla tutarlı olarak öz Türkçe karşılık seçildi.",
 [("6:65","tattırmaya kadirdir","tattırmaya gücü yetendir"),("36:81","yaratmaya kadir değil mi","yaratmaya gücü yeten değil mi")])
o["'qîle lehum'"]=m("'denmişti' (hikâye), 'denince/denildiğinde' (zaman yan cümlesi), 'kendilerine denilen' (sıfat-fiil) — dilbilgisel biçim farkı, anlam tek.")
# doğrulama
assert [x['anahtar'] for x in g]==list(o.keys()) or set(x['anahtar'] for x in g)==set(o), "anahtar"
for k,v in o.items():
  for d in v['degisiklik']:
    t=M[d['ayet']]; n=t.count(d['eski'])
    assert n==1,(k,d,n)
json.dump(o,open(D+'cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open(D+'cikti.json'))
from collections import Counter
print(len(g),len(r),set(x['anahtar'] for x in g)==set(r),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
