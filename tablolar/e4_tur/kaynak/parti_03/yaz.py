import json
M=lambda g:{"karar":"meşru","secim":"","gerekce":g,"degisiklik":[],"emin":True}
o={
"E4-041":M("radd (4:59 ruddûhu, 4:83 raddûhu) iki yerde de 'götür-'; anlaşmazlığı mercie havale bağlamında doğru, tutarlı."),
"E4-042":M("itma'nentum (4:103) korku namazı bağlamında 'güvene kavuş-' doğru; 'huzura er-' bağlamı kaçırır."),
"E4-043":M("ulu'l-emr kalıp terim 'emir sahipleri'; 'iş' okuması mümkün ama kalıp ifadede yerleşik karşılık okuru yanıltmaz."),
"E4-044":M("4:83 'emrun mine'l-emn' haber/mesele bağlamı ('bir haber'), 'ulu'l-emr' kalıp terim; farklılık bağlamdan."),
"E4-045":{"karar":"birlestir","secim":"hakem (ḥ-k-m: hükmet- / hakem kıl- / hakemliğine başvur-)","gerekce":"4:60 yatahâkemû 'başvur-' ile verilince 4:58 'hükmet-' ve 4:65 'hakem kıl-' ile kök bağı ve yargı anlamı kayboluyor.","degisiklik":[{"ayet":"4:60","eski":"Tâğûta başvurmak istiyorlar","yeni":"Tâğûtun hakemliğine başvurmak istiyorlar"}],"emin":True},
"E4-046":M("naṣîb 'pay', kifl 'yük' — ayrı lemmalar ayrı karşılık; 4:85'te iyi/kötü karşıtlığını doğru veriyor."),
"E4-047":M("4:100 waqa'a 'Allah'a düşmüştür' Türkçe deyim olarak 'sabit/üzerine kalmış' anlamını veriyor; ecr tutarlı 'ödül' (4:67, 4:95)."),
"E4-048":M("4:92 yaṣṣaddaqû diyet bağlamında 'bağışla-' doğru anlamı veriyor."),
"E4-049":{"karar":"ayir","secim":"ṣ-l-y (nuṣlî) → 'yasla-'; d-kh-l (nudkhil) → 'sok-'","gerekce":"4:56 nuṣlîhim ile 4:57 nudkhiluhum ikisi de 'sokacağız' — ateşe yaslama/yakma ile cennete sokma iki ayrı fiil, ardışık ayetlerde okur aynı fiil sanıyor.","degisiklik":[{"ayet":"4:56","eski":"bir ateşe sokacağız","yeni":"bir ateşe yaslayacağız"}],"emin":True},
"E4-050":M("ḍarabtum fi'l-arḍ / fî sebîli'llah 4:94 ve 4:101'de tutarlı 'sefere çık-'; bağlama uygun."),
"E4-051":M("4:98 lâ yahtedûne sebîlen 'bir yol bulamayan' bağlamda çıkış yolu anlamını doğru veriyor."),
"E4-052":M("4:95 uli'ḍ-ḍarar bağlamda özür/engel; 'engel sahibi' doğru, 'zarar' yanıltır."),
"E4-053":M("ğayra musma'in iki yönlü (beddua / hakaret) okunabilir; 'dinletilmeyesice' bu çift anlamı koruyor."),
"E4-054":M("4:85 dünyevi aracılık bağlamı ('güzel/kötü aracılık'); 'aracılık' doğru, terim 'şefaat' ahiret bağlamına kalabilir."),
"E4-055":M("şuhedâ 4:69'da 'şahitler', 4:79 şehîd 'şahit' ile tutarlı; 'şehit' teknik anlamı metne erken yükler."),
"E4-056":{"karar":"meşru","secim":"","gerekce":"tevfîk 11:88'de 'başarı' bağlama uygun; 4:62/4:35 meali girdide yok, karşılaştırma yapılamadı — değişiklik yok.","degisiklik":[],"emin":False},
"E4-057":M("ekhaḏa 4:71 ve 4:102'de tutarlı 'al-'; sorun yok."),
"E4-058":{"karar":"birlestir","secim":"ihtiyat tedbiri","gerekce":"ḥiḏr 4:102'de iki kez 'ihtiyat tedbiri', 4:71'de 'korunma tedbiri' — aynı lemma; tek karşılık.","degisiklik":[{"ayet":"4:71","eski":"korunma tedbirinizi alın","yeni":"ihtiyat tedbirinizi alın"}],"emin":True},
"E4-059":M("ja'ala 4:75'te 'kıl-' doğru ve tutarlı."),
"E4-060":M("4:83 radd 'götür-', 4:59 ile tutarlı (E4-041 ile aynı karar)."),
}
g=json.load(open('girdi.json'))
for x in g:
  for d in o[x['anahtar']]['degisiklik']:
    assert d['eski'] in x['mealler'][d['ayet']] and x['mealler'][d['ayet']].count(d['eski'])==1
json.dump(o,open('cikti.json','w'),ensure_ascii=False,indent=1)
c=json.load(open('cikti.json'))
print(len(g),len(c),set(x['anahtar'] for x in g)==set(c))
from collections import Counter
print(Counter(v['karar'] for v in c.values()),sum(len(v['degisiklik']) for v in c.values()),sum(not v['emin'] for v in c.values()))
