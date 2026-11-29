_OL = [l.replace('**', '') for l in open('/home/claude/b25/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b25/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol meful\+muhatap\)', _OL[0]).group(0))
for _k, _v in (('_AK1', _AK1),): _MB = _MB.replace('" + %s + "' % _k, _v)
def _pat(n):
    p = list(dict.fromkeys(re.findall(r"\{\{%d\|[^}]*\}\}" % (n - 87), _MB)))
    p = ["'%s'" % x for x in p]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 521",
 "geriye dönük koşu (sûre 7 bölüm 8 kapanışı, komut 'python3 sunum/geriye_donuk.py b23k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 88 89 25'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:88 ve 7:89 esmâ yok; 7:88 lafız yok; 7:89 lafız (4., 13., 24. ve 32. kelime); 7:88 Rab yok; 7:89 Rab (25., 27. ve 34. kelime) (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 88 89 25'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(88, 90)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 88 89 25'): KALAN_P",
 "ölçüm aktör: 7:88 adlı شُعَيْب (8. kelime, rol meful+muhatap) ve adsız karye (13. kelime); 7:89 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:88 soru, nida, şart — COND 1 'e-ve-lev' (19.), EMPH 4 'le-nuxricenneke' (7.), 'le-te'ûdunne' (15.), INTG 1 'e-ve-lev' (19.), VOC 1 'yâ şu'aybu' (8.); "
 "7:89 emir, şart — CERT 1 'qadi'ftereynâ' (1.), COND 1 'in' (6.), IMPV 1 'ftah' (35.), NEG 1 've mâ' (15.)",
 "morph REL ('llezîne' 7:88 3., 've'llezîne' 7:88 9.), LOC ('ma'ake' 7:88 11., 'beynenâ' 7:89 36., 've beyne' 7:89 37.), CIRC ('e-ve-lev' 7:88 19.), T ('ba'de' 7:89 10., 'iz' 7:89 11.), SUB ('en' 7:89 18. ve 22.), EXP ('illâ' 7:89 21.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:89 ★★★ (kaynak n, z=3,14); 7:88 yıldız yok",
 "fâsıla: 7:87 ن → 7:88 ن (" + _F[0] + ") → 7:89 ن (" + _F[1] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:88 xref yok; 7:89 5:25, 10:85, 81:29 (emsal olarak basıldı), 6:80, 6:128 (basılmış), okunmuş 2 ayet",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:88 'qâle mele' ellezî istekbere min qavm' süzgeç GEÇER, 'qâle mele' ellezî' süzgeç GEÇER, ''âde fî mille' süzgeç GEÇMEZ; "
 "7:89 'ifterâ 'alâ allâh kezib' süzgeç GEÇER, ''âde fî mille' süzgeç GEÇMEZ; sûre içi eşler — 7:37, 7:66, 7:75, 7:88 ve 7:89 (basılmış) ve basılmamış eşler",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:88 adlı 'şu'aybu' (8.) ve adsız 'qaryetinâ' (13.); 3MS ('qâle' 1. kelime — fiil uyumu, fail 2. kelime; 'qâle' 18. kelime — gönderge 'şu'aybu' 8. kelime; ek 'qavmihî' — gönderge 'şu'aybu' 8. kelime), 3MP ('stekberû' — gönderge 'llezîne' 3. kelime; 'âmenû' — söz içi, gönderge 'llezîne' 9. kelime), "
 "söz içi konuşan 1P ('le-nuxricenneke', 'kunnâ'; ekler 'qaryetinâ', 'milletinâ'), söz içi muhatap 2MS eki ('le-nuxricenneke', 'ma'ake'), söz içi muhatap 2MP ('le-te'ûdunne'); "
 "7:89 söz içi konuşan 1P ('ftereynâ', ''udnâ', 'ne'ûde', 'tevekkelnâ'; ekler 'necceyena', 'lenâ', 'rabbunâ', 'rabbunâ', 'rabbene', 'beynenâ', 'qavminâ'), söz içi muhatap 2MP eki ('milletikum'), 3MS ('necceyena' — fiil uyumu, fail 13. kelime; 'yekûnu' — fiil uyumu, fail 19. kelime; 'yeşâ'e' — fiil uyumu, fail 24. kelime; 'vesi'a' — fiil uyumu, fail 27. kelime), "
 "3FS eki ('minhâ' — gönderge 'milletikum' 9. kelime; 'fîhâ' — gönderge 'milletikum' 9. kelime), söz içi muhatap 2MS ('ftah'; zamir 've ente')",
 "7:88-89 gönderge zinciri: 7:88 'qâle' (18. kelime) göndergesi 'şu'aybu' (8. kelime); 7:89 söz 7:88'den sürüyor; 7:89 'minhâ' ve 'fîhâ' göndergesi 'milletikum' (9. kelime) (okuma)",
 "edilgen: 7:88 ve 7:89 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:88 söz içi 7-17. kelime ('qâle' 1. kelime ardından; ayet içinde kapanır) ve 19-21. kelime ('qâle' 18. kelime ardından; ayet sonunda kapanmıyor); 7:89 söz sürüyor (7:88 19. kelimeden, 1-42. kelime; 42. kelimede kapanır); "
 "REM sapması 7:89 (15. kelime) — söz içi 've', olumsuz cümle başı; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 88 89 25' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:88 've'llezîne' (9.) CONJ, 'e-ve-lev' (19.) CIRC; 7:89 've mâ' (15.) REM, 've beyne' (37.) CONJ, 've ente' (40.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:88 ve 7:89 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 88 89 25'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 2 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:88 (yok), 7:89 (81:29, 10:85, 5:25); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:88 قول ×2; 7:89 أله ×4, بين ×2, ربب ×3, شيأ ×2, عود ×2, فتح ×2; ayetler arası kalıp 'fî millet' (7:88, 7:89) — lemma dizisi 'dizi 7 88 15 17' / 'dizi 7 89 7 9'; dönme kalıbı, bağ kurulmadı (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:88 söz açılır, söz kapanır, söz açılır, şart → cevap (COND 'lev' 19. kelime; cevap mahzuf), muhatap geçişi 2MS → 2MP, şahıs geçişi 3 → 1, şahıs sayısında toplam farkı (1P 5 · 3. şahıs 7 — ölçüm baskın 1), edim geçişi emir, şart → soru, nida, şart; "
 "7:89 söz kapanır, şart → cevap (COND 'in' 6. kelime; cevap 'qadi'ftereynâ' 1. kelime — öne alınmış), muhatap geçişi 2MP → 2MS, şahıs geçişi yok, edim geçişi soru, nida, şart → emir, şart; ölçüm iltifât 7:88-89 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:88 'qâle'l-mele'u'llezîne'stekberû' — fiil, belirli fail ve ilgi zamiri ile sıla fiili (morph PERF + N + REL + PERF); 7:88 've'llezîne âmenû ma'ake' — bağlaç, ilgi zamiri, sıla fiili ve mekân zarfı (morph CONJ + REL + PERF + LOC); "
 "7:89 'qadi'ftereynâ 'ala'llâhi kezîben' — kesinlik edatı, fiil, harf-i cer ve nekre nesne (morph CERT + PERF + P + PN + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:88 1-6. kelime — 7:75 ile harekesiz eş (sayım: 'say 7:88 1-6'; sûre içi basılmış); 7:89 21-24. kelime — 81:29 ile harekesiz eş (sayım: 'say 7:89 21-24'); "
 "7:89 21-25. kelime — 81:29 ile lemma dizisi eşi (sayım: 'dizi 7 89 21 25'); 7:89 31-34. kelime — 10:85 ile harekesiz eş (sayım: 'say 7:89 31-34'); 7:89 36-37. kelime — 5:25 ile harekesiz eş (sayım: 'say 7:89 36-37'); 7:89 36-38. kelime — 5:25 ile lemma dizisi eşi (sayım: 'dizi 7 89 36 38'); "
 "7:88 kök قول ikilemesi; 7:89 kök أله, بين, ربب, شيأ, عود ve فتح ikilemesi; geniş eşli sayımlar: 'say 7:88 1-6'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 25'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'illâ en yeşâ'e'llâhu' 7:89 'Allah dilemedikçe' / 81:29 'Allah dilemedikçe' (emsal metninde) — çakışma değil ('say 7:89 21-25' korpusta 1, 'dizi 7 89 21 25' 81:29 ile eş — 'rabbunâ' / 'rabbu'l-'âlemîn' tamlama farkı); "
 "'llâhi tevekkelnâ rabbene' 7:89 'Allah'a dayandık' / 10:85 'Allah'a dayandık' (emsal metninde) — çakışma değil (daraltılmış kalıp — ''alâ' öneki dışarıda); "
 "'beynenâ ve beyne' 7:89 'bizimle kavmimiz arasında' / 5:25 'bizimle fâsıklar kavmi arasını' (emsal metninde) — çakışma — tam okuma sonu (bulunma eki / belirtme eki — fiil yönetimi farkı); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:88 'qâle' PERF (1. kelime) — meal 'dedi'; 'stekberû' PERF — meal 'büyüklenen'; 'le-nuxricenneke' IMPF IND ('le' ile) — meal 'çıkaracağız'; 'âmenû' PERF — meal 'iman edenleri'; 'le-te'ûdunne' IMPF IND ('le' ile) — meal 'döneceksiniz'; 'qâle' PERF (18. kelime) — meal 'Dedi'; 'kunnâ' PERF ('lev' ile) — meal 'olsak'; "
 "7:89 'qadi'ftereynâ' PERF ('qad' ile) — meal 'uydurmuş oluruz'; ''udnâ' PERF ('in' ile) — meal 'dönersek'; 'necceyena' PERF ('iz' ile) — meal 'kurtardıktan'; 'yekûnu' IMPF IND ('mâ' ile) — meal 'olmaz'; 'ne'ûde' IMPF SUBJ ('en' ile) — meal 'dönmemiz'; 'yeşâ'e' IMPF SUBJ ('illâ en' ile) — meal 'dilemedikçe'; 'vesi'a' PERF — meal 'kuşattı'; 'tevekkelnâ' PERF — meal 'dayandık'; 'ftah' IMPV — meal 'hüküm ver'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'stekberû', 'âmenû' PERF 7:88'de sıfat-fiil ('-en', '-enleri') ile; 'le-nuxricenneke', 'le-te'ûdunne' IMPF 7:88'de gelecek zaman ('-acağız', '-eceksiniz') ile; 'kunnâ' PERF 7:88'de şart ('-sak') ile; "
 "'qadi'ftereynâ' PERF 7:89'da geniş zamanlı birleşik çekim ('-muş oluruz') ile; ''udnâ' PERF 7:89'da şart ('-ersek') ile; 'necceyena' PERF 7:89'da zarf-fiil ('-dıktan') ile; 'yekûnu' IMPF 7:89'da olumsuz geniş zaman ('-maz') ile; 'ne'ûde' IMPF 7:89'da isim-fiil ('-memiz') ile; 'yeşâ'e' IMPF 7:89'da zarf-fiil ('-medikçe') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'in' (COND: '-sek' / 'Eğer') — çakışma değil (şart eki ve şart edatı karşılığı); 'iz' (T: '-dıktan' / 'ki') — çakışma değil (zaman zarfı, zarf-fiil ve bağlaç karşılığı); 'mâ' (NEG: olumsuzluk eki / 'yok') — çakışma değil (fiil ve varlık olumsuzluğu); 've' (CONJ: '-le' / 've' / karşılıksız / 'da' / 'de') — çakışma değil (atıf, 'arasında' kalıbında '-le'); 'bi' ('ile' / '-le' / bulunma eki / yönelme eki) — çakışma değil (fiil yönetimi, araç); 'fî' (yönelme eki / bulunma eki) — çakışma değil (dönme fiilinin yönetimi, yer); 'hâ' ('ona' / 'ondan' / 'onu' / 'onun') — çakışma değil (çekim ve tamlama); 'hî' (iyelik eki / 'O'na' / karşılıksız) — çakışma değil (tamlama, tümleç, ilgi zamirine dönen zamir); 'nâ' ('bizi' / 'bizim' / 'bizimle' / iyelik eki) — çakışma değil (nesne, tamlama, 'arasında' kalıbı)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 88 89 25'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:88 ve 7:89 tarayıcı vermedi (cipa_tarama7_adaylari.json); 7:89 'vesi'a rabbunâ kulle şey'in 'ilmen' — çıpa değil: bilgiyle kuşatma, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:88 karşıt çift yok; 7:89 ('kezîben' / 'bi'l-haqqi'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök قوم 7:88 ('qavmihî') ve 7:89 ('qavminâ') ile bölüm içi; kök عود 7:88 ('le-te'ûdunne') ve 7:89 (''udnâ', 'ne'ûde') ile bölüm içi; kök ملل 7:88 ('milletinâ') ve 7:89 ('milletikum') ile bölüm içi; kök كون 7:88 ('kunnâ') ve 7:89 ('yekûnu') ile bölüm içi; "
 "bölümün önceki bloğuyla ortak kökler: أله (7:85, 7:86, 7:87 / 7:89), أمن (7:85, 7:86, 7:87 / 7:88), بعد (7:85 / 7:89), بين (7:85, 7:87 / 7:89), خير (7:85, 7:87 / 7:89), ربب (7:85 / 7:89), شيأ (7:85 / 7:89), قول (7:85 / 7:88), قوم (7:85 / 7:88, 7:89), كلل (7:86 / 7:89), كون (7:85, 7:86, 7:87 / 7:88, 7:89); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 9-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 24, 25 ve 26; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b25/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 88 89 25'; lem_bozuk.py 25 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 88 89 → AYN_SONUC; sunum/bolum4_kurallar.py 88 89 25 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 88 89 25 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 45)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 25 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('qâle', 'mele'', 'ellezî', 'istekbere', 'min', 'qavm', ''âde', 'fî', 'mille', 'ifterâ', ''alâ', 'allâh', 'kezib', 'illâ', 'en', 'şâ'e', 'rabb', 'tevekkel' (morph LEM ham biçim), 'beyn'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
