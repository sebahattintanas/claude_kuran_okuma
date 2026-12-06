# E4 ikil taramasi (md. 55k): mealde kaybolan ikilligi en kucuk degisiklikle geri getirir.
import json,sys
P='notlar/okuma_metni.json'
D={
'2:36':[("Şeytan onları oradan kaydırdı ve içinde bulundukları yerden","Şeytan ikisini oradan kaydırdı ve içinde bulundukları yerden ikisini")],
'4:35':[("Onlar ıslah isterlerse","İkisi ıslah isterse")],
'4:128':[("düzeltmelerinde onlara bir günah","düzeltmelerinde ikisine bir günah")],
'4:130':[("Eğer ayrılırlarsa","Eğer ikisi ayrılırsa")],
'4:135':[("Allah onlara daha yakındır","Allah ikisine de daha yakındır")],
'5:38':[("ellerini kesin","ikisinin ellerini kesin")],
'5:75':[("Yemek yerlerdi.","İkisi de yemek yerdi.")],
'6:146':[("sırtlarının ya da","ikisinin sırtlarının ya da"),("onların iç yağlarını","ikisinin iç yağlarını")],
'7:21':[("Onlara yemin etti: Ben gerçekten size","İkisine yemin etti: Ben gerçekten ikinize")],
'7:22':[("Böylece onları aldatışla","Böylece ikisini aldatışla"),("Rableri onlara seslendi: Size o ağacı yasaklamadım mı ve size demedim mi: Şeytan gerçekten sizin için","Rableri ikisine seslendi: İkinize o ağacı yasaklamadım mı ve ikinize demedim mi: Şeytan gerçekten ikiniz için")],
'7:23':[("Dediler ki:","İkisi dedi ki:")],
'7:46':[("Aralarında bir perde","İkisinin arasında bir perde")],
'7:50':[("Allah bunları kâfirlere","Allah ikisini kâfirlere")],
'7:189':[("Rableri Allah'a dua ettiler","ikisi Rableri Allah'a dua etti")],
'7:190':[("Onlara iyi bir çocuk verince, onlara verdiği şeyde O'na ortaklar kıldılar.","İkisine iyi bir çocuk verince, ikisi kendilerine verdiği şeyde O'na ortaklar kıldı.")],
'11:43':[("Aralarına dalga girdi","İkisinin arasına dalga girdi")],
'12:37':[("Dedi ki: Size rızık","Dedi ki: İkinize rızık"),("ne olduğunu size mutlaka","ne olduğunu ikinize mutlaka")],
'18:64':[("geri döndüler","ikisi geri döndü")],
'18:65':[("Orada, kullarımızdan bir kul buldular","Orada ikisi kullarımızdan bir kul buldu")],
'18:74':[("Yine yola koyuldular. Bir oğlan çocuğuyla karşılaştıklarında","Yine ikisi yola koyuldu. Bir oğlan çocuğuyla karşılaştıklarında")],
'18:77':[("Yine yola koyuldular. Bir kasaba halkına vardıklarında onlardan yiyecek istediler; onları konuk","Yine ikisi yola koyuldu. Bir kasaba halkına vardıklarında onlardan yiyecek istediler; ikisini konuk"),("Orada yıkılmak üzere olan bir duvar buldular","Orada ikisi yıkılmak üzere olan bir duvar buldu")],
'18:81':[("Rablerinin ona karşılık kendilerine","Rablerinin ona karşılık ikisine")],
'20:45':[("Dediler ki:","İkisi dedi ki:")],
'20:46':[("Korkmayın; ben sizinle","İkiniz de korkmayın; ben ikinizle")],
'20:49':[("sizin Rabbiniz kim","ikinizin Rabbi kim")],
'20:117':[("Sakın sizi cennetten","Sakın ikinizi cennetten")],
'20:123':[("Hepiniz oradan inin","İkiniz oradan inin")],
'21:30':[("biz onları ayırdık","biz ikisini ayırdık")],
'21:78':[("hüküm veriyorlardı","ikisi hüküm veriyordu")],
'27:15':[("Dediler:","İkisi dedi:")],
'28:8':[("Hâmân ve orduları","Hâmân ve ikisinin orduları")],
'28:35':[("ve size öyle bir yetki vereceğiz ki size ulaşamayacaklar. Âyetlerimizle, siz ve","ve ikinize öyle bir yetki vereceğiz ki ikinize ulaşamayacaklar. Âyetlerimizle, siz ikiniz ve")],
'35:41':[("Eğer kayarlarsa, O'ndan sonra onları","Eğer ikisi kayarsa, O'ndan sonra ikisini")],
'44:39':[("Onları ancak hak ile","İkisini ancak hak ile")],
'55:6':[("Yıldız ve ağaç secde ederler.","Yıldız ve ağaç, ikisi de secde eder.")],
'55:20':[("Aralarında bir engel var; birbirine taşmıyorlar.","İkisinin arasında bir engel var; ikisi de birbirine taşmıyor.")],
'55:35':[("Üzerinize ateşten","İkinizin üzerine ateşten"),("kendinizi kurtaramazsınız","ikiniz de kendinizi kurtaramazsınız")],
}
om=json.load(open(P,encoding='utf-8'))
log=[]
for k,reps in D.items():
    s=k.split(':')[0]; v=om[s][k]; m=v['meal']
    for a,b in reps:
        assert m.count(a)==1,(k,a,m.count(a)); m=m.replace(a,b)
    log.append({'ayet':k,'eski':v['meal'],'yeni':m}); v['meal']=m
json.dump(log,open('tablolar/e4e_ikil_kararlari.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(P,'w',encoding='utf-8').write(json.dumps(om,ensure_ascii=False,separators=(',',':')))
print(len(log),'ayet')
