_OL = [l.replace('**', '') for l in open('/home/claude/b07/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b07/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 19, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: sûre 8 bölüm 3 kapanışı araçları (sunum/bolum59_kurallar.py, geriye_donuk.py bolum59 satırı, mutasyon_sina.py b59 sınamaları); mutasyon_sina — mutasyon sınaması 617 / 617; "
 "basilan satır sayısı (blok anı): 760",
 "geriye dönük koşu (sûre 8 bölüm 3 kapanışı, komut 'python3 sunum/geriye_donuk.py b06k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 20 23 07'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:20-23 esmâ yok, esma_el kaydı yok; 8:20 lafız (5. kelime); 8:21 lafız yok; 8:22 lafız (5. kelime); 8:23 lafız (3. kelime); Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 20 23 07'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:20-23 muhur hayır / ölçüm esmâ yok — uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(20, 24)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 20 23 07'): KALAN_P",
 "ölçüm aktör: 8:20, 8:21, 8:22 ve 8:23 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:20 emir, yasak, nida — IMPV 1 'atî'û' (4.), PRO 1 'lâ' (7.), VOC 1 'yâ' (1.); 8:21 yasak — PRO 1 'lâ' (1.), NEG 1 'lâ' (7.); 8:22 haber — NEG 1 'lâ' (9.); 8:23 şart — COND 2 'lev' (1., 7.), EMPH 2 'le' (6., 9.)",
 "morph REL ('llezîne' 8:20 2., 8:21 3., 8:22 8.), CONJ ('ve' 8:20 6. ve 7., 8:21 1., 8:23 7.), CIRC ('ve' 8:20 10., 8:21 6., 8:23 10.), ACC ('inne' 8:22 1.), LOC (''inda' 8:22 4.), REM ('ve' 8:23 1.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:20, 8:21, 8:22 ve 8:23 yıldız yok",
 "fâsıla: 8:19 ن → 8:20 ن (" + _F[0] + ") → 8:21 ن (" + _F[1] + ") → 8:22 ن (" + _F[2] + ") → 8:23 ن (" + _F[3] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:20 xref 3:32, 4:59, 47:33 — hepsi emsal olarak basıldı (sayım 4-5. ve 1-5. kelime listelerinde); 8:21 xref yok; 8:22 xref yok; 8:23 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:20 'etâ'a allâh rasûl _' süzgeç GEÇER, 'eyy _ âmene' süzgeç GEÇER, 'etâ'a allâh rasûl' süzgeç GEÇER; 8:21 '_ kâne _' süzgeç GEÇMEZ; 8:22 '_ şerr dâbbe 'ind allâh' süzgeç GEÇER; 8:23 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:20 muhatap 2MP ('atî'û', 'tevellev', 'tesme'ûn'; zamir 've entum'), 3MP ('âmenû' — gönderge 'llezîne'), 3MS ekleri ('rasûlehû' — gönderge 'llâhe'; ''anhu' — gönderge 'rasûlehû'); 8:21 muhatap 2MP ('tekûnû'), 3MP ('qâlû', 've hum', 'yesme'ûn' — gönderge 'ke'llezîne'), konuşan 1P ('semi'nâ' — söz içi); "
 "8:22 3MP ('ya'qilûn' — gönderge 'llezîne' 8. kelime); 8:23 3MS (''alima' — fiil uyumu, fail 'llâhu' 3. kelime; 'esme'a' 6. ve 8. kelime — gönderge 'llâhu'), 3MP ('fîhim', 'esme'ahum' ekleri, 'le-tevellev', 've hum' — gönderge 8:22 8. kelime)",
 "8:20-23 gönderge zinciri: 8:20 3MP göndergesi 'llezîne', 3MS eki göndergesi 'llâhe' ('rasûlehû') ve 'rasûlehû' (''anhu' — elçi); 8:21 3MP göndergesi 'ke'llezîne' (işittik diyenler); 8:22 3MP göndergesi 'llezîne'; 8:23 3MS göndergesi 'llâhu', 3MP göndergesi 8:22 'llezîne' (akletmeyenler) (okuma)",
 "edilgen: 8:20-23 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:21 söz içi 5. kelime ('qâlû' 4. kelime ardından; 6. kelimede anlatı döner); 8:20, 8:22 ve 8:23 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 20 23 07' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:20 've rasûlehû' (6.) ve 've lâ' (7.) CONJ, 've entum' (10.) CIRC; 8:21 've lâ' (1.) CONJ, 've hum' (6.) CIRC; 8:23 've lev' (1.) REM, 've lev' (7.) CONJ, 've hum' (10.) CIRC",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:20 ◈B سمع ('tesme'ûn' 11. kelime — B3); 8:21 ◈B سمع ('semi'nâ' 5. kelime — B3); 8:21 ◈B سمع ('yesme'ûn' 8. kelime — B3); 8:22 ◈B دبب ('devâbbi' 3. kelime — B1); 8:23 ◈B سمع ('esme'ahum' 6. kelime — B3); 8:23 ◈B سمع ('esme'ahum' 8. kelime — B3)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 20 23 07'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 0 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:20 (3:32, 4:59, 47:33), 8:21 (yok), 8:22 (yok), 8:23 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:21 سمع ×2, 8:23 سمع ×2 (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:20 nidâ, muhatap 2MP, şahıs geçişi yok, edim geçişi şart → emir, yasak, nida, bölüm açılışı; 8:21 muhatap 2MP, söz açılır ve kapanır (5. kelime), konuşan 1P, şahıs geçişi 2 → 3, edim geçişi → yasak; 8:22 şahıs geçişi yok, edim geçişi yasak → haber; 8:23 şart → cevap (ayet içi; 'lev' 1. ve 7. kelime), şahıs geçişi yok, edim geçişi haber → şart; ölçüm iltifât 8:20-23 0",
 "sözdizimi (okuma; morph etiketiyle): 8:21 've hum lâ yesme'ûn' — hâl cümlesi (morph CIRC + PRON + NEG + V)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:20 1-5. kelime — sûre dışı lemma dizisi eşi 4:59 ve 47:33 (sayım: 'dizi 8 20 1 5'); 8:20 4-7. kelime — sûre içi lemma dizisi eşi (sayım: 'dizi 8 20 4 7'); 8:22 1-5. kelime — sûre içi lemma dizisi eşi (sayım: 'dizi 8 22 1 5'); "
 "8:21 ve 8:23 kök سمع ikilemesi; geniş eşli sayımlar: 'say 8:20 5-6' (41 ayet), 'say 8:21 6-7' (31 ayet), 'say 8:22 4-5' (58 ayet), 'say 8:22 8-9' (30 ayet)",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 07'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'yâ eyyuhe'llezîne âmenû' 8:20 'Ey inananlar' / 4:59 'Ey inananlar' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı iki satıra bölündü; bayt eşit); 'atî'û'llâhe' 8:20 'Allah'a itaat edin' / 4:59 'Allah'a itaat edin' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı iki satıra bölündü; bayt eşit); "
 "'yâ eyyuhe'llezîne âmenû' 8:20 'Ey inananlar' / 47:33 'Ey inananlar' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı iki satıra bölündü; bayt eşit); 'atî'û'llâhe' 8:20 'Allah'a itaat edin' / 47:33 'Allah'a itaat edin' (emsal metninde) — çakışma değil (daraltılmış kalıp — bag kalıbı iki satıra bölündü; bayt eşit); "
 "'atî'û'llâhe' 8:20 'Allah'a itaat edin' / 3:32 'Allah'a ve Elçi'ye itaat edin' (emsal metninde) — çakışma — tam okuma sonu (emsaller arası: 4:59 ve 47:33 alıntısı bayt eşit, 3:32'de 've Elçi'ye' araya girer; 'say 8:20 4-6' korpusta 1, 'dizi 8 20 4 6' 3:32'yi buluyor — yazım / çekim farkı 'rasûlehû' / 'r-rasûl'); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:20 'âmenû' PERF — meal 'inananlar'; 'atî'û' IMPV — meal 'itaat edin'; 'tevellev' IMPF JUS — meal 'çevirmeyin'; 'tesme'ûn' IMPF IND — meal 'işitirken'; 8:21 'tekûnû' IMPF JUS — meal 'olmayın'; 'qâlû' PERF — meal 'diyenler'; 'semi'nâ' PERF — meal 'işittik'; 'yesme'ûn' IMPF IND — meal 'İşitmedikleri'; "
 "8:22 'ya'qilûn' IMPF IND — meal 'akletmeyen'; 8:23 ''alima' PERF — meal 'bilseydi'; 'esme'a' PERF (6. kelime) — meal 'işittirirdi'; 'esme'a' PERF (8. kelime) — meal 'İşittirseydi'; 'tevellev' PERF — meal 'yüz çevirirlerdi'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'âmenû' PERF 8:20'de sıfat-fiil ('-anlar') ile; 'tevellev' IMPF JUS 8:20'de olumsuz emir ('-meyin') ile; 'tesme'ûn' IMPF IND 8:20'de zarf-fiil ('-irken') ile; 'tekûnû' IMPF JUS 8:21'de olumsuz emir ('-mayın') ile; 'qâlû' PERF 8:21'de sıfat-fiil ('-enler') ile; 'yesme'ûn' IMPF IND 8:21'de sıfat-fiil ('-dikleri') ile; "
 "'ya'qilûn' IMPF IND 8:22'de sıfat-fiil ('-en') ile; ''alima' PERF 8:23'te 'lev' ile şart ('-seydi') ile; 'esme'a' PERF 8:23'te 'le' ile şart cevabı ('-irdi', 6. kelime) ve 'lev' ile şart ('-seydi', 8. kelime) ile; 'tevellev' PERF 8:23'te 'le' ile şart cevabı ('-irlerdi') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'ellezî' ('-anlar' / '-en' / '-enler') — çakışma değil (sıfat-fiil eki, ünlü uyumu ve çokluk); 'hum' ('onlara' / karşılıksız) — çakışma değil (fiil yönetimi ve düşen özne / nesne); 'le' ('elbette' / karşılıksız) — çakışma değil (cevap pekiştirmesi; 9. kelimede fiil kipinde); 'lâ' ('-ma-' / '-me-') — çakışma değil (ünlü uyumu); 've' ('-ken' / 'de' / 'hâlde' / karşılıksız) — çakışma değil (hâl, atıf ve cümle başı)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 20 23 07'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:20-23 tarayıcı vermedi (cipa_tarama8_adaylari.json) — itaat buyruğu, işitmeyenlere benzeme yasağı, karşı olgusal şart, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:20-23 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm sınırı 8:19 → 8:20 (8:19 Allah'ın iman edenlerle beraberliği, 8:20 'yâ eyyuhe'llezîne âmenû' ile itaat buyruğu; bağ kurulmadı, kayıt)",
 "aday 1041: kök سمع 8:20 ('tesme'ûn'), 8:21 ('semi'nâ', 'yesme'ûn') ve 8:23 ('esme'ahum' ×2) ile blok içi; kök أله 8:20, 8:22 ve 8:23 ile blok içi; kök ولي 8:20 ve 8:23 ('tevellev') ile blok içi; okuma",
 "bölüm: " + BOL + " bölümü, bölüm 4-1 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 7, 8 ve 9; bölüm açılışı bu blokta; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b07/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 20 23 07'; lem_bozuk.py 06 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 20 23 → AYN_SONUC; sunum/bolum4_kurallar.py 20 23 07 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 20 23 07 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 58)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 7 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal 3:32 (sayım 'say 8:20 4-5'), 4:59 ve 47:33 (sayım 'say 8:20 1-5') — emsal_8_20_23.md; önceki basım (sunum/onceki_basim.py): " + ONC + "; say2.txt sayımı basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('eyy', 'âmene', 'etâ'a', 'allâh', 'rasûl', 'lâ', 'kâne', 'ellezî', 'inne', 'şerr', 'dâbbe', ''ind'); joker '_' ölçüm kalıbında lemmasız öğede ('llezîne' — 8:20 2. kelime; 'lâ' — 8:20 7. ve 8:21 1. kelime; 'ke'llezîne' — 8:21 3. kelime; 'inne' — 8:22 1. kelime); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]