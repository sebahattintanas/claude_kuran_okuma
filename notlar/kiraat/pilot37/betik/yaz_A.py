import sys, json, collections, unicodedata
sys.path.insert(0, '/home/claude/claude_kuran_okuma/betikler')
import metin_taban as m
OUT='/tmp/claude-0/-home-claude-claude-kuran-okuma/f5b7e83c-1418-591d-bc93-87350bc863f4/scratchpad/kiraat37/okuyucu_A.json'
W=collections.defaultdict(str)
for l in open('/home/claude/claude_kuran_okuma/veri/morph.txt',encoding='utf-8'):
    p=l.rstrip('\n').split('\t'); s,a,k,_=p[0].split(':')
    if s=='37': W[(int(a),int(k))]+=p[1]
def adr(a, ks):
    """morph kelime no listesi -> morph adresleri, ayet token sırası, hafs biçimi (betikle)."""
    toks=m.metin(37,a,'ana').split(' ')
    mor=[];tok=[];bic=[]
    for k in ks:
        w=W[(a,k)]; mor.append(f"37:{a}:{k}")
        # morph kelimesini token(lar)la eşle: boşluksuz karşılaştırma, işaretsiz
        ws=w.replace(' ','')
        found=None
        for i in range(len(toks)):
            for j in range(i,min(i+2,len(toks))):
                cand=''.join(toks[i:j+1])
                if unicodedata.normalize('NFC',cand).replace('ۢ','').replace('۬','').replace('ۭ','')==unicodedata.normalize('NFC',ws).replace('ۢ','').replace('۬','').replace('ۭ',''):
                    if found is None: found=list(range(i+1,j+2))
        if found is None:
            # tanwin-dur işaretleri farkı: önek eşleşmesi
            for i,t in enumerate(toks):
                if t.startswith(ws) or ws.startswith(t): found=[i+1]; break
        tok.append(found); bic.append(' '.join(toks[x-1] for x in found))
    return {"morph":mor,"token":tok}, ' | '.join(bic), m.sha_metin(m.metin(37,a,'ana'))
K=lambda s,sat: {"kod":"K1","baski":"ed-Dabbâ' / DKİ","cilt":2,"sayfa":s,"satir_yaklasik":sat,
  "dosya_sha256":"bc28da0bc0005463ac8efbd9dbc38e16efeec2cb36f549a476f65f79be90ff9c"}
ON=["Nâfi'","İbn Kesîr","Ebû Amr","İbn Âmir","Âsım","Hamza","Kisâî","Ebû Ca'fer","Ya'kûb","Halef (el-Âşir)"]
def bakun(cikar, ek=None):
    r=[x for x in ON if x not in cikar]
    if ek: r=[ek.get(x,x) for x in r]
    return r
KAR=[]
def kay(ayet, ks, **kw):
    if ks:
        ka,hb,sha=adr(ayet,ks)
    else:
        ka,hb,sha=None,None,None
    r={"id":None,"ayet":f"37:{ayet}" if isinstance(ayet,int) else ayet,"kelime_adresi":ka,"hafs_bicim":hb,"hafs_metin_sha":sha}
    r.update(kw); r.setdefault("tarik","Neşr"); r.setdefault("dogrulama","sayfada_okundu_A")
    KAR.append(r)
def kay_cok(ayetler, ks, **kw):
    """aynı atıf birden çok ayete düşüyorsa: tek kayıt, adres listesi."""
    ka={"morph":[],"token":[]};hb=[];sha={}
    for a in ayetler:
        x,b,s=adr(a,ks); ka["morph"]+=x["morph"]; ka["token"]+=x["token"]; hb.append(f"{a}: {b}"); sha[f"37:{a}"]=s
    r={"id":None,"ayet":[f"37:{a}" for a in ayetler],"kelime_adresi":ka,"hafs_bicim":' ; '.join(hb),"hafs_metin_sha":sha}
    r.update(kw); r.setdefault("tarik","Neşr"); r.setdefault("dogrulama","sayfada_okundu_A")
    KAR.append(r)
TB="tariften_turetildi (kaynak harekesiz; biçim tarif cümlesinden okuyucu A'ca kuruldu)"
BAK="الباقون — açılım okuyucu A'nın çıkarımıdır: aynı cümlede adı geçenler dışında kalan on imam (râvî düzeyinde ayrılan imamın öteki râvîsi dahil)"

# ---- s. 356 ----
kay_cok([1,2,3],[1,2], fark_turu="atif", usul=True, usul_alani="idgâm-ı kebîr",
  farkli_okuyus={"bicim":None,"tarif_ar":"تقدم موافقة حمزة لأبي عمرو في إدغام (والصافات صفا فالزاجرات زجرا فالتاليات ذكرا) من باب الإدغام الكبير"},
  atif={"metin_ar":"تقدم ... من باب الإدغام الكبير","bab":"باب الإدغام الكبير"},
  okuyan=[{"ad_ar":"حمزة","ad_tr":"Hamza"},{"ad_ar":"أبو عمرو","ad_tr":"Ebû Amr"}], okuyan_duzeyi="imam",
  kaynak=K(356,"15-16"), not_="İçerik çözülmedi (atıf). Adres: üç ayette 1.-2. kelime (idgâm kelime sınırında).")
kay(6,[5], fark_turu="ferş-hareke",
  farkli_okuyus={"bicim":"بِزِينَةِ","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (بزينة) فقرأ عاصم وحمزة بالتنوين وقرأ الباقون بغير تنوين"},
  okuyan=[{"ad_ar":"الباقون","ad_tr":"el-bâkûn","acilim":bakun(["Âsım","Hamza"]),"acilim_notu":BAK}], okuyan_duzeyi="imam",
  hafs_ile_okuyan=[{"ad_ar":"عاصم وحمزة","ad_tr":["Âsım","Hamza"]}], kaynak=K(356,"16-17"))
kay(6,[6], fark_turu="ferş-hareke",
  farkli_okuyus={"bicim":"ٱلْكَوَاكِبَ","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (الكواكب) فروى أبو بكر بنصب الباء وقرأ الباقون بخفضها"},
  okuyan=[{"ad_ar":"أبو بكر","ad_tr":"Âsım / Şu'be (Ebû Bekr)"}], okuyan_duzeyi="ravi",
  hafs_ile_okuyan=[{"ad_ar":"الباقون","ad_tr":"el-bâkûn (Ebû Bekr dışındakiler)"}], kaynak=K(356,"17-18"),
  not_="Şu'be önceki maddeye göre تنوين ile okur (Âsım); kaynak iki maddeyi ayrı veriyor, birleşik biçim kurulmadı.")
kay(8,[2], fark_turu="ferş-harf",
  farkli_okuyus={"bicim":"يَسْمَعُونَ","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (لا يسمعون) فقرأ حمزة والكسائي وخلف وحفص بتشديد السين والميم وقرأ الباقون بتخفيفهما"},
  okuyan=[{"ad_ar":"الباقون","ad_tr":"el-bâkûn","acilim":bakun(["Hamza","Kisâî","Halef (el-Âşir)"],{"Âsım":"Âsım / Şu'be"}),"acilim_notu":BAK}],
  okuyan_duzeyi="imam (Âsım için râvî düzeyinde ayrım: Hafs şeddeli, Şu'be bâkûn içinde)",
  hafs_ile_okuyan=[{"ad_ar":"حمزة والكسائي وخلف وحفص","ad_tr":["Hamza","Kisâî","Halef (el-Âşir)","Âsım / Hafs"]}], kaynak=K(356,"18-19"),
  not_="Tür: şedde (teşdîd / tahfîf) — plan enumunda ayrı değer yok; ferş-harf seçildi (sîn ve mîm şeddesi = harf ikizlemesi). Sîga farkı (tefe''ul / sülâsî) da sayılabilir; tür etiketi denetime açık.")
kay_cok([11,149],[1], fark_turu="atif",
  farkli_okuyus={"bicim":None,"tarif_ar":"وتقدم (فاستفتهم) لرويس في أم القرآن"},
  atif={"metin_ar":"وتقدم (فاستفتهم) لرويس في أم القرآن","bab":"أم القرآن (Fâtiha ferşi / orada anlatılan bölüm)"},
  okuyan=[{"ad_ar":"رويس","ad_tr":"Ya'kûb / Ruveys"}], okuyan_duzeyi="ravi", kaynak=K(356,"20"),
  belirsiz={"var":True,"neden":"Kaynak hangi geçişi kastettiğini (ya da 'الموضعين') söylemiyor; sûrede kelime iki kez geçiyor (37:11, 37:149). İki adres de yazıldı, seçim yapılmadı."})
kay(12,[2], fark_turu="ferş-hareke",
  farkli_okuyus={"bicim":"عَجِبْتُ","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (بل عجبت) فقرأ حمزة والكسائي وخلف بضم التاء وقرأ الباقون بفتحها"},
  okuyan=[{"ad_ar":"حمزة والكسائي وخلف","ad_tr":["Hamza","Kisâî","Halef (el-Âşir)"]}], okuyan_duzeyi="imam",
  hafs_ile_okuyan=[{"ad_ar":"الباقون","ad_tr":"el-bâkûn"}], kaynak=K(356,"20-21"))
kay_cok([16,53],[1,6], fark_turu="atif", usul=True, usul_alani="hemze (iki hemze bir kelimede)",
  farkli_okuyus={"bicim":None,"tarif_ar":"وتقدم (أإذا متنا، أإنا) في الموضعين من باب الهمزتين من كلمة"},
  atif={"metin_ar":"وتقدم (أإذا متنا، أإنا) في الموضعين من باب الهمزتين من كلمة","bab":"باب الهمزتين من كلمة"},
  okuyan=[], okuyan_duzeyi="belirtilmemiş", kaynak=K(356,"21 → 357:1"),
  not_="'الموضعين' = sûrede أَءِذَا مِتْنَا ... أَءِنَّا dizisinin geçtiği iki ayet (37:16, 37:53) betikle bulundu; 37:52 أَءِنَّكَ kaynakta anılmıyor, eklenmedi. Madde s. 356 son satırdan s. 357 ilk satıra taşıyor.")
# ---- s. 357 ----
kay(17,[1], fark_turu="ferş-hareke",
  farkli_okuyus={"bicim":"أَوْ ءَابَآؤُنَا","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (أو آباؤنا) هنا وفي الواقعة فقرأ أبو جعفر وابن عامر وقالون بإسكان الواو فيهما"},
  okuyan=[{"ad_ar":"أبو جعفر","ad_tr":"Ebû Ca'fer"},{"ad_ar":"ابن عامر","ad_tr":"İbn Âmir"},{"ad_ar":"قالون","ad_tr":"Nâfi' / Kâlûn"}],
  okuyan_duzeyi="karma (imam + râvî)", hafs_ile_okuyan=[{"ad_ar":"الأزرق عن ورش ... وكذلك قرأ الباقون","ad_tr":"Verş / el-Ezrak tarîki + el-bâkûn (vâv fethalı)"}],
  kaynak=K(357,"1-2"), not_="Aynı madde Vâkıa (56:48) için de; burada yalnız 37:17 kaydedildi. Tür: vâv harekesi (atıf vâvı fethalı istifhâm / sâkin 'ev'); ferş-hareke.")
kay(17,[1], fark_turu="ferş-hareke", usul=True, usul_alani="hemzenin naklî (Verş / el-İsbahânî)",
  farkli_okuyus={"bicim":"أَوَ ابَآؤُنَا (vâv sâkin + hemzenin harekesi naklen vâva)","bicim_kaynagi":TB+"; nakil ile ortaya çıkan ses biçimi","tarif_ar":"واختلف عن ورش فروى الأصبهاني عنه كذلك إلا أنه بنقل حركة الهمزة بعدها إليها كسائر السواكن. وروى الأزرق عنه فتح الواو وكذلك قرأ الباقون في الموضعين"},
  okuyan=[{"ad_ar":"الأصبهاني عن ورش","ad_tr":"Nâfi' / Verş / el-İsbahânî tarîki"}], okuyan_duzeyi="tarik",
  hafs_ile_okuyan=[{"ad_ar":"الأزرق عن ورش، والباقون","ad_tr":"Verş / el-Ezrak tarîki + el-bâkûn"}], kaynak=K(357,"2-4"),
  belirsiz={"var":True,"neden":"Biçim alanı: İsbahânî'nin okuyuşu temelde 'ev' (sâkin) + nakil; nakilden sonra yüzey sesinde vâv harekeli olur. Kaynak harekeli yazmıyor; gösterilen biçim yaklaşık yazımdır, okuyuş farkı tarif cümlesindeki gibidir."})
kay(18,[2], fark_turu="atif",
  farkli_okuyus={"bicim":None,"tarif_ar":"وتقدم نعم للكسائي في الأعراف"},
  atif={"metin_ar":"وتقدم نعم للكسائي في الأعراف","bab":"سورة الأعراف (ferş)"},
  okuyan=[{"ad_ar":"الكسائي","ad_tr":"Kisâî"}], okuyan_duzeyi="imam", kaynak=K(357,"5"))
kay(25,[4], fark_turu="atif",
  farkli_okuyus={"bicim":None,"tarif_ar":"وتقدم (لا تناصرون) لأبي جعفر والبزي في البقرة"},
  atif={"metin_ar":"وتقدم (لا تناصرون) لأبي جعفر والبزي في البقرة","bab":"سورة البقرة (ferş; Bezzî tâ'ları)"},
  okuyan=[{"ad_ar":"أبو جعفر","ad_tr":"Ebû Ca'fer"},{"ad_ar":"البزي","ad_tr":"İbn Kesîr / Bezzî"}], okuyan_duzeyi="karma (imam + râvî)", kaynak=K(357,"5-6"),
  not_="'bab' alanındaki 'Bezzî tâ'ları' açıklaması kaynakta yok; kaynak yalnız 'في البقرة' diyor. (Açıklama okuyucu A'nın notudur, içerik değildir.)")
kay_cok([40,74,128,160,169],[4], fark_turu="atif",
  farkli_okuyus={"bicim":None,"tarif_ar":"وتقدم (المخلصين) في يوسف"},
  atif={"metin_ar":"وتقدم (المخلصين) في يوسف","bab":"سورة يوسف (ferş)"},
  okuyan=[], okuyan_duzeyi="belirtilmemiş", kaynak=K(357,"6"),
  belirsiz={"var":True,"neden":"Kaynak geçiş belirtmiyor; ٱلْمُخْلَصِينَ sûrede beş kez (37:40, 74, 128, 160, 169; betikle bulundu). Hepsi adres olarak yazıldı; atfın hepsini kapsayıp kapsamadığı sayfadan çıkmıyor."})
kay(46,[3], fark_turu="atif", usul=True, usul_alani="imâle",
  farkli_okuyus={"bicim":None,"tarif_ar":"وتقدم (للشاربين) لابن ذكوان في الإمالة"},
  atif={"metin_ar":"وتقدم (للشاربين) لابن ذكوان في الإمالة","bab":"باب الإمالة"},
  okuyan=[{"ad_ar":"ابن ذكوان","ad_tr":"İbn Âmir / İbn Zekvân"}], okuyan_duzeyi="ravi", kaynak=K(357,"6-7"))
kay(47,[7], fark_turu="ferş-hareke",
  farkli_okuyus={"bicim":"يُنزِفُونَ","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (ينزفون) هنا وفي الواقعة فقرأ حمزة والكسائي وخلف بكسر الزاي فيهما، ووافقهم عاصم في الواقعة. وقرأ الباقون بفتح الزاي في الموضعين"},
  okuyan=[{"ad_ar":"حمزة والكسائي وخلف","ad_tr":["Hamza","Kisâî","Halef (el-Âşir)"]}], okuyan_duzeyi="imam",
  hafs_ile_okuyan=[{"ad_ar":"الباقون","ad_tr":"el-bâkûn (bu sûrede Âsım dahil)"}], kaynak=K(357,"7-9"),
  not_="Âsım'ın katılması yalnız Vâkıa (56:19) için; 37:47'de Âsım fethalı (bâkûn). Vâkıa kaydı bu pilotun kapsamı dışında.")
kay(94,[3], fark_turu="ferş-hareke",
  farkli_okuyus={"bicim":"يُزِفُّونَ","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (إليه يزفون) فقرأ حمزة بضم الياء وقرأ الباقون بفتحها"},
  okuyan=[{"ad_ar":"حمزة","ad_tr":"Hamza"}], okuyan_duzeyi="imam",
  hafs_ile_okuyan=[{"ad_ar":"الباقون","ad_tr":"el-bâkûn"}], kaynak=K(357,"9-10"),
  not_="Tür: yâ harekesi (if'âl / sülâsî kalıbı) — ferş-sîga da sayılabilir; etiket denetime açık.")
kay(102,[6], fark_turu="atif",
  farkli_okuyus={"bicim":None,"tarif_ar":"وتقدم فتح (يا بني) لحفص في سورة هود"},
  atif={"metin_ar":"وتقدم فتح (يا بني) لحفص في سورة هود","bab":"سورة هود (ferş)"},
  okuyan=[{"ad_ar":"حفص","ad_tr":"Âsım / Hafs"}], okuyan_duzeyi="ravi", kaynak=K(357,"10"),
  not_="Atıfta okuyan olarak Hafs'ın kendisi anılıyor (fetha Hafs'ın okuyuşu); yani farklı okuyuş öteki râvîlerdedir. İçerik çözülmedi.")
kay(102,[15], fark_turu="ferş-hareke",
  farkli_okuyus={"bicim":"تُرِى","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (ماذا ترى) فقرأ حمزة والكسائي وخلف بضم التاء وكسر الراء فيصير بعدها ياء، وقرأ الباقون بفتحهما فيصير بعد الراء ألف"},
  okuyan=[{"ad_ar":"حمزة والكسائي وخلف","ad_tr":["Hamza","Kisâî","Halef (el-Âşir)"]}], okuyan_duzeyi="imam",
  hafs_ile_okuyan=[{"ad_ar":"الباقون","ad_tr":"el-bâkûn"}], kaynak=K(357,"10-12"),
  not_="Tür: hareke + son harf (elif / yâ) ve kalıp (if'âl) — ferş-sîga da sayılabilir.")
kay(102,[15], fark_turu="usul", usul_alani="imâle / bayne bayne",
  farkli_okuyus={"bicim":None,"tarif_ar":"وهم على أصولهم في الإمالة وبين بين"},
  okuyan=[{"ad_ar":"الباقون (هم)","ad_tr":"el-bâkûn (fethalı okuyanlar), her biri kendi usûlünde"}], okuyan_duzeyi="belirtilmemiş",
  kaynak=K(357,"12"), not_="Kural kaydı; ayet bayrağına girmez (plan §1).")
kay(123,[2], fark_turu="ferş-harf",
  farkli_okuyus={"bicim":"وَإِنَّ ٱلْيَاسَ (vasılda: nûndan sonra sâkin lâm)","bicim_kaynagi":TB,
   "tarif_ar":"واختلف عن ابن عامر في (وإن إلياس) فروى البغداديون عن أصحابهم عن أصحاب ابن ذكوان كالصوري والتغلبي وأحمد بن أنس والترمذي وابن المعلى بوصل همزة (الياس) اللفظ بعد نون (ان) بلام ساكنة حالة الوصل",
   "ibtida_ar":"وأما حالة الابتداء فإن الموجهين لهذه القراءة اختلفوا في توجيهها فبعضهم وجهها على أن تكون همزة القطع وصلت والأكثرون على أن أصله (ياس) فدخلت عليه «ال» كاليسع ... فمن يقول إن همزة القطع وصلت ابتدأ بكسر الهمزة ومن يقول بالثاني ابتدأ بفتح الهمزة وهو الصواب",
   "baskilarin_okuyusu_ar":"وقرأ الباقون بقطع الهمزة مكسورة في الحالين"},
  okuyan=[{"ad_ar":"ابن عامر","ad_tr":"İbn Âmir","ihtilaf":True,
    "ayrinti":[
     "İbn Zekvân: Bağdâdîler İbn Zekvân'ın ashâbından (es-Sûrî, et-Tağlibî, Ahmed b. Enes, et-Tirmizî, İbnü'l-Muallâ) vasl rivayet eder; en-Nakkâş el-Ahfeş'ten bununla alırdı (357:13-16).",
     "ed-Dâcûnî (Şâmîlerin imamı) Hişâm ve İbn Zekvân iki rivayetinde vasl ile alırdı (357:16-17).",
     "el-Kârezînî ve başkaları: vasl; el-Kârezînî el-Mutavvi'î tarîkiyle iki vecih (vasl ve kat') (357:17-22).",
     "Ebü'l-Fazl er-Râzî ve İbnü'l-Allâf, en-Nehrevânî: İbn Âmir'den bütünüyle vasl (357:22-358:2).",
     "Irâklılardan çoğu: İbn Âmir'e bütünüyle, çoğu yalnız Hişâm'dan el-Hulvânî'yi istisna ederek; Ebü'l-Alâ el-Hulvânî ve İbnü'l-Ahrem'i, İbn Fâris el-Hulvânî ve el-Velîd'i istisna eder; Mekkî Mağribî imamlardan başkasını anmaz (358:2-6).",
     "ed-Dânî: el-Ahfeş'ten Şâmîlerin hepsinden hemz ve kat'; 'vasl İbn Zekvân'dan sahih değil' der (358:6-9); İbnü'l-Cezerî bunu reddeder (358:9-359:13).",
     "İbnü'l-Cezerî: 'وبالوجهين جميعا آخذ في رواية ابن عامر' (359:13-14)."]}],
  okuyan_duzeyi="imam (râvî / tarîk ihtilâfıyla)",
  hafs_ile_okuyan=[{"ad_ar":"الباقون","ad_tr":"el-bâkûn (kat', iki hâlde kesreli hemze)"}],
  kaynak=K("357-360","357:13 → 360:8"),
  not_="Uzun ihtilâf bahsi s. 357:13'ten s. 360:8'e uzanır. Tür: hemzetü'l-vasl / kat' (sözcük başı harf) — ferş-harf seçildi. Râvî düzeyinde kesin tek liste kaynakta yok (ihtilâf); kendi tercihi iki vecih.",
  belirsiz={"var":True,"neden":"Okuyan düzeyi: kaynak 'اختلف عن ابن عامر' diyor; hangi tarîkin hangi vecihte olduğu yukarıdaki ayrıntı kadar; tek bir râvî listesine indirgenmedi. 358 s. 2-6 satırlarındaki istisna zinciri karmaşık, özet okuyucu A'nındır."})
kay(["37:123","37:130"],None, fark_turu="kapsam_disi",
  farkli_okuyus={"bicim":None,"tarif_ar":"فقد أثبتها الإمام أبو الفضل الرازي في كتابه اللوائح أنها قراءة ابن محيصن وأبي الرجاء من غير خلاف عنهما قال وكذلك الحسن وعكرمة بخلاف عنهما وذلك في (وان الياس، وعلى الياسين) جميعا ... وقال في سورة الانعام قرأ الحسن وقتادة وابن هرمز (والياس) بوصل الهمزة"},
  okuyan=[{"ad_ar":"ابن محيصن، أبو الرجاء، الحسن، عكرمة (؛ الأنعام: الحسن وقتادة وابن هرمز)","ad_tr":"on dışı okuyucular (şâz), er-Râzî'nin el-Levâih'inden nakil"}],
  okuyan_duzeyi="on dışı", kaynak=K(359,"16-22"),
  not_="Plan §1: şâz kapsam dışı, silinmez. İbnü'l-Cezerî bunu İbn Âmir'in vaslına delil olarak naklediyor (vasl kıraatı İbn Âmir'e özgü değil). 'وعلى الياسين' ile 37:130'a da uzanıyor. En'âm (6:85) kısmı bu sûrenin dışı.")
# ---- s. 360 ----
kay(126,[1,2,3], fark_turu="ferş-hareke",
  farkli_okuyus={"bicim":"ٱللَّهُ رَبُّكُمْ وَرَبُّ","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (الله ربكم ورب) فقرأ يعقوب وحمزة والكسائي وخلف وحفص بالنصب في الأسماء الثلاثة وقرأ الباقون برفعها"},
  okuyan=[{"ad_ar":"الباقون","ad_tr":"el-bâkûn","acilim":bakun(["Ya'kûb","Hamza","Kisâî","Halef (el-Âşir)"],{"Âsım":"Âsım / Şu'be"}),"acilim_notu":BAK}],
  okuyan_duzeyi="imam (Âsım için râvî düzeyinde ayrım)",
  hafs_ile_okuyan=[{"ad_ar":"يعقوب وحمزة والكسائي وخلف وحفص","ad_tr":["Ya'kûb","Hamza","Kisâî","Halef (el-Âşir)","Âsım / Hafs"]}], kaynak=K(360,"9-10"))
kay(130,[3], fark_turu="ferş-sözcük-sınırı",
  farkli_okuyus={"bicim":"ءَالِ يَاسِينَ","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (الياسين) فقرأ نافع وابن عامر ويعقوب (آل ياسين) بفتح الهمزة والمد وقطع اللام من الياء وحدها مثل (آل يعقوب) وكذا رسمت في جميع المصاحف وقرأ الباقون بكسر الهمزة وإسكان اللام بعدها ووصلها بالياء كلمة واحدة في الحالين"},
  okuyan=[{"ad_ar":"نافع وابن عامر ويعقوب","ad_tr":["Nâfi'","İbn Âmir","Ya'kûb"]}], okuyan_duzeyi="imam",
  hafs_ile_okuyan=[{"ad_ar":"الباقون","ad_tr":"el-bâkûn"}], kaynak=K(360,"10-14"),
  not_="Ayrıca harf (hemze harekesi, med) farkı. Kaynak rasm notu: 'وكذا رسمت في جميع المصاحف' (lâm yâdan ayrı yazılmış). Düzeltilmiş tabanda Hafs biçimi iki token (إِلْ | يَاسِينَ), morph'ta tek kelime 37:130:3.")
kay(130,[3], fark_turu="belirsiz",
  farkli_okuyus={"bicim":None,"tarif_ar":"وانفرد ابن مهران بذلك عن روح فخالف فيه سائر الرواة"},
  okuyan=[{"ad_ar":"ابن مهران عن روح","ad_tr":"Ya'kûb / Ravh, İbn Mihrân tarîki (infirâd)"}], okuyan_duzeyi="tarik", kaynak=K(360,"14"),
  belirsiz={"var":True,"neden":"'بذلك' göndermesi sayfadan kesin çıkmıyor: hemen önceki cümle bâkûn'un okuyuşu (kesre + bitişik), dolayısıyla İbn Mihrân'ın Ravh'tan bâkûn gibi okuduğu anlaşılabilir; ama bu okuyucu A'nın yorumu olur. Kayıt infirâd notu olarak, okuyuş biçimi yazılmadan tutuldu."})
kay(130,[3], fark_turu="atif", usul=True, usul_alani="vakf (mersûm üzerine vakf)",
  farkli_okuyus={"bicim":None,"tarif_ar":"وتقدم في الوقف على المرسوم في وصل المقطوع أنها على قراءة هؤلاء لا يجوز قطعها فيوقف على اللام لكونها من نفس الكلمة اتفاقا وذلك مما لا نعلم فيه خلافا والله أعلم"},
  atif={"metin_ar":"وتقدم في الوقف على المرسوم في وصل المقطوع","bab":"باب الوقف على مرسوم الخط (وصل المقطوع)"},
  okuyan=[{"ad_ar":"هؤلاء","ad_tr":"belirsiz gönderme (bâkûn ya da önceki grup)"}], okuyan_duzeyi="belirtilmemiş", kaynak=K(360,"14-17"),
  belirsiz={"var":True,"neden":"'هؤلاء' hangi gruba (bâkûn mu, Nâfi'/İbn Âmir/Ya'kûb mu) gidiyor — cümle 'lâm kelimenin kendisinden' dediği için bâkûn okuyuşu akla yakın, ama sayfa açıkça söylemiyor; tahmin edilmedi."})
kay(153,[1], fark_turu="ferş-harf",
  farkli_okuyus={"bicim":"ٱصْطَفَى","bicim_kaynagi":TB,"tarif_ar":"(واختلفوا) في (اصطفى) فقرأ أبو جعفر بوصل الهمزة على لفظ الخبر فيبتدئ بهمزة مكسورة"},
  okuyan=[{"ad_ar":"أبو جعفر","ad_tr":"Ebû Ca'fer"}], okuyan_duzeyi="imam",
  hafs_ile_okuyan=[{"ad_ar":"الأزرق عن ورش ... وكذلك قرأ الباقون","ad_tr":"Verş / el-Ezrak + el-bâkûn (kat', istifhâm)"}], kaynak=K(360,"17-18"))
kay(153,[1], fark_turu="ferş-harf",
  farkli_okuyus={"bicim":"ٱصْطَفَى","bicim_kaynagi":TB,"tarif_ar":"واختلف عن ورش فروى الأصبهاني عنه كذلك وهي رواية إسماعيل بن جعفر عن نافع وروى عنه الأزرق بقطع الهمزة على لفظ الاستفهام وكذلك قرأ الباقون"},
  okuyan=[{"ad_ar":"الأصبهاني عن ورش","ad_tr":"Nâfi' / Verş / el-İsbahânî tarîki"}], okuyan_duzeyi="tarik",
  hafs_ile_okuyan=[{"ad_ar":"الأزرق عن ورش، والباقون","ad_tr":"Verş / el-Ezrak + el-bâkûn"}], kaynak=K(360,"18-20"),
  not_="Kaynak ek bilgi: bu, İsmâîl b. Ca'fer'in Nâfi'den rivayetidir (on râvî dışı tarîk adı, bilgi olarak).")
kay(155,[1,2], fark_turu="atif",
  farkli_okuyus={"bicim":None,"tarif_ar":"وتقدم (أفلا تذكرون) في الأنعام"},
  atif={"metin_ar":"وتقدم (أفلا تذكرون) في الأنعام","bab":"سورة الأنعام (ferş)"},
  okuyan=[], okuyan_duzeyi="belirtilmemiş", kaynak=K(360,"20"))
kay(163,[4], fark_turu="atif", usul=True, usul_alani="vakf",
  farkli_okuyus={"bicim":None,"tarif_ar":"وتقدم الوقف على (صال الجحيم) ليعقوب في بابه"},
  atif={"metin_ar":"وتقدم الوقف على (صال الجحيم) ليعقوب في بابه","bab":"باب الوقف (في بابه)"},
  okuyan=[{"ad_ar":"يعقوب","ad_tr":"Ya'kûb"}], okuyan_duzeyi="imam", kaynak=K(360,"20-21"),
  not_="Vakf farkı; vasıl okuyuşunu değiştirip değiştirmediği atıfta yok.")
YI="yâ'ü'l-izâfe (kaynakta 'وفيها من الإضافة ثلاث ياآت')"
kay(102,[7], fark_turu="ferş-hareke", alt_bolum=YI,
  farkli_okuyus={"bicim":"إِنِّىَ","bicim_kaynagi":TB,"tarif_ar":"(وفيها من الإضافة ثلاث ياآت) (إني أرى، إني أذبحك) فتحهما المدنيان وابن كثير وأبو عمرو"},
  okuyan=[{"ad_ar":"المدنيان","ad_tr":"el-Medeniyyân","acilim":["Nâfi'","Ebû Ca'fer"]},{"ad_ar":"ابن كثير","ad_tr":"İbn Kesîr"},{"ad_ar":"أبو عمرو","ad_tr":"Ebû Amr"}],
  okuyan_duzeyi="imam", kaynak=K(360,"22-23"),
  not_="Tür: yâ'ü'l-izâfe fethi; plan enumunda ayrı değer yok, ferş-hareke + alt_bolum. Bazı sınıflamalar yâ'âtı usûl sayar; etiket kullanıcı / şema kararına açık.")
kay(102,[11], fark_turu="ferş-hareke", alt_bolum=YI,
  farkli_okuyus={"bicim":"أَنِّىَ","bicim_kaynagi":TB,"tarif_ar":"(إني أرى، إني أذبحك) فتحهما المدنيان وابن كثير وأبو عمرو"},
  okuyan=[{"ad_ar":"المدنيان","ad_tr":"el-Medeniyyân","acilim":["Nâfi'","Ebû Ca'fer"]},{"ad_ar":"ابن كثير","ad_tr":"İbn Kesîr"},{"ad_ar":"أبو عمرو","ad_tr":"Ebû Amr"}],
  okuyan_duzeyi="imam", kaynak=K(360,"22-23"),
  not_="Kaynak harekesiz 'إني أذبحك' yazıyor; tabandaki kelime أَنِّىٓ (hemze fethalı). Eşleme ayette أذبحك'ten önceki yâ'lı kelimeye göre yapıldı; hemze harekesi farkı kaynağın yazımından çıkarılamaz.")
kay(102,[21], fark_turu="ferş-hareke", alt_bolum=YI,
  farkli_okuyus={"bicim":"سَتَجِدُنِىَ","bicim_kaynagi":TB,"tarif_ar":"(ستجدني إن شاء الله) فتحها المدنيان"},
  okuyan=[{"ad_ar":"المدنيان","ad_tr":"el-Medeniyyân","acilim":["Nâfi'","Ebû Ca'fer"]}], okuyan_duzeyi="imam", kaynak=K(360,"23"))
# ---- s. 361 ----
YZ="yâ'ât-ı zevâid (kaynakta 'ومن الزوائد يا آن')"
kay(99,[6], fark_turu="ferş-harf", alt_bolum=YZ,
  farkli_okuyus={"bicim":"سَيَهْدِينِى","bicim_kaynagi":TB,"tarif_ar":"(ومن الزوائد يا آن) (سيهدين) أثبتها في الحالين يعقوب"},
  okuyan=[{"ad_ar":"يعقوب","ad_tr":"Ya'kûb"}], okuyan_duzeyi="imam", kaynak=K(361,"1"),
  not_="Bölüm s. 361 başında, sayfa başlığı 'سورة ص' olduğu hâlde Saffât'a aittir (Sâd başlığı 3. satırdan sonra).")
kay(56,[5], fark_turu="ferş-harf", alt_bolum=YZ,
  farkli_okuyus={"bicim":"لَتُرْدِينِى (yalnız vasılda)","bicim_kaynagi":TB,"tarif_ar":"(لتردين) أثبتها وصلا ورش"},
  okuyan=[{"ad_ar":"ورش","ad_tr":"Nâfi' / Verş"}], okuyan_duzeyi="ravi", kaynak=K(361,"1-2"))
kay(56,[5], fark_turu="ferş-harf", alt_bolum=YZ,
  farkli_okuyus={"bicim":"لَتُرْدِينِى (vasıl ve vakf)","bicim_kaynagi":TB,"tarif_ar":"وأثبتها في الحالين يعقوب"},
  okuyan=[{"ad_ar":"يعقوب","ad_tr":"Ya'kûb"}], okuyan_duzeyi="imam", kaynak=K(361,"2"))
for i,r in enumerate(KAR,1):
    r["id"]=f"A37-{i:02d}"
    if "not_" in r: r["not"]=r.pop("not_")
    r.setdefault("belirsiz",{"var":False})
bas={"okuyucu":"A (metin_tarihci)","md":"88","tarih":"2026-12-08","kaynak_dosya":"/home/claude/dis_kaynak/kiraat/nesr_metin/nesr_cilt2.pdf",
 "kaynak_sha256":"bc28da0bc0005463ac8efbd9dbc38e16efeec2cb36f549a476f65f79be90ff9c","sayfa_araligi":"c.2 s.356 (13.-14. satırdan sonra başlık) – s.361 satır 2",
 "satir_kurali":"satir_yaklasik: sayfa başlığı (sûre adı + sayfa no) ve sûre başlık satırı sayılmadan, metin satırı sırası; 200 dpi görüntüden elle sayıldı, ±1",
 "hafs_kaynagi":"betikler/metin_taban.py metin(37,a,'ana'), betikle kopyalandı; morph adresi veri/morph.txt'ten kelime birleştirmeyle",
 "bicim_notu":"Kaynak harekesizdir; farkli_okuyus.bicim her kayıtta tarif cümlesinden kurulmuştur (tariften_turetildi). Asıl tanık tarif_ar'dır.",
 "kayitlar":KAR}
json.dump(bas,open(OUT,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(KAR), Counter(r['fark_turu'] for r in KAR), sum(r['belirsiz']['var'] for r in KAR), sum(bool(r.get('usul')) for r in KAR))
for r in KAR: print(r['id'],r['ayet'],r['kelime_adresi'] and r['kelime_adresi']['morph'],r['kelime_adresi'] and r['kelime_adresi']['token'],r['hafs_bicim'])
