# -*- coding: utf-8 -*-
"""aday_ekle_7_araf.py — sûre 7 (A'râf) adayları (AX_araf) ve okuma bağları (AS_araf).

BLOK BAŞI KAYIT: her blok sonunda bu dosyaya o bloğun adayları ve bağları EKLENİR ve betik
yeniden koşulur. Set bütünüyle yeniden yazılır (idempotent): iki kez koşmak çift kayıt üretmez.
Numaralar havuzun sonundan devam eder (1043'ten); betik sıranın kopmadığını doğrular.
"""
import json

ARAF = [
]

BAGLAR = {"AS_araf": [
 # blok 1-5
 {'bag': '21:14 → 7:5', 'kural': "okuma — harekesiz 'innâ kunnâ zâlimîn'; sayım 'say 7:5 10-12'; en uzun ortak lemma dizisi 'inne kâne zâlim' (dizi 7 5 10 12)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '21:46 → 7:5', 'kural': "okuma — harekesiz 'innâ kunnâ zâlimîn'; sayım 'say 7:5 10-12'; en uzun ortak lemma dizisi 'inne kâne zâlim' (dizi 7 5 10 12)", 'not': 'kalıp eşi (sayım).'},
 # blok 6-10
 {'bag': '23:102 → 7:8', 'kural': "okuma — harekesiz 'fe-men sequlet mevâzînuhû fe-ulâ'ike humu'l-muflihûn'; sayım 'say 7:8 4-9'; en uzun ortak lemma dizisi 'men sequlet mîzân zâ _ muflih' (dizi 7 8 4 9)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '23:103 → 7:9', 'kural': "okuma — harekesiz 've men xaffet mevâzînuhû fe-ulâ'ike'llezîne xasirû enfusehum'; sayım 'say 7:9 1-7'; en uzun ortak lemma dizisi 'men xaffet mîzân zâ ellezî xasira nefs' (dizi 7 9 1 7)", 'not': 'kalıp eşi (sayım).'},
 # blok 11-13
 {'bag': '18:50 → 7:11', 'kural': "okuma — harekesiz 'qulnâ li'l-melâ'iketi'scudû li-âdeme fe-secedû illâ iblîs'; sayım 'say 7:11 6-12'; en uzun ortak lemma dizisi 'qâle melek secede âdem secede illâ iblîs' (dizi 7 11 6 12)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '38:75 → 7:12', 'kural': "okuma — harekesiz 'mâ mene'ake'; sayım 'say 7:12 2-3'; en uzun ortak lemma dizisi 'mâ mene'a' (dizi 7 12 2 3)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '38:76 → 7:12', 'kural': "okuma — harekesiz 'qâle ene xayrun minhu xalaqtenî min nârin ve xalaqtehû min tîn'; sayım 'say 7:12 8-17'; en uzun ortak lemma dizisi 'qâle _ xayr min xalaqa min nâr xalaqa min tîn' (dizi 7 12 8 17)", 'not': 'kalıp eşi (sayım).'},
 # blok 14-18
 {'bag': '15:36 → 7:14', 'kural': "okuma — harekesiz 'ilâ yevmi yub'asûn'; sayım 'say 7:14 3-5'; en uzun ortak lemma dizisi 'yunzaru ilâ yevm be'ase' (dizi 7 14 2 5)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '38:79 → 7:14', 'kural': "okuma — harekesiz 'ilâ yevmi yub'asûn'; sayım 'say 7:14 3-5'; en uzun ortak lemma dizisi 'yunzaru ilâ yevm be'ase' (dizi 7 14 2 5)", 'not': 'kalıp eşi (sayım).'},
 # blok 19-21
 {'bag': '2:35 → 7:19', 'kural': "okuma — harekesiz 'haysu şi'tumâ ve lâ taqrabâ hâzihi'ş-şecerate fe-tekûnâ mine'z-zâlimîn'; sayım 'say 7:19 8-16'; en uzun ortak lemma dizisi 'haysu şâ'e lâ yaqrabu zâ şecera kâne min zâlim' (dizi 7 19 8 16)", 'not': 'kalıp eşi (sayım).'},
 # blok 22-25
 {'bag': '20:121 → 7:22', 'kural': "okuma — harekesiz 'sev'âtuhumâ ve tafiqâ yaxsifâni 'aleyhimâ min varaqi'l-cenneti'; sayım 'say 7:22 8-14'; en uzun ortak lemma dizisi 'bedâ _ sev'e tafiqa yaxsife 'alâ min varaq cenne' (dizi 7 22 6 14)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:36 → 7:24', 'kural': "okuma — harekesiz 'hbitû ba'dukum li-ba'din 'aduvvun ve lekum fi'l-ardi musteqarrun ve metâ'un ilâ hîn'; sayım 'say 7:24 2-12'; en uzun ortak lemma dizisi 'qâle yehbitu ba'd ba'd 'aduvv _ fî ard musteqarr metâ' ilâ hîn' (dizi 7 24 1 12)", 'not': 'kalıp eşi (sayım).'},
 # blok 26-27
 # blok 28-30
 {'bag': '2:169 → 7:28', 'kural': "okuma — harekesiz ''ale'llâhi mâ lâ ta'lemûn'; sayım 'say 7:28 18-22'; en uzun ortak lemma dizisi 'qâle 'alâ allâh mâ lâ 'alime' (dizi 7 28 17 22)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '40:65 → 7:29', 'kural': "okuma — harekesiz 'muxlisîne lehu'd-dîne'; sayım 'say 7:29 11-13'; en uzun ortak lemma dizisi 'de'â muxlis _ dîn' (dizi 7 29 10 13)", 'not': 'kalıp eşi (sayım).'},
 # blok 31-34
 {'bag': '40:51 → 7:32', 'kural': "okuma — harekesiz 'âmenû fi'l-hayâti'd-dunyâ'; sayım 'say 7:32 15-18'; en uzun ortak lemma dizisi 'ellezî âmene fî hayâ dunyâ' (dizi 7 32 14 18)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:68 → 7:33', 'kural': "okuma — harekesiz ''ale'llâhi mâ lâ ta'lemûn'; sayım 'say 7:33 25-29'; en uzun ortak lemma dizisi 'qâle 'alâ allâh mâ lâ 'alime' (dizi 7 33 24 29)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:49 → 7:34', 'kural': "okuma — harekesiz 'câ'e eceluhum'; sayım 'say 7:34 5-6'; en uzun ortak lemma dizisi 'kull umme ecel izâ câ'e ecel lâ yeste'xiru sâ'a lâ yestaqdimu' (dizi 7 34 1 11)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '16:61 → 7:34', 'kural': "okuma — harekesiz 'fe-izâ câ'e eceluhum'; sayım 'say 7:34 4-6'; en uzun ortak lemma dizisi 'izâ câ'e ecel lâ yeste'xiru sâ'a lâ yestaqdimu' (dizi 7 34 4 11)", 'not': 'kalıp eşi (sayım).'},
 # blok 35-37
 {'bag': '40:74 → 7:37', 'kural': "okuma — harekesiz 'dallû 'annâ'; sayım 'say 7:37 30-31'; en uzun ortak lemma dizisi 'min dûn allâh qâle dalle 'an' (dizi 7 37 26 31)", 'not': 'kalıp eşi (sayım).'},
 # blok 38-41
 {'bag': '41:25 → 7:38', 'kural': "okuma — harekesiz 'mine'l-cinni ve'l-insi'; sayım 'say 7:38 9-11'; en uzun ortak lemma dizisi 'fî umme qad xalâ min qabl min cinn ins' (dizi 7 38 3 11)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '46:18 → 7:38', 'kural': "okuma — harekesiz 'mine'l-cinni ve'l-insi'; sayım 'say 7:38 9-11'; en uzun ortak lemma dizisi 'fî umme qad xalâ min qabl min cinn ins' (dizi 7 38 3 11)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '38:61 → 7:38', 'kural': "okuma — harekesiz ''azâben dı'fen'; sayım 'say 7:38 31-32'; en uzun ortak lemma dizisi ''azâb dı'f' (dizi 7 38 31 32)", 'not': 'kalıp eşi (sayım).'},
 # blok 42-43
 {'bag': '15:47 → 7:43', 'kural': "okuma — harekesiz 've neza'nâ mâ fî sudûrihim min ğıllin'; sayım 'say 7:43 1-6'; en uzun ortak lemma dizisi 'neza'a mâ fî sadr min ğıll' (dizi 7 43 1 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '43:72 → 7:43', 'kural': "okuma — harekesiz 'ûristumûhâ bimâ kuntum ta'melûn'; sayım 'say 7:43 33-36'; en uzun ortak lemma dizisi 'evrase mâ kâne 'amile' (dizi 7 43 33 36)", 'not': 'kalıp eşi (sayım).'},
 # blok 44-47
 {'bag': '11:18 → 7:44', 'kural': "okuma — harekesiz 'la'netu'llâhi 'ale'z-zâlimîn'; sayım 'say 7:44 25-28'; en uzun ortak lemma dizisi 'la'ne allâh 'alâ zâlim' (dizi 7 44 25 28)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '11:19 → 7:45', 'kural': "okuma — harekesiz 'llezîne yasuddûne 'an sebîli'llâhi ve yebğûnehâ 'ivecen'; sayım 'say 7:45 1-7'; en uzun ortak lemma dizisi 'ellezî sadde 'an sebîl allâh beğâ 'iveç' (dizi 7 45 1 7)", 'not': 'kalıp eşi (sayım); ölçüm esit2 YAKIN.'},
 {'bag': '14:3 → 7:45', 'kural': "okuma — harekesiz 'sebîli'llâhi ve yebğûnehâ 'ivecen'; sayım 'say 7:45 4-7'; en uzun ortak lemma dizisi 'sadde 'an sebîl allâh beğâ 'iveç' (dizi 7 45 2 7)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '23:94 → 7:47', 'kural': "okuma — harekesiz 'l-qavmi'z-zâlimîn'; sayım 'say 7:47 12-13'; en uzun ortak lemma dizisi 'rabb lâ ce'ale' (dizi 7 47 8 10)", 'not': 'kalıp eşi (sayım).'},
 # blok 48-51
 {'bag': '36:47 → 7:50', 'kural': "okuma — harekesiz 'mimmâ razaqakumu'llâhu'; sayım 'say 7:50 12-14'; en uzun ortak lemma dizisi 'min-mâ razaqa allâh qâle' (dizi 7 50 12 15)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '41:28 → 7:51', 'kural': "okuma — harekesiz 'kânû bi-âyâtinâ yechadûn'; sayım 'say 7:51 17-19'; en uzun ortak lemma dizisi 'mâ kâne âye cehadu' (dizi 7 51 16 19)", 'not': 'kalıp eşi (sayım).'},
 # blok 52-53
 {'bag': '16:64 → 7:52', 'kural': "okuma — harekesiz 'rahmeten li-qavmin yu'minûn'; sayım 'say 7:52 8-10'; en uzun ortak lemma dizisi 'hudâ rahme qavm âmene' (dizi 7 52 7 10)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '35:37 → 7:53', 'kural': "okuma — harekesiz 'ğayra'llezî kunnâ na'mel'; sayım 'say 7:53 27-30'; en uzun ortak lemma dizisi 'ğayr ellezî kâne 'amile' (dizi 7 53 27 30)", 'not': 'kalıp eşi (sayım).'},
 # blok 54-56
 {'bag': '10:3 → 7:54', 'kural': "okuma — harekesiz 'inne rabbekumu'llâhu'llezî xalaqa's-semâvâti ve'l-arda fî sitteti eyyâmin summe'stevâ 'ale'l-'arşi'; sayım 'say 7:54 1-14'; en uzun ortak lemma dizisi 'inne rabb allâh ellezî xalaqa semâ' ard fî sitte yevm summe istevâ 'alâ 'arş' (dizi 7 54 1 14)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '13:3 → 7:54', 'kural': "okuma — harekesiz 'yuğşi'l-leyle'n-nehâra'; sayım 'say 7:54 15-17'; en uzun ortak lemma dizisi 'uğşiyet leyl nehâr' (dizi 7 54 15 17)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '16:12 → 7:54', 'kural': "okuma — harekesiz 've'ş-şemse ve'l-qamera ve'n-nucûme musaxxarâtin bi-emrihî'; sayım 'say 7:54 20-24'; en uzun ortak lemma dizisi 'şems qamer necm musaxxare emr' (dizi 7 54 20 24)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '22:18 → 7:54', 'kural': "okuma — harekesiz 've'ş-şemse ve'l-qamera ve'n-nucûme'; sayım 'say 7:54 20-22'; en uzun ortak lemma dizisi 'şems qamer necm' (dizi 7 54 20 22)", 'not': 'kalıp eşi (sayım).'},
 # blok 57-58
 {'bag': '25:48 → 7:57', 'kural': "okuma — harekesiz 'r-riyâha buşran beyne yedey rahmetihî'; sayım 'say 7:57 4-8'; en uzun ortak lemma dizisi 'ellezî ersele rîh buşr beyn yed rahme' (dizi 7 57 2 8)", 'not': 'kalıp eşi (sayım).'},
 # blok 59-64
 {'bag': '23:23 → 7:59', 'kural': "okuma — harekesiz 'erselnâ nûhan ilâ qavmihî'; sayım 'say 7:59 2-5'; en uzun ortak lemma dizisi 'qad ersele nûh ilâ qavm qâle qavm 'abede allâh mâ _ min ilâh ğayr' (dizi 7 59 1 14)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '11:50 → 7:59', 'kural': "okuma — harekesiz 'yâ qavmi u'budu'llâhe mâ lekum min ilâhin ğayruhû'; sayım 'say 7:59 7-14'; en uzun ortak lemma dizisi 'qâle qavm 'abede allâh mâ _ min ilâh ğayr' (dizi 7 59 6 14)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '11:61 → 7:59', 'kural': "okuma — harekesiz 'yâ qavmi u'budu'llâhe mâ lekum min ilâhin ğayruhû'; sayım 'say 7:59 7-14'; en uzun ortak lemma dizisi 'qâle qavm 'abede allâh mâ _ min ilâh ğayr' (dizi 7 59 6 14)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '11:84 → 7:59', 'kural': "okuma — harekesiz 'yâ qavmi u'budu'llâhe mâ lekum min ilâhin ğayruhû'; sayım 'say 7:59 7-14'; en uzun ortak lemma dizisi 'qâle qavm 'abede allâh mâ _ min ilâh ğayr' (dizi 7 59 6 14)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '23:32 → 7:59', 'kural': "okuma — harekesiz 'u'budu'llâhe mâ lekum min ilâhin ğayruhû'; sayım 'say 7:59 8-14'; en uzun ortak lemma dizisi ''abede allâh mâ _ min ilâh ğayr' (dizi 7 59 8 14)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '12:30 → 7:60', 'kural': "okuma — harekesiz 'fî dalâlin mubîn'; sayım 'say 7:60 7-9'; en uzun ortak lemma dizisi 'inne ra'â fî dalâl mubîn' (dizi 7 60 5 9)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '23:33 → 7:60', 'kural': "okuma — harekesiz 'l-mele'u min qavmihî'; sayım 'say 7:60 2-4'; en uzun ortak lemma dizisi 'qâle mele' min qavm' (dizi 7 60 1 4)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:16 → 7:61', 'kural': "okuma — harekesiz 'rabbi'l-'âlemîn'; sayım 'say 7:61 9-10'; en uzun ortak lemma dizisi 'rabb 'âlem' (dizi 7 61 9 10)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '43:46 → 7:61', 'kural': "okuma — harekesiz 'rabbi'l-'âlemîn'; sayım 'say 7:61 9-10'; en uzun ortak lemma dizisi 'rabb 'âlem' (dizi 7 61 9 10)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:73 → 7:64', 'kural': "okuma — harekesiz 'me'ahû fi'l-fulki'; sayım 'say 7:64 4-6'; en uzun ortak lemma dizisi 'uğriqu ellezî kezzebe âye' (dizi 7 64 7 10)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '21:77 → 7:64', 'kural': "okuma — harekesiz 'llezîne kezzebû bi-âyâtinâ'; sayım 'say 7:64 8-10'; en uzun ortak lemma dizisi 'ellezî kezzebe âye inne kâne qavm' (dizi 7 64 8 13)", 'not': 'kalıp eşi (sayım).'},
 # blok 65-69
 {'bag': '11:27 → 7:66', 'kural': "okuma — harekesiz 'l-mele'u'llezîne kefarû min'; sayım 'say 7:66 2-5'; en uzun ortak lemma dizisi 'qâle mele' ellezî kefere min qavm' (dizi 7 66 1 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '23:24 → 7:66', 'kural': "okuma — harekesiz 'llezîne kefarû min qavmihî'; sayım 'say 7:66 3-6'; en uzun ortak lemma dizisi 'qâle mele' ellezî kefere min qavm' (dizi 7 66 1 6)", 'not': 'kalıp eşi (sayım).'},
 # blok 70-72
 {'bag': '11:32 → 7:70', 'kural': "okuma — harekesiz 'fe'tinâ bi-mâ te'idunâ'; sayım 'say 7:70 11-13'; en uzun ortak lemma dizisi 'etâ mâ ve'ade in kâne min sâdiq' (dizi 7 70 11 17)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '46:22 → 7:70', 'kural': "okuma — harekesiz 'fe'tinâ bi-mâ te'idunâ'; sayım 'say 7:70 11-13'; en uzun ortak lemma dizisi 'etâ mâ ve'ade in kâne min sâdiq' (dizi 7 70 11 17)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '14:10 → 7:70', 'kural': "okuma — ölçüm xref 14:10; lemma dizisi eşi 'dizi 7 70 8 11'; en uzun ortak lemma dizisi 'kâne 'abede âbâ' etâ' (dizi 7 70 8 11)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '12:40 → 7:71', 'kural': "okuma — harekesiz 'esmâ'in semmeytumûhâ entum ve âbâ'ukum'; sayım 'say 7:71 11-14'; en uzun ortak lemma dizisi 'ism semmâ _ âbâ'' (dizi 7 71 11 14)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '53:23 → 7:71', 'kural': "okuma — harekesiz 'esmâ'in semmeytumûhâ entum ve âbâ'ukum'; sayım 'say 7:71 11-14'; en uzun ortak lemma dizisi 'ism semmâ _ âbâ'' (dizi 7 71 11 14)", 'not': 'kalıp eşi (sayım).'},
 # blok 73-75
 {'bag': '11:64 → 7:73', 'kural': "okuma — harekesiz 'hâzihî nâqatu'llâhi lekum âyeten fe-zerûhâ te'kul fî ardi'llâhi'; sayım 'say 7:73 19-28'; en uzun ortak lemma dizisi 'zâ nâqa allâh _ âye yezere ekele fî ard allâh lâ messe sû' exaze 'azâb' (dizi 7 73 19 33)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:156 → 7:73', 'kural': "okuma — ölçüm xref 26:156; lemma dizisi eşi 'dizi 7 73 29 33'; en uzun ortak lemma dizisi 'lâ messe sû' exaze 'azâb' (dizi 7 73 29 33)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:60 → 7:74', 'kural': "okuma — harekesiz 've lâ ta'sev fi'l-ardi mufsidîn'; sayım 'say 7:74 21-25'; en uzun ortak lemma dizisi 'allâh lâ ta'se fî ard mufsid' (dizi 7 74 20 25)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '15:82 → 7:74', 'kural': "okuma — harekesiz 'l-cibâle buyûten'; sayım 'say 7:74 16-17'; en uzun ortak lemma dizisi 'cebel beyt' (dizi 7 74 16 17)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:149 → 7:74', 'kural': "okuma — harekesiz 'l-cibâle buyûten'; sayım 'say 7:74 16-17'; en uzun ortak lemma dizisi 'cebel beyt' (dizi 7 74 16 17)", 'not': 'kalıp eşi (sayım).'},
 # blok 76-79
 {'bag': '51:44 → 7:77', 'kural': "okuma — harekesiz ''an emri rabbihim'; sayım 'say 7:77 4-6'; en uzun ortak lemma dizisi ''ate 'an emr rabb' (dizi 7 77 3 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '29:37 → 7:78', 'kural': "okuma — harekesiz 'fe-exazethumu'r-racfetu fe-esbahû fî dârihim câsimîn'; sayım 'say 7:78 1-6'; en uzun ortak lemma dizisi 'exaze racfe esbaha fî dâr câsim' (dizi 7 78 1 6)", 'not': 'kalıp eşi (sayım).'},
 # blok 80-84
 {'bag': '27:54 → 7:80', 'kural': "okuma — harekesiz 'e-te'tûne'l-fâhişete'; sayım 'say 7:80 5-6'; en uzun ortak lemma dizisi 'lût iz qâle qavm etâ fâhişe' (dizi 7 80 1 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '29:28 → 7:80', 'kural': "okuma — harekesiz 'mâ sebeqakum bihâ min ehadin mine'l-'âlemîn'; sayım 'say 7:80 7-13'; en uzun ortak lemma dizisi 'fâhişe mâ sebeqa _ min ehad min 'âlem' (dizi 7 80 6 13)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '27:55 → 7:81', 'kural': "okuma — harekesiz 'r-ricâle şehveten min dûni'n-nisâ'i'; sayım 'say 7:81 3-7'; en uzun ortak lemma dizisi 'inne etâ ricâl şehve min dûn nisâ' bel' (dizi 7 81 1 8)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '29:28 → 7:81', 'kural': "okuma — harekesiz 'innekum le-te'tûne'; sayım 'say 7:81 1-2'; en uzun ortak lemma dizisi 'inne etâ' (dizi 7 81 1 2)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '29:29 → 7:81', 'kural': "okuma — harekesiz 'le-te'tûne'r-ricâle'; sayım 'say 7:81 2-3'; en uzun ortak lemma dizisi 'inne etâ ricâl' (dizi 7 81 1 3)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '27:56 → 7:82', 'kural': "okuma — harekesiz 'innehum unâsun yetetahharûn'; sayım 'say 7:82 11-13'; en uzun ortak lemma dizisi 'mâ kâne cevâb qavm illâ en qâle exrece' (dizi 7 82 1 8)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '29:24 → 7:82', 'kural': "okuma — harekesiz 'cevâbe qavmihî'; sayım 'say 7:82 3-4'; en uzun ortak lemma dizisi 'mâ kâne cevâb qavm illâ en qâle' (dizi 7 82 1 7)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '29:29 → 7:82', 'kural': "okuma — harekesiz 'cevâbe qavmihî'; sayım 'say 7:82 3-4'; en uzun ortak lemma dizisi 'mâ kâne cevâb qavm illâ en qâle' (dizi 7 82 1 7)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '27:57 → 7:83', 'kural': "okuma — harekesiz 'fe-enceynâhu ve ehlehû'; sayım 'say 7:83 1-2'; en uzun ortak lemma dizisi 'encâ ehl illâ imrae' (dizi 7 83 1 4)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '29:32 → 7:83', 'kural': "okuma — harekesiz 'kânet mine'l-ğâbirîn'; sayım 'say 7:83 5-7'; en uzun ortak lemma dizisi 'ehl illâ imrae kâne min ğâbir' (dizi 7 83 2 7)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '29:33 → 7:83', 'kural': "okuma — harekesiz 'kânet mine'l-ğâbirîn'; sayım 'say 7:83 5-7'; en uzun ortak lemma dizisi 'ehl illâ imrae kâne min ğâbir' (dizi 7 83 2 7)", 'not': 'kalıp eşi (sayım).'},
 # blok 85-87
 {'bag': '29:36 → 7:85', 'kural': "okuma — harekesiz 've ilâ medyene exâhum şu'ayban'; sayım 'say 7:85 1-4'; en uzun ortak lemma dizisi 'ilâ medyen ax şu'ayb qâle qavm 'abede allâh' (dizi 7 85 1 8)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '11:85 → 7:85', 'kural': "okuma — harekesiz 've lâ tebxasu'n-nâse eşyâ'ehum'; sayım 'say 7:85 22-25'; en uzun ortak lemma dizisi 'lâ yebxas nâs şey' lâ' (dizi 7 85 22 26)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:183 → 7:85', 'kural': "okuma — harekesiz 've lâ tebxasu'n-nâse eşyâ'ehum'; sayım 'say 7:85 22-25'; en uzun ortak lemma dizisi 'lâ yebxas nâs şey' lâ' (dizi 7 85 22 26)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '11:86 → 7:85', 'kural': "okuma — ölçüm xref 11:86; lemma dizisi eşi 'dizi 7 85 33 37'; en uzun ortak lemma dizisi 'xayr _ in kâne mu'min' (dizi 7 85 33 37)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '3:99 → 7:86', 'kural': "okuma — ölçüm xref 3:99; lemma dizisi eşi 'dizi 7 86 6 11'; en uzun ortak lemma dizisi 'sadde 'an sebîl allâh men âmene' (dizi 7 86 6 11)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '27:14 → 7:86', 'kural': "okuma — ölçüm xref 27:14; lemma dizisi eşi 'dizi 7 86 21 24'; en uzun ortak lemma dizisi 'keyfe kâne 'âqibe mufsid' (dizi 7 86 21 24)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:109 → 7:87', 'kural': "okuma — harekesiz 've huve xayru'l-hâkimîn'; sayım 'say 7:87 17-19'; en uzun ortak lemma dizisi 'sabera hattâ hakeme allâh' (dizi 7 87 12 15)", 'not': 'kalıp eşi (sayım).'},
 # blok 88-89
 {'bag': '81:29 → 7:89', 'kural': "okuma — harekesiz 'illâ en yeşâ'e'llâhu'; sayım 'say 7:89 21-24'; en uzun ortak lemma dizisi 'illâ en şâ'e allâh rabb' (dizi 7 89 21 25)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:85 → 7:89', 'kural': "okuma — harekesiz ''ala'llâhi tevekkelnâ rabbene'; sayım 'say 7:89 31-34'; en uzun ortak lemma dizisi ''alâ allâh tevekkel rabb' (dizi 7 89 31 34)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '5:25 → 7:89', 'kural': "okuma — harekesiz 'beynenâ ve beyne'; sayım 'say 7:89 36-37'; en uzun ortak lemma dizisi 'beyn beyn qavm' (dizi 7 89 36 38)", 'not': 'kalıp eşi (sayım).'},
 # blok 90-93
 {'bag': '11:67 → 7:91', 'kural': "okuma — ölçüm xref 11:67; lemma dizisi eşi 'dizi 7 91 3 6'; en uzun ortak lemma dizisi 'esbaha fî dâr câsim' (dizi 7 91 3 6)", 'not': 'lemma dizisi eşi (sayım).'},
 {'bag': '11:94 → 7:91', 'kural': "okuma — ölçüm xref 11:94; lemma dizisi eşi 'dizi 7 91 3 6'; en uzun ortak lemma dizisi 'esbaha fî dâr câsim' (dizi 7 91 3 6)", 'not': 'lemma dizisi eşi (sayım).'},
 # blok 94-96
 # blok 97-102
 {'bag': '10:13 → 7:101', 'kural': "okuma — harekesiz 'rusuluhum bi'l-beyyinâti'; sayım 'say 7:101 9-10'; en uzun ortak lemma dizisi 'câ'e rasûl beyyine mâ kâne âmene' (dizi 7 101 8 13)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:74 → 7:101', 'kural': "okuma — ölçüm xref 10:74; lemma dizisi eşi 'dizi 7 101 10 15'; en uzun ortak lemma dizisi 'beyyine mâ kâne âmene mâ kezzebe' (dizi 7 101 10 15)", 'not': 'lemma dizisi eşi (sayım).'},
 {'bag': '10:74 → 7:100', 'kural': "okuma — lemma dizisi eşi 'dizi 7 100 14 16'; en uzun ortak lemma dizisi 'tabe'a 'alâ qalb' (dizi 7 100 14 16)", 'not': 'lemma dizisi eşi (sayım).'},
 # blok 103-108
 {'bag': '40:28 → 7:105', 'kural': "okuma — ölçüm xref 40:28; lemma dizisi eşi 'dizi 7 105 10 14'; en uzun ortak lemma dizisi 'qad câ'e beyyine min rabb' (dizi 7 105 10 14)", 'not': 'lemma dizisi eşi (sayım).'},
 {'bag': '20:47 → 7:105', 'kural': "okuma — ölçüm xref 20:47; lemma dizisi eşi 'dizi 7 105 15 18'; en uzun ortak lemma dizisi 'rabb ersele ma'a bunayy isrâ'îl' (dizi 7 105 14 18)", 'not': 'lemma dizisi eşi (sayım).'},
 {'bag': '26:31 → 7:106', 'kural': "okuma — ölçüm xref 26:31; harekesiz 'in kunte mine's-sâdiqîn'; sayım 'say 7:106 8-11'; en uzun ortak lemma dizisi 'etâ _ in kâne min sâdiq' (dizi 7 106 6 11)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:32 → 7:107', 'kural': "okuma — ölçüm xref 26:32; harekesiz 'fe-izâ hiye su'bânun mubîn'; sayım 'say 7:107 3-6'; en uzun ortak lemma dizisi 'elqâ 'asâ izâ _ su'bân mubîn' (dizi 7 107 1 6)", 'not': 'kalıp eşi (sayım; daraltılmış kalıp).'},
 {'bag': '26:33 → 7:108', 'kural': "okuma — ölçüm xref 26:33; harekesiz 've neza'a yedehû fe-izâ hiye beydâ'u li'n-nâzirîn'; sayım 'say 7:108 1-6'; en uzun ortak lemma dizisi 'neza'a yed izâ _ ebyad nâzir' (dizi 7 108 1 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:33 → 7:107', 'kural': "okuma — harekesiz 'fe-izâ hiye'; sayım 'say 7:107 3-4'; en uzun ortak lemma dizisi 'izâ _' (dizi 7 107 3 4)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:32 → 7:108', 'kural': "okuma — harekesiz 'fe-izâ hiye'; sayım 'say 7:108 3-4'; en uzun ortak lemma dizisi 'izâ _' (dizi 7 108 3 4)", 'not': 'kalıp eşi (sayım).'},
 # blok 109-116
 {'bag': '26:35 → 7:110', 'kural': "okuma — ölçüm xref 26:35; harekesiz 'yurîdu en yuxricekum min ardikum'; sayım 'say 7:110 1-5'; en uzun ortak lemma dizisi 'erâde en exrece min ard' (dizi 7 110 1 5)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '20:63 → 7:110', 'kural': "okuma — ölçüm xref 20:63; lemma dizisi eşi 'dizi 7 110 1 5'; en uzun ortak lemma dizisi 'erâde en exrece min ard' (dizi 7 110 1 5)", 'not': 'lemma dizisi eşi (sayım).'},
 {'bag': '26:36 → 7:111', 'kural': "okuma — ölçüm xref 26:36; harekesiz 'ercih ve exâhu'; sayım 'say 7:111 2-3'; en uzun ortak lemma dizisi 'qâle turcî ax' (dizi 7 111 1 3)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:53 → 7:111', 'kural': "okuma — ölçüm xref 26:53; harekesiz 'fi'l-medâ'ini hâşirîn'; sayım 'say 7:111 5-7'; en uzun ortak lemma dizisi 'fî medâ'in hâşir' (dizi 7 111 5 7)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:79 → 7:112', 'kural': "okuma — ölçüm xref 10:79; lemma dizisi eşi 'dizi 7 112 1 4'; en uzun ortak lemma dizisi 'etâ kull sâhir 'alîm' (dizi 7 112 1 4)", 'not': 'lemma dizisi eşi (sayım).'},
 {'bag': '26:41 → 7:113', 'kural': "okuma — ölçüm xref 26:41; harekesiz 'lenâ le-ecran in kunnâ nahnu'l-ğâlibîn'; sayım 'say 7:113 6-11'; en uzun ortak lemma dizisi 'inne _ ecr in kâne _ ğâlib' (dizi 7 113 5 11)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:42 → 7:114', 'kural': "okuma — harekesiz 'qâle na'am ve innekum'; sayım 'say 7:114 1-3'; en uzun ortak lemma dizisi 'qâle na'am inne' (dizi 7 114 1 3)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '20:65 → 7:115', 'kural': "okuma — ölçüm xref 20:65; harekesiz 'immâ en tulqiye'; sayım 'say 7:115 3-5'; en uzun ortak lemma dizisi 'qâle mûsâ immâ en elqâ immâ en kâne' (dizi 7 115 1 8)", 'not': 'kalıp eşi (sayım).'},
 # blok 117-126
 {'bag': '26:45 → 7:117', 'kural': "okuma — ölçüm xref 26:45; harekesiz 'fe-izâ hiye telqafu mâ ye'fikûn'; sayım 'say 7:117 7-11'; en uzun ortak lemma dizisi 'izâ _ telqafu mâ ufike' (dizi 7 117 7 11)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:46 → 7:120', 'kural': "okuma — ölçüm xref 26:46; harekesiz 's-saharatu sâcidîn'; sayım 'say 7:120 2-3'; en uzun ortak lemma dizisi 'elqâ sâhir sâcid' (dizi 7 120 1 3)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '20:70 → 7:120', 'kural': "okuma — ölçüm xref 20:70; lemma dizisi eşi 'dizi 7 120 1 3'; en uzun ortak lemma dizisi 'elqâ sâhir sâcid' (dizi 7 120 1 3)", 'not': 'lemma dizisi eşi (sayım).'},
 {'bag': '26:47 → 7:121', 'kural': "okuma — ölçüm xref 26:47; harekesiz 'âmennâ bi-rabbi'; sayım 'say 7:121 2-3'; en uzun ortak lemma dizisi 'qâle âmene rabb 'âlem' (dizi 7 121 1 4)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '20:70 → 7:121', 'kural': "okuma — ölçüm xref 20:70; harekesiz 'âmennâ bi-rabbi'; sayım 'say 7:121 2-3'; en uzun ortak lemma dizisi 'qâle âmene rabb' (dizi 7 121 1 3)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:49 → 7:123', 'kural': "okuma — ölçüm xref 26:49; harekesiz 'qable en âzene lekum'; sayım 'say 7:123 5-8'; en uzun ortak lemma dizisi 'âmene _ qabl en ezine _' (dizi 7 123 3 8)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '20:71 → 7:123', 'kural': "okuma — ölçüm xref 20:71; harekesiz 'qable en âzene lekum'; sayım 'say 7:123 5-8'; en uzun ortak lemma dizisi 'âmene _ qabl en ezine _' (dizi 7 123 3 8)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:49 → 7:124', 'kural': "okuma — ölçüm xref 26:49; harekesiz 'eydiyekum ve erculekum min xilâfin'; sayım 'say 7:124 2-5'; en uzun ortak lemma dizisi 'qatta'a yed ricl min xilâf' (dizi 7 124 1 5)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '20:71 → 7:124', 'kural': "okuma — ölçüm xref 20:71; harekesiz 'eydiyekum ve erculekum min xilâfin'; sayım 'say 7:124 2-5'; en uzun ortak lemma dizisi 'qatta'a yed ricl min xilâf' (dizi 7 124 1 5)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:250 → 7:126', 'kural': "okuma — ölçüm xref 2:250; lemma dizisi eşi 'dizi 7 126 11 14'; en uzun ortak lemma dizisi 'rabb efriğ 'alâ sabr' (dizi 7 126 11 14)", 'not': 'lemma dizisi eşi (sayım).'},
 # blok 127-129
 {'bag': '10:14 → 7:129', 'kural': "okuma — ölçüm xref 10:14; harekesiz 'keyfe ta'melûn'; sayım 'say 7:129 21-22'; en uzun ortak lemma dizisi 'nazara keyfe 'amile' (dizi 7 129 20 22)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:14 → 7:127', 'kural': "okuma — harekesiz 'fi'l-ardi'; sayım 'say 7:127 10-11'; en uzun ortak lemma dizisi 'fî ard' (dizi 7 127 10 11)", 'not': 'kalıp eşi (sayım).'},
 # blok 130-133
 {'bag': '27:47 → 7:131', 'kural': "okuma — ölçüm xref 27:47; harekesiz ''inde'llâhi'; sayım 'say 7:131 17-18'; en uzun ortak lemma dizisi 'tâ'ir 'inde allâh' (dizi 7 131 16 18)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '10:75 → 7:133', 'kural': "okuma — ölçüm xref 10:75; harekesiz 'fe'stekberû ve kânû qavmen mucrimîn'; sayım 'say 7:133 10-13'; en uzun ortak lemma dizisi 'istekbere kâne qavm mucrim' (dizi 7 133 10 13)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '45:31 → 7:133', 'kural': "okuma — ölçüm xref 45:31; harekesiz 'qavmen mucrimîn'; sayım 'say 7:133 12-13'; en uzun ortak lemma dizisi 'istekbere kâne qavm mucrim' (dizi 7 133 10 13)", 'not': 'kalıp eşi (sayım).'},
 # blok 134-137
 {'bag': '43:49 → 7:134', 'kural': "okuma — ölçüm xref 43:49; harekesiz 'ud'u lenâ rabbeke bi-mâ'; sayım 'say 7:134 7-10'; en uzun ortak lemma dizisi 'de'â _ rabb mâ 'ahide 'inde' (dizi 7 134 7 12)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:68 → 7:134', 'kural': "okuma — ölçüm xref 2:68; harekesiz 'ud'u lenâ rabbeke'; sayım 'say 7:134 7-9'; en uzun ortak lemma dizisi 'de'â _ rabb' (dizi 7 134 7 9)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:69 → 7:134', 'kural': "okuma — ölçüm xref 2:69; harekesiz 'ud'u lenâ rabbeke'; sayım 'say 7:134 7-9'; en uzun ortak lemma dizisi 'de'â _ rabb' (dizi 7 134 7 9)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:70 → 7:134', 'kural': "okuma — ölçüm xref 2:70; harekesiz 'ud'u lenâ rabbeke'; sayım 'say 7:134 7-9'; en uzun ortak lemma dizisi 'de'â _ rabb' (dizi 7 134 7 9)", 'not': 'kalıp eşi (sayım).'},
 # blok 138-141
 {'bag': '10:90 → 7:138', 'kural': "okuma — ölçüm xref 10:90; harekesiz 've câveznâ bi-benî isrâ'île'l-bahra'; sayım 'say 7:138 1-4'; en uzun ortak lemma dizisi 'câveze bunayy isrâ'îl bahr' (dizi 7 138 1 4)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '11:16 → 7:139', 'kural': "okuma — ölçüm xref 11:16; harekesiz 've bâtılun mâ kânû ya'melûn'; sayım 'say 7:139 7-10'; en uzun ortak lemma dizisi 'fî bâtıl mâ kâne 'amile' (dizi 7 139 6 10)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:49 → 7:141', 'kural': "okuma — ölçüm xref 2:49; harekesiz 've yestahyûne nisâ'ekum'; sayım 'say 7:141 11-12'; en uzun ortak lemma dizisi 'ibn yestahyî nisâ' fî zâ belâ' min rabb 'azîm' (dizi 7 141 10 18)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '14:6 → 7:141', 'kural': "okuma — ölçüm xref 14:6; harekesiz 've yestahyûne nisâ'ekum'; sayım 'say 7:141 11-12'; en uzun ortak lemma dizisi 'ibn yestahyî nisâ' fî zâ belâ' min rabb 'azîm' (dizi 7 141 10 18)", 'not': 'kalıp eşi (sayım).'},
 # blok 142-143
 {'bag': '3:38 → 7:143', 'kural': "okuma — ölçüm xref 3:38; harekesiz 'rabbuhû qâle rabbi'; sayım 'say 7:143 6-8'; en uzun ortak lemma dizisi 'rabb qâle rabb' (dizi 7 143 6 8)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:260 → 7:143', 'kural': "okuma — ölçüm xref 2:260; harekesiz 'rabbi erinî'; sayım 'say 7:143 8-9'; en uzun ortak lemma dizisi 'rabb eray' (dizi 7 143 8 9)", 'not': 'kalıp eşi (sayım).'},
 # blok 144-147
 {'bag': '30:16 → 7:147', 'kural': "okuma — ölçüm xref 30:16; lemma dizisi eşi 'dizi 7 147 2 5'; en uzun ortak lemma dizisi 'kezzebe âye liqâ' âxir' (dizi 7 147 2 5)", 'not': 'lemma dizisi eşi (sayım).'},
 {'bag': '30:16 → 7:146', 'kural': "okuma — önek kesilmiş 'kezzebû bi-âyâtinâ'; sayım 'say 7:146 32-33 --on'", 'not': 'kalıp eşi (sayım).'},
 # blok 148-150
 {'bag': '20:88 → 7:148', 'kural': "okuma — ölçüm xref 20:88; harekesiz ''iclen ceseden lehû xuvârun'; sayım 'say 7:148 8-11'; en uzun ortak lemma dizisi ''icl cesed _ xuvâr' (dizi 7 148 8 11)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '20:86 → 7:150', 'kural': "okuma — ölçüm xref 20:86; harekesiz 'mûsâ ilâ qavmihî ğadbâne esifen'; sayım 'say 7:150 3-7'; en uzun ortak lemma dizisi 'raca'a mûsâ ilâ qavm ğadbân esif qâle' (dizi 7 150 2 8)", 'not': 'kalıp eşi (sayım).'},
 # blok 151-154
 {'bag': '16:110 → 7:153', 'kural': "okuma — ölçüm xref 16:110; harekesiz 'inne rabbeke min ba'dihâ le-ğafûrun rahîm'; sayım 'say 7:153 9-14'; en uzun ortak lemma dizisi 'inne rabb min ba'd ğafûr rahîm' (dizi 7 153 9 14)", 'not': 'kalıp eşi (sayım).'},
 # blok 155-156
 {'bag': '23:109 → 7:155', 'kural': "okuma — ölçüm xref 23:109; harekesiz 'fe'ğfir lenâ ve'rhamnâ ve ente'; sayım 'say 7:155 36-39'; en uzun ortak lemma dizisi 'ğafera _ rahime _ xayr' (dizi 7 155 36 40)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '23:118 → 7:155', 'kural': "okuma — ölçüm xref 23:118; harekesiz 've ente xayru'; sayım 'say 7:155 39-40'; en uzun ortak lemma dizisi '_ xayr' (dizi 7 155 39 40)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:201 → 7:156', 'kural': "okuma — ölçüm xref 2:201; harekesiz 'd-dunyâ haseneten ve fi'l-âxirati'; sayım 'say 7:156 5-8'; en uzun ortak lemma dizisi 'dunyâ hasene fî âxir' (dizi 7 156 5 8)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '16:122 → 7:156', 'kural': "okuma — ölçüm xref 16:122; harekesiz 'd-dunyâ haseneten'; sayım 'say 7:156 5-6'; en uzun ortak lemma dizisi 'dunyâ hasene' (dizi 7 156 5 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '20:98 → 7:156', 'kural': "okuma — ölçüm xref 20:98; harekesiz 'kulle şey'in'; sayım 'say 7:156 20-21'; en uzun ortak lemma dizisi 'vesi'a kull şey'' (dizi 7 156 19 21)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '40:7 → 7:156', 'kural': "okuma — ölçüm xref 40:7; harekesiz 'vesi'at kulle şey'in'; sayım 'say 7:156 19-21'; en uzun ortak lemma dizisi 'vesi'a kull şey'' (dizi 7 156 19 21)", 'not': 'kalıp eşi (sayım).'},
 # blok 157-158
 {'bag': '39:44 → 7:158', 'kural': "okuma — ölçüm xref 39:44; harekesiz 'lehû mulku's-semâvâti ve'l-ardi'; sayım 'say 7:158 10-13'; en uzun ortak lemma dizisi '_ mulk semâ' ard' (dizi 7 158 10 13)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '35:3 → 7:158', 'kural': "okuma — ölçüm xref 35:3; harekesiz 've'l-ardi lâ ilâhe illâ huve'; sayım 'say 7:158 13-17'; en uzun ortak lemma dizisi 'semâ' ard lâ ilâh illâ _' (dizi 7 158 12 17)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '44:8 → 7:158', 'kural': "okuma — ölçüm xref 44:8; harekesiz 'lâ ilâhe illâ huve yuhyî ve yumîtu'; sayım 'say 7:158 14-19'; en uzun ortak lemma dizisi 'lâ ilâh illâ _ ahyâ emâte' (dizi 7 158 14 19)", 'not': 'kalıp eşi (sayım).'},
 # blok 159-162
 {'bag': '2:57 → 7:160', 'kural': "okuma — ölçüm xref 2:57; harekesiz 'l-menne ve's-selvâ kulû min tayyibâti mâ razaqnâkum ve mâ zalemûnâ ve lâkin kânû enfusehum yazlimûn'; sayım 'say 7:160 31-43'; en uzun ortak lemma dizisi 'zallel 'alâ ğamâm enzele 'alâ menn selvâ ekele min tayyibe mâ razaqa mâ zaleme lâkin kâne nefs zaleme' (dizi 7 160 26 43)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '20:81 → 7:160', 'kural': "okuma — ölçüm xref 20:81; harekesiz 'kulû min tayyibâti mâ razaqnâkum'; sayım 'say 7:160 33-37'; en uzun ortak lemma dizisi 'ekele min tayyibe mâ razaqa' (dizi 7 160 33 37)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:172 → 7:160', 'kural': "okuma — ölçüm xref 2:172; harekesiz 'kulû min tayyibâti mâ razaqnâkum'; sayım 'say 7:160 33-37'; en uzun ortak lemma dizisi 'ekele min tayyibe mâ razaqa' (dizi 7 160 33 37)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:58 → 7:161', 'kural': "okuma — ölçüm xref 2:58; harekesiz 've'dxulu'l-bâbe succeden'; sayım 'say 7:161 13-15'; en uzun ortak lemma dizisi 'zâ qarye ekele min haysu şâ'e' (dizi 7 161 5 10); kalıp lemma dizisi 'daxale bâb sâcid' (dizi 7 161 13 15)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '4:154 → 7:161', 'kural': "okuma — ölçüm xref 4:154; harekesiz 'l-bâbe succeden'; sayım 'say 7:161 14-15'; en uzun ortak lemma dizisi 'daxale bâb sâcid' (dizi 7 161 13 15)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:59 → 7:161', 'kural': "okuma — harekesiz 'qîle lehumu'; sayım 'say 7:161 2-3'; en uzun ortak lemma dizisi 'qâle _' (dizi 7 161 2 3)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '29:34 → 7:161', 'kural': "okuma — harekesiz 'hâzihi'l-qaryete'; sayım 'say 7:161 5-6'; en uzun ortak lemma dizisi 'zâ qarye' (dizi 7 161 5 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:59 → 7:162', 'kural': "okuma — ölçüm xref 2:59; harekesiz 'qavlen ğayra'llezî qîle lehum'; sayım 'say 7:162 5-9'; en uzun ortak lemma dizisi 'qavl ğayr ellezî qâle _' (dizi 7 162 5 9)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '29:34 → 7:162', 'kural': "okuma — ölçüm xref 29:34; harekesiz 'riczen mine's-semâ'i bimâ kânû'; sayım 'say 7:162 12-16'; en uzun ortak lemma dizisi 'ricz min semâ' mâ kâne' (dizi 7 162 12 16)", 'not': 'kalıp eşi (sayım).'},
 # blok 163-165
 {'bag': '12:82 → 7:163', 'kural': "okuma — ölçüm xref 12:82; harekesiz 'l-qaryeti'lletî'; sayım 'say 7:163 3-4'; en uzun ortak lemma dizisi 'qarye ellezî kâne' (dizi 7 163 3 5)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '17:58 → 7:164', 'kural': "okuma — ölçüm xref 17:58; harekesiz ''azâben şedîden'; sayım 'say 7:164 12-13'; en uzun ortak lemma dizisi 'ev mu'azzib 'azâb şedîd' (dizi 7 164 10 13)", 'not': 'kalıp eşi (sayım).'},
 # blok 166-168
 {'bag': '2:65 → 7:166', 'kural': "okuma — ölçüm xref 2:65; harekesiz 'lehumu kûnû qiradeten xâsi'în'; sayım 'say 7:166 8-11'; en uzun ortak lemma dizisi '_ kâne qirade xâsi'' (dizi 7 166 8 11)", 'not': 'kalıp eşi (sayım).'},
 # blok 169-171
 {'bag': '19:59 → 7:169', 'kural': "okuma — ölçüm xref 19:59; harekesiz 'fe-xalefe min ba'dihim xalfun'; sayım 'say 7:169 1-4'; en uzun ortak lemma dizisi 'xalefe min ba'd xalf' (dizi 7 169 1 4)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:63 → 7:171', 'kural': "okuma — ölçüm xref 2:63; harekesiz 'xuzû mâ âteynâkum bi-quvvetin ve'zkurû mâ fîhi le'allekum tetteqûn'; sayım 'say 7:171 11-19'; en uzun ortak lemma dizisi 'exaze mâ âtâ quvve zekere mâ fî le'alle ittaqâ' (dizi 7 171 11 19)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:93 → 7:171', 'kural': "okuma — ölçüm xref 2:93; harekesiz 'xuzû mâ âteynâkum bi-quvvetin'; sayım 'say 7:171 11-14'; en uzun ortak lemma dizisi 'exaze mâ âtâ quvve' (dizi 7 171 11 14)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '2:63 → 7:169', 'kural': "okuma — ayetler arası kalıp 'mâ fîhi' (7:169 / 7:171); harekesiz 'mâ fîhi'; sayım 'say 7:169 32-33'; en uzun ortak lemma dizisi 'mâ fî' (dizi 7 169 32 33)", 'not': 'kalıp eşi (sayım).'},
 # blok 172-174
 {'bag': '10:24 → 7:174', 'kural': "okuma — harekesiz 'nufassilu'l-âyâti'; sayım 'say 7:174 2-3'; en uzun ortak lemma dizisi 'zâ fassale âye' (dizi 7 174 1 3)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '30:28 → 7:174', 'kural': "okuma — harekesiz 'nufassilu'l-âyâti'; sayım 'say 7:174 2-3'; en uzun ortak lemma dizisi 'zâ fassale âye' (dizi 7 174 1 3)", 'not': 'kalıp eşi (sayım).'},
 # blok 175-177
 {'bag': '62:5 → 7:176', 'kural': "okuma — harekesiz 'meselu'l-qavmi'llezîne kezzebû'; sayım 'say 7:176 22-25'; en uzun ortak lemma dizisi 'mesel qavm ellezî kezzebe âye' (dizi 7 176 22 26)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '62:5 → 7:177', 'kural': "okuma — harekesiz 'el-qavmu'llezîne kezzebû'; sayım 'say 7:177 3-5'; en uzun ortak lemma dizisi 'mesel qavm ellezî kezzebe âye' (dizi 7 177 2 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '25:36 → 7:176', 'kural': "okuma — harekesiz 'l-qavmi'llezîne kezzebû bi-âyâtinâ'; sayım 'say 7:176 23-26'; en uzun ortak lemma dizisi 'ellezî kezzebe âye' (dizi 7 176 24 26)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '25:36 → 7:177', 'kural': "okuma — harekesiz 'el-qavmu'llezîne kezzebû bi-âyâtinâ'; sayım 'say 7:177 3-6'; en uzun ortak lemma dizisi 'ellezî kezzebe âye' (dizi 7 177 4 6)", 'not': 'kalıp eşi (sayım).'},
 # blok 178-179
 {'bag': '18:17 → 7:178', 'kural': "okuma — harekesiz 'men yehdi'llâhu fe-huve'; sayım 'say 7:178 1-4'; en uzun ortak lemma dizisi 'men hedâ allâh' (dizi 7 178 1 3)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '25:44 → 7:179', 'kural': "okuma — harekesiz 'ke'l-en'âmi bel hum edallu'; sayım 'say 7:179 24-27'; en uzun ortak lemma dizisi 'na'am bel _ edall' (dizi 7 179 24 27)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '16:108 → 7:179', 'kural': "okuma — harekesiz 'humu'l-ğâfilûn'; sayım 'say 7:179 29-30'; en uzun ortak lemma dizisi '_ ğâfil' (dizi 7 179 29 30); daha uzun lemma dizisi 'zâ _ ğâfil' (dizi 7 179 28 30)", 'not': 'kalıp eşi (sayım).'},
 # blok 180-186
 {'bag': '68:44 → 7:182', 'kural': "okuma — harekesiz 'se-nestedricuhum min haysu lâ ya'lemûn'; sayım 'say 7:182 4-8'; en uzun ortak lemma dizisi 'nestedricu min haysu lâ 'alime' (dizi 7 182 4 8)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '68:45 → 7:183', 'kural': "okuma — harekesiz 've umlî lehum inne keydî metîn'; sayım 'say 7:183 1-5'; lemma dizisi (dizi 7 183 1 5) 2. öğesi önek lemmalı ('lehum'), dizi adı bağda anılmadı", 'not': 'kalıp eşi (sayım; ölçüm esit2 TAM).'},
 {'bag': '77:50 → 7:185', 'kural': "okuma — harekesiz 'fe-bi-eyyi hadîsin ba'dehû yu'minûn'; sayım 'say 7:185 19-22'; en uzun ortak lemma dizisi 'eyy hadîs ba'd âmene' (dizi 7 185 19 22)", 'not': 'kalıp eşi (sayım).'},
 # blok 187-188
 {'bag': '79:42 → 7:187', 'kural': "okuma — harekesiz 'yes'elûneke 'ani's-sâ'ati eyyâne mursâhâ'; sayım 'say 7:187 1-5'; en uzun ortak lemma dizisi 'se'ele 'an sâ'a eyyân mursâ' (dizi 7 187 1 5)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '33:63 → 7:187', 'kural': "okuma — harekesiz 'qul innemâ 'ilmuhâ 'inda'llâhi'; sayım 'say 7:187 28-32'; en uzun ortak lemma dizisi 'qâle innemâ 'ilm 'inde allâh' (dizi 7 187 28 32)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '26:115 → 7:188', 'kural': "okuma — harekesiz 'in ene illâ nezîrun'; sayım 'say 7:188 22-25'; en uzun ortak lemma dizisi 'in _ illâ nezîr' (dizi 7 188 22 25)", 'not': 'kalıp eşi (sayım).'},
 # blok 189-193
 {'bag': '4:1 → 7:189', 'kural': "okuma — harekesiz 'llezî xalaqakum min nefsin vâhidetin'; sayım 'say 7:189 2-6'; en uzun ortak lemma dizisi 'ellezî xalaqa min nefs vâhide' (dizi 7 189 2 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '16:20 → 7:191', 'kural': "okuma — harekesiz 'şey'en ve hum yuxlaqûn'; sayım 'say 7:191 5-7'; daha uzun lemma dizisi (dizi 7 191 3 7) 6. kelime öğesi önek lemmalı ('ve hum'), dizi adı bağda anılmadı", 'not': 'kalıp eşi (sayım).'},
 {'bag': '25:3 → 7:191', 'kural': "okuma — harekesiz 'şey'en ve hum yuxlaqûn'; sayım 'say 7:191 5-7'; daha uzun lemma dizisi (dizi 7 191 3 7) 6. kelime öğesi önek lemmalı ('ve hum'), dizi adı bağda anılmadı", 'not': 'kalıp eşi (sayım).'},
 # blok 194-198
 {'bag': '22:73 → 7:194', 'kural': "okuma — harekesiz 'inne'llezîne ted'ûne min dûni'llâhi'; sayım 'say 7:194 1-6'; en uzun ortak lemma dizisi 'inne ellezî de'â min dûn allâh' (dizi 7 194 1 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '22:46 → 7:195', 'kural': "okuma — harekesiz 'âzânun yesme'ûne bihâ'; sayım 'say 7:195 17-19'; lemma dizisi (dizi 7 195 17 19) 3. öğesi önek lemmalı ('bihâ'), dizi adı bağda anılmadı", 'not': 'kalıp eşi (sayım).'},
 {'bag': '35:13 → 7:197', 'kural': "okuma — harekesiz 've'llezîne ted'ûne min dûnihî'; sayım 'say 7:197 1-4'; en uzun ortak lemma dizisi 'ellezî de'â min dûn' (dizi 7 197 1 4)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '35:13 → 7:194', 'kural': "okuma — harekesiz 'ted'ûne min'; sayım 'say 7:194 3-4'; en uzun ortak lemma dizisi 'ellezî de'â min dûn' (dizi 7 194 2 5)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '22:73 → 7:197', 'kural': "okuma — harekesiz 'ted'ûne min'; sayım 'say 7:197 2-3'; en uzun ortak lemma dizisi 'ellezî de'â min dûn' (dizi 7 197 1 4)", 'not': 'kalıp eşi (sayım).'},
 # blok 199-202
 {'bag': '15:94 → 7:199', 'kural': "okuma — harekesiz 've a'rid 'ani'; sayım 'say 7:199 5-6'; en uzun ortak lemma dizisi 'a'rada 'an' (dizi 7 199 5 6)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '41:36 → 7:200', 'kural': "okuma — harekesiz 've immâ yenzeğanneke mine'ş-şeytâni nezğun fe'ste'iz bi'llâhi innehû'; sayım 'say 7:200 1-8'; en uzun ortak lemma dizisi 'nezeğa min şeytân nezğ ste'iz allâh inne' (dizi 7 200 2 8); ölçüm esit2 BENZER", 'not': 'kalıp eşi (sayım).'},
 {'bag': '41:36 → 7:201', 'kural': "okuma — harekesiz 'mine'ş-şeytâni'; sayım 'say 7:201 7-8'", 'not': 'kalıp eşi (sayım).'},
 # blok 203-206
 {'bag': '45:20 → 7:203', 'kural': "okuma — harekesiz 've hudan ve rahmetun li-qavmin'; sayım 'say 7:203 20-22'; en uzun ortak lemma dizisi 'hudâ rahme qavm' (dizi 7 203 20 22)", 'not': 'kalıp eşi (sayım).'},
 {'bag': '4:148 → 7:205', 'kural': "okuma — harekesiz 'mine'l-qavli'; sayım 'say 7:205 9-10'", 'not': 'kalıp eşi (sayım).'},
 {'bag': '16:49 → 7:206', 'kural': "okuma — harekesiz 'lâ yestekbirûne'; sayım 'say 7:206 5-6'", 'not': 'kalıp eşi (sayım).'},
]}

pa = '/home/claude/repo/bulgular/aday_bulgular.json'
AD = json.load(open(pa, encoding='utf-8'))
AD.pop('AX_araf', None)
onceki = max(x['no'] for v in AD.values() if isinstance(v, list) for x in v if isinstance(x, dict) and 'no' in x)
nos = [x['no'] for x in ARAF]
assert nos == list(range(onceki + 1, onceki + 1 + len(nos))), 'numara sırası kopuk: önceki %d, bu set %s' % (onceki, nos)
AD['AX_araf'] = ARAF
json.dump(AD, open(pa, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
tot = sum(len(v) for v in AD.values() if isinstance(v, list))
print('AX_araf', len(ARAF), ('(%d-%d)' % (nos[0], nos[-1])) if nos else '(boş)', '| toplam aday', tot)

pb = '/home/claude/repo/notlar/okuma_baglantilari.json'
BG = json.load(open(pb, encoding='utf-8'))
BG.update(BAGLAR)
json.dump(BG, open(pb, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('okuma_baglantilari: AS_araf', len(BAGLAR['AS_araf']))
