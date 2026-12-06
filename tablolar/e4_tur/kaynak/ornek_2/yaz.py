import json
g=json.load(open('girdi.json'))
M=lambda r,e=True:{"karar":"meşru","secim":"","gerekce":r,"degisiklik":[],"emin":e}
c={
"E4-121":M("Kayıt kesik ('ûne' 1); 4:105-111 meallerinde iki farklı karşılık alan tek bir 'ûne' biçimi tespit edilemedi; görülen karşılıklar bağlama uygun.",False),
"E4-122":M("'dûn' 4:117/4:119'da 'bırakıp' (min dûnihî), 4:116'da 'başkasını' (dûne zâlike): yapı farklı, karşılıklar bağlamdan geliyor. Kayıt kesik.",False),
"E4-123":M("4:127 'targhabûne en tenkihûhunne' 'nikâhlamayı istediğiniz' — fî/an belirsizliği meşru yorum; kayıt kesik olduğundan değişiklik önerilmedi.",False),
"E4-124":M("Kayıt kesik ('ûne' 5); 4:105-111'de çakışma belirlenemedi, mevcut karşılıklar bağlama uygun.",False),
"E4-125":M("4:94'te 'izâ' cümlesinin öne alınması Türkçe söz dizimi gereği; anlam korunuyor."),
"E4-126":M("4:78'de 'lev' öbeğinin ('olsanız bile') öne alınması Türkçe söz dizimi; anlam doğru."),
"E4-127":M("4:77'de 'li-meni'ttaqâ' ('sakınan için') öne alınması doğal Türkçe sıralama."),
"E4-128":M("4:118'de 'mutlaka edineceğim' fiilin sona alınması Türkçe SOV düzeni gereği."),
"E4-129":M("4:116-121'de fail öne, fiil sona: Türkçe SOV düzeni; karşılık sorunu yok."),
"E4-130":M("Fiilin sona alınması Türkçe söz dizimi gereği; anlam değişmiyor."),
"E4-131":M("4:71'de hâllerin ('bölük bölük', 'hep birlikte') fiilden önce gelmesi Türkçe düzen."),
"E4-132":M("4:61-64'te mef'ûlün fiilden önce gelmesi Türkçe düzen; karşılık değişmiyor."),
"E4-133":M("4:59'da temyizin ('sonuç bakımından') öne alınması doğal Türkçe; anlam korunuyor."),
"E4-134":M("''alâ safer' 5:6'da 'yolculukta' (-da); 4:43 ile tutarlı, Türkçede doğru karşılık."),
"E4-135":M("'ve'nin bazı yerlerde karşılık verilmemesi Türkçe akış gereği; anlam kaybı yok."),
"E4-136":M("4:50 'Allah'a yalan uydur-' ('alâ) — '-a' Türkçe deyimsel kullanım; 'hakkında/karşı' gerekmez."),
"E4-137":M("'ğâ'it' 'ayak yolu' kinayesi; 4:43 ve 5:6'da aynı ('ayak yolundan'), tutarlı."),
"E4-138":M("4:129 'meyledip … bırakmayın': tek olumsuzluk iki fiili kapsıyor; Türkçede doğru."),
"E4-139":M("4:80 'etâ'a' mazi, şart cevabında 'itaat etmiş olur' — sonucun kesinliği bağlamdan; 4:81 'İtaat' isim."),
"E4-140":M("4:63 'fî enfusihim' 'kendileri hakkında' — 'içlerine' alternatif yorum; mevcut karşılık meşru."),
}
assert set(c)=={x['anahtar'] for x in g} and len(c)==len(g)
json.dump(c,open('cikti.json','w'),ensure_ascii=False,indent=1)
