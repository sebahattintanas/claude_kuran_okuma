import json
g=json.load(open('girdi.json'))
G={
"E4-061":"es-sâhib bi'l-cenb (4:36) 'yanınızdaki arkadaş', qarîn (4:38) 'yoldaş': ayrı lemmalar ayrı karşılık almış; cenb 'yan' bağlamsal ve doğru. Not: rafîq (4:69) de 'arkadaş' — o meal bu öğede yok, değişiklik yazılmadı.",
"E4-062":"kesîr 4:100 'çok yer'; 4:82'deki 'birçok' ile fark Türkçe doğal söz dizimi (sayılabilir isim önünde 'birçok'); okur iki kavram sanmaz.",
"E4-063":"4:72 'şehîd' burada 'hazır bulunan' anlamında; 'tanık' emsalinden sapma bağlamdan gelir. Not: 4:79 'şahit' / 4:135 'tanık' tutarlılığı ayrıca bakılmalı (meal bu öğede yalnız 4:72).",
"E4-064":"velî 'dost' (4:123), halîl 'candan dost' (4:125): ayrım 'candan' ile korunmuş; nasîr 'yardımcı' tutarlı.",
"E4-065":"iftarâ 'uydur-' (4:48, 4:50), ism 'günah', nasîr 'yardımcı', zekkâ 'arındır-' blok içinde tutarlı.",
"E4-066":"'alâ 4:80 'onların üzerine (bekçi)': edat karşılığı bağlamsal.",
"E4-067":"'alâ 4:102-103'te 'üzerinize', 'size (günah yoktur)', 'yanlarınız üzerine', 'mü'minlere (farz)': Türkçe fiil yönetimine göre bağlamsal. Not (bu öğenin konusu dışında): hizr 4:102 'ihtiyat tedbiri', 4:71 'korunma tedbiri' — ayrıca birleştirme adayı.",
"E4-068":"'-sine' iyelik/fiil yönetimi takdiri dilbilgisel; lemma çakışması değil.",
"E4-069":"ta'dilû 'adaletli davran-' (fiil) ile qist 'adalet' (isim) ayrı biçim/lemma; açılım bağlamda doğru anlam veriyor.",
"E4-070":"beyne 4:65 'aralarında' standart edat karşılığı; çakışma yok.",
"E4-071":"'bile' vurgu takdiri (4:53 naqîr) Türkçe olumsuzluk gereği; lemma çakışması değil.",
"E4-072":"'alîm 'bilen' (4:147, 4:70) tutarlı.",
"E4-073":"'bir' belirsizlik takdiri (nekre) Türkçe gereği; lemma çakışması değil.",
"E4-074":"'bir' belirsizlik takdiri (nekre) Türkçe gereği; lemma çakışması değil.",
"E4-075":"'bir' belirsizlik takdiri (nekre) Türkçe gereği; lemma çakışması değil.",
"E4-076":"'bir' belirsizlik takdiri (nekre) Türkçe gereği; lemma çakışması değil.",
"E4-077":"kesîr 4:82 'birçok çelişki'; 4:100 'çok' ile fark yalnız Türkçe söz dizimi, anlam aynı ve okuru yanıltmaz.",
"E4-078":"'azîm 'büyük' (4:67 ve blok/sûre içi 'büyük bir ödül') tutarlı.",
"E4-079":"yeqûlu/yeqûlûne 'de-' (4:72-73 'der', 4:75 'diyorlar') tutarlı; zaman eki bağlamsal.",
"E4-080":"ellezîne ilgi cümlesi Türkçede '-en/-anlar' sıfat-fiiliyle veriliyor (4:56, 4:57); yapısal, lemma çakışması değil.",
}
out={}
for it in g:
    k=it['anahtar']
    out[k]={"karar":"meşru","secim":"","gerekce":G[k],"degisiklik":[],"emin":True}
json.dump(out,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
print(len(r),len(g),set(r)=={i['anahtar'] for i in g})
