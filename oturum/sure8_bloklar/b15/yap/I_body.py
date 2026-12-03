_OL = [l.replace('**', '') for l in open('/home/claude/b15/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b15/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
GENIS = run('/home/claude/sunum/yardimci/genis.py', '15')
BOLEDAT = "'bi' (belirtme eki / bulunma eki / karşılıksız) — çakışma değil (nesne, yer ve fiil yönetimi); 'enne' ('ki' / karşılıksız) — çakışma değil ('Bilin ki' bağlacı ve bağlı cümle); 'hum' ('onlar' / 'onları' / belirtme eki) — çakışma değil (özne ve nesne); 'hû' ('O' / iyelik eki) — çakışma değil (özne ve tamlayan); 'iz' ('Hani' / 'zaman') — çakışma değil (anlatı açılışı ve zaman cümlesi); 'ke' (iyelik eki / yönelme eki) — çakışma değil (tamlayan ve dolaylı nesne); 'kum' ('siz' / 'sizi' / iyelik eki / yönelme eki) — çakışma değil (özne, nesne, tamlayan ve dolaylı nesne); 'li' ('diye' / yönelme eki / karşılıksız) — çakışma değil (amaç ve aidiyet; 8:42 22. kelimede amaç kipi fiil ekinde); 'min' (ayrılma eki / karşılıksız) — çakışma değil (ayrılma ve beyan); 've' ('da' / 've' / karşılıksız) — çakışma değil (karşılık, atıf ve cümle başı)"
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 42, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); sûre 8 bölüm 5 kapanışı araçları (sunum/bolum61_kurallar.py, geriye_donuk.py bolum61 satırı, mutasyon_sina.py b61 sınamaları) ve ARIZA üreticisinin bölüm kuralları aralığı (range(7, 62)) blok 14'ten beri yürürlükte; mutasyon sınaması koşulmadı (araç değişmedi)",
 "basilan satır sayısı (blok anı): 793",
 "geriye dönük koşu (sûre 8 bölüm 5 kapanışı, komut 'python3 sunum/geriye_donuk.py b13k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 43 44 15'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:43 ''alîmun' (18. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Allah), esma_el alıntısı 'innehû 'alîmun bi-zâti's-sudûr' (yamalar/esma_el_8_43_44.txt); 8:44 esmâ yok; 8:43 lafız (3. ve 15. kelime); 8:44 lafız (12. ve 17. kelime); Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 43 44 15'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:43 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu; 8:44 muhur hayır / ölçüm esmâ yok — uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(43, 45)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 43 44 15'): KALAN_P",
 "ölçüm aktör: 8:43 ve 8:44 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:43 şart — COND 1 'lev' (7.), EMPH 2 'le' (10.), 'le' (11.); 8:44 haber — kip yok",
 "morph T ('iz' 8:43 1., 8:44 1. ve 3.), P ('fî' 8:43 4. ve 12., 8:44 5. ve 9.; 'bi' 8:43 19.; 'ilâ' 8:44 16.), REM ('ve' 8:43 7. ve 14., 8:44 16.), CONJ ('ve' 8:43 11., 8:44 1. ve 8.), ACC ('lâkinne' 8:43 14.; 'inne' 8:43 17.), PRP ('li' 8:44 11.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:43 yıldız yok; 8:44 ★ (kaynak allah, z=1,58)",
 "fâsıla: 8:42 م → 8:43 ر (" + _F[0] + ") — R sınıfı → 8:44 ر (" + _F[1] + ") — R sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:43 3:152 (emsal olarak basıldı); 8:44 8:42 (basılmış), okunmuş 1 ayet",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:43-44 tarandı)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:43 kalıp yok; 8:44 'qadâ allâh emr kâne mef'ûl' süzgeç GEÇER",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:43 3MS ('yurîkehumu' — fiil uyumu, fail 'llâhu' 3. kelime; 'erâkehum' ve 'selleme' — gönderge Allah lafzı), muhatap 2MP ('feşiltum', 'tenâza'tum'), muhatap 2MS eki ('yurîkehumu', 'menâmike'), 3MP eki ('yurîkehumu', 'erâkehum' — gönderge 8:42 5. kelime), 3MS eki ('innehû' — gönderge 'llâhe' 15. kelime); "
 "8:44 3MS ('yurîkumûhum', 'yuqallilukum' — gönderge 8:43 15. kelime; 'yaqdiya' — fiil uyumu, fail 'llâhu' 12. kelime; 'kâne' — gönderge 'emran' 13. kelime), muhatap 2MP ('l-teqaytum'), 3FS ('turce'u' — edilgen, naib-i faili 'l-umûr' 19. kelime; cinsiyet farkı), muhatap 2MP eki ('yurîkumûhum', 'a'yunikum', 'yuqallilukum'), 3MP eki ('yurîkumûhum', 'a'yunihim' — gönderge 8:42 5. kelime)",
 "8:43-44 gönderge zinciri: 8:43 'erâkehum' göndergesi 'llâhu' (3. kelime), 'selleme' ve 'innehû' göndergesi 'llâhe' (15. kelime), 3MP eklerinin göndergesi 8:42 5. kelime; 8:44 'kâne' göndergesi 'emran' (13. kelime), 3MS göndergesi 8:43 15. kelime, 3MP eklerinin göndergesi 8:42 5. kelime (okuma)",
 "edilgen: 8:44 'turce'u' (18. kelime; ölçüm EDİLGEN 1/6 fiil); 8:43 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:43 ve 8:44 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 43 44 15' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:43 've lev' (7.) REM, 've le-tenâza'tum' (11.) CONJ, 've lâkinna' (14.) REM; 8:44 've iz' (1.) ve 've yuqallilukum' (8.) CONJ, 've ile' (16.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:44 ◈B عين ('a'yunikum' 6. kelime, 'a'yunihim' 10. kelime — B3; anlam notu: gözde azlık görünümü); 8:43 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 43 44 15'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 2 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:43 (3:152), 8:44 (eş yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:43 أله ×2, رأي ×2; 8:44 أله ×2, أمر ×2, عين ×2, قلل ×2 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:43 T 'iz' kapsam dışı, muhatap geçişi 2MP → 2MS, 2MP, şart → cevap ('lev' 7. kelime), şahıs geçişi 2 → 3, edim geçişi şart → şart; 8:44 T 'iz' kapsam dışı, muhatap geçişi 2MS, 2MP → 2MP, şahıs geçişi 3 → 2, edim geçişi şart → haber, bölüm kapanışı; ölçüm iltifât 8:43-44 0",
 "sözdizimi (okuma; morph etiketiyle): 8:43 'le-feşiltum ve le-tenâza'tum' — 'lev' cevabı iki EMPH fiil (morph EMPH + V; CONJ + EMPH + V); 8:44 've ile'llâhi turce'u'l-umûr' — tümleç öne, edilgen fiil (morph REM + P + PN + V PASS + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:43 10-13. kelime — sûre dışı lemma dizisi eşi 3:152 (sayım: 'dizi 8 43 10 13'); 8:43 18-20. kelime — lemma dizisi 12 ayet (sayım: 'dizi 8 43 18 20'); 8:44 11-15. kelime — sûre içi lemma dizisi eşi 8:42 (sayım: 'dizi 8 44 11 15'); 8:44 16-19. kelime — lemma dizisi 6 ayet (sayım: 'dizi 8 44 16 19'); "
 "8:43 kök أله ve رأي ikilemesi, 8:44 kök أله, أمر, عين ve قلل ikilemesi; geniş eşli sayımlar: " + (GENIS or 'yok') + "; anılan çok ayetli uzun sayımlar: 'say 8:44 11-15' (2 ayet)",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 15'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'fi'l-emri' 8:43 'işte' / 3:152 'işte' (emsal metninde) — çakışma değil (bayt eşit; 'dizi 8 43 10 13' emsali); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:43 'yurîkehumu' IMPF — meal 'gösteriyordu'; 'erâkehum' PERF — meal 'gösterseydi'; 'feşiltum' PERF — meal 'yılgınlığa düşer'; 'tenâza'tum' PERF — meal 'çekişirdiniz'; 'selleme' PERF — meal 'korudu'; "
 "8:44 'yurîkumûhum' IMPF — meal 'gösteriyor'; 'teqaytum' PERF — meal 'karşılaştığınız'; 'yuqallilukum' IMPF — meal 'azaltıyordu'; 'yaqdiya' IMPF SUBJ — meal 'hükme bağlasın'; 'kâne' PERF — meal süreklilik ('yapılmış' içinde); 'turce'u' IMPF — meal 'döndürülür'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'yurîkehumu' IMPF 8:43'te geçmiş sürerlik ('-iyordu') ile; 'erâkehum' PERF 8:43'te şart ('-seydi') ile; 'feşiltum' PERF 8:43'te şart cevabı ('-er') ile; 'tenâza'tum' PERF 8:43'te şart cevabı ('-irdiniz') ile; "
 "'yurîkumûhum' IMPF 8:44'te geçmiş sürerlik ('-iyor') ile; 'teqaytum' PERF 8:44'te sıfat-fiil ('-tığınız') ile; 'yuqallilukum' IMPF 8:44'te geçmiş sürerlik ('-ıyordu') ile; 'yaqdiya' IMPF SUBJ 8:44'te amaç ('-sın') ile; 'kâne' PERF 8:44'te süreklilik ('yapılmış' içinde) ile; 'turce'u' IMPF 8:44'te geniş zaman ('-ür') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): " + BOLEDAT,
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 43 44 15'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:43 tarayıcı adayı (kök نوم; A_şart, F_ölçü) çıpa değil — rüya anlatısı; 8:44 tarayıcı adayı (kök عين; B_ta’lîl, F_ölçü) çıpa değil — algı anlatısı (cipa_tarama8_adaylari.json); doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:44 ayet içi karşıt çift yok; 8:43 ayet içi karşıt çift 'qalîlen' / 'kesîran' (6. / 9. kelime; okuma); ◇ eşlemesi 8:43 ('qalîlen' / 'kesîran'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm sınırı 8:44 → sonraki bölüm (bölüm 6 kapanışı; bağ kurulmadı, kayıt)",
 "aday 1041: kök أله 8:43 ve 8:44 ile blok içi; kök أمر 8:43 ve 8:44 ile blok içi; kök قلل 8:43 ve 8:44 ile blok içi; kök رأي 8:43 ve 8:44 ile blok içi; bölümün önceki bloğuyla ortak kökler: أله (8:42 / 8:43), أمر (8:42 / 8:43), علم (8:42 / 8:43), فعل (8:42 / 8:44), قضي (8:42 / 8:44), كون (8:42 / 8:44), لقي (8:41 / 8:44); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 6-2 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 14 ve 15; bölüm kapanışı; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b15/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 43 44 15'; lem_bozuk.py 15 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 43 44 → AYN_SONUC; sunum/bolum4_kurallar.py 43 44 15 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 43 44 15 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 62)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 15 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal 3:152 (sayım 'say 8:43 12-13') — emsal_8_43_44.md; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('feşil' (morph LEM ham biçim), 'tenâza'u' (morph LEM ham biçim), 'fî', 'emr', ''alîm', 'zû', 'sadr', 'qadâ', 'allâh', 'kâne', 'mef'ûl', 'ilâ', 'race'a'); joker '_' bu bloğun kalıplarında yok; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
