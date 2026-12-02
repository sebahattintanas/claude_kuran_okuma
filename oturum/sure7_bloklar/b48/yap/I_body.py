_OL = [l.replace('**', '') for l in open('/home/claude/b48/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b48/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK1 + "', _esc2(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[1]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 177, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi (repo HEAD ile fark yok); bölüm 17 kapanışı (bölüm denetimi ve sunum/bolum53_kurallar.py) ayrı commit'te, bu bloktan sonra; "
 "basilan satır sayısı (blok anı): 682",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 178 179 48'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:178-179 esmâ yok (yamalar/esma_el_7_178_179.txt — kayıt yok); 7:178 lafız (3. kelime); 7:179 lafız yok; 7:178-179 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 178 179 48'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(178, 180)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 178 179 48'): KALAN_P",
 "ölçüm aktör: 7:178 aktör yok; 7:179 adlı cehennem (3. kelime; rol mecrur)",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:178 şart — COND 2 'men' (1.), 'men' (6.); 7:179 haber — CERT 1 'qad' (1.), EMPH 1 'le' (1.), NEG 3 'lâ' (10.), 'lâ' (15.), 'lâ' (20.), biçim IDRAB",
 "morph RSLT ('fe' 7:178 4. ve 8.), CONJ ('ve' 7:178 6., 've' 7:179 7., 13. ve 18.), DEM ('ulâ'ike' 7:178 8., 7:179 23. ve 28.), REM ('ve' 7:179 1.), RET ('bel' 7:179 25.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:179 ★ (kaynak n, z=1,87); 7:178 yıldız yok",
 "fâsıla: 7:177 ن → 7:178 ن (" + _F[0] + ") → 7:179 ن (" + _F[1] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:178 xref yok; 7:179 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:178 nakarat3 kalıbı yok; 7:179 'min cinn ins' süzgeç GEÇMEZ",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:178 3MS ('yehdi' — fiil uyumu, fail 3. kelime; 'yudlil' — gönderge 'llâhu' 3. kelime; zamir 'fe-huve' — gönderge 'men' 1. kelime), 3MP zamiri ('humu' — gönderge 'men' 6. kelime); "
 "7:179 konuşan 1P ('zere'nâ'), 3MP ('yefqahûne', 'yubsirûne', 'yesme'ûne'; zamirler 'lehum', 'hum', 'humu' — gönderge 'kesîren' 4. kelime), 3FS zamiri ('bihâ' — gönderge 'qulûbun', 'a'yunun', 'âzânun')",
 "7:178-179 gönderge zinciri: 7:178 3MS göndergesi 'men' ve 'llâhu', 3MP göndergesi 'men'; 7:179 3MP göndergesi 'kesîren', 3FS göndergesi 'qulûbun', 'a'yunun' ve 'âzânun' (okuma)",
 "edilgen: 7:178 ve 7:179 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:178 ve 7:179 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 178 179 48' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:178 'fe-huve' (4.) ve 'fe-ulâ'ike' (8.) RSLT, 've men' (6.) CONJ; 7:179 've le-qad' (1.) REM, 've'l-insi' (7.), 've lehum' (13.) ve 've lehum' (18.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:179 ◈B أنس ('l-insi' 7. kelime — B1); 7:179 ◈B قلب ('qulûbun' 9. kelime — B3); 7:179 ◈B عين ('a'yunun' 14. kelime — B3); 7:179 ◈B بصر ('yubsirûne' 16. kelime — B3); 7:179 ◈B سمع ('yesme'ûne' 21. kelime — B3); 7:179 ◈B نعم ('l-en'âmi' 24. kelime — B1)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 178 179 48'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:178 (18:17), 7:179 (25:44, 16:108); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:178 هدي ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:178 şart → cevap (ayet içi; 'men' 1. ve 6. kelime), şahıs geçişi yok, edim geçişi haber → şart; 7:179 bölüm kapanışı, şahıs geçişi yok, edim geçişi şart → haber; ölçüm iltifât 7:178-179 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:178 'fe-ulâ'ike humu'l-xâsirûn' — işaret, fasl zamiri ve haber (morph RSLT + DEM + PRON + N); 7:179 'bel hum edallu' — idrâb ve tafdîl (morph RET + PRON + N)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:178 1-4. kelime — 18:17 ile harekesiz eş (sayım: 'say 7:178 1-4'); 7:179 24-27. kelime — 25:44 ile harekesiz eş (sayım: 'say 7:179 24-27'); 7:179 29-30. kelime — 16:108 ile harekesiz eş (sayım: 'say 7:179 29-30'); "
 "7:178 kök هدي ikilemesi; geniş eşli sayımlar: GENIS",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 48'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'men yehdi'llâhu' 7:178 'Allah kimi doğru yola iletirse' / 18:17 'Allah kimi doğru yola iletirse' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'men yehdi'llâhu fe-huve' sayım etiketine bölündü, bayt eşit); "
 "'men yehdi'llâhu fe-huve' 7:178 'Allah kimi doğru yola iletirse o' / 18:17 'Allah kimi doğru yola iletirse o' (emsal metninde) — çakışma değil (bayt eşit); "
 "'ke'l-en'âmi' 7:179 'davarlar gibidir' / 25:44 'davarlar gibidir' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı 'ke'l-en'âmi bel hum edallu' sayım etiketine bölündü, bayt eşit); "
 "'ve men yudlil' 7:178 'kimi de saptırırsa' / 18:17 'kimi de saptırırsa' (emsal metninde) — çakışma değil (bayt eşit); "
 "'bel hum edallu' 7:179 'hatta daha sapkındırlar' / 25:44 'hatta yolca daha sapkındırlar' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbı 'ke'l-en'âmi bel hum edallu' sayım etiketine bölündü, emsalde temyiz 'sebîlen' — 'yolca'); "
 "'humu'l-ğâfilûn' 7:179 'habersizlerdir' / 16:108 'gafil olanlar da onlardır' (emsal metninde) — çakışma — tam okuma sonu ('habersiz' / 'gafil olan' — sûre içi karşılık 'habersiz'); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:178 'yehdi' IMPF JUS — meal 'iletirse'; 'yudlil' IMPF JUS — meal 'saptırırsa'; 7:179 'zere'nâ' PERF — meal 'yarattık'; 'yefqahûne' IMPF IND — meal 'kavramazlar'; 'yubsirûne' IMPF IND — meal 'görmezler'; 'yesme'ûne' IMPF IND — meal 'işitmezler'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'yehdi', 'yudlil' IMPF JUS 7:178'de şart ('-irse', '-ırsa') ile; 'yefqahûne', 'yubsirûne', 'yesme'ûne' IMPF 7:179'da geniş zaman ('-mazlar', '-mezler') ile; "
 "'zere'nâ' PERF 7:179'da '-tık' ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'bi' ('-la' / 'yüzünden' / belirtme eki / karşılıksız) — çakışma değil (araç, sebep, fiil yönetimi ve zâid 'bi'); 'fe' ('da' / karşılıksız) — çakışma değil (atıf, cümle başı ve şart cevabı); 'hum' ('-lar' / 'Onlara' / 'onlardan' / 'onları' / 'onların' / iyelik eki / karşılıksız) — çakışma değil (özne eki, fiil yönetimi, ayrılma, nesne, tamlama ve fasl zamiri); 'hâ' ('onlardan' / 'onlarla') — çakışma değil (ayrılma ve araç); 'le' ('Andolsun' / karşılıksız) — çakışma değil (yemin lâmı ve cevap lâmı); 'li' ('için' / 'vardır') — çakışma değil (amaç ve sahiplik); 'lâ' ('-ma-' / '-me-') — çakışma değil (ünlü uyumu); 've' ('de' / 've' / karşılıksız) — çakışma değil (atıf ve cümle başı); 'zâ' ('bundan' / 'böyle' / 'bu' / 'işte onlar') — çakışma değil (işaret, ayrılma, benzetme ve çoğul işaret)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 178 179 48'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:178-179 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:178 ayet içi karşıt çift 'yehdi' / 'yudlil' (2. / 7. kelime; okuma); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök ضلل 7:178 ('yudlil') ve 7:179 ('edallu') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: غفل (7:172 / 7:179); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 17-3 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 46, 47 ve 48; bölüm kapanışı bu blokta; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b48/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 178 179 48'; lem_bozuk.py 48 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 178 179 → AYN_SONUC; sunum/bolum4_kurallar.py 178 179 48 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 178 179 48 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 53)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 48 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('men', 'hedâ', 'allâh', 'zâ', 'xâsir', 'min', 'cinn', 'ins', 'na'am', 'bel', 'edall', 'ğâfil'); joker '_' lemmasız zamir öğesinde ('hum' — 7:178 9. kelime, 7:179 26. ve 29. kelime); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
