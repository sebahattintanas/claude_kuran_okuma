import json
d=json.load(open('/home/claude/e2c_tur/ornek_1/girdi.json'))
M=lambda k,g:{"karar":"meşru","secim":"","gerekce":g,"degisiklik":[],"emin":True}
def B(s,g,ch,emin=True): return {"karar":"birlestir","secim":s,"gerekce":g,"degisiklik":[{"ayet":a,"eski":e,"yeni":y} for a,e,y in ch],"emin":emin}
o={
"''ayn'":M(0,"Çok anlamlı ad: organ 'göz' ile su kaynağı 'pınar' ayrı gönderimler; meallerde bağlam açık."),
"''ind'":M(0,"'Allah/Rab katında' soyut makam, 8:35 'Beyt'in yanında' mekânsal yakınlık; Türkçede tek kelime ikisini karşılamaz."),
"''iveç'":M(0,"'yebğûnehâ ıvecen' kalıbında nesne açılımı 'eğri göstermek', ad kullanımında 'eğrilik'; aynı kavram, kök görünür."),
"'beyt'":B("Beyt (Kâbe gönderiminde); genel konutta 'ev' kalır","Kâbe aynı gönderimle 'Ev' (2:125, 2:127, 3:97) ve 'Beyt' (2:158, 8:35) diye iki adla geçiyor; okur iki ayrı yer sanabilir. 'evimi', 'ilk ev' (3:96 betimleyici), evler ve Ehl-i Beyt dokunulmadı.",
 [("2:125","Hani o Evi","Hani Beyt'i"),("2:127","İbrâhim Evin","İbrâhim Beyt'in"),("2:158","Beyti hac","Beyt'i hac"),("3:97","o evi haccetmesi","Beyt'i haccetmesi")]),
"'ecel'":B("ecel (ömür/ölüm vadesi); hukuki vade (iddet, borç) bağlamında 'süre' kalır","'süre' iddet ve borç vadesinde meşru; ancak ömür vadesi 'ecel-i müsemmâ' 6:2'de 'adı konmuş bir ecel', 6:60'ta 'belirlenmiş bir süre' — aynı kavram iki adla.",
 [("6:60","belirlenmiş bir süre tamamlansın","belirlenmiş bir ecel tamamlansın")]),
"'ehl'":M(0,"Kişinin 'ailesi' (7:83, 3:121) ile kasabanın 'halkı' (7:94-98) ayrı gönderim; 'kitap ehli' sabit terim. Bağlam karşılığı doğru."),
"'esabnâ' / 'tusib'":M(0,"'isabet et-', 'başına gel-', 'musibete uğrat-', 'eriştir-' aynı 'dokunma/erişme' anlamının özne-nesne yapısına göre Türkçe açılımları; okur ayrı kavram sanmaz."),
"'evvel'":M(0,"'evvelu'l-muslimîn' → 'öncü' (sırada ilk), 'el-evvelûn' → 'evvelkiler/öncekiler' (geçmiş kuşaklar), 'evvele merra' → 'evvelce': farklı işlevler; 'evvelki/önceki' eşanlamlı ve karışıklık yaratmaz."),
"'insân' / 'unâs'":M(0,"'kullu unâsin' → 'her topluluk' (2:60, 7:160) belirli grup anlamı; 'en-nâs' → 'insanlar'. Bağlamdan geliyor."),
"'kâfir'":M(0,"Nesneli kullanımda (7:45 'âhireti inkâr edenler', 7:76) 'inkâr eden' zorunlu; mutlak kullanımda 'kâfir' ile 'inkâr eden' Türkçede eşanlamlı, okur ayrı kavram sanmaz."),
"'liqâ''":B("gün ile: 'karşılaşma'; Allah/Rab/âhiret ile: 'kavuşma'","Aynı 'liqâ'e yevmi(kum/him) hâzâ' kalıbı 6:130 ve 39:71'de 'karşılaşma', 7:51'de 'kavuşma'; kalıp birleştirildi. Allah'a kavuşma kullanımları dokunulmadı.",
 [("7:51","bu günlerine kavuşmayı unuttukları","bu günleriyle karşılaşmayı unuttukları")]),
"'misl'":M(0,"'gibi' (benzetme), 'benzer' (meydan okuma), 'denk' (kısas/ceza karşılığı), 'misil' (kat) — farklı işlevler, bağlamdan geliyor."),
"'mursel'":B("ad kullanımı ('mine'l-murselîn') → 'elçi'; yüklem/sıfat-fiil (13:43, 7:75) → 'gönderilmiş' kalır","Aynı 'mine'l-murselîn' 7:77'de 'elçilerden', 2:252'de 'gönderilenlerden'; ad kullanımı birleştirildi.",
 [("2:252","gönderilenlerdensin","elçilerdensin")]),
"'musrif'":B("'aşırı giden'; yeme-içme/mal bağlamında 'israf eden' kalır","'israf eden' tüketim bağlamında (6:141, 7:31) meşru; ama 10:83 'haddi aşan' üçüncü bir karşılık ve 'haddi aşmak' başka lemmalara ayrılmış olabilir.",
 [("10:83","haddi aşanlardandı","aşırı gidenlerdendi")]),
"'nerzuqu' / 'razaqa'":M(0,"Kişi nesneli kullanımda 'rızıklandır-', şey nesneli ('mâ razaqnâ') kullanımda 'rızık olarak ver-'; 'rızık' kelimesi ikisinde de görünür, kavram ayrışmıyor."),
"'nezîdu' / 'zâde'":M(0,"Soyut nitelikte 'artır-', iyilik edenlere vaatte 'daha fazla ver-' (2:58, 7:161 tutarlı); bağlam açılımı."),
"'qatta'nâ' / 'uqatti'a'":M(0,"Topluluğu bölmede 'ayır-' (7:160, 7:168), uzuv/bağda 'kes-'; Türkçede 'ümmetlere kesmek' anlamsız olur."),
"'quvve'":B("'bi-quvve' + 'tut/al' kalıbı → 'sıkıca'; ad kullanımında 'kuvvet/güç' kalır","Aynı 'huz/huzû ... bi-quvve' 2:63, 2:93, 7:171'de 'sıkıca tutun', 7:145'te 'kuvvetle al'; kalıp birleştirildi.",
 [("7:145","onları kuvvetle al","onları sıkıca tut")]),
"'qâdir'":B("'gücü yeten'","Aynı 'qâdir alâ en yahluqa mislehum' 17:99'da 'gücü yeten', 36:81'de 'kadir'; meallerin çoğunluğu 'gücü yet-' kullanıyor.",
 [("6:65","kadirdir","gücü yetendir"),("36:81","kadir değil mi","gücü yeten değil mi")]),
"'qîle lehum'":B("'de-' (denince / denilen)","Hikâye ('denmişti') ve sıfat-fiil ('denilen') ayrımı meşru; ancak aynı 'kavlen ğayra'llezî qîle lehum' 2:59'da 'söylenen', 7:162'de 'denilen'.",
 [("2:59","kendilerine söylenen sözü","kendilerine denilen sözü")]),
}
gin={x['anahtar']:x for x in d}
assert set(o)==set(gin), set(gin)^set(o)
for k,v in o.items():
  for c in v['degisiklik']:
    m=gin[k]['mealler'][c['ayet']]
    assert m.count(c['eski'])==1,(k,c)
json.dump(o,open('/home/claude/e2c_tur/ornek_1/cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('/home/claude/e2c_tur/ornek_1/cikti.json'))
from collections import Counter
print(len(d),len(r),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
