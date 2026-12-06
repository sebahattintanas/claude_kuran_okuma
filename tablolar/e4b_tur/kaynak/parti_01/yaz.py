import json
M=lambda g,e=True:{"karar":"meşru","secim":"","gerekce":g,"degisiklik":[],"emin":e}
o={
"E4B-001":M("'alâ'/'bi'/'ilâ' edatları 4:58-60'ta Türkçe hâl ekleriyle (-e/-a/-le, karşılıksız) konuma göre verilmiş; ek uyumu ve fiil yönetimi gereği, kavram ayrımı yaratmıyor."),
"E4B-002":M("'ibtiğâ'' 4:104'te düşman topluluğun peşine düşme bağlamında 'izle-', 4:94'te dünya malı 'ara-'; aynı kökün bağlamsal anlamları, okura doğru anlam veriyor."),
"E4B-003":M("4:58-60 edat/lemma karşılıkları ('kâne','qad','fe','mâ','ilâ','bi','en') ekle ya da karşılıksız verilmiş; dilbilgisel uyum, kavram çakışması yok."),
"E4B-004":M("4:102 'kunte fîhim' yer bildiren varlık fiili; 'aralarında bulun-' Türkçede doğal ve anlamı doğru veriyor ('kâne' bağlamsal karşılık, 'kal-' emsali)."),
"E4B-005":M("4:103 'kitâben mevqûtâ' — 'kitâb' burada 'yazılmış/farz kılınmış' anlamında; 'farz' bağlamsal karşılık, 'kitap' ile karıştırılmaz. 4:103 meali girdide yok, değişiklik yok."),
"E4B-006":M("'mu'min' 4:162: yalın isim olarak 'mü'minler', tümleçli ('Allah'a ve son güne') ortaç olarak 'iman edenler'; projede fiil/ortaç ayrımı (4:139) ile tutarlı."),
"E4B-007":M("4:61-64 edat/lemma karşılıkları bağlamsal; 'qâle' 4:61 'de-' (alıntı), 4:63 'söz söyle-' (nesneli 'qavl') — Türkçe deyim gereği. E4B-011 ile aynı madde."),
"E4B-008":M("'qâle' 4:171: nesneli kullanımda 'haktan başkasını söylemeyin', doğrudan alıntıda ''Üç' demeyin' — Türkçe dilbilgisi gereği, anlam aynı."),
"E4B-009":M("4:132 'kefâ bi'llâhi'de zâid 'bi' karşılıksız; 'yet-' deyimi tüm emsallerde (4:132, 4:171, 33:3) aynı yapıda."),
"E4B-010":M("'cemî'' hâl: 4:139 izzetin tamamı ('bütünüyle'), 4:140 kişilerin toplanması ('hep birlikte'); bağlama göre doğru anlam."),
"E4B-011":M("E4B-007 ile aynı madde (4:61-64 edat/lemma karşılıkları, 'qâle' de-/söyle-); bağlamsal, değişiklik yok."),
"E4B-012":M("4:123 'lâ' 3. kelimede 'de değildir' ('leyse' olumsuzluğunun sürmesi), 19. kelimede karşılıksız (12. kelimedeki 'lâ' ile ortak); dilbilgisel ortak karşılık."),
"E4B-013":M("4:34 'dribû' meal 'vur-'; kök tablosundaki 'vurma' aynı karşılığın isim biçimi — çakışma yok."),
"E4B-014":M("4:55 'sadde 'anh' geçişsiz okunuşla 'ondan yüz çevir-'; 4:61 'yesuddûne' de 'yüz çevir-' — tutarlı. 'alıkoy-' okunuşu önceki 'men et-' birleştirmesiyle de karışırdı."),
"E4B-015":M("4:65 'lâ yecidû ... haracen' duygu bağlamında 'sıkıntı duy-'; 'bul-' Türkçede bu bağlamda doğal değil, anlam doğru."),
"E4B-016":M("4:58 'tu'eddû'l-emânât' için 'teslim et-' emaneti sahibine verme anlamını doğru veriyor; 'edâ et-/öde-' alternatifi anlamı değiştirmiyor."),
"E4B-017":M("4:95 'lâ yestevî' 'bir olmaz' = eşit olmaz, Türkçede yerleşik; 'darar' burada özür/engel anlamında 'engel' bağlamsal karşılık."),
"E4B-018":M("4:101 'en yaftinekum' 'kötülük et-' / 'fitneye düşür-' seçimi; 4:101 meali girdide yok, değişiklik önerilemez.",False),
"E4B-019":M("'reddû' 4:83 ve 4:59 ('feruddûhu') ikisinde de 'götür-' — tutarlı; 'geri döndür-' gerekmiyor."),
}
g=json.load(open('girdi.json'))
assert [x['anahtar'] for x in g]==list(o)
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
c=json.load(open('cikti.json'));print(len(g),len(c),set(c)==set(x['anahtar'] for x in g))
