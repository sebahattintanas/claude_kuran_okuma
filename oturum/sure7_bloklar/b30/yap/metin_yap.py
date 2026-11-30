# sûre 7 blok 30 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b30/say2.txt'
os.environ['OLC'] = '/home/claude/b30/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b30')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Mûsâ Firavun'a; asa ve el; sihirbazlar' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0))
_AK5 = _esc(re.search(r'aktör: adlı .*?rol meful\)', _OL[4]).group(0))
_AK7 = _esc(re.search(r'aktör: adlı .*?rol fail\+muhatap\)', _OL[6]).group(0))
_ES1 = _esc(re.search(r'esmâ \S+ 9\. sırada, SON konum, MÜHÜRSÜZ', _OL[0]).group(0))
_ES4 = _esc(re.search(r'esmâ \S+ 4\. sırada, SON konum, MÜHÜRSÜZ', _OL[3]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

KP = "sayı uyumsuz, topluluk anlamı; "
EMS = "esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — "
T = {}
T[109] = ("'qâle' 3MS (fiil uyumu; 1. kelime — fail 2. kelime)")
T[110] = ("'yurîdu' 3MS (adsız; söz içi; gönderge 7:109 7. kelime, 1. kelime); 'yuxricekum' 3MS (adsız; söz içi; gönderge 7:109 7. kelime, 3. kelime); muhatap 2MP eki (adsız; söz içi; 'yuxricekum', 'ardikum' — 3. ve 5. kelime); muhatap 2MP (adsız; söz içi; 'te'murûn' — 7. kelime)")
T[111] = ("'qâlû' 3MP (adsız; " + KP + "gönderge 7:109 2. kelime, 1. kelime); muhatap 2MS (adsız; söz içi; 'ercih', 've ersil' — 2. ve 4. kelime); 'ercih', 've exâhu' 3MS eki (adsız; söz içi; gönderge 7:109 7. kelime — 2. ve 3. kelime)")
T[112] = ("'ye'tûke' 3MP (adsız; söz içi; gönderge 7:111 7. kelime, 1. kelime); muhatap 2MS eki (adsız; söz içi; 'ye'tûke' — 1. kelime)")
T[113] = ("'ve câ'e' 3MS (fiil uyumu; kırık çoğul; 1. kelime — fail 2. kelime); 'qâlû' 3MP (adsız; gönderge 's-saharatu' 2. kelime, 4. kelime); konuşan 1P eki (adsız; söz içi; 'lenâ' — 6. kelime); konuşan 1P (adsız; söz içi; 'kunnâ' — 9. kelime); konuşan 1P zamiri (adsız; söz içi; 'nahnu' — 10. kelime)")
T[114] = ("'qâle' 3MS (adsız; gönderge 7:113 3. kelime, 1. kelime); muhatap 2MP eki (adsız; söz içi; 've innekum' — 3. kelime)")
T[115] = ("'qâlû' 3MP (adsız; gönderge 7:113 2. kelime, 1. kelime); muhatap 2MS (adsız; söz içi; 'tulqiye' — 5. kelime); konuşan 1P (adsız; söz içi; 'nekûne' — 8. kelime); konuşan 1P zamiri (adsız; söz içi; 'nahnu' — 9. kelime)")
T[116] = ("'qâle' 3MS (adsız; gönderge 7:115 2. kelime, 1. kelime); muhatap 2MP (adsız; söz içi; 'elqû' — 2. kelime); 'elqav', 'seharû', 've'sterhebûhum', 've câ'û' 3MP (adsız; gönderge 7:113 2. kelime — 4., 5., 8. ve 9. kelime); 've'sterhebûhum' 3MP eki (adsız; gönderge 'n-nâsi' 7. kelime, 8. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 108
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[109] = blok(109, "qâle'l-mele'u min qavmi fir'avne inne hâzâ le-sâhirun 'alîm",
 "PERF 3MS I. bab + belirli 'mele'' + 'min' + 'qavm' + özel ad 'fir'avn' + 'inne' + 'hâ' + 'zâ' + 'le' + nekre etken ortaç 'sâhir' + nekre ''alîm'",
 "ölçüm edim haber, kip EMPH 1; 3MS 1; bab I. bab ×1",
 "Ölçüm EMPH 1: 'le-sâhirun' (8. kelime; 'le'); ölçüm biçim DIKKAT; 'inne' (6.) ACC; 'hâzâ' (7.) ATT ve DEM (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{" + _ES1 + "}}' — satır aynen; " + EMS + "'le-sâhirun 'alîm', kural 'esmâ adı esmâ dışı göndergeyle → degil' (büyücünün sıfatı) (okuma); ölçüm '{{" + _AK1 + "}}' — satır aynen. Ölçüm '{{yıldız yok}}' — satır aynen; n=9 (n z=-0,36); ölçüm '{{fâsıla " + _F[0] + " → م, N sınıfı}}' — satır aynen (7:108 ن → 7:109 م); ölçüm '{{harf 32 → harf3 31, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{İÇ düğüm 2}}' — satır aynen.",
 "", cumle(say('say 7:109 1-5 --on', "qâle'l-mele'u min qavmi fir'avne", True), say('dizi 7 109 1 5', "qâle mele' min qavm fir'avn"), say('say 7:109 1-4 --on', "qâle'l-mele'u min qavmi", True), say('dizi 7 109 1 4', "qâle mele' min qavm"), say('say 7:109 1-3', "qâle'l-mele'u min", True))
 + ' ' + cumle(say('say 7:109 6-9', "inne hâzâ le-sâhirun 'alîm", True), say('dizi 7 109 6 9', "inne zâ sâhir 'alîm")),
 "Ölçüm xref 7:60 (basılmış), 23:33 (basılmış), okunmamış 1 ayet (sûre içi 1).", "Ölçüm nakarat3 kalıbı: 'qâle mele' min qavm fir'avn' süzgeç GEÇER; 'qâle mele' min qavm' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "PERF + belirli + 'min' + izafet + özel ad + 'inne' + 'hâ' + 'zâ' + 'le' + nekre + nekre", "haber; EMPH ('le-sâhirun' 8. kelime)", "—", "3MS 1, sahset ['3'], iltifât 0",
 "aktör adlı 'fir'avne' (5. kelime; ölçüm rol mecrur)", "Firavun kavminin ileri gelenlerinin Mûsâ'yı bilgili bir büyücü sayması", "'inne hâzâ le-sâhirun 'alîm' (söz içi, 6-9. kelime; ayet sonunda kapanmıyor)",
 "söz açılır (6. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[110] = blok(110, "yurîdu en yuxricekum min ardikum fe-mâzâ te'murûn",
 "IMPF 3MS IV. bab + 'en' + IMPF 3MS IV. bab + 2MP + 'min' + 'ard' + 2MP + 'fe' + 'mâzâ' + IMPF 2MP I. bab",
 "ölçüm edim soru, kip INTG 1; 2MP 4 · 3MS 2; bab I. bab ×1 · IV. bab ×2",
 "Ölçüm INTG 1: 'fe-mâzâ' (6. kelime; 'mâzâ'); 'en' (2.) SUB; 'fe-mâzâ' (6.) kelimesindeki 'fe' REM (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=7 (n z=-0,58); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:109 م → 7:110 ن); ölçüm '{{harf 31 → harf3 30, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm esit2 26:35 (oran 0,9231, kademe BENZER).",
 "", cumle(say('say 7:110 1-5', "yurîdu en yuxricekum min ardikum", True), say('dizi 7 110 1 5', "erâde en exrece min ard"), say('say 7:110 4-5', "min ardikum", True), say('say 7:110 6-7', "fe-mâzâ te'murûn", True)),
 "Ölçüm xref 20:63 (emsal olarak basıldı), 26:35 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "IMPF + 'en' + IMPF + 'min' + izafet + 'fe' + 'mâzâ' + IMPF", "soru; INTG ('fe-mâzâ' 6. kelime)", "26:35 eşi, 20:63 eşi", "2MP 4 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Mûsâ'nın onları yurtlarından çıkarmak istediği iddiası; ne emredildiği sorusu", "söz sürüyor (7:109 6. kelimeden; 1-7. kelime)",
 "söz kapanır (7. kelime); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → soru (ayetler arası)", k="K1 'ardikum' (5. kelime).")
D[111] = blok(111, "qâlû ercih ve exâhu ve ersil fi'l-medâ'ini hâşirîn",
 "PERF 3MP I. bab + IMPV 2MS IV. bab + 3MS + 've' + 'ax' + 3MS + 've' + IMPV 2MS IV. bab + 'fî' + belirli çoğul 'medâ'in' + çoğul etken ortaç 'hâşir'",
 "ölçüm edim emir, kip IMPV 2; 2MS 2 · 3MP 2 · 3MS 2; bab I. bab ×1 · IV. bab ×2",
 "Ölçüm IMPV 2: 'ercih' (2. kelime), 've ersil' (4. kelime); 've exâhu' (3.) ve 've ersil' (4.) kelimelerindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=7 (n z=-0,58); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:110 ن → 7:111 ن); ölçüm '{{harf 34 → harf3 33, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm esit2 26:36 (oran 0,9032, kademe BENZER).",
 "", cumle(say('say 7:111 2-3', "ercih ve exâhu", True), say('dizi 7 111 1 3', "qâle turcî ax"), say('say 7:111 4-7', "ve ersil fi'l-medâ'ini hâşirîn", True), say('say 7:111 5-7', "fi'l-medâ'ini hâşirîn", True), say('dizi 7 111 5 7', "fî medâ'in hâşir")),
 "Ölçüm xref 26:36 (emsal olarak basıldı), 26:53 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "PERF + IMPV + 've' + izafet + 've' + IMPV + 'fî' + belirli + çoğul", "emir; IMPV ('ercih' 2. kelime, 've ersil' 4. kelime)", "26:36 eşi, 26:53 eşi", "2MS 2 · 3MP 2 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "ileri gelenlerin Mûsâ ile kardeşini bekletme ve şehirlere toplayıcı gönderme önerisi", "'ercih ve exâhu ve ersil fi'l-medâ'ini hâşirîn' (söz içi, 2-7. kelime; ayet sonunda kapanmıyor)",
 "söz açılır (2. kelime); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi soru → emir (ayetler arası)")
D[112] = blok(112, "ye'tûke bi-kulli sâhirin 'alîm",
 "IMPF 3MP I. bab + 2MS + 'bi' + 'kull' + nekre etken ortaç 'sâhir' + nekre ''alîm'",
 "ölçüm edim haber, kip yok; 2MS 1 · 3MP 2; bab I. bab ×1",
 "'bi-kulli' (2.) kelimesindeki 'bi' P (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{" + _ES4 + "}}' — satır aynen; " + EMS + "'bi-kulli sâhirin 'alîm', kural 'esmâ adı esmâ dışı göndergeyle → degil' (büyücünün sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=4 (n z=-0,89); ölçüm '{{fâsıla " + _F[3] + " → م, N sınıfı}}' — satır aynen (7:111 ن → 7:112 م); ölçüm '{{harf 16 → harf3 15, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "", cumle(say('say 7:112 1-4', "ye'tûke bi-kulli sâhirin 'alîm", True), say('dizi 7 112 1 4', "etâ kull sâhir 'alîm"), say('say 7:112 2-4', "bi-kulli sâhirin 'alîm", True)),
 "Ölçüm xref 10:79 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "IMPF + 'bi' + izafet + nekre + nekre", "haber; kip yok", "10:79 eşi", "2MS 1 · 3MP 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "her bilgili büyücünün Firavun'a getirilmesi", "söz sürüyor (7:111 2. kelimeden; 1-4. kelime)",
 "söz kapanır (4. kelime); şahıs sayısında toplam farkı (2MS 1 · 3. şahıs 2 — kelime başına 1 / 1; ölçüm baskın 3); şahıs geçişi yok (ayetler arası); edim geçişi emir → haber (ayetler arası)")
D[113] = blok(113, "ve câ'e's-saharatu fir'avne qâlû inne lenâ le-ecran in kunnâ nahnu'l-ğâlibîn",
 "'ve' + PERF 3MS I. bab + belirli çoğul etken ortaç 'sâhir' + özel ad 'fir'avn' + PERF 3MP I. bab + 'inne' + 'li' + 1P + 'le' + nekre 'ecr' + 'in' + PERF 1P I. bab + 1P + 1P + belirli çoğul etken ortaç 'ğâlib'",
 "ölçüm edim şart, kip COND 1 · EMPH 1; 1P 4 · 3MP 2 · 3MS 1; bab I. bab ×3",
 "Ölçüm COND 1: 'in' (8. kelime); EMPH 1: 'le-ecran' (7. kelime; 'le'); 've câ'e's-saharatu' (1.) kelimesindeki 've' REM; 'inne' (5.) ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK5 + "}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[4] + " → ن, N sınıfı}}' — satır aynen (7:112 م → 7:113 ن); ölçüm '{{simetri \\[3, 3, 6, 1\\]}}' — satır aynen; ölçüm '{{harf 46 → harf3 45, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "", cumle(say('say 7:113 1-3', "ve câ'e's-saharatu fir'avne", True))
 + ' ' + cumle(say('say 7:113 5-7', "inne lenâ le-ecran", True), say('say 7:113 6-7', "lenâ le-ecran", True), say('say 7:113 6-11', "lenâ le-ecran in kunnâ nahnu'l-ğâlibîn", True), say('dizi 7 113 5 11', "inne _ ecr in kâne _ ğâlib"), say('say 7:113 8-11', "in kunnâ nahnu'l-ğâlibîn", True), say('dizi 7 113 8 10', "in kâne _")),
 "Ölçüm xref 26:41 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı: 'in kâne _' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + belirli + özel ad + PERF + 'inne' + 'li' + 'le' + nekre + 'in' + PERF + zamir + belirli", "şart; COND ('in' 8. kelime), EMPH ('le-ecran' 7. kelime)", "26:41 eşi", "1P 4 · 3MP 2 · 3MS 1, sahset ['1', '3'], iltifât 0",
 "aktör adlı 'fir'avne' (3. kelime; ölçüm rol meful)", "büyücülerin Firavun'a gelişi; galip gelirlerse ücret beklentisi", "'inne lenâ le-ecran in kunnâ nahnu'l-ğâlibîn' (söz içi, 5-11. kelime)",
 "söz açılır (5. kelime); söz kapanır (11. kelime, ayet içi); şart → cevap (ayet içi; COND 'in' 8. kelime: 'in kunnâ nahnu'l-ğâlibîn' / 'inne lenâ le-ecran' (5. kelime) — cevap önde); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi haber → şart (ayetler arası)")
D[114] = blok(114, "qâle na'am ve innekum le-mine'l-muqarrabîn",
 "PERF 3MS I. bab + 'na'am' + 've' + 'inne' + 2MP + 'le' + 'min' + belirli çoğul edilgen ortaç 'muqarrab'",
 "ölçüm edim haber, kip EMPH 1; 2MP 1 · 3MS 1; bab I. bab ×1",
 "Ölçüm EMPH 1: 'le-mine' (4. kelime; 'le'); 'na'am' (2.) ANS; 've innekum' (3.) kelimesindeki 've' CONJ; 've innekum' (3.) kelimesindeki 'inne' ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=5 (n z=-0,79); ölçüm '{{fâsıla " + _F[5] + " → ن, N sınıfı}}' — satır aynen (7:113 ن → 7:114 ن); ölçüm '{{harf 22 → harf3 22, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen; ölçüm esit2 26:42 (oran 0,9333, kademe BENZER).",
 "", cumle(say('say 7:114 1-3', "qâle na'am ve innekum", True), say('say 7:114 3-5', "ve innekum le-mine'l-muqarrabîn", True), say('say 7:114 4-5', "le-mine'l-muqarrabîn", True), say('dizi 7 114 4 5', "min muqarrab"), say('dizi 7 114 1 3', "qâle na'am inne")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "PERF + 'na'am' + 've' + 'inne' + 'le' + 'min' + belirli", "haber; EMPH ('le-mine' 4. kelime)", "26:42 eşi", "2MP 1 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Firavun'un ücreti onaylaması; büyücülere yakınlık vaadi", "'na'am ve innekum le-mine'l-muqarrabîn' (söz içi, 2-5. kelime)",
 "söz açılır (2. kelime); söz kapanır (5. kelime, ayet içi); cevap edatı kapsam dışı (morph ANS 'na'am' 2. kelime — soruya cevap); şahıs sayısında beraberlik (2MP 1 · 3. şahıs 1 — ölçüm baskın 3); şahıs geçişi 1 → 3 (ayetler arası); edim geçişi şart → haber (ayetler arası)")
D[115] = blok(115, "qâlû yâ mûsâ immâ en tulqiye ve immâ en nekûne nahnu'l-mulqîn",
 "PERF 3MP I. bab + 'yâ' + özel ad 'mûsâ' + 'immâ' + 'en' + IMPF 2MS IV. bab + 've' + 'immâ' + 'en' + IMPF 1P I. bab + 1P + belirli çoğul etken ortaç 'mulqî'",
 "ölçüm edim nida, kip VOC 1; 1P 2 · 2MS 1 · 3MP 2; bab I. bab ×2 · IV. bab ×1",
 "Ölçüm VOC 1: 'yâ mûsâ' (2. kelime; 'yâ'); 'immâ' (3.) EXL; 've immâ' (6.) kelimesindeki 've' CONJ, 'immâ' EXL; 'en' (4. ve 7.) SUB (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK7 + "}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[6] + " → ن, N sınıfı}}' — satır aynen (7:114 ن → 7:115 ن); ölçüm '{{simetri \\[3, 2, 6, 1\\]}}' — satır aynen; ölçüm '{{harf 40 → harf3 39, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm esit2 20:65 (oran 0,8533, kademe BENZER).",
 "Kök ikilemesi (ölçüm) لقي ×2 ('tulqiye' 5. / 'l-mulqîn' 10. kelime) (okuma). ",
 cumle(say('dizi 7 115 1 8', "qâle mûsâ immâ en elqâ immâ en kâne"), say('say 7:115 3-5', "immâ en tulqiye", True), say('say 7:115 6-10', "ve immâ en nekûne nahnu'l-mulqîn", True), say('say 7:115 7-9', "en nekûne nahnu", True), say('dizi 7 115 7 9', "en kâne _")),
 "Ölçüm xref 20:65 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'en kâne _' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "PERF + 'yâ' + özel ad + 'immâ' + 'en' + IMPF + 've' + 'immâ' + 'en' + IMPF + zamir + belirli", "nida; VOC ('yâ mûsâ' 2. kelime)", "20:65 eşi, لقي ×2", "1P 2 · 2MS 1 · 3MP 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (2. kelime; ölçüm rol fail+muhatap)", "büyücülerin Mûsâ'ya atma sırasını seçtirmesi", "'yâ mûsâ immâ en tulqiye ve immâ en nekûne nahnu'l-mulqîn' (söz içi, 2-10. kelime)",
 "söz açılır (2. kelime); söz kapanır (10. kelime, ayet içi); şahıs sayısında beraberlik (1P 2 · 3. şahıs 2 — ölçüm baskın 3); şahıs geçişi yok (ayetler arası); edim geçişi haber → nida (ayetler arası)")
D[116] = blok(116, "qâle elqû fe-lemmâ elqav seharû a'yune'n-nâsi ve'sterhebûhum ve câ'û bi-sihrin 'azîm",
 "PERF 3MS I. bab + IMPV 2MP IV. bab + 'fe' + 'lemmâ' + PERF 3MP IV. bab + PERF 3MP I. bab + çoğul ''ayn' + belirli çoğul 'nâs' + 've' + PERF 3MP X. bab + 3MP + 've' + PERF 3MP I. bab + 'bi' + nekre 'sihr' + nekre ''azîm'",
 "ölçüm edim emir, kip IMPV 1; 2MP 2 · 3MP 9 · 3MS 1; bab I. bab ×3 · IV. bab ×2 · X. bab ×1",
 "Ölçüm IMPV 1: 'elqû' (2. kelime); 'fe-lemmâ' (3.) kelimesindeki 'fe' REM, 'lemmâ' T; 've'sterhebûhum' (8.) ve 've câ'û' (9.) kelimelerindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[7] + " → م, N sınıfı}}' — satır aynen (7:115 ن → 7:116 م); ölçüm '{{harf 59 → harf3 54, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) سحر ×2 ('seharû' 5. / 'bi-sihrin' 10. kelime); لقي ×2 ('elqû' 2. / 'elqav' 4. kelime) (okuma). ",
 cumle(say('say 7:116 3-7', "fe-lemmâ elqav seharû a'yune'n-nâsi", True), say('say 7:116 9-11', "ve câ'û bi-sihrin 'azîm", True), say('dizi 7 116 1 2', "qâle elqâ")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "PERF + IMPV + 'fe' + 'lemmâ' + PERF + PERF + izafet + belirli + 've' + PERF + 've' + PERF + 'bi' + nekre + nekre", "emir; IMPV ('elqû' 2. kelime)", "سحر ×2, لقي ×2", "2MP 2 · 3MP 9 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Mûsâ'nın büyücülere atın demesi; insanların gözlerinin büyülenmesi ve korkutulması; büyük bir büyü", "'elqû' (söz içi, 2-2. kelime)",
 "söz açılır (2. kelime); söz kapanır (2. kelime, ayet içi); şahıs geçişi yok (ayetler arası); edim geçişi nida → emir (ayetler arası)", b="B1 'n-nâsi' (7. kelime); B3 'a'yune' (6. kelime).")
out = ['# ── blok 7:109-116 (2026-11-30) ──', 'MEAL30 = {']
for n in range(109, 117):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M30 = {']
for n in range(109, 117):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL30); M.update(M30)']
open('/home/claude/yamalar/metin_7_109_116.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
