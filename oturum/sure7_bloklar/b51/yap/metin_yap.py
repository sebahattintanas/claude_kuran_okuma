# sûre 7 blok 51 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b51/say2.txt'
os.environ['OLC'] = '/home/claude/b51/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b51')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Bir candan yaratma; ortak koşulanların güçsüzlüğü' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
ESM = "esma_kayit çıktısı 'mühür EVET' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor)"
T = {}
T[189] = ("'huve' 3MS zamiri (adsız; tartışmalı; gönderge 'llâhe' 22. kelime — 1. kelime); 'xalaqakum', 've ce'ale' 3MS (adsız; gönderge 'huve' 1. kelime — 3. ve 7. kelime); muhatap 2MP eki (adsız; 'xalaqakum' — 3. kelime); 'minhâ', 'zevcehâ', 'ileyhâ' 3FS eki (adsız; gönderge 'nefsin' 5. kelime — 8., 9. ve 11. kelime); "
          "'li-yeskune', 'teğaşşâhâ' 3MS (adsız; tartışmalı; cins uyumsuz; gönderge 'nefsin' 5. kelime — 10. ve 13. kelime); 'teğaşşâhâ' 3FS eki (adsız; tartışmalı; cins uyumsuz; gönderge 'zevcehâ' 9. kelime — 13. kelime); 'hamelet', 'fe-merret', 'esqalet' 3FS (adsız; tartışmalı; cins uyumsuz; gönderge 'zevcehâ' 9. kelime — 14., 17. ve 20. kelime); 'bihî' 3MS zamiri (adsız; gönderge 'hamlen' 15. kelime — 18. kelime); "
          "'de'ave' 3MD (adsız; tartışmalı; cins uyumsuz; gönderge 'nefsin' 5. kelime ve 'zevcehâ' 9. kelime, 21. kelime); 'rabbehumâ' 3D eki (adsız; gönderge 'nefsin' 5. kelime ve 'zevcehâ' 9. kelime — 23. kelime); muhatap 2MS (adsız; 'âteytenâ' — 25. kelime); konuşan 1P eki (adsız; 'âteytenâ' — 25. kelime); konuşan 1P (adsız; 'le-nekûnenne' — 27. kelime)")
T[190] = ("'âtâhumâ', 'âtâhumâ' 3MS (adsız; tartışmalı; morph 1S etiketi; gönderge 7:189 22. kelime — 2. ve 8. kelime); 'âtâhumâ', 'âtâhumâ' 3D eki (adsız; gönderge 7:189 21. kelime — 2. ve 8. kelime); 'ce'alâ' 3MS (adsız; tartışmalı; morph 3MS etiketi, anlamca ikil; gönderge 7:189 21. kelime, 4. kelime); "
          "'lehû' 3MS zamiri (adsız; gönderge 7:189 22. kelime — 5. kelime); 'fe-te'âle' 3MS (fiil uyumu; 9. kelime — fail 10. kelime); 'yuşrikûn' 3MP (adsız; tartışmalı; sayı uyumsuz; gönderge 7:189 21. kelime, 12. kelime)")
T[191] = ("'e-yuşrikûne' 3MP (adsız; tartışmalı; gönderge 7:190 4. kelime, 1. kelime); 'yaxluqu' 3MS (adsız; gönderge 'mâ' 2. kelime, 4. kelime); 've hum' 3MP zamiri (adsız; tartışmalı; sayı uyumsuz; gönderge 'mâ' 2. kelime — 6. kelime); 'yuxlaqûn' 3MP faili (adsız; edilgen, 7. kelime; nâib fâil fiil ekinde; tartışmalı; sayı uyumsuz; gönderge 'mâ' 2. kelime)")
T[192] = ("'yestetî'ûne' 3MP (adsız; tartışmalı; gönderge 7:191 2. kelime, 2. kelime); 'lehum' 3MP zamiri (adsız; tartışmalı; gönderge 7:191 1. kelime — 3. kelime); 'enfusehum' 3MP eki (adsız; tartışmalı; gönderge 7:191 2. kelime — 6. kelime); 'yansurûn' 3MP (adsız; tartışmalı; gönderge 7:191 2. kelime, 7. kelime)")
T[193] = ("muhatap 2MP (adsız; 'ted'ûhum', 'e-de'avtumûhum' — 2. ve 9. kelime); 'ted'ûhum', 'e-de'avtumûhum' 3MP eki (adsız; tartışmalı; gönderge 7:191 2. kelime — 2. ve 9. kelime); 'yettebi'ûkum' 3MP (adsız; tartışmalı; gönderge 7:191 2. kelime, 6. kelime); muhatap 2MP eki (adsız; 'yettebi'ûkum', ''aleykum' — 6. ve 8. kelime); muhatap 2MP zamiri (adsız; 'entum' — 11. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 188
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[189] = blok(189, "huve'llezî xalaqakum min nefsin vâhidetin ve ce'ale minhâ zevcehâ li-yeskune ileyhâ fe-lemmâ teğaşşâhâ hamelet hamlen xafîfen fe-merret bihî fe-lemmâ esqalet de'ave'llâhe rabbehumâ le-in âteytenâ sâlihan le-nekûnenne mine'ş-şâkirîn",
 "3MS + 'ellezî' + PERF 3MS I. bab + 2MP + 'min' + nekre 'nefs' + nekre 'vâhide' + 've' + PERF 3MS I. bab + 'min' + 3FS + 'zevc' + 3FS + 'li' + IMPF 3MS I. bab + 'ilâ' + 3FS + 'fe' + 'lemmâ' + IMPF 3MS V. bab + 3FS + PERF 3FS I. bab + nekre 'haml' + nekre 'xafîf' + 'fe' + PERF 3FS I. bab + 'bi' + 3MS + 'fe' + 'lemmâ' + PERF 3FS IV. bab + PERF 3MD I. bab + özel ad 'allâh' + 'rabb' + 3D + 'le' + 'in' + PERF 2MS IV. bab + 1P + nekre etken ortaç 'sâlih' + 'le' + IMPF 1P I. bab + 'n' + 'min' + belirli çoğul etken ortaç 'şâkir'",
 "ölçüm edim şart, kip COND 1 · EMPH 3; 1P 2 · 2MP 1 · 2MS 2 · 3D 1 · 3FS 7 · 3MD 2 · 3MS 6; bab I. bab ×7 · IV. bab ×2 · V. bab ×1",
 "Ölçüm COND 1: 'le-in' (24. kelime; 'in'); EMPH 3: 'le-in' (24. kelime; 'le'), 'le-nekûnenne' (27. kelime; 'le' ve 'nne'); 'llezî' (2.) REL; 've ce'ale' (7.) ve 'fe-merret' (17.) kelimelerindeki 've' / 'fe' CONJ; 'li-yeskune' (10.) PRP; 'fe-lemmâ' (12.) ve 'fe-lemmâ' (19.) kelimelerindeki 'fe' REM ve 'lemmâ' T (okuma). ",
 "Allah lafzı 22. sırada (ölçüm allah z=0,16); Rab 23. sırada (ölçüm rab z=0,41); ölçüm '{{esmâ شاكِر 29. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; " + ESM + "; esma_el kaydı 'degil' — 'mine'ş-şâkirîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (şükredenler) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak n, z=1,76); n=29 (n z=1,76); ölçüm '{{sayı işareti واحِدَة, زَوْج}}' — satır aynen; ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:188 ن → 7:189 ن); ölçüm '{{mm2: \\[14, حمل \\*\\(yüklenme, taşıma\\)\\*\\]}}' — satır aynen; ölçüm '{{simetri \\[3, 1, 11, 1\\]}}' — satır aynen; ölçüm '{{harf 131 → harf3 123, isaret 8}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) حمل ×2 ('hamelet' 14. / 'hamlen' 15. kelime) (okuma). ",
 cumle(say('say 7:189 1-9', "huve'llezî xalaqakum min nefsin vâhidetin ve ce'ale minhâ zevcehâ", True), say('say 7:189 2-6', "llezî xalaqakum min nefsin vâhidetin", True), say('dizi 7 189 2 6', "ellezî xalaqa min nefs vâhide"), say('say 7:189 10-11', "li-yeskune ileyhâ", True), say('say 7:189 12-16', "fe-lemmâ teğaşşâhâ hamelet hamlen xafîfen", True), say('say 7:189 17-18', "fe-merret bihî", True), say('say 7:189 18-19', "bihî fe-lemmâ", True) + " (--medde 2 ayet: 'fe-lemmâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 7:189 19-23', "fe-lemmâ esqalet de'ave'llâhe rabbehumâ", True), say('say 7:189 24-26', "le-in âteytenâ sâlihan", True), say('say 7:189 27-29', "le-nekûnenne mine'ş-şâkirîn", True), say('dizi 7 189 27 29', "kâne min şâkir")),
 "Ölçüm xref 4:1 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı: 'kâne min şâkir' süzgeç GEÇMEZ.", "ayet içi: 'xafîfen' / 'esqalet' — ayetler arası: yok",
 "zamir + 'ellezî' + PERF + 'min' + nekre + nekre + 've' + PERF + 'min' + izafet + 'li' + IMPF + 'ilâ' + 'fe' + 'lemmâ' + IMPF + PERF + nekre + nekre + 'fe' + PERF + 'bi' + zamir + 'fe' + 'lemmâ' + PERF + PERF + lafız + izafet + 'le' + 'in' + PERF + nekre + 'le' + IMPF + 'min' + belirli", "şart; COND ('in' 24. kelime), EMPH ('le' 24. ve 27. kelime, 'nne' 27. kelime)", "4:1 eşi; حمل ×2", "1P 2 · 2MP 1 · 2MS 2 · 3D 1 · 3FS 7 · 3MD 2 · 3MS 6, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "insanın bir candan yaratılışı ve eşinin ondan var edilişi; hafif ve ağır yük dönemi; iyi bir çocuk için Rablerine dua ve şükür sözü", "'le-in âteytenâ sâlihan le-nekûnenne mine'ş-şâkirîn' (söz biçimli içerik, 24. kelimeden)",
 "bölüm açılışı; muhatap 2MP (ayet içi, 'xalaqakum' 3. kelime); şart → cevap (ayet içi; COND 'in' 24. kelime: 'âteytenâ' / 'le-nekûnenne' (27. kelime)); muhatap geçişi 2MP → 2MS (ayet içi, 'âteytenâ' 25. kelime); şahıs geçişi 1 → 3 (ayetler arası); edim geçişi emir, şart → şart (ayetler arası)", b="B2 'xalaqakum' (3. kelime), 'zevcehâ' (9. kelime), 'hamelet' (14. kelime), 'hamlen' (15. kelime).")
D[190] = blok(190, "fe-lemmâ âtâhumâ sâlihan ce'alâ lehû şurakâ'e fîmâ âtâhumâ fe-te'âle'llâhu 'ammâ yuşrikûn",
 "'fe' + 'lemmâ' + IMPF 1S IV. bab + 3D + nekre etken ortaç 'sâlih' + PERF 3MS I. bab + 'li' + 3MS + çoğul 'şerîk' + 'fî' + 'mâ' + IMPF 1S IV. bab + 3D + 'fe' + PERF 3MS VI. bab + özel ad 'allâh' + ''an' + 'mâ' + IMPF 3MP IV. bab",
 "ölçüm edim haber, kip yok; 1S 2 · 3D 2 · 3MP 2 · 3MS 3; bab I. bab ×1 · IV. bab ×3 · VI. bab ×1",
 "Ölçüm kip yok; 'fe-lemmâ' (1.) kelimesindeki 'fe' CONJ ve 'lemmâ' T; 'fîmâ' (7.) ve ''ammâ' (11.) kelimelerindeki 'mâ' REL; 'fe-te'âle' (9.) kelimesindeki 'fe' REM (okuma). ",
 "Allah lafzı 10. sırada (ölçüm allah z=1,14); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=12 (n z=-0,04); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:189 ن → 7:190 ن); ölçüm '{{simetri \\[3, 1, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 58 → harf3 55, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أتي ×2 ('âtâhumâ' 2. / 'âtâhumâ' 8. kelime); شرك ×2 ('şurakâ'e' 6. / 'yuşrikûn' 12. kelime) (okuma). ",
 cumle(say('say 7:190 1-3', "fe-lemmâ âtâhumâ sâlihan", True), say('say 7:190 4-8', "ce'alâ lehû şurakâ'e fîmâ âtâhumâ", True), say('say 7:190 9-12', "fe-te'âle'llâhu 'ammâ yuşrikûn", True)),
 "Ölçüm xref 27:63 (basılmış).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + 'lemmâ' + IMPF + nekre + PERF + 'li' + zamir + çoğul + 'fî' + 'mâ' + IMPF + 'fe' + PERF + lafız + ''an' + 'mâ' + IMPF", "haber; kip yok", "أتي ×2, شرك ×2", "1S 2 · 3D 2 · 3MP 2 · 3MS 3, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "iyi bir çocuk verilince verilende Allah'a ortaklar kılınması; Allah'ın ortak koşulanlardan yüceliği", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi şart → haber (ayetler arası)")
D[191] = blok(191, "e-yuşrikûne mâ lâ yaxluqu şey'en ve hum yuxlaqûn",
 "'e' + IMPF 3MP IV. bab + 'mâ' + 'lâ' + IMPF 3MS I. bab + nekre 'şey'' + 've' + 3MP + IMPF 3MP I. bab edilgen",
 "ölçüm edim soru, kip INTG 1 · NEG 1; 3MP 5 · 3MS 1; bab I. bab ×2 · IV. bab ×1",
 "Ölçüm INTG 1: 'e-yuşrikûne' (1. kelime; 'e'); NEG 1: 'lâ' (3. kelime); 'mâ' (2.) REL; 've hum' (6.) kelimesindeki 've' CIRC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak pas, z=1,57); n=7 (n z=-0,58); ölçüm '{{EDİLGEN 1/3 fiil, pas z=1,57}}' — satır aynen ('yuxlaqûn' 7. kelime); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:190 ن → 7:191 ن); ölçüm '{{harf 29 → harf3 28, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) خلق ×2 ('yaxluqu' 4. / 'yuxlaqûn' 7. kelime) (okuma). ",
 cumle(say('say 7:191 1-7', "e-yuşrikûne mâ lâ yaxluqu şey'en ve hum yuxlaqûn", True), say('say 7:191 1-5', "e-yuşrikûne mâ lâ yaxluqu şey'en", True), say('say 7:191 6-7', "ve hum yuxlaqûn", True), say('say 7:191 5-7', "şey'en ve hum yuxlaqûn", True), say('dizi 7 191 3 7', "lâ xalaqa şey' _ xalaqa")),
 "Ölçüm xref 16:20, 25:3 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: 'yaxluqu' / 'yuxlaqûn' — ayetler arası: yok",
 "'e' + IMPF + 'mâ' + 'lâ' + IMPF + nekre + 've' + zamir + IMPF", "soru; INTG ('e' 1. kelime), NEG ('lâ' 3. kelime)", "16:20 eşi, 25:3 eşi; خلق ×2", "3MP 5 · 3MS 1, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "bir şey yaratmayan, kendileri yaratılan şeylerin ortak koşulmasına kınama sorusu", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → soru (ayetler arası)", b="B2 'yaxluqu' (4. kelime), 'yuxlaqûn' (7. kelime).")
D[192] = blok(192, "ve lâ yestetî'ûne lehum nasran ve lâ enfusehum yansurûn",
 "'ve' + 'lâ' + IMPF 3MP X. bab + 'li' + 3MP + nekre 'nasr' + 've' + 'lâ' + çoğul 'nefs' + 3MP + IMPF 3MP I. bab",
 "ölçüm edim haber, kip NEG 2; 3MP 6; bab I. bab ×1 · X. bab ×1",
 "Ölçüm NEG 2: 've lâ' (1. kelime; 'lâ'), 've lâ' (5. kelime; 'lâ'); 've lâ' (1.) ve 've lâ' (5.) kelimelerindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=7 (n z=-0,58); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:191 ن → 7:192 ن); ölçüm '{{harf 34 → harf3 33, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) نصر ×2 ('nasran' 4. / 'yansurûn' 7. kelime) (okuma). ",
 cumle(say('say 7:192 1-7', "ve lâ yestetî'ûne lehum nasran ve lâ enfusehum yansurûn", True), say('say 7:192 1-4', "ve lâ yestetî'ûne lehum nasran", True), say('say 7:192 5-7', "ve lâ enfusehum yansurûn", True), say('say 7:192 4-7', "nasran ve lâ enfusehum yansurûn", True), say('dizi 7 192 4 7', "nasr lâ nefs nasara")),
 "Ölçüm xref okunmuş 1 ayet, okunmamış 1 ayet (sûre içi 1).", "Ölçüm nakarat3 kalıbı: 'nasr lâ nefs nasara' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lâ' + IMPF + 'li' + zamir + nekre + 've' + 'lâ' + izafet + IMPF", "haber; NEG ('lâ' 1. ve 5. kelime)", "نصر ×2", "3MP 6, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "ortak koşulanların onlara da kendilerine de yardım edemeyişi", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi soru → haber (ayetler arası)")
D[193] = blok(193, "ve in ted'ûhum ile'l-hudâ lâ yettebi'ûkum sevâ'un 'aleykum e-de'avtumûhum em entum sâmitûn",
 "'ve' + 'in' + IMPF 2MP I. bab + 2MP + 3MP + 'ilâ' + belirli 'hudâ' + 'lâ' + IMPF 3MP VIII. bab + 3MP + 2MP + nekre 'sevâ' + ''alâ' + 2MP + 'e' + PERF 2MP I. bab + 2MP + 3MP + 'em' + 2MP + çoğul etken ortaç 'sâmit'",
 "ölçüm edim şart, kip COND 1 · NEG 1; 2MP 7 · 3MP 4; bab I. bab ×2 · VIII. bab ×1",
 "Ölçüm COND 1: 've in' (1. kelime; 'in'); NEG 1: 'lâ' (5. kelime); 've in' (1.) kelimesindeki 've' REM; 'e-de'avtumûhum' (9.) kelimesindeki 'e' EQ; 'em' (10.) CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=3,28); ölçüm '{{HAPAKS: صمت \\*\\(susma \\(sâmitûn; korpusta 1 kelime\\)\\)\\* — hapaks z=3,28}}' — satır aynen (yeni kök karşılığı 'susan'); n=12 (n z=-0,04); ölçüm '{{fâsıla " + _F[4] + " → ن, N sınıfı}}' — satır aynen (7:192 ن → 7:193 ن); ölçüm '{{simetri \\[4, 1, 8, 1\\]}}' — satır aynen; ölçüm '{{harf 56 → harf3 55, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) دعو ×2 ('ted'ûhum' 2. / 'e-de'avtumûhum' 9. kelime) (okuma). ",
 cumle(say('say 7:193 1-12', "ve in ted'ûhum ile'l-hudâ lâ yettebi'ûkum sevâ'un 'aleykum e-de'avtumûhum em entum sâmitûn", True), say('say 7:193 1-4', "ve in ted'ûhum ile'l-hudâ", True), say('say 7:193 5-6', "lâ yettebi'ûkum", True), say('say 7:193 7-12', "sevâ'un 'aleykum e-de'avtumûhum em entum sâmitûn", True), say('say 7:193 2-5', "ted'ûhum ile'l-hudâ lâ", True), say('dizi 7 193 2 5', "de'â ilâ hudâ lâ")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'de'â ilâ hudâ lâ' süzgeç GEÇER.", "ayet içi: 'e-de'avtumûhum' / 'sâmitûn' — ayetler arası: yok",
 "'ve' + 'in' + IMPF + 'ilâ' + belirli + 'lâ' + IMPF + nekre + ''alâ' + 'e' + PERF + 'em' + zamir + etken ortaç", "şart; COND ('in' 1. kelime), NEG ('lâ' 5. kelime)", "دعو ×2", "2MP 7 · 3MP 4, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "ortak koşulanların doğru yola çağrıya uymayışı; çağırmak ile susmanın eşitliği", "—",
 "muhatap 2MP (ayet içi, 'ted'ûhum' 2. kelime); şart → cevap (ayet içi; COND 'in' 1. kelime: 'ted'ûhum' / 'lâ yettebi'ûkum' (5. kelime)); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → şart (ayetler arası)")
out = ['# ── blok 7:189-193 (2026-12-02) ──', 'MEAL51 = {']
for n in range(189, 194):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M51 = {']
for n in range(189, 194):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL51); M.update(M51)']
open('/home/claude/yamalar/metin_7_189_193.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
