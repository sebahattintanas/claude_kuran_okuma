_OL = [l.replace('**', '') for l in open('/home/claude/b46/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b46/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 171, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 7 bölüm 16 kapanışı (bekleyen_ariza_7_b45.txt) araçları — yeni sunum/bolum52_kurallar.py (kural 1-5), sunum/geriye_donuk.py bolum52 satırı, sunum/mutasyon_sina.py b52 sınamaları — kapanış commit'inde; mutasyon sınaması 547 / 547; "
 "basilan satır sayısı (blok anı): 672",
 "geriye dönük koşu (sûre 7 bölüm 16 kapanışı, komut 'python3 sunum/geriye_donuk.py b45k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 172 174 46'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:172-174 esmâ yok (yamalar/esma_el_7_172_174.txt — kayıt yok); 7:172 Rab (3. ve 14. kelime); 7:172-174 lafız yok; 7:173 ve 7:174 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 172 174 46'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(172, 175)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 172 174 46'): KALAN_P",
 "ölçüm aktör: 7:172 adlı Âdem (6. kelime; rol mecrur); 7:173 ve 7:174 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:172 soru — INTG 1 'e' (13.), biçim DIKKAT; 7:173 soru — INTG 1 'e' (12.); 7:174 haber — kip yok",
 "morph CONJ ('ve' 7:172 1. ve 10., 'ev' 7:173 1., 've' 7:173 8.), T ('iz' 7:172 1., 'yevme' 7:172 20.), ANS ('belâ' 7:172 16.), SUB ('en' 7:172 18.), ACC ('innâ' 7:172 22., 'innemâ' 7:173 3., 'le'allehum' 7:174 4.), PREV ('mâ' 7:173 3.), ATT + DEM ('hâzâ' 7:172 25.), SUP ('fe' 7:173 12.), REL ('mâ' 7:173 13.), REM ('ve' 7:174 1. ve 4.), DEM ('kezâlike' 7:174 1.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:172, 7:173 ve 7:174 yıldız yok",
 "fâsıla: 7:171 ن → 7:172 ن (" + _F[0] + ") → 7:173 ن (" + _F[1] + ") → 7:174 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:172 6:19 (basılmış); 7:173 xref yok; 7:174 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:172 nakarat3 kalıbı yok; 7:173 'ehleke bi-mâ fe'ale' süzgeç GEÇMEZ; 7:174 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:172 3MS ('exaze' — fiil uyumu, fail 3. kelime; 've eşhedehum' — gönderge 'rabbuke' 3. kelime), muhatap 2MS eki ('rabbuke'), 3MP ekleri ('zuhûrihim', 'zurriyyetehum', 'eşhedehum', 'enfusihim' — gönderge 'benî' 5. kelime), 3MP ('qâlû' — gönderge 'benî' 5. kelime), söz içi konuşan 1S ('e-lestu'), 1P ('şehidnâ', 'kunnâ'; ek 'innâ'), muhatap 2MP ('teqûlû'; söz içi ek 'bi-rabbikum'); "
 "7:173 muhatap 2MP ('teqûlû'), söz içi 3MS ('eşreke' — fiil uyumu, fail 5. kelime; 'fe'ale' — fiil uyumu, fail 15. kelime), konuşan 1P ('ve kunnâ'; ekler 'âbâunâ', 'e-fe-tuhlikunâ'), 3MP eki ('ba'dihim' — gönderge 'âbâunâ' 5. kelime), muhatap 2MS ('e-fe-tuhlikunâ'); 7:174 konuşan 1P ('nufassilu'), 3MP ('ve le'allehum', 'yerci'ûn' — tartışmalı; gönderge 7:172 5. kelime)",
 "7:172-174 gönderge zinciri: 7:172 3MS göndergesi 'rabbuke', 3MP göndergesi 'benî'; 7:173 3MP göndergesi 'âbâunâ'; 7:174 3MP göndergesi 7:172 5. kelime (okuma)",
 "edilgen: 7:172, 7:173 ve 7:174 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:172 söz fiili olmadan söz biçimli içerik 13-14. kelime — A3'e '(söz biçimli içerik, 13. kelimeden)', A4'te 'söz açılır' / 'söz kapanır' yazılmadı; 7:172 söz içi 16-17. kelime ('qâlû' ardından) ve 22-26. kelime ('teqûlû' ardından) — söz biçimli içerik nedeniyle 7:172 A4'üne söz açılış kaydı yazılmadı, cevap 'belâ' A4'te soru → cevap kaydıyla; 7:173 söz içi 3-15. kelime ('teqûlû' ardından; ayet içinde kapanır); 7:174 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 172 174 46' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:172 've iz' (1.) CONJ, 've eşhedehum' (10.) CONJ; 7:173 've kunnâ' (8.) CONJ, 'e-fe-tuhlikunâ' (12.) SUP; 7:174 've kezâlike' (1.) REM, 've le'allehum' (4.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:172 ◈K يوم ('yevme' 20. kelime — K2)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 172 174 46'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:172 (yok), 7:173 (yok), 7:174 (10:24, 30:28); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:172 ربب ×2, شهد ×2, قول ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:172 bölüm açılışı, muhatap 2MS, muhatap geçişi 2MS → 2MP, soru → cevap (ayet içi), şahıs geçişi 2 → 3, edim geçişi emir → soru; 7:173 söz açılır, söz kapanır (ayet içi), muhatap 2MS, muhatap geçişi 2MP → 2MS, şahıs sayısında toplam farkı, şahıs geçişi 3 → 1, edim geçişi soru → soru; 7:174 şahıs geçişi 1 → 3, edim geçişi soru → haber; ölçüm iltifât 7:172-174 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:172 'e-lestu bi-rabbikum' — nefy fiili 'leyse' ve zâid 'bi' ile haber (morph INTG + V + P); 7:173 'innemâ eşreke' — kasr (morph ACC + PREV)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:174 2-3. kelime — 10:24 ve 30:28 ile harekesiz eş (sayım: 'say 7:174 2-3'); 7:174 1-3. kelime — 10:24 ve 30:28 ile lemma dizisi eşi (sayım: 'dizi 7 174 1 3'); 7:173 12-14. kelime — lemma dizisi eşi (sayım: 'dizi 7 173 12 14'); "
 "7:172 kök ربب, شهد ve قول ikilemesi; geniş eşli sayımlar: GENIS_YOK",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 46'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'nufassilu'l-âyâti' 7:174 'âyetleri böyle ayrıntılı açıklıyoruz' / 10:24 'âyetleri işte böyle ayrıntılıyoruz' (emsal metninde) — çakışma — tam okuma sonu (emsalde 'işte' farkı ve fiil 'ayrıntıla-'; emsaller arası: 10:24 'ayrıntılıyoruz' / 30:28 'açıklıyoruz'); "
 "'l-âyâti' 7:174 'âyetleri' / 30:28 'âyetleri' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'nufassilu'l-âyâti' fiil karşılığı emsalde 'açıklıyoruz', bayt eşit; 'nufassilu' 30:28 fiil satırı yok — emsal fiili 'açıklıyoruz' karşılık gövdesi 'ayrıntılı açıkla-' ile kesişmiyor, fark 10:24 satırında; emsaller arası: 10:24 'ayrıntılıyoruz' / 30:28 'açıklıyoruz'); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:172 'exaze' PERF — meal 'almış'; 've eşhedehum' PERF — meal 'tutmuştu'; 'e-lestu' PERF — meal 'değil'; 'qâlû' PERF — meal 'Dediler'; 'şehidnâ' PERF — meal 'olduk'; 'teqûlû' IMPF SUBJ — meal 'demeyesiniz'; 'kunnâ' PERF — meal 'habersizdik'; "
 "7:173 'teqûlû' IMPF SUBJ — meal 'demeyesiniz'; 'eşreke' PERF — meal 'koştu'; 've kunnâ' PERF — meal 'soyduk'; 'e-fe-tuhlikunâ' IMPF IND — meal 'edeceksin'; 'fe'ale' PERF — meal 'yaptıkları'; 7:174 'nufassilu' IMPF IND — meal 'açıklıyoruz'; 'yerci'ûn' IMPF IND — meal 'dönerler'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'exaze' PERF 7:172'de '-mış' ile; 've eşhedehum' PERF 7:172'de '-muştu' ile; 'e-lestu' PERF 7:172'de 'değil' (şimdiki zaman) ile; 'şehidnâ' PERF 7:172'de '-duk' ile; 'teqûlû' IMPF SUBJ 7:172'de istek ('-yesiniz') ile; 'kunnâ' PERF 7:172'de '-dik' ile; "
 "'teqûlû' IMPF SUBJ 7:173'te istek ('-yesiniz') ile; 've kunnâ' PERF 7:173'te '-duk' ile; 'e-fe-tuhlikunâ' IMPF 7:173'te gelecek zaman ('-eceksin') ile; 'fe'ale' PERF 7:173'te sıfat-fiil ('-tıkları') ile; 'nufassilu' IMPF 7:174'te şimdiki zaman ('-ıyoruz') ile; 'yerci'ûn' IMPF 7:174'te geniş zaman ('-erler') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): bölüm açılışı — eş edatlar bu blokta",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 172 174 46'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:172-174 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:172-174 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök قول 7:172 ('qâlû', 'teqûlû') ve 7:173 ('teqûlû') ile blok içi; kök كون 7:172 ('kunnâ') ve 7:173 ('ve kunnâ') ile blok içi; kök ذرر 7:172 ('zurriyyetehum') ve 7:173 ('zurriyyeten') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 17-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 46, 47 ve 48; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b46/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 172 174 46'; lem_bozuk.py 46 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 172 174 → AYN_SONUC; sunum/bolum4_kurallar.py 172 174 46 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 172 174 46 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 53)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 46 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('inne', 'kâne', ''an', 'zâ', 'ğâfil', 'ehleke', 'mâ', 'fe'ale', 'fassale', 'âye', 'le'alle', 'raca'a'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
