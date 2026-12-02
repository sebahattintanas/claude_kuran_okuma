# sûre 7 blok 52 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b52/say2.txt'
os.environ['OLC'] = '/home/claude/b52/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b52')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Bir candan yaratma; ortak koşulanların güçsüzlüğü' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[194] = ("muhatap 2MP (adsız; 'ted'ûne', 'fe-d'ûhum', 'kuntum' — 3., 9. ve 13. kelime); muhatap 2MP eki (adsız; 'emsâlukum', 'lekum' — 8. ve 11. kelime); 'fe-d'ûhum' 3MP eki (adsız; gönderge 'llezîne' 2. kelime — 9. kelime); 'fe-l-yestecîbû' 3MP (adsız; gönderge 'llezîne' 2. kelime, 10. kelime)")
T[195] = ("'e-lehum', 'lehum', 'lehum', 'lehum' 3MP zamiri (adsız; gönderge 7:194 2. kelime — 1., 6., 11. ve 16. kelime); 'yemşûne', 'yabtişûne', 'yubsirûne', 'yesme'ûne' 3MP (adsız; gönderge 7:194 2. kelime — 3., 8., 13. ve 18. kelime); 'bihâ' 3FS zamiri (adsız; gönderge 'erculun' 2. kelime — 4. kelime); 'bihâ' 3FS zamiri (adsız; gönderge 'eydin' 7. kelime — 9. kelime); "
          "'bihâ' 3FS zamiri (adsız; gönderge 'a'yunun' 12. kelime — 14. kelime); 'bihâ' 3FS zamiri (adsız; gönderge 'âzânun' 17. kelime — 19. kelime); muhatap 2MS (adsız; 'qul' — 20. kelime); muhatap 2MP (adsız; söz içi; 'ud'û', 'kîdûni', 'tunzirûn' — 21., 24. ve 26. kelime); muhatap 2MP eki (adsız; söz içi; 'şurakâ'ekum' — 22. kelime); konuşan 1S eki (adsız; söz içi; 'kîdûni', 'tunzirûn' — 24. ve 26. kelime)")
T[196] = ("konuşan 1S eki (adsız; 'veliyyiye' — 2. kelime); 'nezzele' 3MS (adsız; gönderge 'llâhu' 3. kelime, 5. kelime); 've huve' 3MS zamiri (adsız; gönderge 'llâhu' 3. kelime — 7. kelime); 'yetevelle' 3MS (adsız; gönderge 'llâhu' 3. kelime, 8. kelime)")
T[197] = ("muhatap 2MP (adsız; 'ted'ûne' — 2. kelime); 'dûnihî' 3MS eki (adsız; gönderge 7:196 3. kelime — 4. kelime); 'yestetî'ûne', 'yansurûn' 3MP (adsız; gönderge 'llezîne' 1. kelime — 6. ve 10. kelime); muhatap 2MP eki (adsız; 'nasrakum' — 7. kelime); 'enfusehum' 3MP eki (adsız; gönderge 'llezîne' 1. kelime — 9. kelime)")
T[198] = ("muhatap 2MP (adsız; 'ted'ûhum' — 2. kelime); 'ted'ûhum', 've terâhum' 3MP eki (adsız; gönderge 7:197 1. kelime — 2. ve 7. kelime); 'yesme'û', 'yenzurûne', 'yubsirûn' 3MP (adsız; gönderge 7:197 1. kelime — 6., 8. ve 12. kelime); muhatap 2MS (adsız; 've terâhum' — 7. kelime); muhatap 2MS eki (adsız; 'ileyke' — 9. kelime); 've hum' 3MP zamiri (adsız; gönderge 7:197 1. kelime — 10. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 193
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[194] = blok(194, "inne'llezîne ted'ûne min dûni'llâhi 'ibâdun emsâlukum fe-d'ûhum fe-l-yestecîbû lekum in kuntum sâdiqîn",
 "'inne' + 'ellezî' + IMPF 2MP I. bab + 2MP + 'min' + 'dûn' + özel ad 'allâh' + nekre çoğul ''abd' + çoğul 'mesel' + 2MP + 'fe' + IMPV 2MP I. bab + 2MP + 3MP + 'fe' + 'li' + IMPF 3MP X. bab + 3MP + 'li' + 2MP + 'in' + PERF 2MP I. bab + 2MP + çoğul etken ortaç 'sâdiq'",
 "ölçüm edim emir, şart, kip COND 1 · IMPV 2; 2MP 8 · 3MP 3; bab I. bab ×3 · X. bab ×1",
 "Ölçüm COND 1: 'in' (12. kelime); IMPV 2: 'fe-d'ûhum' (9. kelime; 'd'û'), 'fe-l-yestecîbû' (10. kelime; 'li'); 'inne' (1.) ACC; 'llezîne' (2.) REL; 'fe-d'ûhum' (9.) ve 'fe-l-yestecîbû' (10.) kelimelerindeki 'fe' REM (okuma). ",
 "Allah lafzı 6. sırada (ölçüm allah z=0,90); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=14 (n z=0,17); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:193 ن → 7:194 ن); ölçüm '{{simetri \\[3, 1, 11, 1\\]}}' — satır aynen; ölçüm '{{harf 65 → harf3 63, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) دعو ×2 ('ted'ûne' 3. / 'fe-d'ûhum' 9. kelime) (okuma). ",
 cumle(say('say 7:194 1-14', "inne'llezîne ted'ûne min dûni'llâhi 'ibâdun emsâlukum fe-d'ûhum fe-l-yestecîbû lekum in kuntum sâdiqîn", True), say('say 7:194 1-6', "inne'llezîne ted'ûne min dûni'llâhi", True), say('dizi 7 194 1 6', "inne ellezî de'â min dûn allâh"), say('dizi 7 194 3 6', "de'â min dûn allâh"), say('dizi 7 194 4 6', "min dûn allâh"), say('dizi 7 194 3 5', "de'â min dûn"), say('say 7:194 3-4', "ted'ûne min", True), say('dizi 7 194 2 5', "ellezî de'â min dûn"))
 + ' ' + cumle(say('say 7:194 7-8', "'ibâdun emsâlukum", True), say('say 7:194 9-11', "fe-d'ûhum fe-l-yestecîbû lekum", True), say('say 7:194 12-14', "in kuntum sâdiqîn", True), say('say 7:194 11-13', "lekum in kuntum", True), say('dizi 7 194 11 13', "_ in kâne")),
 "Ölçüm xref okunmuş 1 ayet.", "Ölçüm nakarat3 kalıpları: 'de'â min dûn allâh' süzgeç GEÇER, 'min dûn allâh' süzgeç GEÇER, 'de'â min dûn' süzgeç GEÇER, '_ in kâne' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'inne' + 'ellezî' + IMPF + 'min' + 'dûn' + lafız + nekre + izafet + 'fe' + IMPV + 'fe' + 'li' + IMPF + 'li' + zamir + 'in' + PERF + etken ortaç", "emir, şart; COND ('in' 12. kelime), IMPV ('fe-d'ûhum' 9., 'fe-l-yestecîbû' 10. kelime)", "22:73 eşi, 35:13 eşi; دعو ×2", "2MP 8 · 3MP 3, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'ı bırakıp çağrılanların çağıranlar gibi kul oluşu; doğru söyleyenlerse onları çağırıp cevap istemeleri", "—",
 "muhatap 2MP (ayet içi, 'ted'ûne' 3. kelime); şart → cevap (ayet içi; COND 'in' 12. kelime: 'kuntum' / 'fe-l-yestecîbû' (10. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi şart → emir, şart (ayetler arası)")
D[195] = blok(195, "e-lehum erculun yemşûne bihâ em lehum eydin yabtişûne bihâ em lehum a'yunun yubsirûne bihâ em lehum âzânun yesme'ûne bihâ qul ud'û şurakâ'ekum summe kîdûni fe-lâ tunzirûn",
 "'e' + 'li' + 3MP + nekre çoğul 'ricl' + IMPF 3MP I. bab + 'bi' + 3FS + 'em' + 'li' + 3MP + nekre çoğul 'yed' + IMPF 3MP I. bab + 'bi' + 3FS + 'em' + 'li' + 3MP + nekre çoğul ''ayn' + IMPF 3MP IV. bab + 'bi' + 3FS + 'em' + 'li' + 3MP + nekre çoğul 'uzun' + IMPF 3MP I. bab + 'bi' + 3FS + IMPV 2MS I. bab + IMPV 2MP I. bab + çoğul 'şerîk' + 2MP + 'summe' + IMPV 2MP I. bab + 1S + 'fe' + 'lâ' + IMPF 2MP IV. bab + 1S",
 "ölçüm edim soru, emir, yasak, kip IMPV 3 · INTG 1 · PRO 1; 1S 2 · 2MP 7 · 2MS 1 · 3FS 4 · 3MP 12; bab I. bab ×6 · IV. bab ×2",
 "Ölçüm IMPV 3: 'qul' (20. kelime), 'ud'û' (21. kelime), 'kîdûni' (24. kelime); INTG 1: 'e-lehum' (1. kelime; 'e'); PRO 1: 'fe-lâ' (25. kelime; 'lâ'); ölçüm biçim NEHY; 'em' (5., 10. ve 15.) CONJ; 'summe' (23.) CONJ; 'fe-lâ' (25.) kelimesindeki 'fe' REM (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=26 (n z=1,44); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:194 ن → 7:195 ن); ölçüm '{{simetri \\[6, 1, 11, 2\\]}}' — satır aynen; ölçüm '{{harf 109 → harf3 100, isaret 9}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "",
 cumle(say('say 7:195 1-26', "e-lehum erculun yemşûne bihâ em lehum eydin yabtişûne bihâ em lehum a'yunun yubsirûne bihâ em lehum âzânun yesme'ûne bihâ qul ud'û şurakâ'ekum summe kîdûni fe-lâ tunzirûn", True), say('say 7:195 1-4', "e-lehum erculun yemşûne bihâ", True), say('say 7:195 5-9', "em lehum eydin yabtişûne bihâ", True), say('say 7:195 10-14', "em lehum a'yunun yubsirûne bihâ", True), say('say 7:195 15-19', "em lehum âzânun yesme'ûne bihâ", True), say('say 7:195 13-14', "yubsirûne bihâ", True) + " (--medde 2 ayet: 'bihâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 7:195 17-19', "âzânun yesme'ûne bihâ", True), say('dizi 7 195 17 19', "uzun semi'a _"))
 + ' ' + cumle(say('say 7:195 21-22', "ud'û şurakâ'ekum", True), say('say 7:195 23-24', "summe kîdûni", True), say('say 7:195 25-26', "fe-lâ tunzirûn", True)),
 "Ölçüm xref okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: 'kîdûni' / 'fe-lâ tunzirûn' — ayetler arası: yok",
 "'e' + 'li' + zamir + nekre + IMPF + 'bi' + zamir + 'em' + 'li' + zamir + nekre + IMPF + 'bi' + zamir + 'em' + 'li' + zamir + nekre + IMPF + 'bi' + zamir + 'em' + 'li' + zamir + nekre + IMPF + 'bi' + zamir + IMPV + IMPV + izafet + 'summe' + IMPV + 'fe' + 'lâ' + IMPF", "soru, emir, yasak; IMPV ('qul' 20., 'ud'û' 21., 'kîdûni' 24. kelime), INTG ('e' 1. kelime), PRO ('lâ' 25. kelime)", "22:46 eşi", "1S 2 · 2MP 7 · 2MS 1 · 3FS 4 · 3MP 12, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "ortakların yürüyecek ayak, tutacak el, görecek göz ve işitecek kulaktan yoksunluğu; ortaklara çağrı ve tuzak meydan okuması", "'ud'û şurakâ'ekum summe kîdûni fe-lâ tunzirûn' (söz içi, 21-26. kelime)",
 "söz açılır (21. kelime); muhatap 2MS (ayet içi, 'qul' 20. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'ud'û' 21. kelime); REM sapması 7:195 (25. kelime) — söz içi 'fe', yasak cümlesi başı; söz kapanır (26. kelime, ayet içi); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, şart → soru, emir, yasak (ayetler arası)", b="B3 'eydin' (7. kelime), 'a'yunun' (12. kelime), 'yubsirûne' (13. kelime), 'yesme'ûne' (18. kelime).")
D[196] = blok(196, "inne veliyyiye'llâhu'llezî nezzele'l-kitâbe ve huve yetevelle's-sâlihîn",
 "'inne' + 'veliyy' + 1S + özel ad 'allâh' + 'ellezî' + PERF 3MS II. bab + belirli 'kitâb' + 've' + 3MS + IMPF 3MS V. bab + belirli çoğul etken ortaç 'sâlih'",
 "ölçüm edim haber, kip yok; 1S 1 · 3MS 3; bab II. bab ×1 · V. bab ×1",
 "Ölçüm kip yok; 'inne' (1.) ACC; 'llezî' (4.) REL; 've huve' (7.) kelimesindeki 've' CONJ (okuma). ",
 "Allah lafzı 3. sırada (ölçüm allah z=1,69); Rab yok; ölçüm '{{esmâ وَلِيّ 2. sırada, ORTA konum, MÜHÜRSÜZ}}' — satır aynen; " + ES + " esma_el kaydı 'ilahi' — 'inne veliyyiye'llâhu', kural ''inne/enne' haberi → ilahi' (velî Allah'tır; lafız 'inne' haberi) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,69); n=9 (n z=-0,36); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:195 ن → 7:196 ن); ölçüm '{{harf 38 → harf3 36, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) ولي ×2 ('veliyyiye' 2. / 'yetevelle' 8. kelime) (okuma). ",
 cumle(say('say 7:196 1-9', "inne veliyyiye'llâhu'llezî nezzele'l-kitâbe ve huve yetevelle's-sâlihîn", True), say('say 7:196 1-6', "inne veliyyiye'llâhu'llezî nezzele'l-kitâbe", True), say('say 7:196 7-9', "ve huve yetevelle's-sâlihîn", True)),
 "Ölçüm xref okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'inne' + izafet + lafız + 'ellezî' + PERF + belirli + 've' + zamir + IMPF + belirli", "haber; kip yok", "ولي ×2", "1S 1 · 3MS 3, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "elçinin velisinin Kitabı indiren Allah oluşu ve O'nun salihlere velâyeti", "'inne veliyyiye'llâhu'llezî nezzele'l-kitâbe ve huve yetevelle's-sâlihîn' (söz biçimli içerik, 1. kelimeden)",
 "şahıs geçişi yok (ayetler arası); edim geçişi soru, emir, yasak → haber (ayetler arası)")
D[197] = blok(197, "ve'llezîne ted'ûne min dûnihî lâ yestetî'ûne nasrakum ve lâ enfusehum yansurûn",
 "'ve' + 'ellezî' + IMPF 2MP I. bab + 2MP + 'min' + 'dûn' + 3MS + 'lâ' + IMPF 3MP X. bab + 3MP + 'nasr' + 2MP + 've' + 'lâ' + çoğul 'nefs' + 3MP + IMPF 3MP I. bab",
 "ölçüm edim haber, kip NEG 2; 2MP 3 · 3MP 5 · 3MS 1; bab I. bab ×2 · X. bab ×1",
 "Ölçüm NEG 2: 'lâ' (5. kelime), 've lâ' (8. kelime; 'lâ'); 've'llezîne' (1.) kelimesindeki 've' REM ve 'llezîne' REL; 've lâ' (8.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:196 ن → 7:197 ن); ölçüm '{{simetri \\[3, 5, 8, 1\\]}}' — satır aynen; ölçüm '{{harf 48 → harf3 47, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) نصر ×2 ('nasrakum' 7. / 'yansurûn' 10. kelime) (okuma). ",
 cumle(say('say 7:197 1-10', "ve'llezîne ted'ûne min dûnihî lâ yestetî'ûne nasrakum ve lâ enfusehum yansurûn", True), say('say 7:197 1-7', "ve'llezîne ted'ûne min dûnihî lâ yestetî'ûne nasrakum", True), say('say 7:197 1-4', "ve'llezîne ted'ûne min dûnihî", True), say('dizi 7 197 1 4', "ellezî de'â min dûn"), say('say 7:197 2-3', "ted'ûne min", True), say('dizi 7 197 2 4', "de'â min dûn"), say('say 7:197 8-10', "ve lâ enfusehum yansurûn", True), say('say 7:197 7-10', "nasrakum ve lâ enfusehum yansurûn", True), say('dizi 7 197 7 10', "nasr lâ nefs nasara")),
 "Ölçüm xref 7:192 (basılmış), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıpları: 'nasr lâ nefs nasara' süzgeç GEÇER, 'de'â min dûn' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'ellezî' + IMPF + 'min' + izafet + 'lâ' + IMPF + izafet + 've' + 'lâ' + izafet + IMPF", "haber; NEG ('lâ' 5. ve 8. kelime)", "35:13 eşi, 22:73 eşi; نصر ×2", "2MP 3 · 3MP 5 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'ı bırakıp çağrılanların çağıranlara da kendilerine de yardım edemeyişi", "—",
 "muhatap 2MP (ayet içi, 'ted'ûne' 2. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[198] = blok(198, "ve in ted'ûhum ile'l-hudâ lâ yesme'û ve terâhum yenzurûne ileyke ve hum lâ yubsirûn",
 "'ve' + 'in' + IMPF 2MP I. bab + 2MP + 3MP + 'ilâ' + belirli 'hudâ' + 'lâ' + IMPF 3MP I. bab + 3MP + 've' + IMPF 2MS I. bab + 3MP + IMPF 3MP I. bab + 3MP + 'ilâ' + 2MS + 've' + 3MP + 'lâ' + IMPF 3MP IV. bab",
 "ölçüm edim şart, kip COND 1 · NEG 2; 2MP 2 · 2MS 2 · 3MP 9; bab I. bab ×4 · IV. bab ×1",
 "Ölçüm COND 1: 've in' (1. kelime; 'in'); NEG 2: 'lâ' (5. kelime), 'lâ' (11. kelime); 've in' (1.) kelimesindeki 've' CONJ; 've terâhum' (7.) kelimesindeki 've' REM; 've hum' (10.) kelimesindeki 've' CIRC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=12 (n z=-0,04); ölçüm '{{fâsıla " + _F[4] + " → ن, N sınıfı}}' — satır aynen (7:197 ن → 7:198 ن); ölçüm '{{simetri \\[3, 1, 9, 1\\]}}' — satır aynen; ölçüm '{{harf 54 → harf3 52, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:198 1-12', "ve in ted'ûhum ile'l-hudâ lâ yesme'û ve terâhum yenzurûne ileyke ve hum lâ yubsirûn", True), say('say 7:198 1-6', "ve in ted'ûhum ile'l-hudâ lâ yesme'û", True), say('say 7:198 2-5', "ted'ûhum ile'l-hudâ lâ", True), say('dizi 7 198 2 5', "de'â ilâ hudâ lâ"), say('say 7:198 7-9', "ve terâhum yenzurûne ileyke", True), say('say 7:198 10-12', "ve hum lâ yubsirûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'de'â ilâ hudâ lâ' süzgeç GEÇER.", "ayet içi: 'yenzurûne' / 'lâ yubsirûn' — ayetler arası: yok",
 "'ve' + 'in' + IMPF + 'ilâ' + belirli + 'lâ' + IMPF + 've' + IMPF + IMPF + 'ilâ' + 've' + zamir + 'lâ' + IMPF", "şart; COND ('in' 1. kelime), NEG ('lâ' 5. ve 11. kelime)", "—", "2MP 2 · 2MS 2 · 3MP 9, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "çağrılanların doğru yola çağrıyı işitmeyişi; bakar görünüp görmeyişleri", "—",
 "muhatap 2MP (ayet içi, 'ted'ûhum' 2. kelime); şart → cevap (ayet içi; COND 'in' 1. kelime: 'ted'ûhum' / 'lâ yesme'û' (5. kelime)); muhatap geçişi 2MP → 2MS (ayet içi, 've terâhum' 7. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → şart (ayetler arası); bölüm kapanışı", b="B3 'yesme'û' (6. kelime), 'yubsirûn' (12. kelime).")
out = ['# ── blok 7:194-198 (2026-12-02) ──', 'MEAL52 = {']
for n in range(194, 199):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M52 = {']
for n in range(194, 199):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL52); M.update(M52)']
open('/home/claude/yamalar/metin_7_194_198.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
