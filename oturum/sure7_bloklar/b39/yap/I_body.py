_OL = [l.replace('**', '') for l in open('/home/claude/b39/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b39/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK4 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[3]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 150, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta yeni kök سكت (7:154 2. kelime 'sekete'; yamalar/yama_kok_7_154.py → kok_ekle_7.py, kok_turkce 1642; ölçüm yeniden alındı); araç kuralı değişmedi; mutasyon_sina — MUT_SONUC; "
 "basilan satır sayısı (blok anı): 628",
 "geriye dönük koşu (sûre 7 bölüm 13 kapanışı, komut 'python3 sunum/geriye_donuk.py b37k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 151 154 39'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:153 'inne rabbeke min ba'dihâ le-ğafûrun rahîm' (9-14. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Rab) ve 'rahîm' (14. kelime) için kural ''inne/enne' haberi' (Rab; morph ADJ ile 'ğafûr'un sıfatı) (yamalar/esma_el_7_151_154.txt); غَفُور ve رَحِيم lemmalarında önceki 'ilahi' kayıtlarıyla karar eş; 7:151, 7:152 ve 7:154 esmâ yok; 7:151-154 lafız yok; 7:151 Rab (2. kelime); 7:152 Rab (8. kelime); 7:153 Rab (10. kelime); 7:154 Rab (14. kelime) (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 151 154 39'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:153 esma_kayit 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor, muhur_el EVET): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(151, 155)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 151 154 39'): KALAN_P",
 "ölçüm aktör: 7:154 adlı Mûsâ (4. kelime, mecrur); 7:151, 7:152 ve 7:153 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:151 emir — IMPV 2 'ğfir' (3.), 've edxilnâ' (6.); 7:152 haber — FUT 1 'se-yenâluhum' (5.); 7:153 haber — EMPH 1 'le-ğafûrun' (13.); 7:154 haber — kip yok",
 "morph ACC ('inne' 7:152 1., 'inne' 7:153 9.), REL ('llezîne' 7:152 2., 've'llezîne' 7:153 1., 'li'llezîne' 7:154 12.), DEM, DIST ve ADDR ('ve kezâlike' 7:152 13.), T ('lemmâ' 7:154 1.), CIRC ('ve fî' 7:154 8.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:151 ★ (kaynak rab, z=1,62); 7:154 ★★★ (kaynak hapaks, z=3,28); 7:152 ve 7:153 yıldız yok",
 "fâsıla: 7:150 ن → 7:151 ن (" + _F[0] + ") → 7:152 ن (" + _F[1] + ") → 7:153 م (" + _F[2] + ") → 7:154 ن (" + _F[3] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:151 okunmuş 1 ayet; 7:152 xref yok; 7:153 16:110 (emsal olarak basıldı), 16:119 (basılmış); 7:154 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:152 'fî hayâ dunyâ' süzgeç GEÇMEZ; 7:151, 7:153 ve 7:154 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
  "7:151 3MS ('qâle' — gönderge 7:150 3. kelime), söz içi muhatap 2MS ('ğfir', 've edxilnâ'; ek 'rahmetike'; zamir 've ente'), söz içi konuşan 1S eki ('rabbi', 'lî', 've li-exî'), söz içi konuşan 1P eki ('ve edxilnâ'); "
 "7:152 3MP ('ttexazu' — gönderge 'llezîne' 2. kelime; ekler 'se-yenâluhum', 'rabbihim'), 3MS ('se-yenâluhum' — fiil uyumu, fail 6. kelime), konuşan 1P ('neczi'); "
 "7:153 3MP (''amilu', 'tâbû', 've âmenû' — gönderge 'llezîne' 1. kelime), 3FS eki ('ba'dihâ' 7. ve 12. kelime — gönderge 's-seyyiâti' 3. kelime), muhatap 2MS eki ('rabbeke'); "
 "7:154 adlı 'mûse' (4.); 3MS ('sekete' — fiil uyumu, fail 5. kelime; 'exaze' — gönderge 'mûse' 4. kelime), 3FS eki ('nusxatihâ' — gönderge 'l-elvâh' 7. kelime), 3MP ('hum', 'yerhebûn' — gönderge 'llezîne' 12. kelime; ek 'li-rabbihim')",
 "7:151-154 gönderge zinciri: 7:151 3MS göndergesi 7:150 3. kelime; 7:152 3MP göndergesi 'llezîne'; 7:153 3MP göndergesi 'llezîne', 3FS göndergesi 's-seyyiâti'; 7:154 3FS göndergesi 'l-elvâh', 3MP göndergesi 'llezîne' (okuma)",
 "edilgen: 7:151-154 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:151 söz içi 2-11. kelime ('qâle' 1. kelime ardından; ayet sonunda kapanır); 7:152, 7:153 ve 7:154 söz yok (anlatı); REM sapması 7:151 (9. kelime) — 've ente' söz içinde isim cümlesi başı, muhatap 2MS sürer; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 151 154 39' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:151 've li-exî' (5.) CONJ, 've edxilnâ' (6.) CONJ, 've ente' (9.) REM; 7:152 've zilletun' (9.) CONJ, 've kezâlike' (13.) REM; 7:153 've'llezîne' (1.) REM, 've âmenû' (8.) CONJ; 7:154 've lemmâ' (1.) REM, 've fî' (8.) CIRC, 've rahmetun' (11.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:152 ◈B حيي ('l-hayâti' 11. kelime — B4); 7:151, 7:153 ve 7:154 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 151 154 39'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 4 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:151 (yok), 7:152 (yok), 7:153 (16:110), 7:154 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:153 بعد ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:151 söz açılır, söz kapanır (ayet içi), muhatap 2MS, şahıs sayısında beraberlik (1. şahıs 4 · 2MS 4 — ölçüm baskın 2), şahıs geçişi 3 → 2, edim geçişi soru, yasak → emir; 7:152 şahıs geçişi 2 → 3, edim geçişi emir → haber; "
 "7:153 muhatap 2MS, şahıs geçişi yok, edim geçişi haber → haber; 7:154 şahıs geçişi yok, edim geçişi haber → haber; ölçüm iltifât 7:151-154 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:152 'se-yenâluhum ğadabun' — gelecek edatı, muzâri ve nekre fail (morph FUT + IMPF + N); 7:154 've lemmâ sekete 'an mûse'l-ğadabu' — istînâf 've', zaman edatı, mazi, 'an' ve belirli fail (morph REM + T + PERF + P + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:153 9-14. kelime — 16:110 ile harekesiz eş (sayım: 'say 7:153 9-14'); 7:153 9-14. kelime — 16:110 ile lemma dizisi eşi (sayım: 'dizi 7 153 9 14'); 7:152 10-12. kelime — 7:32 ile lemma dizisi eşi (sayım: 'dizi 7 152 10 12'); "
 "7:151 kök رحم ikilemesi; 7:153 kök بعد ikilemesi; geniş eşli sayımlar: 'say 7:152 10-12'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 39'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'inne rabbeke min ba'dihâ le-ğafûrun rahîm' 7:153 'şüphesiz Rabbin bunun ardından elbette bağışlayandır, merhamet edendir' / 16:110 'Rabbin bunun ardından elbette çok bağışlayan, çok merhamet edendir' (emsal metninde) — çakışma — tam okuma sonu ('inne' karşılığı 'şüphesiz' / emsalde karşılıksız, emsalde 'çok' pekiştirmesi); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:151 'qâle' PERF — meal 'Dedi'; 'ğfir' IMPV — meal 'bağışla'; 've edxilnâ' IMPV — meal 'sok'; "
 "7:152 'ttexazu' PERF — meal 'edinenlere'; 'se-yenâluhum' IMPF IND ('se' ile) — meal 'erişecek'; 'neczi' IMPF IND — meal 'cezalandırırız'; "
 "7:153 ''amilu' PERF — meal 'işleyen'; 'tâbû' PERF — meal 'tövbe eden'; 've âmenû' PERF — meal 'iman edenler'; "
 "7:154 'sekete' PERF ('lemmâ' ile) — meal 'yatışınca'; 'exaze' PERF — meal 'aldı'; 'yerhebûn' IMPF IND — meal 'korkanlar'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'ttexazu' PERF 7:152'de sıfat-fiil ('-enlere') ile; 'neczi' IMPF 7:152'de geniş zaman ('-ırız') ile; ''amilu', 'tâbû', 've âmenû' PERF 7:153'te sıfat-fiil ('-en', '-enler') ile; 'sekete' PERF 7:154'te zarf-fiil ('-ınca') ile; 'yerhebûn' IMPF 7:154'te sıfat-fiil ('-anlar') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'fî' (bulunma eki / yönelme eki) — çakışma değil (yer bildirimi ve fiil yönetimi); 'hum' (karşılıksız / 'onlarla' / 'onları' / iyelik eki) — çakışma değil (ilgi zamirine dönen zamir, fiil yönetimi, nesne ve tamlama); 'inne' ('şüphesiz' / karşılıksız) — çakışma değil (tekit edatı; 7:150 söz içinde karşılıksız); 'le' ('elbette' / 'mutlaka' / karşılıksız) — çakışma değil (haber lâmı, cevap ve yemin lâmı); 'lemmâ' ('-ınca' / '-ünce') — çakışma değil (zarf-fiil, ünlü uyumu); 'li' ('için' / ayrılma eki / belirtme eki / karşılıksız) — çakışma değil (yarar bildirme, fiil yönetimi ve aidiyet); 'î' ('beni' / 'bana' / 'benden' / iyelik eki) — çakışma değil (nesne, fiil yönetimi, ayrılma ve tamlama)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 151 154 39'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:151-154 tarayıcı vermedi (cipa_tarama7_adaylari.json) — dua, anlatı ve hüküm, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 7:151-154 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök رحم 7:151 ('rahmetike', 'erhamu', 'r-râhimîn'), 7:153 ('rahîm') ve 7:154 ('ve rahmetun') ile blok içi; kök ربب 7:151 ('rabbi'), 7:152 ('rabbihim'), 7:153 ('rabbeke') ve 7:154 ('li-rabbihim') ile blok içi; kök غفر 7:151 ('ğfir') ve 7:153 ('le-ğafûrun') ile blok içi; kök غضب 7:152 ('ğadabun') ve 7:154 ('l-ğadabu') ile blok içi; kök أخذ 7:152 ('ttexazu') ve 7:154 ('exaze') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: أخذ (7:148, 7:150 / 7:152, 7:154), أخو (7:150 / 7:151), بعد (7:148, 7:150 / 7:153), ربب (7:149, 7:150 / 7:151, 7:152, 7:153, 7:154), رحم (7:149 / 7:151, 7:153, 7:154), هدي (7:148 / 7:154), عجل (7:148, 7:150 / 7:152), غضب (7:150 / 7:152, 7:154), غفر (7:149 / 7:151, 7:153), قول (7:149, 7:150 / 7:151), لوح (7:150 / 7:154); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 14-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 38, 39 ve 40; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b39/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 151 154 39'; lem_bozuk.py 39 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 151 154 → AYN_SONUC; sunum/bolum4_kurallar.py 151 154 39 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 151 154 39 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 50)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 39 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('fî', 'hayâ', 'dunyâ', 'inne', 'rabb', 'min', 'ba'd', 'ğafûr', 'rahîm'); joker '_' kullanılmadı; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
