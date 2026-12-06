import json
def m(g,emin=True): return {"karar":"meşru","secim":"","gerekce":g,"degisiklik":[],"emin":emin}
c={
"E4B-001":m("'alâ'/'bi'/'ilâ' harf-i cerleri Türkçede fiil yönetimine göre farklı hâl ekleri alıyor (-e/-a/-le/karşılıksız); ek seçimi bağlamdan, okur için ayrı kavram doğurmuyor."),
"E4B-002":m("'ibtiğâ'' 4:94'te mal peşinde 'ara-', 4:104'te düşman topluluğun peşine düşmek 'izle-'; aynı kökün bağlama göre doğru anlamı."),
"E4B-003":m("'li', 'kâne', 'qad', 'fe', 'mâ', 'en' gibi edat/yardımcı öğelerin karşılıkları cümle yapısından geliyor (ek, ortaç, masdar); anlam birliği bozulmuyor."),
"E4B-004":m("4:102 'kunte fîhim' = 'aralarında bulunmak'; 'kâne' burada tam fiil, 'bulun-' doğal ve doğru; aynı ayette 'olsunlar' yardımcı kullanım."),
"E4B-005":m("4:103'te 'kitâb' 'yazılmış/farz kılınmış' anlamında 'farz'; kitap nesnesi değil, hüküm anlamı — bağlamsal. 'eqîmû' 'dosdoğru kıl-' / 4:102 'eqamte lehum' 'kıldır-' (namazı imam olarak kıldırmak) de bağlamsal. 4:103 meali girdide yok."),
"E4B-006":m("'mu'min' 4:162: öznesi tek başına isim 'mü'minler'; 'Allah'a ve son güne' tümleci alan ikinci kullanım Türkçede ortaç 'iman edenler' gerektiriyor — sözdizimsel, meşru. (Not: aynı bağlamdaki 'ecr' 4:162 'ecir' / 4:74 'ödül' ayrı madde; birleştirilecekse 'ödül' önerilir.)"),
"E4B-007":m("4:61-64 edatları ('fe','ilâ','li','bi','mâ','illâ') bağlama göre ek/edat alıyor; 'qâle' 4:61 'de-' (denildiğinde), 4:63 'qavlen' nesneli 'söz söyle' — Türkçe deyim gereği."),
"E4B-008":m("'qâle' 4:171: alıntıyla 'Üç' demeyin' ('de-'), içerik nesnesiyle 'haktan başkasını söylemeyin' ('söyle-') — Türkçe kullanım ayrımı; 'kâne' yardımcı/tam fiil ayrımı da meşru."),
"E4B-009":m("4:132 'bi' (kefâ bi-) zâid; Türkçede karşılıksız bırakmak doğru, 'kefâ' emsalleriyle tutarlı."),
"E4B-010":m("'cemî'' hâl: 4:139 izzetin tamamı ('bütünüyle'), 4:140 toplama fiiliyle 'hep birlikte' — bağlama göre doğru; 'ma'a' '-la'/'beraber' de bağlamsal."),
"E4B-011":m("E4B-007 ile aynı kayıt: bölüm 8 edat/lemma karşılıkları bağlama göre; değişiklik gerekmiyor."),
"E4B-012":m("4:123 'lâ' olumsuzluğunun 'leyse' ile ortak karşılık alması sözdizimsel; anlam çakışması yok."),
"E4B-013":m("'dribû' mealde 'vur-'; kök tablosundaki 'vurma' aynı karşılığın isim biçimi — gerçek çakışma yok."),
"E4B-014":m("4:55 'sadde 'anhu' iman edenle karşıtlık içinde geçişsiz 'yüz çevirdi' anlamında; 'alıkoy-' nesne ister ve önceki turda 'alıkoy-' 'men et-'e (nehy) bağlandı. (Not: 'yüz çevir-' i'râd için de kullanılıyor — sadd/i'râd ayrımı ileride ayrı madde olabilir.)"),
"E4B-015":m("'vecede' 4:64 'bulurlardı', 4:65 'içlerinde sıkıntı duymadan' — iç his bulmak Türkçede 'duy-'; anlam aynı, deyim farkı."),
"E4B-016":m("4:58 'tu'eddû'l-emânâti ilâ ehlihâ' — emanetin sahibine 'teslim et-' doğru ve açık; 'edâ et-/öde-' alternatifi anlam farkı getirmiyor, karşılaştırılacak başka meal girdide yok."),
"E4B-017":m("'lâ yestevî' 'bir olmaz' = eşit değil; okura doğru anlam veriyor. Diğer 'yestevî' ayetlerinin meali girdide görülmediği için çapraz tutarlılık doğrulanamadı.",False),
"E4B-018":m("4:101 'yaftine' 'kötülük et-' / 'fitneye düşür-' seçimi; 4:101 meali girdide yok, 'fitne' kökünün diğer karşılıkları görülemedi.",False),
"E4B-019":m("4:83 'reddû' 'götür-' 4:59 'feruddûhu' 'götürün' ile tutarlı; 'geri döndür-' gerekmiyor. 4:83 meali girdide yok."),
}
g=json.load(open('girdi.json'))
assert [x['anahtar'] for x in g]==list(c)
json.dump(c,open('cikti.json','w'),ensure_ascii=False,indent=1)
o=json.load(open('cikti.json'))
print(len(o),len(g),set(o)=={x['anahtar'] for x in g})
