import json
P='/home/claude/e2_tur/parti_09/'
d=json.load(open(P+'girdi.json'))
# iman et- birleştirmesi: ayet -> [(eski,yeni)]
IM={
 '6:12':[('onlar inanmazlar.','onlar iman etmezler.')],
 '6:20':[('onlar inanmazlar.','onlar iman etmezler.')],
 '6:25':[('ona inanmazlar','ona iman etmezler')],
 '6:99':[('inanan bir kavim','iman eden bir kavim')],
 '6:109':[('mutlaka inanacaklarına','mutlaka iman edeceklerine'),('inanmayacaklarını','iman etmeyeceklerini')],
 '6:110':[('evvelce inanmadıkları','evvelce iman etmedikleri')],
 '6:113':[('Âhirete inanmayanların','Âhirete iman etmeyenlerin')],
 '6:125':[('inanmayanların üzerine','iman etmeyenlerin üzerine')],
 '6:154':[('kavuşacaklarına inanırlar','kavuşacaklarına iman ederler')],
 '7:27':[('inanmayanlara dostlar','iman etmeyenlere dostlar')],
 '7:156':[('âyetlerimize inananlara','âyetlerimize iman edenlere')],
 '4:46':[('azı dışında inanmazlar','azı dışında iman etmezler')],
 '4:155':[('azı dışında inanmazlar','azı dışında iman etmezler')],
 '8:55':[('onlar inanmazlar.','onlar iman etmezler.')],
 '8:20':[('Ey inananlar!','Ey iman edenler!')],
 '8:24':[('Ey inananlar!','Ey iman edenler!')],
 '8:27':[('Ey inananlar!','Ey iman edenler!')],
 '8:29':[('Ey inananlar!','Ey iman edenler!')],
}
IMG=("Aynı âmene/yu'minu fiili 'iman et-' ve 'inan-' ile verilmiş; olumsuz/geniş zamanda 'inan-', geçmiş/sıfat-fiilde 'iman et-' "
     "dağılımı okura iki ayrı kavram izlenimi veriyor (8:15 'Ey iman edenler' / 8:20 'Ey inananlar'). Kavram terimi 'iman et-' seçildi. "
     "2:75 'size inanacaklarını' (âmene li-: birine inanmak/güvenmek) bağlam istisnası olarak bırakıldı.")
manual={
 0:("meşru","","'ahaze' nesneyi almak (ziynet, silah, tedbir) ve azabın kavmi 'yakala-'ması bağlamdan; 'xuzû bi-quvve' 'sıkıca tutun' kalıp karşılığı.",[],True),
 1:("meşru","","'kassa' ayetleri anlatmak (6:130, 7:35) ile hakkı bildirmek/söylemek (6:57) bağlam farkı; görülen meallerde tutarlı 'anlat-'.",[],True),
 2:("meşru","","Etken (8:65-66 'üstün gel-') ve edilgen (8:36 'yuğlebûn' → 'yenil-') çatı farkı; Türkçede edilgen 'üstün gelinecekler' yerine 'yenil-' doğru anlamı veriyor.",[],True),
 3:("meşru","","'etâ' yalın 'gel-', 'bi' ile geçişli 'getir-' (5:108, 5:52, 2:258, 40:78); dilbilgisel zorunluluk.",[],True),
 4:("meşru","","'be'ase' gönder- (azap, elçi; 6:65), dirilt- (ölüm sonrası), uyandır- (uykudan, 6:60) — fiilin bağlama göre üç ayrı gerçek anlamı.",[],True),
 5:("meşru","","'yeb'asu' uykudan uyandırma (6:60) ve ölümden diriltme (6:36) bağlam farkı.",[],True),
 6:("meşru","","'yed' tek başına 'el'; 'beyne yedeyhi' kalıbı 'önündeki' / 'kaddemet eydî' 'elleriyle önden gönderdikleri' — kalıp karşılığı.",[],True),
 7:("birlestir","ilet-","Aynı 'lâ yehdî'l-kavme'l-…' kalıbı 2:258'de 'doğru yola iletmez', 5:108'de 'yol göstermez' verilmiş; diğer bütün 'yehdî' geçişleri 'ilet-'. Tek karşılık 'ilet-'.",
     [{"ayet":"5:108","eski":"fâsık kavme yol göstermez","yeni":"fâsık kavmi doğru yola iletmez"}],True),
 18:("meşru","","Aynı 'en yuhiqqa'l-haqqa' yapısının mastar / isim-fiil ile cümle içi uyarlanması; anlam aynı, kelime aynı ('gerçekleştir-').",[],True),
 19:("birlestir","harca-","'enfeqa' 8:3'te 'infak et-', 8:36 ve inananların harcamasını anlatan 2:261-274, 3:134'te 'harca-'; 'infak' ayrı bir kavram izlenimi veriyor, ayrım inanan/inkârcı çizgisini de tutmuyor. Tek karşılık 'harca-'.",
     [{"ayet":"8:3","eski":"rızıktan infak ederler","yeni":"rızıktan harcarlar"}],True),
 23:("meşru","","'evrese' (miras kıl-/bırak-) etken ve edilgen (ûristumû) çatıya göre uyarlanmış; meal görülmediği için değişiklik yok.",[],False),
 24:("birlestir","süslü göster-","Aynı 'zeyyene' fiili 6:108'de (özne Allah) 'süsledik', 6:43, 6:137, 8:48'de (özne şeytan/ortaklar) 'süslü göster-'; özneye göre farklı karşılık metne olmayan bir ayrım ekliyor. Tek karşılık 'süslü göster-'.",
     [{"ayet":"6:108","eski":"kendi amelini süsledik","yeni":"kendi amelini süslü gösterdik"}],True),
}
VAHY={'6:19':('vahyolundu','vahyedildi'),'6:50':('vahyolunana','vahyedilene'),'6:106':('vahyolunana','vahyedilene'),
      '7:203':('vahyolunana','vahyedilene'),'43:43':('vahyolunana','vahyedilene')}
VG=("'vahyedil-' ve 'vahyolun-' aynı edilgen 'ûhiye/yûhâ' için eş karşılık; tek biçim 'vahyedil-' seçildi. "
    "6:112 şeytanların birbirine 'fısılda-'ması bağlam karşılığı olarak kalır (etken 8:12 'vahyediyordu' korunur).")
out={}
for i,x in enumerate(d):
    k=x['anahtar']; m=x['mealler']
    if 8<=i<=17:
        ch=[]
        for a,lst in IM.items():
            if a in m:
                for e,y in lst: ch.append({"ayet":a,"eski":e,"yeni":y})
        out[k]={"karar":"birlestir","secim":"iman et-","gerekce":IMG,"degisiklik":ch,"emin":True}
    elif 20<=i<=22:
        ch=[{"ayet":a,"eski":e,"yeni":y} for a,(e,y) in VAHY.items() if a in m]
        out[k]={"karar":"birlestir","secim":"vahyedil- (6:112 'fısılda-' bağlam olarak kalır)","gerekce":VG,"degisiklik":ch,"emin":True}
    else:
        kr,s,g,ch,em=manual[i]
        out[k]={"karar":kr,"secim":s,"gerekce":g,"degisiklik":ch,"emin":em}
# doğrula
for i,x in enumerate(d):
    for c in out[x['anahtar']]['degisiklik']:
        t=x['mealler'][c['ayet']]; n=t.count(c['eski'])
        assert n==1,(x['anahtar'],c,n)
json.dump(out,open(P+'cikti.json','w'),ensure_ascii=False,indent=1)
r=json.load(open(P+'cikti.json'))
from collections import Counter
print(len(d),len(r),set(x['anahtar'] for x in d)==set(r))
print(Counter(v['karar'] for v in r.values()),sum(len(v['degisiklik']) for v in r.values()),sum(not v['emin'] for v in r.values()))
