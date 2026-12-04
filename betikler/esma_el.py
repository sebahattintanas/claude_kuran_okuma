# -*- coding: utf-8 -*-
"""esma_el.py — esmâ tokenleri için OKUYUCU KARARI (ön-kayıt §4.2 son cümlesi).
Anahtar 'S:A:kelime' (kelime sırası morph.txt'ten); Arapça yazılmaz.
Değer: 'ilahi' (Allah'ı niteleyen yüklem/sıfat/temyiz) | 'degil' (ilâhî olmayan gönderge).
Karar okumada, blok bilançosunda gerekçesiyle verilir; burada yalnız sonuç tutulur."""
KARAR = {
 # sûre 33, blok 1-10
 '33:1:12': 'ilahi', '33:1:13': 'ilahi',     # kâne'nin haberi
 '33:2:12': 'ilahi',                          # kâne'nin haberi
 '33:3:6':  'ilahi',                          # temyiz — kefâ bi-llâhi vekîlen
 '33:5:27': 'ilahi', '33:5:28': 'ilahi',     # kâne'nin haberi
 '33:6:3':  'degil', '33:6:17': 'degil',     # mü'minler (insan)
 '33:6:23': 'degil',                          # evliyâ (insan dostlar)
 '33:9:21': 'ilahi',                          # kâne'nin haberi
 # sûre 33, blok 11-20
 '33:11:3':  'degil',                         # mü'minler (imtihan edilenler)
 '33:17:22': 'degil', '33:17:24': 'degil',   # 'Allah'tan başka dost ve yardımcı' — olumsuzlanan başkası
 # sûre 33, blok 21-30
 '33:21:14': 'degil',                         # el-yevm el-âhir (gün)
 '33:22:3':  'degil', '33:23:2': 'degil',    # mü'minler (insan)
 '33:24:15': 'ilahi', '33:24:16': 'ilahi',   # kâne'nin haberi
 '33:25:11': 'degil',                         # mü'minler (nesne)
 '33:25:15': 'ilahi', '33:25:16': 'ilahi',   # kâne'nin haberi
 '33:27:13': 'ilahi',                         # kâne'nin haberi
 '33:29:7':  'degil',                         # ed-dâr el-âhira (yurt)
 # sûre 33, blok 31-40
 '33:31:14': 'degil',                         # rızk kerîm (rızkın sıfatı)
 '33:32:4':  'degil',                         # ke-ehadin: 'herhangi biri'
 '33:33:8':  'degil',                         # el-câhiliyyet el-ûlâ (ilk)
 '33:34:13': 'ilahi', '33:34:14': 'ilahi',   # kâne'nin haberi
 '33:35:4':  'degil', '33:36:3': 'degil',    # mü'min (insan)
 '33:36:24': 'degil',                         # dalâlen mübînen (sapmanın sıfatı)
 '33:37:36': 'degil',                         # mü'minler (insan)
 '33:39:8':  'degil',                         # lâ yahşevne ehaden: 'hiç kimse'
 '33:39:13': 'ilahi',                         # temyiz — kefâ billâhi hasîben
 '33:40:5':  'degil',                         # ebâ ehadin: 'hiçbiri'
 '33:40:17': 'ilahi',                         # kâne'nin haberi
 # sûre 33, blok 41-50
 '33:43:10': 'degil',                         # zulumâttan NÛRA (ışık, gidilen yer)
 '33:43:12': 'degil',                         # mü'minlere (insan)
 '33:43:13': 'ilahi',                         # kâne'nin haberi — özne 'huve' (lafızsız)
 '33:44:4':  'degil',                         # tahiyyetühüm selâm (selamlaşma)
 '33:44:8':  'degil',                         # ecren kerîmen (ecrin sıfatı)
 '33:47:2':  'degil', '33:47:8': 'degil',    # mü'minler · fadlan kebîran (lütfun sıfatı)
 '33:48:12': 'ilahi',                         # temyiz — kefâ billâhi vekîlen
 '33:50:43': 'degil',                         # min dûni'l-mü'minîn (insan)
 '33:50:60': 'ilahi', '33:50:61': 'ilahi',   # kâne'nin haberi
 # sûre 33, blok 51-60
 '33:51:34': 'ilahi', '33:51:35': 'ilahi',   # kâne'nin haberi
 '33:52:25': 'ilahi',                         # kâne'nin haberi
 '33:54:11': 'ilahi',                         # kâne'nin haberi
 '33:55:30': 'ilahi',                         # kâne'nin haberi
 '33:57:10': 'degil',                         # ed-dünyâ ve'l-âhira (yurt)
 '33:58:3':  'degil', '33:58:12': 'degil',   # mü'minler · ismen mübînen (günahın sıfatı)
 '33:59:7':  'degil',                         # mü'minlerin kadınları
 '33:59:20': 'ilahi', '33:59:21': 'ilahi',   # kâne'nin haberi
 # sûre 33, blok 61-70
 '33:63:15': 'degil',                         # es-sâ'ate karîben (saatin sıfatı)
 '33:65:6':  'degil', '33:65:8': 'degil',    # velî + nasîr bulamazlar (olumsuzlanan başkası; 33:17 formülü)
 '33:68:8':  'degil',                         # la'nen kebîran (lânetin sıfatı)
 # sûre 33, blok 71-73
 '33:73:10': 'degil',                         # mü'minler (insan)
 '33:73:14': 'ilahi', '33:73:15': 'ilahi',   # kâne'nin haberi
 # sûre 34, blok 1-10
 '34:1:14':  'degil',                         # el-âhira (yurt)
 '34:1:16':  'ilahi', '34:1:17': 'ilahi',    # 'huve'nin haberi (Allah'a dönen zamir)
 '34:2:17':  'ilahi', '34:2:18': 'ilahi',    # 'huve'nin haberi
 '34:3:11':  'ilahi',                         # Rabbî'nin sıfatı — âlimi'l-gayb
 '34:3:32':  'degil',                         # kitâbin mübîn (kitabın sıfatı)
 '34:4:10':  'degil',                         # rızkun kerîm (rızkın sıfatı)
 '34:6:15':  'ilahi', '34:6:16': 'ilahi',    # sırâtı'l-azîzi'l-hamîd — isim olarak Allah (muzâfun ileyh; sınır vakası)
 '34:8:12':  'degil',                         # bi'l-âhira (yurt)
 # sûre 34, blok 11-20
 '34:11:12': 'ilahi',                         # inne'nin haberi — innî (Allah, 1S) ... basîr
 '34:13:19': 'degil',                         # ibâdiye'ş-şekûr (insan)
 '34:15:20': 'ilahi',                         # ve Rabbun gafûr — Rab'bin sıfatı
 '34:19:19': 'degil',                         # sabbârin şekûr (insan)
 '34:20:10': 'degil',                         # mü'minler (insan)
 # sûre 34, blok 21-30
 '34:21:11': 'degil',                         # bi'l-âhira (yurt)
 '34:21:21': 'ilahi',                         # ve Rabbüke ... hafîz — Rab'bin haberi
 '34:23:21': 'ilahi', '34:23:22': 'ilahi',   # 'huve'nin haberi
 '34:24:17': 'degil',                         # dalâlin mübîn (sapıklığın sıfatı)
 '34:26:10': 'ilahi', '34:26:11': 'ilahi',   # 'huve'nin haberi
 '34:27:11': 'ilahi', '34:27:12': 'ilahi',   # huve'llâhu'l-azîzu'l-hakîm — lafzın sıfatı
 # sûre 34, blok 31-40
 '34:31:32': 'degil',                         # lekünnâ mü'minîn (insan)
 # sûre 34, blok 41-50
 '34:41:4':  'ilahi',                         # ente veliyyunâ — meleklerin Allah'a hitabı (sübhâneke)
 '34:41:13': 'degil',                         # mü'minûn (insan)
 '34:43:34': 'degil',                         # sihrun mübîn (sihrin sıfatı)
 '34:47:17': 'ilahi',                         # ve huve ... şehîd — Allah'a dönen zamirin haberi
 '34:50:15': 'ilahi', '34:50:16': 'ilahi',   # innehû semî'un karîb
 # sûre 34, blok 51-54
 '34:51:10': 'degil',                         # mekânin karîb (mekânın sıfatı)
 # sûre 35, blok 1-10
 '35:1:24':  'ilahi',                         # inne'llâhe ... qadîr — inne'nin haberi
 '35:2:18':  'ilahi', '35:2:19': 'ilahi',     # ve huve'l-azîzu'l-hakîm — Allah'a dönen zamirin haberi
 '35:3:9':   'degil',                         # hel min hâlıkın ğayru'llâh — olumsuzlanan 'Allah'tan başka'
 '35:7:13':  'degil',                         # ecrun kebîr (ecrin sıfatı)
 '35:8:23':  'ilahi',                         # inne'llâhe alîmun — inne'nin haberi
 # sûre 35, blok 11-20
 '35:14:18': 'ilahi',                         # mislu habîr — tamlama içinde ad, göndergesi Allah (aday 999 sınır vakası, 34:6 emsali)
 '35:15:9':  'ilahi', '35:15:10': 'ilahi',   # ve'llâhu huve'l-ğaniyyu'l-hamîd — huve'nin haberi
 '35:17:5':  'degil',                         # ve mâ zâlike ... bi-azîz — 'güç, zor' işin sıfatı
 '35:19:4':  'degil',                         # el-a'mâ ve'l-basîr (gören insan)
 '35:20:4':  'degil',                         # ve le'n-nûr (ışık)
 # sûre 35, blok 21-30
 '35:22:3':  'degil',                         # el-ahyâ' (diriler, insan)
 '35:28:13': 'degil',                         # el-'ulemâ' (âlimler, insan)
 '35:28:16': 'ilahi', '35:28:17': 'ilahi',   # inna'llâha azîzun ğafûr — inne'nin haberi
 '35:30:7':  'ilahi', '35:30:8':  'ilahi',   # innehû ğafûrun şekûr — O'na dönen zamir, inne'nin haberi
 # sûre 35, blok 31-40
 '35:31:15': 'ilahi', '35:31:16': 'ilahi',   # inna'llâhe bi-ibâdihî le-habîrun basîr — inne'nin haberi
 '35:32:21': 'degil',                         # el-fadlu'l-kebîr (fadlın sıfatı)
 '35:34:10': 'ilahi', '35:34:11': 'ilahi',   # inne rabbenâ le-ğafûrun şekûr — inne'nin haberi
 '35:37:25': 'degil',                         # fe-mâ li'z-zâlimîne min nasîr — olumsuzlanan, insan göndergeli
 '35:38:3':  'ilahi', '35:38:8':  'ilahi',   # inna'llâhe âlimu ğayb... / innehû alîmun — inne'nin haberi
 # sûre 35, blok 41-45
 '35:41:13': 'degil',                         # min ehadin min ba'dih — 'kimse', olumsuzlanan
 '35:41:18': 'ilahi', '35:41:19': 'ilahi',   # innehû kâne halîmen ğafûrâ — kâne haberi
 '35:43:16': 'degil',                         # sünnete'l-evvelîn (öncekiler, insan)
 '35:44:29': 'ilahi', '35:44:30': 'ilahi',   # innehû kâne alîmen qadîrâ — kâne haberi
 '35:45:25': 'ilahi',                         # kâne bi-ibâdihî basîrâ — kâne haberi
 # sûre 36, blok 1-10
 '36:2:2':   'degil',                         # ve'l-qur'âni'l-hakîm — Kur'an'ın sıfatı
 '36:5:2':   'ilahi', '36:5:3':   'ilahi',   # tenzîle'l-azîzi'r-rahîm — tamlama içinde ad, göndergesi Allah (aday 999, üçüncü vaka)
 # sûre 36, blok 11-20
 '36:11:7':  'ilahi',                         # haşiye'r-rahmâne — bağımsız ad (nesne), göndergesi Allah; tanım dışı (aday 1019, 999 emsali)
 '36:11:12': 'degil',                         # ecrin kerîm (ödülün sıfatı)
 '36:12:14': 'degil',                         # fî imâmin mübîn (kitabın sıfatı)
 '36:15:9':  'ilahi',                         # ve mâ enzele'r-rahmânu — bağımsız ad (özne), göndergesi Allah (aday 1019)
 '36:17:5':  'degil',                         # el-belâğu'l-mübîn (tebliğin sıfatı)
 # sûre 36, blok 21-30
 '36:23:7':  'ilahi',                         # in yuridni'r-rahmânu — bağımsız ad (şart cümlesinde özne), göndergesi Allah; tanım dışı (aday 1019, üçüncü vaka)
 '36:24:5':  'degil',                         # fî dalâlin mübîn (sapıklığın sıfatı)
 # sûre 36, blok 31-40
 '36:38:7':  'ilahi', '36:38:8':  'ilahi',   # zâlike taqdîru'l-azîzi'l-alîm — tamlama içinde ad, göndergesi Allah (aday 999, dördüncü vaka)
 # sûre 36, blok 41-50
 '36:47:24': 'degil',                         # in entum illâ fî dalâlin mübîn (sapıklığın sıfatı; inkârcıların sözü)
 # sûre 36, blok 51-60
 '36:52:10': 'ilahi',                         # hâzâ mâ va'ade'r-rahmânu — bağımsız ad (özne), göndergesi Allah; tanım dışı (aday 1019, dördüncü vaka)
 '36:58:1':  'degil',                         # selâmun qavlen — esenlik sözü (nekre), ad olarak es-Selâm değil
 '36:58:5':  'ilahi',                         # min rabbin rahîm — Rab'bin sıfatı
 '36:60:13': 'degil',                         # aduvvun mübîn (düşmanın sıfatı, şeytan)
 # sûre 36, blok 61-70
 '36:69:12': 'degil',                         # zikrun ve qur'ânun mübîn (Kur'an'ın sıfatı)
 # sûre 36, blok 61-70 (ek)
 '36:70:4':  'degil',                         # men kâne hayyen — diri olan (insan; kâne haberi ama gönderge insan)
 # sûre 36, blok 71-83
 '36:77:11': 'degil',                         # hasîmun mübîn (insanın sıfatı)
 '36:79:10': 'ilahi',                         # ve huve bi-kulli halqin alîm — O'na dönen zamirin haberi
 '36:81:13': 'ilahi', '36:81:14': 'ilahi',   # ve huve'l-hallâqu'l-alîm — O'na dönen zamirin haberi
 # sûre 36, blok 71-83 (ek)
 '36:79:5':  'degil',                         # enşeehâ evvele merratin — 'ilk kez' (zaman, sıfat değil)
 # sûre 37, blok 11-20
 '37:15:6':  'degil',                         # sihrun mübîn — sihrin sıfatı (inkârcıların sözü)
 '37:17:2':  'degil',                         # âbâunâ'l-evvelûn — 'ilk atalar', insanın sıfatı (ölçüm satırı 'esmâ yok', 1022)
 # sûre 37, blok 21-30
 '37:29:5':  'degil',                         # lem tekûnû mu'minîn — insanların sıfatı (kâne haberi, gönderge insan)
 # sûre 37, blok 51-60
 '37:59:3':  'degil',                         # mevtetene'l-ûlâ — 'ilk ölümümüz' (ölümün sıfatı, zaman sırası)
 # sûre 37, blok 71-80
 '37:71:5':  'degil',                         # ekseru'l-evvelîn — 'öncekiler' (insanlar, zaman sırası)
 '37:75:5':  'ilahi',                         # fe-le-ni'me'l-mucîbûn — övülen 'biz' (Tanrı); çoğul biçim (azamet çoğulu), SINIR VAKASI (999/1019 ailesi)
 '37:78:4':  'degil',                         # fi'l-âhirîn — 'sonrakiler' (insanlar)
 '37:79:1':  'degil',                         # selâmun alâ Nûh — selam/esenlik dileği, ad değil
 # sûre 37, blok 81-90
 '37:81:4':  'degil',                         # min ibâdine'l-mu'minîn — kulların sıfatı (insan)
 '37:101:3': 'degil', # halîm gulâmın sıfatı (bi-ğulâmin halîm)
 '37:106:5': 'degil', # el-belâu'l-mubîn — belânın sıfatı
 '37:108:4': 'degil', # fi'l-âhirîn — sonrakiler (nakarat, 37:78:4 ile aynı karar)
 '37:109:1': 'degil', # selâmun alâ İbrâhîm — selam cümlesi (37:79:1 ile aynı karar)
 '37:111:4': 'degil', # mu'minîn — kulların sıfatı (37:81 nakaratı)
 '37:113:10': 'degil', # zâlimun li-nefsihî mubîn — sıfat
 '37:119:4': 'degil', # fi'l-âhirîn — sonrakiler (37:78:4 kararı)
 '37:120:1': 'degil', # selâmun alâ Mûsâ ve Hârûn — selam cümlesi (37:79:1 kararı)
 '37:122:4': 'degil', # mu'minîn — kulların sıfatı (37:111 kararı)
 '37:125:5': 'ilahi', # ahsene'l-hâlikîn — gönderge Allah (37:126 'Allâhe' bedel); çoğul sıfat tamlaması, sınır vakası (37:75:5 emsali)
 '37:126:5': 'degil', # âbâikumu'l-evvelîn — ataların sıfatı (37:17 emsali)
 '37:129:4': 'degil', # fi'l-âhirîn (37:78:4 kararı)
 '37:130:1': 'degil', # selâmun alâ il yâsîn (37:79:1 kararı)
 '37:132:4': 'degil', # mu'minîn — kulların sıfatı (37:111 kararı)
 '37:156:4': 'degil', # sultânun mubîn — delilin sıfatı
 '37:168:6': 'degil', # mine'l-evvelîn — öncekiler (37:17 emsali)
 '37:181:1': 'degil', # selâmun ale'l-murselîn — selam cümlesi (37:79:1 kararı)
 '38:7:6': 'degil', # fi'l-milleti'l-âhira — dinin sıfatı (son/öteki)
 '38:9:6': 'ilahi', # rabbike'l-azîz — Rab'bin sıfatı
 '38:9:7': 'ilahi', # rabbike'l-vehhâb — Rab'bin sıfatı
 '38:35:10': 'degil', # lâ yenbeğî li-ehadin min ba'dî — 'kimse' (olumsuz bağlamda belirsiz zamir), ilahi gönderge yok
 '38:35:15': 'ilahi', # inneke ente'l-vehhâb — Rab'be hitap (2MS), haber
 '38:65:11': 'ilahi', # illa'llâhu'l-vâhidu'l-qahhâr — lafzın sıfatı
 '38:66:6': 'ilahi', # rabbu's-semâvâti … el-azîz — Rab'bin sıfatı
 '38:66:7': 'ilahi', # … el-ğaffâr — Rab'bin sıfatı
 '38:70:8': 'degil', # nezîrun mubîn — uyarıcının (1S) sıfatı
 '38:71:6': 'ilahi', # innî hâliqun beşeren — inne'nin haberi, 1S konuşan Rab (34:11 emsali)
    '39:1:5': 'ilahi',  # lafzın sıfatı (el-azîz)
    '39:1:6': 'ilahi',  # lafzın sıfatı (el-hakîm)
    '39:3:9': 'degil',  # evliyâ: edinilen dostlar, isim değil
    '39:4:16': 'ilahi',  # lafzın sıfatı (el-vâhidu'l-qahhâr)
    '39:5:22': 'ilahi',  # elâ huve'l-azîz — huve Allah'a döner
    '39:5:23': 'ilahi',  # elâ huve'l-ğaffâr — huve Allah'a döner
    '39:7:5': 'ilahi',  # inne'llâhe ğaniyyun — inne haberi
    '39:7:29': 'ilahi',  # innehû alîm — inne haberi, zamir Rab'a döner
    '39:9:9': 'degil',  # el-âhira: âhiret sıfatı, isim değil
    '39:12:4': 'degil',  # evvele'l-muslimîn — 'ilk', isim değil
    '39:15:19': 'degil',  # el-husrânu'l-mubîn — husrânın sıfatı
    '39:22:8': 'degil',  # alâ nûrin min rabbih — Rab'den gelen ışık, isim değil
    '39:22:20': 'degil',  # dalâlin mubîn — sapkınlığın sıfatı
    '39:23:34': 'degil',  # fe-mâ lehû min hâd — olumsuz nekre, 'yol gösteren yok'
    '39:26:8': 'degil',  # el-âhira — âhiret sıfatı
    '39:36:15': 'degil',  # fe-mâ lehû min hâd — olumsuz nekre (39:23 emsali)
    '39:37:10': 'ilahi',  # e-leyse'llâhu bi-azîzin — lafzın haberi
    '39:41:18': 'degil',  # ve mâ ente aleyhim bi-vekîl — 2MS'ye olumsuz haber
    '39:45:10': 'degil',  # el-âhira — âhiret sıfatı
    '39:46:6': 'ilahi',  # Allâhumme … âlime'l-ğayb — nidâ edilen Allah'ın sıfatı
    '39:53:19': 'ilahi',  # innehû huve'l-ğafûr — zamir Allah'a döner
    '39:53:20': 'ilahi',  # er-rahîm — aynı terkip
    '39:60:14': 'degil',  # li'l-mutekebbirîn — büyüklenen insanlar (çoğul)
    '39:62:2': 'ilahi',  # Allâhu hâliqu kulli şey' — lafzın haberi
    '39:62:9': 'ilahi',  # ve huve alâ kulli şey'in vekîl — zamir Allah'a döner
    '39:66:6': 'degil',  # mine'ş-şâkirîn — 2MS'ye emir, şükredenler (insanlar, çoğul)
    '39:69:3': 'degil',  # bi-nûri rabbihâ — Rabbin nuru (Rab'dan ışık; nûr emsali)
    '39:69:9': 'degil',  # ve'ş-şuhedâ — şahitler (insanlar, çoğul)
    '39:72:9': 'degil',  # mesve'l-mutekebbirîn — büyüklenenler (insanlar, çoğul)
    '39:73:16': 'degil',  # selâmun aleykum — bekçilerin selamlaması (esenlik dileği)
    # sûre 40 (Ğâfir) blok 1-10 (2026-10-11)
    '40:2:5': 'ilahi',  # mina'llâhi'l-azîz — lafzın sıfatı
    '40:2:6': 'ilahi',  # el-alîm — aynı terkip
    '40:8:15': 'ilahi',  # inneke ente'l-azîz — meleklerin Rabbe hitabı, zamir Rab'be döner
    '40:8:16': 'ilahi',  # el-hakîm — aynı terkip
    # sûre 40 (Ğâfir) blok 11-20 (2026-10-11)
    '40:12:14': 'ilahi',  # fe'l-hukmu li'llâhi'l-aliyy — lafzın sıfatı
    '40:12:15': 'ilahi',  # el-kebîr — aynı terkip
    '40:16:15': 'ilahi',  # li'llâhi'l-vâhidi'l-qahhâr — lafzın sıfatı
    '40:20:14': 'ilahi',  # inna'llâhe huve's-semî' — zamir lafza döner
    '40:20:15': 'ilahi',  # el-basîr — aynı terkip
    # sûre 40 (Ğâfir) blok 21-30 (2026-10-11)
    '40:22:11': 'ilahi',  # innehû qaviyyun şedîdu'l-iqâb — zamir lafza döner
    '40:23:6': 'degil',  # sultânin mubîn — Mûsâ'ya verilen delilin sıfatı
    '40:27:9': 'degil',  # min kulli mutekebbir — büyüklenen insan (nekre)
    '40:28:3': 'degil',  # racülun mu'min — inanan adam
    '40:29:5': 'degil',  # zâhirîne fi'l-ard — üstün olanlar (insanlar, çoğul)
    # sûre 40 (Ğâfir) blok 31-40 (2026-10-11)
    '40:33:16': 'degil',  # fe-mâ lehû min hâd — olumsuz nekre (39:23 emsali)
    '40:35:22': 'degil',  # kulli qalbi mutekebbir — büyüklenen kalp (insan)
    '40:35:23': 'degil',  # cebbâr — aynı terkip, kalbin sıfatı
    '40:39:8': 'degil',  # el-âhira — âhiret sıfatı
    '40:40:16': 'degil',  # ve huve mu'min — iman eden insan
    # sûre 40 (Ğâfir) blok 41-50 (2026-10-11)
    '40:42:14': 'ilahi',  # ed'ûkum ile'l-azîz — çağrılan Allah'ın sıfatı
    '40:42:15': 'ilahi',  # el-ğaffâr — aynı terkip
    '40:43:13': 'degil',  # fi'l-âhira — âhiret sıfatı
    '40:44:11': 'ilahi',  # inna'llâhe basîrun bi'l-ibâd — lafzın haberi
    # sûre 40 (Ğâfir) blok 51-60 (2026-10-11)
    '40:56:22': 'ilahi',  # innehû huve's-semî' — zamir Allah'a döner
    '40:56:23': 'ilahi',  # el-basîr — aynı terkip
    '40:58:4': 'degil',  # el-a'mâ ve'l-basîr — gören (insan), körün karşıtı
    # sûre 40 (Ğâfir) blok 61-70 (2026-10-11)
    '40:62:4': 'ilahi',  # zâlikumu'llâhu rabbukum hâliqu kulli şey' — Allah'ın sıfatı
    '40:65:2': 'ilahi',  # huve'l-hayy — zamir Allah'a döner (40:64)
    # sûre 40 (Ğâfir) blok 71-80 (2026-10-11)
    '40:76:8': 'degil',  # fe-bi'se mesve'l-mutekebbirîn — büyüklenenler (insan), çoğul
    # sûre 41 (Fussilet) blok 1-10 (2026-10-11)
    '41:2:3': 'ilahi',  # tenzîlun mine'r-rahmân — indirenin adı
    '41:2:4': 'ilahi',  # er-rahîm — aynı terkip
    '41:7:6': 'degil',  # bi'l-âhira — âhiret (son yurt), esmâ 'el-âhir' değil
    # sûre 41 (Fussilet) blok 11-20 (2026-10-11)
    '41:12:18': 'ilahi',  # zâlike taqdîru'l-azîz — takdirin sahibi
    '41:12:19': 'ilahi',  # el-alîm — aynı terkip
    '41:16:15': 'degil',  # ve le-azâbu'l-âhira — âhiret
    # sûre 41 (Fussilet) blok 21-30 (2026-10-11)
    '41:21:15': 'degil',  # halaqakum evvele merra — ilk kez (zarf), esmâ 'el-evvel' değil
    # sûre 41 (Fussilet) blok 31-40 (2026-10-11)
    '41:31:2': 'degil',  # nahnu evliyâukum — meleklerin sözü, dostlarınız (çoğul)
    '41:31:7': 'degil',  # ve fi'l-âhira — âhiret
    '41:32:3': 'ilahi',  # nuzulen min ğafûrin rahîm
    '41:32:4': 'ilahi',  # aynı terkip
    '41:34:16': 'degil',  # ke-ennehu veliyyun hamîm — sıcak dost (benzetme)
    '41:36:10': 'ilahi',  # innehu huve's-semî'u'l-alîm
    '41:36:11': 'ilahi',  # aynı terkip
    '41:39:22': 'ilahi',  # innehu alâ kulli şey'in qadîr
    '41:40:26': 'ilahi',  # innehu bi-mâ ta'melûne basîr
    # sûre 41 (Fussilet) blok 41-50 (2026-10-11)
    '41:41:9': 'degil',  # ve innehû le-kitâbun azîz — kitabın sıfatı
    '41:42:12': 'ilahi',  # tenzîlun min hakîmin hamîd
    '41:42:13': 'ilahi',  # aynı terkip
    '41:47:28': 'degil',  # mâ minnâ min şehîd — şahit (çağrılanların sözü)
    # sûre 41 (Fussilet) blok 51-54 (2026-10-11)
    '41:53:19': 'ilahi',  # e-ve lem yekfi bi-rabbike ennehû alâ kulli şey'in şehîd
    '41:54:12': 'ilahi',  # e-lâ innehû bi-kulli şey'in muhît
    # sûre 42 (Şûrâ) blok 1-10 (2026-10-11)
    '42:3:9': 'ilahi',  # allâhu'l-azîzu'l-hakîm
    '42:3:10': 'ilahi',  # aynı terkip
    '42:4:9': 'ilahi',  # ve huve'l-aliyyu'l-azîm
    '42:5:18': 'ilahi',  # inne'llâhe huve'l-ğafûru'r-rahîm
    '42:5:19': 'ilahi',  # aynı terkip
    '42:6:5': 'degil',  # min dûnihî evliyâ — edinilen dostlar (çoğul)
    '42:6:7': 'ilahi',  # allâhu hafîzun aleyhim
    '42:6:12': 'degil',  # ve mâ ente aleyhim bi-vekîl — muhatap (2MS)
    '42:8:17': 'degil',  # mâ lehum min veliyyin — olumsuz, genel
    '42:8:19': 'degil',  # ve lâ nasîr — aynı
    '42:9:5': 'degil',  # min dûnihî evliyâ — edinilen dostlar
    '42:9:8': 'ilahi',  # fe'llâhu huve'l-veliyy
    '42:9:16': 'ilahi',  # ve huve alâ kulli şey'in qadîr
    # sûre 42 (Şûrâ) blok 11-20 (2026-10-12)
    '42:11:18': 'ilahi',  # ve huve's-semî'u'l-basîr
    '42:11:19': 'ilahi',  # aynı terkip
    '42:12:13': 'ilahi',  # innehû bi-kulli şey'in alîm
    '42:17:11': 'degil',  # la'alle's-sâ'ate qarîb — saatin yakınlığı
    '42:19:2': 'ilahi',  # allâhu latîfun bi-ibâdih
    '42:19:8': 'ilahi',  # ve huve'l-qaviyyu'l-azîz
    '42:19:9': 'ilahi',  # aynı terkip
    '42:20:5': 'degil',  # harse'l-âhira — âhiret
    '42:20:20': 'degil',  # fi'l-âhira — âhiret
    # sûre 42 (Şûrâ) blok 21-30 (2026-10-12)
    '42:22:24': 'degil',  # zâlike huve'l-fadlu'l-kebîr — lütfun sıfatı
    '42:23:28': 'ilahi',  # inne'llâhe ğafûrun şekûr
    '42:23:29': 'ilahi',  # aynı terkip
    '42:24:20': 'ilahi',  # innehû alîmun bi-zâti's-sudûr
    '42:27:16': 'ilahi',  # innehû bi-ibâdihî habîrun basîr
    '42:27:17': 'ilahi',  # aynı terkip
    '42:28:12': 'ilahi',  # ve huve'l-veliyyu'l-hamîd
    '42:28:13': 'ilahi',  # aynı terkip
    '42:29:16': 'ilahi',  # ve huve alâ cem'ihim … qadîr
'42:31:12': 'degil',  # 'min dûni'llâhi min veliyy' — Allah'tan başka dost yok; olumsuzlanan sıfat (42:8 emsali)
'42:31:14': 'degil',  # 've lâ nasîr' — olumsuzlanan yardımcı (42:8 emsali)
'42:33:15': 'degil',  # 'li-kulli sabbârin şekûr' — insan sıfatı
'42:44:7': 'degil',  # 'fe-mâ lehû min veliyy' — olumsuzlanan dost
'42:46:5': 'degil',  # 'min evliyâe yansurûnehum' — olumsuzlanan dostlar
'42:48:6': 'degil',  # 'fe-mâ erselnâke aleyhim hafîzâ' — muhatap için, olumsuz
'42:50:10': 'ilahi',  # innehû alîmun qadîr
'42:50:11': 'ilahi',  # aynı terkip
'42:51:21': 'ilahi',  # innehû aliyyun hakîm
'42:51:22': 'ilahi',  # aynı terkip
'42:52:16': 'degil',  # 'ce'alnâhu nûran' — vahyedilen ruh/kitap için
    # sûre 43 (Zuhruf) blok 1-10 (2026-10-12)
'43:2:2': 'degil',  # ve'l-kitâbi'l-mubîn — kitabın sıfatı (34:3, 36:12 emsali)
'43:4:6': 'degil',  # innehû fî ummi'l-kitâbi ledeynâ le-aliyyun — zamir 'hû' kitap/Kur'an (43:2-3); kitabın sıfatı (41:41 emsali)
'43:4:7': 'degil',  # aynı terkip — kitabın sıfatı (36:2 'el-qur'âni'l-hakîm' emsali)
'43:6:6': 'degil',  # fi'l-evvelîn — öncekiler (insanlar)
'43:8:7': 'degil',  # meselu'l-evvelîn — öncekiler (insanlar)
'43:9:9': 'ilahi',  # halaqahunne'l-azîzu'l-alîm — yaratma fiilinin fâili; alıntı içinde (sorulanların cevabı)
'43:9:10': 'ilahi',  # aynı terkip
    # sûre 43 (Zuhruf) blok 11-20 (2026-10-12)
'43:15:9': 'degil',  # inne'l-insâne le-kefûrun mubîn — insanın sıfatı
'43:17:3': 'degil',  # ehaduhum — 'onlardan biri'
'43:17:6': 'ilahi',  # bi-mâ darabe li'r-rahmâni meselen — bağımsız ad, göndergesi Allah (aday 1019, 36:11 emsali)
'43:18:9': 'degil',  # ve huve fi'l-hisâmi ğayru mubîn — olumsuzlanan, insan sıfatı
'43:19:6': 'ilahi',  # ibâdu'r-rahmân — bağımsız ad, göndergesi Allah (aday 1019)
'43:20:4': 'ilahi',  # lev şâe'r-rahmânu — bağımsız ad (özne), alıntı içinde (onların sözü)
    # sûre 43 (Zuhruf) blok 21-30 (2026-10-12)
'43:29:9': 'degil',  # ve rasûlun mubîn — elçinin sıfatı
    # sûre 43 (Zuhruf) blok 31-40 (2026-10-12)
'43:33:10': 'ilahi',  # li-men yekfuru bi'r-rahmân — bağımsız ad, göndergesi Allah (aday 1019)
'43:35:9': 'degil',  # ve'l-âhiratu inde rabbike — âhiret (yurt), sıfat değil
'43:36:5': 'ilahi',  # an zikri'r-rahmân — bağımsız ad, göndergesi Allah (aday 1019)
'43:40:11': 'degil',  # fî dalâlin mubîn — sapkınlığın sıfatı
    # sûre 43 (Zuhruf) blok 41-50 (2026-10-12)
'43:42:7': 'ilahi',  # fe-innâ aleyhim muqtedirûn — 1P (azamet çoğulu) yüklemi; SINIR VAKASI (37:75:5 emsali)
'43:45:11': 'ilahi',  # min dûni'r-rahmân — bağımsız ad, göndergesi Allah (aday 1019)
    # sûre 43 (Zuhruf) blok 51-60 (2026-10-12)
'43:56:4': 'degil',  # mesel li'l-âhirîn — sonrakiler (insanlar)
    # sûre 43 (Zuhruf) blok 61-70 (2026-10-12)
'43:62:7': 'degil',  # aduwwun mubîn — şeytan sıfatı
    # sûre 43 (Zuhruf) blok 81-89 (2026-10-13)
'43:81:4': 'ilahi',  # in kâne li'r-rahmâni veled — bağımsız ad, göndergesi Allah (aday 1019)
'43:81:7': 'degil',  # fe-ene evvelu'l-âbidîn — kulluk edenlerin ilki (1S, insan)
'43:84:10': 'ilahi',  # ve huve'l-hakîmu'l-alîm — zamir 'huve' (43:84 başı 'ellezî fi's-semâi ilâh')
'43:84:11': 'ilahi',  # aynı terkip
'43:89:4': 'degil',  # ve qul selâm — selam sözü (nekre), ad olarak es-Selâm değil (36:58 kararı)
    # sûre 44 (Duhân) blok 1-10 (2026-10-13)
'44:2:2': 'degil',  # ve'l-kitâbi'l-mubîn — kitabın sıfatı (43:2 kararı)
'44:4:5': 'degil',  # kullu emrin hakîm — işin (emr) sıfatı
'44:6:6': 'ilahi',  # innehû huve's-semî'u'l-alîm — zamir 'huve' (Rab)
'44:6:7': 'ilahi',  # aynı terkip
'44:8:10': 'degil',  # âbâikumu'l-evvelîn — önceki atalar (insanlar)
'44:10:6': 'degil',  # bi-duhânin mubîn — dumanın sıfatı
    # sûre 44 (Duhân) blok 11-20 (2026-10-14)
'44:12:6': 'degil',  # innâ mu'minûn — azabın kalkmasını isteyenlerin sözü (insanlar)
'44:13:7': 'degil',  # rasûlun mubîn — elçinin sıfatı
'44:17:8': 'degil',  # rasûlun kerîm — elçinin sıfatı
'44:19:9': 'degil',  # bi-sultânin mubîn — delilin sıfatı
    # sûre 44 (Duhân) blok 21-30 (2026-10-14)
'44:26:3': 'degil',  # ve maqâmin kerîm — makamın (yerin) sıfatı
    # sûre 44 (Duhân) blok 31-40 (2026-10-14)
'44:33:7': 'degil',  # belâun mubîn — sınavın sıfatı
'44:35:5': 'degil',  # mevtetune'l-ûlâ — ilk ölüm (sıfat)
    # sûre 44 (Duhân) blok 41-50 (2026-10-14)
'44:41:4': 'degil',  # lâ yuğnî mevlen an mevlâ — dost / yakın (insan)
'44:41:6': 'degil',  # aynı terkip — ikinci 'mevlâ' (insan)
'44:42:7': 'ilahi',  # innehû huve'l-azîzu'r-rahîm — zamir 'huve', 44:42 lafız
'44:42:8': 'ilahi',  # aynı terkip
'44:49:4': 'degil',  # zuq inneke ente'l-azîzu'l-kerîm — azaptakine hitap (insan; alay işaretsiz), aday 1041 alanı
'44:49:5': 'degil',  # aynı terkip
    # sûre 44 (Duhân) blok 51-59 (2026-10-14)
'44:56:7': 'degil',  # ille'l-mevtete'l-ûlâ — 'ilk ölüm' sıfatı (ölüm), Allah değil
    # sûre 45 (Câsiye) blok 1-10 (2026-10-14)
'45:2:5': 'ilahi',  # mina'llâhi'l-azîzi'l-hakîm — lafzın sıfatı
'45:2:6': 'ilahi',  # aynı terkip
'45:3:6': 'degil',  # li'l-mu'minîn — inananlar (insan)
'45:10:16': 'degil',  # min dûni'llâhi evliyâ' — edinilen dostlar
    # sûre 45 (Câsiye) blok 11-20 (2026-10-14)
'45:19:11': 'degil',  # ba'duhum evliyâu ba'd — zâlimler birbirinin dostu (insan), aday 1041 alanı
'45:19:14': 'ilahi',  # va'llâhu veliyyu'l-muttaqîn — lafzın haberi, aday 1041 alanı
    # sûre 45 (Câsiye) blok 21-30 (2026-10-14)
'45:30:13': 'degil',  # zâlike huve'l-fevzu'l-mubîn — kurtuluşun sıfatı
    # sûre 45 (Câsiye) blok 31-37 (2026-10-14)
'45:37:7': 'ilahi',  # ve huve'l-azîzu'l-hakîm — zamir 'huve' (45:36 lafız, Rab); 45:2 ile aynı ikili
'45:37:8': 'ilahi',  # aynı terkip
    # sûre 46 (Ahkâf) blok 1-10 (2026-10-14)
'46:2:5': 'ilahi',  # mina'llâhi'l-azîzi'l-hakîm — lafzın sıfatı (45:2 ile aynı)
'46:2:6': 'ilahi',  # aynı terkip
'46:7:14': 'degil',  # sihrun mubîn — büyünün sıfatı (söyleyenlerin sözü)
'46:8:20': 'ilahi',  # kefâ bihî şehîden — 'bihî' lafız (46:8 'mina'llâh')
'46:8:24': 'ilahi',  # ve huve'l-ğafûru'r-rahîm — zamir 'huve'
'46:8:25': 'ilahi',  # aynı terkip
'46:9:24': 'degil',  # nezîrun mubîn — uyarıcının sıfatı (1S konuşan)
    # sûre 46 (Ahkâf) blok 11-20 (2026-10-14)
'46:17:28': 'degil',  # esâtîru'l-evvelîn — öncekilerin masalları (inkârcının sözü)
    # sûre 46 (Ahkâf) blok 31-35 (2026-10-14)
'46:32:14': 'degil',  # min dûnihî evliyâ' — Allah'tan başka dostlar (yokluğu söyleniyor)
'46:32:18': 'degil',  # fî dalâlin mubîn — sapıklığın sıfatı
'46:33:22': 'ilahi',  # innehû alâ kulli şey'in qadîr — zamir 'hû' (aynı ayette lafız)
    # sûre 47 (Muhammed) blok 11-20 (2026-10-14)
'47:11:4': 'ilahi',  # enna'llâhe mevle'llezîne âmenû — lafzın haberi, aday 1041 alanı (47:11:10 ile)
'47:11:10': 'degil',  # ve enne'l-kâfirîne lâ mevlâ lehum — inkâr edenlere mevlâ yok (yokluğu söyleniyor; 46:32 emsali)
'47:19:9': 'degil',  # ve li'l-mu'minîne ve'l-mu'minât — inananlar (insan; 45:3 emsali)
    # sûre 47 (Muhammed) blok 31-38 (2026-10-15)
'47:38:18': 'ilahi',  # ve'llâhu'l-ğaniyyu ve entumu'l-fuqarâ' — lafzın haberi; karşıtı 'fuqarâ'' (insan)
    # sûre 48 (Fetih) blok 1-10 (2026-10-15)
'48:1:5': 'degil',  # fethen mubînâ — fethin sıfatı (1P konuşan)
'48:3:4': 'degil',  # nasran azîzâ — yardımın sıfatı (masdarın sıfatı; aday 1041 alanı)
'48:4:7': 'degil',  # fî qulûbi'l-mu'minîn — inananlar (insan)
'48:4:18': 'ilahi',  # ve kâna'llâhu alîmen hakîmâ — lafzın haberi
'48:4:19': 'ilahi',  # aynı terkip
'48:5:2': 'degil',  # el-mu'minîne ve'l-mu'minât — inananlar (insan)
'48:7:7': 'ilahi',  # ve kâna'llâhu azîzen hakîmâ — lafzın haberi
'48:7:8': 'ilahi',  # aynı terkip
    # sûre 48 (Fetih) blok 11-20 (2026-10-15)
'48:11:37': 'ilahi',  # bel kâna'llâhu bimâ ta'melûne habîrâ — lafzın haberi
'48:12:7': 'degil',  # er-rasûlu ve'l-mu'minûn — inananlar (insan)
'48:14:13': 'ilahi',  # ve kâna'llâhu ğafûran rahîmâ — lafzın haberi
'48:14:14': 'ilahi',  # aynı terkip
'48:18:5': 'degil',  # ani'l-mu'minîn — inananlar (insan)
'48:18:19': 'degil',  # fethan qarîbâ — fethin sıfatı
'48:19:6': 'ilahi',  # ve kâna'llâhu azîzen hakîmâ — lafzın haberi (48:7 ile aynı)
'48:19:7': 'ilahi',  # aynı terkip
'48:20:15': 'degil',  # âyeten li'l-mu'minîn — inananlar (insan)
    # sûre 48 (Fetih) blok 21-29 (2026-10-15)
'48:21:14': 'ilahi',  # ve kâna'llâhu alâ kulli şey'in qadîrâ — lafzın haberi
'48:22:10': 'degil',  # lâ yecidûne veliyyen — olumsuzlanan başkası (33:65 formülü)
'48:22:12': 'degil',  # ve lâ nasîrâ — aynı
'48:24:19': 'ilahi',  # ve kâna'llâhu bimâ ta'melûne basîrâ — lafzın haberi
'48:25:15': 'degil',  # ricâlun mu'minûn — inananlar (insan)
'48:26:16': 'degil',  # ve ale'l-mu'minîn — inananlar (insan)
'48:26:28': 'ilahi',  # ve kâna'llâhu bi-kulli şey'in alîmâ — lafzın haberi
'48:27:28': 'degil',  # fethan qarîbâ — fethin sıfatı (48:18 emsali)
'48:28:14': 'ilahi',  # ve kefâ bi'llâhi şehîdâ — lafız için temyiz
'48:29:9': 'degil',  # ruhamâ'u beynehum — beraberindekilerin sıfatı (insan)
    # sûre 49 (Hucurât) blok 1-10 (2026-10-16)
'49:1:14': 'ilahi',  # inne'llâhe semî'un alîm — lafzın haberi
'49:1:15': 'ilahi',  # aynı terkip
'49:5:11': 'ilahi',  # ve'llâhu ğafûrun rahîm — lafzın haberi
'49:5:12': 'ilahi',  # aynı terkip
'49:8:6': 'ilahi',  # ve'llâhu alîmun hakîm — lafzın haberi
'49:8:7': 'ilahi',  # aynı terkip
'49:9:4': 'degil',  # tâ'ifetâni mine'l-mu'minîn — inananlar (insan)
'49:10:2': 'degil',  # innema'l-mu'minûne ihveh — inananlar (insan)
    # sûre 49 (Hucurât) blok 11-18 (2026-10-16)
'49:12:19': 'degil',  # e-yuhibbu ehadukum — 'biriniz' (insan, sayı)
'49:12:30': 'ilahi',  # inne'llâhe tevvâbun rahîm — lafzın haberi
'49:12:31': 'ilahi',  # aynı terkip
'49:13:19': 'ilahi',  # inne'llâhe alîmun habîr — lafzın haberi
'49:13:20': 'ilahi',  # aynı terkip
'49:14:26': 'ilahi',  # inne'llâhe ğafûrun rahîm — lafzın haberi
'49:14:27': 'ilahi',  # aynı terkip
'49:15:2': 'degil',  # innema'l-mu'minûn — inananlar (insan)
'49:16:16': 'ilahi',  # ve'llâhu bi-kulli şey'in alîm — lafzın haberi
'49:18:8': 'ilahi',  # ve'llâhu basîrun bimâ ta'melûn — lafzın haberi
    # sûre 50 (Qâf) blok 1-10 (2026-10-16)
'50:1:3': 'degil',  # ve'l-Qur'âni'l-mecîd — Kur'ân'ın sıfatı
'50:4:9': 'degil',  # kitâbun hafîz — kitabın sıfatı
'50:15:3': 'degil',  # bi'l-halqi'l-evvel — yaratmanın sıfatı (ilk yaratma)
'50:18:7': 'degil',  # ledeyhi raqîbun atîd — yanındaki gözetleyici, adsız; ilâhî ad değil
'50:21:6': 'degil',  # sâiqun ve şehîd — nefisle gelen adsız tanık
'50:32:6': 'degil',  # li-kulli evvâbin hafîz — koruyan kul, insanın sıfatı
'50:33:3': 'ilahi',  # haşiye'r-rahmâne bi'l-ğayb — ilâhî ad (meful)
'50:34:2': 'degil',  # udhulûhâ bi-selâm — esenlikle girme
'50:37:13': 'degil',  # ve huve şehîd — kulak veren kişi hazır / tanık
'50:41:7': 'degil',  # min mekânin qarîb — yerin sıfatı
'50:45:8': 'degil',  # ve mâ ente aleyhim bi-cebbâr — muhatap 2MS için olumsuzlanan
'51:25:5': 'degil',  # fe-qâlû selâmen — konukların selamı
'51:25:7': 'degil',  # qâle selâmun — İbrâhîm'in selamı
'51:28:9': 'degil',  # bi-ğulâmin alîm — müjdelenen oğlanın sıfatı
'51:30:7': 'ilahi',  # innehû huve'l-hakîm — Rab'bin sıfatı
'51:30:8': 'ilahi',  # el-alîm — Rab'bin sıfatı
'51:35:6': 'degil',  # mine'l-mu'minîn — Lût'un evindeki inananlar
'51:38:8': 'degil',  # bi-sultânin mubîn — delilin sıfatı
'51:50:8': 'degil',  # nezîrun mubîn — uyarıcının (1S) sıfatı
# sûre 51 blok 51-60
'51:51:11': 'degil',  # 'nezîrun mubîn' — uyarıcının sıfatı (51:50 ile aynı kalıp)
'51:55:5': 'degil',   # 'el-mu'minîn' — insanlar
'51:58:4': 'ilahi',   # 'inna'llâhe huve'r-razzâq' — lafzın yüklemi
'51:58:7': 'ilahi',   # 'zu'l-quvveti'l-metîn' — lafzın sıfatı
# sûre 52 blok 21-30
'52:28:8': 'ilahi',   # 'innehû huve'l-berr' — 'ned'ûhu' ile çağrılanın sıfatı; 52:27 lafız 'fe-menne'llâhu'
'52:28:9': 'ilahi',   # 'er-rahîm' — aynı göndergenin ikinci sıfatı
# sûre 52 blok 31-40
'52:35:8': 'degil',   # 'em humu'l-hâliqûn' — özne 'hum' (soru: kendileri mi yaratıcı); ilâhî ad değil
'52:38:9': 'degil',   # 'bi-sultânin mubîn' — delilin sıfatı
# sûre 53 blok 21-30
'53:25:2': 'degil',   # 'fe-li'llâhi'l-âhiratu' — âhiret (son yurt); lafzın yüklemi değil, mülk konusu
'53:25:3': 'degil',   # 've'l-ûlâ' — ilk (dünya); âhiret ile çift
'53:27:5': 'degil',   # 'lâ yu'minûne bi'l-âhira' — inanılmayan âhiret
# sûre 53 blok 31-40
'53:32:10': 'ilahi',  # 'inne rabbeke vâsi'u'l-mağfira' — Rab'bin yüklemi (izâfetle)
# sûre 53 blok 41-50
'53:50:4': 'degil',   # 'âden el-ûlâ' — Âd kavminin sıfatı (önceki)
# sûre 53 blok 51-62
'53:56:5': 'degil',   # 'mine'n-nuzuri'l-ûlâ' — önceki uyarıcıların sıfatı
# sûre 54 blok 41-50
'54:42:6': 'ilahi',   # 'ahze azîzin muqtedir' — nekre, mef'ûl-i mutlak izâfeti; yakalayan 1P ('fe-ehaznâhum') — gönderge 1P (sınır vakası, nekre)
'54:42:7': 'ilahi',   # 'muqtedir' — aynı göndergenin ikinci sıfatı
# sûre 54 blok 51-55
'54:53:3': 'degil',   # 'kullu sağîrin ve kebîr' — küçük ve büyük her şey (nekre, sayılan işler); ilâhî ad değil
'54:55:5': 'ilahi',   # ''inde melîkin muqtedir' — katında oturulan; nekre, gönderge Allah (sınır vakası, 54:42 emsali)
'54:55:6': 'ilahi',   # 'muqtedir' — aynı göndergenin ikinci sıfatı
# sûre 55 blok 1-10
'55:1:1': 'ilahi',    # 'er-rahmân' — tek kelimelik ayet; 55:2-4 fiillerinin öznesi (allema, halaqa)
# sûre 56 blok 11-20
'56:13:3': 'degil',   # 'mine'l-evvelîn' — öncekiler (insanlar; 56:14 'mine'l-âhirîn' karşılığı); ölçüm satırında görünmüyor, esma_kayit e_oto (aday 1022)
'56:14:3': 'degil',   # 'mine'l-âhirîn' — sonrakiler (insanlar; 56:13 'mine'l-evvelîn' karşılığı), 37:78:4 emsali
# sûre 56 blok 21-30
'56:26:3': 'degil',   # 'illâ qîlen selâmen' — işitilen söz: selam (nekre), ad olarak es-Selâm değil (36:58 kararı)
'56:26:4': 'degil',   # 'selâmen' tekrarı — aynı söz (56:26:3 kararı)
# sûre 56 blok 31-40
'56:39:3': 'degil',   # 'sulletun mine'l-evvelîn' — öncekiler (insanlar; 56:13:3 kararı)
'56:40:3': 'degil',   # 've sulletun mine'l-âhirîn' — sonrakiler (insanlar; 56:14:3 kararı)
# sûre 56 blok 41-50
'56:44:4': 'degil',   # 'lâ bâridin ve lâ kerîm' — 'yahmûm' gölgesinin olumsuzlanan sıfatı; ilâhî ad değil
'56:48:2': 'degil',   # 'âbâ'unâ'l-evvelûn' — ilk atalar, insanın sıfatı (37:17:2 kararı; ölçüm satırında 'esmâ yok' — 1022)
'56:49:3': 'degil',   # 'inne'l-evvelîne' — öncekiler (insanlar; 56:13:3 kararı)
'56:49:4': 'degil',   # 've'l-âhirîn' — sonrakiler (insanlar; 56:14:3 kararı)
# sûre 56 blok 51-60
'56:59:5': 'ilahi',   # 'em nahnu'l-hâliqûn' — 1P (azamet çoğulu) yüklemi, 'e-entum tahluqûnehû' sorusunun karşıtı; SINIR VAKASI (43:42:7 emsali; 52:35:8 'em humu'l-hâliqûn' değil kararının karşıtı)
# sûre 56 blok 61-70
'56:62:4': 'degil',   # 'en-neş'ete'l-ûlâ' — ilk yaratılış, 'neş'e'nin sıfatı (36:79:5 'evvele merra' emsali); ölçüm satırında 'esmâ yok' (1022)
# sûre 56 blok 71-80
'56:77:3': 'degil',   # 'innehû le-qur'ânun kerîm' — Kur'ân'ın sıfatı (nekre); ilâhî ad değil (56:44:4 'kerîm' sıfat kararı)
# sûre 56 blok 91-96
'56:91:1': 'degil',   # 'fe-selâmun leke min ashâbi'l-yemîn' — nekre selâm / esenlik sözü (selamlama); ilâhî ad değil (56:26:3, 37:79:1 kararları)
# sûre 57 blok 1-6
'57:1:8': 'ilahi',    # 've huve'l-azîzu'l-hakîm' — 'huve' göndergesi aynı ayette lafız 'lillâhi'
'57:1:9': 'ilahi',    # 'el-hakîm' — aynı göndergenin ikinci sıfatı (57:1:8 kararı)
'57:2:11': 'ilahi',   # 've huve alâ kulli şey'in qadîr' — 'huve' 57:2 'lehû mulku's-semâvât' sahibi (57:1 lafız)
'57:3:2': 'ilahi',    # 'huve'l-evvel' — 'huve' 57:1-2 göndergesi; insan 'evvelîn' kararlarından (56:13:3) ayrı
'57:3:3': 'ilahi',    # 've'l-âhir' — aynı gönderge (57:3:2 kararı); insan 'âhirîn' (56:14:3) ayrı
'57:3:4': 'ilahi',    # 've'z-zâhir' — aynı gönderge
'57:3:5': 'ilahi',    # 've'l-bâtın' — aynı gönderge
'57:3:9': 'ilahi',    # 've huve bi-kulli şey'in alîm' — aynı gönderge
'57:4:36': 'ilahi',   # 'va'llâhu bimâ ta'melûne basîr' — lafzın haberi
'57:6:10': 'ilahi',   # 've huve alîmun bi-zâti's-sudûr' — 'huve' 57:5 lafız 've ile'llâhi'
# sûre 57 blok 7-10
'57:7:15': 'degil',   # 'lehum ecrun kebîr' — ecrin sıfatı (35:7:13 kararı)
'57:8:15': 'degil',   # 'in kuntum mu'minîn' — muhatap 2MP insanların sıfatı (37:29:5 kararı)
'57:9:12': 'degil',   # 'mine'z-zulumâti ile'n-nûr' — ışık, karanlıkların karşıtı; isim değil (35:20:4 kararı)
'57:9:16': 'ilahi',   # 'inne'llâhe bikum le-ra'ûfun' — lafzın haberi
'57:9:17': 'ilahi',   # 'rahîm' — aynı göndergenin ikinci sıfatı
'57:10:37': 'ilahi',  # 've'llâhu bimâ ta'melûne habîr' — lafzın haberi
# sûre 57 blok 11-15
'57:11:12': 'degil',  # 've lehû ecrun kerîm' — ecrin sıfatı (57:7:15 kararı)
'57:12:3': 'degil',   # 'terâ'l-mu'minîne ve'l-mu'minât' — insanlar (57:8:15 kararı)
'57:12:6': 'degil',   # 'yes'â nûruhum' — inananların ışığı (57:9:12 kararı)
'57:13:10': 'degil',  # 'naqtebis min nûrikum' — inananların ışığı (57:12:6 kararı)
'57:13:15': 'degil',  # 'fe'ltemisû nûrâ' — ışık, nekre (57:12:6 kararı)
'57:13:21': 'degil',  # 'bâtınuhû fîhi'r-rahme' — surun içi; 57:3 'el-bâtın' İLÂHÎ kararının karşıtı (aday 1041)
'57:13:24': 'degil',  # 've zâhiruhû min qibelihi'l-azâb' — surun dışı; 57:3 'ez-zâhir' İLÂHÎ kararının karşıtı (aday 1041)
'57:15:13': 'degil',  # 'hiye mevlâkum' — gönderge 'en-nâr' (ateş); ilâhî ad değil
# sûre 57 blok 16-19
'57:18:12': 'degil',  # 've lehum ecrun kerîm' — ecrin sıfatı (57:11:12 kararı)
'57:19:8': 'degil',   # 've'ş-şuhedâ'u inde rabbihim' — insanlar (çoğul); ilâhî ad değil
'57:19:13': 'degil',  # 'lehum ecruhum ve nûruhum' — inananların ışığı (57:12:6 kararı)
# sûre 57 blok 20-22
'57:20:27': 'degil',  # 've fi'l-âhirati azâbun şedîd' — âhiret (yurt); 57:3:3 'el-âhir' İLÂHÎ kararından ayrı
# sûre 57 blok 23-26
'57:24:11': 'ilahi',  # 'fe-inne'llâhe huve'l-ğaniyyu'l-hamîd' — lafzın haberi
'57:24:12': 'ilahi',  # 'el-hamîd' — aynı göndergenin ikinci sıfatı
'57:25:27': 'ilahi',  # 'inne'llâhe qaviyyun azîz' — lafzın haberi
'57:25:28': 'ilahi',  # 'azîz' — aynı göndergenin ikinci sıfatı
# sûre 57 blok 27-29
'57:28:14': 'degil',  # 'yec'al lekum nûran temşûne bih' — inananlara verilen ışık (57:12:6 kararı)
'57:28:20': 'ilahi',  # 've'llâhu ğafûrun rahîm' — lafzın haberi
'57:28:21': 'ilahi',  # 'rahîm' — aynı göndergenin ikinci sıfatı
# sûre 58 blok 1-4 (2026-10-21)
'58:1:17': 'ilahi',  # semî' — lafzın haberi (inne'llâhe semî'un basîr)
'58:1:18': 'ilahi',  # basîr — aynı haber, çift
'58:2:22': 'ilahi',  # afuvv — ve inne'llâhe le-afuvvun ğafûr
'58:2:23': 'ilahi',  # ğafûr — aynı haber, çift
'58:3:21': 'ilahi',  # habîr — va'llâhu bimâ ta'melûne habîr
# sûre 58 blok 5-7 (2026-10-21)
'58:6:15': 'ilahi',  # şehîd — va'llâhu alâ kulli şey'in şehîd, lafzın haberi
'58:7:47': 'ilahi',  # alîm — inne'llâhe bi-kulli şey'in alîm, lafzın haberi
# sûre 58 blok 8-10 (2026-10-21)
'58:10:17': 'degil',  # 'el-mu'minûn' — çoğul, inananlar ('fe-l-yetevekkeli'l-mu'minûn'); Allah adı değil
# sûre 58 blok 11-13 (2026-10-21)
'58:11:30': 'ilahi',  # habîr — va'llâhu bimâ ta'melûne habîr, lafzın haberi
'58:12:21': 'ilahi',  # ğafûr — fe-inna'llâhe ğafûrun rahîm
'58:12:22': 'ilahi',  # rahîm — aynı haber, çift
'58:13:22': 'ilahi',  # habîr — va'llâhu habîrun bimâ ta'melûn
# sûre 58 blok 19-22 (2026-10-22)
'58:21:8': 'ilahi',  # qavî — inne'llâhe qaviyyun azîz, lafzın haberi
'58:21:9': 'ilahi',  # azîz — aynı haber, çift
'58:22:7': 'degil',  # 'el-yevmi'l-âhir' — günün sıfatı (son gün); 57:3 'el-âhir' İLÂHÎ kararının karşıtı
# sûre 59 blok 1-5
'59:1:10': 'ilahi',  # azîz — ve huve'l-azîzu'l-hakîm, zamir (Allah) haberi
'59:1:11': 'ilahi',  # hakîm — aynı haber, çift
'59:2:11': 'degil',  # 'evvel' — li-evveli'l-haşr, sürgünün ilki; Allah adı değil
'59:2:37': 'degil',  # 'el-mu'minîn' — çoğul, inananların elleri; Allah adı değil
'59:3:12': 'degil',  # 'el-âhira' — âhiret yurdu; Allah adı değil
# sûre 59 blok 6-10
'59:6:25': 'ilahi',  # qadîr — va'llâhu alâ kulli şey'in qadîr, lafzın haberi
'59:7:22': 'degil',  # 'el-ağniyâ'' — çoğul zenginler (beyne'l-ağniyâ'i minkum); Allah adı değil
'59:10:22': 'ilahi',  # ra'ûf — rabbenâ innake ra'ûfun rahîm, Rab hitabının haberi
'59:10:23': 'ilahi',  # rahîm — aynı haber, çift
# sûre 59 blok 11-17
'59:11:20': 'degil',  # 'ehaden' — 'lâ nutî'u fîkum ehaden ebedâ', hiç kimse; Allah adı değil
'59:15:5': 'degil',  # 'qarîben' — 'mine'llezîne min qablihim qarîbâ', yakın zamanda; Allah adı değil
# sûre 59 blok 18-24
'59:18:15': 'ilahi',  # habîr — inna'llâhe habîrun bimâ ta'melûn, lafzın haberi
'59:22:8': 'ilahi',  # âlim — âlimu'l-ğaybi ve'ş-şehâde, 'huve'llâh' haberi
'59:22:12': 'ilahi',  # rahmân — huve'r-rahmânu'r-rahîm
'59:22:13': 'ilahi',  # rahîm — aynı haber, çift
'59:23:8': 'ilahi',  # melik — huve'llâhu … el-melik
'59:23:9': 'ilahi',  # quddûs — aynı dizi
'59:23:10': 'ilahi',  # selâm — aynı dizi
'59:23:11': 'ilahi',  # mu'min — aynı dizi (59:2 çoğul 'mu'minîn' DEĞİL kararının karşıtı)
'59:23:12': 'ilahi',  # muheymin — aynı dizi
'59:23:13': 'ilahi',  # azîz — aynı dizi
'59:23:14': 'ilahi',  # cebbâr — aynı dizi
'59:23:15': 'ilahi',  # mutekebbir — aynı dizi
'59:24:3': 'ilahi',  # hâlik — huve'llâhu'l-hâlik
'59:24:4': 'ilahi',  # bâri' — aynı dizi
'59:24:5': 'ilahi',  # musavvir — aynı dizi
'59:24:16': 'ilahi',  # azîz — ve huve'l-azîzu'l-hakîm
'59:24:17': 'ilahi',  # hakîm — aynı haber, çift
# sûre 60 blok 1-3
'60:1:8': 'degil',  # 'evliyâ'' — çoğul dostlar ('lâ tettehizû aduvvî ve aduvvekum evliyâ''); Allah adı değil
'60:3:13': 'ilahi',  # basîr — va'llâhu bimâ ta'melûne basîr, lafzın haberi
# sûre 60 blok 4-7
'60:5:12': 'ilahi',  # azîz — innake ente'l-azîzu'l-hakîm, Rab hitabının haberi
'60:5:13': 'ilahi',  # hakîm — aynı haber, çift
'60:6:12': 'degil',  # 'el-yevme'l-âhir' — günün sıfatı; Allah adı değil (58:22 emsali)
'60:6:18': 'ilahi',  # ğanî — fe-inna'llâhe huve'l-ğaniyyu'l-hamîd
'60:6:19': 'ilahi',  # hamîd — aynı haber, çift
'60:7:12': 'ilahi',  # qadîr — va'llâhu qadîr, lafzın haberi
'60:7:14': 'ilahi',  # ğafûr — va'llâhu ğafûrun rahîm
'60:7:15': 'ilahi',  # rahîm — aynı haber, çift
# sûre 60 blok 8-10
'60:10:54': 'ilahi',  # alîm — va'llâhu alîmun hakîm, lafzın haberi
'60:10:55': 'ilahi',  # hakîm — aynı haber, çift
# sûre 60 blok 11-13
'60:11:21': 'degil',  # mu'minûn — 'entum bihî mu'minûn', inananların sıfatı
'60:12:37': 'ilahi',  # ğafûr — inna'llâhe ğafûrun rahîm, lafzın haberi
'60:12:38': 'ilahi',  # rahîm — aynı haber, çift
'60:13:13': 'degil',  # âhir — 'el-âhire' (âhiret), sıfat ismi değil
# sûre 61 blok 1-7
'61:1:10': 'ilahi',  # azîz — ve huve'l-azîzu'l-hakîm, zamir (Allah) haberi
'61:1:11': 'ilahi',  # hakîm — aynı haber, çift
'61:6:31': 'degil',  # mubîn — 'sihrun mubîn', sihrin sıfatı
# sûre 61 blok 8-14
'61:8:3': 'degil',   # 'nûra'llâh' — Allah'ın nuru, izâfet (39:69:3 emsali); isim değil
'61:8:8': 'degil',   # 'mutimmu nûrihî' — aynı nur, zamirle izâfet
'61:13:7': 'degil',  # 'fethun qarîb' — fethin sıfatı (48:18:19 emsali)
'61:13:9': 'degil',  # 'beşşiri'l-mu'minîn' — inananlar, çoğul
'61:14:5': 'degil',  # 'kûnû ensâra'llâh' — yardımcılar, inananlar (çoğul)
'61:14:14': 'degil', # 'men ensârî' — Îsâ'nın yardımcıları, çoğul
'61:14:20': 'degil', # 'nahnu ensâru'llâh' — havariler, çoğul
'61:14:35': 'degil', # 'fe-asbahû zâhirîn' — üstün gelenler, inananlar (40:29:5 emsali)
# sûre 62 blok 1-5
'62:1:9': 'ilahi',   # melik — li'llâhi ... el-meliki, lafzın sıfatı (ad dizisi)
'62:1:10': 'ilahi',  # quddûs — aynı dizi (ölçüm satırında görünmüyor, esma_kayit konumu)
'62:1:11': 'ilahi',  # azîz — aynı dizi
'62:1:12': 'ilahi',  # hakîm — aynı dizi, son kelime
'62:2:21': 'degil',  # mubîn — 'dalâlin mubîn', sapkınlığın sıfatı
'62:3:7': 'ilahi',   # azîz — 've huve'l-azîzu'l-hakîm', zamir 62:2 'huve'llezî ba'ase' (Allah)
'62:3:8': 'ilahi',   # hakîm — aynı haber, çift
# sûre 62 blok 6-11
'62:6:8': 'degil',   # evliyâ' — 'ennekum evliyâ'u li'llâh', iddia edenler, çoğul
'62:7:8': 'ilahi',   # alîm — 've'llâhu alîmun bi'z-zâlimîn', lafzın haberi
'62:8:12': 'ilahi',  # âlim — 'ilâ âlimi'l-ğaybi ve'ş-şehâdeh', dönüş yeri Allah (lafız yok)
# sûre 63 blok 6-11
'63:8:13': 'degil',  # mu'minîn — 've li'l-mu'minîn', inananlar (çoğul)
'63:10:9': 'degil',  # ehad — 'ehadekumu'l-mevt', biriniz (zamirli), sayı / kimse
'63:10:17': 'degil', # qarîb — 'ecelin qarîb', ecelin sıfatı (fethun qarîb emsali)
'63:11:9': 'ilahi',  # habîr — 've'llâhu habîrun bimâ ta'melûn', lafzın haberi
# sûre 64 blok 1-6
'64:1:17': 'ilahi',  # qadîr — 've huve alâ kulli şey'in qadîr', zamir 'lehu' lafız (64:1)
'64:2:7': 'degil',   # mu'min — 've minkum mu'min', sizden inanan (insan, tekil sınıf)
'64:2:11': 'ilahi',  # basîr — 've'llâhu bimâ ta'melûne basîr', lafzın haberi
'64:4:12': 'ilahi',  # alîm — 've'llâhu alîmun bi-zâti's-sudûr', lafzın haberi
'64:6:15': 'ilahi',  # ğaniyy — 've'llâhu ğaniyyun hamîd', lafzın haberi
'64:6:16': 'ilahi',  # hamîd — aynı haber, çift
# sûre 64 blok 7-12
'64:8:4': 'degil',    # nûr — 've'n-nûri'llezî enzelnâ', indirilen nur (izâfetsiz ama mevsûlle nitelenen indirilen şey)
'64:8:10': 'ilahi',  # habîr — 've'llâhu bimâ ta'melûne habîr', lafzın haberi
'64:11:16': 'ilahi', # alîm — 've'llâhu bi-kulli şey'in alîm', lafzın haberi
'64:12:11': 'degil', # mubîn — 'el-belâğu'l-mubîn', tebliğin sıfatı
# sûre 64 blok 13-18
'64:13:9': 'degil',  # mu'minûn — 've ale'llâhi fe'l-yetevekkeli'l-mu'minûn', inananlar (çoğul)
'64:14:17': 'ilahi', # ğafûr — 'fe-inna'llâhe ğafûrun rahîm', lafzın haberi
'64:14:18': 'ilahi', # rahîm — aynı haber, çift
'64:17:11': 'ilahi', # şekûr — 've'llâhu şekûrun halîm', lafzın haberi
'64:17:12': 'ilahi', # halîm — aynı haber, çift
'64:18:1': 'ilahi',  # âlim — 'âlimu'l-ğaybi ve'ş-şehâdeh', 64:17 lafzının devamı (lafız yok; 62:8:12 emsali)
'64:18:4': 'ilahi',  # azîz — 'el-azîzu'l-hakîm', aynı ad dizisi
'64:18:5': 'ilahi',  # hakîm — aynı dizi, son kelime
# sûre 65 blok 1-3
'65:2:24': 'degil',  # âhir — 've'l-yevmi'l-âhir', günün sıfatı
# sûre 65 blok 8-12
'65:11:15': 'degil', # nûr — 'mine'z-zulumâti ile'n-nûr', karanlıklardan aydınlığa (mecaz, gidilen yer)
'65:12:18': 'ilahi', # qadîr — 'enna'llâhe alâ kulli şey'in qadîr', lafzın haberi
# sûre 66 blok 1-4
'66:1:13': 'ilahi', # ğafûr — 've'llâhu ğafûrun rahîm', lafzın haberi
'66:1:14': 'ilahi', # rahîm — aynı haber, çift
'66:2:8': 'ilahi',  # mevlâ — 've'llâhu mevlâkum', lafzın haberi
'66:2:10': 'ilahi', # alîm — 've huve'l-alîmu'l-hakîm', zamir lafız
'66:2:11': 'ilahi', # hakîm — aynı haber, çift
'66:3:28': 'ilahi', # alîm — 'nebbe'eniye'l-alîmu'l-habîr', Peygamberin sözünde haber veren (Allah)
'66:3:29': 'ilahi', # habîr — aynı fail, çift
'66:4:14': 'ilahi', # mevlâ — 'fe-inna'llâhe huve mevlâhu', lafzın haberi (Cibrîl ve sâlih mü'minler atıfla)
'66:4:17': 'degil', # mu'minîn — 've sâlihu'l-mu'minîn', inananlar (çoğul)
# sûre 66 blok 5-8
'66:8:29': 'degil', # nûr — 'nûruhum yes'â beyne eydîhim', inananların nuru (âhiret sahnesi)
'66:8:38': 'degil', # nûr — 'etmim lenâ nûranâ', inananların duasında kendi nurları
'66:8:45': 'ilahi', # qadîr — 'inneke alâ kulli şey'in qadîr', 'rabbenâ' hitabının haberi
# sûre 67 blok 1-10
'67:1:9': 'ilahi',  # qadîr — 've huve alâ kulli şey'in qadîr', 'ellezî biyedihi'l-mulk' mevsûlünün zamiri
'67:2:10': 'ilahi', # azîz — 've huve'l-azîzu'l-ğafûr', zamir ölümü ve hayatı yaratan
'67:2:11': 'ilahi', # ğafûr — aynı haber, çift
'67:3:10': 'ilahi', # rahmân — 'fî halqi'r-rahmân', yaratanın adı (izâfet)
'67:9:18': 'degil', # kebîr — 'in entum illâ fî dalâlin kebîr', sapıklığın sıfatı (cehennemliklerin sözü içinde)
# sûre 67 blok 11-20
'67:12:9': 'degil',  # kebîr — 'lehum mağfiretun ve ecrun kebîr', ecrin sıfatı
'67:13:7': 'ilahi',  # alîm — 'innehû alîmun bi-zâti's-sudûr', zamir (söz gizlenen / açıklanan)
'67:14:6': 'ilahi',  # latîf — 've huve'l-latîfu'l-habîr', zamir
'67:14:7': 'ilahi',  # habîr — aynı haber, çift
'67:19:11': 'ilahi', # rahmân — 'mâ yumsikuhunne ille'r-rahmân', hasr içinde fail
'67:19:15': 'ilahi', # basîr — 'innehû bi-kulli şey'in basîr', zamir rahmân
'67:20:10': 'ilahi', # rahmân — 'min dûni'r-rahmân'
# sûre 67 blok 21-30
'67:26:9': 'degil',  # mubîn — 'innemâ ene nezîrun mubîn', 1S konuşan uyarıcının sıfatı
'67:29:3': 'ilahi',  # rahmân — 'qul huve'r-rahmân', zamirin haberi
'67:29:13': 'degil', # mubîn — 'men huve fî dalâlin mubîn', sapıklığın sıfatı
# sûre 68 blok 11-20
'68:15:7': 'degil',  # evvel — 'esâtîru'l-evvelîn', öncekiler (insanlar), inkârcının sözü içinde
# sûre 68 blok 31-41
'68:33:4': 'degil',  # el-âhira — 've le-azâbu'l-âhira', âhiret (son yurt), esmâ 'el-âhir' değil
# sûre 68 blok 42-52
'68:45:5': 'degil',  # metîn — 'inne keydî metîn', 1S konuşanın 'keyd'inin sıfatı, isim değil
# sûre 69 blok 31-41
'69:40:4': 'degil',  # kerîm — 'innehû le-qavlu rasûlin kerîm', elçinin sıfatı
# sûre 69 blok 42-52
'69:47:4': 'degil',  # ehad — 'fe-mâ minkum min ehadin anhu hâcizîn', hiç kimse (nefy)
# sûre 70 blok 1-10
'70:7:2': 'degil',  # qarîb — 've nerâhu qarîbâ', 70:6 'yeravnehû ba'îdâ' karşıtı; göndergesi 70:1 azap / 70:4 gün, ilâhî sıfat değil
# sûre 71 blok 1-10
'71:2:6': 'degil',  # mubîn — 'innî lekum nezîrun mubîn', Nûh'un kendini nitelemesi (insan)
'71:10:6': 'ilahi',  # ğaffâr — 'istağfirû rabbekum innehû kâne ğaffârâ', göndergesi Rab
# sûre 71 blok 11-20
'71:16:4': 'degil',  # nûr — 've ce'ale'l-qamera fîhinne nûran', ayın nitelemesi (ışık), ilâhî ad değil
# sûre 71 blok 21-28
'71:25:12': 'degil',  # nasîr — 'fe-lem yecidû lehum min dûni'llâhi ensârâ', 'ensâr' insan / yardımcı çoğulu, ilâhî ad değil
'71:28:8': 'degil',  # mu'min — 'li-men dehale beytiye mu'minen', eve giren insanın hâli
'71:28:9': 'degil',  # mu'min — 've li'l-mu'minîne', inananlar (insan çoğulu)
# sûre 72 blok 1-10
'72:2:9': 'degil',  # ehad — 've len nuşrike bi-rabbinâ ehadâ', hiç kimse (nefy; 69:47 emsali)
'72:7:9': 'degil',  # ehad — 'en len yeb'asa'llâhu ehadâ', hiç kimse (nefy)
# sûre 72 blok 11-20
'72:18:8': 'degil',  # ehad — 'fe-lâ ted'û ma'a'llâhi ehadâ', hiç kimse (nehy)
'72:20:8': 'degil',  # ehad — 've lâ uşriku bihî ehadâ', hiç kimse (nefy)
# sûre 72 blok 21-28
'72:22:7': 'degil',  # ehad — 'len yucîranî mine'llâhi ehad', hiç kimse (nefy)
'72:25:4': 'degil',  # qarîb — 'e-qarîbun mâ tû'adûn', vaat edilenin yakınlığı (70:7 'qarîb' kuralı), ilâhî sıfat değil
'72:26:1': 'ilahi',  # âlim — 'âlimu'l-ğaybi', göndergesi 72:25 'rabbî' (lafızsız 'âlim' İLÂHÎ, sınıf E kuralı)
'72:26:7': 'degil',  # ehad — 'fe-lâ yuzhiru alâ ğaybihî ehadâ', hiç kimse (nefy)
# sûre 73 blok 1-10
'73:9:9': 'ilahi',  # vekîl — 'fe'ttehizhu vekîlâ', zamir 73:8-9 Rab'a döner (39:62 kuralı)
# sûre 73 blok 20-20
'73:20:77': 'ilahi', '73:20:78': 'ilahi',  # inna'llâha ğafûrun rahîm — inne'nin haberi, göndergesi lafız
# sûre 74 blok 31-31
'74:31:27': 'degil',  # mu'minûn — 've'l-mu'minûn', insan çoğulu (mü'minler kuralı), ilâhî ad değil
# sûre 74 blok 49-56
'74:53:5': 'degil',  # âhira — 'lâ yehâfûne'l-âhira', âhiret (ad), ilâhî ad değil
# sûre 75 blok 21-30
'75:21:2': 'degil',  # 'el-âxira' — âhiret, ilâhî ad değil (74:53 kararı ile aynı)
# sûre 76 blok 1-10
'76:2:9': 'degil',  # semî' — 'fe-ce'alnâhu semî'an basîrâ', insan için hâl / ikinci meful, ilâhî ad değil
'76:2:10': 'degil',  # basîr — aynı terkip, insan için
'76:3:5': 'degil',  # şâkir — 'immâ şâkiran ve immâ kefûrâ', insanın iki hâli, ilâhî ad değil
'76:5:2': 'degil',  # berr — 'inne'l-ebrâr', insan çoğulu, ilâhî ad değil
# sûre 76 blok 11-20
'76:20:7': 'degil',  # kebîr — 'mulken kebîrâ', mülkün sıfatı, ilâhî ad değil
# sûre 76 blok 21-31
'76:30:10': 'ilahi',  # 'alîm — 'innallâhe kâne 'alîmen hakîmâ', lafzın haberi
'76:30:11': 'ilahi',  # hakîm — aynı terkip, lafzın haberi
# sûre 77 blok 11-20
'77:16:3': 'degil',  # evvel — 'el-evvelîn', önceki topluluklar, ilâhî ad değil
'77:17:3': 'degil',  # âxir — 'el-âxirîn', sonraki topluluklar, ilâhî ad değil
# sûre 77 blok 21-30
'77:26:1': 'degil',  # hayy — 'ahyâ'en ve emvâtâ', diriler (çoğul), ilâhî ad değil
# sûre 77 blok 31-40
'77:38:5': 'degil',  # evvel — 've'l-evvelîn', önceki topluluklar, ilâhî ad değil
# sûre 78 blok 31-40
'78:37:6': 'ilahi',  # rahmân — 'rabbi's-semâvâti … er-rahmân', Rabbin bedeli / sıfatı
'78:38:12': 'ilahi',  # rahmân — 'illâ men ezine lehu'r-rahmân', izin veren, fail
'78:40:4': 'degil',  # qarîb — ''azâben qarîbâ', azabın sıfatı, ilâhî ad değil
# sûre 79 blok 21-30
'79:25:4': 'degil',  # âxir — 'nekâle'l-âxirati', âhiret (dünya / âhiret çifti), ilâhî ad değil
'79:25:5': 'degil',  # evvel — 've'l-ûlâ', dünya, ilâhî ad değil
# sûre 80 blok 11-20
'80:16:1': 'degil',  # kirâm — 'sefera'nın sıfatı (yazıcılar, 80:15), ilâhî ad değil
'80:16:2': 'degil',  # berara — 'sefera'nın sıfatı ('berr' çoğulu), ilâhî ad değil
# sûre 81 blok 11-20
'81:19:4': 'degil',  # 'rasûlin kerîm' — elçinin sıfatı, ilâhî ad değil
# sûre 81 blok 21-29
'81:23:4': 'degil',  # mubîn — 'el-ufuq'un sıfatı, ilâhî ad değil
# sûre 82 blok 1-10
'82:6:6': 'ilahi',  # kerîm — 'bi-rabbike'l-kerîm', Rab'ın sıfatı
# sûre 82 blok 11-19
'82:11:1': 'degil',  # kirâm — 'kâtibîn'in sıfatı, ilâhî ad değil
'82:13:2': 'degil',  # ebrâr — insan çoğulu ('el-ebrâr'), ilâhî ad değil
# sûre 83 blok 11-20
'83:13:7': 'degil',  # evvel — 'esâtîru'l-evvelîn' (öncekiler), ilâhî ad değil
'83:18:4': 'degil',  # ebrâr — insan çoğulu ('kitâbe'l-ebrâr'), ilâhî ad değil
# sûre 83 blok 21-28
'83:22:2': 'degil',  # ebrâr — insan çoğulu ('inne'l-ebrâr'), ilâhî ad değil
# sûre 84 blok 10-15
'84:15:6': 'ilahi',  # basîr — 'inne rabbehû kâne bihî basîrâ', Rab'ın sıfatı
# sûre 85 blok 1-9
'85:7:5': 'degil',  # mu'min — 'bi'l-mu'minîn', insan çoğulu
'85:8:8': 'ilahi',  # 'azîz — 'bi'llâhi'l-'azîzi'l-hamîd', lafzın sıfatı
'85:8:9': 'ilahi',  # hamîd — 'bi'llâhi'l-'azîzi'l-hamîd', lafzın sıfatı
'85:9:10': 'ilahi',  # şehîd — 've'llâhu 'alâ kulli şey'in şehîd', lafzın haberi
# sûre 85 blok 10-16
'85:10:4': 'degil',  # mu'min — 'fetenu'l-mu'minîn', insan çoğulu
'85:11:14': 'degil',  # kebîr — 'zâlike'l-fevzu'l-kebîr', kurtuluşun sıfatı
'85:14:2': 'ilahi',  # ğafûr — 've huve'l-ğafûru'l-vedûd', zamir Rab'a (85:12-13)
'85:14:3': 'ilahi',  # vedûd — 've huve'l-ğafûru'l-vedûd', zamir Rab'a (85:12-13)
'85:15:3': 'ilahi',  # mecîd — 'zu'l-'arşi'l-mecîdu', merfû; 'zû'nun sıfatı (metindeki i'râb)
# sûre 85 blok 17-22
'85:20:4': 'ilahi',  # muhît — 've'llâhu min verâ'ihim muhît', lafzın haberi
'85:21:4': 'degil',  # mecîd — 'bel huve qur'ânun mecîd', Kur'ân'ın sıfatı
# sûre 87 blok 9-19
'87:17:1': 'degil',  # 've'l-âxiratu' — âhiret (dünya hayatının karşıtı, 87:16), ilâhî ad değil
'87:18:5': 'degil',  # 'es-suhufi'l-ûlâ' — sayfaların sıfatı (GEN, çoğul ada uyum), ilâhî ad değil
# sûre 89 blok 21-30
'89:25:5': 'degil',  # 'lâ yu'azzibu 'azâbehû ehad' — olumsuz cümlede 'hiç kimse' (nekre NOM, özne), ilâhî ad değil
'89:26:4': 'degil',  # 've lâ yûthiqu vethâqahû ehad' — olumsuz cümlede 'hiç kimse' (nekre NOM, özne), ilâhî ad değil
# sûre 90 blok 1-10
'90:5:6': 'degil',  # 'e-yahsebu en len yaqdira 'aleyhi ehad' — olumsuz cümlede 'hiç kimse' (nekre NOM, özne), ilâhî ad değil
'90:7:5': 'degil',  # 'e-yahsebu en lem yerahû ehad' — olumsuz cümlede 'hiç kimse' (nekre NOM, özne), ilâhî ad değil
# sûre 92 blok 12-21
'92:13:3': 'degil',  # 'le'l-âxirate' — âhiret (dünya ile birlikte 1P'ye ait denilen), ilâhî ad değil
'92:13:4': 'degil',  # 've'l-ûlâ' — ilk (dünya), 'el-âxira'ya atıflı ad, ilâhî ad değil
'92:19:2': 'degil',  # 've mâ li-ehadin' — olumsuz cümlede 'hiç kimse' (nekre GEN), ilâhî ad değil
# sûre 93 blok 1-11
'93:4:1': 'degil',  # 've le'l-âxiratu' — âhiret ('el-ûlâ'dan hayırlı denilen), ilâhî ad değil
'93:4:5': 'degil',  # 'mine'l-ûlâ' — ilk (dünya), âhiretle karşılaştırılan, ilâhî ad değil
# sûre 97 blok 1-5
'97:5:1': 'degil',  # 'selâmun hiye' — nekre 'selâm', gecenin ('hiye') haberi; ilâhî ad değil
# sûre 100 blok 1-11
'100:7:4': 'degil',  # 've innehû 'alâ zâlike le-şehîd' — SINIR VAKASI: 'innehû' göndergesi metinde işaretsiz (insan / Rab); karar sözdizimsel paralelliğe göre — önceki ayetin öznesi 'el-insân' (Rab GEN), sonraki ayetin eş 've innehû'su insana dönüyor
'100:11:5': 'ilahi',  # 'inne rabbehum bihim yevme'izin le-xabîr' — Rabbin haberi (NOM, son token)
# sûre 110 blok 1-3
'110:3:7': 'ilahi',  # 'innehû kâne tevvâbâ' — 'hû' önceki 'istaxfirhu'nun nesnesiyle aynı 3MS; öncesindeki 3MS adlar 'hamd' ve 'rabb' (GEN), bağış dilenen Rab; son token
# sûre 112 blok 1-4
'112:1:4': 'ilahi',  # 'huve'llâhu ehad' — olumlu haber, lafzın haberi (NOM, son token)
'112:2:2': 'ilahi',  # 'allâhu's-samed' — lafzın haberi (NOM, son token)
'112:4:5': 'degil',  # 've lem yekun lehû kufuwen ehad' — olumsuz cümlede nekre 'ehad' ('hiç kimse'), 'yekun'un ismi; 'lehû' göndergesi ilâhî, 'ehad' değil (sûre 89 dersi)
# sûre 114 blok 1-6
'114:2:1': 'ilahi',  # 'meliki'n-nâs' — GEN, önceki ayetin 'rabbi'n-nâs'ı ile aynı i'râb; aynı göndergenin ikinci tamlaması (1. token, son token 'en-nâs')
# sûre 2 blok 21-25
'2:23:14': 'degil',  # 've'd'û şuhedâ'akum min dûni'llâh' — 2MP'ye iyelikle bağlı tanıklar (ACC, çoğul), 'min dûni'llâh' ile Allah'tan ayrılıyor; ilâhî gönderge değil
# sûre 2 blok 26-29
'2:29:19': 'ilahi',  # 've huve bi-kulli şey'in 'alîm' — 'huve' ayetin başındaki 'huve'llezî xalaqa' göndergesi (yaratan, 3MS); 'alîm' haber (NOM), son token
# sûre 2 blok 30-33
'2:32:11': 'ilahi',  # 'inneke ente'l-'alîmu'l-hakîm' — meleklerin 2MS hitabı ('subhâneke', ''allemtenâ'), göndergesi öğreten Rab; 'el-'alîm' haber (NOM)
'2:32:12': 'ilahi',  # aynı haberin ikinci sıfatı 'el-hakîm' (NOM), son token
# sûre 2 blok 34-39
'2:37:10': 'ilahi',  # 'innehû huve't-tevvâbu'r-rahîm' — 'hû' göndergesi 'fe-tâbe 'aleyh'in öznesi, Âdem'in 'min rabbihî' dediği Rab; 'et-tevvâb' haber (NOM)
'2:37:11': 'ilahi',  # aynı haberin ikinci sıfatı 'er-rahîm' (NOM), son token
# sûre 2 blok 40-46
'2:41:9': 'degil',  # 'evvele kâfirin bihî' — 'ilk inkâr eden' insanlara hitap (NEHY 'lâ tekûnû'), ilahi isim değil
# sûre 2 blok 54-59
'2:54:13': 'ilahi',  # 'fe-tûbû ilâ bâri'ikum' — Mûsâ'nın sözünde tevbe edilen 'bâri'', 2MP iyelikle; ilahi isim
'2:54:20': 'ilahi',  # 'zâlikum xayrun lekum 'inde bâri'ikum' — aynı göndergeyle ikinci geçiş
'2:54:25': 'ilahi',  # 'innehû huve't-tevvâb' — 'hû' göndergesi 'fe-tâbe 'aleykum'un öznesi; haber (NOM)
'2:54:26': 'ilahi',  # aynı haberin ikinci sıfatı 'er-rahîm', son token
# sûre 2 blok 62-66
'2:62:12': 'degil',  # 've'l-yevmi'l-âxir' — 'yevm'in sıfatı (son gün), ilahi isim değil
    # sure 2 blok 84-86
    '2:86:6': 'degil',  # bi'l-âhira — âhiret sıfatı ('el-hayâte'd-dunyâ bi'l-âhira')
    # sure 2 blok 91-95
    '2:91:30': 'degil',  # in kuntum mu'minîn — mü'minler (insan, 2MP şart)
    '2:93:27': 'degil',  # in kuntum mu'minîn — mü'minler (insan, 2MP şart)
    '2:94:6':  'degil',  # ed-dâru'l-âxira — âhiret sıfatı
    '2:95:8':  'ilahi',  # va'llâhu 'alîmun bi'z-zâlimîn — lafzın haberi
    # sure 2 blok 96-101
    '2:96:10': 'degil',  # yeveddu ehaduhum — 'onlardan biri' (zamirli), Allah adı değil
    '2:96:23': 'ilahi',  # va'llâhu basîrun bimâ ya'melûn — lafzın haberi
    '2:97:18': 'degil',  # hudan ve buşrâ li'l-mu'minîn — mü'minler (insan)
    # sure 2 blok 102-103
    '2:102:27': 'degil',  # ve mâ yu'allimâni min ehadin — olumsuz cümlede nekre 'ehad' = hiç kimse
    '2:102:48': 'degil',  # ve mâ hum bi-dârrîne bihî min ehadin — olumsuz cümlede nekre 'ehad' = hiç kimse
    '2:102:64': 'degil',  # fi'l-âxira — âhiret sıfatı
    # sure 2 blok 104-108
    '2:106:19': 'ilahi',  # enne'llâhe 'alâ kulli şey'in qadîr — enne'nin haberi
    '2:107:15': 'degil',  # min dûni'llâhi min veliyyin — olumsuzlanan başkası (42:31 emsali)
    '2:107:17': 'degil',  # ve lâ nasîr — olumsuzlanan yardımcı (42:31 emsali)
    # sure 2 blok 109-112
    '2:109:33': 'ilahi',  # inne'llâhe 'alâ kulli şey'in qadîr — inne'nin haberi
    '2:110:17': 'ilahi',  # inne'llâhe bimâ ta'melûne basîr — inne'nin haberi
    # sure 2 blok 113-116
    '2:114:28': 'degil',  # fi'l-âxira — âhiret sıfatı
    '2:115:11': 'ilahi',  # inne'llâhe vâsi'un 'alîm — inne'nin haberi
    '2:115:12': 'ilahi',  # aynı
    # sure 2 blok 117-121
    '2:117:1': 'ilahi',  # bedî'u's-semâvâti ve'l-ard — önceki ayetteki zamirin haberi (Allah)
    '2:120:29': 'degil',  # mâ leke mina'llâhi min veliyyin — olumsuzlanan başkası
    '2:120:31': 'degil',  # ve lâ nasîr — aynı
    # sure 2 blok 122-126
    '2:126:18': 'degil',  # el-yevmi'l-âxir — gün sıfatı (fi'l-âxira emsali)
    # sure 2 blok 127-132
    '2:127:13': 'ilahi', '2:127:14': 'ilahi',  # inneke ente's-semî'u'l-'alîm — inne'nin haberi
    '2:128:16': 'ilahi', '2:128:17': 'ilahi',  # inneke ente't-tevvâbu'r-rahîm — inne'nin haberi
    '2:129:15': 'ilahi', '2:129:16': 'ilahi',  # inneke ente'l-'azîzu'l-hakîm — inne'nin haberi
    '2:130:16': 'degil',  # fi'l-âxira — âhiret sıfatı
    # sure 2 blok 133-136
    '2:133:3': 'degil',  # em kuntum şuhedâ'e — 2MP muhatabın haberi
    '2:136:27': 'degil',  # lâ nuferriqu beyne ehadin minhum — olumsuz cümlede nekre
    # sure 2 blok 137-141
    '2:137:18': 'ilahi', '2:137:19': 'ilahi',  # ve huve's-semî'u'l-'alîm — lafza dönen zamirin haberi
    # sure 2 blok 142-143
    '2:143:6': 'degil',  # li-tekûnû şuhedâ'e 'ale'n-nâs — 2MP muhatabın haberi
    '2:143:12': 'degil',  # ve yekûne'r-rasûlu 'aleykum şehîden — er-rasûl'ün haberi
    '2:143:44': 'ilahi', '2:143:45': 'ilahi',  # inne'llâhe bi'n-nâsi le-ra'ûfun rahîm — 'inne' haberi
    # sure 2 blok 148-152
    '2:148:19': 'ilahi',  # inne'llâhe 'alâ kulli şey'in qadîr — 'inne' haberi
    # sure 2 blok 153-159
    '2:154:10': 'degil',  # bel ahyâ' — yolunda öldürülenlerin haberi
    '2:158:23': 'ilahi', '2:158:24': 'ilahi',  # fe-inna'llâhe şâkirun 'alîm — 'inne' haberi
    # sure 2 blok 160-164
    '2:160:10': 'ilahi', '2:160:11': 'ilahi',  # ve ene't-tevvâbu'r-rahîm — 1S zamirin haberi
    '2:163:8': 'ilahi', '2:163:9': 'ilahi',  # lâ ilâhe illâ huve'r-rahmânu'r-rahîm — zamirin haberi
    # sure 2 blok 168-172
    '2:168:16': 'degil',  # innehu lekum 'aduvvun mubîn — 'aduvv'un sıfatı, zamir şeytâna döner (emsal 36:60:13 degil; okunmuş bir eş daha)
    # sure 2 blok 173-176
    '2:173:24': 'ilahi', '2:173:25': 'ilahi',  # inna'llâhe ğafûrun rahîm — 'inne' haberi
    # sure 2 blok 177-178
    '2:177:15': 'degil',  # 've'l-yevmi'l-âxir' — 'yevm'in sıfatı (sûre içi iki okunmuş emsal ve iki ayrı sûre emsali degil)
    # sure 2 blok 179-182
    '2:180:5': 'degil',  # ehadekum — 'biriniz' (zamirli, insan öznesi); emsal ehaduhum degil
    '2:181:12': 'ilahi', '2:181:13': 'ilahi',  # inna'llâhe semî'un 'alîm — 'inne' haberi
    '2:182:15': 'ilahi', '2:182:16': 'ilahi',  # inna'llâhe ğafûrun rahîm — 'inne' haberi
    # sure 2 blok 183-185 — esmâ tokeni yok, karar yok
    # sure 2 blok 186-188
    '2:186:6': 'ilahi',  # fe-innî qarîb — 1S zamirin haberi ('inne' + zamir)
    # sure 2 blok 189-194
    '2:192:5': 'ilahi', '2:192:6': 'ilahi',  # fe-inna'llâhe ğafûrun rahîm — 'inne' haberi
    # sure 2 blok 195-196 — esmâ tokeni yok, karar yok
    # sure 2 blok 197-199
    '2:199:11': 'ilahi', '2:199:12': 'ilahi',  # inna'llâhe ğafûrun rahîm — 'inne' haberi
    # sure 2 blok 200-203
    '2:200:22': 'degil',  # fi'l-âxira — âhiret, ilahi isim değil (emsal 'el-âxira' degil)
    '2:201:10': 'degil',  # fi'l-âxira — âhiret, ilahi isim değil
    # sure 2 blok 204-208
    '2:207:10': 'ilahi',  # va'llâhu ra'ûfun bi'l-'ibâd — 'va'llâhu X' haberi
    '2:208:15': 'degil',  # innehu lekum 'aduvvun mubîn — 'aduvv'un sıfatı, zamir şeytâna döner (emsal 'aduvvun mubîn' degil; kullanıcı onayına açık)
    # sure 2 blok 209-212
    '2:209:11': 'ilahi', '2:209:12': 'ilahi',  # fa'lemû enna'llâhe 'azîzun hakîm — 'enne' haberi
    # sure 2 blok 213-214
    '2:214:30': 'degil',  # elâ inne nasra'llâhi qarîb — 'nasr'ın sıfatı, 'inne'nin ismi Allah değil (emsal 'aduvvun mubîn' mantığı; kullanıcı tercih belirtmedi, onaya açık)
    # sure 2 blok 215-216
    '2:215:22': 'ilahi',  # fe-inna'llâhe bihî 'alîm — 'inne' haberi
    # sure 2 blok 217-218
    '2:217:10': 'degil',  # qitâlun fîhi kebîr — savaşın sıfatı (emsal: bir şeyin sıfatı olan nekre degil)
    '2:217:51': 'degil',  # fi'd-dunyâ ve'l-âxira — âhiret, ilahi isim değil (emsal 'el-âxira' degil)
    '2:218:15': 'ilahi', '2:218:16': 'ilahi',  # va'llâhu ğafûrun rahîm — 'va'llâhu X' haberi
    # sure 2 blok 219-221
    '2:219:8': 'degil',  # ismun kebîr — günahın sıfatı (emsal: bir şeyin sıfatı olan nekre degil)
    '2:220:3': 'degil',  # fi'd-dunyâ ve'l-âxira — âhiret (emsal 'el-âxira' degil)
    '2:220:25': 'ilahi', '2:220:26': 'ilahi',  # inna'llâhe 'azîzun hakîm — 'inne' haberi
    '2:221:19': 'degil',  # 'abdun mu'min — kölenin sıfatı (emsal: bir şeyin sıfatı olan nekre degil)
    # sure 2 blok 222-226
    '2:222:25': 'degil',  # yuhibbu't-tevvâbîn — sevilen insan çoğulu (emsal: 'el-mu'minîn' insan çoğulu degil)
    '2:223:16': 'degil',  # ve beşşiri'l-mu'minîn — insan çoğulu (emsal 'beşşiri'l-mu'minîn' degil)
    '2:224:13': 'ilahi', '2:224:14': 'ilahi',  # va'llâhu semî'un 'alîm — 'va'llâhu X'
    '2:225:13': 'ilahi', '2:225:14': 'ilahi',  # va'llâhu ğafûrun halîm — 'va'llâhu X'
    '2:226:12': 'ilahi', '2:226:13': 'ilahi',  # fe-inna'llâhe ğafûrun rahîm — 'inne' haberi
    # sure 2 blok 227-229
    '2:227:6': 'ilahi', '2:227:7': 'ilahi',  # fe-inna'llâhe semî'un 'alîm — 'inne' haberi
    '2:228:21': 'degil',  # ve'l-yevmi'l-âxir — günün sıfatı (emsal 've'l-yevmi'l-âxir' degil)
    '2:228:39': 'ilahi', '2:228:40': 'ilahi',  # va'llâhu 'azîzun hakîm — 'va'llâhu X'
    # sure 2 blok 230-231
    '2:231:45': 'ilahi',  # va'lemû enna'llâhe bi-kulli şey'in 'alîm — 'enne' haberi
    # sure 2 blok 232-233
    '2:232:24': 'degil',  # ve'l-yevmi'l-âxir — günün sıfatı (emsal 've'l-yevmi'l-âxir' degil)
    '2:233:31': 'degil',  # ve 'ale'l-vârisi mislu zâlik — mirasçı insan (emsal: insanın sıfatı / insan degil)
    '2:233:64': 'ilahi',  # enna'llâhe bimâ ta'melûne basîr — 'enne' haberi
    # sure 2 blok 234-236
    '2:234:25': 'ilahi',  # va'llâhu bimâ ta'melûne xabîr — 'va'llâhu X'
    '2:235:46': 'ilahi', '2:235:47': 'ilahi',  # va'lemû enna'llâhe ğafûrun halîm — 'enne' haberi
    # sure 2 blok 237-242
    '2:237:35': 'ilahi',  # inna'llâhe bimâ ta'melûne basîr — 'inne' haberi
    '2:240:26': 'ilahi', '2:240:27': 'ilahi',  # va'llâhu 'azîzun hakîm — 'va'llâhu X'
    # sure 2 blok 243-246
    '2:244:8': 'ilahi', '2:244:9': 'ilahi',  # enna'llâhe semî'un 'alîm — 'enne' haberi
    '2:246:17': 'degil',  # 'melikan' — insan hükümdar, nekre nesne ('ib'as lenâ melikâ'); yeni emsal (kullanıcı kararı): 'melik' insan göndergeli → degil
    '2:246:53': 'ilahi',  # va'llâhu 'alîmun bi'z-zâlimîn — 'va'llâhu X'
    # sure 2 blok 247-248
    '2:247:10': 'degil',  # 'melikâ' — insan hükümdar ('ba'asa lekum tâlûte melikâ'); emsal: 'melik' insan göndergeli → degil
    '2:247:42': 'ilahi', '2:247:43': 'ilahi',  # va'llâhu vâsi'un 'alîm — 'va'llâhu X'
    '2:248:30': 'degil',  # in kuntum mu'minîn — 2MP haberi
    # sure 2 blok 255-257
    '2:255:6': 'ilahi', '2:255:7': 'ilahi',  # allâhu lâ ilâhe illâ huve'l-hayyu'l-qayyûm — zamirin haberi / sıfatı
    '2:255:49': 'ilahi',  # ve huve'l-'aliyyu'l-'azîm — zamirin haberi
    '2:256:23': 'ilahi', '2:256:24': 'ilahi',  # va'llâhu semî'un 'alîm — 'va'llâhu X'
    '2:257:2': 'ilahi',  # allâhu veliyyu'llezîne âmenû — lafzın haberi ('va'llâhu X' emsali)
    '2:257:9': 'degil', '2:257:16': 'degil',  # 'mine'z-zulumâti ile'n-nûr' / 'mine'n-nûri ile'z-zulumât' — ışık, karanlıkların karşıtı; isim değil (nûr emsali)
    '2:257:12': 'degil',  # evliyâ'uhumu't-tâğût — edinilen dostlar (çoğul), tâğût
    # sure 2 blok 259-260
    '2:259:67': 'ilahi',  # a'lemu enna'llâhe 'alâ kulli şey'in qadîr — 'enne' haberi
    '2:260:38': 'ilahi', '2:260:39': 'ilahi',  # va'lem enna'llâhe 'azîzun hakîm — 'enne' haberi
    # sure 2 blok 261-264
    '2:261:23': 'ilahi', '2:261:24': 'ilahi',  # va'llâhu vâsi'un 'alîm — 'va'llâhu X'
    '2:263:10': 'ilahi', '2:263:11': 'ilahi',  # va'llâhu ğaniyyun halîm — 'va'llâhu X'
    '2:264:18': 'degil',  # ve'l-yevmi'l-âxir — emsal
    # sure 2 blok 265-267
    '2:265:27': 'ilahi',  # va'llâhu bi-mâ ta'melûne basîr — 'va'llâhu X'
    '2:266:2': 'degil',  # ehadukum — zamirli 'ehadukum' emsali
    '2:267:28': 'ilahi', '2:267:29': 'ilahi',  # enne'llâhe ğaniyyun hamîd — 'inne / enne' haberi
    # sure 2 blok 268-271
    '2:268:12': 'ilahi', '2:268:13': 'ilahi',  # va'llâhu vâsi'un 'alîm — 'va'llâhu X'
    '2:270:15': 'degil',  # ve mâ li'z-zâlimîne min ensâr — olumsuzlanan yardımcı, 'ensâr' çoğul (sûre içi 've lâ nasîr' kaydı emsali)
    '2:271:20': 'ilahi',  # va'llâhu bi-mâ ta'melûne xabîr — 'va'llâhu X'
    # sure 2 blok 272-274
    '2:273:14': 'degil',  # yahsebuhumu'l-câhilu ağniyâ'e — çoğul 'ağniyâ'', insan göndergeli (çoğul zenginler kaydı emsali)
    '2:273:30': 'ilahi',  # fe-inna'llâhe bihî 'alîm — 'inne / enne' haberi
    # sure 2 blok 278-281
    '2:278:13': 'degil',  # in kuntum mu'minîn — 'kâne' haberi 2MP (2MP haberi kuralı)
    # sure 2 blok 282-282
    '2:282:50': 'degil',  # fe'l-yumlil veliyyuhû — zamirli 'veliyy', insan göndergeli (zamirli 'ehadukum' emsali)
    '2:282:53': 'degil',  # şehîdeyni min ricâlikum — ikil, insan tanıklar (çoğul şuhedâ kaydı emsali)
    '2:282:65': 'degil', '2:282:74': 'degil',  # mine'ş-şuhedâ' / eş-şuhedâ' — çoğul insan tanıklar (çoğul şuhedâ kaydı emsali)
    '2:282:84': 'degil',  # sağîran ev kebîran — borcun sıfatı, nekre (sağîr ve kebîr kaydı emsali)
    '2:282:115': 'degil',  # ve lâ şehîd — olumsuzlanan nekre insan tanık (olumsuz nekre kuralı)
    '2:282:128': 'ilahi',  # va'llâhu bi-kulli şey'in 'alîm — 'va'llâhu X'
    # sure 2 blok 283-284
    '2:283:32': 'ilahi',  # va'llâhu bi-mâ ta'melûne 'alîm — 'va'llâhu X'
    '2:284:28': 'ilahi',  # va'llâhu 'alâ kulli şey'in qadîr — 'va'llâhu X'
    # sure 2 blok 285-286
    '2:285:8': 'degil',  # ve'l-mu'minûn — çoğul insan (çoğul kaydı emsali)
    '2:285:18': 'degil',  # lâ nuferriqu beyne ehadin min rusulih — olumsuz bağlamda nekre 'ehad' (olumsuz nekre ehad kuralı)
    '2:286:45': 'ilahi',  # ente mevlânâ — zamirin haberi, gönderge hitap edilen Rab ('rabbenâ') (zamirin haberi kuralı; lafız haberi 'mevlâ' kaydı emsali)
 # sûre 2, eski kayıt (kapanış: esmâ tamamlama, kullanıcı kararı 2026-11-08)
 '2:4:10':  'degil',                          # bi'l-âxira (son yurt)
 '2:8:8':   'degil',                          # bi'l-yevmi'l-âxir (gün)
 '2:8:11':  'degil',                          # bi-mu'minîn — zamirin haberi, insan göndergeli çoğul (gönderge kontrolü)
 '2:17:12': 'degil',                          # bi-nûrihim (ışık, zamirli)
 '2:19:18': 'ilahi',                          # va'llâhu muhîtun
 '2:20:25': 'ilahi',                          # inne haberi
    # sure 3 blok 1-6
    '3:2:6': 'ilahi',  # huwa'l-hayy — zamirin haberi (zamirin haberi kuralı)
    '3:2:7': 'ilahi',  # huwa'l-qayyûm — zamirin haberi (zamirin haberi kuralı)
    '3:4:16': 'ilahi',  # ve'llâhu 'azîzun — lafzın haberi ('va'llâhu X' kuralı)
    '3:6:12': 'ilahi',  # huwa'l-'azîz — zamirin haberi (zamirin haberi kuralı)
    '3:6:13': 'ilahi',  # huwa'l-hakîm — zamirin haberi (zamirin haberi kuralı)
    # sure 3 blok 7-9
    '3:8:15': 'ilahi',  # inneke ente'l-vehhâb — zamirin haberi (zamirin haberi kuralı)
    # sure 3 blok 15-20
    '3:15:23': 'ilahi',  # ve'llâhu basîrun — lafzın haberi ('va'llâhu X' kuralı)
    '3:18:17': 'ilahi',  # huwa'l-'azîz — zamirin haberi (zamirin haberi kuralı)
    '3:18:18': 'ilahi',  # huwa'l-hakîm — zamirin haberi (zamirin haberi kuralı)
    '3:20:25': 'ilahi',  # ve'llâhu basîrun — lafzın haberi ('va'llâhu X' kuralı)
    # sure 3 blok 21-25
    '3:22:7': 'degil',  # fi'd-dunyâ ve'l-âxira — son yurt ('fi'l-âxira' emsali)
    # sure 3 blok 26-28
    '3:26:25': 'ilahi',  # inneke 'alâ kulli şey'in qadîr — 'inne' haberi ('inne / enne haberi' kuralı)
    '3:27:10': 'degil',  # el-hayy — 'el-meyyit'in karşıtı, canlı; gönderge kontrolü (onaya açık)
    '3:27:16': 'degil',  # el-hayy — 'el-meyyit'in karşıtı, canlı; gönderge kontrolü (onaya açık)
    '3:28:3': 'degil',  # el-mu'minûn — çoğul insan göndergeli
    '3:28:5': 'degil',  # evliyâ' — edinilen dostlar (çoğul)
    '3:28:8': 'degil',  # el-mu'minîn — çoğul insan göndergeli
    # sure 3 blok 29-32
    '3:29:22': 'ilahi',  # ve'llâhu 'alâ kulli şey'in qadîr — lafzın haberi ('va'llâhu X' kuralı)
    '3:30:25': 'ilahi',  # ve'llâhu ra'ûfun — lafzın haberi ('va'llâhu X' kuralı)
    '3:31:13': 'ilahi',  # ve'llâhu ğafûrun — lafzın haberi ('va'llâhu X' kuralı)
    '3:31:14': 'ilahi',  # ve'llâhu … rahîm — lafzın haberi ('va'llâhu X' kuralı)
    # sure 3 blok 33-37
    '3:34:6': 'ilahi',  # ve'llâhu semî'un — lafzın haberi ('va'llâhu X' kuralı)
    '3:34:7': 'ilahi',  # ve'llâhu … 'alîm — lafzın haberi ('va'llâhu X' kuralı)
    '3:35:17': 'ilahi',  # inneke ente's-semî'u — zamirin haberi, hitap 'rabbi'
    '3:35:18': 'ilahi',  # inneke ente … 'l-'alîm — zamirin haberi, hitap 'rabbi'
    # sure 3 blok 38-41
    '3:38:14': 'ilahi',  # inneke semî'u'd-du'â' — 'inne'nin haberi, hitap 'rabbi'
    # sure 3 blok 42-47
    '3:45:18': 'degil',  # fi'd-dunyâ ve'l-âxira — son yurt ('fi'l-âxira' emsali)
    # sure 3 blok 48-51
    '3:49:45': 'degil',  # in kuntum mu'minîn — çoğul insan göndergeli
    # sure 3 blok 52-56
    '3:52:8': 'degil',  # men ensârî — çoğul insan göndergeli (yardımcılar)
    '3:52:14': 'degil',  # nahnu ensâru'llâh — çoğul insan göndergeli (havârîler)
    '3:56:9': 'degil',  # fi'd-dunyâ ve'l-âxira — son yurt ('fi'l-âxira' emsali)
    # sure 3 blok 57-63
    '3:58:7': 'degil',  # ez-zikri'l-hakîm — 'zikr'in sıfatı (esmâ adı esmâ dışı göndergeyle)
    '3:62:14': 'ilahi',  # inna'llâhe le-huve'l-'azîzu — 'inne'nin haberi
    '3:62:15': 'ilahi',  # inna'llâhe le-huve … 'l-hakîm — 'inne'nin haberi
    '3:63:5': 'ilahi',  # fe-inna'llâhe 'alîmun — 'inne'nin haberi
    # sure 3 blok 64-68
    '3:68:12': 'ilahi',  # ve'llâhu veliyyu — lafzın haberi ('va'llâhu X' kuralı)
    '3:68:13': 'degil',  # … 'l-mu'minîn — çoğul insan göndergeli
    # sure 3 blok 69-73
    '3:72:15': 'degil',  # ve'kfurû âxirahû — günün sonu (esmâ adı esmâ dışı göndergeyle)
    '3:73:14': 'degil',  # en yu'tâ ehadun — nekre, insan göndergeli
    '3:73:31': 'ilahi',  # ve'llâhu vâsi'un — lafzın haberi ('va'llâhu X' kuralı)
    '3:73:32': 'ilahi',  # ve'llâhu … 'alîm — lafzın haberi ('va'llâhu X' kuralı)
    # sure 3 blok 74-77
    '3:77:14': 'degil',  # fi'l-âxira — son yurt ('fi'l-âxira' emsali)
    # sure 3 blok 81-85
    '3:84:25': 'degil',  # lâ nufarriqu beyne ehadin minhum — olumsuz nekre ehad
    '3:85:11': 'degil',  # fi'l-âxira — son yurt ('fi'l-âxira' emsali)
    # sure 3 blok 86-91
    '3:89:10': 'ilahi',  # fe-inna'llâhe ğafûrun — 'inne'nin haberi
    '3:89:11': 'ilahi',  # fe-inna'llâhe … rahîm — 'inne'nin haberi
    '3:91:10': 'degil',  # min ehadihim — zamirli, insan göndergeli
    # sure 3 blok 92-96
    '3:92:15': 'ilahi',  # fe-inna'llâhe bihî 'alîm — 'inne'nin haberi
    '3:96:2': 'degil',  # evvele beytin — esmâ adı esmâ dışı göndergeyle
    # sure 3 blok 97-101
    '3:97:23': 'ilahi',  # fe-inna'llâhe ğaniyyun — 'inne'nin haberi
    '3:98:9': 'ilahi',  # ve'llâhu şehîdun — 've'llâhu X' kuralı
    '3:99:14': 'degil',  # ve entum şuhedâ' — çoğul insan göndergeli
    # sure 3 blok 107-112
    '3:110:21': 'degil',  # minhumu'l-mu'minûn — çoğul insan göndergeli → degil
    # sure 3 blok 113-117
    '3:114:4': 'degil',  # ve'l-yevmi'l-âxir — 'fi'l-âxira' emsali → degil
    '3:115:8': 'ilahi',  # ve'llâhu 'alîmun — 've'llâhu X' kuralı → ilahi
    # sure 3 blok 118-120
    '3:119:25': 'ilahi',  # inna'llâhe 'alîmun — 'inne/enne' haberi → ilahi
    '3:120:21': 'ilahi',  # inna'llâhe … muhît — 'inne/enne' haberi → ilahi
    # sure 3 blok 121-125
    '3:121:6': 'degil',  # el-mu'minîn — çoğul insan göndergeli → degil
    '3:121:10': 'ilahi',  # ve'llâhu semî'un — 've'llâhu X' kuralı → ilahi
    '3:121:11': 'ilahi',  # ve'llâhu semî'un 'alîm — 've'llâhu X' kuralı → ilahi
    '3:122:8': 'ilahi',  # ve'llâhu veliyyuhumâ — 've'llâhu X' kuralı → ilahi
    '3:122:12': 'degil',  # el-mu'minûn — çoğul insan göndergeli → degil
    '3:124:3': 'degil',  # li'l-mu'minîn — çoğul insan göndergeli → degil
    # sure 3 blok 126-129
    '3:126:16': 'ilahi',  # mine'llâhi'l-'azîz — lafzın sıfatı (onaya açık; kapalı listede yok, tam okuma sonuna)
    '3:126:17': 'ilahi',  # mine'llâhi'l-'azîzi'l-hakîm — lafzın sıfatı (onaya açık; kapalı listede yok, tam okuma sonuna)
    '3:129:15': 'ilahi',  # ve'llâhu ğafûrun — 've'llâhu X' kuralı → ilahi
    '3:129:16': 'ilahi',  # ve'llâhu ğafûrun rahîm — 've'llâhu X' kuralı → ilahi
    # sure 3 blok 137-143
    '3:139:9': 'degil',  # in kuntum mu'minîn — çoğul insan göndergeli → degil
    '3:140:20': 'degil',  # yettexize minkum şuhedâ'a — çoğul insan göndergeli → degil
    # sure 3 blok 144-148
    '3:144:27': 'degil',  # seyecziyi'llâhu'ş-şâkirîn — çoğul insan göndergeli → degil
    '3:145:20': 'degil',  # sevâbe'l-âxira — 'fi'l-âxira' emsali → degil
    '3:145:24': 'degil',  # senczi'ş-şâkirîn — çoğul insan göndergeli → degil
    '3:148:7': 'degil',  # sevâbi'l-âxira — 'fi'l-âxira' emsali → degil
    # sure 3 blok 149-153
    '3:150:3': 'ilahi',  # beli'llâhu mevlâkum — lafzın haberi (onaya açık; kapalı listede yok, tam okuma sonuna)
    '3:152:28': 'degil',  # yurîdu'l-âxira — 'fi'l-âxira' emsali → degil
    '3:152:40': 'degil',  # 'ale'l-mu'minîn — çoğul insan göndergeli → degil
    '3:153:6': 'degil',  # 'alâ ehadin — olumsuz nekre ehad → degil
    '3:153:23': 'ilahi',  # ve'llâhu xabîrun — 've'llâhu X' kuralı → ilahi
    # sure 3 blok 154-155
    '3:154:73': 'ilahi',  # ve'llâhu 'alîmun — 've'llâhu X' kuralı → ilahi
    '3:155:20': 'ilahi',  # inna'llâhe ğafûrun — 'inne/enne' haberi → ilahi
    '3:155:21': 'ilahi',  # ğafûrun halîm — 'inne/enne' haberi → ilahi
    # sure 3 blok 156-159
    '3:156:36': 'ilahi',  # ve'llâhu bi-mâ ta'melûne basîr — 've'llâhu X' kuralı → ilahi (morph 've' CONJ)
    # sure 3 blok 160-164
    '3:160:18': 'degil',  # fe'l-yetevekkeli'l-mu'minûn — çoğul insan göndergeli → degil
    '3:163:6': 'ilahi',  # ve'llâhu basîrun — 've'llâhu X' kuralı → ilahi
    '3:164:5': 'degil',  # 'ale'l-mu'minîn — çoğul insan göndergeli → degil
    '3:164:25': 'degil',  # dalâlin mubîn — esmâ adı esmâ dışı göndergeyle → degil (sapkınlığın sıfatı)
    # sure 3 blok 165-169
    '3:165:20': 'ilahi',  # inna'llâhe 'alâ kulli şey'in qadîr — 'inne/enne' haberi → ilahi
    '3:166:9': 'degil',  # ve li-ya'leme'l-mu'minîn — çoğul insan göndergeli → degil
    '3:169:10': 'degil',  # bel ahyâ'un — çoğul insan göndergeli → degil
    # sure 3 blok 170-175
    '3:171:11': 'degil',  # ecre'l-mu'minîn — çoğul insan göndergeli → degil
    '3:173:17': 'ilahi',  # ve ni'me'l-vekîl — 'ni'me'nin övüleni, gönderge 'hasbuna'llâh'taki lafız (onaya açık; kapalı listede yok, kullanıcı kararıyla tam okuma sonuna)
    '3:175:5': 'degil',  # yuxavvifu evliyâ'ehû — çoğul insan göndergeli → degil
    '3:175:11': 'degil',  # in kuntum mu'minîn — çoğul insan göndergeli → degil
    # sure 3 blok 176-179
    '3:176:19': 'degil',  # hazzan fi'l-âxira — 'fi'l-âxira' emsali → degil
    '3:179:5': 'degil',  # li-yezera'l-mu'minîn — çoğul insan göndergeli → degil
    # sure 3 blok 180-184
    '3:180:30': 'ilahi',  # ve'llâhu bi-mâ ta'melûne xabîr — 've'llâhu X' kuralı → ilahi
    '3:181:11': 'degil',  # ve nahnu ağniyâ'u — çoğul insan göndergeli → degil
    # sure 3 blok 185-189
    '3:189:9': 'ilahi',  # ve'llâhu 'alâ kulli şey'in qadîr — 've'llâhu X' kuralı → ilahi ('ve' morph CONJ)
    # sure 3 blok 190-194
    '3:192:11': 'degil',  # min ensâr — çoğul insan göndergeli → degil
    '3:193:20': 'degil',  # me'a'l-ebrâr — çoğul insan göndergeli → degil
    # sure 3 blok 195-200
    '3:198:21': 'degil',  # li'l-ebrâr — çoğul insan göndergeli → degil
    # sure 4 blok 1-5
    '4:1:28': 'ilahi',  # inna'llâhe kâne 'aleykum raqîbâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:2:16': 'degil',  # hûben kebîrâ — esmâ adı esmâ dışı göndergeyle → degil (günahın sıfatı)
    # sure 4 blok 6-10
    '4:6:22': 'degil',  # men kâne ğaniyyen — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli tekil)
    '4:6:37': 'ilahi',  # ve kefâ bi'llâhi hasîbâ — 'kefâ bi'llâhi X' temyizi → ilahi (kullanıcı kararı, onaya açık)
    # sure 4 blok 11-11
    '4:11:70': 'ilahi',  # inna'llâhe kâne 'alîmen hakîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:11:71': 'ilahi',  # inna'llâhe kâne 'alîmen hakîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    # sure 4 blok 12-12
    '4:12:87': 'ilahi',  # ve'llâhu 'alîmun halîm — 've'llâhu X' kuralı → ilahi
    '4:12:88': 'ilahi',  # ve'llâhu 'alîmun halîm — 've'llâhu X' kuralı → ilahi
    # sure 4 blok 15-18
    '4:16:13': 'ilahi',  # inna'llâhe kâne tevvâben rahîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:16:14': 'ilahi',  # inna'llâhe kâne tevvâben rahîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:17:12': 'degil',  # min qarîbin — esmâ adı esmâ dışı göndergeyle → degil (zaman göndergeli)
    '4:18:9': 'degil',  # ehadehumu'l-mevtu — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli)
    # sure 4 blok 19-22
    '4:20:17': 'degil',  # buhtânen ve ismen mubînâ — esmâ adı esmâ dışı göndergeyle → degil (günahın sıfatı)
    # sure 4 blok 23-24
    '4:23:53': 'ilahi',  # inna'llâhe kâne ğafûran rahîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:23:54': 'ilahi',  # inna'llâhe kâne ğafûran rahîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:24:41': 'ilahi',  # inna'llâhe kâne 'alîmen hakîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:24:42': 'ilahi',  # inna'llâhe kâne 'alîmen hakîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    # sure 4 blok 25-28
    '4:25:57': 'ilahi',  # ve'llâhu ğafûrun rahîm — 've'llâhu X' kuralı → ilahi
    '4:25:58': 'ilahi',  # ve'llâhu ğafûrun rahîm — 've'llâhu X' kuralı → ilahi
    '4:26:13': 'ilahi',  # ve'llâhu 'alîmun hakîm — 've'llâhu X' kuralı → ilahi
    '4:26:14': 'ilahi',  # ve'llâhu 'alîmun hakîm — 've'llâhu X' kuralı → ilahi
    # sure 4 blok 29-32
    '4:29:23': 'ilahi',  # inna'llâhe kâne bikum rahîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:31:12': 'degil',  # mudxalen kerîmâ — esmâ adı esmâ dışı göndergeyle → degil (giriş yerinin sıfatı)
    '4:32:27': 'ilahi',  # inna'llâhe kâne bi-kulli şey'in 'alîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    # sure 4 blok 33-35
    '4:33:19': 'ilahi',  # inna'llâhe kâne 'alâ kulli şey'in şehîdâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:34:39': 'ilahi',  # inna'llâhe kâne 'aliyyen kebîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:34:40': 'ilahi',  # inna'llâhe kâne 'aliyyen kebîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:35:21': 'ilahi',  # inna'llâhe kâne 'alîmen xabîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    '4:35:22': 'ilahi',  # inna'llâhe kâne 'alîmen xabîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; kullanıcı kararı, onaya açık)
    # sure 4 blok 36-39
    '4:38:11': 'degil',  # bi'l-yevmi'l-âxir — 'fi'l-âxira' emsali → degil (gün sıfatı)
    '4:39:7': 'degil',  # bi'llâhi ve'l-yevmi'l-âxir — 'fi'l-âxira' emsali → degil (gün sıfatı)
    # sure 4 blok 40-43
    '4:41:7': 'degil',  # bi-şehîdin ve şehîdâ — esmâ adı esmâ dışı göndergeyle → degil (tanık)
    '4:41:12': 'degil',  # bi-şehîdin ve şehîdâ — esmâ adı esmâ dışı göndergeyle → degil (tanık)
    '4:43:28': 'degil',  # ehadun minkum — esmâ adı esmâ dışı göndergeyle → degil (biriniz)
    '4:43:47': 'ilahi',  # inna'llâhe kâne 'afuvven ğafûrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:43:48': 'ilahi',  # inna'llâhe kâne 'afuvven ğafûrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    # sure 4 blok 44-47
    '4:45:6': 'ilahi',  # ve kefâ bi'llâhi veliyyen ve kefâ bi'llâhi nasîrâ — 'kefâ bi'llâhi X' temyizi → ilahi (sûre 4 oturum 1 kullanıcı kararı, onaya açık)
    '4:45:9': 'ilahi',  # ve kefâ bi'llâhi veliyyen ve kefâ bi'llâhi nasîrâ — 'kefâ bi'llâhi X' temyizi → ilahi (sûre 4 oturum 1 kullanıcı kararı, onaya açık)
    # sure 4 blok 48-52
    '4:50:10': 'degil',  # ve kefâ bihî ismen mubînâ — esmâ adı esmâ dışı göndergeyle → degil (günahın sıfatı)
    '4:52:11': 'degil',  # fe-len tecide lehû nasîrâ — esmâ adı esmâ dışı göndergeyle → degil (lanetlenen için bulunmayan yardımcı)
    # sure 4 blok 53-57
    '4:56:19': 'ilahi',  # inna'llâhe kâne 'azîzen hakîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:56:20': 'ilahi',  # inna'llâhe kâne 'azîzen hakîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    # sure 4 blok 58-60
    '4:58:24': 'ilahi',  # inna'llâhe kâne semî'an basîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:58:25': 'ilahi',  # inna'llâhe kâne semî'an basîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:59:24': 'degil',  # bi'llâhi ve'l-yevmi'l-âxir — 'fi'l-âxira' emsali → degil (gün sıfatı)
    # sure 4 blok 61-64
    '4:64:22': 'ilahi',  # le-vecedu'llâhe tevvâben rahîmâ — 'vecede'llâhe X' mef'ûlü → ilahi (sûre 4 blok 18 kullanıcı kararı, onaya açık)
    '4:64:23': 'ilahi',  # le-vecedu'llâhe tevvâben rahîmâ — 'vecede'llâhe X' mef'ûlü → ilahi (sûre 4 blok 18 kullanıcı kararı, onaya açık)
    # sure 4 blok 65-70
    '4:69:14': 'degil',  # mine'n-nebiyyîne ve's-sıddîqîne ve'ş-şuhedâ'i — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli, çoğul)
    '4:70:7': 'ilahi',  # ve kefâ bi'llâhi 'alîmâ — 'kefâ bi'llâhi X' temyizi → ilahi (sûre 4 oturum 1 kullanıcı kararı, onaya açık)
    # sure 4 blok 71-75
    '4:72:17': 'degil',  # iz lem ekun ma'ahum şehîdâ — esmâ adı esmâ dışı göndergeyle → degil (söz içi konuşan 1S göndergeli)
    '4:74:9': 'degil',  # bi'l-âxirati — 'fi'l-âxira' emsali → degil (dünya hayatının karşıtı)
    '4:75:26': 'degil',  # ve'c'al lenâ min ledunke veliyyen — esmâ adı esmâ dışı göndergeyle → degil (kılınması istenen dost)
    '4:75:31': 'degil',  # ve'c'al lenâ min ledunke nasîrâ — esmâ adı esmâ dışı göndergeyle → degil (kılınması istenen yardımcı)
    # sure 4 blok 76-78
    '4:76:14': 'degil',  # evliyâ'e'ş-şeytâni — çoğul insan göndergeli → degil
    '4:77:37': 'degil',  # ilâ ecelin qarîbin — esmâ adı esmâ dışı göndergeyle → degil (sürenin sıfatı)
    '4:77:42': 'degil',  # ve'l-âxiratu xayrun — 'fi'l-âxira' emsali → degil (dünyanın karşıtı)
    # sure 4 blok 79-83
    '4:79:18': 'ilahi',  # ve kefâ bi'llâhi şehîdâ — 'kefâ bi'llâhi X' temyizi → ilahi (sûre 4 oturum 1 kullanıcı kararı, onaya açık)
    '4:80:12': 'degil',  # fe-mâ erselnâke 'aleyhim hafîzâ — esmâ adı esmâ dışı göndergeyle → degil (gönderilen muhatap 2MS göndergeli)
    '4:81:24': 'ilahi',  # ve kefâ bi'llâhi vekîlâ — 'kefâ bi'llâhi X' temyizi → ilahi (sûre 4 oturum 1 kullanıcı kararı, onaya açık)
    # sure 4 blok 84-87
    '4:84:10': 'degil',  # ve harridi'l-mu'minîne — çoğul insan göndergeli → degil
    '4:85:22': 'ilahi',  # ve kâna'llâhu 'alâ kulli şey'in muqîtâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 23 kullanıcı kararı, onaya açık)
    '4:86:15': 'ilahi',  # inna'llâhe kâne 'alâ kulli şey'in hasîbâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    # sure 4 blok 88-90
    '4:89:11': 'degil',  # fe-lâ tettexizû minhum evliyâ'e — çoğul insan göndergeli → degil (onlardan edinilmesi yasaklanan dostlar)
    '4:89:26': 'degil',  # ve lâ tettexizû minhum veliyyen — esmâ adı esmâ dışı göndergeyle → degil (onlardan edinilmesi yasaklanan dost)
    '4:89:28': 'degil',  # ve lâ nasîrâ — esmâ adı esmâ dışı göndergeyle → degil (onlardan edinilmesi yasaklanan yardımcı)
    # sure 4 blok 91-92
    '4:91:32': 'degil',  # sultânen mubînâ — esmâ adı esmâ dışı göndergeyle → degil (yetkinin sıfatı)
    '4:92:3': 'degil',  # li-mu'minin — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli mü'min)
    '4:92:6': 'degil',  # en yaqtule mu'minen — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli mü'min)
    '4:92:11': 'degil',  # ve men qatele mu'minen — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli mü'min)
    '4:92:30': 'degil',  # ve huve mu'minun — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli mü'min)
    '4:92:59': 'ilahi',  # ve kâna'llâhu 'alîmen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 25 kullanıcı kararı, onaya açık)
    '4:92:60': 'ilahi',  # ve kâna'llâhu 'alîmen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 25 kullanıcı kararı, onaya açık)
    # sure 4 blok 93-96
    '4:93:3': 'degil',  # ve men yaqtul mu'minen — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli mü'min)
    '4:94:15': 'degil',  # elqâ ileykumu's-selâme — esmâ adı esmâ dışı göndergeyle → degil (selamlama)
    '4:94:17': 'degil',  # leste mu'minen — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli mü'min)
    '4:94:39': 'ilahi',  # inna'llâhe kâne bi-mâ ta'melûne xabîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:95:5': 'degil',  # l-qâ'idûne mine'l-mu'minîne — çoğul insan göndergeli → degil (oturanların beyânı)
    '4:96:7': 'ilahi',  # ve kâna'llâhu ğafûren rahîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 26 kullanıcı kararı, onaya açık)
    '4:96:8': 'ilahi',  # ve kâna'llâhu ğafûren rahîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 26 kullanıcı kararı, onaya açık)
    # sure 4 blok 97-101
    '4:99:9': 'ilahi',  # ve kâna'llâhu 'afuvven ğafûrâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 27 kullanıcı kararı, onaya açık)
    '4:99:10': 'ilahi',  # ve kâna'llâhu 'afuvven ğafûrâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 27 kullanıcı kararı, onaya açık)
    '4:100:30': 'ilahi',  # ve kâna'llâhu ğafûren rahîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 27 kullanıcı kararı, onaya açık)
    '4:100:31': 'ilahi',  # ve kâna'llâhu ğafûren rahîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 27 kullanıcı kararı, onaya açık)
    '4:101:23': 'degil',  # 'aduvven mubînâ — esmâ adı esmâ dışı göndergeyle → degil (düşmanın sıfatı)
    # sure 4 blok 102-104
    '4:103:18': 'degil',  # 'ale'l-mu'minîne — çoğul insan göndergeli → degil (namazın yükümlüleri)
    '4:104:21': 'ilahi',  # ve kâna'llâhu 'alîmen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 28 kullanıcı kararı, onaya açık)
    '4:104:22': 'ilahi',  # ve kâna'llâhu 'alîmen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 28 kullanıcı kararı, onaya açık)
    # sure 4 blok 105-111
    '4:106:6': 'ilahi',  # inna'llâhe kâne ğafûran rahîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:106:7': 'ilahi',  # inna'llâhe kâne ğafûran rahîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:108:21': 'ilahi',  # ve kâna'llâhu bi-mâ ya'melûne muhîtâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 29 kullanıcı kararı, onaya açık)
    '4:110:12': 'ilahi',  # yecidi'llâhe ğafûran rahîmâ — 'vecede'llâhe X' mef'ûlü → ilahi (sûre 4 blok 18 kullanıcı kararı, onaya açık)
    '4:110:13': 'ilahi',  # yecidi'llâhe ğafûran rahîmâ — 'vecede'llâhe X' mef'ûlü → ilahi (sûre 4 blok 18 kullanıcı kararı, onaya açık)
    '4:111:10': 'ilahi',  # ve kâna'llâhu 'alîmen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 29 kullanıcı kararı, onaya açık)
    '4:111:11': 'ilahi',  # ve kâna'llâhu 'alîmen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 29 kullanıcı kararı, onaya açık)
    # sure 4 blok 112-115
    '4:112:14': 'degil',  # buhtânen ve ismen mubînâ — esmâ adı esmâ dışı göndergeyle → degil (günahın sıfatı)
    '4:115:13': 'degil',  # sebîli'l-mu'minîne — çoğul insan göndergeli → degil (yolun sahipleri)
    # sure 4 blok 116-121
    '4:119:14': 'degil',  # ve men yettexizi'ş-şeytâne veliyyen — esmâ adı esmâ dışı göndergeyle → degil (dost edinilen şeytan)
    '4:119:21': 'degil',  # xusrânen mubînâ — esmâ adı esmâ dışı göndergeyle → degil (ziyanın sıfatı)
    # sure 4 blok 122-126
    '4:123:18': 'degil',  # min dûni'llâhi veliyyen ve lâ nasîrâ — esmâ adı esmâ dışı göndergeyle → degil (Allah'tan başka bulunamayan dost)
    '4:123:20': 'degil',  # min dûni'llâhi veliyyen ve lâ nasîrâ — esmâ adı esmâ dışı göndergeyle → degil (Allah'tan başka bulunamayan yardımcı)
    '4:124:10': 'degil',  # ve huve mu'minun — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli mü'min)
    '4:126:12': 'ilahi',  # ve kâna'llâhu bi-kulli şey'in muhîtâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 32 kullanıcı kararı, onaya açık)
    # sure 4 blok 127-129
    '4:127:40': 'ilahi',  # fe-inna'llâhe kâne bihî 'alîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:128:29': 'ilahi',  # fe-inna'llâhe kâne bimâ ta'melûne xabîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:129:21': 'ilahi',  # fe-inna'llâhe kâne ğafûran rahîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:129:22': 'ilahi',  # fe-inna'llâhe kâne ğafûran rahîmâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    # sure 4 blok 130-134
    '4:130:10': 'ilahi',  # ve kâna'llâhu vâsi'an hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 23, 25, 29, 32 kullanıcı kararları emsali, onaya açık)
    '4:130:11': 'ilahi',  # ve kâna'llâhu vâsi'an hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 23, 25, 29, 32 kullanıcı kararları emsali, onaya açık)
    '4:131:31': 'ilahi',  # ve kâna'llâhu ğaniyyen hamîdâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 23, 25, 29, 32 kullanıcı kararları emsali, onaya açık)
    '4:131:32': 'ilahi',  # ve kâna'llâhu ğaniyyen hamîdâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 23, 25, 29, 32 kullanıcı kararları emsali, onaya açık)
    '4:132:10': 'ilahi',  # ve kefâ bi'llâhi vekîlâ — 'kefâ bi'llâhi X' temyizi → ilahi (sûre 4 oturum 1 kullanıcı kararı, onaya açık)
    '4:133:12': 'ilahi',  # ve kâna'llâhu 'alâ zâlike qadîrâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 23, 25, 29, 32 kullanıcı kararları emsali, onaya açık)
    '4:134:10': 'degil',  # ve'l-âxirati — 'fi'l-âxira' emsali → degil (dünyanın karşıtı)
    '4:134:13': 'ilahi',  # ve kâna'llâhu semî'an basîrâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 23, 25, 29, 32 kullanıcı kararları emsali, onaya açık)
    '4:134:14': 'ilahi',  # ve kâna'llâhu semî'an basîrâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 23, 25, 29, 32 kullanıcı kararları emsali, onaya açık)
    # sure 4 blok 135-137
    '4:135:7': 'degil',  # kûnû qavvâmîne bi'l-qısti şuhedâ'e li'llâhi — 2MP haberi → degil (muhatap tanıklar, çoğul)
    '4:135:17': 'degil',  # in yekun ğaniyyen ev faqîran — esmâ adı esmâ dışı göndergeyle → degil (insan göndergeli tekil)
    '4:135:37': 'ilahi',  # fe-inna'llâhe kâne bimâ ta'melûne xabîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:136:24': 'degil',  # ve'l-yevmi'l-âxiri — 'fi'l-âxira' emsali → degil (gün sıfatı)
    # sure 4 blok 138-141
    '4:139:4': 'degil',  # yettexizûne'l-kâfirîne evliyâ'e — çoğul insan göndergeli → degil (dost edinilen kâfirler)
    '4:139:7': 'degil',  # min dûni'l-mu'minîne — çoğul insan göndergeli → degil (berisinde bırakılanlar)
    '4:141:24': 'degil',  # ve nemna'kum mine'l-mu'minîne — çoğul insan göndergeli → degil (alıkonulan taraf)
    '4:141:35': 'degil',  # li'l-kâfirîne 'ale'l-mu'minîne sebîlâ — çoğul insan göndergeli → degil (yol verilmeyen taraf)
    # sure 4 blok 142-147
    '4:144:7': 'degil',  # lâ tettexizû'l-kâfirîne evliyâ'e — çoğul insan göndergeli → degil (dost edinilmesi yasaklanan kâfirler)
    '4:144:10': 'degil',  # min dûni'l-mu'minîne — çoğul insan göndergeli → degil (berisinde bırakılanlar)
    '4:144:17': 'degil',  # sultânen mubînâ — esmâ adı esmâ dışı göndergeyle → degil (yetkinin sıfatı)
    '4:145:11': 'degil',  # ve len tecide lehum nasîrâ — esmâ adı esmâ dışı göndergeyle → degil (münafıklar için bulunmayan yardımcı)
    '4:146:12': 'degil',  # fe-ulâ'ike ma'a'l-mu'minîne — çoğul insan göndergeli → degil (beraber olunanlar)
    '4:146:16': 'degil',  # yu'ti'llâhu'l-mu'minîne ecran 'azîmâ — çoğul insan göndergeli → degil (ecir verilenler)
    '4:147:10': 'ilahi',  # ve kâna'llâhu şâkiren 'alîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 23, 25, 29, 32 kullanıcı kararları emsali, onaya açık)
    '4:147:11': 'ilahi',  # ve kâna'llâhu şâkiren 'alîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 blok 23, 25, 29, 32 kullanıcı kararları emsali, onaya açık)
    # sure 4 blok 148-152
    '4:148:13': 'ilahi',  # ve kâna'llâhu semî'an 'alîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4'te dört önceki kullanıcı kararı emsali, onaya açık)
    '4:148:14': 'ilahi',  # ve kâna'llâhu semî'an 'alîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4'te dört önceki kullanıcı kararı emsali, onaya açık)
    '4:149:13': 'ilahi',  # fe-inna'llâhe kâne 'afuvven qadîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:149:14': 'ilahi',  # fe-inna'llâhe kâne 'afuvven qadîrâ — 'inne/enne' haberi → ilahi ('kâne' aracılı; blok 1 kullanıcı kararı, onaya açık)
    '4:152:8': 'degil',  # ve lem yufarriqû beyne ehadin minhum — olumsuz nekre ehad → degil (ayrım yapılmayan elçilerden biri)
    '4:152:16': 'ilahi',  # ve kâna'llâhu ğafûran rahîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4'te dört önceki kullanıcı kararı emsali, onaya açık)
    '4:152:17': 'ilahi',  # ve kâna'llâhu ğafûran rahîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4'te dört önceki kullanıcı kararı emsali, onaya açık)
    # sure 4 blok 153-156
    '4:153:37': 'degil',  # sultânen mubînâ — esmâ adı esmâ dışı göndergeyle → degil (sultânın sıfatı)
    # sure 4 blok 157-162
    '4:158:7': 'ilahi',  # ve kâna'llâhu 'azîzen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4'te dört önceki kullanıcı kararı emsali, onaya açık)
    '4:158:8': 'ilahi',  # ve kâna'llâhu 'azîzen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4'te dört önceki kullanıcı kararı emsali, onaya açık)
    '4:159:14': 'degil',  # yekûnu 'aleyhim şehîdâ — esmâ adı esmâ dışı göndergeyle → degil (tanık 'yekûnu' öznesi 3MS — gönderge 'bihî' 7. kelime; okuma)
    '4:162:6': 'degil',  # ve'l-mu'minûne yu'minûne — çoğul insan göndergeli → degil
    '4:162:19': 'degil',  # ve'l-mu'minûne bi'llâhi — çoğul insan göndergeli → degil
    '4:162:22': 'degil',  # ve'l-yevmi'l-âxiri — 'fi'l-âxira' emsali → degil (gün sıfatı)
    # sure 4 blok 163-169
    '4:165:14': 'ilahi',  # ve kâna'llâhu 'azîzen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 kullanıcı kararı emsali, onaya açık)
    '4:165:15': 'ilahi',  # ve kâna'llâhu 'azîzen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 kullanıcı kararı emsali, onaya açık)
    '4:166:13': 'ilahi',  # ve kefâ bi'llâhi şehîdâ — 'kefâ bi'llâhi X' temyizi → ilahi (sûre 4 oturum 1 kullanıcı kararı, onaya açık)
    # sure 4 blok 170-172
    '4:170:22': 'ilahi',  # ve kâna'llâhu 'alîmen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 kullanıcı kararı emsali, onaya açık)
    '4:170:23': 'ilahi',  # ve kâna'llâhu 'alîmen hakîmâ — 've kâna'llâhu X' lafzın haberi → ilahi (sûre 4 kullanıcı kararı emsali, onaya açık)
    '4:171:53': 'ilahi',  # ve kefâ bi'llâhi vekîlâ — 'kefâ bi'llâhi X' temyizi → ilahi (sûre 4 oturum 1 kullanıcı kararı, onaya açık)
    # sure 4 blok 173-176
    '4:173:24': 'degil',  # ve lâ yecidûne lehum min dûni'llâhi veliyyen ve lâ nasîrâ — esmâ adı esmâ dışı göndergeyle → degil (Allah'tan başka bulunmayan dost)
    '4:173:26': 'degil',  # ve lâ yecidûne lehum min dûni'llâhi veliyyen ve lâ nasîrâ — esmâ adı esmâ dışı göndergeyle → degil (Allah'tan başka bulunmayan yardımcı)
    '4:174:10': 'degil',  # ve enzelnâ ileykum nûren mubînâ — esmâ adı esmâ dışı göndergeyle → degil (indirilen nur)
    '4:174:11': 'degil',  # ve enzelnâ ileykum nûren mubînâ — esmâ adı esmâ dışı göndergeyle → degil (nurun sıfatı)
    '4:176:50': 'ilahi',  # va'llâhu bi-kulli şey'in 'alîm — 've'llâhu X' lafzın haberi → ilahi (4:12 emsali)
    # sure 5 blok 3-4
    '5:3:60': 'ilahi',  # fe-inna'llâhe ğafûrun rahîm — 'inne/enne' haberi → ilahi (lafzın haberi)
    '5:3:61': 'ilahi',  # fe-inna'llâhe ğafûrun rahîm — 'inne/enne' haberi → ilahi (lafzın haberi)
    # sure 5 blok 5-6
    '5:5:41': 'degil',  # ve huve fi'l-âxirati mine'l-xâsirîn — 'fi'l-âxira' emsali → degil (ahiret)
    '5:6:30': 'degil',  # ev câ'e ehadun minkum — esmâ adı esmâ dışı göndergeyle → degil (biriniz)
    # sure 5 blok 7-11
    '5:7:17': 'ilahi',  # inna'llâhe 'alîmun bi-zâti's-sudûr — 'inne/enne' haberi → ilahi (lafzın haberi)
    '5:8:7': 'degil',  # qavvâmîne li'llâhi şuhedâ'e — çoğul insan göndergeli → degil (tanıklar)
    '5:8:24': 'ilahi',  # inna'llâhe xabîrun bimâ ta'melûn — 'inne/enne' haberi → ilahi (lafzın haberi)
    '5:11:23': 'degil',  # fe'l-yetevekkeli'l-mu'minûn — çoğul insan göndergeli → degil (inananlar)
    # sure 5 blok 15-17
    '5:15:21': 'degil',  # qad câ'akum mina'llâhi nûrun — esmâ adı esmâ dışı göndergeyle → degil (gelen nur)
    '5:15:23': 'degil',  # nûrun ve kitâbun mubîn — esmâ adı esmâ dışı göndergeyle → degil (kitabın sıfatı)
    '5:16:8': 'degil',  # subule's-selâm — esmâ adı esmâ dışı göndergeyle → degil (yolların izafeti)
    '5:16:13': 'degil',  # mine'z-zulumâti ile'n-nûr — esmâ adı esmâ dışı göndergeyle → degil (karanlıklar karşıtı)
    '5:17:42': 'ilahi',  # ve'llâhu 'alâ kulli şey'in qadîr — 've'llâhu X' kuralı → ilahi
    # sure 5 blok 18-19
    '5:19:28': 'ilahi',  # ve'llâhu 'alâ kulli şey'in qadîr — 've'llâhu X' kuralı → ilahi
    # sure 5 blok 20-23
    '5:20:15': 'degil',  # ve ce'alekum mulûken — çoğul insan göndergeli → degil (hükümdarlar)
    '5:20:20': 'degil',  # mâ lem yu'ti ehaden — olumsuz nekre ehad → degil
    '5:22:6': 'degil',  # qavmen cebbârîne — çoğul insan göndergeli → degil (zorba kavim)
    '5:23:21': 'degil',  # in kuntum mu'minîn — çoğul insan göndergeli → degil (inananlar)
    # sure 5 blok 27-30
    '5:27:12': 'degil',  # min ehadihimâ — esmâ adı esmâ dışı göndergeyle → degil (iki oğuldan biri)
    # sure 5 blok 33-36
    '5:33:32': 'degil',  # fi'l-âxirati 'azâbun 'azîm — esmâ adı esmâ dışı göndergeyle → degil (âhiret yurdu)
    '5:34:12': 'ilahi',  # enna'llâhe ğafûrun rahîm — 'inne/enne' haberi → ilahi (lafzın haberi)
    '5:34:13': 'ilahi',  # enna'llâhe ğafûrun rahîm — 'inne/enne' haberi → ilahi (lafzın haberi)
    # sure 5 blok 37-40
    '5:38:12': 'ilahi',  # ve'llâhu 'azîzun hakîm — 've'llâhu X' kuralı → ilahi
    '5:38:13': 'ilahi',  # ve'llâhu 'azîzun hakîm — 've'llâhu X' kuralı → ilahi
    '5:39:13': 'ilahi',  # inna'llâhe ğafûrun rahîm — 'inne/enne' haberi → ilahi (lafzın haberi)
    '5:39:14': 'ilahi',  # inna'llâhe ğafûrun rahîm — 'inne/enne' haberi → ilahi (lafzın haberi)
    '5:40:19': 'ilahi',  # ve'llâhu 'alâ kulli şey'in qadîr — 've'llâhu X' kuralı → ilahi
    # sure 5 blok 41-41
    '5:41:65': 'degil',  # fi'l-âxirati 'azâbun 'azîm — 'fi'l-âxira' emsali → degil (âhiret)
    # sure 5 blok 42-44
    '5:43:15': 'degil',  # bi'l-mu'minîn — çoğul insan göndergeli → degil (inananlar)
    '5:44:6': 'degil',  # hudan ve nûr — esmâ adı esmâ dışı göndergeyle → degil (Tevrat'taki nur)
    '5:44:23': 'degil',  # şuhedâ' — çoğul insan göndergeli → degil (şahitler)
    # sure 5 blok 45-47
    '5:46:17': 'degil',  # hudan ve nûr — esmâ adı esmâ dışı göndergeyle → degil (İncil'deki nur)
    # sure 5 blok 48-50
    '5:48:11': 'degil',  # muheymin — esmâ adı esmâ dışı göndergeyle → degil (Kitap için gözetici)
    # sure 5 blok 51-54
    '5:51:8': 'degil', '5:51:10': 'degil',  # evliyâ' — çoğul insan göndergeli → degil (Yahudi ve Nasârâ velîleri)
    '5:54:17': 'degil',  # 'ale'l-mu'minîne — çoğul insan göndergeli → degil (inananlar)
    '5:54:18': 'degil',  # e'izzetin — çoğul insan göndergeli → degil (kavmin sıfatı)
    '5:54:36': 'ilahi', '5:54:37': 'ilahi',  # ve'llâhu vâsi'un 'alîm — 've'llâhu X' kuralı → ilahi
    # sure 5 blok 55-58
    '5:55:2': 'ilahi',  # innemâ veliyyukumu'llâh — sınırlama haberi lafız → ilahi (elçi ve inananlar atıflı)
    '5:57:18': 'degil',  # evliyâ'e — çoğul insan göndergeli → degil (alay edenler ve kâfirler)
    '5:57:23': 'degil',  # mu'minîn — çoğul insan göndergeli → degil (inananlar)
    # sure 5 blok 59-63
    # sure 5 blok 64-66
    # sure 5 blok 67-70
    '5:69:12': 'degil',  # ve'l-yevmi'l-âxir — esmâ adı esmâ dışı göndergeyle → degil (günün sıfatı, âhiret günü)
    # sure 5 blok 71-74
    '5:71:17': 'ilahi',  # ve'llâhu basîrun — 've'llâhu X' kuralı → ilahi (lafzın haberi)
    '5:72:33': 'degil',  # ve mâ li'z-zâlimîne min ensâr — çoğul insan göndergeli → degil (yardımcılar)
    '5:74:7': 'ilahi', '5:74:8': 'ilahi',  # ve'llâhu ğafûrun rahîm — 've'llâhu X' kuralı → ilahi (lafzın haberi)
    # sure 5 blok 75-77
    '5:76:15': 'ilahi', '5:76:16': 'ilahi',  # ve'llâhu huve's-semî'u'l-'alîm — 've'llâhu X' kuralı → ilahi (lafzın haberi)
    # sure 5 blok 78-81
    '5:81:11': 'degil',  # 'evliyâ'e' — çoğul insan göndergeli → degil (velîler)
    # sure 5 blok 82-86
    # sure 5 blok 87-89
    '5:88:12': 'degil',  # 'mu'minûn' — çoğul insan göndergeli → degil (inananlar)
    # sure 5 blok 90-93
    '5:92:13': 'degil',  # 'l-mubîn' — esmâ adı esmâ dışı göndergeyle → degil (tebliğin sıfatı)
    # sure 5 blok 94-96
    '5:95:48': 'ilahi',  # ve'llâhu 'azîzun zû'ntiqâm — 've'llâhu X' kuralı → ilahi
    '5:96:12': 'degil',  # 'l-berri' — esmâ adı esmâ dışı göndergeyle → degil (kara)
    # sure 5 blok 97-100
    '5:97:27': 'ilahi',  # ve enne'llâhe bi-kulli şey'in 'alîm — 'inne/enne' haberi → ilahi (lafzın haberi)
    '5:98:8': 'ilahi', '5:98:9': 'ilahi',  # ve enne'llâhe ğafûrun rahîm — 'inne/enne' haberi → ilahi (lafzın haberi)
    # sure 5 blok 101-105
    '5:101:24': 'ilahi', '5:101:25': 'ilahi',  # ve'llâhu ğafûrun halîm — 've'llâhu X' kuralı → ilahi
    # sure 5 blok 106-108
    '5:106:8': 'degil',  # 'ehadekumu' — çoğul insan göndergeli → degil (biriniz; 'kum' zamirli, insan öznesi)
    # sure 5 blok 109-110
    '5:110:63': 'degil',  # 'sihrun mubîn' — esmâ adı esmâ dışı göndergeyle → degil (büyünün sıfatı)
    # sure 5 blok 111-115
    '5:112:21': 'degil',  # 'in kuntum mu'minîn' — çoğul insan göndergeli → degil (inananlar)
    '5:114:15': 'degil',  # 'evvelinâ' — esmâ adı esmâ dışı göndergeyle → degil (öncekilerimiz ve sonrakilerimiz — bizim sıfatımız)
    '5:114:16': 'degil',  # 've âxirinâ' — esmâ adı esmâ dışı göndergeyle → degil (öncekilerimiz ve sonrakilerimiz — bizim sıfatımız)
    '5:115:15': 'degil',  # 'lâ u'azzibuhû ehaden' — olumsuz nekre ehad → degil (hiç kimse)
    # sure 5 blok 116-117
    '5:117:15': 'degil',  # 've kuntu 'aleyhim şehîden' — esmâ adı esmâ dışı göndergeyle → degil (şahittim)
    '5:117:23': 'ilahi',  # 'kunte ente'r-raqîbe' — lafzın haberi → ilahi (Allah)
    '5:117:29': 'ilahi',  # 've ente 'alâ kulli şey'in şehîd' — lafzın haberi → ilahi (Allah)
    # sure 5 blok 118-120
    '5:118:10': 'ilahi',  # 'fe-inneke ente'l-'azîzu'l-hakîm' — 'inne/enne' haberi → ilahi (Allah)
    '5:118:11': 'ilahi',  # 'fe-inneke ente'l-'azîzu'l-hakîm' — 'inne/enne' haberi → ilahi (Allah)
    '5:120:11': 'ilahi',  # 've huve 'alâ kulli şey'in qadîr' — lafzın haberi → ilahi (Allah)
    # sure 6 blok 1-5
    '6:1:9': 'degil',  # 've ce'ale'z-zulumâti ve'n-nûr' — esmâ adı esmâ dışı göndergeyle → degil (yaratılan ışık)
    # sure 6 blok 6-11
    '6:7:16': 'degil',  # 'in hâzâ illâ sihrun mubîn' — esmâ adı esmâ dışı göndergeyle → degil (büyünün sıfatı)
    # sure 6 blok 12-15
    '6:13:8': 'ilahi',  # 've huve's-semî'u'l-'alîm' — zamirin haberi → ilahi (Allah)
    '6:13:9': 'ilahi',  # 've huve's-semî'u'l-'alîm' — zamirin haberi → ilahi (Allah)
    '6:14:5': 'degil',  # 'eğayra'llâhi ettexizu veliyyen' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 12-15 (ek)
    '6:14:18': 'degil',  # 'evvele men eslem' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 16-19
    '6:16:9': 'degil',  # 'l-fevzu'l-mubîn' — esmâ adı esmâ dışı göndergeyle → degil (kurtuluşun sıfatı)
    '6:17:17': 'ilahi',  # 'fe-huve 'alâ kulli şey'in qadîr' — zamirin haberi → ilahi (Allah)
    '6:18:6': 'ilahi',  # 've huve'l-hakîmu'l-xabîr' — zamirin haberi → ilahi (Allah)
    '6:18:7': 'ilahi',  # 've huve'l-hakîmu'l-xabîr' — zamirin haberi → ilahi (Allah)
    '6:19:8': 'ilahi',  # 'llâhu şehîdun beynî ve beynekum' — lafzın haberi → ilahi (Allah)
    # sure 6 blok 25-28
    '6:25:32': 'degil',  # 'esâtîru'l-evvelîn' — çoğul insan göndergeli → degil (insan topluluğu)
    '6:27:16': 'degil',  # 'mine'l-mu'minîn' — çoğul insan göndergeli → degil (insan topluluğu)
    # sure 6 blok 29-32
    '6:32:8': 'degil',  # 'l-âxiratu' — esmâ adı esmâ dışı göndergeyle → degil (yurdun sıfatı)
    # sure 6 blok 33-36
    # sure 6 blok 37-41
    # sure 6 blok 42-45
    # sure 6 blok 46-49
    # sure 6 blok 50-53
    '6:50:26': 'degil',  # 'yestevi'l-a'mâ ve'l-basîr' — çoğul insan göndergeli → degil (insan göndergesi; 'l-basîr' cins: gören insan, körün karşıtı; 'ş-şâkirîn' çoğul)
    '6:51:13': 'degil',  # 'min dûnihî veliyyun' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:53:15': 'degil',  # 'bi'ş-şâkirîn' — çoğul insan göndergeli → degil (insan göndergesi; 'l-basîr' cins: gören insan, körün karşıtı; 'ş-şâkirîn' çoğul)
    # sure 6 blok 54-58
    '6:54:7': 'degil',  # 'fe-qul selâmun 'aleykum' — esmâ adı esmâ dışı göndergeyle → degil (selamlama)
    '6:54:26': 'ilahi',  # 'fe-ennehû ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Allah)
    '6:54:27': 'ilahi',  # 'fe-ennehû ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Allah)
    # sure 6 blok 59-61
    '6:59:11': 'degil',  # 'mâ fi'l-berri ve'l-bahr' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:59:31': 'degil',  # 'illâ fî kitâbin mubîn' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:61:7': 'degil',  # 've yursilu 'aleykum hafaza' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:61:11': 'degil',  # 'câ'e ehadekumu'l-mevt' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 62-67
    '6:63:6': 'degil',  # 'min zulumâti'l-berri ve'l-bahr' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:63:17': 'degil',  # 'mine'ş-şâkirîn' — çoğul insan göndergeli → degil (insan topluluğu)
    '6:66:9': 'degil',  # 'lestu 'aleykum bi-vekîl' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 — 6:62 kullanıcı kararı (2026-11-21)
    '6:62:5': 'degil',  # 'ile'llâhi mevlâhumu'l-haqq' — kullanıcı kararıyla → degil (kapalı listede kural yoktu; kullanıcı 'ilahi değil' dedi)
    # sure 6 blok 68-70
    '6:70:22': 'degil',  # 'min dûni'llâhi veliyyun' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 71-73
    '6:73:19': 'ilahi',  # ''âlimu'l-ğaybi ve'ş-şehâdeh' — zamirin haberi → ilahi (Allah)
    '6:73:23': 'ilahi',  # 've huve'l-hakîmu'l-xabîr' — zamirin haberi → ilahi (Allah)
    '6:73:24': 'ilahi',  # 've huve'l-hakîmu'l-xabîr' — zamirin haberi → ilahi (Allah)
    # sure 6 blok 74-78
    '6:74:14': 'degil',  # 'fî dalâlin mubîn' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 79-83
    '6:83:13': 'ilahi',  # 'inne rabbeke hakîmun 'alîm' — 'inne/enne' haberi → ilahi (Rab)
    '6:83:14': 'ilahi',  # 'inne rabbeke hakîmun 'alîm' — 'inne/enne' haberi → ilahi (Rab)
    # sure 6 blok 91-92
    '6:91:23': 'degil',  # 'nûran ve huden li'n-nâsi' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:92:16': 'degil',  # 'yu'minûne bi'l-âxirati' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 93-94
    '6:94:6': 'degil',  # 'evvele merratin' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 95-99
    '6:95:7': 'degil',  # 'yuxricu'l-hayye mine'l-meyyit' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:95:13': 'degil',  # 'muxricu'l-meyyiti mine'l-hayy' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:97:10': 'degil',  # 'fî zulumâti'l-berri ve'l-bahr' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 — 6:96 kullanıcı kararı (2026-11-22)
    '6:96:11': 'ilahi',  # 'zâlike taqdîru'l-'azîzi'l-'alîm' — tamlama içinde ad, göndergesi Allah → ilahi (kullanıcı kararı; emsal 36:38:7-8)
    '6:96:12': 'ilahi',  # 'zâlike taqdîru'l-'azîzi'l-'alîm' — tamlama içinde ad, göndergesi Allah → ilahi (kullanıcı kararı; emsal 36:38:7-8)
    # sure 6 blok 100-103
    '6:101:1': 'ilahi',  # 'bedî'u's-semâvâti ve'l-ard' — zamirin haberi → ilahi (Allah)
    '6:101:18': 'ilahi',  # 've huve bi-kulli şey'in 'alîm' — zamirin haberi → ilahi (Allah)
    '6:102:8': 'ilahi',  # 'zâlikumu'llâhu rabbukum lâ ilâhe illâ huve xâliqu kulli şey'in' — lafzın haberi → ilahi (Allah)
    '6:102:16': 'ilahi',  # 've huve 'alâ kulli şey'in vekîl' — zamirin haberi → ilahi (Allah)
    '6:103:8': 'ilahi',  # 've huve'l-latîfu'l-xabîr' — zamirin haberi → ilahi (Allah)
    '6:103:9': 'ilahi',  # 've huve'l-latîfu'l-xabîr' — zamirin haberi → ilahi (Allah; 'l-latîf'in sıfatı)
    # sure 6 blok 104-108
    '6:104:15': 'degil',  # 've mâ ene 'aleykum bi-hafîz' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:107:9': 'degil',  # 've mâ ce'alnâke 'aleyhim hafîz' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:107:13': 'degil',  # 've mâ ente 'aleyhim bi-vekîl' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 109-113
    '6:110:8': 'degil',  # 'evvele merratin' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge; zaman zarfı)
    '6:113:7': 'degil',  # 'yu'minûne bi'l-âxirati' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 114-117
    '6:115:10': 'ilahi',  # 've huve's-semî'u'l-'alîm' — zamirin haberi → ilahi (Rab)
    '6:115:11': 'ilahi',  # 've huve's-semî'u'l-'alîm' — zamirin haberi → ilahi (Rab; işitenin sıfatı)
    # sure 6 blok 118-121
    '6:118:10': 'degil',  # 'in kuntum bi-âyâtihî mu'minîn' — çoğul insan göndergeli → degil (insan topluluğu)
    '6:120:2': 'degil',  # 've zerû zâhira'l-ismi ve bâtinahû' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:120:4': 'degil',  # 've zerû zâhira'l-ismi ve bâtinahû' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:121:15': 'degil',  # 'ilâ evliyâ'ihim' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 122-125
    '6:122:7': 'degil',  # 've ce'alnâ lehû nûran' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 126-130
    '6:127:3': 'degil',  # 'lehum dâru's-selâmi' — esmâ adı esmâ dışı göndergeyle → degil (cennet adı tamlaması; onaya açık)
    '6:127:7': 'ilahi',  # 've huve veliyyuhum' — zamirin haberi → ilahi (Rab)
    '6:128:11': 'degil',  # 've qâle evliyâ'uhum' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:128:34': 'ilahi',  # 'inne rabbeke hakîmun 'alîm' — 'inne/enne' haberi → ilahi (Rab)
    '6:128:35': 'ilahi',  # 'inne rabbeke hakîmun 'alîm' — 'inne/enne' haberi → ilahi (Rab; 'hakîm'in sıfatı)
    # sure 6 blok 131-135
    '6:133:2': 'ilahi',  # 've rabbuke'l-ğaniyyu' — 've'llâhu X' kuralı → ilahi (Rab; 've rabbuke X' kalıbı)
    # sure 6 blok 139-141
    '6:139:21': 'ilahi',  # 'innehû hakîmun 'alîm' — 'inne/enne' haberi → ilahi (Allah)
    '6:139:22': 'ilahi',  # 'innehû hakîmun 'alîm' — 'inne/enne' haberi → ilahi (Allah; morph ADJ ile 'hakîm'in sıfatı)
    # sure 6 blok 142-144
    '6:142:16': 'degil',  # ''aduvvun mubîn' — esmâ adı esmâ dışı göndergeyle → degil (düşmanın sıfatı)
    '6:144:19': 'degil',  # 'em kuntum şuhedâ'e' — esmâ adı esmâ dışı göndergeyle → degil (muhatap topluluk)
    # sure 6 blok 145-147
    '6:145:38': 'ilahi',  # 'fe-inne rabbeke ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Rab)
    '6:145:39': 'ilahi',  # 'fe-inne rabbeke ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Rab; morph ADJ ile 'ğafûr'un sıfatı)
    # sure 6 blok 148-150
    '6:150:3': 'degil',  # 'helumme şuhedâ'akum' — esmâ adı esmâ dışı göndergeyle → degil (muhatap topluluğun şahitleri)
    '6:150:24': 'degil',  # 'yu'minûne bi'l-âxirati' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    # sure 6 blok 161-165
    '6:163:7': 'degil',  # 'evvelu'l-muslimîn' — esmâ adı esmâ dışı göndergeyle → degil (esmâ dışı gönderge)
    '6:165:20': 'ilahi',  # 've innehû le-ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Rab)
    '6:165:21': 'ilahi',  # 've innehû le-ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Rab; morph ADJ ile 'ğafûr'un sıfatı)
    # sure 7 blok 1-5
    '7:2:13': 'degil',  # 've zikrâ li'l-mu'minîn' — esmâ adı esmâ dışı göndergeyle → degil (inananların öncüsü — Mûsâ'nın kendi nitelemesi)
    '7:3:11': 'degil',  # 've lâ tettebi'û min dûnihî evliyâ'' — esmâ adı esmâ dışı göndergeyle → degil (O'ndan başka edinilen dostlar)
    # sure 7 blok 14-18
    '7:17:15': 'degil',  # 've lâ tecidu ekserahum şâkirîn' — esmâ adı esmâ dışı göndergeyle → degil (şükreden insanlar)
    # sure 7 blok 22-25
    '7:22:28': 'degil',  # 'inne'ş-şeytâne lekumâ 'aduvvun mubîn' — esmâ adı esmâ dışı göndergeyle → degil (şeytanın düşmanlık sıfatı)
    # sure 7 blok 26-27
    '7:27:27': 'degil',  # 'innâ ce'alne'ş-şeyâtîne evliyâ'e lillezîne lâ yu'minûn' — esmâ adı esmâ dışı göndergeyle → degil (inanmayanların dostu kılınan şeytanlar)
    # sure 7 blok 28-30
    '7:30:10': 'degil',  # 'innehumu'ttexazu'ş-şeyâtîne evliyâ'e min dûni'llâhi' — esmâ adı esmâ dışı göndergeyle → degil (dost edinilen şeytanlar)
    # sure 7 blok 38-41
    '7:38:26': 'degil',  # 'qâlet uxrâhum li-ûlâhum' — esmâ adı esmâ dışı göndergeyle → degil (ümmetlerin evvelkileri)
    '7:39:2': 'degil',  # 've qâlet ûlâhum li-uxrâhum' — esmâ adı esmâ dışı göndergeyle → degil (ümmetlerin evvelkileri)
    # sure 7 blok 42-43
    # sure 7 blok 44-47
    '7:45:9': 'degil',  # 've hum bi'l-âxirati kâfirûn' — esmâ adı esmâ dışı göndergeyle → degil (âhiret günü)
    '7:46:13': 'degil',  # 'selâmun 'aleykum' — esmâ adı esmâ dışı göndergeyle → degil (selamlama sözü)
    # sure 7 blok 48-51
    # sure 7 blok 52-53
    # sure 7 blok 54-56
    '7:56:13': 'degil',  # 'rahmeta'llâhi qarîbun' — esmâ adı esmâ dışı göndergeyle → degil (rahmetin yakınlığı)
    # sure 7 blok 57-58
    # sure 7 blok 59-64
    '7:60:9': 'degil',  # 'fî dalâlin mubîn' — esmâ adı esmâ dışı göndergeyle → degil (sapkınlığın sıfatı)
    # sure 7 blok 65-69
    # sure 7 blok 70-72
    '7:72:13': 'degil',  # 've mâ kânû mu'minîn' — esmâ adı esmâ dışı göndergeyle → degil (yalanlayanların sıfatı)
    # sure 7 blok 73-75
    '7:75:23': 'degil',  # 'innâ bi-mâ ursile bihî mu'minûn' — esmâ adı esmâ dışı göndergeyle → degil (iman edenlerin sıfatı)
    # sure 7 blok 76-79
    # sure 7 blok 80-84
    '7:80:11': 'degil',  # 'min ehadin mine'l-'âlemîn' — esmâ adı esmâ dışı göndergeyle → degil (hiç kimse — olumsuz sayı)
    # sure 7 blok 85-87
    '7:85:37': 'degil',  # 'in kuntum mu'minîn' — esmâ adı esmâ dışı göndergeyle → degil (inananların sıfatı)
    # sure 7 blok 103-108
    '7:107:6': 'degil',  # 'su'bânun mubîn' — esmâ adı esmâ dışı göndergeyle → degil (yılanın sıfatı)
    # sure 7 blok 109-116
    '7:109:9': 'degil',  # 'le-sâhirun 'alîm' — esmâ adı esmâ dışı göndergeyle → degil (büyücünün sıfatı)
    '7:112:4': 'degil',  # 'bi-kulli sâhirin 'alîm' — esmâ adı esmâ dışı göndergeyle → degil (büyücünün sıfatı)
    # sure 7 blok 127-129
    # sure 7 blok 130-133
    '7:132:12': 'degil',  # 'bi-mu'minîn' — esmâ adı esmâ dışı göndergeyle → degil (Firavun kavminin olumsuz nitelemesi)
    # sure 7 blok 134-137
    # sure 7 blok 138-141
    # sure 7 blok 142-143
    '7:143:40': 'degil',  # 'evvelu'l-mu'minîn' — esmâ adı esmâ dışı göndergeyle → degil (inananların öncüsü — Mûsâ'nın kendi nitelemesi)
    '7:143:41': 'degil',  # 'evvelu'l-mu'minîn' — esmâ adı esmâ dışı göndergeyle → degil (inananların öncüsü — Mûsâ'nın kendi nitelemesi)
    # sure 7 blok 144-147
    '7:144:14': 'degil',  # 've kun mine'ş-şâkirîn' — esmâ adı esmâ dışı göndergeyle → degil (Mûsâ'ya emredilen nitelik)
    '7:147:5': 'degil',  # 've liqâ'i'l-âxirati' — esmâ adı esmâ dışı göndergeyle → degil (âhiret günü)
    # sure 7 blok 148-150
    # sure 7 blok 151-154
    '7:153:13': 'ilahi',  # 'inne rabbeke min ba'dihâ le-ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Rab)
    '7:153:14': 'ilahi',  # 'inne rabbeke min ba'dihâ le-ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Rab; morph ADJ ile 'ğafûr'un sıfatı)
    # sure 7 blok 155-156
    '7:155:35': 'ilahi',  # 'ente veliyyunâ' — zamirin haberi → ilahi (Rab; muhatap 'ente')
    '7:156:8': 'degil',  # 've fi'l-âxirati' — esmâ adı esmâ dışı göndergeyle → degil (âhiret günü)
    # sure 7 blok 157-158
    '7:157:37': 'degil',  # 've'ttebe'u'n-nûra'llezî unzile ma'ahû' — esmâ adı esmâ dışı göndergeyle → degil (indirilen nur — kitap)
    # sure 7 blok 159-162
    # sure 7 blok 163-165
    # sure 7 blok 166-168
    '7:167:18': 'ilahi',  # 've innehû le-ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Rab)
    '7:167:19': 'ilahi',  # 've innehû le-ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Rab; morph ADJ ile 'ğafûr'un sıfatı)
    # sure 7 blok 169-171
    '7:169:35': 'degil',  # 've'd-dâru'l-âxiratu' — esmâ adı esmâ dışı göndergeyle → degil (yurdun sıfatı)
    # sure 7 blok 172-174
    # sure 7 blok 175-177
    # sure 7 blok 178-179
    # sure 7 blok 180-186
    '7:183:5': 'degil',  # 'inne keydî metîn' — esmâ adı esmâ dışı göndergeyle → degil (düzenin niteliği)
    '7:184:11': 'degil',  # 'nezîrun mubîn' — esmâ adı esmâ dışı göndergeyle → degil (uyarıcının sıfatı)
    # sure 7 blok 187-188
    # sure 7 blok 189-193
    '7:189:29': 'degil',  # 'mine'ş-şâkirîn' — esmâ adı esmâ dışı göndergeyle → degil (şükredenler)
    # sure 7 blok 194-198
    '7:196:2': 'ilahi',  # 'inne veliyyiye'llâhu' — 'inne/enne' haberi → ilahi (velî Allah'tır; lafız 'inne' haberi)
    # sure 7 blok 199-202
    '7:200:9': 'ilahi',  # 'innehû semî'un 'alîm' — 'inne/enne' haberi → ilahi (zamirin göndergesi lafız)
    '7:200:10': 'ilahi',  # 'innehû semî'un 'alîm' — 'inne/enne' haberi → ilahi (morph ADJ ile 'semî'' sıfatı)
    # sure 7 blok 203-206
    # sure 8 blok 1-4
    '8:1:18': 'degil',  # 'in kuntum mu'minîn' — esmâ adı esmâ dışı göndergeyle → degil (iman edenler)
    '8:2:2': 'degil',  # 'innema'l-mu'minûne' — esmâ adı esmâ dışı göndergeyle → degil (iman edenler)
    '8:4:3': 'degil',  # 'ulâ'ike humu'l-mu'minûne' — esmâ adı esmâ dışı göndergeyle → degil (iman edenler)
    '8:4:11': 'degil',  # 've rizqun kerîm' — esmâ adı esmâ dışı göndergeyle → degil (rızkın sıfatı)
    # sure 8 blok 5-8
    '8:5:10': 'degil',  # 'mine'l-mu'minîne' — esmâ adı esmâ dışı göndergeyle → degil (iman edenler)
    # sure 8 blok 9-11
    '8:10:17': 'ilahi',  # 'inna'llâhe 'azîzun hakîm' — 'inne/enne' haberi → ilahi (Allah)
    '8:10:18': 'ilahi',  # 'inna'llâhe 'azîzun hakîm' — 'inne/enne' haberi → ilahi (Allah; morph ADJ ile ''azîz'in sıfatı)
    # sure 8 blok 12-14
    # sure 8 blok 15-17
    '8:17:14': 'degil',  # 've li-yubliye'l-mu'minîne' — esmâ adı esmâ dışı göndergeyle → degil (iman edenler)
    '8:17:20': 'ilahi',  # 'inna'llâhe semî'un 'alîm' — 'inne/enne' haberi → ilahi (Allah)
    '8:17:21': 'ilahi',  # 'inna'llâhe semî'un 'alîm' — 'inne/enne' haberi → ilahi (Allah; morph ADJ ile 'semî''in sıfatı)
    # sure 8 blok 18-19
    '8:19:24': 'degil',  # 'ma'a'l-mu'minîn' — esmâ adı esmâ dışı göndergeyle → degil (iman edenler)
    # sure 8 blok 20-23
    # sure 8 blok 24-26
    # sure 8 blok 27-29
    # sure 8 blok 30-32
    '8:31:17': 'degil',  # 'esâtîru'l-evvelîn' — esmâ adı esmâ dışı göndergeyle → degil (öncekiler)
    # sure 8 blok 33-35
    '8:34:13': 'degil',  # 'evliyâ'ehû' — esmâ adı esmâ dışı göndergeyle → degil (Mescid'in velileri)
    '8:34:15': 'degil',  # 'evliyâ'uhû' — esmâ adı esmâ dışı göndergeyle → degil (Mescid'in velileri)
    # sure 8 blok 36-38
    '8:38:16': 'degil',  # 'sunnetu'l-evvelîn' — esmâ adı esmâ dışı göndergeyle → degil (öncekiler)
    # sure 8 blok 39-40
    '8:39:16': 'ilahi',  # 'fe-inna'llâhe bi-mâ ya'melûne basîr' — 'inne/enne' haberi → ilahi (Allah)
    '8:40:6': 'ilahi',  # 'fa'lemû enna'llâhe mevlâkum' — 'inne/enne' haberi → ilahi (Allah)
    # sure 8 blok 41-42
    '8:41:33': 'ilahi',  # 've'llâhu 'alâ kulli şey'in qadîr' — 've'llâhu X' kuralı → ilahi (Allah)
    '8:42:34': 'ilahi',  # 've inna'llâhe le-semî'un 'alîm' — 'inne/enne' haberi → ilahi (Allah)
    '8:42:35': 'ilahi',  # 've inna'llâhe le-semî'un 'alîm' — 'inne/enne' haberi → ilahi (Allah; morph ADJ ile 'semî''in sıfatı)
    # sure 8 blok 43-44
    '8:43:18': 'ilahi',  # 'innehû 'alîmun bi-zâti's-sudûr' — 'inne/enne' haberi → ilahi (Allah)
    # sure 8 blok 45-47
    '8:47:17': 'ilahi',  # 've'llâhu bi-mâ ya'melûne muhît' — 've'llâhu X' kuralı → ilahi (Allah)
    # sure 8 blok 48-49
    '8:49:17': 'ilahi',  # 'fe-inna'llâhe 'azîzun hakîm' — 'inne/enne' haberi → ilahi (Allah)
    '8:49:18': 'ilahi',  # 'fe-inna'llâhe 'azîzun hakîm' — 'inne/enne' haberi → ilahi (Allah; morph ADJ ile ''azîz'in sıfatı)
    # sure 8 blok 50-52
    '8:52:15': 'ilahi',  # 'inna'llâhe qaviyyun şedîdu'l-'iqâb' — 'inne/enne' haberi → ilahi (Allah)
    # sure 8 blok 53-54
    '8:53:17': 'ilahi',  # 've enna'llâhe semî'un 'alîm' — 'inne/enne' haberi → ilahi (Allah)
    '8:53:18': 'ilahi',  # 've enna'llâhe semî'un 'alîm' — 'inne/enne' haberi → ilahi (Allah; morph ADJ ile 'semî''in sıfatı)
    # sure 8 blok 55-58
    # sure 8 blok 59-60
    # sure 8 blok 61-63
    '8:61:11': 'ilahi',  # 'innehû huve's-semî'u'l-'alîm' — 'inne/enne' haberi → ilahi (Allah)
    '8:61:12': 'ilahi',  # 'innehû huve's-semî'u'l-'alîm' — 'inne/enne' haberi → ilahi (Allah; morph ADJ ile 'semî''in sıfatı)
    '8:62:12': 'degil',  # 've bi'l-mu'minîn' — esmâ adı esmâ dışı göndergeyle → degil (iman edenler)
    '8:63:19': 'ilahi',  # 'innehû 'azîzun hakîm' — 'inne/enne' haberi → ilahi (Allah)
    '8:63:20': 'ilahi',  # 'innehû 'azîzun hakîm' — 'inne/enne' haberi → ilahi (Allah; morph ADJ ile ''azîz'in sıfatı)
    # sure 8 blok 64-66
    '8:64:8': 'degil',  # 'mine'l-mu'minîn' — esmâ adı esmâ dışı göndergeyle → degil (iman edenler)
    '8:65:4': 'degil',  # 'harridi'l-mu'minîne' — esmâ adı esmâ dışı göndergeyle → degil (iman edenler)
    # sure 8 blok 67-69
    '8:67:17': 'degil',  # 'l-âxirate' — esmâ adı esmâ dışı göndergeyle → degil (âhiret)
    '8:67:19': 'ilahi',  # 've'llâhu 'azîzun hakîm' — 've'llâhu X' kuralı → ilahi (Allah)
    '8:67:20': 'ilahi',  # 've'llâhu 'azîzun hakîm' — 've'llâhu X' kuralı → ilahi (Allah; morph ADJ ile ''azîz'in sıfatı)
    '8:69:10': 'ilahi',  # 'inna'llâhe ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Allah)
    '8:69:11': 'ilahi',  # 'inna'llâhe ğafûrun rahîm' — 'inne/enne' haberi → ilahi (Allah; morph ADJ ile 'ğafûr'un sıfatı)
    # sure 8 blok 70-71
    '8:70:23': 'ilahi',  # 've'llâhu ğafûrun rahîm' — 've'llâhu X' kuralı → ilahi (Allah)
    '8:70:24': 'ilahi',  # 've'llâhu ğafûrun rahîm' — 've'llâhu X' kuralı → ilahi (Allah; morph ADJ ile 'ğafûr'un sıfatı)
    '8:71:12': 'ilahi',  # 've'llâhu 'alîmun hakîm' — 've'llâhu X' kuralı → ilahi (Allah)
    '8:71:13': 'ilahi',  # 've'llâhu 'alîmun hakîm' — 've'llâhu X' kuralı → ilahi (Allah; morph ADJ ile ''alîm'in sıfatı)
    # sure 8 blok 72-73
    '8:72:16': 'degil',  # 'ba'duhum evliyâ'u ba'din' — esmâ adı esmâ dışı göndergeyle → degil (iman edenlerin velileri)
    '8:72:45': 'ilahi',  # 've'llâhu bi-mâ ta'melûne basîr' — 've'llâhu X' kuralı → ilahi (Allah)
    '8:73:4': 'degil',  # 'ba'duhum evliyâ'u ba'din' — esmâ adı esmâ dışı göndergeyle → degil (inkâr edenlerin velileri)
    '8:73:13': 'degil',  # 've fesâdun kebîr' — esmâ adı esmâ dışı göndergeyle → degil (bozgunun sıfatı)
    # sure 8 blok 74-75
    '8:74:13': 'degil',  # 'ulâ'ike humu'l-mu'minûne' — esmâ adı esmâ dışı göndergeyle → degil (iman edenler)
    '8:74:18': 'degil',  # 've rizqun kerîm' — esmâ adı esmâ dışı göndergeyle → degil (rızkın sıfatı)
    '8:75:22': 'ilahi',  # 'inna'llâhe bi-kulli şey'in 'alîm' — 'inne/enne' haberi → ilahi (Allah)
    # geriye dönük tur — sûre 1 ve 9-32 (804 token; ön-kayıt §4.2 doğrulama kümesi, §8.6; kaynak yamalar/esma_dogrulama/)
    # sure 1 (geriye dönük)
    '1:1:3':     'ilahi', # lafzın sıfatı → ilahi
    '1:1:4':     'ilahi', # lafzın sıfatı → ilahi
    '1:3:1':     'ilahi', # lafzın sıfatı → ilahi — 1:2 lafzının sıfat dizisi
    '1:3:2':     'ilahi', # lafzın sıfatı → ilahi — 1:2 lafzının sıfat dizisi
    # sure 9 (geriye dönük)
    '9:4:13':    'degil', # olumsuz nekre ehad → degil
    '9:5:25':    'ilahi', # 'inne/enne' haberi → ilahi
    '9:5:26':    'ilahi', # 'inne/enne' haberi → ilahi
    '9:6:2':     'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '9:10:4':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '9:13:11':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '9:13:20':   'degil', # çoğul insan göndergeli → degil
    '9:14:11':   'degil', # çoğul insan göndergeli → degil
    '9:15:10':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:15:11':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:16:19':   'degil', # çoğul insan göndergeli → degil
    '9:16:22':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:18:9':    'degil', # 'fi'l-âxira' emsali → degil
    '9:19:11':   'degil', # 'fi'l-âxira' emsali → degil
    '9:23:8':    'degil', # çoğul insan göndergeli → degil
    '9:26:8':    'degil', # çoğul insan göndergeli → degil
    '9:27:11':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:27:12':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:28:26':   'ilahi', # 'inne/enne' haberi → ilahi
    '9:28:27':   'ilahi', # 'inne/enne' haberi → ilahi
    '9:29:8':    'degil', # 'fi'l-âxira' emsali → degil
    '9:32:4':    'degil', # esmâ adı esmâ dışı göndergeyle → degil — Allah'ın nuru, izafet (61:8 emsali)
    '9:32:12':   'degil', # esmâ adı esmâ dışı göndergeyle → degil — Allah'ın nuru, izafet (61:8 emsali)
    '9:38:20':   'degil', # 'fi'l-âxira' emsali → degil
    '9:38:26':   'degil', # 'fi'l-âxira' emsali → degil
    '9:39:16':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:40:42':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:40:43':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:42:4':    'degil', # esmâ adı esmâ dışı göndergeyle → degil — yakın kazanç
    '9:44:7':    'degil', # 'fi'l-âxira' emsali → degil
    '9:44:13':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:45:8':    'degil', # 'fi'l-âxira' emsali → degil
    '9:47:16':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:51:10':   'ilahi', # lafzın haberi → ilahi — 'huve mevlânâ'
    '9:51:14':   'degil', # çoğul insan göndergeli → degil
    '9:60:21':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:60:22':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:61:15':   'degil', # çoğul insan göndergeli → degil
    '9:62:12':   'degil', # çoğul insan göndergeli → degil
    '9:69:29':   'degil', # 'fi'l-âxira' emsali → degil
    '9:71:1':    'degil', # çoğul insan göndergeli → degil
    '9:71:4':    'degil', # çoğul insan göndergeli → degil
    '9:71:23':   'ilahi', # 'inne/enne' haberi → ilahi
    '9:71:24':   'ilahi', # 'inne/enne' haberi → ilahi
    '9:72:3':    'degil', # çoğul insan göndergeli → degil
    '9:74:38':   'degil', # 'fi'l-âxira' emsali → degil
    '9:74:44':   'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası (2:107 emsali)
    '9:74:46':   'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası (2:107 emsali)
    '9:79:5':    'degil', # çoğul insan göndergeli → degil
    '9:83:21':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '9:84:4':    'degil', # olumsuz nekre ehad → degil
    '9:91:25':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:91:26':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:93:7':    'degil', # çoğul insan göndergeli → degil
    '9:94:24':   'ilahi', # bağımsız ad, göndergesi Allah → ilahi — ''âlimi'l-ğaybi ve'ş-şehâde'
    '9:97:15':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:97:16':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:98:15':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:98:16':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:99:7':    'degil', # 'fi'l-âxira' emsali → degil
    '9:99:26':   'ilahi', # 'inne/enne' haberi → ilahi
    '9:99:27':   'ilahi', # 'inne/enne' haberi → ilahi
    '9:100:2':   'degil', # çoğul insan göndergeli → degil
    '9:100:5':   'degil', # çoğul insan göndergeli → degil
    '9:102:16':  'ilahi', # 'inne/enne' haberi → ilahi
    '9:102:17':  'ilahi', # 'inne/enne' haberi → ilahi
    '9:103:15':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:103:16':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:104:15':  'ilahi', # 'inne/enne' haberi → ilahi
    '9:104:16':  'ilahi', # 'inne/enne' haberi → ilahi
    '9:105:7':   'degil', # çoğul insan göndergeli → degil
    '9:105:10':  'ilahi', # bağımsız ad, göndergesi Allah → ilahi — ''âlimi'l-ğaybi ve'ş-şehâde'
    '9:106:11':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:106:12':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:107:8':   'degil', # çoğul insan göndergeli → degil
    '9:108:10':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '9:110:14':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:110:15':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '9:111:5':   'degil', # çoğul insan göndergeli → degil
    '9:112:16':  'degil', # çoğul insan göndergeli → degil
    '9:114:22':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — İbrâhîm
    '9:115:18':  'ilahi', # 'inne/enne' haberi → ilahi
    '9:116:15':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası (2:107 emsali)
    '9:116:17':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası (2:107 emsali)
    '9:117:7':   'degil', # çoğul insan göndergeli → degil
    '9:117:26':  'ilahi', # 'inne/enne' haberi → ilahi — zamir; gönderge 'tâbe'nin faili lafız
    '9:117:27':  'ilahi', # 'inne/enne' haberi → ilahi — zamir; gönderge 'tâbe'nin faili lafız
    '9:118:30':  'ilahi', # 'inne/enne' haberi → ilahi
    '9:118:31':  'ilahi', # 'inne/enne' haberi → ilahi
    '9:122:3':   'degil', # çoğul insan göndergeli → degil
    '9:127:12':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '9:128:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil — elçinin nitelikleri
    '9:128:12':  'degil', # çoğul insan göndergeli → degil
    '9:128:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — elçinin nitelikleri
    '9:128:14':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — elçinin nitelikleri
    # sure 10 (geriye dönük)
    '10:1:5':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:2:26':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:5:7':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:10:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:10:8':   'degil', # 'fi'l-âxira' emsali → degil
    '10:22:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:22:41':  'degil', # çoğul insan göndergeli → degil
    '10:25:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:29:3':   'ilahi', # 'kefâ bi'llâhi X' temyizi → ilahi
    '10:30:10':  'ilahi', # lafzın sıfatı → ilahi — 'ila'llâhi mevlâhumu'l-haqq'
    '10:31:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:31:19':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:36:15':  'ilahi', # 'inne/enne' haberi → ilahi
    '10:46:12':  'ilahi', # lafzın haberi → ilahi — 'summe'llâhu şehîdun'
    '10:57:14':  'degil', # çoğul insan göndergeli → degil
    '10:61:42':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:62:3':   'degil', # çoğul insan göndergeli → degil
    '10:64:7':   'degil', # 'fi'l-âxira' emsali → degil
    '10:65:9':   'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '10:65:10':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '10:68:7':   'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '10:76:10':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:78:16':  'degil', # çoğul insan göndergeli → degil
    '10:79:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '10:87:16':  'degil', # çoğul insan göndergeli → degil
    '10:99:15':  'degil', # çoğul insan göndergeli → degil
    '10:103:10': 'degil', # çoğul insan göndergeli → degil
    '10:104:26': 'degil', # çoğul insan göndergeli → degil
    '10:107:23': 'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '10:107:24': 'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '10:108:22': 'degil', # esmâ adı esmâ dışı göndergeyle → degil
    # sure 11 (geriye dönük)
    '11:1:9':    'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 'min ledun hakîmin xabîr'
    '11:1:10':   'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 'min ledun hakîmin xabîr'
    '11:3:25':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:4:8':    'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '11:5:17':   'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:6:16':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:7:31':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:11:10':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:12:27':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '11:16:6':   'degil', # 'fi'l-âxira' emsali → degil
    '11:19:9':   'degil', # 'fi'l-âxira' emsali → degil
    '11:20:14':  'degil', # çoğul insan göndergeli → degil
    '11:22:5':   'degil', # 'fi'l-âxira' emsali → degil
    '11:24:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:24:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:25:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:41:10':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:41:11':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:48:4':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:53:15':  'degil', # çoğul insan göndergeli → degil
    '11:57:21':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:59:11':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:61:26':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:61:27':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:64:17':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:66:17':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:66:18':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:69:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:69:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:73:13':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:73:14':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:75:3':   'degil', # esmâ adı esmâ dışı göndergeyle → degil — İbrâhîm
    '11:81:17':  'degil', # olumsuz nekre ehad → degil
    '11:81:29':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:84:26':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:86:7':   'degil', # çoğul insan göndergeli → degil
    '11:86:11':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:87:19':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — Şu'ayb'a söylenen
    '11:90:8':   'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:90:9':   'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:91:18':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:92:15':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:93:19':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — Şu'ayb'ın sözü: 'innî me'akum raqîb'
    '11:96:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '11:103:8':  'degil', # 'fi'l-âxira' emsali → degil
    '11:111:10': 'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:112:12': 'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '11:113:14': 'degil', # çoğul insan göndergeli → degil
    '11:120:17': 'degil', # çoğul insan göndergeli → degil
    # sure 12 (geriye dönük)
    '12:1:5':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:4:8':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:5:15':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:6:24':   'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:6:25':   'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:8:15':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:17:14':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:19:14':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '12:30:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:30:18':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:31:32':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:34:9':   'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:34:10':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:36:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:37:24':  'degil', # 'fi'l-âxira' emsali → degil
    '12:39:9':   'ilahi', # lafzın sıfatı → ilahi
    '12:41:4':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:43:2':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:44:8':   'degil', # çoğul insan göndergeli → degil
    '12:50:2':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:50:22':  'ilahi', # 'inne/enne' haberi → ilahi — inne rabbî … 'alîm
    '12:51:19':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:53:14':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:53:15':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:54:2':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:55:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:55:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:57:2':   'degil', # 'fi'l-âxira' emsali → degil
    '12:66:24':  'ilahi', # lafzın haberi → ilahi — 'Allâhu 'alâ mâ neqûlu vekîl'
    '12:72:4':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:76:20':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:76:33':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — 'fevqa kulli zî 'ilmin 'alîm' — nekre, gönderge genel; ONAYA AÇIK
    '12:78:3':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:78:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:78:10':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:80:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:83:17':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:83:18':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:88:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:93:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:96:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '12:98:8':   'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:98:9':   'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:100:40': 'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:100:45': 'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:100:46': 'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi 'rabb' ya da Allah'a dönen zamir
    '12:101:14': 'ilahi', # lafzın haberi → ilahi — 'ente veliyyî' — hitap zamiri, gönderge 'fâtıra's-semâvâti ve'l-ard'
    '12:101:17': 'degil', # 'fi'l-âxira' emsali → degil
    '12:103:6':  'degil', # çoğul insan göndergeli → degil
    '12:109:24': 'degil', # 'fi'l-âxira' emsali → degil
    # sure 13 (geriye dönük)
    '13:7:15':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '13:9:1':    'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 13:8 lafzının ad dizisi (64:18 emsali)
    '13:9:4':    'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 13:8 lafzının ad dizisi (64:18 emsali)
    '13:16:12':  'degil', # çoğul insan göndergeli → degil
    '13:16:23':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '13:16:28':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '13:16:40':  'ilahi', # lafzın haberi → ilahi
    '13:16:45':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '13:24:1':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '13:26:14':  'degil', # 'fi'l-âxira' emsali → degil
    '13:30:17':  'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '13:31:40':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '13:33:22':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '13:33:39':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — 'fe-mâ lehû min hâd' emsali
    '13:34:7':   'degil', # 'fi'l-âxira' emsali → degil
    '13:37:17':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '13:43:9':   'ilahi', # 'kefâ bi'llâhi X' temyizi → ilahi
    # sure 14 (geriye dönük)
    '14:1:10':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '14:1:15':   'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 'sırâti'l-'azîzi'l-hamîd'
    '14:1:16':   'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 'sırâti'l-'azîzi'l-hamîd'
    '14:3:6':    'degil', # 'fi'l-âxira' emsali → degil
    '14:4:18':   'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '14:4:19':   'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '14:5:11':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '14:5:21':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '14:8:12':   'ilahi', # 'inne/enne' haberi → ilahi
    '14:8:13':   'ilahi', # 'inne/enne' haberi → ilahi
    '14:10:33':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '14:11:29':  'degil', # çoğul insan göndergeli → degil
    '14:15:4':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '14:20:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '14:23:17':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '14:27:11':  'degil', # 'fi'l-âxira' emsali → degil
    '14:36:14':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi hitap zamiri / 'rabb'
    '14:36:15':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi hitap zamiri / 'rabb'
    '14:39:12':  'ilahi', # 'inne/enne' haberi → ilahi — 'inne' ismi hitap zamiri / 'rabb'
    '14:41:5':   'degil', # çoğul insan göndergeli → degil
    '14:44:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '14:47:9':   'ilahi', # 'inne/enne' haberi → ilahi
    '14:48:10':  'ilahi', # lafzın sıfatı → ilahi
    # sure 15 (geriye dönük)
    '15:1:6':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '15:10:7':   'degil', # çoğul insan göndergeli → degil
    '15:13:7':   'degil', # çoğul insan göndergeli → degil
    '15:18:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '15:23:6':   'ilahi', # lafzın haberi → ilahi — 'nahnu'l-vârisûn' — azamet çoğulu, konuşan Allah (56:59 emsali; sınır vakası)
    '15:25:6':   'ilahi', # 'inne/enne' haberi → ilahi
    '15:25:7':   'ilahi', # 'inne/enne' haberi → ilahi
    '15:28:6':   'ilahi', # 'inne/enne' haberi → ilahi
    '15:46:2':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '15:49:5':   'ilahi', # 'inne/enne' haberi → ilahi
    '15:49:6':   'ilahi', # 'inne/enne' haberi → ilahi
    '15:52:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '15:53:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '15:65:11':  'degil', # olumsuz nekre ehad → degil
    '15:77:5':   'degil', # çoğul insan göndergeli → degil
    '15:79:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '15:86:4':   'ilahi', # 'inne/enne' haberi → ilahi
    '15:86:5':   'ilahi', # 'inne/enne' haberi → ilahi
    '15:88:15':  'degil', # çoğul insan göndergeli → degil
    '15:89:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    # sure 16 (geriye dönük)
    '16:4:8':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:7:13':   'ilahi', # 'inne/enne' haberi → ilahi
    '16:7:14':   'ilahi', # 'inne/enne' haberi → ilahi
    '16:18:9':   'ilahi', # 'inne/enne' haberi → ilahi
    '16:18:10':  'ilahi', # 'inne/enne' haberi → ilahi
    '16:21:3':   'degil', # çoğul insan göndergeli → degil
    '16:22:7':   'degil', # 'fi'l-âxira' emsali → degil
    '16:24:9':   'degil', # çoğul insan göndergeli → degil
    '16:28:16':  'ilahi', # 'inne/enne' haberi → ilahi
    '16:29:8':   'degil', # çoğul insan göndergeli → degil
    '16:30:16':  'degil', # 'fi'l-âxira' emsali → degil
    '16:32:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:35:32':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:41:14':  'degil', # 'fi'l-âxira' emsali → degil
    '16:47:7':   'ilahi', # 'inne/enne' haberi → ilahi
    '16:47:8':   'ilahi', # 'inne/enne' haberi → ilahi
    '16:58:3':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:60:4':   'degil', # 'fi'l-âxira' emsali → degil
    '16:60:11':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '16:60:12':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız
    '16:63:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:70:19':  'ilahi', # 'inne/enne' haberi → ilahi
    '16:70:20':  'ilahi', # 'inne/enne' haberi → ilahi
    '16:76:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:76:14':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:77:19':  'ilahi', # 'inne/enne' haberi → ilahi
    '16:82:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:84:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:89:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:89:12':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:97:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:103:16': 'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:107:7':  'degil', # 'fi'l-âxira' emsali → degil
    '16:109:5':  'degil', # 'fi'l-âxira' emsali → degil
    '16:110:17': 'ilahi', # 'inne/enne' haberi → ilahi
    '16:110:18': 'ilahi', # 'inne/enne' haberi → ilahi
    '16:115:21': 'ilahi', # 'inne/enne' haberi → ilahi
    '16:115:22': 'ilahi', # 'inne/enne' haberi → ilahi
    '16:119:18': 'ilahi', # 'inne/enne' haberi → ilahi
    '16:119:19': 'ilahi', # 'inne/enne' haberi → ilahi
    '16:121:1':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '16:122:7':  'degil', # 'fi'l-âxira' emsali → degil
    # sure 17 (geriye dönük)
    '17:1:20':   'ilahi', # 'inne/enne' haberi → ilahi — zamir; gönderge Allah
    '17:1:21':   'ilahi', # 'inne/enne' haberi → ilahi — zamir; gönderge Allah
    '17:2:12':   'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    '17:3:9':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:4:13':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:5:4':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:7:11':   'degil', # 'fi'l-âxira' emsali → degil
    '17:7:18':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:9:9':    'degil', # çoğul insan göndergeli → degil
    '17:9:16':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:10:5':   'degil', # 'fi'l-âxira' emsali → degil
    '17:14:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:17:12':  'ilahi', # 'kefâ bi'llâhi X' temyizi → ilahi — 'kefâ bi-rabbike' — 'rabb' ile
    '17:17:13':  'ilahi', # 'kefâ bi'llâhi X' temyizi → ilahi — 'kefâ bi-rabbike' — 'rabb' ile
    '17:19:3':   'degil', # 'fi'l-âxira' emsali → degil
    '17:19:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:21:7':   'degil', # 'fi'l-âxira' emsali → degil
    '17:23:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:23:25':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:25:12':  'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '17:30:11':  'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '17:30:12':  'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '17:31:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:33:14':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:43:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:44:20':  'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '17:44:21':  'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '17:45:10':  'degil', # 'fi'l-âxira' emsali → degil
    '17:51:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:51:25':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:53:16':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:54:14':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:59:10':  'degil', # çoğul insan göndergeli → degil
    '17:60:25':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:65:9':   'ilahi', # 'kefâ bi'llâhi X' temyizi → ilahi — 'kefâ bi-rabbike' — 'rabb' ile
    '17:66:14':  'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '17:67:14':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:68:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:68:15':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    '17:70:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:72:8':   'degil', # 'fi'l-âxira' emsali → degil
    '17:75:12':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    '17:80:14':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:82:8':   'degil', # çoğul insan göndergeli → degil
    '17:86:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    '17:87:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '17:96:4':   'ilahi', # 'kefâ bi'llâhi X' temyizi → ilahi
    '17:96:10':  'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '17:96:11':  'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '17:97:11':  'degil', # çoğul insan göndergeli → degil
    '17:104:11': 'degil', # 'fi'l-âxira' emsali → degil
    '17:110:6':  'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '17:111:17': 'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    # sure 18 (geriye dönük)
    '18:2:8':    'degil', # çoğul insan göndergeli → degil
    '18:17:33':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    '18:19:22':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '18:19:38':  'degil', # olumsuz nekre ehad → degil
    '18:22:28':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '18:22:33':  'degil', # olumsuz nekre ehad → degil
    '18:26:18':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    '18:26:23':  'degil', # olumsuz nekre ehad → degil
    '18:32:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '18:38:8':   'degil', # olumsuz nekre ehad → degil
    '18:42:19':  'degil', # olumsuz nekre ehad → degil
    '18:45:23':  'ilahi', # ''ve kâna'llâhu X' lafzın haberi → ilahi
    '18:47:11':  'degil', # olumsuz nekre ehad → degil
    '18:48:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '18:49:27':  'degil', # olumsuz nekre ehad → degil
    '18:50:18':  'degil', # çoğul insan göndergeli → degil
    '18:55:15':  'degil', # çoğul insan göndergeli → degil
    '18:58:2':   'ilahi', # lafzın haberi → ilahi — 've rabbuke'l-ğafûru'
    '18:79:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '18:80:5':   'degil', # çoğul insan göndergeli → degil
    '18:102:9':  'degil', # çoğul insan göndergeli → degil
    '18:110:24': 'degil', # olumsuz nekre ehad → degil
    # sure 19 (geriye dönük)
    '19:5:13':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:14:1':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:14:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:15:1':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:15:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:18:4':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:26:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:26:13':  'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:31:11':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:32:1':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:32:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:33:1':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:33:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:38:11':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:44:8':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:45:8':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:45:11':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:47:2':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:50:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:57:3':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:58:26':  'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:61:5':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:62:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:66:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '19:69:9':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:75:8':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:78:6':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:85:5':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:87:8':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:88:3':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:91:3':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:92:3':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:93:9':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:96:8':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '19:98:10':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    # sure 20 (geriye dönük)
    '20:5:1':    'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '20:21:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '20:35:4':   'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '20:47:17':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '20:51:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '20:65:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '20:71:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '20:75:3':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '20:82:2':   'ilahi', # 'inne/enne' haberi → ilahi
    '20:90:13':  'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '20:108:9':  'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '20:109:9':  'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '20:111:3':  'ilahi', # bağımsız ad göndergesi Allah → ilahi
    '20:111:4':  'ilahi', # bağımsız ad göndergesi Allah → ilahi — el-hayy'ın sıfatı
    '20:112:6':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '20:114:3':  'ilahi', # lafzın sıfatı → ilahi — fe-te'âla'llâhu'l-meliku'l-haqq
    '20:125:8':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '20:127:10': 'degil', # 'fi'l-âxira' emsali → degil
    '20:133:13': 'degil', # esmâ adı esmâ dışı göndergeyle → degil
    # sure 21 (geriye dönük)
    '21:4:9':    'ilahi', # lafzın haberi → ilahi — zamir; gönderge rabb
    '21:4:10':   'ilahi', # lafzın haberi → ilahi — zamir; gönderge rabb
    '21:5:14':   'degil', # çoğul insan göndergeli → degil
    '21:26:3':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '21:30:16':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '21:36:15':  'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '21:42:7':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '21:51:9':   'ilahi', # lafzın haberi → ilahi — 'kunnâ … 'âlimîn' — azamet çoğulu, konuşan Allah (sınır vakası)
    '21:54:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '21:58:4':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '21:63:4':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '21:69:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '21:80:10':  'degil', # çoğul insan göndergeli → degil
    '21:81:14':  'ilahi', # lafzın haberi → ilahi — 'kunnâ … 'âlimîn' — azamet çoğulu, konuşan Allah (sınır vakası)
    '21:88:8':   'degil', # çoğul insan göndergeli → degil
    '21:89:11':  'ilahi', # lafzın haberi → ilahi — 'ente xayru'l-vârisîn' — hitap; çoğul tamlama (37:125 emsali; sınır vakası)
    '21:94:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '21:104:9':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '21:109:9':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '21:112:6':  'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    # sure 22 (geriye dönük)
    '22:6:13':   'ilahi', # 'inne/enne' haberi → ilahi
    '22:11:21':  'degil', # 'fi'l-âxira' emsali → degil
    '22:11:25':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '22:13:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '22:15:10':  'degil', # 'fi'l-âxira' emsali → degil
    '22:17:22':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:24:9':   'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 'sırâti'l-hamîd'
    '22:39:10':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:40:34':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:40:35':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:49:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '22:50:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '22:52:26':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '22:52:27':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '22:54:16':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:59:6':   'ilahi', # 'inne/enne' haberi → ilahi
    '22:59:7':   'ilahi', # 'inne/enne' haberi → ilahi
    '22:60:15':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:60:16':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:61:14':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:61:15':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:62:16':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:62:17':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:63:14':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:63:15':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:64:11':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:64:12':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:65:26':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:65:27':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:71:18':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    '22:74:8':   'ilahi', # 'inne/enne' haberi → ilahi
    '22:74:9':   'ilahi', # 'inne/enne' haberi → ilahi
    '22:75:10':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:75:11':  'ilahi', # 'inne/enne' haberi → ilahi
    '22:78:27':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '22:78:30':  'degil', # çoğul insan göndergeli → degil
    '22:78:40':  'ilahi', # lafzın haberi → ilahi — 'huve mevlâkum'
    '22:78:42':  'ilahi', # 'ni'me'nin övüleni → ilahi — 'fe-ni'me'l-mevlâ ve ni'me'n-nasîr' (3:173 emsali; kural adı onaya açık)
    '22:78:44':  'ilahi', # 'ni'me'nin övüleni → ilahi — 'fe-ni'me'l-mevlâ ve ni'me'n-nasîr' (3:173 emsali; kural adı onaya açık)
    # sure 23 (geriye dönük)
    '23:1:3':    'degil', # çoğul insan göndergeli → degil
    '23:10:3':   'degil', # çoğul insan göndergeli → degil
    '23:14:21':  'ilahi', # lafzın haberi → ilahi — 'fe-tebârake'llâhu ahsenu'l-xâliqîn' — çoğul tamlama (37:125 emsali; sınır vakası)
    '23:24:26':  'degil', # çoğul insan göndergeli → degil
    '23:33:9':   'degil', # 'fi'l-âxira' emsali → degil
    '23:38:12':  'degil', # çoğul insan göndergeli → degil
    '23:45:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '23:51:11':  'ilahi', # 'inne/enne' haberi → ilahi
    '23:68:10':  'degil', # çoğul insan göndergeli → degil
    '23:74:5':   'degil', # 'fi'l-âxira' emsali → degil
    '23:81:6':   'degil', # çoğul insan göndergeli → degil
    '23:83:12':  'degil', # çoğul insan göndergeli → degil
    '23:92:1':   'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 23:91 lafzının ad dizisi (64:18 emsali)
    '23:99:4':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '23:116:3':  'ilahi', # lafzın sıfatı → ilahi — fe-te'âla'llâhu'l-meliku'l-haqq
    '23:116:11': 'degil', # esmâ adı esmâ dışı göndergeyle → degil
    # sure 24 (geriye dönük)
    '24:2:21':   'degil', # 'fi'l-âxira' emsali → degil
    '24:2:26':   'degil', # çoğul insan göndergeli → degil
    '24:3:18':   'degil', # çoğul insan göndergeli → degil
    '24:4:8':    'degil', # çoğul insan göndergeli → degil
    '24:5:10':   'ilahi', # 'inne/enne' haberi → ilahi
    '24:5:11':   'ilahi', # 'inne/enne' haberi → ilahi
    '24:6:7':    'degil', # çoğul insan göndergeli → degil
    '24:6:11':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '24:10:8':   'ilahi', # 'inne/enne' haberi → ilahi
    '24:10:9':   'ilahi', # 'inne/enne' haberi → ilahi
    '24:12:5':   'degil', # çoğul insan göndergeli → degil
    '24:12:12':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '24:13:5':   'degil', # çoğul insan göndergeli → degil
    '24:13:9':   'degil', # çoğul insan göndergeli → degil
    '24:14:8':   'degil', # 'fi'l-âxira' emsali → degil
    '24:17:9':   'degil', # çoğul insan göndergeli → degil
    '24:18:6':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:18:7':   'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:19:15':  'degil', # 'fi'l-âxira' emsali → degil
    '24:20:8':   'ilahi', # 'inne/enne' haberi → ilahi
    '24:20:9':   'ilahi', # 'inne/enne' haberi → ilahi
    '24:21:25':  'degil', # olumsuz nekre ehad → degil
    '24:21:33':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:21:34':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:22:25':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:22:26':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:23:10':  'degil', # 'fi'l-âxira' emsali → degil
    '24:25:11':  'ilahi', # 'inne/enne' haberi → ilahi
    '24:26:16':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '24:28:5':   'degil', # olumsuz nekre ehad → degil
    '24:28:22':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:30:2':   'degil', # çoğul insan göndergeli → degil
    '24:30:13':  'ilahi', # 'inne/enne' haberi → ilahi
    '24:31:76':  'degil', # çoğul insan göndergeli → degil
    '24:32:16':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:32:17':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:33:47':  'ilahi', # 'inne/enne' haberi → ilahi
    '24:33:48':  'ilahi', # 'inne/enne' haberi → ilahi
    '24:35:2':   'ilahi', # lafzın haberi → ilahi — 'Allâhu nûru's-semâvâti ve'l-ard'
    '24:35:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '24:35:33':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '24:35:35':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '24:35:38':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '24:35:48':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:40:29':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '24:40:33':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '24:41:19':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:45:31':  'ilahi', # 'inne/enne' haberi → ilahi
    '24:47:15':  'degil', # çoğul insan göndergeli → degil
    '24:51:4':   'degil', # çoğul insan göndergeli → degil
    '24:53:15':  'ilahi', # 'inne/enne' haberi → ilahi
    '24:54:23':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '24:58:48':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:58:49':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:59:18':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:59:19':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:60:22':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:60:23':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '24:62:2':   'degil', # çoğul insan göndergeli → degil
    '24:62:38':  'ilahi', # 'inne/enne' haberi → ilahi
    '24:62:39':  'ilahi', # 'inne/enne' haberi → ilahi
    '24:64:22':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    # sure 25 (geriye dönük)
    '25:5:3':    'degil', # çoğul insan göndergeli → degil
    '25:6:11':   'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '25:6:12':   'ilahi', # 'inne/enne' haberi → ilahi — 'kâne' aracılı (alt sınıf)
    '25:18:12':  'degil', # çoğul insan göndergeli → degil
    '25:19:15':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '25:20:20':  'ilahi', # ''ve kâna'llâhu X' lafzın haberi → ilahi — 've kâne rabbuke' — 'rabb' ile
    '25:21:19':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '25:26:4':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '25:31:11':  'ilahi', # 'kefâ bi'llâhi X' temyizi → ilahi — 'kefâ bi-rabbike' / 'kefâ bihî'
    '25:43:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '25:52:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '25:54:12':  'ilahi', # ''ve kâna'llâhu X' lafzın haberi → ilahi — 've kâne rabbuke' — 'rabb' ile
    '25:58:3':   'ilahi', # bağımsız ad göndergesi Allah → ilahi
    '25:58:13':  'ilahi', # 'kefâ bi'llâhi X' temyizi → ilahi — 'kefâ bi-rabbike' / 'kefâ bihî'
    '25:59:14':  'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '25:59:17':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — 'fe's'el bihî xabîrâ' — nekre, gönderge tartışmalı; ONAYA AÇIK · TARTIŞMALI (karar defteri md. 13, 20b; 35:14:18 emsaliyle gerilim)
    '25:60:5':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '25:60:8':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '25:63:2':   'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '25:63:12':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '25:70:15':  'ilahi', # ''ve kâna'llâhu X' lafzın haberi → ilahi
    '25:70:16':  'ilahi', # ''ve kâna'llâhu X' lafzın haberi → ilahi
    '25:72:9':   'degil', # çoğul insan göndergeli → degil
    '25:75:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    # sure 26 (geriye dönük)
    '26:2:4':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:3:6':    'degil', # çoğul insan göndergeli → degil
    '26:5:6':    'ilahi', # bağımsız ad, göndergesi Allah (aday 1019) → ilahi
    '26:7:11':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:8:8':    'degil', # çoğul insan göndergeli → degil
    '26:9:4':    'ilahi', # 'inne/enne' haberi → ilahi
    '26:9:5':    'ilahi', # 'inne/enne' haberi → ilahi
    '26:26:5':   'degil', # çoğul insan göndergeli → degil
    '26:30:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:32:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:34:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:37:4':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:49:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:51:10':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:51:11':  'degil', # çoğul insan göndergeli → degil
    '26:58:3':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:67:8':   'degil', # çoğul insan göndergeli → degil
    '26:68:4':   'ilahi', # 'inne/enne' haberi → ilahi
    '26:68:5':   'ilahi', # 'inne/enne' haberi → ilahi
    '26:84:6':   'degil', # çoğul insan göndergeli → degil
    '26:85:3':   'degil', # çoğul insan göndergeli → degil
    '26:97:6':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:102:7':  'degil', # çoğul insan göndergeli → degil
    '26:103:8':  'degil', # çoğul insan göndergeli → degil
    '26:104:4':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:104:5':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:114:4':  'degil', # çoğul insan göndergeli → degil
    '26:115:5':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:118:9':  'degil', # çoğul insan göndergeli → degil
    '26:121:8':  'degil', # çoğul insan göndergeli → degil
    '26:122:4':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:122:5':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:130:4':  'degil', # çoğul insan göndergeli → degil
    '26:137:5':  'degil', # çoğul insan göndergeli → degil
    '26:139:10': 'degil', # çoğul insan göndergeli → degil
    '26:140:4':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:140:5':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:158:10': 'degil', # çoğul insan göndergeli → degil
    '26:159:4':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:159:5':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:174:8':  'degil', # çoğul insan göndergeli → degil
    '26:175:4':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:175:5':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:184:5':  'degil', # çoğul insan göndergeli → degil
    '26:190:8':  'degil', # çoğul insan göndergeli → degil
    '26:191:4':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:191:5':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:195:3':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '26:196:4':  'degil', # çoğul insan göndergeli → degil
    '26:197:7':  'degil', # çoğul insan göndergeli → degil
    '26:199:6':  'degil', # çoğul insan göndergeli → degil
    '26:215:6':  'degil', # çoğul insan göndergeli → degil
    '26:217:3':  'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 'tevekkel 'ale'l-'azîzi'r-rahîm'
    '26:217:4':  'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 'tevekkel 'ale'l-'azîzi'r-rahîm'
    '26:220:3':  'ilahi', # 'inne/enne' haberi → ilahi
    '26:220:4':  'ilahi', # 'inne/enne' haberi → ilahi
    # sure 27 (geriye dönük)
    '27:1:6':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:2:3':    'degil', # çoğul insan göndergeli → degil
    '27:3:7':    'degil', # 'fi'l-âxira' emsali → degil
    '27:4:5':    'degil', # 'fi'l-âxira' emsali → degil
    '27:5:8':    'degil', # 'fi'l-âxira' emsali → degil
    '27:6:6':    'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 'min ledun hakîmin 'alîm'
    '27:6:7':    'ilahi', # bağımsız ad, göndergesi Allah → ilahi — 'min ledun hakîmin 'alîm'
    '27:9:5':    'ilahi', # lafzın sıfatı → ilahi — ene'llâhu'l-'azîzu'l-hakîm
    '27:9:6':    'ilahi', # lafzın sıfatı → ilahi — ene'llâhu'l-'azîzu'l-hakîm
    '27:11:10':  'ilahi', # 'inne/enne' haberi → ilahi
    '27:11:11':  'ilahi', # 'inne/enne' haberi → ilahi
    '27:13:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:15:15':  'degil', # çoğul insan göndergeli → degil
    '27:16:18':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:21:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:29:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:30:7':   'ilahi', # lafzın sıfatı → ilahi
    '27:30:8':   'ilahi', # lafzın sıfatı → ilahi
    '27:34:3':   'degil', # çoğul insan göndergeli → degil
    '27:34:9':   'degil', # çoğul insan göndergeli → degil
    '27:39:15':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:40:37':  'ilahi', # 'inne/enne' haberi → ilahi
    '27:40:38':  'ilahi', # 'inne/enne' haberi → ilahi
    '27:49:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:59:4':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:63:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:66:5':   'degil', # 'fi'l-âxira' emsali → degil
    '27:68:12':  'degil', # çoğul insan göndergeli → degil
    '27:75:10':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:77:4':   'degil', # çoğul insan göndergeli → degil
    '27:78:7':   'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '27:78:8':   'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '27:79:7':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '27:88:16':  'ilahi', # 'inne/enne' haberi → ilahi
    # sure 28 (geriye dönük)
    '28:2:4':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '28:5:12':   'degil', # çoğul insan göndergeli → degil
    '28:10:17':  'degil', # çoğul insan göndergeli → degil
    '28:15:38':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '28:16:12':  'ilahi', # 'inne/enne' haberi → ilahi
    '28:16:13':  'ilahi', # 'inne/enne' haberi → ilahi
    '28:18:16':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '28:19:24':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '28:23:27':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '28:26:9':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '28:28:15':  'ilahi', # ''ve'llâhu X' kuralı → ilahi
    '28:36:17':  'degil', # çoğul insan göndergeli → degil
    '28:43:10':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '28:47:18':  'degil', # çoğul insan göndergeli → degil
    '28:55:11':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '28:58:17':  'ilahi', # lafzın haberi → ilahi — 'kunnâ nahnu'l-vârisîn' — azamet çoğulu (sınır vakası)
    '28:70:10':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '28:70:11':  'degil', # 'fi'l-âxira' emsali → degil
    '28:75:5':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '28:77:6':   'degil', # 'fi'l-âxira' emsali → degil
    '28:83:3':   'degil', # 'fi'l-âxira' emsali → degil
    '28:85:19':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    # sure 29 (geriye dönük)
    '29:5:11':   'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '29:5:12':   'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '29:6:8':    'ilahi', # 'inne/enne' haberi → ilahi
    '29:18:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '29:20:13':  'degil', # 'fi'l-âxira' emsali → degil
    '29:20:19':  'ilahi', # 'inne/enne' haberi → ilahi
    '29:22:15':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    '29:22:17':  'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    '29:26:11':  'ilahi', # 'inne/enne' haberi → ilahi
    '29:26:12':  'ilahi', # 'inne/enne' haberi → ilahi
    '29:27:16':  'degil', # 'fi'l-âxira' emsali → degil
    '29:28:12':  'degil', # olumsuz nekre ehad → degil
    '29:36:11':  'degil', # 'fi'l-âxira' emsali → degil
    '29:41:7':   'degil', # çoğul insan göndergeli → degil
    '29:42:11':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '29:42:12':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '29:43:8':   'degil', # çoğul insan göndergeli → degil
    '29:44:10':  'degil', # çoğul insan göndergeli → degil
    '29:50:16':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '29:52:6':   'ilahi', # 'kefâ bi'llâhi X' temyizi → ilahi
    '29:60:11':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '29:60:12':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '29:62:14':  'ilahi', # 'inne/enne' haberi → ilahi
    '29:64:10':  'degil', # 'fi'l-âxira' emsali → degil
    '29:65:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    # sure 30 (geriye dönük)
    '30:4:12':   'degil', # çoğul insan göndergeli → degil
    '30:5:7':    'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '30:5:8':    'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '30:7:2':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '30:7:8':    'degil', # 'fi'l-âxira' emsali → degil
    '30:16:7':   'degil', # 'fi'l-âxira' emsali → degil
    '30:19:2':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '30:19:8':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '30:22:13':  'degil', # çoğul insan göndergeli → degil
    '30:27:17':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '30:27:18':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '30:41:4':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '30:47:18':  'degil', # çoğul insan göndergeli → degil
    '30:50:19':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '30:53:3':   'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuz; muhatap elçi
    '30:54:23':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '30:54:24':  'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    # sure 31 (geriye dönük)
    '31:2:4':    'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '31:4:7':    'degil', # 'fi'l-âxira' emsali → degil
    '31:9:7':    'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '31:9:8':    'ilahi', # lafzın haberi → ilahi — zamir; gönderge lafız / rabb
    '31:10:27':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '31:11:14':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '31:12:17':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:12:18':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:16:23':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:16:24':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:23:13':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:26:9':   'ilahi', # 'inne/enne' haberi → ilahi
    '31:26:10':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:27:20':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:27:21':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:28:10':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:28:11':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:29:25':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:30:15':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:30:16':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:31:19':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '31:32:13':  'degil', # esmâ adı esmâ dışı göndergeyle → degil
    '31:34:26':  'ilahi', # 'inne/enne' haberi → ilahi
    '31:34:27':  'ilahi', # 'inne/enne' haberi → ilahi
    # sure 32 (geriye dönük)
    '32:4:20':   'degil', # esmâ adı esmâ dışı göndergeyle → degil — olumsuzlanan başkası
    '32:6:2':    'ilahi', # lafzın haberi → ilahi — 'zâlike 'âlimu'l-ğaybi …' — işaret adının haberi, gönderge Allah
    '32:6:5':    'ilahi', # lafzın haberi → ilahi — 'zâlike 'âlimu'l-ğaybi …' — işaret adının haberi, gönderge Allah
    '32:6:6':    'ilahi', # lafzın haberi → ilahi — 'zâlike 'âlimu'l-ğaybi …' — işaret adının haberi, gönderge Allah
    '32:18:3':   'degil', # esmâ adı esmâ dışı göndergeyle → degil
    # okuma döneminden eksik kalan 6 karar (2026-12-04; tam okuma sonu taramasında bulundu, emsalle)
    '4:17:19':   'ilahi',  # 've kâna'llâhu 'alîmen hakîmâ' — 've kâna'llâhu X' lafzın haberi → ilahi
    '4:17:20':   'ilahi',  # aynı terkip — 've kâna'llâhu X' lafzın haberi → ilahi
    '4:39:15':   'ilahi',  # 've kâna'llâhu bihim 'alîmâ' — 've kâna'llâhu X' lafzın haberi → ilahi
    '4:109:18':  'degil',  # 'em men yekûnu 'aleyhim vekîlâ' — esmâ adı esmâ dışı göndergeyle → degil (Allah dışı vekil sorusu)
    '8:40:8':    'ilahi',  # 'ni'me'l-mevlâ' — 'ni'me'nin övüleni → ilahi (3:173 emsali)
    '8:40:10':   'ilahi',  # 've ni'me'n-nasîr' — 'ni'me'nin övüleni → ilahi (3:173 emsali)
}
