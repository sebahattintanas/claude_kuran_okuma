_OL = [l.replace('**', '') for l in open('/home/claude/b02/olcum.txt', encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
_MB = open('/home/claude/b02/yap/metin_body.py', encoding='utf-8').read().replace('\\\\', '\\')
_MB = re.sub(r'" \+ _F\[(\d)\] \+ "', lambda m_: _F[int(m_.group(1))], _MB)
def _esc2(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_MB = _MB.replace('" + _AK5 + "', _esc2(re.search(r'aktör: adsız `ferîk` 8\. sırada', _OL[0]).group(0)))
_MB = _MB.replace('" + _AK7 + "', _esc2(re.search(r'aktör: adsız `tâife` 5\. sırada', _OL[2]).group(0)))
_MB = _MB.replace('" + _HP + "', _esc2(re.search(r'HAPAKS: .*? — hapaks z=3,28', _OL[2]).group(0)))
_PAT = {}
for _m in re.finditer(r'D\[(\d+)\] = blok\(.*?(?=\nD\[|\nout = )', _MB, re.S):
    _PAT[int(_m.group(1))] = list(dict.fromkeys(re.findall(r"\{\{([^}]*)\}\}", _m.group(0))))
def _pat(n):
    p = ["'{{%d|%s}}'" % (n - 4, x) for x in _PAT.get(n, [])]
    return '8:%d ' % n + (', '.join(p[:-1]) + ' ve ' + p[-1] if len(p) > 1 else p[0])
I = list(BEK) + [
 "araç değişikliği (bölüm 5 kuralı 11, bölüm 7 kuralı 10 — komut 'python3 sunum/arac_degisim.py'): " + ARAC + "; gerekçe: sûre 8 bölüm 1 kapanışı araçları (sunum/bolum57_kurallar.py, geriye_donuk.py bolum57 satırı, mutasyon_sina.py var8 ortamı ve b57 sınamaları); mutasyon_sina — mutasyon sınaması 597 / 597; "
 "basilan satır sayısı (blok anı): 738",
 "geriye dönük koşu (sûre 8 bölüm 1 kapanışı, komut 'python3 sunum/geriye_donuk.py b01k'): GERI_P",
 "gloss kapsam taraması (komut 'python3 sunum/gloss_tara.py 5 8 02'; bölüm 7 kuralı 5: TARANMAYAN 0 olmadan teslim yok): " + ' · '.join(GLS) + "; tam okuma sonu",
 "esmâ: 8:5 'mine'l-mu'minîne' (10. kelime) — esma_el 'degil', kural 'esmâ adı esmâ dışı göndergeyle' (iman edenler) (yamalar/esma_el_8_5_8.txt); 8:6, 8:7 ve 8:8 esmâ yok; 8:7 lafız (3. ve 16. kelime); 8:5 Rab (3. kelime); 8:6 ve 8:8 lafız ve Rab yok (bölüm 6 kuralı 14 — betikle: B6_ESMA); A1'de esmâ anılmadı (bölüm 11 denetimi kuralı 7)",
 "esma_kayit (bölüm 8 kuralı 3 — komut 'python3 sunum/esma_muhur.py 5 8 02'; bölüm 13 denetimi kuralı 2; bölüm 15 denetimi kuralı 5; 8:5 muhur EVET / ölçüm MÜHÜRSÜZ — uyuşmuyor, araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor): " + EMH,
 "ölçüm: " + '; '.join(_pat(n) for n in range(5, 9)) + " — satır aynen (◇'de de; bayt eşitliği satir_aynen araçlarıyla denetlendi, iki araç 0); "
 "simetri / İÇ düğüm alanı olmayan ayetler (komut 'python3 sunum/bolum4_kurallar.py 5 8 02'): KALAN_P",
 "ölçüm aktör: 8:5 adsız ferîk (8. kelime); 8:7 adsız tâife (5. kelime); 8:6 ve 8:8 aktör yok",
 "ölçüm edim / kip (ayet ayet; D2 ölçüm etiketiyle; biçim etiketi D2'de yazılmaz — bölüm 10 denetimi kuralı 7): 8:5 haber — EMPH 1 'le-kârihûn' (11.); 8:6 haber — kip yok; 8:7 haber — kip yok; 8:8 şart — COND 1 'lev' (5.)",
 "morph P ('ke' 8:5 1.), SUB ('mâ' 8:5 1., 'en' 8:7 17.), CIRC ('ve' 8:5 7., 've' 8:6 10., 've' 8:7 8., 've' 8:8 5.), ACC ('inne' 8:5 7., 'ke-enne' 8:6 6., 'enne' 8:7 6. ve 9.), T ('ba'd' 8:6 4., 'iz' 8:7 1.), REL ('mâ' 8:6 4.), PREV ('mâ' 8:6 6.), REM ('ve' 8:7 1.), CONJ ('ve' 8:7 15. ve 21., 've' 8:8 3.), PRP ('li' 8:8 1.) ölçüm kipinde yok",
 "yıldız (bölüm 6 kuralı 13 — blok_bilanco yıldız kaynağı biçimiyle): 8:5 ★ (kaynak rab, z=1,62); 8:7 ★★★ (kaynak hapaks, z=3,28); 8:6 ve 8:8 yıldız yok",
 "fâsıla: 8:4 م → 8:5 ن (" + _F[0] + ") → 8:6 ن (" + _F[1] + ") → 8:7 ن (" + _F[2] + ") → 8:8 ن (" + _F[3] + ") — N sınıfı (ölçüm); aday 1042 için kayıt (test edilmedi)",
 "ölçüm xref (bölüm 10 denetimi kuralı 6, bölüm 13 denetimi kuralı 1, bölüm 15 denetimi kuralı 14): 8:5 xref yok; 8:6 xref yok; 8:7 42:24 (emsal olarak basıldı), okunmuş 1 ayet; 8:8 xref yok",
 "araç tanımı farkları (R5 — nakarat3 'tür' alanı 'ic' sûre içi; sûre içi toplam = bu + basılmış sûre içi + okunmus_si + henuz_si; kalıp adı morph LEM ham adıyla, ◇ lemma dizisi adıyla eş, önceki bloklardaki adla öğe bazında eş (bölüm 12 denetimi kuralı 4), joker '_' yalnız lemmasız öğede; bölüm 6 kuralı 8: gerekçede terimler say2 anahtarıyla, bir ölçüden; bölüm 8 kuralı 1: kapanmayan satırda öneksiz eş koşusu; bölüm 13 denetimi kuralı 6: 'tutmuyor' satırı r5_gerekce çıktısını aynen taşır): " + ('; '.join(r5) or 'bu blokta nakarat3 kalıbı yok (8:5, 8:6, 8:7 ve 8:8 ölçümünde nakarat3 alanı boş)'),
 "nakarat3 (R3: kalıp adıyla özetlendi): 8:5, 8:6, 8:7 ve 8:8 nakarat3 kalıbı yok",
 "aktör / ad (1017, R1; bölüm 3 kuralı 5, bölüm 4 kuralı 9, bölüm 5 kuralları 1 ve 14, bölüm 6 kuralı 15, bölüm 7 kuralı 3, bölüm 8 kuralları 7 ve 14 — ölçüt: zamirlerin hepsi 'adsız', etiketin kendi parantezinde; 2. şahıs 'muhatap', 1. şahıs 'konuşan' ile; alıntı ve kelime numarası ◇ konumuyla; "
 "A3 içi 1. / 2. şahıs 'söz içi' — bölüm 13 denetimi kuralı 5; fiilin ardındaki zamirsiz NOM ad 'fiil uyumu; fail' — bölüm 16 denetimi kuralı 1; başka ayete giden gönderge 'S:a N. kelime' — sûre 6 bölüm 2 denetimi kuralı 8; ekler fiillerden ayrı grupta — bölüm 16 ve 17 denetimi A1_EK_AYRIMI): "
 "8:5 3MS ('axraceke' — fiil uyumu, fail 'rabbuke' 3. kelime), muhatap 2MS eki ('axraceke', 'rabbuke', 'beytike'); 8:6 3MP ('yucâdilûneke', 'yenzurûn' — gönderge 8:5 8. kelime; 'yusâqûne' — edilgen, naib-i faili, gönderge 8:5 8. kelime; zamir 've hum'), muhatap 2MS eki ('yucâdilûneke'), 3MS ('tebeyyene' — gönderge 'l-haqqi' 3. kelime); "
 "8:7 3MS ('ye'idukumu'llâhu', 've yurîdu'llâhu' — fiil uyumu; 'yuhiqqa', 've yaqta'a' — gönderge 'llâhu' 16. kelime; ek 'bi-kelimâtihî'), muhatap 2MP ('ve teveddûne'; ekler 'ye'idukumu', 'lekum'), 3FS ('tekûnu' — tartışmalı; cins uyumsuz; gönderge 'ğayra' 10. kelime; ek 'ennehâ' — gönderge 'ihde' 4. kelime); "
 "8:8 3MS ('li-yuhiqqa', 've yubtile' — gönderge 8:7 16. kelime; 'kerihe' — fiil uyumu, fail 'l-mucrimûn' 7. kelime)",
 "8:5-8 gönderge zinciri: 8:5 3MS göndergesi 'rabbuke'; 8:6 3MP göndergesi 8:5 8. kelime, 3MS göndergesi 'l-haqqi'; 8:7 3MS göndergesi 'llâhu', 3FS göndergesi 'ihde' ve 'ğayra' (tartışmalı; cins uyumsuz); 8:8 3MS göndergesi 8:7 16. kelime (okuma)",
 "edilgen: 8:6 'yusâqûne' (7. kelime; ölçüm EDİLGEN 1/4 fiil); 8:5, 8:7 ve 8:8 edilgen fiil yok",
 "söz / tırnak (bölüm 3 kuralı 7, bölüm 4 kuralı 1, bölüm 14 denetimi kuralı 4, bölüm 15 denetimi kuralları 2-4, bölüm 16 denetimi kuralı 2): 8:5, 8:6, 8:7 ve 8:8 söz yok; "
 "REM sapması (komut 'python3 sunum/bolum4_kurallar.py 5 8 02' — A3 aralığında morph REM; bölüm 13 denetimi kuralı 3): KREM_P; "
 "morph 've' / 'fe' konumlarıyla kontrol edildi: 8:5 've inne' (7.) CIRC; 8:6 've hum' (10.) CIRC; 8:7 've iz' (1.) REM, 've teveddûne' (8.) CIRC, 've yurîdu'llâhu' (15.) ve 've yaqta'a' (21.) CONJ; 8:8 've yubtile' (3.) CONJ, 've lev' (5.) CIRC",
 "◈ tetik (alıntılar önek ve edatsız; alt sınıf kökten — betikle: KHATA_TETIK): 8:6 ◈B موت ('l-mevti' 9. kelime — B4)",
 "tetik dışı tarama (bölüm 5 kuralı 7, bölüm 6 kuralı 4 — komut 'python3 sunum/bolum5_kurallar.py 5 8 02'): TETIKDISI; anılış: ANILIS_P; oturum_tetik kuru koşu 0 ayet / 0 uyuşmaz, oturum_xy 0 uyuşmaz",
 "◈D D3 / bag (R8): D3 eşleri bag listesiyle birebir — 8:5 (yok), 8:6 (yok), 8:7 (10:82, 42:24), 8:8 (10:82, 42:24); D3'te ölçüm kök ikilemeleri (bölüm 17 denetimi D3_KOK_IKILEME): 8:7 أله ×2, حقق ×2; 8:8 حقق ×2, بطل ×2; ayetler arası kalıp 'yuhiqqa'l-haqqa' (8:7, 8:8) — lemma dizisi 'dizi 8 7 18 19' / 'dizi 8 8 1 2'; blok içi, bağ kurulmadı (kontrol.py ile; bag alıntıları ◇ alt dizesi — bölüm 7 kuralı 6; bağ kalıbı say2 listesinde emsali buluyor — bölüm 9 kuralı 3; en uzun ortak lemma dizisi bag kaydında — sûre 6 bölüm 15 denetimi kuralı 5); "
 "D3 dışı bırakılan basılmış sayım eşleri (bölüm 7 kuralı 7, bölüm 10 denetimi kuralı 11 — ayet başına, betikle): D3DISI_P — kalıp başına ölçüt: bloğun emsal dosyasında olmayan basılmış eş (önceki bloklarda basılmış ya da sûre içi), bağ kurulmadı (bölüm 3 kuralı 11)",
 "◈A A4 (R9 + kapsam; betikle: KHATA_A4): 8:5 muhatap 2MS, şahıs geçişi 3 → 2, edim geçişi haber → haber, bölüm açılışı; 8:6 edilgen, T 'ba'd' kapsam dışı, şahıs geçişi 2 → 3, edim geçişi haber → haber; 8:7 T 'iz' kapsam dışı, muhatap geçişi 2MS → 2MP, şahıs geçişi yok, edim geçişi haber → haber; 8:8 şart → cevap (ayet içi; 'lev' 5. kelime), şahıs geçişi yok, edim geçişi haber → şart; ölçüm iltifât 8:5-8 0",
 "sözdizimi (okuma; morph etiketiyle): 8:5 'kemâ axraceke' — teşbih ve masdar cümlesi (morph P + SUB + V); 8:7 've iz ye'idukumu'llâhu' — zaman zarfı ve fiil cümlesi (morph REM + T + V)",
 "okuma (gözlem) (iddialar ölçüm ve morph ile; 'ile açılıyor' yalnız 1. kelimeden başlayan aralık için; ikileme iddiaları ölçüm kök ikilemesi alanından): 8:7 19-20. kelime — 10:82 ve 42:24 ile harekesiz eş (sayım: 'say 8:7 19-20'); 8:7 18-20. kelime — 42:24 ile lemma dizisi eşi (sayım: 'dizi 8 7 18 20'); 8:8 5-7. kelime — 10:82 ile harekesiz eş (sayım: 'say 8:8 5-7'); 8:8 5-7. kelime — 10:82 ile lemma dizisi eşi (sayım: 'dizi 8 8 5 7'); 8:8 1-2. kelime — 8:7 ve 42:24 ile lemma dizisi eşi (sayım: 'dizi 8 8 1 2'); 8:5 8-10. kelime — 34:20 ile harekesiz eş (sayım: 'say 8:5 8-10'); "
 "8:7 kök أله ve حقق, 8:8 kök حقق ve بطل ikilemesi; geniş eşli sayımlar: 'say 8:5 3-4' (7 ayet), 'say 8:5 9-10' (19 ayet), 'say 8:7 16-17' (19 ayet), 'say 8:8 5-6' (7 ayet)",
 "meal (okuma, tam okuma sonu): " + '; '.join(MEALS) + "; blok içi eş edat / zamir karşılıkları (komut 'python3 sunum/es_edat.py 02'): " + ES
 + "; eş lemmaya farklı karşılık (komut 'python3 sunum/es_lemma.py " + ' '.join(BLOKLAR) + " --numarasiz'; çıktı aynen — bölüm 10 denetimi kuralı 9): " + (ESL or 'yok')
 + "; emsal meal karşılık farkları (elle; bölüm 9 kuralı 3: yalnız emsalde geçen kalıp; bölüm 12 denetimi kuralı 2: kapalı sözlük; bölüm 13 denetimi kuralı 10: emsal alıntısı bayt eşit; sûre 6 bölüm 15 denetimi kuralı 3): "
 "'l-haqqa bi-kelimâtihî' 8:7 'sözleriyle hakkı' / 42:24 'hakkı sözleriyle' (emsal metninde) — çakışma — tam okuma sonu (tümleç sırası); "
 "'l-haqqa bi-kelimâtihî' 8:7 'sözleriyle hakkı' / 10:82 'kelimeleriyle hakkı' (emsal metninde) — çakışma — tam okuma sonu ('kelime' karşılığı 'söz' / 'kelime' — emsaller arası: 42:24 'hakkı sözleriyle' / 10:82 'kelimeleriyle hakkı'); "
 "'ve lev kerihe'l-mucrimûn' 8:8 'isterse suçlular hoşlanmasın' / 10:82 'Suçlular hoşlanmasa da' (emsal metninde) — çakışma — tam okuma sonu (şart karşılığı: istek kipi / '-sa da'); "
 "'yuhiqqa'l-haqqa' 8:8 'hakkı gerçekleştirmesi' / 42:24 'hakkı sözleriyle gerçekleştirir' (emsal metninde) — çakışma — tam okuma sonu (daraltılmış kalıp — 1-2. kelime bitişik yazımda; isim-fiil / geniş zaman; 'bi-kelimâtihî' 8:8'de yok); "
 "kip notu (bölüm 15 denetimi kuralı 18, bölüm 16 denetimi kuralı 9; sûre 6 bölüm 2 denetiminden KIP_KAPSAM elle — her fiil; yinelenen fiil kelime numarasıyla — sûre 6 bölüm 18 denetimi kuralı 4): 8:5 'axraceke' PERF — meal 'çıkardığı'; 8:6 'yucâdilûneke' IMPF IND — meal 'tartışıyorlar'; 'tebeyyene' PERF — meal 'çıktıktan'; 'yusâqûne' IMPF IND — meal 'sürülüyorlar'; 'yenzurûn' IMPF IND — meal 'bakıp dururken'; "
 "8:7 'ye'idukumu' IMPF IND — meal 'vaat ediyordu'; 've teveddûne' IMPF IND — meal 'istiyordunuz'; 'tekûnu' IMPF IND — meal 'olmasını'; 've yurîdu' IMPF IND — meal 'istiyordu'; 'yuhiqqa' IMPF SUBJ — meal 'gerçekleştirmek'; 've yaqta'a' IMPF SUBJ — meal 'kesmek'; 8:8 'li-yuhiqqa' IMPF SUBJ — meal 'gerçekleştirmesi'; 've yubtile' IMPF SUBJ — meal 'boşa çıkarması'; 'kerihe' PERF — meal 'hoşlanmasın'; "
 "kip sapma notu (sûre 6 bölüm 15 denetiminden KIP_SAPMA_NOTU elle; IMPF IND geniş zaman karşılığı her blokta sapma sayılır — sûre 7 bölüm 3 denetimi kuralı 3): 'axraceke' PERF 8:5'te sıfat-fiil ('-dığı') ile; 'yucâdilûneke' IMPF 8:6'da şimdiki zaman ('-ıyorlar') ile; 'tebeyyene' PERF 8:6'da zarf-fiil ('-tıktan') ile; 'yusâqûne' IMPF 8:6'da şimdiki zaman ('-üyorlar') ile; 'yenzurûn' IMPF 8:6'da zarf-fiil ('bakıp dururken') ile; 'ye'idukumu' IMPF 8:7'de geçmişte süreklilik ('-iyordu') ile; "
 "'ve teveddûne' IMPF 8:7'de geçmişte süreklilik ('-iyordunuz') ile; 'tekûnu' IMPF 8:7'de isim-fiil ('-masını') ile; 've yurîdu' IMPF 8:7'de geçmişte süreklilik ('-iyordu') ile; 'yuhiqqa' IMPF 8:7'de mastar ('-mek') ile; 've yaqta'a' IMPF 8:7'de mastar ('-mek') ile; 'li-yuhiqqa' IMPF 8:8'de isim-fiil ('-mesi') ile; 've yubtile' IMPF 8:8'de isim-fiil ('-ması') ile; 'kerihe' PERF 8:8'de istek kipi ('-sın') ile",
 "meal karşılık farkı kararları (bölüm 8 kuralı 6, bölüm 10 denetimi kuralı 3, bölüm 11 denetimi kuralı 8 — es_lemma satırları ve ◈D ayetler arası kalıpları, betikle; kapalı sözlük 'çakışma değil' / 'çakışma — tam okuma sonu'): " + (MKK or 'karar gerektiren satır yok') + "; bölüm içi eş edat (bölüm 12 denetimi kuralı 3): 'bi' ('-le' / 'ile') — çakışma değil (araç ve birliktelik); 'enne' ('-acağını' / '-masını') — çakışma değil (isim-fiil, zaman); 'ke' ('seni' / 'seninle' / iyelik eki) — çakışma değil (nesne, fiil yönetimi ve tamlama); 'kum' ('size' / 'sizin') — çakışma değil (yönelme ve aidiyet); 've' ('-ken' / 'ise' / 'oysa' / 've' / karşılıksız) — çakışma değil (hâl, karşıtlık, atıf ve cümle başı)",
 "meal takdirleri (bölüm 5 kuralı 9 — komut 'python3 sunum/bolum5_kurallar.py 5 8 02'): TAKDIR_P",
 "KARSILIK_CAKISMA",
 "çıpa: 8:5-8 tarayıcı vermedi (cipa_tarama8_adaylari.json) — evden çıkarılış, tartışma, vaat ve irade, doğa iddiası yok; L3 / L4 adayı yok",
 "aday 1039: 8:8 ayet içi karşıt çift 'li-yuhiqqa'l-haqqa' / 've yubtile'l-bâtile' (1. / 3. kelime; okuma); ◇ eşlemesi 8:8 ('li-yuhiqqa'l-haqqa' / 've yubtile'l-bâtile'); 8:5, 8:6 ve 8:7 ayet içi karşıt çift yok; ayetler arası karşıt çift yok; eşleme betikle: ADAY_P",
 "aday 1040: bölüm sınırı 8:4 → 8:5 (8:4 gerçek iman edenlere dereceler, 8:5 'kemâ' ile evden çıkış ve hoşnutsuzluk; bağ kurulmadı, kayıt)",
 "aday 1041: kök حقق 8:5 ('bi'l-haqqi'), 8:6 ('l-haqqi'), 8:7 ('yuhiqqa', 'l-haqqa') ve 8:8 ('li-yuhiqqa', 'l-haqqa') ile blok içi; kök كره 8:5 ('le-kârihûn') ve 8:8 ('kerihe') ile blok içi; bölümün önceki bloğu yok (bölüm açılışı); okuma",
 "bölüm: " + BOL + " bölümü, bölüm 2-1 (bölüm 7 kuralı 9 — blok_plani_8.txt'ten) — bölüm blokları 2, 3 ve 4; bölüm açılışı bu blokta; "
 "mercek_kayit['8']'deki eski ◇ notlarından bu bloğun ayetlerine düşenler blok yazılırken arşivlenir; medde taraması (sunum/medde.py b02/say2.txt): " + MED + "; " + MEDF,
 "ham LEM (bölüm 5 kuralı 5, bölüm 6 kuralı 3, bölüm 7 kuralı 11, bölüm 8 kuralı 9, bölüm 11 denetimi kuralı 5 — betikle: komut 'python3 sunum/bolum5_kurallar.py 5 8 02'; lem_bozuk.py 02 çıktısı): HAMLEM_P",
 "öz denetim (ayrı madde): sunum/ayn_kontrol.py 5 8 → AYN_SONUC; sunum/bolum4_kurallar.py 5 8 02 → KHATA_HEPSI; " + '; '.join('sunum/bolum%d_kurallar.py 5 8 02 → B%d_HEPSI' % (n_, n_) for n_ in range(5, 58)) + "; sunum/yasakli_sina.sh → yasakli sınama tamam",
 "sonradan basılan (komut 'python3 sunum/sonradan.py --plan 2 --numarasiz'; çıktı aynen): " + SON + " (geriye dönük düzeltme yok)",
 "korpusta 1 (kayıt; say2'deki tekil sayımlar betikle; öneksiz tekiller '--on' eşiyle — sûre 6 bölüm 1 denetimi kuralı 4): " + ', '.join(K1),
 "bağ: emsal " + ', '.join(EMS.split()) + " — emsal dosyası (AR + meal) teslim edildi; her emsal ayetinin bag'de gerekçesi var; önceki basım (sunum/onceki_basim.py): " + ONC + "; emsal işaretlemesi sayımdan önce yapıldı, say2.txt sayımı işaretlenmiş basılan listesiyle sınıflandı; "
 "lemma adları morph lemmasından ham transliterasyonla ('yuhiqqa' (morph LEM ham biçim), 'haqq', 'kelime', 'lev', 'kerihe', 'mucrim'); joker '_' yok; "
 "transliterasyon yalnız ة / tanvin / 'l' birleşme yapıntıları; wasl 'va'' taraması 0; A1 alıntıları ◇ alt dizesi",
]