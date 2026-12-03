_OL = [l.replace('**', '') for l in open('/home/claude/b06/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b06/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 17, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 8 bölüm 2 kapanışı araçları (sunum/bolum58_kurallar.py, geriye_donuk.py bolum58 satırı, mutasyon_sina.py b58 sınamaları) blok 5'ten beri yürürlükte; mutasyon sınaması 607 / 607; "
 "basilan satır sayısı (blok anı): 753",
 "geriye dönük koşu (sûre 8 bölüm 2 kapanışı, komut 'python3 sunum/geriye_donuk.py b04k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 18 19 06'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:19 'ma'a'l-mu'minîn' (23-24. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (iman edenler) (yamalar/esma_el_8_18_19.txt); 8:18 esmâ yok; 8:18 lafız (3. kelime); 8:19 lafız (22. kelime); Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 18 19 06'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:19 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(18, 20)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 18 19 06'): KALAN_P",
 "ölçüm aktör: 8:18 ve 8:19 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:18 haber — kip yok; 8:19 şart — COND 4 'in' (1., 6., 11.), 'lev' (19.), CERT 1 'qad' (3.), NEG 1 'len' (14.)",
 "morph DEM ('zâlikum' 8:18 1.), CONJ ('ve' 8:18 2., 've' 8:19 6., 11. ve 21.), ACC ('enne' 8:18 2., 'enne' 8:19 21.), RSLT ('fe' 8:19 3. ve 8.), REM ('ve' 8:19 14. ve 19.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:18 ★★ (kaynak allah, z=2,80); 8:19 yıldız yok",
 "fâsıla: 8:17 م → 8:18 ن (" + _F[0] + ") → 8:19 ن (" + _F[1] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:18 xref yok; 8:19 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:19 '_ allâh ma'a' süzgeç GEÇMEZ; 8:18 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:18 şahıs işaret yok (ölçüm); "
 "8:19 muhatap 2MP ('testeftihû', 'tentehû', 'te'ûdû'; ekler 'câ'akumu', 'lekum', ''ankum', 'fi'etukum'), 3MS ('câ'akumu'l-fethu' — fiil uyumu; zamir 'fe-huve' — gönderge 'tentehû' 7. kelime), konuşan 1P ('na'ud'), 3FS ('tuğniye' — fiil uyumu, fail 'fi'etukum' 17. kelime; 'kesuret' — gönderge 'fi'etukum')",
 "8:18-19 gönderge zinciri: 8:18 şahıs işaret yok; 8:19 3MS zamiri göndergesi 'tentehû' (vazgeçiş), 3FS göndergesi 'fi'etukum' (okuma)",
 "edilgen: 8:18 ve 8:19 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:18 ve 8:19 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 18 19 06' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:18 've enna'llâhe' (2.) CONJ; 8:19 'fe-qad' (3.) ve 'fe-huve' (8.) RSLT, 've in' (6., 11.) ve 've enna'llâhe' (21.) CONJ, 've len' (14.) ve 've lev' (19.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:18-19 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 18 19 06'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 0 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:18 (yok), 8:19 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:19 عود ×2, فتح ×2 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:18 şahıs işaret yok, edim geçişi haber → haber; 8:19 şart → cevap (ayet içi; 'in' 1., 6. ve 11. kelime; 'lev' 19. kelime — cevap mahzuf), muhatap 2MP, konuşan 1P, edim geçişi haber → şart, bölüm kapanışı; ölçüm iltifât 8:18-19 0",
 "sözdizimi (okuma; morph etiketiyle): 8:19 've in te'ûdû na'ud' — şart ve cevap (morph CONJ + COND + V + V); 8:19 've len tuğniye 'ankum fi'etukum şey'en' — gelecek olumsuz (morph REM + NEG + V + P + N + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:19 21-23. kelime — sûre içi lemma dizisi eşi yok (sayım: 'dizi 8 19 21 23'); 8:19 22-23. kelime — sûre içi ve sûre dışı lemma dizisi eşi (sayım: 'dizi 8 19 22 23'); "
 "8:19 kök عود ve فتح ikilemesi; geniş eşli sayımlar: 'say 8:18 2-3' (25 ayet), 'say 8:19 8-11' (2 ayet), 'say 8:19 9-11' (2 ayet), 'say 8:19 22-23' (7 ayet)",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 06'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): bu blokta emsal yok; "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:19 'testeftihû' IMPF JUS — meal 'istiyorsanız'; 'câ'akumu' PERF — meal 'geldi'; 'tentehû' IMPF JUS — meal 'vazgeçerseniz'; 'te'ûdû' IMPF JUS — meal 'dönerseniz'; 'na'ud' IMPF JUS — meal 'döneriz'; "
 "'tuğniye' IMPF SUBJ — meal 'kazandırmaz'; 'kesuret' PERF — meal 'olsa'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'testeftihû' IMPF JUS 8:19'da şart ('-iyorsanız') ile; 'tentehû' IMPF JUS 8:19'da şart ('-erseniz') ile; 'te'ûdû' IMPF JUS 8:19'da şart ('-erseniz') ile; 'na'ud' IMPF JUS 8:19'da geniş zaman ('-eriz') ile; "
 "'tuğniye' IMPF SUBJ 8:19'da 'len' ile geniş zaman olumsuz ('-maz') ile; 'kesuret' PERF 8:19'da 'lev' ile şart ('-sa') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'ellezî' ('-enler' / '-enlerle') — çakışma değil (yalın ve birliktelik eki); 'hu' ('kendinden' / 'Onun' / iyelik eki) — çakışma değil (kaynak, tamlama); 'hû' ('kendinden' / 'Onun' / iyelik eki) — çakışma değil (kaynak, tamlama); 'hum' ('onlara' / 'onları') — çakışma değil (fiil yönetimi ve nesne); 'iz' ('o' / 'zaman') — çakışma değil ('yevme'izin' içinde işaret ve zaman zarfı); 'kum' ('size' / 'sizin' / iyelik eki) — çakışma değil (fiil yönetimi, aidiyet ve tamlama); 'qad' ('-mış olur' / 'işte') — çakışma değil (geçmiş pekiştirmesi ve cevap başı vurgusu); 've' ('Ve' / karşılıksız) — çakışma değil (atıf ve cümle başı)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 18 19 06'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:18-19 tarayıcı vermedi (cipa_tarama8_adaylari.json) — tuzağın zayıflatılması, fetih ve dönüş, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:18 ve 8:19 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm içi blok sınırı 8:17 → 8:18 (8:17 güzel bir sınav, 8:18 'zâlikum' ile tuzağın zayıflatılması; bağ kurulmadı, kayıt)",
 "aday 1041: kök أله 8:18 ('llâhe') ve 8:19 ('llâhe') ile blok içi; bölümün önceki bloklarıyla ortak kökler: أله (8:17 / 8:18), أمن (8:17 / 8:19), كفر (8:15 / 8:18), فأي (8:16 / 8:19); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 3-2 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 5 ve 6; bölüm kapanışı bu blokta; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b06/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 18 19 06'; lem_bozuk.py 06 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 18 19 → AYN_SONUC; sunum/bolum4_kurallar.py 18 19 06 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 18 19 06 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 58)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 6 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal yok — ölçüm xref alanı 8:18 ve 8:19 için boş; emsal dosyası üretilmedi; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('enne', 'allâh', 'ma'a'); joker '_' ölçüm kalıbında lemmasız öğede ('ve enna' — 8:19 21. kelime); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]