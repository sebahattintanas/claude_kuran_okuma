# -*- coding: utf-8 -*-
"""aday_ekle_8_enfal.py — sûre 8 (Enfâl) adayları (AX_enfal) ve okuma bağları (AS_enfal).

BLOK BAŞI KAYIT: her blok sonunda bu dosyaya o bloğun adayları ve bağları EKLENİR ve betik
yeniden koşulur. Set bütünüyle yeniden yazılır (idempotent): iki kez koşmak çift kayıt üretmez.
Numaralar havuzun sonundan devam eder (1043'ten); betik sıranın kopmadığını doğrular.
"""
import json

ENFAL = [
]

BAGLAR = {"AS_enfal": [
 # blok 1-4
 {'bag': '58:13 → 8:1', 'kural': "okuma — harekesiz 've atî'û'llâhe ve rasûlehû'; sayım 'say 8:1 13-15'; en uzun ortak lemma dizisi 'etâ'a allâh rasûl' (dizi 8 1 13 15)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '22:35 → 8:2', 'kural': "okuma — harekesiz 'izâ zukira'llâhu vecilet qulûbuhum'; sayım 'say 8:2 3-8'; en uzun ortak lemma dizisi 'ellezî izâ zekera allâh vecilet qalb' (dizi 8 2 3 8)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '22:35 → 8:3', 'kural': "okuma — harekesiz 've mimmâ razaqnâhum yunfiqûn'; sayım 'say 8:3 4-6'; en uzun ortak lemma dizisi 'salâ mimmâ razaqa enfeqa' (dizi 8 3 3 6)", 'not': 'kalıp eşi (sayım).'},
 # blok 5-8
 {'bag': '42:24 → 8:7', 'kural': "okuma — harekesiz 'l-haqqa bi-kelimâtihî'; sayım 'say 8:7 19-20'; en uzun ortak lemma dizisi 'yuhiqqa haqq kelime' (dizi 8 7 18 20)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:82 → 8:7', 'kural': "okuma — harekesiz 'l-haqqa bi-kelimâtihî'; sayım 'say 8:7 19-20'", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:82 → 8:8', 'kural': "okuma — harekesiz 've lev kerihe'l-mucrimûn'; sayım 'say 8:8 5-7'; en uzun ortak lemma dizisi 'lev kerihe mucrim' (dizi 8 8 5 7)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '42:24 → 8:8', 'kural': "okuma — lemma dizisi eşi 'dizi 8 8 1 2'; en uzun ortak lemma dizisi 'yuhiqqa haqq' (dizi 8 8 1 2)", 'not': 'lemma dizisi eşi (sayım).'},
 # blok 9-11
 {'bag': '3:126 → 8:10', 'kural': "okuma — ölçüm xref 3:126; harekesiz 've me'n-nasru illâ min 'indi'llâhi'; sayım 'say 8:10 9-14'; en uzun ortak lemma dizisi 'mâ nasr illâ min 'ind allâh' (dizi 8 10 9 14)", 'not': 'kalıp eşi (sayım).'},
 # blok 12-14
 {'bag': '59:4 → 8:13', 'kural': "okuma — ölçüm xref 59:4; harekesiz 'zâlike bi-ennehum şâqqu'llâhe ve rasûlehû ve men'; sayım 'say 8:13 1-6'; en uzun ortak lemma dizisi 'zâ enne şâqqu allâh rasûl men şâqqu allâh' (dizi 8 13 1 8)", 'not': 'kalıp eşi (sayım).'},
 # blok 15-17
 {'bag': '3:112 → 8:16', 'kural': "okuma — ölçüm xref 3:112; harekesiz 'bi-ğadabin mina'llâhi'; sayım 'say 8:16 14-16'; en uzun ortak lemma dizisi 'bâ'e ğadab min allâh' (dizi 8 16 13 16)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '3:162 → 8:16', 'kural': "okuma — ölçüm xref 3:162; harekesiz 'mina'llâhi ve me'vâhu cehennemu ve bi'se'l-masîr'; sayım 'say 8:16 15-20'; en uzun ortak lemma dizisi 'min allâh me'vâ cehennem bi'se masîr' (dizi 8 16 15 20)", 'not': 'kalıp eşi (sayım).'},
 # blok 18-19
 # blok 20-23
 {'bag': '3:32 → 8:20', 'kural': "okuma — ölçüm xref 3:32; harekesiz 'atî'û'llâhe'; sayım 'say 8:20 4-5'; en uzun ortak lemma dizisi 'etâ'a allâh rasûl' (dizi 8 20 4 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '4:59 → 8:20', 'kural': "okuma — ölçüm xref 4:59; harekesiz 'yâ eyyuhe'llezîne âmenû atî'û'llâhe'; sayım 'say 8:20 1-5'; en uzun ortak lemma dizisi 'eyy ellezî âmene etâ'a allâh' (dizi 8 20 1 5)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '47:33 → 8:20', 'kural': "okuma — ölçüm xref 47:33; harekesiz 'yâ eyyuhe'llezîne âmenû atî'û'llâhe'; sayım 'say 8:20 1-5'; en uzun ortak lemma dizisi 'eyy ellezî âmene etâ'a allâh' (dizi 8 20 1 5)", 'not': 'kalıp eşi (sayım).'},
 # blok 24-26
 # blok 27-29
 {'bag': '64:15 → 8:28', 'kural': "okuma — ölçüm xref 64:15 (esit2 BENZER); harekesiz 'emvâlukum ve evlâdukum fitnetun'; sayım 'say 8:28 3-5'; en uzun ortak lemma dizisi 'mâl veled fitne' (dizi 8 28 3 5)", 'not': "kalıp eşi (sayım); 64:15 ayrıca 'dizi 8 28 7 10' listesinde (9:22 bağında)."},
 {'bag': '9:22 → 8:28', 'kural': "okuma — ölçüm xref 9:22; harekesiz 'llâhe 'indehû ecrun 'azîm'; sayım 'say 8:28 7-10'; en uzun ortak lemma dizisi 'allâh 'ind ecr 'azîm' (dizi 8 28 7 10)", 'not': 'kalıp eşi (sayım).'},
 # blok 30-32
 {'bag': '3:54 → 8:30', 'kural': "okuma — ölçüm xref 3:54; harekesiz 've'llâhu xayru'l-mâkirîn'; sayım 'say 8:30 14-16'; en uzun ortak lemma dizisi 'mekera mekera allâh allâh xayr mâkir' (dizi 8 30 11 16)", 'not': 'kalıp eşi (sayım).'},
 # blok 33-35
 {'bag': '5:2 → 8:34', 'kural': "okuma — ölçüm xref 5:2; harekesiz ''ani'l-mescidi'l-harâmi'; sayım 'say 8:34 8-10'; en uzun ortak lemma dizisi 'sadde 'an mescid harâm' (dizi 8 34 7 10)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '48:25 → 8:34', 'kural': "okuma — ölçüm xref 48:25; harekesiz ''ani'l-mescidi'l-harâmi'; sayım 'say 8:34 8-10'; en uzun ortak lemma dizisi 'sadde 'an mescid harâm' (dizi 8 34 7 10)", 'not': 'kalıp eşi (sayım).'},
 # blok 36-38
 # blok 39-40
 {'bag': '2:193 → 8:39', 'kural': "okuma — ölçüm xref 2:193; harekesiz 've qâtilûhum hattâ lâ tekûne fitnetun ve yekûne'd-dînu'; sayım 'say 8:39 1-7'; en uzun ortak lemma dizisi 'qâtele hattâ lâ kâne fitne kâne dîn' (dizi 8 39 1 7)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '22:78 → 8:40', 'kural': "okuma — ölçüm xref 22:78; harekesiz ''l-mevlâ ve ni'me'n-nasîr'; sayım 'say 8:40 8-10'; en uzun ortak lemma dizisi 'mevlâ ni'me mevlâ ni'me nasîr' (dizi 8 40 6 10)", 'not': "kalıp eşi (sayım); lemma dizisi 'dizi 8 40 6 10' emsali buluyor, harekesiz 'say 8:40 6-10' korpusta 1 (önek farkı)."},
 # blok 41-42
 {'bag': '59:7 → 8:41', 'kural': "okuma — ölçüm xref 59:7; harekesiz 've li'r-rasûli ve li-zi'l-qurbâ ve'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli'; sayım 'say 8:41 9-15'; en uzun ortak lemma dizisi 'rasûl zû qurbâ yetîm miskîn ibn sebîl' (dizi 8 41 9 15)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:177 → 8:41', 'kural': "okuma — ölçüm xref 2:177; harekesiz 'l-qurbâ ve'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli'; sayım 'say 8:41 11-15'; en uzun ortak lemma dizisi 'zû qurbâ yetîm miskîn ibn sebîl' (dizi 8 41 10 15)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:215 → 8:41', 'kural': "okuma — ölçüm xref 2:215; harekesiz 've'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli'; sayım 'say 8:41 12-15'; en uzun ortak lemma dizisi 'yetîm miskîn ibn sebîl' (dizi 8 41 12 15)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '3:166 → 8:41', 'kural': "okuma — ölçüm xref 3:166; harekesiz 'yevme'l-teqa'l-cem'âni'; sayım 'say 8:41 26-28'; en uzun ortak lemma dizisi 'yevm iltaqâ cem'' (dizi 8 41 26 28)", 'not': 'kalıp eşi (sayım).'},
 # blok 43-44
 {'bag': '3:152 → 8:43', 'kural': "okuma — ölçüm xref 3:152; harekesiz 'fi'l-emri'; sayım 'say 8:43 12-13'; en uzun ortak lemma dizisi 'feşil tenâza'u fî emr' (dizi 8 43 10 13; 'feşil' ve 'tenâza'u' morph LEM ham biçim)", 'not': 'kalıp eşi (sayım).'},
 # blok 45-47
 {'bag': '62:10 → 8:45', 'kural': "okuma — ölçüm xref 62:10; harekesiz 've'zkuru'llâhe kesîran le'allekum tuflihûn'; sayım 'say 8:45 8-12'; en uzun ortak lemma dizisi 'zekera allâh kesîr le'alle eflaha' (dizi 8 45 8 12)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '3:120 → 8:47', 'kural': "okuma — ölçüm xref 3:120; harekesiz 'bi-mâ ya'melûne muhît'; sayım 'say 8:47 15-17'; en uzun ortak lemma dizisi 'allâh mâ 'amile muhît' (dizi 8 47 14 17)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '57:10 → 8:47', 'kural': "okuma — ölçüm xref 57:10; harekesiz 'sebîli'llâhi'; sayım 'say 8:47 12-13'; en uzun ortak lemma dizisi 'sebîl allâh allâh' (dizi 8 47 12 14); ortak lemma dizisi 'allâh mâ 'amile' (dizi 8 47 14 16)", 'not': 'kalıp eşi (sayım; harekesiz 12-14 korpusta 1 — dizi 8 47 12 14 emsali).'},
 {'bag': '3:120 → 8:46', 'kural': "okuma — sayım eşi (8:47 emsali); harekesiz 'inna'llâhe'; sayım 'say 8:46 10-11'; en uzun ortak lemma dizisi 'inne allâh' (dizi 8 46 10 11)", 'not': 'kalıp eşi (sayım; çapraz bağ).'},
 # blok 48-49
 {'bag': '33:12 → 8:49', 'kural': "okuma — ölçüm xref 33:12; önek kesilmiş 'iz yeqûlu'l-munâfiqûne ve'llezîne fî qulûbihim maradun'; sayım 'say 8:49 1-7 --on'; en uzun ortak lemma dizisi 'iz qâle munâfiq ellezî fî qalb marad' (dizi 8 49 1 7)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '33:60 → 8:49', 'kural': "okuma — ölçüm xref 33:60; harekesiz 'l-munâfiqûne ve'llezîne fî qulûbihim maradun'; sayım 'say 8:49 3-7'; en uzun ortak lemma dizisi 'munâfiq ellezî fî qalb marad' (dizi 8 49 3 7)", 'not': 'kalıp eşi (sayım).'},
 # blok 50-52
 {'bag': '3:181 → 8:50', 'kural': "okuma — ölçüm xref 3:181; harekesiz ''azâbe'l-harîq'; sayım 'say 8:50 12-13'; en uzun ortak lemma dizisi 'zâqu 'azâb harîq' (dizi 8 50 11 13)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '22:22 → 8:50', 'kural': "okuma — ölçüm xref 22:22; harekesiz 've zûqû 'azâbe'l-harîq'; sayım 'say 8:50 11-13'; en uzun ortak lemma dizisi 'zâqu 'azâb harîq' (dizi 8 50 11 13)", 'not': 'kalıp eşi (sayım; daraltılmış kalıp).'},
 {'bag': '47:27 → 8:50', 'kural': "okuma — ölçüm xref 47:27; harekesiz 'l-melâ'iketu yadribûne vucûhehum ve edbârahum'; sayım 'say 8:50 7-10'; en uzun ortak lemma dizisi 'melek darabe vech dubur' (dizi 8 50 7 10)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '3:182 → 8:51', 'kural': "okuma — ölçüm xref 3:182; harekesiz 'zâlike bi-mâ qaddemet eydîkum ve enna'llâhe leyse'; sayım 'say 8:51 1-7'; en uzun ortak lemma dizisi 'zâ mâ qaddeme yed enne allâh leyse zallâm 'abd' (dizi 8 51 1 9)", 'not': 'kalıp eşi (sayım; esit2 YAKIN).'},
 {'bag': '22:10 → 8:51', 'kural': "okuma — ölçüm xref 22:10; harekesiz 've enna'llâhe leyse bi-zallâmin li'l-'abîd'; sayım 'say 8:51 5-9'; en uzun ortak lemma dizisi 'zâ mâ qaddeme yed enne allâh leyse zallâm 'abd' (dizi 8 51 1 9)", 'not': 'kalıp eşi (sayım; esit2 BENZER; daraltılmış kalıp).'},
 {'bag': '3:11 → 8:52', 'kural': "okuma — ölçüm xref 3:11; harekesiz 'ke-de'bi âli fir'avne ve'llezîne min qablihim'; sayım 'say 8:52 1-6'; en uzun ortak lemma dizisi 'de'b âl fir'avn ellezî min qabl' (dizi 8 52 1 6); ortak lemma dizisi 'exaze allâh zenb' (dizi 8 52 10 12)", 'not': 'kalıp eşi (sayım; esit2 BENZER).'},
 {'bag': '40:21 → 8:52', 'kural': "okuma — ölçüm xref 40:21; harekesiz 'fe-exazehumu'llâhu bi-zunûbihim'; sayım 'say 8:52 10-12'; en uzun ortak lemma dizisi 'exaze allâh zenb' (dizi 8 52 10 12)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '40:22 → 8:52', 'kural': "okuma — ölçüm xref 40:22; harekesiz 'qaviyyun şedîdu'l-'iqâb'; sayım 'say 8:52 15-17'; en uzun ortak lemma dizisi 'qavî şedîd 'iqâb' (dizi 8 52 15 17)", 'not': 'kalıp eşi (sayım; daraltılmış kalıp).'},
 # blok 53-54
 {'bag': '13:11 → 8:53', 'kural': "okuma — ölçüm xref 13:11; önek kesilmiş 'qavmin hattâ yuğayyirû mâ bi-enfusihim'; sayım 'say 8:53 10-14 --on'; en uzun ortak lemma dizisi 'qavm hattâ yuğayyiru mâ nefs' (dizi 8 53 10 14)", 'not': 'kalıp eşi (sayım).'},
 # blok 55-58
 {'bag': '4:46 → 8:55', 'kural': "okuma — ölçüm xref 4:46; önek kesilmiş 'lâ yu'minûn'; sayım 'say 8:55 9-10 --on'; en uzun ortak lemma dizisi 'lâ âmene' (dizi 8 55 9 10)", 'not': 'kalıp eşi (sayım; geniş eşli).'},
 {'bag': '4:155 → 8:55', 'kural': "okuma — ölçüm xref 4:155; önek kesilmiş 'lâ yu'minûn'; sayım 'say 8:55 9-10 --on'; en uzun ortak lemma dizisi 'lâ âmene' (dizi 8 55 9 10)", 'not': 'kalıp eşi (sayım; geniş eşli).'},
 {'bag': '41:52 → 8:55', 'kural': "okuma — ölçüm xref 41:52; harekesiz ''inda'llâhi'; sayım 'say 8:55 4-5'; en uzun ortak lemma dizisi ''ind allâh' (dizi 8 55 4 5)", 'not': 'kalıp eşi (sayım; geniş eşli).'},
 {'bag': '46:10 → 8:55', 'kural': "okuma — ölçüm xref 46:10; harekesiz ''inda'llâhi'; sayım 'say 8:55 4-5'; en uzun ortak lemma dizisi ''ind allâh' (dizi 8 55 4 5)", 'not': 'kalıp eşi (sayım; geniş eşli).'},
 {'bag': '46:10 → 8:58', 'kural': "okuma — sayım eşi (8:55 emsali); harekesiz 'inna'llâhe lâ'; sayım 'say 8:58 10-12'; en uzun ortak lemma dizisi 'inne allâh lâ' (dizi 8 58 10 12)", 'not': 'kalıp eşi (sayım; çapraz bağ).'},
 # blok 59-60
 {'bag': '3:178 → 8:59', 'kural': "okuma — sayım eşi; harekesiz 've lâ yahsebenne'llezîne keferû'; sayım 'say 8:59 1-4'; en uzun ortak lemma dizisi 'lâ hasibe ellezî kefera' (dizi 8 59 1 4)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:272 → 8:60', 'kural': "okuma — sayım eşi; harekesiz 'yuveffe ileykum ve entum lâ tuzlemûn'; sayım 'say 8:60 29-33'; en uzun ortak lemma dizisi 'veffâ ilâ' (dizi 8 60 29 30); ortak lemma dizisi 'lâ zaleme' (dizi 8 60 32 33)", 'not': 'kalıp eşi (sayım).'},
 # blok 61-63
 {'bag': '3:13 → 8:62', 'kural': "okuma — ölçüm xref 3:13; harekesiz 'bi-nasrihî'; sayım 'say 8:62 11-11'; en uzun ortak lemma dizisi 'eyyede nasr' (dizi 8 62 10 11)", 'not': 'kalıp eşi (sayım; daraltılmış kalıp).'},
 {'bag': '3:103 → 8:63', 'kural': "okuma — ölçüm xref 3:103; harekesiz 'beyne'; sayım 'say 8:63 2-2'; en uzun ortak lemma dizisi 'ellefe beyn qalb' (dizi 8 63 1 3)", 'not': 'kalıp eşi (sayım; daraltılmış kalıp).'},
 # blok 64-66
 {'bag': '9:127 → 8:65', 'kural': "okuma — harekesiz 'bi-ennehum qavmun lâ yefqahûn'; sayım 'say 8:65 23-26'; en uzun ortak lemma dizisi 'enne qavm lâ yefqahu' (dizi 8 65 23 26)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '59:13 → 8:65', 'kural': "okuma — harekesiz 'bi-ennehum qavmun lâ yefqahûn'; sayım 'say 8:65 23-26'; en uzun ortak lemma dizisi 'enne qavm lâ yefqahu' (dizi 8 65 23 26)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:249 → 8:66', 'kural': "okuma — ölçüm xref 2:249; harekesiz 'bi-izni'llâhi ve'llâhu ma'a's-sâbirîn'; sayım 'say 8:66 22-26'; en uzun ortak lemma dizisi 'izn allâh allâh ma'a sâbir' (dizi 8 66 22 26)", 'not': 'kalıp eşi (sayım).'},
 # blok 67-69
 # blok 70-71
 {'bag': '33:28 → 8:70', 'kural': "okuma — ölçüm xref 33:28; harekesiz 'yâ eyyuhe'n-nebiyyu qul'; sayım 'say 8:70 1-3'; en uzun ortak lemma dizisi 'eyy nebiyy qâle' (dizi 8 70 1 3)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '57:28 → 8:70', 'kural': "okuma — ölçüm xref 57:28; harekesiz 've yağfir lekum ve'llâhu ğafûrun rahîm'; sayım 'say 8:70 20-24'; en uzun ortak lemma dizisi 'allâh ğafûr rahîm' (dizi 8 70 22 24)", 'not': 'kalıp eşi (sayım).'},
 # blok 72-73
 {'bag': '9:20 → 8:72', 'kural': "okuma — ölçüm xref 9:20; harekesiz 'llezîne âmenû ve hâcerû ve câhedû'; sayım 'say 8:72 2-5'; en uzun ortak lemma dizisi 'ellezî âmene hâcera câhede' (dizi 8 72 2 5)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '49:15 → 8:72', 'kural': "okuma — ölçüm xref 49:15; harekesiz 've câhedû bi-emvâlihim ve enfusihim fî sebîli'llâhi'; sayım 'say 8:72 5-10'; en uzun ortak lemma dizisi 'câhede mâl nefs fî sebîl allâh' (dizi 8 72 5 10)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '4:92 → 8:72', 'kural': "okuma — ölçüm xref 4:92; harekesiz 'qavmin beynekum ve beynehum mîsâqun'; sayım 'say 8:72 38-41'; en uzun ortak lemma dizisi 'qavm beyn beyn mîsâq' (dizi 8 72 38 41)", 'not': 'kalıp eşi (sayım).'},
 # blok 74-75
 {'bag': '22:50 → 8:74', 'kural': "okuma — harekesiz 'lehum mağfiretun ve rizqun kerîm'; sayım 'say 8:74 15-18'; en uzun ortak lemma dizisi 'mağfire rizq kerîm' (dizi 8 74 16 18; 15. kelime önek lemmalı — dizi 8 74 15 18 eş listeli)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '33:6 → 8:75', 'kural': "okuma — ölçüm xref 33:6; harekesiz 've ulû'l-erhâmi ba'duhum evlâ bi-ba'din fî kitâbi'llâhi'; sayım 'say 8:75 10-17'; en uzun ortak lemma dizisi 'zû erhâm ba'd evlâ ba'd fî kitâb allâh' (dizi 8 75 10 17)", 'not': 'kalıp eşi (sayım).'},
]}

pa = '/home/claude/repo/bulgular/aday_bulgular.json'
AD = json.load(open(pa, encoding='utf-8'))
AD.pop('AX_enfal', None)
onceki = max(x['no'] for v in AD.values() if isinstance(v, list) for x in v if isinstance(x, dict) and 'no' in x)
nos = [x['no'] for x in ENFAL]
assert nos == list(range(onceki + 1, onceki + 1 + len(nos))), 'numara sırası kopuk: önceki %d, bu set %s' % (onceki, nos)
AD['AX_enfal'] = ENFAL
json.dump(AD, open(pa, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tot = sum(len(v) for v in AD.values() if isinstance(v, list))
print('AX_enfal', len(ENFAL), ('(%d-%d)' % (nos[0], nos[-1])) if nos else '(boş)', '| toplam aday', tot)

pb = '/home/claude/repo/notlar/okuma_baglantilari.json'
BG = json.load(open(pb, encoding='utf-8'))
BG.update(BAGLAR)
json.dump(BG, open(pb, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('okuma_baglantilari: AS_enfal', len(BAGLAR['AS_enfal']))
