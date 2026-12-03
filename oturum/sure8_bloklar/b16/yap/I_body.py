_OL = [l.replace('**', '') for l in open('/home/claude/b16/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b16/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
GENIS = run('/home/claude/sunum/yardimci/genis.py', '16')
BOLEDAT = "'ellezî' ('-anlar' / '-enler') — çakışma değil (ünlü uyumu); 'fe' ('yoksa' / karşılıksız / CAUS ve RSLT ayrımı) — çakışma değil (sonuç ve cevap başı); 'kum' (iyelik eki / karşılıksız) — çakışma değil (tamlayan ve şahıs fiil ekinde); 'lâ' ('-ma-' / '-me-') — çakışma değil (ünlü uyumu); 've' ('ve' / karşılıksız) — çakışma değil (atıf ve cümle başı)"
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 44, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: sûre 8 bölüm 6 kapanışı araçları (sunum/bolum62_kurallar.py, geriye_donuk.py bolum62 satırı, mutasyon_sina.py b62 sınamaları) blok 15 kapanış commit'inden beri yürürlükte; bölüm 7 açılışında ARIZA üreticisinin bölüm kuralları aralığı bolum62 kurallarını da kapsayacak biçimde genişletildi (range(7, 63); öz denetim maddesi buna göre); mutasyon_sina — mutasyon sınaması 647 / 647; ",
 "basilan satır sayısı (blok anı): 799",
 "geriye dönük koşu (sûre 8 bölüm 6 kapanışı, komut 'python3 sunum/geriye_donuk.py b15k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 45 47 16'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:47 'muhît' (17. kelime) — esma_el 'ilahi', kural ''ve'llâhu X' kuralı' (Allah), esma_el alıntısı 've'llâhu bi-mâ ya'melûne muhît' (yamalar/esma_el_8_45_47.txt); 8:45 ve 8:46 esmâ yok; 8:45 lafız (9. kelime); 8:46 lafız (2. ve 11. kelime); 8:47 lafız (13. ve 14. kelime); Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 45 47 16'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:45 ve 8:46 muhur hayır / ölçüm esmâ yok — uyuşuyor; 8:47 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(45, 48)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 45 47 16'): KALAN_P",
 "ölçüm aktör: 8:45, 8:46 ve 8:47 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:45 emir, nida — IMPV 2 'sbutû' (7.), 'zkuru' (8.), VOC 1 'yâ' (1.); 8:46 emir, yasak — IMPV 2 'atî'u' (1.), 'sbirû' (9.), PRO 1 'lâ' (4.); 8:47 yasak — PRO 1 'lâ' (1.)",
 "morph REL ('llezîne' 8:45 2., 8:47 3.; 'mâ' 8:47 15.), T ('izâ' 8:45 4.), RSLT ('fe' 8:45 7.), CONJ ('ve' 8:45 8., 8:46 1., 3., 4., 7. ve 9., 8:47 1. ve 8.), ACC ('le'alle' 8:45 11.; 'inne' 8:46 10.), CAUS ('fe' 8:46 6.), LOC ('ma'a' 8:46 12.), P ('ke' 8:47 3.; 'min' 8:47 5.; ''an' 8:47 11.; 'bi' 8:47 15.), CIRC ('ve' 8:47 10.), REM ('ve' 8:47 14.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:45 yıldız yok; 8:46 ★★ (kaynak allah, z=2,55); 8:47 ★ (kaynak allah, z=1,82)",
 "fâsıla: 8:44 ر → 8:45 ن (" + _F[0] + ") — N sınıfı → 8:46 ن (" + _F[1] + ") — N sınıfı → 8:47 ط (" + _F[2] + ") — ط sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:45 62:10 (emsal olarak basıldı); 8:46 xref yok; 8:47 3:120 (emsal olarak basıldı), 57:10 (emsal olarak basıldı), okunmuş 2 ayet",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:45-47 tarandı)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:45 'eyy _ âmene _ laqu' süzgeç GEÇER, 'eyy _ âmene' süzgeç GEÇER; 8:46 'etâ'a allâh rasûl _' süzgeç GEÇER, 'etâ'a allâh rasûl' süzgeç GEÇER, '_ allâh ma'a' süzgeç GEÇMEZ, 'allâh ma'a sâbir' süzgeç GEÇMEZ; 8:47 'sadde 'an sebîl allâh' süzgeç GEÇER, 'allâh _ 'amile' süzgeç GEÇER, '_ kâne _' süzgeç GEÇMEZ",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:45 muhatap 2MP ('laqîtum', 'sbutû', 'zkuru', 'tuflihûn'; eki 'le'allekum'), 3MP ('âmenû' — gönderge 'llezîne' 2. kelime); 8:46 muhatap 2MP ('atî'u', 'tenâza'û', 'tefşelû', 'sbirû'; eki 'rîhukum'), 3FS ('tezhebe' — fiil uyumu, fail 'rîhukum' 8. kelime), 3MS eki ('rasûlehû' — gönderge 'llâhe' 2. kelime); "
 "8:47 muhatap 2MP ('tekûnû'), 3MP ('xaracû', 'yesuddûne', 'ya'melûne' — gönderge 'llezîne' 3. kelime; eki 'diyârihim')",
 "8:45-47 gönderge zinciri: 8:45 'âmenû' göndergesi 'llezîne' (2. kelime); 8:46 'rasûlehû' göndergesi 'llâhe' (2. kelime); 8:47 3MP göndergesi 'llezîne' (3. kelime) (okuma)",
 "edilgen: 8:45, 8:46 ve 8:47 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:45, 8:46 ve 8:47 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 45 47 16' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:45 'fe'sbutû' (7.) RSLT, 've'zkuru' (8.) CONJ; 8:46 've atî'u' (1.), 've rasûlehû' (3.), 've lâ' (4.), 've tezhebe' (7.) ve 've'sbirû' (9.) CONJ, 'fe-tefşelû' (6.) CAUS; 8:47 've lâ' (1.) ve 've ri'â'e' (8.) CONJ, 've yesuddûne' (10.) CIRC, 've'llâhu' (14.) REM",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:46 ◈K روح ('rîhukum' 8. kelime — K1; anlam notu: güç, mecaz); 8:47 ◈B أنس ('n-nâsi' 9. kelime — B1); 8:45 tetik yok",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 45 47 16'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:45 (62:10), 8:46 (3:120 — çapraz bağ), 8:47 (3:120, 57:10); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:46 أله ×2, صبر ×2; 8:47 أله ×2 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:45 nidâ, şart → cevap ('izâ' 4. kelime), muhatap 2MP, şahıs geçişi yok, edim geçişi haber → emir, nida, bölüm açılışı; 8:46 muhatap 2MP, şahıs geçişi yok, edim geçişi emir, nida → emir, yasak; 8:47 muhatap 2MP, şahıs geçişi 2 → 3, edim geçişi emir, yasak → yasak; ölçüm iltifât 8:45-47 0",
 "sözdizimi (okuma; morph etiketiyle): 8:46 've lâ tenâza'û fe-tefşelû ve tezhebe rîhukum' — yasak ve 'fe' ile sonuç (morph CONJ + PRO + V JUS; CAUS + V SUBJ; CONJ + V SUBJ + N); 8:47 'bataran ve ri'â'e'n-nâsi' — iki mef'ûlun leh (morph N ACC; CONJ + N VN ACC)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:45 1-5. kelime ile açılıyor — sûre içi lemma dizisi eşi 8:15 (sayım: 'dizi 8 45 1 5'); 8:45 8-12. kelime — sûre dışı lemma dizisi eşi 62:10 (sayım: 'dizi 8 45 8 12'); 8:46 1-4. kelime ile açılıyor — sûre içi lemma dizisi eşi 8:20 (sayım: 'dizi 8 46 1 4'); 8:47 10-13. kelime — sûre içi lemma dizisi eşi 8:36 (sayım: 'dizi 8 47 10 13'); 8:47 14-17. kelime — sûre dışı lemma dizisi eşi 3:120 (sayım: 'dizi 8 47 14 17'); "
 "8:46 10-13. kelime — lemma dizisi 2 ayet (sayım: 'dizi 8 46 10 13'); 8:46 kök أله ve صبر ikilemesi, 8:47 kök أله ikilemesi; geniş eşli sayımlar: " + (GENIS or 'yok'),
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 16'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'ve'zkuru'llâhe kesîran le'allekum tuflihûn' 8:45 've Allah'ı çok anın ki kurtuluşa eresiniz' / 62:10 've Allah'ı çok anın ki kurtuluşa eresiniz' (emsal metninde) — çakışma değil (bayt eşit); "
 "'bi-mâ ya'melûne muhît' 8:47 'yaptıklarını kuşatandır' / 3:120 'yaptıklarını kuşatandır' (emsal metninde) — çakışma değil (bayt eşit; 'dizi 8 47 14 17' emsali); 'inna'llâhe' 8:46 'Şüphesiz Allah' / 3:120 'Şüphesiz Allah' (emsal metninde) — çakışma değil (bayt eşit; çapraz bağ); "
 "'sebîli'llâhi' 8:47 'Allah yolundan' / 57:10 'Allah yolunda' (emsal metninde) — çakışma — tam okuma sonu (ayrılma / bulunma eki; 'dizi 8 47 12 14' emsali); 've'llâhu bi-mâ ya'melûne' 8:47 'Allah yaptıklarını' / 57:10 'Allah yaptıklarınızdan' (emsal metninde) — çakışma — tam okuma sonu (3MP / 2MP iyelik, belirtme / ayrılma eki; 'dizi 8 47 14 16' emsali); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:45 'âmenû' PERF — meal 'iman edenler'; 'laqîtum' PERF — meal 'karşılaştığınızda'; 'sbutû' IMPV — meal 'sebat edin'; 'zkuru' IMPV — meal 'anın'; 'tuflihûn' IMPF — meal 'kurtuluşa eresiniz'; "
 "8:46 'atî'u' IMPV — meal 'itaat edin'; 'tenâza'û' IMPF JUS — meal 'çekişmeyin'; 'tefşelû' IMPF SUBJ — meal 'yılgınlığa düşersiniz'; 'tezhebe' IMPF SUBJ — meal 'gider'; 'sbirû' IMPV — meal 'Sabredin'; "
 "8:47 'tekûnû' IMPF JUS — meal 'olmayın'; 'xaracû' PERF — meal 'çıkıp'; 'yesuddûne' IMPF — meal 'alıkoyanlar'; 'ya'melûne' IMPF — meal 'yaptıklarını'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'âmenû' PERF 8:45'te sıfat-fiil ('-enler') ile; 'laqîtum' PERF 8:45'te zaman ('-tığınızda') ile; 'tuflihûn' IMPF 8:45'te umut ('-esiniz') ile; 'tenâza'û' IMPF JUS 8:46'da yasak ('-meyin') ile; 'tefşelû' IMPF SUBJ 8:46'da sonuç geniş zaman ('-ersiniz') ile; 'tezhebe' IMPF SUBJ 8:46'da sonuç geniş zaman ('-er') ile; "
 "'tekûnû' IMPF JUS 8:47'de yasak ('-mayın') ile; 'xaracû' PERF 8:47'de zarf-fiil ('-ıp') ile; 'yesuddûne' IMPF 8:47'de sıfat-fiil ('-anlar') ile; 'ya'melûne' IMPF 8:47'de sıfat-fiil ('-tıklarını') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): " + BOLEDAT,
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 45 47 16'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:45-47 tarayıcı vermedi (cipa_tarama8_adaylari.json) — karşılaşmada sebat, gücün gitmesi (mecaz), yurttan çıkış anlatısı; doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:45, 8:46 ve 8:47 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm sınırı 8:44 → 8:45 (8:44 işlerin Allah'a döndürülmesiyle bölüm 6 kapanışı, 8:45 'yâ eyyuhe'llezîne âmenû' nidâsıyla bölüm 7 açılışı; bağ kurulmadı, kayıt)",
 "aday 1041: kök أله 8:45, 8:46 ve 8:47 ile blok içi; bölümün önceki bloğu yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 7-1 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 16, 17, 18 ve 19; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b16/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 45 47 16'; lem_bozuk.py 16 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 45 47 → AYN_SONUC; sunum/bolum4_kurallar.py 45 47 16 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 45 47 16 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 63)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 16 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal 62:10 (sayım 'say 8:45 8-12'), 3:120 (sayım 'say 8:47 15-17') ve 57:10 (sayım 'say 8:47 12-13') — emsal_8_45_47.md; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('eyy', 'ellezî', 'âmene', 'izâ', 'laqu' (morph LEM ham biçim), 'zekera', 'allâh', 'kesîr', 'le'alle', 'eflaha', 'etâ'a', 'rasûl', 'lâ', 'inne', 'ma'a', 'sâbir', 'kâne', 'sadde', ''an', 'sebîl', 'mâ', ''amile', 'muhît'); joker '_' yalnız ölçüm kalıplarındaki lemmasız öğede; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
