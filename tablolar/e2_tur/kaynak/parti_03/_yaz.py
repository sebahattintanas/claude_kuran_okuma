import json
d=json.load(open('girdi.json'))
K=[x['anahtar'] for x in d]
def M(g,s=""): return {"karar":"meşru","secim":s,"gerekce":g,"degisiklik":[],"emin":True}
ceza_deg=[
 {"ayet":"6:93","eski":"aşağılık azabıyla cezalandırılacaksınız","yeni":"aşağılık azabıyla karşılık göreceksiniz"},
 {"ayet":"7:147","eski":"başkasıyla mı cezalandırılırlar","yeni":"başkasının karşılığını mı görürler"},
 {"ayet":"37:39","eski":"başkasıyla cezalandırılmayacaksınız","yeni":"başkasının karşılığını görmeyeceksiniz"}]
ceza={"karar":"birlestir","secim":"karşılık gör- / karşılığını ver- (c-z-y)",
 "gerekce":"cezâ yansız 'karşılık'tır; aynı 'mâ tuczevne illâ mâ kuntum ta'melûn' kalıbı 37:39'da 'cezalandırıl-', 52:16/66:7'de 'karşılığını gör-' — okur iki ayrı kavram sanabilir; 'cezalandır-' Arapçada olmayan ceza yükü ekliyor",
 "degisiklik":ceza_deg,"emin":True}
emr={"karar":"birlestir","secim":"emret-",
 "gerekce":"aynı emr fiili; 'buyur-' yalnız üslup eşanlamlısı, okur ayrı kavram sanabilir; 7:110 'ne emredersiniz' doğal",
 "degisiklik":[{"ayet":"7:110","eski":"ne buyurursunuz?","yeni":"ne emredersiniz?"}],"emin":True}
gel=M("'câ'e' yalın 'gel-', 'câ'e bi' kalıbında 'getir-' ya da '-la/ile gel-'; ikisi de Arapça yapıyı doğru veriyor, anlam aynı kalıyor (5:110 'kanıtlarla geldiğinde' doğru)")
dal=M("dalle iki ayrı anlam: kişi için 'sap-' (doğru yoldan), 'dalle 'anhum' kalıbında 'kaybol(up git)-'; ayrım bağlamdan, 'kaybol-'/'kaybolup git-' aynı anlamın vurgusu")
dam=M("'mâ dumtum/dâmû' süre kalıbı; 'bulundukça' / '... olduğunuz sürece' Türkçe kalıp gereği, anlam aynı")
out={
K[0]:M("cemî' hâl/tekit; Türkçede ek yapısına göre 'hep/hepsi/hep birlikte/bütün' — tek kavram, okur ayrı sanmaz"),
K[1]:ceza, K[2]:ceza, K[3]:gel, K[4]:gel, K[5]:gel,
K[6]:{"karar":"birlestir","secim":"çağır- (Allah'tan başkalarına yönelen 'ted'ûne min dûnillâh' kalıbı); Allah'a yönelişte 'dua et-' kalır",
 "gerekce":"aynı 'ellezîne ted'ûne min dûni'llâh' kalıbı 'dua et-' / 'çağır-' / 'yalvar-' ile üç biçimde verilmiş; putlar için tek karşılık 'çağır-' (7:194-197 ile uyumlu), Allah'a yönelen dua bağlamı ayrı",
 "degisiklik":[
  {"ayet":"7:37","eski":"Allah'tan başka dua etmekte olduklarınız","yeni":"Allah'tan başka çağırmakta olduklarınız"},
  {"ayet":"6:56","eski":"Allah'ı bırakıp dua ettiklerinize","yeni":"Allah'ı bırakıp çağırdıklarınıza"},
  {"ayet":"40:66","eski":"Allah'ı bırakıp dua ettiklerinize","yeni":"Allah'ı bırakıp çağırdıklarınıza"},
  {"ayet":"39:38","eski":"Allah'tan başka yalvardıklarınız","yeni":"Allah'tan başka çağırdıklarınız"}],"emin":True},
K[7]:dal,K[8]:dal,K[9]:dal,K[10]:dal,K[11]:dam,K[12]:dam,
K[13]:M("8:42 sıfat ('el-udvetu'd-dunyâ' = yakın yamaç), 8:67 ad ('dünya'); kelime türü farklı, anlam bağlamdan"),
K[14]:M("dûn edat: 'min dûni'llâh' = 'Allah'ı bırakıp/Allah'tan başka', mekân/derece 'aşağı'; Türkçe kalıp gereği"),
K[15]:M("'ebediyen' ve 'ebedî (olarak)' Türkçede aynı kelime; olumsuz 'lan ... ebeden' 'asla'; okur ayrı kavram sanmaz"),
K[16]:M("beğâ 'ara-' (istemek); 'yebğûne fi'l-ard' kalıbında bağy = taşkınlık/haddi aş- ayrı anlam, bağlam karşılığı doğru"),
K[17]:M("'ecel' ölüm vakti / 'ecel musemmâ' belirlenmiş süre; aynı kavramın bağlama göre doğru verilişi (meal görülmedi, değişiklik yok)"),
K[18]:M("ehad: olumlu 'bir (kişi)', olumsuz 'hiç kimse', 112:1 'tek'; Türkçe dilbilgisi gereği"),
K[19]:M("Allah özne: 'helâl kıl-'; insan özne (lâ tuhillû, muhillî's-sayd): 'helâl say-' — anlam farkı gerçek"),
K[20]:M("ehl kişi/ev için 'aile', şehir/kavim için 'halk' (ehlu'l-kurâ); bağlamdan doğru anlam (meal görülmedi)"),
K[21]:{"karar":"birlestir","secim":"acı",
 "gerekce":"aynı 'azâbun elîm' iki karşılıkla; 'acıklı' güncel Türkçede 'hüzünlü' çağrıştırır; çoğunluk ve 2:178 emsali 'acı'",
 "degisiklik":[{"ayet":"5:36","eski":"acıklı bir azap","yeni":"acı bir azap"},{"ayet":"5:73","eski":"acıklı bir azap","yeni":"acı bir azap"}],"emin":True},
K[22]:emr,K[23]:emr,
K[24]:M("emr ad: 'emir' (buyruk) / 'iş' (durum, mesele) — iki gerçek anlam; 5:95 'işinin vebali' doğru"),
}
# kontrol
mm={x['anahtar']:x['mealler'] for x in d}
for k,v in out.items():
  for c in v['degisiklik']:
    m=mm[k].get(c['ayet']); assert m is not None,(k,c)
    assert m.count(c['eski'])==1,(k,c,m.count(c['eski']))
json.dump(out,open('cikti.json','w'),ensure_ascii=False,indent=1)
