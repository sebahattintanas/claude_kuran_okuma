import json
D='/home/claude/e4_tur/ornek_1/'
g=json.load(open(D+'girdi.json'))
M={}
for x in g: M.update(x['mealler'])
def m(k,sec,ger,deg=(),emin=True): return {"karar":k,"secim":sec,"gerekce":ger,"degisiklik":[{"ayet":a,"eski":e,"yeni":y} for a,e,y in deg],"emin":emin}
c={
"E4-021":m("meşru","","tab' 16:108'de 'mühürle-', 4:155'te 'mühür vur-'; aynı kavram, okur ayrı kavram sanmaz; 16:108 zaten emsale uygun."),
"E4-022":m("meşru","","lâ yuzlamûn 'haksızlığa uğramazlar' / 'haksızlık edilmez' / 'haksızlığa uğratılmazlar' aynı kavramın çatı varyantları; 17:71 doğru."),
"E4-023":m("meşru","","qaddamat aydîhim deyimsel olarak 'kendi elleriyle yaptıkları'; 28:47 ve 4:62 tutarlı; 'önden gönder-' lafzi okuma, değişiklik gereksiz."),
"E4-024":m("birlestir","arındırılmış","ezvâcun mutahharatun 2:25'te 'arındırılmış', 4:57'de 'temizlenmiş'; kayıt 2:25 emsalini anıyor.",[("4:57","temizlenmiş eşler","arındırılmış eşler")]),
"E4-025":m("meşru","","qavl 4:155'te 'demeleri' (söz aktarımı) bağlama uygun."),
"E4-026":m("meşru","","'ilm 4:162'de 'ilim' (er-râsihûne fi'l-'ilm kalıbı); girdide çakışan başka meal yok."),
"E4-027":m("birlestir","ödül","ecr 4:74, 48:10, 4:67, 4:95, 4:100'de 'ödül', 4:162'de 'ecir'; tek karşılık.",[("4:162","büyük bir ecir","büyük bir ödül")]),
"E4-028":m("meşru","","kuffû eydiyekum 'ellerinizi çekin' deyimsel ve doğru."),
"E4-029":m("meşru","","kayıt 'bağlama göre' diyor; 4:138-141'de bağlam dışı çakışan karşılık tespit edilemedi.",emin=False),
"E4-030":m("meşru","","hâl vâvı 5:1'de 'iken' — bağlamdan gelen doğru karşılık."),
"E4-031":m("meşru","","5:3'te atıf vâvı 've' — olağan karşılık."),
"E4-032":m("meşru","","4:61-64 edat/lemma karşılıkları bağlama uygun; sadd/i'râd 'yüz çevir-' ayrımı E4-035'te ele alındı.",emin=False),
"E4-033":m("birlestir","iman et-","âmenû/yu'minûn bir yerde 'iman et-' (4:59, 4:162, 5:1), bir yerde 'inan-' (4:122, 2:25, 4:57, 4:94...); okur iki kavram sanabilir; mü'min ile uyumlu 'iman et-'.",[
 ("4:122","İnanıp iyi","İman edip iyi"),("2:25","İnanıp iyi","İman edip iyi"),("4:57","İnanıp iyi","İman edip iyi"),
 ("4:94","Ey inananlar","Ey iman edenler"),("4:60","inandıklarını","iman ettiklerini"),("4:55","kimi ona inandı","kimi ona iman etti"),
 ("4:65","olmadıkça inanmazlar","olmadıkça iman etmezler"),("28:47","inananlardan","mü'minlerden")]),
"E4-034":m("birlestir","uzlaştır-","w-f-q: 4:62 tevfîk 'uzlaştırmak', 4:35 yuveffik 'uyuşturur' (ayrıca yanlış çağrışım); tek karşılık.",[("4:35","aralarını uyuşturur","aralarını uzlaştırır")]),
"E4-035":m("ayir","sadd → 'uzak dur-'; i'râd/tevellî → 'yüz çevir-'","4:55 ve 4:61'de sadd, 4:63/4:81'de a'rid, 4:80'de tevellâ hepsi 'yüz çevir-'; ayrı fiiller.",[
 ("4:55","ondan yüz çevirdi","ondan uzak durdu"),("4:61","büsbütün yüz çevirdiklerini","büsbütün uzak durduklarını")],emin=False),
"E4-036":m("meşru","","vecede 4:65'te iç duygu bağlamında 'duy-' doğal; diğer yerlerde 'bul-' korunuyor."),
"E4-037":m("ayir","eddâ → 'edâ et-'; sellem/eslem → 'teslim'","4:58 'teslim etmenizi' (eddâ), 4:65 'teslim ol-' (sellem), 4:125 'teslim eden' (eslem) aynı kelime; emanet ödemesi ayrı kavram.",[("4:58","ehline teslim etmenizi","ehline edâ etmenizi")]),
"E4-038":m("birlestir","eşit ol-","istevâ 4:95'te 'bir olmaz'; kayıt emsali 'eşit ol-'.",[("4:95","cihad edenler bir olmaz","cihad edenler eşit olmaz")]),
"E4-039":m("birlestir","fitneye düşür-","fetene 4:101'de 'kötülük et-'; 'kötülük' seyyie/sû' karşılığı (4:79, 4:123) ile karışıyor; emsal 'fitneye düşür-'.",[("4:101","inkâr edenlerin size kötülük etmesinden","inkâr edenlerin sizi fitneye düşürmesinden")]),
"E4-040":m("meşru","","redd ilâ 4:83 ve 4:59'da tutarlı biçimde 'götür-'; 'geri döndür-' gereksiz."),
}
for k,v in c.items():
  for d in v['degisiklik']:
    t=M[d['ayet']]; assert t.count(d['eski'])==1,(k,d)
assert [x['anahtar'] for x in g]==list(c)
json.dump(c,open(D+'cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open(D+'cikti.json'))
from collections import Counter
print(len(g),len(r),Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
