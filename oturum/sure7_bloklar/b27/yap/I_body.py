_OL = [l.replace('**', '') for l in open('/home/claude/b27/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b27/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _pat(n):
    p = list(dict.fromkeys(re.findall(r"\{\{%d\|[^}]*\}\}" % (n - 93), _MB)))
    p = ["'%s'" % x for x in p]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi; bölüm 9 kapanışında sunum/bolum45_kurallar.py (kural 1-5) eklendi, sunum/geriye_donuk.py ve mutasyon_sina buna göre güncellendi — önceki commit'te, kapanış mutasyon sınaması 475 / 475; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 530",
 "geriye dönük koşu (sûre 7 bölüm 9 kapanışı, komut 'python3 sunum/geriye_donuk.py b26k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 94 96 27'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:94-96 esmâ yok; 7:94-96 lafız yok; 7:94-96 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 94 96 27'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(94, 97)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 94 96 27'): KALAN_P",
 "ölçüm aktör: 7:94 adsız karye (4. kelime); 7:95 aktör yok; 7:96 adsız karye (4. kelime)",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:94 haber — NEG 1 've mâ' (1.), RES 1 'illâ' (7.), biçim HASR; 7:95 haber — CERT 1 'qad' (9.), NEG 1 'lâ' (17.); 7:96 şart — COND 1 've lev' (1.), EMPH 1 'le-fetahnâ' (7.)",
 "morph ACC ('le'allehum' 7:94 12., 'enne' 7:96 2.), INC ('hattâ' 7:95 6.), CIRC ('ve hum' 7:95 16.), AMD ('ve lâkin' 7:96 13.), CAUS ('fe-exaznâhum' 7:96 15.), REL ('bi-mâ' 7:96 16.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:94-96 yıldız yok",
 "fâsıla: 7:93 ن → 7:94 ن (" + _F[0] + ") → 7:95 ن (" + _F[1] + ") → 7:96 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:94 6:42 (basılmış); 7:95 xref yok; 7:96 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:94 ve 7:95 nakarat3 kalıbı yok; 7:96 'bi-mâ kâne kesebe' süzgeç GEÇMEZ; sûre içi eşler — 7:39 (basılmış)",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:94 adsız 'qaryetin' (4.); konuşan 1P ('erselnâ', 'exaznâ'), 3FS eki ('ehlehâ' — gönderge 'qaryetin' 4. kelime), 3MP ('yeddarra'ûn'; ek 'le'allehum' — sayı uyumsuz, gönderge 'ehlehâ' 9. kelime); "
 "7:95 konuşan 1P ('beddelnâ', 'fe-exaznâhum'), 3MP (''afev', 've qâlû', 'yeş'urûn'; ek 'fe-exaznâhum'; zamir 've hum' — gönderge 7:94 9. kelime), 3MS ('messe' — söz içi, fiil uyumu, fail 12. kelime, cinsiyet farkı), söz içi konuşan 1P eki ('âbâ'ene'); "
 "7:96 adsız 'l-qurâ' (4.); 3MP ('âmenû', 've'tteqav', 'kezzebû', 'kânû', 'yeksibûn'; ekler ''aleyhim', 'fe-exaznâhum' — sayı uyumsuz, gönderge 'ehle' 3. kelime), konuşan 1P ('le-fetahnâ', 'fe-exaznâhum')",
 "7:94-96 gönderge zinciri: 7:95 3MP göndergesi 'ehlehâ' (7:94 9. kelime); 7:96 3MP göndergesi 'ehle' (3. kelime) (okuma)",
 "edilgen: 7:94-96 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:94 söz yok; 7:95 söz içi 9-13. kelime ('ve qâlû' 8. kelime ardından; 13. kelimede kapanır); 7:96 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 94 96 27' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:94 've mâ' (1.) REM, 've'd-darrâ'i' (11.) CONJ; 7:95 've qâlû' (8.) CONJ, 've's-serrâ'u' (13.) CONJ, 'fe-exaznâhum' (14.) CONJ, 've hum' (16.) CIRC; 7:96 've lev' (1.) REM, 've'tteqav' (6.) CONJ, 've'l-ardi' (12.) CONJ, 've lâkin' (13.) REM, 'fe-exaznâhum' (15.) CAUS",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:96 ◈K سمو ('s-semâ'i' 11. kelime — K1), 7:96 ◈K أرض ('l-ardi' 12. kelime — K1); 7:94 ve 7:95 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 94 96 27'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:94 (yok), 7:95 (yok), 7:96 (yok); D3'te ölçüm kök ikilemesi yok; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:94 bölüm açılışı, şahıs geçişi yok, şahıs sayısında beraberlik (1P 4 · 3. şahıs 4 — ölçüm baskın 1), edim geçişi soru, nida → haber; 7:95 söz açılır, söz kapanır, şahıs geçişi 1 → 3, edim geçişi haber → haber; "
 "7:96 şart → cevap (COND 'lev' 1. kelime; cevap 'le-fetahnâ' 7. kelime), cevap edatı kapsam dışı (morph CAUS), şahıs geçişi yok, edim geçişi haber → şart; ölçüm iltifât 7:94-96 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:94 've mâ erselnâ fî qaryetin' — istînâf, olumsuzluk edatı, fiil, harf-i cer ve nekre isim (morph REM + NEG + PERF + P + N); 7:95 've hum lâ yeş'urûn' — hâl bağlacı, zamir, olumsuzluk edatı ile muzâri (morph CIRC + PRON + NEG + IMPF); "
 "7:96 've lâkin kezzebû' — istînâf, istidrâk edatı ve fiil (morph REM + AMD + PERF)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:94 10-11. kelime — 6:42 ile harekesiz eş (sayım: 'say 7:94 10-11'; basılmış); 7:94 10-13. kelime — 6:42 ile lemma dizisi eşi (sayım: 'dizi 7 94 10 13'; basılmış); "
 "7:96 16-18. kelime — lemma dizisi 'mâ kâne kesebe' 15 ayet (sayım: 'dizi 7 96 16 18'); 7:94-96 ölçüm kök ikilemesi yok; geniş eşli sayımlar: yok",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 27'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları: emsal yok; "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:94 'erselnâ' PERF ('mâ' ile) — meal 'gönderdiysek'; 'exaznâ' PERF ('illâ' ile) — meal 'yakaladık'; 'yeddarra'ûn' IMPF IND ('le'alle' ile) — meal 'yalvarırlar'; "
 "7:95 'beddelnâ' PERF — meal 'getirdik'; ''afev' PERF ('hattâ' ile) — meal 'çoğaldılar'; 've qâlû' PERF — meal 'dediler'; 'messe' PERF ('qad' ile) — meal 'dokunmuştu'; 'fe-exaznâhum' PERF (14. kelime) — meal 'yakaladık'; 'yeş'urûn' IMPF IND ('lâ' ile) — meal 'olmazlarken'; "
 "7:96 'âmenû' PERF ('lev' ile) — meal 'iman edip'; 've'tteqav' PERF — meal 'sakınsalardı'; 'le-fetahnâ' PERF ('le' ile) — meal 'açardık'; 'kezzebû' PERF — meal 'yalanladılar'; 'fe-exaznâhum' PERF (15. kelime) — meal 'yakaladık'; 'kânû' PERF — meal 'olduklarıyla'; 'yeksibûn' IMPF IND — meal 'kazanmakta'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'erselnâ' PERF 7:94'te şart ('-diysek') ile; 'yeddarra'ûn' IMPF 7:94'te geniş zaman ('-ırlar') ile; 'messe' PERF 7:95'te miş'li geçmişin hikâyesi ('-muştu') ile; 'yeş'urûn' IMPF 7:95'te zarf-fiil ('-mazlarken') ile; "
 "'âmenû' PERF 7:96'da zarf-fiil ('-ip') ile; 've'tteqav' PERF 7:96'da şart ('-salardı') ile; 'le-fetahnâ' PERF 7:96'da şart cevabı geniş zamanın hikâyesi ('-ardık') ile; 'kânû' PERF 7:96'da sıfat-fiil ('-dukları') ile; 'yeksibûn' IMPF 7:96'da isim-fiil ('-makta') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok'),
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 94 96 27'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:96 tarayıcı adayı (tarayici_v4) — çıpa değil: şarta bağlı vaat, doğa iddiası yok; 7:94 ve 7:95 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:95 ('s-seyyi'eti' / 'l-hasenete'; 'd-darrâ'u' / 've's-serrâ'u'); 7:96 ('s-semâ'i' / 've'l-ardi'); ayetler arası 7:94 / 7:95 ('d-darrâ'i' / 've's-serrâ'u'); eşleme betikle: ADAY_P",
 "aday 1041: kök أخذ 7:94 ('exaznâ'), 7:95 ('fe-exaznâhum') ve 7:96 ('fe-exaznâhum') ile bölüm içi; kök أهل 7:94 ('ehlehâ') ve 7:96 ('ehle') ile bölüm içi; kök قري 7:94 ('qaryetin') ve 7:96 ('l-qurâ') ile bölüm içi; "
 "kök ضرر 7:94 ('d-darrâ'i') ve 7:95 ('d-darrâ'u') ile bölüm içi; kök كون 7:95 ('mekâne') ve 7:96 ('kânû') ile bölüm içi; bölüm açılışı — bölümün önceki bloğu yok; okuma",
 "bölüm: " + BOL + " bölümü, bölüm 10-1 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 27 ve 28; bölüm açılışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b27/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 94 96 27'; lem_bozuk.py 27 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 94 96 → AYN_SONUC; sunum/bolum4_kurallar.py 94 96 27 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 94 96 27 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 46)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 27 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal yok — ölçüm xref alanı 7:94 için basılmış 6:42, 7:95 ve 7:96 için boş; emsal dosyası üretilmedi; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('be'sâ'', 'darrâ'', 'le'alle', 'yetedarra'u' (morph LEM ham biçim), 'mâ', 'kâne', 'kesebe'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
