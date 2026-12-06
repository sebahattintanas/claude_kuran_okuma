import json
g={
"E4-141":"4:65 'fe-lâ ve rabbike' başındaki 'lâ' pekiştirme/ret edatı; 'Hayır' bağlama uygun, 've' yemin vavı 'andolsun' ile karşılanmış.",
"E4-142":"4:76'da karşıtlık bildiren 've' 'ise' ile verilmiş; iki grubun kıyası için doğal Türkçe, anlam kaybı yok.",
"E4-143":"4:51 'li-llezîne keferû' söyleme fiiliyle 'hakkında' anlamında; Türkçede 'X için ... diyorlar' bu anlamı veriyor, 4:48/4:52'deki 'için' de bağlamsal.",
"E4-144":"4:69 'fe-ulâ'ike' cevap fa'sı + işaret 'işte onlar'; kalıp karşılık, tutarlı.",
"E4-145":"4:92 'illâ en yassaddeqû' istisnaî şart; 'meğer ki' tam karşılık, aynı ayetteki 'illâ hata'en' 'dışında' ile farklı yapı.",
"E4-146":"4:162 'el-mu'minûn' isim olarak 'mü'minler', 'el-mu'minûne bi-' fiilî ortaç olarak 'iman edenler'; yapı farkı karşılık farkını haklı kılıyor, kök tutarlı.",
"E4-147":"'iðen' 4:67 'o zaman', 4:53 'o takdirde'; ikisi eşanlamlı sonuç edatı, okur ayrı kavram sanmaz.",
"E4-148":"'fe' bağlaç: 4:46 'artık', 4:55 karşılıksız, başka yerde 'peki'; işlev bağlama göre değişiyor.",
"E4-149":"4:43 'ev' sıralamada 'ya da'; 'lâmestum' 'dokunduysanız' lafzî tutulmuş, kinaye okura açık; değişiklik gerekmez.",
"E4-150":"4:90'da iki 'ev' 'ya da' / 'veya'; eşanlamlı, tekrarı önleyen üslup tercihi.",
"E4-151":"'bi-mâ' / sebep bildiren yapı 'yüzünden'; 4:54 bağlamında doğru.",
"E4-152":"4:72 'iz lem ekun' gerekçe bildiren 'iz' 'çünkü' ile; bağlama uygun.",
"E4-153":"Zâid (pekiştirme) edat Türkçede karşılıksız bırakılmış; meşru.",
"E4-154":"4:123 've lâ emâniyyi' olumsuzluğu önceki 'leyse' ile ortak; '... de değildir' doğru.",
"E4-155":"4:157 'yaqînen' masdar pekiştirmesi 'kesin olarak' ile verilmiş, sona alınması Türkçe sıraya uygun.",
"E4-156":"4:61 'yesuddûne ... sudûdan' mef'ûl-i mutlak 'büsbütün yüz çevir-' ile pekiştirilmiş; uygun.",
"E4-157":"4:34 'bi-mâ' iki kez 'sebebiyle', 'ricâl' 'erkekler', 'qavvâm' 'koruyup kollayan'; tutarlı ve bağlama uygun, değişiklik gerekmez.",
}
d=json.load(open('girdi.json'))
o={x['anahtar']:{"karar":"meşru","secim":"","gerekce":g[x['anahtar']],"degisiklik":[],"emin":True} for x in d}
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'));print(len(r),len(d),set(r)=={x['anahtar'] for x in d})
