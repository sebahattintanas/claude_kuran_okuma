_OL = [l.replace('**', '') for l in open('/home/claude/b35/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b35/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol fail\+muhatap\)', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK4 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[3]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 137, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta sunum/yasakli.sh IZIN'e ('ariza_7_138_141.txt', 'ilk, evvel') çifti — bölüm 10 denetimi kuralı 10: kök anlamı araç çıktısı aynen (7:141 'âl' kökü أول gloss taraması); bölüm 12 kapanışında sunum/bolum48_kurallar.py (kural 1-5) eklendi, sunum/geriye_donuk.py ve mutasyon_sina buna göre güncellendi — önceki commit'te, kapanış mutasyon sınaması 507 / 507; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 609",
 "geriye dönük koşu (sûre 7 bölüm 12 kapanışı, komut 'python3 sunum/geriye_donuk.py b34k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 138 141 35'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:138-141 esmâ yok; 7:140 lafız (3. kelime); 7:138, 7:139 ve 7:141 lafız yok; 7:141 Rab (17. kelime); 7:138, 7:139 ve 7:140 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 138 141 35'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(138, 142)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 138 141 35'): KALAN_P",
 "ölçüm aktör: 7:138 adlı İsrâil (3. kelime, mecrur) ve Mûsâ (13. kelime, fail+muhatap); 7:141 adlı Firavun (5. kelime, mecrur); 7:139 ve 7:140 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:138 emir, nida — IMPV 1 'ic'al' (14.), VOC 1 'yâ mûsâ' (13.); 7:139 haber — kip yok, biçim DIKKAT; 7:140 soru — INTG 1 'e-ğayra' (2.); 7:141 haber — kip yok",
 "morph SUB ('kemâ' 7:138 17.), ACC ('innekum' 7:138 21., 'inne' 7:139 1.), ATT ve DEM ('hâ'ulâ'i' 7:139 2.), REL ('mâ' 7:139 4. ve 8.), CIRC ('ve huve' 7:140 6.), T ('ve iz' 7:141 1.), DEM, DIST ve ADDR ('zâlikum' 7:141 14.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:140 ★ (kaynak allah, z=1,69); 7:138, 7:139 ve 7:141 yıldız yok",
 "fâsıla: 7:137 ن → 7:138 ن (" + _F[0] + ") → 7:139 ن (" + _F[1] + ") → 7:140 ن (" + _F[2] + ") → 7:141 م (" + _F[3] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:138 10:90 (emsal olarak basıldı), okunmuş 1 ayet; 7:139 11:16 (emsal olarak basıldı); 7:140 6:14, 6:164 (basılmış), okunmuş 1 ayet; 7:141 2:49, 14:6 (emsal olarak basıldı), okunmamış 1 ayet (sûre içi 1); ölçüm esit2 7:141 → 2:49 (oran 0,9518, kademe YAKIN)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:139 'mâ kâne 'amile' süzgeç GEÇER; 7:141 'qutillu ibn yestahyî nisâ'' süzgeç GEÇER, 'yesûmu sû' 'azâb' süzgeç GEÇMEZ; 7:138 ve 7:140 nakarat3 kalıbı yok; sûre içi eşler — okunmamış 4 ayet (sûre içi 4)",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:138 adlı 'isrâ'île' (3.), 'mûsâ' (13.); konuşan 1P ('ve câveznâ'), 3MP ('fe-etev', 'qâlû' — gönderge 'bi-benî' 2. kelime; 'ya'kufûne' — gönderge 'qavmin' 7. kelime; ek 'lehum'), söz içi muhatap 2MS ('ic'al'), söz içi konuşan 1P eki ('lenâ'), 3MS ('qâle' — gönderge 'mûsâ' 13. kelime), söz içi muhatap 2MP ('techelûn'; ek 'innekum'); "
 "7:139 söz içi 3MP ('kânû', 'ya'melûn' — gönderge 'hâ'ulâ'i' 2. kelime; zamir 'hum'), söz içi 3MS eki ('fîhi' — gönderge 'mâ' 4. kelime); "
 "7:140 3MS ('qâle' — gönderge 7:138 13. kelime), söz içi konuşan 1S ('ebğîkum'), söz içi muhatap 2MP eki ('ebğîkum', 'faddalekum'), söz içi 3MS ('faddalekum' — gönderge 'llâhi' 3. kelime; zamir 'huve'); "
 "7:141 adlı 'fir'avne' (5.); konuşan 1P ('enceynâkum'), muhatap 2MP eki ('enceynâkum', 'yesûmûnekum', 'ebnâ'ekum', 'nisâ'ekum', 'rabbikum'), 3MP ('yesûmûnekum', 'yuqattilûne', 've yestahyûne' — gönderge 'âli' 4. kelime)",
 "7:138-141 gönderge zinciri: 7:138 3MP göndergesi 'bi-benî' ve 'qavmin'; 7:139 3MP göndergesi 'hâ'ulâ'i'; 7:140 'qâle' göndergesi 7:138 'mûsâ'; 7:141 3MP göndergesi 'âli' (okuma)",
 "edilgen: 7:139 'mutebberun' (3. kelime; II. bab edilgen ortaç — isim); 7:138-141 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:138 söz içi 13-19. kelime ('qâlû' 12. kelime ardından; 19. kelimede kapanır), söz içi 21-23. kelime ('qâle' 20. kelime ardından; ayet sonunda kapanmıyor); 7:139 söz sürüyor (7:138 21. kelimeden; 1-10. kelime; 10. kelimede kapanır); 7:140 söz içi 2-9. kelime ('qâle' 1. kelime ardından; 9. kelimede kapanır); 7:141 söz yok (hitap — konuşan 1P); "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 138 141 35' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:138 've câveznâ' (1.) CONJ, 'fe-etev' (5.) REM; 7:139 've bâtılun' (7.) CONJ; 7:140 've huve' (6.) CIRC; 7:141 've iz' (1.) REM, 've yestahyûne' (11.) CONJ, 've fî' (13.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:138 ◈K بحر ('l-bahra' 4. kelime — K1); 7:141 ◈B حيي ('yestahyûne' 11. kelime — B4); 7:139 ve 7:140 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 138 141 35'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 4 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:138 (10:90), 7:139 (11:16), 7:140 (yok), 7:141 (2:49, 14:6); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:138 أله ×2, قول ×2, قوم ×2; 7:140 أله ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:138 bölüm açılışı, söz açılır, söz kapanır, söz açılır, muhatap 2MS, muhatap geçişi 2MS → 2MP, şahıs geçişi yok, edim geçişi haber → emir, nida; 7:139 söz kapanır, şahıs geçişi yok, edim geçişi emir, nida → haber; "
 "7:140 söz açılır, söz kapanır, şahıs geçişi yok, edim geçişi haber → soru; 7:141 şahıs sayısında toplam farkı (2MP 5 · 3. şahıs 6 — kelime başına 5 / 3; ölçüm baskın 3), şahıs geçişi yok, edim geçişi soru → haber; ölçüm iltifât 7:138-141 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:138 'ic'al lenâ ilâhen kemâ lehum âlihetun' — emir, fayda tümleci, nesne ve benzetme edatlı isim cümlesi (morph IMPV + P + N + P + SUB + P + N); 7:140 'e-ğayra'llâhi ebğîkum ilâhen' — soru edatıyla öne alınmış istisna ismi ve muzâri (morph INTG + N + PN + IMPF + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:138 1-4. kelime — 10:90 ile harekesiz eş, 7:138 ile açılıyor (sayım: 'say 7:138 1-4'); 7:139 7-10. kelime — 11:16 ile harekesiz eş (sayım: 'say 7:139 7-10'); 7:139 6-10. kelime — 11:16 ile lemma dizisi eşi (sayım: 'dizi 7 139 6 10'); 7:141 10-18. kelime — 2:49 ve 14:6 ile lemma dizisi eşi (sayım: 'dizi 7 141 10 18'); "
 "7:138 kök أله, قول ve قوم ikilemesi; 7:140 kök أله ikilemesi; geniş eşli sayımlar: 'say 7:139 8-10'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 35'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'ve câveznâ bi-benî isrâ'île'l-bahra' 7:138 'İsrâiloğullarını denizden geçirdik' / 10:90 'İsrâiloğullarını denizden geçirdik' (emsal metninde) — çakışma değil; "
 "'ve bâtılun mâ kânû ya'melûn' 7:139 've işlemekte oldukları şey geçersizdir' / 11:16 've işlemekte oldukları şey geçersizdir' (emsal metninde) — çakışma değil; "
 "'mâ kânû ya'melûn' 7:139 'işlemekte oldukları şey' / 11:16 'işlemekte oldukları şey' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "'ve yestahyûne nisâ'ekum' 7:141 've kadınlarınızı sağ bırakıyorlardı' / 2:49 'kadınlarınızı sağ bırakıyorlardı' (emsal metninde) — çakışma — tam okuma sonu (atıf 've' karşılığı emsalde virgül); "
 "'ve yestahyûne nisâ'ekum' 7:141 've kadınlarınızı sağ bırakıyorlardı' / 14:6 'kadınlarınızı sağ bırakıyorlardı' (emsal metninde) — çakışma — tam okuma sonu (atıf 've' karşılığı emsalde virgül); "
 "'ve fî zâlikum' 7:141 'Bunda' / 2:49 'Bunda' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "'ve fî zâlikum' 7:141 'Bunda' / 14:6 'Bunda' (emsal metninde) — çakışma değil (daraltılmış kalıp); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:138 've câveznâ' PERF — meal 'geçirdik'; 'fe-etev' PERF — meal 'vardılar'; 'ya'kufûne' IMPF IND — meal 'kapanıp duran'; 'qâlû' PERF — meal 'Dediler'; 'ic'al' IMPV — meal 'kıl'; 'qâle' PERF — meal 'Dedi'; 'techelûn' IMPF IND — meal 'cahillik eden'; "
 "7:139 'kânû' PERF ('mâ' ile) — meal 'oldukları'; 'ya'melûn' IMPF IND — meal 'işlemekte'; 7:140 'qâle' PERF — meal 'Dedi'; 'ebğîkum' IMPF IND ('e' ile) — meal 'arayayım'; 'faddalekum' PERF ('ve' CIRC ile) — meal 'kılmışken'; "
 "7:141 'enceynâkum' PERF ('iz' ile) — meal 'kurtarmıştık'; 'yesûmûnekum' IMPF IND — meal 'tattırıyor'; 'yuqattilûne' IMPF IND — meal 'öldürüyor'; 've yestahyûne' IMPF IND — meal 'sağ bırakıyorlardı'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'ya'kufûne' IMPF 7:138'de sıfat-fiil ('-an') ile; 'techelûn' IMPF 7:138'de sıfat-fiil ('-en') ile; 'kânû' PERF 7:139'da sıfat-fiil ('-dukları') ile; 'ya'melûn' IMPF 7:139'da isim-fiil ('-mekte') ile; 'ebğîkum' IMPF 7:140'ta istek kipi ('-ayım') ile; 'faddalekum' PERF 7:140'ta zarf-fiil ('-mışken') ile; "
 "'enceynâkum' PERF 7:141'de miş'li geçmiş ('-mıştık') ile; 'yesûmûnekum', 'yuqattilûne', 've yestahyûne' IMPF 7:141'de geçmişte süreklilik ('-ıyor', '-üyor', '-ıyorlardı') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): bölüm açılışı — eş edatlar bu blokta",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 138 141 35'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:138-141 tarayıcı vermedi (cipa_tarama7_adaylari.json) — anlatı, söz ve hitap, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:138-141 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök أله 7:138 ('ilâhen', 'âlihetun') ve 7:140 ('llâhi', 'ilâhen') ile bölüm içi; kök قول 7:138 ('qâlû', 'qâle') ve 7:140 ('qâle') ile bölüm içi; kök بني 7:138 ('bi-benî') ve 7:141 ('ebnâ'ekum') ile bölüm içi; bölümün önceki bloklarıyla ortak kökler: yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 13-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 35, 36 ve 37; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b35/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 138 141 35'; lem_bozuk.py 35 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 138 141 → AYN_SONUC; sunum/bolum4_kurallar.py 138 141 35 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 138 141 35 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 49)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 35 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('câveze', 'bunayy' (morph LEM ham biçim), 'isrâ'îl', 'bahr', 'bâtıl', 'mâ', 'kâne', ''amile', 'yesûmu' (morph LEM ham biçim), 'sû'', ''azâb', 'qutillu' (morph LEM ham biçim), 'ibn', 'yestahyî' (morph LEM ham biçim), 'nisâ'', 'fî', 'zâ', 'belâ'', 'min', 'rabb', ''azîm'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]

