_OL = [l.replace('**', '') for l in open('/home/claude/b26/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b26/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol meful\)', _OL[0]).group(0))
_AK3 = _esc(re.search(r'aktör: adlı .*?10\. sırada \(kisi, rol meful\)', _OL[2]).group(0))
for _k, _v in (('_AK1', _AK1), ('_AK3', _AK3)): _MB = _MB.replace('" + %s + "' % _k, _v)
def _pat(n):
    p = list(dict.fromkeys(re.findall(r"\{\{%d\|[^}]*\}\}" % (n - 89), _MB)))
    p = ["'%s'" % x for x in p]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 527",
 "geriye dönük koşu (sûre 7 bölüm 8 kapanışı, komut 'python3 sunum/geriye_donuk.py b23k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 90 93 26'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:90-93 esmâ yok; 7:90-93 lafız yok; 7:90, 7:91 ve 7:92 Rab yok; 7:93 Rab (8. kelime) (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 90 93 26'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(90, 94)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 90 93 26'): KALAN_P",
 "ölçüm aktör: 7:90 adlı شُعَيْب (9. kelime, rol meful); 7:91 aktör yok; 7:92 adlı شُعَيْب (3. ve 10. kelime, rol meful); 7:93 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:90 şart — COND 1 'le-ini' (7.), EMPH 2 'le-ini' (7.), 'le-xâsirûn' (12.); 7:91 haber — kip yok; 7:92 haber — NEG 1 'lem' (5.); "
 "7:93 soru, nida — CERT 1 'le-qad' (5.), EMPH 1 'le-qad' (5.), INTG 1 'fe-keyfe' (11.), VOC 1 'yâ qavmi' (4.)",
 "morph REL ('llezîne' 7:90 3., 'ellezîne' 7:92 1. ve 8.), ACC ('innekum' 7:90 10., 'ke-en' 7:92 4.), ANS ('izen' 7:90 11.), CAUS ('fe-esbahû' 7:91 3.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:90-93 yıldız yok",
 "fâsıla: 7:89 ن → 7:90 ن (" + _F[0] + ") → 7:91 ن (" + _F[1] + ") → 7:92 ن (" + _F[2] + ") → 7:93 ن (" + _F[3] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:90 7:66, 11:27, 23:24 (basılmış); 7:91 11:67, 11:94 (emsal olarak basıldı), 7:78, 29:37 (basılmış); 7:92 xref yok; 7:93 7:79 (basılmış), okunmuş 2 ayet",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:90 'qâle mele' ellezî kefere min qavm' süzgeç GEÇER, 'qâle mele' ellezî' süzgeç GEÇER; 7:91 'exaze racfe esbaha fî dâr câsim' süzgeç GEÇER; 7:92 nakarat3 kalıbı yok; "
 "7:93 'tevellâ 'an qâle qavm qad ebleğu risâle rabb nesahu _' süzgeç GEÇER, 'risâle rabb nesahu _' süzgeç GEÇER; sûre içi eşler — 7:62, 7:66, 7:75, 7:78, 7:79 ve 7:88 (basılmış)",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:90 adlı 'şu'ayban' (9.); 3MS ('qâle' — fiil uyumu, fail 2. kelime; ek 'qavmihî' — gönderge 'şu'ayban' 9. kelime), 3MP ('kefarû' — gönderge 'llezîne' 3. kelime), söz içi muhatap 2MP ('ttebe'tum'; ek 'innekum'); "
 "7:91 3FS ('exazethumu' — fiil uyumu, fail 2. kelime), 3MP ('esbahû' — gönderge 7:90 3. kelime; ekler 'exazethumu', 'dârihim' — gönderge 7:90 3. kelime); "
 "7:92 adlı 'şu'ayban' (3. ve 10.); 3MP ('kezzebû' 2. kelime ve 'yağnev' — gönderge 'ellezîne' 1. kelime; 'kezzebû' 9. kelime ve 'kânû' — gönderge 'ellezîne' 8. kelime; zamir 'hum' — gönderge 'ellezîne' 8. kelime), 3FS eki ('fîhâ' — gönderge 7:91 5. kelime); "
 "7:93 3MS ('tevellâ', 'qâle' — gönderge 7:92 10. kelime), 3MP eki (''anhum' — gönderge 7:92 8. kelime), söz içi konuşan 1S ('ebleğtukum', 'nasahtu', 'âsâ'; ekler 'qavmi', 'rabbî'), söz içi muhatap 2MP eki ('ebleğtukum', 'lekum')",
 "7:90-93 gönderge zinciri: 7:91 ekleri ve 'esbahû' göndergesi 'llezîne' (7:90 3. kelime); 7:92 'fîhâ' göndergesi 'dârihim' (7:91 5. kelime); 7:93 'tevellâ' göndergesi 'şu'ayban' (7:92 10. kelime) (okuma)",
 "edilgen: 7:90-93 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:90 söz içi 7-12. kelime ('ve qâle' 1. kelime ardından; 12. kelimede kapanır); 7:91 ve 7:92 söz yok; 7:93 söz içi 4-15. kelime ('ve qâle' 3. kelime ardından; 15. kelimede kapanır); REM sapması 7:93 (11. kelime) — söz içi 'fe', soru cümlesi başı; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 90 93 26' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:90 've qâle' (1.) CONJ; 7:91 'fe-exazethumu' (1.) REM, 'fe-esbahû' (3.) CAUS; 7:93 'fe-tevellâ' (1.) REM, 've qâle' (3.) CONJ, 've nasahtu' (9.) CONJ, 'fe-keyfe' (11.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:90-93 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 90 93 26'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 4 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:90 (yok), 7:91 (11:67, 11:94), 7:92 (yok), 7:93 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:92 كذب ×2; 7:93 قوم ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:90 söz açılır, söz kapanır, şart → cevap (COND 'in' 7. kelime; cevap 'innekum' 10. kelime), şahıs geçişi 1 → 2, şahıs sayısında toplam farkı (2MP 3 · 3. şahıs 4 — ölçüm baskın 2), edim geçişi emir, şart → şart; "
 "7:91 cevap edatı kapsam dışı (morph CAUS), şahıs geçişi 2 → 3, edim geçişi şart → haber; 7:92 şahıs geçişi yok, edim geçişi haber → haber; 7:93 söz açılır, söz kapanır, şahıs geçişi 3 → 1, edim geçişi haber → soru, nida, bölüm kapanışı; ölçüm iltifât 7:90-93 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:90 'innekum izen le-xâsirûn' — tekit edatı ve zamir, cevap edatı, pekiştirme lâmı ile ortaç (morph ACC + ANS + EMPH + N); 7:92 'ke-en lem yağnev fîhâ' — benzetme edatı, olumsuzluk edatı ile muzâri ve tümleç (morph ACC + NEG + IMPF + P); "
 "7:93 'fe-keyfe âsâ 'alâ qavmin kâfirîn' — istînâf, soru edatı, muzâri, harf-i cer ve nekre isim ile sıfat (morph REM + INTG + IMPF + P + N + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:90 1-6. kelime — 7:66 ile lemma dizisi eşi (sayım: 'dizi 7 90 1 6'; sûre içi basılmış); 7:91 1-6. kelime — 7:78 ile harekesiz eş (ölçüm esit2 TAM; sûre içi basılmış); "
 "7:91 3-6. kelime — 11:67 ve 11:94 ile lemma dizisi eşi (sayım: 'dizi 7 91 3 6'); 7:93 1-10. kelime — 7:79 ile lemma dizisi eşi (sayım: 'dizi 7 93 1 10'; sûre içi basılmış); "
 "7:92 kök كذب ikilemesi ('ellezîne kezzebû şu'ayban' 1-3. ve 8-10. kelime); 7:93 kök قوم ikilemesi; geniş eşli sayımlar: 'say 7:90 1-6', 'say 7:91 1-6', 'say 7:91 3-6'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 26'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'fe-esbahû fî' 7:91 've yurtlarında diz üstü çöküp kaldılar' / 11:67 'da yurtlarında diz üstü çöküp kaldılar' (emsal metninde) — çakışma — tam okuma sonu ('ve' / 'da' — önek karşılığı); "
 "'fe-esbahû fî' 7:91 've yurtlarında diz üstü çöküp kaldılar' / 11:94 'da yurtlarında diz üstü çöküp kaldılar' (emsal metninde) — çakışma — tam okuma sonu ('ve' / 'da' — önek karşılığı; emsaller arası: 11:67 'da' / 11:94 'da'); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:90 've qâle' PERF — meal 'dedi'; 'kefarû' PERF — meal 'inkâr eden'; 'ttebe'tum' PERF ('in' ile) — meal 'uyarsanız'; "
 "7:91 'exazethumu' PERF — meal 'yakaladı'; 'esbahû' PERF — meal 'kaldılar'; 7:92 'kezzebû' PERF (2. kelime) — meal 'yalanlayanlar'; 'yağnev' IMPF JUS ('lem' ile) — meal 'yaşamamışlar'; 'kezzebû' PERF (9. kelime) — meal 'yalanlayanlar'; 'kânû' PERF — meal 'oldular'; "
 "7:93 'fe-tevellâ' PERF — meal 'yüz çevirdi'; 've qâle' PERF — meal 'dedi'; 'ebleğtukum' PERF ('le-qad' ile) — meal 'tebliğ ettim'; 'nasahtu' PERF — meal 'öğüt verdim'; 'âsâ' IMPF IND — meal 'üzülürüm'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'kefarû' PERF 7:90'da sıfat-fiil ('-en') ile; 'ttebe'tum' PERF 7:90'da şart ('-arsanız') ile; 'kezzebû' PERF 7:92'de sıfat-fiil ('-yanlar') ile; 'yağnev' IMPF 7:92'de miş'li geçmiş ('-mamışlar') ile; 'âsâ' IMPF 7:93'te geniş zaman ('-ürüm') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'ellezîne' (REL: '-anlar' / '-en' / '-enleri') — çakışma değil (sıfat-fiil çekimi); 'fe' (REM: 'Artık' / 'Bunun üzerine' / 'Öyleyse') — çakışma değil (anlatı 'fe'si, soru ve emir başı); 'le' (EMPH: 'andolsun' / karşılıksız / 'mutlaka') — çakışma değil (yemin lâmı, haber lâmı, pekiştirme nûnu ile); 'in' (COND: 'eğer' / '-sek' / 'Eğer') — çakışma değil (şart edatı ve şart eki); ''alâ' ('için' / 'karşı' / yönelme eki) — çakışma değil (üzülme, iftira ve dayanma fiillerinin yönetimi); 'hum' ('onlardan' / 'onları' / 'ta kendileri' / iyelik eki) — çakışma değil (çekim, ayırma zamiri, tamlama); 'hâ' ('orada' / 'ona' / 'ondan' / 'onu' / 'onun') — çakışma değil (yer ve çekim); 'kum' ('siz' / 'size' / 'sizi' / 'sizin' / iyelik eki) — çakışma değil (çekim ve tamlama); 'li' (yönelme eki / 'için' / tamlayan eki) — çakışma değil (fiil yönetimi, fayda, tamlama)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 90 93 26'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:90-93 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:90-93 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök قول 7:90 ('ve qâle') ve 7:93 ('ve qâle') ile bölüm içi; kök كفر 7:90 ('kefarû') ve 7:93 ('kâfirîn') ile bölüm içi; kök قوم 7:90 ('qavmihî') ve 7:93 ('qavmi', 'qavmin') ile bölüm içi; kök خسر 7:90 ('le-xâsirûn') ve 7:92 ('humu'l-xâsirîn') ile bölüm içi; "
 "bölümün önceki bloklarıyla ortak kökler: ربب (7:85, 7:89 / 7:93), رسل (7:87 / 7:93), قول (7:85, 7:88 / 7:90, 7:93), قوم (7:85, 7:88, 7:89 / 7:90, 7:93), كذب (7:89 / 7:92), كون (7:85-89 / 7:92), كيف (7:86 / 7:93), ملأ (7:88 / 7:90); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 9-3 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 24, 25 ve 26; bölüm kapanışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b26/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 90 93 26'; lem_bozuk.py 26 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 90 93 → AYN_SONUC; sunum/bolum4_kurallar.py 90 93 26 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 90 93 26 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 45)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 26 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('qâle', 'mele'', 'ellezî', 'kefere', 'min', 'qavm', 'exaze', 'racfe', 'esbaha', 'fî', 'dâr', 'câsim', 'tevellâ', ''an', 'qad', 'ebleğu' (morph LEM ham biçim), 'risâle', 'rabb', 'nesahu' (morph LEM ham biçim)); joker '_' dizi lemma dizisinde boş öğe olan zamir lemmalı kelimede ('lekum' 7:93 10.); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
