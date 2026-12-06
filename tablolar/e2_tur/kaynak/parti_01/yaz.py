import json
d=json.load(open('girdi.json'))
K=[x['anahtar'] for x in d]
M=lambda s,g:{"karar":"meşru","secim":"","gerekce":g,"degisiklik":[],"emin":True}
c654={"ayet":"6:54","eski":"bir kötülük işler","yeni":"bir kötülük yapar"}
s7=[{"ayet":"7:43","eski":"işlemekte olduklarınızdan","yeni":"yapmakta olduklarınızdan"},
    {"ayet":"7:53","eski":"işlemekte olduğumuzdan başkasını işleyelim","yeni":"yapmakta olduğumuzdan başkasını yapalım"},
    {"ayet":"7:118","eski":"işlemekte oldukları boşa","yeni":"yapmakta oldukları boşa"},
    {"ayet":"7:139","eski":"işlemekte oldukları şey","yeni":"yapmakta oldukları şey"},
    {"ayet":"7:147","eski":"İşlemekte oldukları","yeni":"Yapmakta oldukları"},
    {"ayet":"7:180","eski":"işlemekte olduklarıyla","yeni":"yapmakta olduklarıyla"}]
c52={"ayet":"5:2","eski":"sizi aşırı gitmeye sürüklemesin","yeni":"sizi sınırı aşmaya sürüklemesin"}
B=lambda s,g,ch:{"karar":"birlestir","secim":s,"gerekce":g,"degisiklik":ch,"emin":True}
amel_s="yap- (bağlamsal 'davran-' 7:129 'kayfa ta'melûn' korunur)"
amel_g="Aynı 'amile / kânû ya'melûn kalıbı sûre 2-6'da 'yap-', başka yerlerde 'işle-' ile verilmiş; okur iki ayrı eylem sanabilir. Tek karşılık 'yap-'; 6:60 'işlediğiniz' cerh fiilidir, dokunulmaz."
o=[
M(0,"'adl iki ayrı anlamda: 'adalet (sahibi)' ve 'denk/karşılık' (5:95 'bunun dengi oruç'); çokanlamlılık, bağlam karşılığı."),
M(1,"Kök 'öğret-' ile tutarlı; 5:4'teki 'eğittikleriniz' mükellibîn karşılığı, 'allem değil."),
M(2,"Görünen meallerin hepsi 'bilen'; 'Alîm' esmâ adı kullanımı ile sıfat karşılığı ayrımı bilinçli, okuru yanıltmaz."),
M(3,"'amel 'iş' (5:90 şeytanın işi) ve 'amel' Türkçede eşanlamlı, ayrı kavram izlenimi vermez."),
B(amel_s,amel_g,[c654]),
B(amel_s,amel_g+" 5:93 'amilû's-sâlihât, 2:277/5:69 emsaline göre 'iyi işler yap-'.",[c654,
  {"ayet":"5:93","eski":"salih ameller işleyenlere","yeni":"iyi işler yapanlara"},
  {"ayet":"5:93","eski":"salih ameller işlesinler","yeni":"iyi işler yapsınlar"}]),
B(amel_s,amel_g,[c654]),
B(amel_s,amel_g,[c654]),
B(amel_s,amel_g,[c654]),
B(amel_s,amel_g+" 'davran-' (7:129) meşru bağlam karşılığı; asıl sapma sûre 7'deki 'işlemekte oldukları' kalıbı.",s7),
B(amel_s,amel_g+" 'davran-' (7:129) meşru bağlam karşılığı; asıl sapma sûre 7'deki 'işlemekte oldukları' kalıbı.",s7),
M(11,"'asâ: Allah/umut bağlamında 'umulur ki', ihtimal bildirdiğinde 'olabil-'; ikisi de doğru. 79:21 'karşı geldi' ayrı kök ('asâ/ʿṣy)."),
M(12,"'ayn eşsesli/çokanlamlı ad: göz ve pınar ayrı gerçek anlamlar."),
M(13,"Esmâ olarak 'azîz' (3:4, 5:118) korunuyor; insanlar için 'onurlu/üstün' bağlam karşılığı."),
M(14,"'inde: Allah için 'kat', mekân (Beyt) için 'yan'; bağlam karşılığı."),
M(15,"'inde: Allah/Rab için 'kat', mescid için 'yan' (7:29, 7:31); bağlam karşılığı."),
M(16,"'iveç tek karşılık 'eğri'; 'eğri göstermek' bğy fiiliyle kurulan nesne açılımı."),
B("sınırı aş-","İfti'âl 'tedâ aynı anlamda; 5:2 'aşırı git-' tek sapma, 5:87/2:190/5:107 'sınırı aş-'.",[c52]),
B("sınırı aş-","İfti'âl 'tedâ aynı anlamda; 5:2 'aşırı git-' tek sapma, 2:178/5:94/5:87/2:190 'sınırı aş-'.",[c52]),
]+[M(i,"etâ: yalın 'gel-', 'bi' ile 'getir-', fâhişe vb. nesneyle 'yap-', yönelmede 'yönel-'; Türkçe zorunlu bağlam karşılıkları.") for i in range(19,25)]
assert len(o)==len(K)
out={}
for k,v in zip(K,o):
    for c in v["degisiklik"]:
        mm=[x for x in d if x['anahtar']==k][0]['mealler'][c['ayet']]
        assert mm.count(c['eski'])==1,(k,c)
    out[k]=v
json.dump(out,open('cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('cikti.json'))
print(len(r),len(K),set(r)==set(K))
from collections import Counter
print(Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
