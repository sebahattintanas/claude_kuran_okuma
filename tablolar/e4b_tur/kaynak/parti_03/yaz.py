import json
d=json.load(open('girdi.json'))
M=lambda s,g,e=True,dg=None,k="meşru":{"karar":k,"secim":s,"gerekce":g,"degisiklik":dg or [],"emin":e}
c={
"E4B-039":M("","Madde 'fetîl' → 'kıl kadar' (4:49); 4:77 ve 17:71'de de 'kıl kadar' — tutarlı. 'yuzlemûne' 'haksızlığa uğratıl-' / 17:71 'haksızlığa uğra-' aynı anlamı veriyor, ayrı kavram izlenimi yok."),
"E4B-040":M("","'tevekkel' → 'dayan-' (4:81); 33:3'te de 'Allah'a dayan' — tutarlı."),
"E4B-041":M("","'yemîlûne' (meyl) bağlamda saldırı → 'baskın yap-'; bağlamsal açılım. Diğer karşılık bağlamda görünmüyor.",False),
"E4B-042":M("","'âl' → 'aile' (4:54); bağlamda karşı karşılık görünmüyor.",False),
"E4B-043":M("","'en' (masdar edatı) → '-mek için': edat, bağlamdan gelen dilbilgisel karşılık."),
"E4B-044":M("","'şecere' (fiil) → 'anlaşmazlık çık-' (4:65); bağlamda karşı karşılık görünmüyor.",False),
"E4B-045":M("","'naqîr' → 'çekirdek oyuğu kadar' (4:53); diğer geçiş (4:124) meali yok.",False),
"E4B-046":M("","'şâkir' → 'şükre karşılık veren' (4:147); diğer geçişlerin meali yok.",False),
"E4B-047":M("","'raqabe' → 'köle' (boyun → köle, mecaz); 4:92 içinde üç geçişte de 'köle' — tutarlı."),
"E4B-048":M("ulaş- (fevz/fâze: 'başarıya ulaş-')","Aynı 'fâze … fevzen 'azîmâ' kalıbı 4:73'te 'başarıya er-', 33:71'de 'başarıya ulaş-'; tek karşılık 'ulaş-'.",True,
  [{"ayet":"4:73","eski":"başarıya erseydim","yeni":"başarıya ulaşsaydım"}],"birlestir"),
"E4B-049":M("","'izâ' (mufâcae) → 'hemen': ani durum edatı, bağlamsal; 4:77 meali uyumlu."),
"E4B-050":M("","'hemmet' → 'yelten-' (4:113); diğer geçişlerin (3:122, 12:24) meali yok.",False),
"E4B-051":M("","'ixtilâf' → 'çelişki' (4:82): metin içi tutarsızlık bağlamı; insanlar arası 'anlaşmazlık' kullanımından bağlamla ayrışıyor."),
"E4B-052":M("","'ecr' → 'ödül' (4:67); 4:74'te de 'ödül' — tutarlı. 'izen' 'o zaman' (4:67) / 'o takdirde' (4:53) edat, bağlamsal."),
"E4B-053":M("","'ellezîne' → 'onlar' (yeni cümle): ilgi zamirinin sözdizimsel çözümü, bağlamsal."),
"E4B-054":M("iman et- (âmenû; önceki tur birleştirmesi)","Madde 've' → 'ise' (karşıtlık) bağlamsal/meşru; ancak aynı ayette 'âmenû' hâlâ 'inan-' (İnanıp) — önceki tur inan- → iman et- birleştirmesine uyarlanmalı.",True,
  [{"ayet":"4:57","eski":"İnanıp iyi işler","yeni":"İman edip iyi işler"}],"birlestir"),
"E4B-055":M("","'yuşâqiq' → 'karşı çık-' (4:115); diğer şiqâq geçişlerinin meali yok.",False),
"E4B-056":M("","'min' (istiğrak) → 'her': edat, bağlamsal. Not: 4:64 'elçi' / 14:4 'resûl' (rasûl) farkı proje genelinde ele alınmalı; burada değişiklik önerilmedi."),
"E4B-057":M("","''asâ' → 'umulur ki' bağlamsal. 'yekuffe' 'durdur-' (4:84, güç) / 4:77 'çek-' (eller): nesneye göre bağlamsal."),
}
keys=[o['anahtar'] for o in d]; assert set(keys)==set(c) and len(c)==len(keys)
for k,v in c.items():
  for x in v['degisiklik']:
    m=[o['mealler'][x['ayet']] for o in d if x['ayet'] in o['mealler']][0]
    assert m.count(x['eski'])==1,(k,x)
json.dump(c,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'));from collections import Counter
print(len(r),len(keys),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
