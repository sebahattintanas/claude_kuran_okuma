_OL = [l.replace('**', '') for l in open('/home/claude/b44/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b44/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 165, x) for x in _PAT.get(n, [])]
    return '7:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: bu blokta araç kuralı değişmedi; "
 "basilan satır sayısı (blok anı): 661",
 "geriye dönük koşu (sûre 7 bölüm 15 kapanışı, komut 'python3 sunum/geriye_donuk.py b42k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 166 168 44'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 7:167 've innehû le-ğafûrun rahîm' (17-19. kelime) — esma_el 'ilahi', kural ''inne/enne' haberi' (Rab) ve 'rahîm' (19. kelime) için kural ''inne/enne' haberi' (Rab; morph ADJ ile 'ğafûr'un sıfatı) (yamalar/esma_el_7_166_168.txt); غَفُور ve رَحِيم lemmalarında önceki 'ilahi' kayıtlarıyla karar eş; 7:166 ve 7:168 esmâ yok; 7:166-168 lafız yok; 7:167 Rab (3. ve 14. kelime); 7:166 ve 7:168 Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 166 168 44'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 7:167 esma_kayit 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor, muhur_el EVET): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(166, 169)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 166 168 44'): KALAN_P",
 "ölçüm aktör: 7:166, 7:167 ve 7:168 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 7:166 emir — IMPV 1 'kûnû' (9.); 7:167 haber — EMPH 4 'le' (4.), 'n' (4.), 'le' (15.), 'le' (18.); 7:168 haber — kip yok",
 "morph REL ('mâ' 7:166 4., 'men' 7:167 9.), ACC ('inne' 7:167 13. ve 17., 'le'alle' 7:168 13.), LOC ('dûne' 7:168 8.), DEM ('zâlike' 7:168 9.), T ('fe-lemmâ' 7:166 1., 've iz' 7:167 1.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 7:167 ★ (kaynak rab, z=1,92); 7:166 ve 7:168 yıldız yok",
 "fâsıla: 7:165 ن → 7:166 ن (" + _F[0] + ") → 7:167 م (" + _F[1] + ") → 7:168 ن (" + _F[2] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 7:166 2:65 (emsal olarak basıldı); 7:167 2:49 (basılmış), 6:165 (basılmış), 7:141 (basılmış), 14:6 (basılmış); 7:168 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 7:167 'yesûmu sû' 'azâb' süzgeç GEÇMEZ",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "7:166 3MP (''atev', 'nuhû' — gönderge 7:165 12. kelime; edilgen 'nuhû' — nâib fâil zamir; zamir 'lehumu'), 3MS eki (''anhu' — gönderge 'mâ' 4. kelime), konuşan 1P ('qulnâ'), söz içi muhatap 2MP ('kûnû'); 7:167 3MS ('te'ezzene' — fiil uyumu, fail 3. kelime; 'le-yeb'asenne' — gönderge 'rabbuke' 3. kelime; 'yesûmuhum' — gönderge 'men' 9. kelime; ek 've innehû' — gönderge 'rabbeke' 14. kelime), muhatap 2MS eki ('rabbuke', 'rabbeke'), 3MP eki (''aleyhim', 'yesûmuhum' — gönderge 7:166 8. kelime); "
 "7:168 konuşan 1P ('ve qatta'nâhum', 've belevnâhum'), 3MP ('yerci'ûn'; ekler 've qatta'nâhum', 've belevnâhum', 'minhumu', 've minhum', 'le'allehum' — gönderge 7:166 8. kelime)",
 "7:166-168 gönderge zinciri: 7:166 3MP göndergesi 7:165 12. kelime, 3MS göndergesi 'mâ'; 7:167 3MS göndergesi 'rabbuke', 'men' ve 'rabbeke', 3MP göndergesi 7:166 8. kelime; 7:168 3MP göndergesi 7:166 8. kelime (okuma)",
 "edilgen: 7:166 'nuhû' (5. kelime; ölçüm EDİLGEN 1/4 fiil); 7:167 ve 7:168 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 7:166 söz içi 9-11. kelime ('qulnâ lehumu' ardından; ayet sonunda kapanır); 7:167 söz yok; 7:168 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 166 168 44' — A3 aralığında morph REL; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 7:166 'fe-lemmâ' (1.) REM; 7:167 've iz' (1.) REM, 've innehû' (17.) CONJ; 7:168 've qatta'nâhum' (1.) REM, 've minhum' (7.), 've belevnâhum' (10.), 've's-seyyiâti' (12.) CONJ",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 7:167 ◈K يوم ('yevmi' 7. kelime — K2); 7:168 ◈K أرض ('l-ardi' 3. kelime — K1)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 166 168 44'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 3 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 7:166 (2:65), 7:167 (yok), 7:168 (yok); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 7:167 ربب ×2; ayetler arası kalıp yok (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 7:166 edilgen 'nuhû', söz açılır, söz kapanır (ayet içi), şahıs geçişi yok, edim geçişi haber → emir; 7:167 muhatap 2MS, şahıs geçişi yok, edim geçişi emir → haber; 7:168 şahıs geçişi yok, edim geçişi haber → haber; ölçüm iltifât 7:166-168 için 0 (sûre 6 bölüm 2 denetimi kuralı 7)",
 "sözdizimi (okuma; morph etiketiyle): 7:168 'minhumu's-sâlihûne ve minhum dûne zâlike' — öne alınmış haber ve mübteda; sonraki cümlede mübteda mahzuf (morph P + N + CONJ + P + LOC + DEM)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 7:166 9-11. kelime — 2:65 ile harekesiz eş (sayım: 'say 7:166 9-11'); 7:166 7-11. kelime — 2:65 ile öneksiz eş (sayım: 'say 7:166 7-11 --on'); 7:166 8-11. kelime — 2:65 ile lemma dizisi eşi (sayım: 'dizi 7 166 8 11'); "
 "7:167 13-19. kelime — 6:165 ile lemma dizisi eşi (sayım: 'dizi 7 167 13 19'); 7:167 10-12. kelime — 2:49, 7:141 ve 14:6 ile lemma dizisi eşi (sayım: 'dizi 7 167 10 12'); 7:167 kök ربب ikilemesi; geniş eşli sayımlar: 'say 7:167 18-19'",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 44'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'qulnâ' 7:166 'dedik' / 2:65 'demiştik' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — bag kalıbı 'lehumu kûnû qiradeten xâsi'în' dışında; emsalde fiil sonda, söz tırnak içinde; 'say 7:166 7-11 --on' 2:65 ile öneksiz eş); "
 "'lehumu' 7:166 'onlara' / 2:65 'onlara' (emsal metninde) — çakışma değil (bayt eşit; daraltılmış kalıp — bag kalıbı 'lehumu kûnû qiradeten xâsi'în' mealde bitişik değil); "
 "'kûnû qiradeten xâsi'în' 7:166 'Aşağılanmış maymunlar olun' / 2:65 'Aşağılanmış maymunlar olun' (emsal metninde) — çakışma değil (bayt eşit; daraltılmış kalıp — bag kalıbı 'lehumu kûnû qiradeten xâsi'în' mealde bitişik değil); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 7:166 ''atev' PERF — meal 'baş kaldırdıklarında'; 'nuhû' PERF edilgen — meal 'Yasaklandıkları'; 'qulnâ' PERF — meal 'dedik'; 'kûnû' IMPV — meal 'olun'; 7:167 'te'ezzene' PERF — meal 'bildirmişti'; 'le-yeb'asenne' IMPF IND — meal 'göndereceğini'; 'yesûmuhum' IMPF IND — meal 'tattıracak'; "
 "7:168 've qatta'nâhum' PERF — meal 'ayırdık'; 've belevnâhum' PERF — meal 'sınadık'; 'yerci'ûn' IMPF IND — meal 'dönerler'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): ''atev' PERF 7:166'da zarf-fiil ('-dıklarında') ile; 'nuhû' PERF 7:166'da sıfat-fiil ('-dıkları') ile; 'le-yeb'asenne' IMPF 7:167'de sıfat-fiil ('-eceğini') ile; 'yesûmuhum' IMPF 7:167'de sıfat-fiil ('-acak') ile; 'te'ezzene' PERF 7:167'de '-mişti' ile; "
 "'yerci'ûn' IMPF 7:168'de geniş zaman ('-erler') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): ''an' (ayrılma eki / belirtme eki / karşılıksız) — çakışma değil (fiil yönetimi); 'bi' ('-la' / '-le' / 'sebebiyle' / karşılıksız) — çakışma değil (araç, sebep ve ünlü uyumu); 'fî' (bulunma eki / karşılıksız) — çakışma değil (yer ve zaman); 'him' ('onlara' / 'üzerlerine' / iyelik eki) — çakışma değil (fiil yönetimi ve tamlama); 'ilâ' ('kadar' / 'karşı') — çakışma değil (zaman sınırı ve yönelme); 'ke' ('böyle' / iyelik eki) — çakışma değil (benzetme edatı ve 2MS zamiri); 'lemmâ' ('-dıklarında' / '-tuklarında') — çakışma değil (ünsüz uyumu); 'li' ('niçin' / yönelme eki) — çakışma değil (soru ve fiil yönetimi); 'mâ' ('-anı' / '-dıkları' / '-maları') — çakışma değil (ilgi zamiri ve masdar); 'zâ' ('bundan' / 'böyle') — çakışma değil (benzetme ve ayrılma); 've' ('de' / 'ise' / 've' / karşılıksız) — çakışma değil (atıf, karşıtlık ve cümle başı)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 166 168 44'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 7:168 tarayıcı adayı (kök أرض; işaret C_recâ) — çıpa değil (anlatı, doğa iddiası yok); 7:166 ve 7:167 tarayıcı vermedi (cipa_tarama7_adaylari.json); L3 / L4 adayı yok",
 "aday 1039: 7:168 ('l-hasenâti' / 's-seyyiâti'); ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1041: kök سوأ 7:167 ('sû'e') ve 7:168 ('s-seyyiâti') ile blok içi; "
 "bölümün önceki bloklarıyla ortak kökler: أمم (7:164 / 7:168), بلو (7:163 / 7:168), ربب (7:164 / 7:167), سوأ (7:165 / 7:167, 7:168), عذب (7:164, 7:165 / 7:167), قول (7:164 / 7:166), قوم (7:164 / 7:167), كون (7:163, 7:165 / 7:166), نهي (7:165 / 7:166), يوم (7:163 / 7:167); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 16-2 (bölüm 7 kuralı 9 — blok_plani_7.txt'ten) — bölüm blokları 43, 44 ve 45; bölüm açılışı blok 43; "
 "mercek_kayit['7']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b44/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 166 168 44'; lem_bozuk.py 44 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 166 168 → AYN_SONUC; sunum/bolum4_kurallar.py 166 168 44 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 166 168 44 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 52)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 44 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('qâle', 'kâne', 'qirade', 'xâsi'', 'yesûmu' (morph LEM ham biçim), 'sû'', ''azâb', 'inne', 'rabb', 'serî'', ''iqâb', 'ğafûr', 'rahîm'); joker '_' önek lemmalı ya da lemmasız öğede ('lehumu' 8. kelime — 'dizi 7 166 8 11'; dizi aracı önek lemmasını öğe saymıyor); "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]
