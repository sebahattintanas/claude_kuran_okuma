# Okuyucu B: en-Nesr c.2 s.356-361 Saffat ferşi kayıtları. Hafs biçimleri metin_taban'dan betikle alınır.
import sys, json, unicodedata
sys.path.insert(0, '/home/claude/claude_kuran_okuma/betikler')
import os; os.chdir('/home/claude/claude_kuran_okuma/betikler')
import metin_taban as m
from collections import defaultdict

PDF_SHA = 'bc28da0bc0005463ac8efbd9dbc38e16efeec2cb36f549a476f65f79be90ff9c'
mw = defaultdict(str)
for l in open('/home/claude/claude_kuran_okuma/veri/morph.txt', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) < 2: continue
    s, a, k, _ = p[0].split(':')
    if s == '37': mw[(int(a), int(k))] += p[1]

ISARET = set('ۭۖۗۘۙۚۛۜۢ')
def temiz(x): return ''.join(c for c in x if c not in ISARET)

def adres(a, tokens):
    """tokens: 1 tabanlı token sıraları (ana taban, U+0020). Morph kelime no'yu waqf işareti tokenlarını atlayarak bulur ve doğrular."""
    t = m.metin(37, a, 'ana'); toks = t.split(' ')
    # token -> morph k eşlemesi
    eslem = {}; k = 0; i = 0
    while i < len(toks):
        if temiz(toks[i]) == '':
            i += 1; continue
        k += 1
        w = temiz(mw[(a, k)]).replace(' ', '')
        acc = temiz(toks[i]); j = i
        while acc != w and j + 1 < len(toks) and len(acc) < len(w):
            j += 1; acc += temiz(toks[j])
        assert acc == w, (a, k, acc, w)
        for q in range(i, j + 1): eslem[q + 1] = k
        i = j + 1
    ks = sorted({eslem[x] for x in tokens})
    return {'morph': [f'37:{a}:{x}' for x in ks], 'token': tokens}, ' '.join(toks[x - 1] for x in tokens), m.sha_metin(t)

AC = {
 'نافع': "Nâfi'", 'ابن كثير': 'İbn Kesîr', 'أبو عمرو': 'Ebû Amr', 'ابن عامر': 'İbn Âmir', 'عاصم': 'Âsım', 'حمزة': 'Hamza',
 'الكسائي': 'Kisâî', 'أبو جعفر': "Ebû Ca'fer", 'يعقوب': "Ya'kûb", 'خلف': 'Halef (el-Âşir, kendi ihtiyârı)',
}
BAKI_8 = ["Nâfi'", 'İbn Kesîr', 'Ebû Amr', 'İbn Âmir', 'Kisâî', "Ebû Ca'fer", "Ya'kûb", 'Halef (el-Âşir)']

K = []
def kayit(**kw):
    a = kw.pop('ayet_no'); toks = kw.pop('tokens')
    if isinstance(a, list):
        adr = []; hb = []; sh = {}
        for (aa, tt) in zip(a, toks):
            ad, h, s = adres(aa, tt); adr.append(ad); hb.append(f'37:{aa} ' + h); sh[f'37:{aa}'] = s
        r = {'ayet': [f'37:{x}' for x in a], 'kelime': adr, 'hafs_bicim': hb, 'hafs_metin_sha': sh}
    else:
        ad, h, s = adres(a, toks)
        r = {'ayet': f'37:{a}', 'kelime': ad, 'hafs_bicim': h, 'hafs_metin_sha': s}
    r = {'id': f'B-{len(K)+1:02d}', **r}
    sayfa, satir = kw.pop('yer')
    r.update(kw)
    r.setdefault('tarik', 'Neşr (Tayyibe)')
    r['kaynak'] = {'kod': 'K1', 'eser': 'en-Neşr fi\'l-kırââti\'l-aşr, ed-Dabbâ\' baskısı (DKİ ofseti)', 'cilt': 2, 'sayfa': sayfa,
                   'satir_yaklasik': satir, 'dosya_sha256': PDF_SHA}
    r['dogrulama'] = 'sayfada_okundu_B'
    r.setdefault('belirsiz', None)
    K.append(r)

HK = 'harekeli biçim kaynakta yok (kaynak harekesiz dizgi); tarif cümlesinden B tarafından kuruldu'

# 1 atıf: idğâm-ı kebîr 37:1-3
kayit(ayet_no=[1, 2, 3], tokens=[[1, 2], [1, 2], [1, 2]], fark_turu='atif',
      farkli_okuyus={'harekeli': None, 'tarif': 'تقدم موافقة حمزة لأبي عمرو في إدغام (والصافات صفا فالزاجرات زجرا فالتاليات ذكرا) من باب الإدغام الكبير'},
      atif={'metin': 'تقدم موافقة حمزة لأبي عمرو في إدغام (والصافات صفا فالزاجرات زجرا فالتاليات ذكرا) من باب الإدغام الكبير',
            'gonderilen_bab': 'باب الإدغام الكبير'},
      okuyan=['حمزة', 'أبو عمرو'], okuyan_acilim=['Hamza', 'Ebû Amr'], okuyan_duzeyi='imam',
      not_='atıf çözülmedi (Hamza\'nın hangi râvîsi/tarîki, idğâmın hangi kelime sınırlarında olduğu orada)', yer=(356, '15-16'))
# 2 بزينة
kayit(ayet_no=6, tokens=[5], fark_turu='ferş-hareke',
      farkli_okuyus={'harekeli': 'بِزِينَةِ', 'harekeli_notu': HK,
                     'tarif': '(واختلفوا) في (بزينة) فقرأ عاصم وحمزة بالتنوين وقرأ الباقون بغير تنوين'},
      okuyan=['الباقون'], okuyan_acilim=BAKI_8, okuyan_duzeyi='imam', hafs_ile_okuyan=['عاصم (Âsım)', 'حمزة (Hamza)'],
      not_='tenvin düşünce sonraki kelime (ٱلْكَوَاكِبِ) izafetle mecrûr; B-03 ile birlikte okunmalı', yer=(356, '16-17'))
# 3 الكواكب
kayit(ayet_no=6, tokens=[6], fark_turu='ferş-hareke',
      farkli_okuyus={'harekeli': 'ٱلْكَوَاكِبَ', 'harekeli_notu': HK,
                     'tarif': '(واختلفوا) في (الكواكب) فروى أبو بكر بنصب الباء وقرأ الباقون بخفضها'},
      okuyan=['أبو بكر'], okuyan_acilim=["Şu'be (Ebû Bekr), Âsım râvîsi"], okuyan_duzeyi='ravi',
      hafs_ile_okuyan=['الباقون (Şu\'be dışındaki hepsi)'],
      not_='Şu\'be B-02\'de Âsım içinde tenvinli okur: بِزِينَةٍ ٱلْكَوَاكِبَ', yer=(356, '17-18'))
# 4 لا يسمعون
kayit(ayet_no=8, tokens=[2], fark_turu='ferş-sîga',
      farkli_okuyus={'harekeli': 'يَسْمَعُونَ', 'harekeli_notu': HK,
                     'tarif': '(واختلفوا) في (لا يسمعون) فقرأ حمزة والكسائي وخلف وحفص بتشديد السين والميم وقرأ الباقون بتخفيفهما'},
      okuyan=['الباقون'], okuyan_acilim=["Nâfi'", 'İbn Kesîr', 'Ebû Amr', 'İbn Âmir', "Şu'be (Ebû Bekr; Hafs râvî düzeyinde ayrıldığı için)", "Ebû Ca'fer", "Ya'kûb"],
      okuyan_duzeyi='karma (imam + ravi; kaynak "الباقون")', hafs_ile_okuyan=['حمزة', 'الكسائي', 'خلف', 'حفص'], yer=(356, '18-19'))
# 5 atıf فاستفتهم
kayit(ayet_no=11, tokens=[1], fark_turu='atif',
      farkli_okuyus={'harekeli': None, 'tarif': 'وتقدم (فاستفتهم) لرويس في أم القرآن'},
      atif={'metin': 'وتقدم (فاستفتهم) لرويس في أم القرآن', 'gonderilen_bab': 'أم القرآن (Fâtiha bölümü)'},
      okuyan=['رويس'], okuyan_acilim=["Ruveys (Ya'kûb râvîsi)"], okuyan_duzeyi='ravi', yer=(356, 20))
# 6 عجبت
kayit(ayet_no=12, tokens=[2], fark_turu='ferş-hareke',
      farkli_okuyus={'harekeli': 'عَجِبْتُ', 'harekeli_notu': HK,
                     'tarif': '(واختلفوا) في (بل عجبت) فقرأ حمزة والكسائي وخلف بضم التاء وقرأ الباقون بفتحها'},
      okuyan=['حمزة', 'الكسائي', 'خلف'], okuyan_acilim=['Hamza', 'Kisâî', 'Halef (el-Âşir)'], okuyan_duzeyi='imam',
      hafs_ile_okuyan=['الباقون'], not_='tek hareke farkı ama fiilin şahsı değişir (2. tekil -> 1. tekil); tür etiketi yüzeye göre verildi',
      yer=(356, '20-21'))
# 7 atıf أإذا متنا أإنا
kayit(ayet_no=[16, 16, 53, 53], tokens=[[1], [6], [1], [6]], fark_turu='atif',
      farkli_okuyus={'harekeli': None, 'tarif': 'وتقدم (أإذا متنا، أإنا) في الموضعين من باب الهمزتين من كلمة'},
      atif={'metin': 'وتقدم (أإذا متنا، أإنا) في الموضعين من باب الهمزتين من كلمة', 'gonderilen_bab': 'باب الهمزتين من كلمة'},
      okuyan=[], okuyan_acilim=[], okuyan_duzeyi='belirtilmemiş (atıf)',
      not_='"في الموضعين" yerleri B tarafından sûre 37 ana tabanında أَءِذَا مِتْنَا araması ile bulundu (37:16, 37:53); içerik çözülmedi. أإنا\'nın her iki yerde 6. token olduğu da aynı aramadan',
      yer=('356-357', '356:21 – 357:1'))
# 8 أو آباؤنا (iskân grubu)
T8 = '(واختلفوا) في (أو آباؤنا) هنا وفي الواقعة فقرأ أبو جعفر وابن عامر وقالون بإسكان الواو فيهما . واختلف عن ورش فروى الأصبهاني عنه كذلك إلا أنه بنقل حركة الهمزة بعدها اليها كسائر السواكن. وروى الأزرق عنه فتح الواو وكذلك قرأ الباقون في الموضعين'
kayit(ayet_no=17, tokens=[1], fark_turu='ferş-hareke',
      farkli_okuyus={'harekeli': 'أَوْ ءَابَآؤُنَا', 'harekeli_notu': HK, 'tarif': T8},
      okuyan=['أبو جعفر', 'ابن عامر', 'قالون'], okuyan_acilim=["Ebû Ca'fer", 'İbn Âmir', "Kâlûn (Nâfi' râvîsi)"], okuyan_duzeyi='karma (imam + ravi)',
      hafs_ile_okuyan=['الأزرق عن ورش', 'الباقون'],
      not_='"هنا وفي الواقعة": ikinci yer Vâkıa sûresinde, bu pilotun dışında. Tür etiketi yüzeye göre (vav harekesi); okuyuş أَوْ (veya) / أَوَ (soru + atıf vavı) ayrımıdır',
      yer=(357, '1-5'))
# 9 أو آباؤنا (Isbahânî)
kayit(ayet_no=17, tokens=[1], fark_turu='ferş-hareke',
      farkli_okuyus={'harekeli': 'أَوَ ابَآؤُنَا', 'harekeli_notu': HK + '; nakil sonrası yüzey biçimi B\'nin kurgusudur, kaynakta yazılı değil', 'tarif': T8},
      okuyan=['ورش (رواية الأصبهاني)'], okuyan_acilim=["Verş — el-Isbahânî tarîki (Nâfi')"], okuyan_duzeyi='tarik',
      belirsiz='harekeli yüzey biçimi: kaynak yalnız "إسكان الواو + نقل حركة الهمزة بعدها اليها" diyor; sonuç yüzey Hafs\'a çok yakın (hemzesiz). Biçim doğrulanmalı',
      not_='Verş\'ten ihtilaf: el-Ezrak tarîki Hafs gibi fetha', yer=(357, '2-5'))
# 10 atıf نعم
kayit(ayet_no=18, tokens=[2], fark_turu='atif', farkli_okuyus={'harekeli': None, 'tarif': 'وتقدم نعم للكسائي في الأعراف'},
      atif={'metin': 'وتقدم نعم للكسائي في الأعراف', 'gonderilen_bab': 'سورة الأعراف (ferş)'},
      okuyan=['الكسائي'], okuyan_acilim=['Kisâî'], okuyan_duzeyi='imam', yer=(357, 5))
# 11 atıf لا تناصرون
kayit(ayet_no=25, tokens=[4], fark_turu='atif', farkli_okuyus={'harekeli': None, 'tarif': 'وتقدم (لا تناصرون) لأبي جعفر والبزي في البقرة'},
      atif={'metin': 'وتقدم (لا تناصرون) لأبي جعفر والبزي في البقرة', 'gonderilen_bab': 'سورة البقرة (ferş)'},
      okuyan=['أبو جعفر', 'البزي'], okuyan_acilim=["Ebû Ca'fer", 'el-Bezzî (İbn Kesîr râvîsi)'], okuyan_duzeyi='karma (imam + ravi)', yer=(357, '5-6'))
# 12 atıf المخلصين
kayit(ayet_no=[40, 74, 128, 160, 169], tokens=[[4]] * 5, fark_turu='atif',
      farkli_okuyus={'harekeli': None, 'tarif': 'وتقدم (المخلصين) في يوسف'},
      atif={'metin': 'وتقدم (المخلصين) في يوسف', 'gonderilen_bab': 'سورة يوسف (ferş)'},
      okuyan=[], okuyan_acilim=[], okuyan_duzeyi='belirtilmemiş (atıf)',
      not_='kaynak yer saymıyor; beş yer B tarafından ana tabanda ٱلْمُخْلَصِينَ araması ile bulundu (yalnız konum)', yer=(357, 6))
# 13 atıf للشاربين
kayit(ayet_no=46, tokens=[3], fark_turu='atif', farkli_okuyus={'harekeli': None, 'tarif': 'وتقدم (للشاربين) لابن ذكوان في الإمالة'},
      atif={'metin': 'وتقدم (للشاربين) لابن ذكوان في الإمالة', 'gonderilen_bab': 'باب الإمالة'},
      okuyan=['ابن ذكوان'], okuyan_acilim=['İbn Zekvân (İbn Âmir râvîsi)'], okuyan_duzeyi='ravi', yer=(357, '6-7'))
# 14 ينزفون
kayit(ayet_no=47, tokens=[7], fark_turu='ferş-hareke',
      farkli_okuyus={'harekeli': 'يُنزِفُونَ', 'harekeli_notu': HK,
                     'tarif': '(واختلفوا) في (ينزفون) هنا وفي الواقعة فقرأ حمزة والكسائي وخلف بكسر الزاي فيهما، ووافقهم عاصم في الواقعة . وقرأ الباقون بفتح الزاي في الموضعين'},
      okuyan=['حمزة', 'الكسائي', 'خلف'], okuyan_acilim=['Hamza', 'Kisâî', 'Halef (el-Âşir)'], okuyan_duzeyi='imam',
      hafs_ile_okuyan=['الباقون (Âsım burada dahil; Âsım\'ın muvafakati yalnız Vâkıa\'da)'],
      not_='tek hareke farkı ama çatı değişir (meçhul -> ma\'lûm); tür etiketi yüzeye göre', yer=(357, '7-9'))
# 15 يزفون
kayit(ayet_no=94, tokens=[3], fark_turu='ferş-hareke',
      farkli_okuyus={'harekeli': 'يُزِفُّونَ', 'harekeli_notu': HK,
                     'tarif': '(واختلفوا) في (إليه يزفون) فقرأ حمزة بضم الياء وقرأ الباقون بفتحها'},
      okuyan=['حمزة'], okuyan_acilim=['Hamza'], okuyan_duzeyi='imam', hafs_ile_okuyan=['الباقون'],
      not_='hareke farkı bab değiştirir (sülâsî -> if\'âl); tür etiketi yüzeye göre', yer=(357, '9-10'))
# 16 atıf يابني
kayit(ayet_no=102, tokens=[6], fark_turu='atif', farkli_okuyus={'harekeli': None, 'tarif': 'وتقدم فتح (يابني) لحفص في سورة هود'},
      atif={'metin': 'وتقدم فتح (يابني) لحفص في سورة هود', 'gonderilen_bab': 'سورة هود (ferş)'},
      okuyan=['حفص'], okuyan_acilim=['Hafs'], okuyan_duzeyi='ravi',
      not_='atıf Hafs\'ın kendi okuyuşunu (fetha) anıyor; farklı okuyanlar atıfta', yer=(357, 10))
# 17 ماذا ترى
T17 = '(واختلفوا) في (ماذا ترى) فقرأ حمزة والكسائي وخلف بضم التاء وكسر الراء فيصير بعدها ياء وقرأ الباقون بفتحهما فيصير بعد الراء ألف وهم على أصولهم في الإمالة وبين بين'
kayit(ayet_no=102, tokens=[15], fark_turu='ferş-sîga',
      farkli_okuyus={'harekeli': 'تُرِى', 'harekeli_notu': HK, 'tarif': T17},
      okuyan=['حمزة', 'الكسائي', 'خلف'], okuyan_acilim=['Hamza', 'Kisâî', 'Halef (el-Âşir)'], okuyan_duzeyi='imam',
      hafs_ile_okuyan=['الباقون'], yer=(357, '10-12'))
# 18 atıf: ترى imâle usûlü
kayit(ayet_no=102, tokens=[15], fark_turu='atif', farkli_okuyus={'harekeli': None, 'tarif': 'وهم على أصولهم في الإمالة وبين بين'},
      atif={'metin': 'وهم على أصولهم في الإمالة وبين بين', 'gonderilen_bab': 'الإمالة وبين بين (usûl; bâb adı açıkça verilmemiş)'},
      okuyan=['الباقون'], okuyan_acilim=['B-17\'deki "الباقون"; imâle eden alt grup atıfta'], okuyan_duzeyi='belirtilmemiş (atıf)',
      not_='"تقدم" sözcüğü yok ama usûle gönderme; usûl alt alanı', yer=(357, 12))
# 19 إلياس (İbn Âmir, vasl)
kayit(ayet_no=123, tokens=[2], fark_turu='ferş-harf',
      farkli_okuyus={'harekeli': 'ٱلْيَاسَ', 'harekeli_notu': HK + '; bağlamda: وَإِنَّ ٱلْيَاسَ (nûndan sonra sâkin lâm, vasl hâli)',
                     'tarif': 'واختلف عن ابن عامر في (وإن إلياس) فروى البغداديون عن أصحابهم عن أصحاب ابن ذكوان كالصوري والتغلبي وأحمد بن أنس والترمذي وابن المعلى بوصل همزة (الياس) اللفظ بعد نون (ان) بلام ساكنة حالة الوصل',
                     'tarif_devam': ['وروى الكارزيني الوجهين يعني الوصل والقطع عن المطوعي عن محمد بن القاسم بن يزيد الاسكندراني عن ابن ذكوان وكذا رواه الإمام أبو الفضل الرازي أكبر أصحاب علي بن داود الداراني عن ابن عامر بكماله',
                                     'ونص غير واحد من العراقيين على ذلك لابن عامر بكماله وأكثرهم على استثناء الحلواني فقط عن هشام',
                                     '(قلت) وبالوجهين جميعا آخذ في رواية ابن عامر',
                                     'فمن يقول إن همزة القطع وصلت ابتدأ بكسر الهمزة ومن يقول بالثاني ابتدأ بفتح الهمزة وهو الصواب',
                                     'وقرأ الباقون بقطع الهمزة مكسورة في الحالين']},
      okuyan=['ابن عامر (بخلاف)'], okuyan_acilim=['İbn Âmir — iki râvîsinden (Hişâm, İbn Zekvân) tarîke göre ihtilaflı; Iraklıların çoğu Hişâm\'dan el-Hulvânî\'yi istisna eder; ed-Dânî vasl\'ı İbn Zekvân\'dan "gayri sahih" sayar; İbnü\'l-Cezerî iki vecihle alır'],
      okuyan_duzeyi='tarik', hafs_ile_okuyan=['الباقون', 'ابن عامر (القطع وجهi)'],
      not_='uzun tartışma s. 357:13 – 360:9; ibtidâ (başlama) hâlinde vasl okuyanlar için iki yön: kesreli / fethalı (İbnü\'l-Cezerî: fetha "الصواب"). Tarîk ayrıntısı (râvî-râvî) bu kayıtta özetlendi, tam liste md dökümünde',
      yer=('357-360', '357:13 – 360:9'))
# 20 kapsam dışı: on dışı vasl rivayeti
kayit(ayet_no=[123, 130], tokens=[[2], [3, 4]], fark_turu='ferş-harf',
      farkli_okuyus={'harekeli': None, 'tarif': 'فقد أثبتها الامام أبو الفضل الرازي في كتابه اللوامح أنها قراءة ابن محيصن وأبي الرجاء من غير خلاف عنهما قال وكذلك الحسن وعكرمة بخلاف عنهما وذلك في (وان الياس، وعلى الياسين) جميعا وافقهم ابن عامر في (وإن الياس)'},
      okuyan=['ابن محيصن', 'أبو الرجاء', 'الحسن (بخلاف)', 'عكرمة (بخلاف)'], okuyan_acilim=['İbn Muhaysın', "Ebû'r-Recâ", 'Hasan', 'İkrime'],
      okuyan_duzeyi='imam (on dışı)', kapsam='kapsam_disi (on kıraat dışı; Râzî\'nin el-Levâmih\'inden nakil, İbnü\'l-Cezerî delil olarak getiriyor)',
      not_='aynı yerde (359:20-21) Hasan, Katâde, İbn Hürmüz için "والياس" Enâm sûresinde anılıyor; sûre 37 dışı, kaydedilmedi', yer=(359, '16-19'))
# 21-23 الله ربكم ورب
T21 = '(واختلفوا) في (الله ربكم ورب) فقرأ يعقوب وحمزة والكسائي وخلف وحفص بالنصب في الأسماء الثلاثة وقرأ الباقون برفعها'
for tk, hb in [(1, 'ٱللَّهُ'), (2, 'رَبُّكُمْ'), (3, 'وَرَبُّ')]:
    kayit(ayet_no=126, tokens=[tk], fark_turu='ferş-hareke',
          farkli_okuyus={'harekeli': hb, 'harekeli_notu': HK, 'tarif': T21},
          okuyan=['الباقون'], okuyan_acilim=["Nâfi'", 'İbn Kesîr', 'Ebû Amr', 'İbn Âmir', "Şu'be (Ebû Bekr)", "Ebû Ca'fer"],
          okuyan_duzeyi='karma (imam + ravi; kaynak "الباقون")', hafs_ile_okuyan=['يعقوب', 'حمزة', 'الكسائي', 'خلف', 'حفص'],
          not_='tek tarif cümlesi üç kelimeyi kapsıyor (B-21..B-23 tek okuyuş grubudur)', yer=(360, '9-11'))
# 24 إل ياسين
kayit(ayet_no=130, tokens=[3, 4], fark_turu='ferş-sözcük-sınırı',
      farkli_okuyus={'harekeli': 'ءَالِ يَاسِينَ', 'harekeli_notu': HK,
                     'tarif': '(واختلفوا) في (الياسين) فقرأ نافع وابن عامر ويعقوب (آل ياسين) بفتح الهمزة والمد وقطع اللام من الياء وحدها مثل (آل يعقوب) وكذا رسمت في جميع المصاحف وقرأ الباقون بكسر الهمزة واسكان اللام بعدها ووصلها بالياء كلمة واحدة في الحالين . وانفرد ابن مهران بذلك عن روح فخالف فيه سائر الرواة'},
      okuyan=['نافع', 'ابن عامر', 'يعقوب'], okuyan_acilim=["Nâfi'", 'İbn Âmir', "Ya'kûb"], okuyan_duzeyi='imam',
      hafs_ile_okuyan=['الباقون'],
      belirsiz='"وانفرد ابن مهران بذلك عن روح": "بذلك"nin göndergesi (Ya\'kûb\'un آل ياسين okuyuşu mu, الباقون okuyuşu mu) cümleden kesin çıkmıyor; Ravh\'ın konumu çözülmedi',
      not_='Hafs ana tabanda iki token (إِلْ | يَاسِينَ), morph tek kelime (37:130:3); kaynak "rasm bütün mushaflarda ayrık" diyor. Ayrıca bkz. B-25 (vakıf atfı)',
      yer=(360, '11-14'))
# 25 atıf: الياسين vakıf
kayit(ayet_no=130, tokens=[3, 4], fark_turu='atif',
      farkli_okuyus={'harekeli': None, 'tarif': 'وتقدم في الوقف على المرسوم في وصل المقطوع أنها على قراءة هؤلاء لا يجوز قطعها فيوقف على اللام لكونها من نفس الكلمة اتفاقا وذلك مما لا نعلم فيه خلافا والله أعلم'},
      atif={'metin': 'وتقدم في الوقف على المرسوم في وصل المقطوع أنها على قراءة هؤلاء لا يجوز قطعها فيوقف على اللام لكونها من نفس الكلمة اتفاقا', 'gonderilen_bab': 'باب الوقف على مرسوم الخط — وصل المقطوع (kaynakta "الوقف على المرسوم")'},
      okuyan=['هؤلاء'], okuyan_acilim=['göndergesi belirsiz'], okuyan_duzeyi='belirtilmemiş (atıf)',
      belirsiz='"هؤلاء" hangi gruptur (آل ياسين okuyanlar mı, الباقون mu) cümleden kesin değil; çözülmedi', yer=(360, '14-17'))
# 26 اصطفى (Ebû Ca'fer)
T26 = '(واختلفوا) في (اصطفى) فقرأ أبو جعفر بوصل الهمزة على لفظ الخبر فيبتدئ بهمزة مكسورة . واختلف عن ورش فروى الأصبهاني عنه كذلك وهي رواية إسماعيل بن جعفر عن نافع وروى عنه الأزرق بقطع الهمزة على لفظ الاستفهام وكذلك قرأ الباقون'
kayit(ayet_no=153, tokens=[1], fark_turu='ferş-harf',
      farkli_okuyus={'harekeli': 'ٱصْطَفَى', 'harekeli_notu': HK + '; ibtidâda إِصْطَفَى', 'tarif': T26},
      okuyan=['أبو جعفر'], okuyan_acilim=["Ebû Ca'fer"], okuyan_duzeyi='imam', hafs_ile_okuyan=['الأزرق عن ورش', 'الباقون'],
      not_='soru -> haber; anlam değişir', yer=(360, '17-20'))
# 27 اصطفى (Isbahânî)
kayit(ayet_no=153, tokens=[1], fark_turu='ferş-harf',
      farkli_okuyus={'harekeli': 'ٱصْطَفَى', 'harekeli_notu': HK, 'tarif': T26},
      okuyan=['ورش (رواية الأصبهاني)'], okuyan_acilim=["Verş — el-Isbahânî tarîki; kaynak: İsmâil b. Ca'fer'in Nâfi'den rivayeti de böyle"],
      okuyan_duzeyi='tarik', yer=(360, '18-19'))
# 28 atıf أفلا تذكرون
kayit(ayet_no=155, tokens=[2], fark_turu='atif', farkli_okuyus={'harekeli': None, 'tarif': 'وتقدم (أفلا تذكرون) في الأنعام'},
      atif={'metin': 'وتقدم (أفلا تذكرون) في الأنعام', 'gonderilen_bab': 'سورة الأنعام (ferş)'},
      okuyan=[], okuyan_acilim=[], okuyan_duzeyi='belirtilmemiş (atıf)', not_='adres ikinci kelimeye (تَذَكَّرُونَ) verildi; atıf iki kelimelik ifadeyi anıyor',
      belirsiz='atıf iki kelimelik ifade veriyor; farkın hangi kelimede olduğu atıfta (B çözmedi)', yer=(360, 20))
# 29 atıf صال الجحيم
kayit(ayet_no=163, tokens=[4], fark_turu='atif', farkli_okuyus={'harekeli': None, 'tarif': 'وتقدم الوقف على (صال الجحيم) ليعقوب في بابه'},
      atif={'metin': 'وتقدم الوقف على (صال الجحيم) ليعقوب في بابه', 'gonderilen_bab': '"في بابه" (bâb adı verilmemiş; vakıf bâbı)'},
      okuyan=['يعقوب'], okuyan_acilim=["Ya'kûb"], okuyan_duzeyi='imam', not_='yalnız vakıf hâli; usûl', yer=(360, '20-21'))
# 30-32 yâât-ı izâfe
TY = '(وفيها من الإضافة ثلاث ياآت) (إني أرى · إني أذبحك) فتحهما المدنيان وابن كثير وأبو عمرو، (ستجدني إن شاء الله) فتحها المدنيان'
for tk, hb, ok, ac in [(7, 'إِنِّىَ', ['المدنيان', 'ابن كثير', 'أبو عمرو'], ["Nâfi' ve Ebû Ca'fer (المدنيان)", 'İbn Kesîr', 'Ebû Amr']),
                       (11, 'أَنِّىَ', ['المدنيان', 'ابن كثير', 'أبو عمرو'], ["Nâfi' ve Ebû Ca'fer (المدنيان)", 'İbn Kesîr', 'Ebû Amr']),
                       (23, 'سَتَجِدُنِىَ', ['المدنيان'], ["Nâfi' ve Ebû Ca'fer (المدنيان)"])]:
    kayit(ayet_no=102, tokens=[tk], fark_turu='usul',
          farkli_okuyus={'harekeli': hb, 'harekeli_notu': HK + ' (yâ fethası)', 'tarif': TY},
          okuyan=ok, okuyan_acilim=ac, okuyan_duzeyi='imam', usul_alt='ياءات الإضافة',
          not_=('kaynak "إنى أذبحك" yazıyor; Hafs ana tabanı أَنِّىٓ (hemze fethalı). Kaynaktaki kesre okunuşu dizgi mi yoksa farklı bir şey mi — B karar vermedi' if tk == 11 else None),
          belirsiz=('kaynak yazımı "إنى" ile Hafs أَنِّىٓ uyuşmuyor; s. 356-361\'de bu kelimenin hemzesi için ayrı bir ihtilaf maddesi yok; yazım farkı muhtemelen yalnız dizgi/alıntı biçimi, ama B karar vermedi' if tk == 11 else None),
          yer=(360, '22-23'))
# 33-35 yâât-ı zevâid
TZ = '(ومن الزوائد ياآن) (سيهدين) أثبتها في الحالين يعقوب (لتردين) أثبتها وصلا ورش وأثبتها في الحالين يعقوب'
kayit(ayet_no=99, tokens=[6], fark_turu='usul', farkli_okuyus={'harekeli': 'سَيَهْدِينِى', 'harekeli_notu': HK, 'tarif': TZ},
      okuyan=['يعقوب'], okuyan_acilim=["Ya'kûb"], okuyan_duzeyi='imam', usul_alt='ياءات الزوائد (vasl + vakıf)', yer=(361, 1))
kayit(ayet_no=56, tokens=[5], fark_turu='usul', farkli_okuyus={'harekeli': 'لَتُرْدِينِى', 'harekeli_notu': HK, 'tarif': TZ},
      okuyan=['ورش'], okuyan_acilim=["Verş (Nâfi' râvîsi)"], okuyan_duzeyi='ravi', usul_alt='ياءات الزوائد (yalnız vasl)', yer=(361, '1-2'))
kayit(ayet_no=56, tokens=[5], fark_turu='usul', farkli_okuyus={'harekeli': 'لَتُرْدِينِى', 'harekeli_notu': HK, 'tarif': TZ},
      okuyan=['يعقوب'], okuyan_acilim=["Ya'kûb"], okuyan_duzeyi='imam', usul_alt='ياءات الزوائد (vasl + vakıf)', yer=(361, 2))

for r in K:
    if 'not_' in r: r['not'] = r.pop('not_')
    for k_ in list(r):
        if r[k_] is None and k_ not in ('belirsiz',): del r[k_]
def nfc(o):
    if isinstance(o, str): return unicodedata.normalize('NFC', o)
    if isinstance(o, list): return [nfc(x) for x in o]
    if isinstance(o, dict): return {k: nfc(v) for k, v in o.items()}
    return o
cikti = {'okuyucu': 'B', 'tarih': '2026-12-08', 'md': 'KARARLAR md. 88 (pilot: Saffât)',
         'kaynak_dosya': '/home/claude/dis_kaynak/kiraat/nesr_metin/nesr_cilt2.pdf', 'kaynak_sha256': PDF_SHA,
         'bolum': 'c. 2 s. 356 satır 15 ("سورة والصافات" başlığı sonrası) – s. 361 satır 2 ("سورة ص" başlığından önce)',
         'satir_sayimi': 'satır no = sayfa başlığı (sûre adı + sayfa no) hariç metin satırı; s. 356 ve 361\'de ara başlık satırı sayılmadı',
         'harekeli_notu': 'kaynak harekesizdir; "farkli_okuyus.harekeli" B\'nin tarif cümlesinden kurgusudur, "tarif" alanı kaynaktan aynen (ed-Dabbâ\' dizgisinin yazımıyla: ى/ي ayrımı ve hemzeler sayfada göründüğü gibi değil, standart Arapça yazımla aktarıldı)',
         'fark_turu_kurali': 'yüzey: yalnız hareke/tenvin farkı -> ferş-hareke (çatı/şahıs değişse bile, notta belirtilir); şedde/bab değişimi -> ferş-sîga; harf (hemze) ekleme/düşme -> ferş-harf; kelime ayrımı -> ferş-sözcük-sınırı; sûre sonu yâ listeleri -> usul',
         'kayitlar': nfc(K)}
yol = '/tmp/claude-0/-home-claude-claude-kuran-okuma/f5b7e83c-1418-591d-bc93-87350bc863f4/scratchpad/kiraat37/okuyucu_B.json'
json.dump(cikti, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(K))
for r in K: print(r['id'], r['ayet'], r['fark_turu'], r['hafs_bicim'], '->', r['farkli_okuyus'].get('harekeli'), r['kelime'] if isinstance(r['kelime'], dict) else '')
