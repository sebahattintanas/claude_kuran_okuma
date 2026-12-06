import json
d=json.load(open('girdi.json'))
K=[x['anahtar'] for x in d]
M={}
def m(i,g): M[K[i]]={"karar":"meşru","secim":"","gerekce":g,"degisiklik":[],"emin":True}
m(0,"Farklı anlam: kapı/bereket 'aç-' (6:44) ile 'iftah beynenâ' 'aramızda hüküm ver-' ve fetih bağlamı; bağlamdan doğru.")
m(1,"8:25/8:39/8:73 kuşatıcı fitne-kargaşa; 8:28 (=64:15) mal ve çocuk için 'sınav'; bağlam karşılığı, emsalle bayt eş.")
m(2,"'hükmet-' (Allah'ın dilediğini buyurması, 5:1; hakemlerin karar vermesi 5:95) ile 'hüküm ver-' (aralarında yargılama) eşanlamlı ve bağlama göre; okur ayrı kavram sanmaz.")
m(3,"7:189 'hamelet hamlen' yük yüklenme; 7:176 'in tahmil aleyhi' üzerine varma/saldırma; ayrı anlamlar.")
m(4,"'hak' ad olarak (8:8 hakkı gerçekleştirme, 5:116 hakkım olmayan); 8:32 doğruluğu sorgulanan söz 'gerçek' ve zarf 'gerçekten'; bağlam karşılığı.")
m(5,"Özel ad 'Haram Ev', sıfat 'haram ay', çoğul 'hurum' 'ihramlı'; dilbilgisel/bağlamsal ayrım.")
m(8,"'kurban'/'kurbanlık' aynı hayvanı anlatır, okur ayrı kavram sanmaz; 5:95 'kurban olarak' ifadesi doğal.")
m(13,"Ad 'hudâ' kitap/söz yüklemi olunca 'yol gösterici' (45:11), mutlak kullanımda 'doğru yol'; bağlam karşılığı.")
m(14,"'kull unâs' 'her topluluk' (çoğul grup) ile tekil 'insan'; farklı anlam.")
m(15,"5:110 İsrâiloğullarını alıkoyma, 48:24 elleri çekme; nesneye göre Türkçe fiil, anlam aynı yönde ve açık.")
m(16,"'her' + ad, tek başına 'herkes'; Türkçe dilbilgisi gereği.")
for i in (17,18,19,20): m(i,"8:39 'lâ tekûne fitnetun' olumsuz varlıkta 'kal-' (talimattaki örnek); öteki yerlerde 'ol-'.")
m(21,"Fiil kökenli 'kefarû' 'inkâr eden(ler)', ad 'kâfir(ûn)' 'kâfir'; biçim ayrımını izliyor, meal görülmedi.")
for i in (22,23,24): m(i,"'leyse' varlık bildiren yapıda (lehum/aleynâ ...) 'yok', yüklem olumsuzlamada 'değil'; Türkçe dilbilgisi gereği.")
SEC="doğru yola ilet- (hedefi söylenmeyen mutlak kullanım); açık hedefli (sırât/sebîl/ruşd) kullanımda 'ilet-'"
D730={"ayet":"7:30","eski":"Bir bölüğe yol gösterdi","yeni":"Bir bölüğe doğru yola iletti"}
D3937={"ayet":"39:37","eski":"Allah kimi yola iletirse","yeni":"Allah kimi doğru yola iletirse"}
D6411={"ayet":"64:11","eski":"onun kalbine yol gösterir","yeni":"onun kalbini doğru yola iletir"}
G="Aynı mutlak hidayet 'doğru yola ilet-' (6:84, 7:155) ile 'yol göster-'/'yola ilet-' arasında bölünmüş; okur irşad ile hidayeti ayrı kavram sanabilir. 7:30 'sapkınlık'la karşıt, 6:84 ile aynı yapı. 7:100 'e ve lem yehdi' (açık olmadı mı) ayrı anlam, dokunulmadı; 7:159/7:181 'hakla ileten' korunur."
for i in (6,7):
  M[K[i]]={"karar":"birlestir","secim":SEC,"gerekce":G,"degisiklik":[D730,D3937,D6411],"emin":True}
for i in (9,10,11,12):
  M[K[i]]={"karar":"birlestir","secim":SEC,"gerekce":G,"degisiklik":[D730],"emin":True}
# doğrulama
for x in d:
  for c in M[x['anahtar']]['degisiklik']:
    t=x['mealler'][c['ayet']]; assert t.count(c['eski'])==1,(x['anahtar'],c)
json.dump(M,open('cikti.json','w'),ensure_ascii=False,indent=1)
R=json.load(open('cikti.json'))
from collections import Counter
print(len(K),len(set(K)),len(R),set(K)==set(R),Counter(v['karar'] for v in R.values()),sum(len(v['degisiklik']) for v in R.values()),sum(not v['emin'] for v in R.values()))
