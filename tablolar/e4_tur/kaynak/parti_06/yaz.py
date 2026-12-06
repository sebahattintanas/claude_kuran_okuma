import json
d=json.load(open('girdi.json'))
G={
"E4-101":"'leste' olumsuzluk edatı; 4:94'te 'değilsin' bağlama uygun, ayrı kavram algısı yaratmaz.",
"E4-102":"'lev' şart edatı; 4:90'da '-seydi/-ırdı' yapısıyla verilmiş, edatın bağlama göre değişen karşılığı doğal.",
"E4-103":"'lâ' olumsuzluk/nehiy edatı; Türkçede fiil eki (-ma/-me, 'yok') olarak bağlamla değişir; kavram karışıklığı yok.",
"E4-104":"'men' ilgi/şart/soru zamiri; 'kim/kimi/... -anlar' bağlama göre değişir, meşru.",
"E4-105":"'min' harf-i cerri; ayırma/kaynak/açıklama işlevine göre '-den', 'katından' vb. alır, meşru.",
"E4-106":"'salât' bloktaki meallerde (4:102-103) tutarlı biçimde 'namaz'; fiil kalıbı 'namaz kıl-/kıldır-' bağlamsal, değişiklik gerekmez.",
"E4-107":"'olarak' Arapça hâl/temyiz yapısının Türkçe takdiri (4:79 'elçi olarak', 'Şahit olarak'); dilbilgisel ek, lemma çakışması değil.",
"E4-108":"'olarak' hâl/temyiz takdiri (4:80 'bekçi olarak', 4:81 'Vekil olarak'); dilbilgisel ek, lemma çakışması değil.",
"E4-109":"'qad' tahkik edatı; Türkçede ayrı kelimeyle değil fiil kipiyle/zaman ekiyle karşılanır, bağlamsal.",
"E4-110":"'tesbît' 4:66'da tek yerde 'sağlamlaştırma bakımından' temyiz açılımı; başka karşılıkla çakışma görülmedi.",
"E4-111":"'sen' fiil çekiminden gelen zamir takdiri (4:84); vurgu için açık yazım, kavram çakışması yok.",
"E4-112":"Kayıt kesik; 'tum' (muhtemelen 'entum/-tum' 2. çoğul şahıs) çekim ekiyle karşılanıyor, meallerde tutarsızlık görülmedi.",
"E4-113":"'uğrunda' 4:75'te 'fî sebîlillâh' ile atfedilen 'mustaz'afîn' için takdir; 'yol' kelimesinin tekrarını önleyen bağlamsal açılım.",
"E4-114":"'ve' atıf edatı; 've', virgül, 'oysa', '-ip' gibi bağlamsal karşılıklar doğal, okura ayrı kavram izlenimi vermez.",
"E4-115":"'ve' atıf edatı; bağlama göre 've', virgül, cümle başı 'Ve' (4:68) ile verilmiş, meşru.",
"E4-116":"'ve' atıf/hâl vavı; 'oysa' (4:113 hâl vavı) gibi bağlamsal karşılıklar doğru anlam veriyor.",
"E4-117":"'ve' atıf edatı; 've', 'ya da' dışı virgül/bağlaç kullanımları bağlamsal, meşru.",
"E4-118":"'ve' atıf edatı; 'de', 'o da', virgül gibi bağlamsal karşılıklar doğal.",
"E4-119":"'qarîb' 4:77'de 'yakın (bir süre)'; görülen meallerde tek karşılık, çakışma yok.",
"E4-120":"'zâlim' 4:75'te 'zalim'; görülen meallerde tek karşılık, çakışma yok.",
}
out={}
for o in d:
    k=o['anahtar']
    out[k]={"karar":"meşru","secim":"","gerekce":G[k],"degisiklik":[],"emin": k!="E4-112"}
json.dump(out,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
print(len(r),len(d),set(r)=={o['anahtar'] for o in d})
