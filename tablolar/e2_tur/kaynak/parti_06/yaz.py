import json
d=json.load(open('/home/claude/e2_tur/parti_06/girdi.json'))
K=[x['anahtar'] for x in d]
def c(a,e,y): return {"ayet":a,"eski":e,"yeni":y}
IMAN_NOTE="aynı âmene fiili 'iman et-' / 'inan-' ile iki ayrı kavram gibi okunuyor; çoğunluk karşılığı 'iman et-' seçildi"
R={}
R[K[0]]=dict(karar="meşru",secim="",gerekce="'leyse' varlık olumsuzluğunda 'yok', yüklem olumsuzluğunda 'değil'; Türkçe dilbilgisi zorunlu kılıyor",degisiklik=[],emin=True)
R[K[1]]=dict(karar="meşru",secim="",gerekce="Allah'a/âhirete 'kavuşma', bir güne/olaya 'karşılaşma' bağlamdan; meal görülmediği için değişiklik yok",degisiklik=[],emin=False)
R[K[2]]=dict(karar="meşru",secim="",gerekce="mesel ad olarak 'durum/örnek', ka-meseli benzetme yapısında 'gibi'; yapı farkı",degisiklik=[],emin=True)
R[K[3]]=dict(karar="meşru",secim="",gerekce="misl karşılık/ödence bağlamında 'denk', benzetmede 'gibi/benzer'; bağlam farkı",degisiklik=[],emin=True)
R[K[4]]=dict(karar="birlestir",secim="iman eden",gerekce="mu'min, âmene fiiliyle aynı kavram; fiilde 'iman et-' seçildiği için sıfat-fiil 'iman eden' (40:40 'mümin' terim olarak kalabilir)",degisiklik=[
 c("64:2","kimi inanandır","kimi iman edendir"),
 c("5:88","İnandığınız Allah'tan","İman ettiğiniz Allah'tan"),
 c("5:54","inananlara karşı alçak gönüllü","iman edenlere karşı alçak gönüllü")],emin=True)
R[K[5]]=dict(karar="birlestir",secim="apaçık",gerekce="mubîn aynı sıfat; görülen meallerin tümü 'apaçık' (5:110 'açık kanıtlar' beyyinât, ayrı lemma); 'açık' geçen ayet meali girdide yok",degisiklik=[],emin=True)
R[K[6]]=dict(karar="meşru",secim="",gerekce="ad kullanımında 'elçi', sıfat-fiil/edilgen kullanımda 'gönderilmiş'",degisiklik=[],emin=True)
R[K[7]]=dict(karar="birlestir",secim="belirlenmiş",gerekce="aynı terim 'ecel musemmâ' üç ayette iki karşılıkla; okur iki ayrı kavram sanabilir",degisiklik=[
 c("46:3","adı konmuş bir süreyle","belirlenmiş bir süreyle"),
 c("71:4","adı konmuş bir süreye","belirlenmiş bir süreye")],emin=True)
R[K[8]]=dict(karar="meşru",secim="",gerekce="yeme-içme bağlamında 'israf eden', ahlaki/kavim nitelemesinde 'aşırı giden'; kök anlamı aynı, bağlam farkı",degisiklik=[],emin=True)
R[K[9]]=dict(karar="meşru",secim="",gerekce="mekân bağlamında 'karar yeri', haber için (6:67) 'karar vakti'",degisiklik=[],emin=True)
R[K[10]]=dict(karar="birlestir",secim="karşılık gör- / karşılık ver-",gerekce="ceza'nın Türkçesi nötr 'karşılık'; aynı yapı (tuczevne mâ kuntum ta'melûn) 52:16, 66:7'de 'karşılığını gör-', 37:39'da 'cezalandırıl-'. Değişiklikler üst anahtarda ('neczi'/'tuczevne'/'yeczî'/'yuczevne') verildi",degisiklik=[],emin=True)
R[K[11]]=dict(karar="birlestir",secim="karşılık gör- / karşılık ver-",gerekce="ceza kökü nötr karşılık; 'ödüllendir-'/'cezalandır-' değer yüklüyor, aynı yapı farklı ayetlerde farklı veriliyor (37:39 ↔ 52:16, 66:7)",degisiklik=[
 c("37:39","başkasıyla cezalandırılmayacaksınız","başkasının karşılığını görmeyeceksiniz"),
 c("7:147","başkasıyla mı cezalandırılırlar?","başkasının karşılığını mı görürler?"),
 c("6:93","aşağılık azabıyla cezalandırılacaksınız","aşağılık azapla karşılık göreceksiniz")],emin=True)
R[K[12]]=dict(karar="birlestir",secim="karşılık gör- / karşılık ver-",gerekce="10/11 ile aynı karar; değişiklikler 'neczi'/'tuczevne'/'yeczî'/'yuczevne' anahtarında",degisiklik=[],emin=True)
R[K[13]]=dict(karar="birlestir",secim="çağır-",gerekce="'Allah'ı bırakıp ... çağırdıklarınız' yapısı 6:56/6:108/7:37'de 'dua et-', 7:194'te 'çağır-', 4:117'de 'yalvar-'; tek karşılık 'çağır-'. 6:52 (Rablerine dua) bağlamdan kalır",degisiklik=[
 c("6:56","bırakıp dua ettiklerinize","bırakıp çağırdıklarınıza"),
 c("6:108","bırakıp dua ettiklerine","bırakıp çağırdıklarına"),
 c("7:37","Allah'tan başka dua etmekte olduklarınız","Allah'tan başka çağırmakta olduklarınız"),
 c("4:117","dişilere yalvarırlar","dişileri çağırırlar"),
 c("4:117","şeytana yalvarırlar","şeytanı çağırırlar")],emin=True)
R[K[14]]=dict(karar="meşru",secim="",gerekce="dönüşlü kullanımda 'kendi', mal ile atıflı fedada 'can'",degisiklik=[],emin=True)
R[K[15]]=dict(karar="meşru",secim="",gerekce="nesneli etken yapıda 'rızık olarak ver-', edilgende 'rızıklandırıl-'; aynı anlam, dilbilgisel uyarlama",degisiklik=[],emin=True)
R[K[16]]=dict(karar="meşru",secim="",gerekce="birinden bir şeyi almada (giysi, kin) 'çekip al-', eli dışarı çıkarmada (7:108) 'çekip çıkar-'; yön farkı",degisiklik=[],emin=True)
R[K[17]]=dict(karar="meşru",secim="",gerekce="genel artışta 'artır-', iyilere vaatte 'daha fazla ver-'; aynı anlamın bağlam açılımı",degisiklik=[],emin=True)
R[K[18]]=dict(karar="birlestir",secim="bedele değiş-",gerekce="aynı yapı (iştera bi- ... semenen) 5:44 'satmayın', 5:106 'bedele değişmeyiz'; 'sat-' yönü de ters",degisiklik=[
 c("5:44","az bir bedelle satmayın","az bir bedele değişmeyin")],emin=True)
R[K[19]]=dict(karar="birlestir",secim="iman et-",gerekce=IMAN_NOTE+"; görülen fiil mealleri (5:101, 5:105, 5:106) zaten 'iman et-'; 5:88 mu'min anahtarında",degisiklik=[],emin=True)
R[K[20]]=dict(karar="birlestir",secim="iman et-",gerekce=IMAN_NOTE+"; 3:52 ve 5:111 havari sözü birlikte değişir, emsal eşliği korunur; 5:54 'inananlar' mu'min anahtarında",degisiklik=[
 c("3:52","Allah'a inandık","Allah'a iman ettik"),
 c("5:111","elçime inanın","elçime iman edin"),
 c("5:111","Dediler: İnandık","Dediler: İman ettik"),
 c("5:12","elçilerime inanır","elçilerime iman eder")],emin=True)
R[K[21]]=dict(karar="birlestir",secim="iman et-",gerekce=IMAN_NOTE,degisiklik=[
 c("6:12","onlar inanmazlar","onlar iman etmezler"),
 c("6:20","onlar inanmazlar","onlar iman etmezler"),
 c("6:25","ona inanmazlar","ona iman etmezler"),
 c("6:99","inanan bir kavim","iman eden bir kavim"),
 c("6:109","mutlaka inanacaklarına","mutlaka iman edeceklerine"),
 c("6:109","inanmayacaklarını","iman etmeyeceklerini"),
 c("6:110","inanmadıkları gibi","iman etmedikleri gibi")],emin=True)
R[K[22]]=dict(karar="birlestir",secim="iman et-",gerekce=IMAN_NOTE+"; aynı mealler, değişiklikler 'nu'mine'/.../'âmenet'/'âmenû' anahtarında",degisiklik=[],emin=True)
R[K[23]]=dict(karar="birlestir",secim="iman et-",gerekce=IMAN_NOTE+"; görülen sûre 7 meallerinde tek sapma 7:27",degisiklik=[
 c("7:27","şeytanları inanmayanlara","şeytanları iman etmeyenlere")],emin=True)
R[K[24]]=dict(karar="birlestir",secim="iman et-",gerekce=IMAN_NOTE+"; aynı mealler, değişiklik 'nu'minenne'/'yu'minu'/... anahtarında (7:27)",degisiklik=[],emin=True)
assert len(R)==len(K)==len(set(K))
# dogrulama: eski mealde birebir ve tekil
M={}
for x in d: M.update(x['mealler'])
for k,v in R.items():
  for ch in v['degisiklik']:
    m=M[ch['ayet']]; assert m.count(ch['eski'])==1,(ch)
json.dump(R,open('/home/claude/e2_tur/parti_06/cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open('/home/claude/e2_tur/parti_06/cikti.json'))
print(len(r),len(K),set(r)==set(K))
from collections import Counter
print(Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
