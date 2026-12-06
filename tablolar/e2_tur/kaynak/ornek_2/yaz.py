import json
g=json.load(open('girdi.json'))
K=[x['anahtar'] for x in g]
M={}
for x in g: M.update(x['mealler'])
def m(): return dict(karar="meşru",secim="",degisiklik=[],emin=True)
o={}
def s(i,**kw):
    d=m(); d.update(kw); o[K[i]]=d
s(0,gerekce="Hepsi aynı 'zuyyine' (çekici gösterme); 'süsle-' / 'süslü göster-' aynı kökten, okur tek kavram olarak okur; çatıya göre bağlam karşılığı.")
s(1,karar="birlestir",secim="hatırlatma",gerekce="6:69, 6:90, 7:2, 50:8 'hatırlatma'; 38:43 ve 40:54'te aynı 'zikrâ' 'öğüt' verilmiş — 'öğüt' (mev'ıza) ile karışır. 'hatırlama' yalnız fiil-anlamlı bağlamda (hatırladıktan sonra) meşru kalır. 77:5 (el-mulqiyât zikrâ) değişikliği 'bırak-' anahtarında birleşik verildi.",
  degisiklik=[dict(ayet="38:43",eski="bir öğüt",yeni="bir hatırlatma"),dict(ayet="40:54",eski="bir öğüt",yeni="bir hatırlatma")])
s(2,gerekce="Emir 'zkurû': nimet/geçmiş olayda 'hatırla-', Allah'ı anma bağlamında 'an-'; bağlamdan gelen meşru ayrım.")
s(3,gerekce="8:2 edilgen 'anıl-', 8:26 geçmişi 'hatırla-', 8:45 Allah'ı 'an-'; her biri bağlama uygun, okura doğru anlam veriyor.")
s(4,gerekce="'an-' (Allah'ı anma) / 'hatırla-' (nimeti, olayı hatırlama) bağlam karşılığı.")
s(5,gerekce="8:2 edilgen anılma, 8:26 geçmişi hatırlama emri; bağlam karşılığı.")
s(6,gerekce="Çoğul 'âbâ'': soy zinciri bağlamında 'ata', doğrudan babalar bağlamında 'baba'; meşru.")
s(7,karar="birlestir",secim="iman et-",gerekce="Aynı 'ellezîne âmenû' hitabı 8:15, 8:41, 8:45'te 'iman et-', 8:20'de 'inan-'. Okurun iki kavram sanmaması için 'iman et-'; 8:20 ile emsali 4:59 ve 47:33 birlikte değişir ki bayt eşliği korunsun. 4:59'daki 'inanıyorsanız' (tu'minûn, ayrı biçim) dokunulmadı.",
  degisiklik=[dict(ayet="8:20",eski="Ey inananlar!",yeni="Ey iman edenler!"),dict(ayet="4:59",eski="Ey inananlar,",yeni="Ey iman edenler,"),dict(ayet="47:33",eski="Ey inananlar!",yeni="Ey iman edenler!")])
s(8,karar="birlestir",secim="iman et-",gerekce="Aynı çakışma; değişiklikler (8:20, 4:59, 47:33) çift uygulanmasın diye \"'âmentum' / 'âmenû'\" anahtarında verildi.")
s(9,gerekce="'başka' / 'öteki' bağlam karşılığı; 5:106-107 'başka' tutarlı.")
s(10,karar="birlestir",secim="ahiret (ve kuşak anlamında 'sonraki' meşru)",gerekce="'sonraki' (5:114 kuşak) meşru bağlam karşılığı; ama 'ahiret' / 'âhiret' aynı kavramın iki yazımı — tek yazım (TDK 'ahiret'; 4:59, 6:150'de de 'ahiret'). 2:200 düzeltilir.",
  degisiklik=[dict(ayet="2:200",eski="âhirette",yeni="ahirette")])
s(11,gerekce="'başka' / 'olmaksızın' / 'olmayan' / '-sız' — 'ğayr'ın edat işlevi bağlamdan; talimattaki örnek.")
s(12,gerekce="'ğıll' (kin) ile 'ağlâl' (zincirler, ğull) aslında ayrı kelimeler; farklı karşılık doğru.")
s(13,karar="birlestir",secim="şahitlik et-",gerekce="Aynı 'şehidnâ alâ enfusinâ' 6:130'da 'şahitlik ettik', 7:172'de 'şahit olduk' (Türkçede 'gördük' anlamına kayar); 4:15'te aynı fiil 'tanıklık et-' ile verilmiş, 'şahit' ile ayrı kavram sanılır.",
  degisiklik=[dict(ayet="7:172",eski="Evet, şahit olduk.",yeni="Evet, şahitlik ettik."),dict(ayet="4:15",eski="dört tanık",yeni="dört şahit"),dict(ayet="4:15",eski="Tanıklık ederlerse",yeni="Şahitlik ederlerse")])
s(14,gerekce="'âlimu'l-ğaybi ve'ş-şehâde'de 'görünen', tanıklık bağlamında 'şahitlik'; bağlam karşılığı.")
s(15,karar="birlestir",secim="şahit",gerekce="Aynı 'şehîd' 5:117'de 'şahit', 50:21 ve 85:9'da 'tanık'; eşanlamlılar okura iki kavram izlenimi verir. 'şehidû' kararıyla da tutarlı.",
  degisiklik=[dict(ayet="50:21",eski="bir tanıkla",yeni="bir şahitle"),dict(ayet="85:9",eski="her şeye tanıktır",yeni="her şeye şahittir")])
s(16,gerekce="'şiya'' isim olarak 'bölük', hâl konumunda 'gruplar hâlinde'; bağlam karşılığı.")
s(17,karar="ayir",secim="terake → 'bırak-'; elqâ → 'at-' / (söz, hatırlatma için) 'ilet-'",gerekce="Miras ayetlerinde 'terake' 'bırak-' doğru; 'elqâ' (atmak, ilka etmek) 'bırak-' ile verilince 'geride bırakma' sanılır. 77:5'te 'el-mulqiyât' 'bırakanlar' verilmiş; 'zikrâ' kararıyla birleşik düzeltme.",
  degisiklik=[dict(ayet="77:5",eski="öğüt bırakanlara",yeni="hatırlatma iletenlere")])
s(18,gerekce="'ricâl' (erkekler, kadınlar karşıtı) ile 'zeker' (erkek cins) Türkçede doğal karşılık 'erkek'; 4:176'da ikisi de bağlamla anlaşılıyor, ayrı kelime zorlama olur. Meal görülmedi.")
s(19,gerekce="'hedâ' karşılığı bileşik 'yol göster-' / 'doğru yola ilet-' (7:30), 'erâ' yalın 'göster-'; Türkçede zaten ayrışıyor.")
s(20,karar="ayir",secim="erâde → 'iste-'; se'ele → 'sor-' (talep bağlamında 'dile-')",gerekce="İrade ile soru/talep ayrı kavramlar; 70:1 zaten 'sor-'. Görülen mealde değişecek parça yok; görülmeyen ayetlerde 'se'ele' = 'iste-' varsa 'sor-'/'dile-' yapılmalı.")
s(21,gerekce="'qavl' masdarı cümlede 'söz' ya da 'de-'/'söyle-' fiiliyle; Türkçe sözdizimi gereği bağlam karşılığı.")
s(22,karar="ayir",secim="qavl → 'söz'; hadîs → 'haber' / 'anlatı'",gerekce="'hadîs' (haber, anlatılan) ile 'qavl' (söylenen söz) ayrımı Kur'an'ın kendini 'hadîs' diye anmasında önemli olabilir; ancak 'söz' de hadîs için yerleşik, meal görülmedi.",emin=False)
s(23,karar="ayir",secim="sebîl → 'yol'; sırât → 'sırat' (müstakîm: 'dosdoğru sırat'); tarîq → 'yol' (fiziksel güzergâh, sebîl ile aynı bağlama düşmezse)",gerekce="Talimattaki örnek: sebîl / sırât ayrımı önemli. Meal görülmediği için değişiklik yok; tarîq karşılığı kesin değil.",emin=False)
assert len(o)==len(K)
# dogrula eski parcalar
for k,v in o.items():
    for c in v['degisiklik']:
        t=M[c['ayet']]; n=t.count(c['eski'])
        assert n==1,(c,n)
# alan sirası
out={k:{f:v[f] for f in ['karar','secim','gerekce','degisiklik','emin']} for k,v in o.items()}
json.dump(out,open('cikti.json','w'),ensure_ascii=False,indent=1)
