import json
M="meşru"
def o(g,e=True): return {"karar":M,"secim":"","gerekce":g,"degisiklik":[],"emin":e}
c={
"E4B-115":o("4:76'da 've' iki karşıt cümleyi bağlıyor (iman edenler / inkâr edenler); karşıtlık 've'si için 'ise' bağlamdan gelir, okuru yanıltmaz."),
"E4B-116":o("'li' + 'qâle' yapısında 'li' sözün kime/kim hakkında söylendiğini gösterir; 'için' (= hakkında) bağlama uygun, '-e' ile farkı bağlamsal. 4:51 meali girdide yok."),
"E4B-117":o("4:69'da 'fe' şart cevabını ve 'ulâ'ike'yi bağlıyor; 'işte onlar' Türkçede cevap 'fe'sinin doğal karşılığı. Diğer yerlerde 'artık'/karşılıksız olması bağlamsal."),
"E4B-118":o("4:92'de 7. kelimedeki 'illâ' istisna ('hata ile olması dışında'), 20-21. kelimedeki 'illâ en' + fiil koşullu istisna ('meğer ki bağışlasınlar'); yapı farklı, karşılık farkı meşru."),
"E4B-119":o("'mu'min' tümleçsiz ad/sıfat olarak 'mü'min', 'bi'llâh' tümleç alan ortaç olarak 'iman eden'; tümleç yönetimi farkı. 'iman et-' önceki tur birleştirmesiyle uyumlu."),
"E4B-120":o("Bağlamda 'lâmestum' için tek karşılık ('dokun-') görülüyor; ikinci bir karşılık yok. Lafzi 'dokun-' Arapçadaki kinaye belirsizliğini koruyor.",False),
"E4B-121":o("4:90'da birinci 'ev' iki grubu (ulaşanlar / gelenler), ikinci 'ev' iç öbekteki iki mastarı bağlıyor; 'ya da' / 'veya' farkı iç içe yapıyı okura gösteriyor, eş anlamlı bağlaçlar ayrı kavram sanılmaz."),
"E4B-122":o("''alâ' harf-i cerri fiil yönetimine göre değişir: 'hasede ... 'alâ' sebep bildirir ('yüzünden'), 4:47/4:50'de yönelme ('-a'). Bağlamsal."),
"E4B-123":o("4:72'de 'iz' ta'lîl (gerekçe) bildiriyor; 'çünkü' uygun. Bağlamda 'iz' için başka bir karşılık görünmüyor. Not: aynı yerde 'şehîd' 'hazır bulun-' (ad → fiil); 4:72 meali girdide olmadığı için öneri yok.",False),
"E4B-124":o("4:132'de 'kefâ bi'llâhi' kalıbındaki 'bi' zâid; 'Vekil olarak Allah yeter' karşılığı doğru, ayrı karşılık gerekmez."),
"E4B-125":o("4:123'te 19. kelimedeki 'lâ' 12. kelimedeki olumsuzluğu sürdürüyor; 'bir dost ve bir yardımcı bulamaz' tek olumsuz fiille ikisini kapsar. Doğru."),
"E4B-126":o("'kesîr' mef'ûl-i mutlak / zarf olarak 'çokça'; bağlamda aynı lemma için başka bir karşılık çakışması görünmüyor.",False),
"E4B-127":o("'sudûd' mef'ûl-i mutlak pekiştirmesi 'büsbütün' ile veriliyor; 'yüz çevir-' 4:55 ile tutarlı. Aynı kökün geçişli kullanımı ('sadd ... 'an', 4:160/9:34) 'alıkoy-' — anlam farkı. Bağlamda iki karşılık çakışması yok.",False),
"E4B-128":o("4:34'te 'qavvâm' için tek karşılık ('koruyup kollayan') var; bağlamda aynı lemmanın başka karşılığı görünmüyor.",False),
}
g=json.load(open('girdi.json'))
ks=[x['anahtar'] for x in g]
assert set(ks)==set(c) and len(ks)==len(c)
json.dump({k:c[k] for k in ks},open('cikti.json','w'),ensure_ascii=False,indent=1)
d=json.load(open('cikti.json'))
print(len(ks),len(d),sum(v['karar']==M for v in d.values()),sum(len(v['degisiklik']) for v in d.values()),sum(not v['emin'] for v in d.values()))
