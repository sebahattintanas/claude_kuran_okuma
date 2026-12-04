_OL = [l.replace('**', '') for l in open('/home/claude/b24/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b24/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
GENIS = run('/home/claude/sunum/yardimci/genis.py', '24')
BOLEDAT = "'bi' ('çünkü' / araç eki) — çakışma değil (sebep ve araç); 'enne' ('-duğunu' / karşılıksız) — çakışma değil (nesne cümlesi ve sebep cümlesi); 'fe' ('Öyleyse' / karşılıksız / CAUS ve REM) — çakışma değil (sebep atfı ve cümle başı; morph etiketi ayrı, es_edat başlığı yok); 'kum' ('siz' / 'size') — çakışma değil (edat tümleci ve fiil yönetimi); 'li' ('için' / karşılıksız) — çakışma değil (lehte tümleç ve iyelik ekiyle karşılanan aidiyet); 'mâ' ('-dıklarınız' / 'şey' / '-maz') — çakışma değil (REL fiil ekinde ve ad karşılığıyla, NEG olumsuz); 've' ('ve' / 'ise' / karşılıksız) — çakışma değil (atıf, karşıtlık atfı, noktalı virgül ve cümle başı)"
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 66, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 8 bölüm 8 kapanışı araçları (sunum/bolum64_kurallar.py, geriye_donuk.py bolum64 satırı, mutasyon_sina.py b64 sınamaları) ve ARIZA üreticisinin bölüm kuralları aralığı (range(7, 65)) blok 23'ten beri yürürlükte; mutasyon sınaması koşulmadı (araç değişmedi)",
 "basilan satır sayısı (blok anı): 843",
 "geriye dönük koşu (sûre 8 bölüm 8 kapanışı, komut 'python3 sunum/geriye_donuk.py b22k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 67 69 24'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:67 'l-âxirate' (17. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (âhiret), esma_el alıntısı 'l-âxirate'; 8:67 ''azîzun' (19. kelime) — esma_el 'ilahi', kural ''ve'llâhu X' kuralı' (Allah), esma_el alıntısı 've'llâhu 'azîzun hakîm'; 8:67 'hakîm' (20. kelime) — esma_el 'ilahi', kural ''ve'llâhu X' kuralı' (Allah; morph ADJ ile ''azîz'in sıfatı), esma_el alıntısı 've'llâhu 'azîzun hakîm'; 8:69 'ğafûrun' (10. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Allah), esma_el alıntısı 'inna'llâhe ğafûrun rahîm'; 8:69 'rahîm' (11. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Allah; morph ADJ ile 'ğafûr'un sıfatı), esma_el alıntısı 'inna'llâhe ğafûrun rahîm' (yamalar/esma_el_8_67_69.txt); 8:68 esmâ yok; 8:67 lafız (15. ve 18. kelime); 8:68 lafız (4. kelime); 8:69 lafız (7. ve 9. kelime); Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 67 69 24'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:67 muhur EVET (ÇİFT) / ölçüm MÜHÜR — uyuşuyor; 8:68 muhur hayır / ölçüm esmâ yok — uyuşuyor; 8:69 muhur EVET (ÇİFT) / ölçüm MÜHÜR — uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(67, 70)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 67 69 24'): KALAN_P",
 "ölçüm aktör: 8:67, 8:68 ve 8:69 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:67 haber — NEG 1 'mâ' (1.); 8:68 şart — COND 1 'levlâ' (1.), EMPH 1 'le' (6.); 8:69 emir — IMPV 2 'kulû' (1.), 'ttequ' (6.)",
 "morph P ('li' 8:67 3. ve 6.; 'hattâ' 8:67 8.; 'fî' 8:67 10. ve 8:68 7.; 'min' 8:68 3. ve 8:69 2.), SUB ('en' 8:67 4.), CONJ ('ve' 8:67 15. ve 18., 8:69 6.), REL ('mâ' 8:68 7. ve 8:69 2.), CAUS ('fe' 8:69 1.), ACC ('inne' 8:69 8.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:69 ★★★ (kaynak allah, z=3,11); 8:67 ve 8:68 yıldız yok",
 "fâsıla: 8:66 ن → 8:67 م (" + _F[0] + ") — N sınıfı → 8:68 م (" + _F[1] + ") — N sınıfı → 8:69 م (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:67 xref yok; 8:68 xref yok; 8:69 5:88 (basılmış)",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:67-69 tarandı)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:67 'allâh 'azîz hakîm' süzgeç GEÇER; 8:68 kalıp yok; 8:69 'allâh inne allâh' süzgeç GEÇER, 'allâh ğafûr rahîm' süzgeç GEÇMEZ",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:67 3MS ('kâne' — ismi 'en yekûne' cümlesi; 'yekûne' — fiil uyumu, fail 7. kelime, sayı farkı; 'yusxine' — gönderge 'li-nebiyyin' 3. kelime; 'yurîdu' — gönderge 've'llâhu' 15. kelime), muhatap 2MP ('turîdûne'), 3MS zamiri ('lehû' — gönderge 'li-nebiyyin' 3. kelime); "
 "8:68 3MS ('sebeqa' — gönderge 'kitâbun' 2. kelime; 'le-messekum' — fiil uyumu, fail 9. kelime), muhatap 2MP ('exaztum'), muhatap 2MP eki ('le-messekum'); "
 "8:69 muhatap 2MP ('kulû', 'ğanimtum', 'ttequ')",
 "8:67-69 gönderge zinciri: 8:67 'yusxine' ve 'lehû' göndergesi 'li-nebiyyin' (3. kelime), 'yurîdu' göndergesi 've'llâhu' (15. kelime); 8:68 'sebeqa' göndergesi 'kitâbun' (2. kelime); 8:69 gönderge yok (okuma)",
 "edilgen: 8:67, 8:68 ve 8:69 edilgen fiil yok (ölçüm EDİLGEN alanı yok)",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:67, 8:68 ve 8:69 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 67 69 24' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:67 've'llâhu' (15.) ve 've'llâhu' (18.) CONJ; 8:69 'fe-kulû' (1.) CAUS, 've'ttequ' (6.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:67 ◈K أرض ('l-ardi' 11. kelime — K1); 8:68 ve 8:69 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 67 69 24'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:67 (yok), 8:68 (yok), 8:69 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:67 أله ×2, رود ×2, كون ×2; 8:68 kök ikilemesi yok; 8:69 أله ×2 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:67 muhatap 2MP, şahıs geçişi yok, edim geçişi şart → haber; 8:68 şart → cevap ('levlâ' 1. kelime), muhatap 2MP, toplam farkı (ölçüm baskın 2), şahıs geçişi 3 → 2, edim geçişi haber → şart; 8:69 cevap başı 'fe' (ayetler arası), muhatap 2MP, şahıs geçişi yok, edim geçişi şart → emir; ölçüm iltifât 8:67-69 0",
 "sözdizimi (okuma; morph etiketiyle): 8:67 'mâ kâne li-nebiyyin en yekûne lehû esrâ' — olumsuz 'kâne' ve masdar cümlesi (morph NEG + V PERF; SUB + V SUBJ); 'hattâ yusxine' — gaye bildiren mansub fiil (morph P + V SUBJ); 8:68 'levlâ kitâbun … le-messekum' — 'levlâ' şartı ve lâmlı cevabı (morph COND; EMPH + V PERF); 8:69 'fe-kulû mimmâ ğanimtum' — sebep fâ'sı ile emir (morph CAUS + V IMPV)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:67 18-20. kelime — sûre içi lemma dizisi eşleri 8:10 ve 8:49 ('dizi 8 67 18 20'); 8:69 4-5. kelime — sûre dışı basılmış eşler 2:168, 5:88 ve 16:114 ('say 8:69 4-5'); "
 "8:67 kök أله, رود ve كون ikilemesi; 8:69 kök أله ikilemesi; geniş eşli koşular: " + (GENIS or 'yok'),
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 24'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): bu blokta emsal yok; "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:67 'kâne' PERF — meal 'olmaz'; 'yekûne' IMPF SUBJ — meal 'olması'; 'yusxine' IMPF SUBJ — meal 'ağır basıncaya'; 'turîdûne' IMPF — meal 'istersiniz'; 'yurîdu' IMPF — meal 'ister'; "
 "8:68 'sebeqa' PERF — meal 'öne geçmiş'; 'le-messekum' PERF — meal 'dokunurdu'; 'exaztum' PERF — meal 'aldığınız'; "
 "8:69 'fe-kulû' IMPV — meal 'yiyin'; 'ğanimtum' PERF — meal 'ganimet olarak aldıklarınızdan'; 've'ttequ' IMPV — meal 'sakının'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'kâne' PERF 8:67'de geniş zaman olumsuz ('-maz') ile; 'yekûne' IMPF SUBJ 8:67'de mastar ('-ması') ile; 'yusxine' IMPF SUBJ 8:67'de zarf-fiil ('-ıncaya') ile; 'turîdûne' IMPF 8:67'de geniş zaman ('-rsiniz') ile; 'yurîdu' IMPF 8:67'de geniş zaman ('-r') ile; 'sebeqa' PERF 8:68'de sıfat-fiil ('-miş') ile; 'le-messekum' PERF 8:68'de geniş zamanın hikâyesi ('-urdu') ile; 'exaztum' PERF 8:68'de sıfat-fiil ('-dığınız') ile; 'ğanimtum' PERF 8:69'da sıfat-fiil ('-dıklarınız') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): " + BOLEDAT,
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 67 69 24'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:67 tarayıcı adayı (kök أرض; D_yeti) çıpa değil — esir hükmü (cipa_tarama8_adaylari.json); 8:68-69 tarayıcı vermedi; doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:68 ve 8:69 ayet içi karşıt çift yok; 8:67 ayet içi karşıt çift 'd-dunyâ' / 'l-âxirate' (14. / 17. kelime; okuma); ◇ eşlemesi 8:67 ('d-dunyâ' / 'l-âxirate'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm içi blok sınırı 8:66 → 8:67 (8:66 hafifletilmiş oran ve 've'llâhu ma'a's-sâbirîn', 8:67 'mâ kâne li-nebiyyin' ile esirlere geçiş; bağ kurulmadı, kayıt)",
 "aday 1041: kök أله 8:67, 8:68 ve 8:69 ile blok içi; bölümün önceki bloğuyla ortak kökler: نبأ (8:65 / 8:67), أله (8:66 / 8:67), كون (8:66 / 8:67); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 9-2 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 23, 24 ve 25; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b24/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 67 69 24'; lem_bozuk.py 24 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 67 69 → AYN_SONUC; sunum/bolum4_kurallar.py 67 69 24 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 67 69 24 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 65)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 24 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal yok — 8:67 ve 8:68 ölçüm xref yok; 8:69 xref 5:88 önceden basılmış; 8:67 nakarat3 'allâh 'azîz hakîm' ve 8:69 nakarat3 kalıpları sûre içi (R5), bağ kurulmadı; emsal dosyası üretilmedi; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('mâ', 'kâne', 'li', 'nebiyy', 'en', 'esîr', 'hattâ', 'esxane', 'fî', 'ard', 'erâde', ''arad', 'dunyâ', 'allâh', 'âxir', ''azîz', 'hakîm', 'levlâ', 'kitâb', 'min', 'sebeqa', 'messe', 'exaze', ''azâb', ''azîm', 'ekele', 'ğanim' (morph LEM ham biçim), 'halâl', 'tayyib', 'ittaqâ', 'inne', 'ğafûr', 'rahîm'); joker '_' bu blokta yok; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
