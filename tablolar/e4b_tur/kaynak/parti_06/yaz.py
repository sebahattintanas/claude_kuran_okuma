import json
d=json.load(open('girdi.json'))
M={x['anahtar']:x['mealler'] for x in d}
def m(k,g,s="",dg=None,e=True,karar=None):
    karar=karar or ("birlestir" if dg else "meşru")
    return {"karar":karar,"secim":s,"gerekce":g,"degisiklik":dg or [],"emin":e}
o={
"E4B-096":m("E4B-096","4:117 'yed'ûne' kayıtta 'yalvar-', güncel mealde iki geçişte de 'çağır-'; meal zaten tek karşılıkla. 'ûne' çoğul eki bağlamsal."),
"E4B-097":m("E4B-097","4:127 'terğabûne' 'iste-' (nikâhlamayı istediğiniz) bağlama uygun; 4:129 'harastum' 'ne kadar isteseniz de' ayrı lemma ama deyimsel, okuru yanıltmaz."),
"E4B-098":m("E4B-098","4:107 'yextânûne' 'hainlik et-' ve 'xavvân' 'çok hain' aynı kökten tutarlı; 'ûne' '-ler' ortaç eki."),
"E4B-099":m("E4B-099","4:94 'darabtum' 'sefere çık-' (fî sebîli'llâh bağlamı) ve 'tebeyyenû' 'iyice araştır-' iki geçişte tutarlı; 'âmenû' mealde zaten 'iman eden'."),
"E4B-100":m("E4B-100","4:78 'muşeyyede' 'sağlam yapılmış' tek geçiş; 'tusib' 4:72/4:78 'dokun-' tutarlı."),
"E4B-101":m("E4B-101","4:77 'fetîl' 'kıl kadar' 4:49 ile aynı; 'sakın-' (ittaqâ) tutarlı; görülen mealde çakışma yok."),
"E4B-102":m("E4B-102","4:118 'mefrûd' 'belirlenmiş' tek geçiş; 'ettexiz' 'edin-' 4:119 'dost edinirse' ile tutarlı."),
"E4B-103":m("E4B-103","4:120 'ğurûr' 'aldatmaca' tek geçiş; 4:121 mealinde çakışma yok."),
"E4B-104":m("E4B-104","4:117 'yed'ûne' kayıtta 'yalvar-', güncel mealde iki geçişte 'çağır-'; meal zaten birleşik (E4B-096 ile aynı)."),
"E4B-105":m("E4B-105","4:71 'hizr' 'korunma tedbiri', 'cemî'' 'hep birlikte' bağlamsal; 'nfirû' 'seferber ol-' 4:71/9:41 tutarlı."),
"E4B-106":m("E4B-106","Maddenin kendisi ('fî' 'hakkında', 'belîğ' 'etkili') meşru. Ancak bağlamdaki emsal 14:4'te aynı 'erselnâ min rasûlin' kalıbı 'resûl' ile, 4:64 ve diğer mealler 'elçi'; aynı lemma iki karşılık okuru iki kavrama götürür.","elçi",
  [{"ayet":"14:4","eski":"her resûlü","yeni":"her elçiyi"}]),
"E4B-107":m("E4B-107","'te'vîl' 'sonuç bakımından' 4:59/17:35 tutarlı. Bağlamdaki 24:2'de 'âmenû/yu'minûne' 'inan-' ve 'şehide' 'tanık' kalmış; önceki tur birleştirmeleri (inan- → iman et-, tanık → şahit) uygulanır.","iman et- / şahit",
  [{"ayet":"24:2","eski":"gününe inanıyorsanız","yeni":"gününe iman ediyorsanız"},
   {"ayet":"24:2","eski":"tanık olsun","yeni":"şahit olsun"}]),
"E4B-108":m("E4B-108","'cibt' transliterasyon meşru. Emsal 2:256'da 'yu'min' 'inan-' kalmış; önceki tur birleştirmesi inan- → iman et-.","iman et-",
  [{"ayet":"2:256","eski":"Allah'a inanırsa","yeni":"Allah'a iman ederse"}]),
"E4B-109":m("E4B-109","''alâ' '-a' (Allah'a yalan uydur-) 4:50 ve 10:69 tutarlı; 'yuzlemûne' 'haksızlığa uğratıl-/uğra-' aynı kavramı verir, okuru yanıltmaz."),
"E4B-110":m("E4B-110","4:43 'ğâ'it' 'ayak yolu' ve 'lâmestum' 'dokun-' kinaye karşılıkları bağlamsal, tek geçiş; çakışma yok."),
"E4B-111":m("E4B-111","4:129 'lâ' iki fiile ortak '-mayın' dilbilgisel; bağlamdaki eş lemmalar (nisâ', xayr, sulh/düzelt-, ittaqâ) kayıtta tutarlı/bağlamsal."),
"E4B-112":m("E4B-112","4:80 'qad' '-miş olur' bağlamsal; 'itaat et-' 4:69/4:80 ve 'şahit' tutarlı."),
"E4B-113":m("E4B-113","4:63 'fî enfusihim' 'kendileri hakkında' bağlamsal okuma; görülen meallerde çakışma yok (rasûl farkı E4B-106'da)."),
"E4B-114":m("E4B-114","'fe-lâ' 'hayır' pekiştirme meşru. 4:65'te 'yu'minûne' 'inan-' kalmış, emsal 4:51 'iman et-'; önceki tur birleştirmesi inan- → iman et-.","iman et-",
  [{"ayet":"4:65","eski":"teslim olmadıkça inanmazlar","yeni":"teslim olmadıkça iman etmezler"}]),
}
for k,v in o.items():
    for c in v['degisiklik']:
        t=M[k][c['ayet']]; assert t.count(c['eski'])==1,(k,c)
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
print(len(r),len(d),set(r)=={x['anahtar'] for x in d})
from collections import Counter
print(Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
