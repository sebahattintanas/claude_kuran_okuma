import json
d=json.load(open('girdi.json'))
K=[x['anahtar'] for x in d]
M=lambda c,g,ch=None,e=True,s="":{"karar":c,"secim":s,"gerekce":g,"degisiklik":ch or [],"emin":e}
TZ=[("6:80","Düşünmez misiniz?","Öğüt almaz mısınız?"),
    ("6:152","ola ki düşünürsünüz","ola ki öğüt alırsınız"),
    ("7:3","Pek az düşünüyorsunuz","Pek az öğüt alıyorsunuz"),
    ("7:26","umulur ki düşünürler","umulur ki öğüt alırlar"),
    ("7:57","ola ki düşünürsünüz","ola ki öğüt alırsınız"),
    ("7:130","ola ki düşünürler","ola ki öğüt alırlar"),
    ("8:57","ola ki ibret alırlar","ola ki öğüt alırlar"),
    ("37:155","Hiç düşünmüyor musunuz?","Hiç öğüt almıyor musunuz?"),
    ("56:62","düşünüp öğüt almanız","öğüt almanız")]
ch=lambda L:[{"ayet":a,"eski":o,"yeni":n} for a,o,n in L]
R={
K[0]:M("meşru","'adam' genel, kadınlarla karşıtlıkta 'erkek'; cinsiyet vurgusu bağlamdan geliyor."),
K[1]:M("meşru","'işit-' işitme/kabul beyanı; 5:108 'isme'û' emir kipinde dinleyip itaat etme anlamında 'dinle-' doğru."),
K[2]:M("meşru","'otur-' yurt edinme/yerleşme (uskunû), 'ısınıp yatış-' (sekene ilâ) huzur bulma; iki ayrı yapı."),
K[3]:M("birlestir","Aynı istecâbe fiili; 'icabet et-' teknik terim okura ayrı kavram izlenimi veriyor, 8:9 ile 8:24 arasındaki karşılıklılık (Allah karşılık verir / siz de karşılık verin) kayboluyor.",
       ch([("8:24","icabet edin","karşılık verin")]),True,"'karşılık ver-'"),
K[4]:M("meşru","5:107'de iki ayrı yapı: 'istehaqqâ ismen' (günahı hak etmek) ve 'istehaqqa aleyhim' (aleyhlerine hak iddia edilmek)."),
K[5]:M("meşru","'sâ'e' yerme fiili ('ne kötü'), 'tesu'kum' geçişli fiil ('üz-'); işlev farklı."),
K[6]:M("meşru","İsim ('kötülük') ve sıfat/tamlama ('kötü') kullanımı; aynı anlam, dilbilgisel uyum."),
K[7]:M("meşru","Üç ayrı anlam: 6:1/6:150 'bi-rabbihim ya'dilûn' denk tutmak, 6:70 'ta'dil kulle adl' fidye ödemek, 7:159/181 'bihî ya'dilûn' adaletle davranmak."),
K[8]:M("birlestir","Aynı i'tedâ fiili; 5:87 ve 2:190 emsaline göre 5:2'deki 'aşırı git-' tek karşılığa çekilmeli.",
       ch([("5:2","aşırı gitmeye","sınırı aşmaya")]),True,"'sınırı aş-'"),
K[9]:M("meşru","'yemek'/'yiyecek' eş anlamlı, bağlama göre doğal Türkçe seçim; kavram ayrımı izlenimi yok."),
K[10]:M("meşru","Nesne/rızık bağlamında 'temiz (şeyler)', söz/hayat nitelemesinde 'iyi'; bağlam karşılığı."),
K[11]:M("birlestir","Aynı 'Allah'ı bırakıp/Allah'tan başka ted'ûne' yapısı 7:194'te 'çağır-', 6:56, 6:108, 7:37'de 'dua et-' verilmiş; putlara yönelişte 'çağır-'a çekildi. Rabbe yönelişte (6:52) 'dua et-' meşru kalır; 4:117 'yalvar-' kayıtta yok, dokunulmadı.",
       ch([("6:56","dua ettiklerinize","çağırdıklarınıza"),("6:108","dua ettiklerine","çağırdıklarına"),("7:37","dua etmekte olduklarınız","çağırmakta olduklarınız")]),True,
       "'çağır-' (Allah'tan başkasına); Rabbe yönelişte 'dua et-'"),
K[12]:M("birlestir","Tezekkür tek kavram; 'düşün-' tefekkür (fkr) karşılığıyla çakışma riski taşıdığı ve kökün anlamı öğüt alma/hatırına getirme olduğu için 'öğüt al-'a çekildi (6:126 zaten öyle). 8:57 'ibret al-' ve 56:62 'düşünüp öğüt al-' ikilemesi de tekleşti.",
       ch(TZ),True,"'öğüt al-'"),
K[13]:M("birlestir","Bir önceki 'tetezekkerûn' / 'tezekkerûn' / 'yezzekkerûn' anahtarıyla aynı karar ('öğüt al-'); meal değişiklikleri (6:80, 7:26, 7:130, 8:57) orada verildi, çift uygulanmasın diye burada tekrarlanmadı.",
       [],True,"'öğüt al-'"),
K[14]:M("meşru","'canını al-' ve 'vefat ettir-' Türkçede eş anlamlı yerleşik karşılıklar; meal verilmediği için değişiklik önerilmedi."),
K[15]:M("meşru","Tevellâ nesneyle ('onları velî edinmek') ve nesnesiz ('yüz çevirmek') iki ayrı anlam; 5:92 'yüz çevir-' doğru."),
K[16]:M("meşru","V. bab iki anlam (velilik/yönelme ve yüz çevirme) bağlamdan; 53:29/33 'arka çevir-' a'raḍa ('yüz çevir') ile ayrım için, 70:17 adbara/tevellâ çifti de ayrılmış."),
K[17]:M("birlestir","'tetezekkerûn' / 'tezekkerûn' / 'yezzekkerûn' anahtarıyla aynı karar ('öğüt al-'); değişiklikler orada. 7:201 'tezekkerû' (şeytan dokununca Allah'ı anma) bağlamında 'hatırla-' meşru kalır.",
       [],True,"'öğüt al-'; 7:201 'hatırla-'"),
K[18]:M("meşru","6:31'de 'yahmilûn' zaten 'taşı-' olduğu için 'yezirûn' 'yüklen-'; 6:164 'teziru vâziratun' kalıbında 'taşı-'. Ayrım yerinde."),
K[19]:M("meşru","8:3/8:60 Allah yolunda infak, 8:36 inkârcıların mal harcaması; Türkçe 'infak' hayır çağrışımı taşıdığından 8:36'da 'harca-' doğal. Ancak Arapça aynı fiili 8:36 ve 8:60'ta karşıt amaçlarla kullanıyor; bu paralellik okura görünmüyor, kullanıcı değerlendirmeli.",[],False),
K[20]:M("meşru","8:25 etken 'zalemû' → 'zulmedenler', 8:60 edilgen 'lâ tuzlemûn' → 'haksızlığa uğratılmazsınız' (2:272 emsaliyle eş); çatı farkı."),
K[21]:M("meşru","'veqa'a aleyhim' (bela/öfke) 'düş-', soyut olayda (hak) 'gerçekleş-'; bağlam karşılığı."),
K[22]:M("meşru","İsim ('vâris olan') ve fiil ('miras al-') kullanımı; aynı kavram, dilbilgisel uyum."),
K[23]:M("meşru","'xalefe min ba'dihim xalfun' 'arkalarından nesil geldi', 'uxlufnî'/'xaleftumûnî' 'yerime geç-'; yapı farkı."),
K[24]:M("meşru","'xalf' 7:169'da 'nesil' (ardıl kuşak), 7:17 vb. 'arka' (mekân); iki ayrı anlam."),
}
# doğrulama
mel={x['anahtar']:x['mealler'] for x in d}
for k,v in R.items():
    for c in v['degisiklik']:
        m=mel[k].get(c['ayet']); assert m, (k,c)
        assert m.count(c['eski'])==1,(k,c,m.count(c['eski']))
json.dump(R,open('cikti.json','w'),ensure_ascii=False,indent=1)
