# sûre 7 blok 28 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b28/say2.txt'
os.environ['OLC'] = '/home/claude/b28/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b28')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Kentlerin sınanması; kalplerin mühürlenmesi' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]


def cumle(*parts):
    return '; '.join(parts) + '.'

KP = "sayı uyumsuz, topluluk anlamı; "
T = {}
T[97] = ("'emine' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); 'ye'tiyehum' 3MS (fiil uyumu; 5. kelime — fail 6. kelime); 'ye'tiyehum' 3MP eki (adsız; " + KP + "gönderge 'ehlu' 2. kelime, 5. kelime); "
         "konuşan 1P eki (adsız; 'be'sunâ' — 6. kelime); 've hum' 3MP zamiri (adsız; " + KP + "gönderge 'ehlu' 2. kelime, 8. kelime)")
T[98] = ("'emine' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); 'ye'tiyehum' 3MS (fiil uyumu; 5. kelime — fail 6. kelime); 'ye'tiyehum' 3MP eki (adsız; " + KP + "gönderge 'ehlu' 2. kelime, 5. kelime); "
         "konuşan 1P eki (adsız; 'be'sunâ' — 6. kelime); 've hum' 3MP zamiri (adsız; " + KP + "gönderge 'ehlu' 2. kelime, 8. kelime); 'yel'abûn' 3MP (adsız; " + KP + "gönderge 'ehlu' 2. kelime, 9. kelime)")
T[99] = ("'eminû' 3MP (adsız; gönderge 7:98 2. kelime, 1. kelime); 'ye'menu' 3MS (fiil uyumu; 5. kelime — fail 9. kelime)")
T[100] = ("'yahdi' 3MS (adsız; ileri; gönderge 'en' 9. kelime, 2. kelime); 'yerisûne' 3MP (adsız; gönderge 'llezîne' 3. kelime, 4. kelime); 'ehlihâ' 3FS eki (adsız; gönderge 'l-arda' 5. kelime, 8. kelime); "
          "konuşan 1P (adsız; 'neşâ'u', 'esabnâhum', 've natba'u' — 11., 12. ve 14. kelime); 'esabnâhum', 'bi-zunûbihim', 'qulûbihim' 3MP eki (adsız; gönderge 'llezîne' 3. kelime — 12., 13. ve 16. kelime); "
          "'fe-hum' 3MP zamiri (adsız; gönderge 'llezîne' 3. kelime, 17. kelime); 'yesma'ûn' 3MP (adsız; gönderge 'llezîne' 3. kelime, 19. kelime)")
T[101] = ("konuşan 1P (adsız; 'nequssu' — 3. kelime); muhatap 2MS eki (adsız; ''aleyke' — 4. kelime); 'enbâ'ihâ' 3FS eki (adsız; gönderge 'l-qurâ' 2. kelime, 6. kelime); 'câ'ethum' 3FS (fiil uyumu; cinsiyet farkı, kırık çoğul; 8. kelime — fail 9. kelime); "
          "'câ'ethum', 'rusuluhum' 3MP eki (adsız; cins uyumsuz, topluluk anlamı; gönderge 'l-qurâ' 2. kelime — 8. ve 9. kelime); 'kânû', 'yu'minû', 'kezzebû' 3MP (adsız; cins uyumsuz, topluluk anlamı; gönderge 'l-qurâ' 2. kelime — 12., 13. ve 15. kelime); "
          "'yatba'u' 3MS (fiil uyumu; 19. kelime — fail 20. kelime)")
T[102] = ("konuşan 1P (adsız; 'vecednâ', 'vecednâ' — 2. ve 7. kelime); 'li-ekserihim', 'ekserahum' 3MP eki (adsız; gönderge 7:101 2. kelime — 3. ve 8. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 96
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[97] = blok(97, "e-fe-emine ehlu'l-qurâ en ye'tiyehum be'sunâ beyâten ve hum nâ'imûn",
 "'e' + 'fe' + PERF 3MS I. bab + 'ehl' + belirli çoğul 'qarye' + 'en' + IMPF 3MS I. bab + 3MP + 'be's' + 1P + nekre 'beyât' + 've' + 3MP + çoğul etken ortaç 'nâ'im'",
 "ölçüm edim soru, kip INTG 1; 1P 1 · 3MP 2 · 3MS 2; bab I. bab ×2",
 "Ölçüm INTG 1: 'e-fe-emine' (1. kelime; 'e'); 'e-fe-emine' (1.) kelimesindeki 'fe' CONJ; 'en' (4.) SUB; 've hum' (8.) kelimesindeki 've' CIRC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{aktör: adsız `karye` 3. sırada}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=9 (n z=-0,36); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:96 ن → 7:97 ن); ölçüm '{{harf 40 → harf3 39, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen; ölçüm esit2 7:98 (oran 0,8533, kademe BENZER).",
 "", cumle(say('say 7:97 1-7', "e-fe-emine ehlu'l-qurâ en ye'tiyehum be'sunâ beyâten", True), say('dizi 7 97 1 6', "emine ehl qarye en etâ be's"))+' '+cumle(say('say 7:97 2-3', "ehlu'l-qurâ", True), say('say 7:97 2-4', "ehlu'l-qurâ en", True), say('say 7:97 2-5', "ehlu'l-qurâ en ye'tiyehum", True), say('say 7:97 3-4', "l-qurâ en", True), say('say 7:97 3-5', "l-qurâ en ye'tiyehum", True), say('say 7:97 3-6', "l-qurâ en ye'tiyehum be'sunâ", True), say('say 7:97 4-5', "en ye'tiyehum", True), say('say 7:97 4-6', "en ye'tiyehum be'sunâ", True), say('say 7:97 5-6', "ye'tiyehum be'sunâ", True), say('say 7:97 8-9', "ve hum nâ'imûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'emine ehl qarye en etâ be's' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: 7:97 / 7:98 ('beyâten' / 'duhan'; 'nâ'imûn' / 'yel'abûn')",
 "'e' + 'fe' + PERF + izafet + belirli + 'en' + IMPF + izafet + nekre + 've' + zamir + çoğul", "soru; INTG ('e-fe-emine' 1. kelime)", "—", "1P 1 · 3MP 2 · 3MS 2, sahset ['1', '3'], iltifât 0",
 "aktör adsız 'l-qurâ' (3. kelime; ölçüm karye)", "kasaba halkının geceleyin uyurken gelecek şiddetten emin oluşu", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi şart → soru (ayetler arası)")
D[98] = blok(98, "e-ve-emine ehlu'l-qurâ en ye'tiyehum be'sunâ duhan ve hum yel'abûn",
 "'e' + 've' + PERF 3MS I. bab + 'ehl' + belirli çoğul 'qarye' + 'en' + IMPF 3MS I. bab + 3MP + 'be's' + 1P + nekre 'duhâ' + 've' + 3MP + IMPF 3MP I. bab",
 "ölçüm edim soru, kip INTG 1; 1P 1 · 3MP 4 · 3MS 2; bab I. bab ×3",
 "Ölçüm INTG 1: 'e-ve-emine' (1. kelime; 'e'); 'e-ve-emine' (1.) kelimesindeki 've' CONJ; 'en' (4.) SUB; 've hum' (8.) kelimesindeki 've' CIRC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{aktör: adsız `karye` 3. sırada}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=9 (n z=-0,36); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:97 ن → 7:98 ن); ölçüm '{{harf 39 → harf3 38, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen; ölçüm esit2 7:97 (oran 0,8533, kademe BENZER).",
 "", cumle(say('say 7:98 1-7', "e-ve-emine ehlu'l-qurâ en ye'tiyehum be'sunâ duhan", True), say('dizi 7 98 1 6', "emine ehl qarye en etâ be's"))+' '+cumle(say('say 7:98 2-3', "ehlu'l-qurâ", True), say('say 7:98 2-4', "ehlu'l-qurâ en", True), say('say 7:98 2-5', "ehlu'l-qurâ en ye'tiyehum", True), say('say 7:98 3-4', "l-qurâ en", True), say('say 7:98 3-5', "l-qurâ en ye'tiyehum", True), say('say 7:98 3-6', "l-qurâ en ye'tiyehum be'sunâ", True), say('say 7:98 4-5', "en ye'tiyehum", True), say('say 7:98 4-6', "en ye'tiyehum be'sunâ", True), say('say 7:98 5-6', "ye'tiyehum be'sunâ", True), say('say 7:98 8-9', "ve hum yel'abûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'emine ehl qarye en etâ be's' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: 7:97 / 7:98 ('beyâten' / 'duhan'; 'nâ'imûn' / 'yel'abûn')",
 "'e' + 've' + PERF + izafet + belirli + 'en' + IMPF + izafet + nekre + 've' + zamir + IMPF", "soru; INTG ('e-ve-emine' 1. kelime)", "—", "1P 1 · 3MP 4 · 3MS 2, sahset ['1', '3'], iltifât 0",
 "aktör adsız 'l-qurâ' (3. kelime; ölçüm karye)", "kasaba halkının kuşluk vakti oynarken gelecek şiddetten emin oluşu", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi soru → soru (ayetler arası)")
D[99] = blok(99, "e-fe-eminû mekra'llâhi fe-lâ ye'menu mekra'llâhi illa'l-qavmu'l-xâsirûn",
 "'e' + 'fe' + PERF 3MP I. bab + 'mekr' + 'allâh' + 'fe' + 'lâ' + IMPF 3MS I. bab + 'mekr' + 'allâh' + 'illâ' + belirli 'qavm' + belirli çoğul etken ortaç 'xâsir'",
 "ölçüm edim soru, kip INTG 1 · NEG 1 · RES 1; 3MP 2 · 3MS 1; bab I. bab ×2",
 "Ölçüm INTG 1: 'e-fe-eminû' (1. kelime; 'e'); NEG 1: 'fe-lâ' (4. kelime; 'lâ'); RES 1: 'illâ' (8. kelime); ölçüm biçim HASR; 'e-fe-eminû' (1.) kelimesindeki 'fe' CONJ; 'fe-lâ' (4.) kelimesindeki 'fe' REM (okuma). ",
 "Allah lafzı 3. ve 7. sırada (ölçüm allah z=3,47); Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak allah, z=3,47); n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:98 ن → 7:99 ن); ölçüm '{{simetri \\[4, 2, 6, 1\\]}}' — satır aynen; ölçüm '{{harf 45 → harf3 43, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('mekra'llâhi' 3. / 'mekra'llâhi' 7. kelime); أمن ×2 ('e-fe-eminû' 1. / 'ye'menu' 5. kelime); مكر ×2 ('mekra'llâhi' 2. / 'mekra'llâhi' 6. kelime) (okuma). ",
 cumle(say('say 7:99 1-3', "e-fe-eminû mekra'llâhi", True), say('say 7:99 4-10', "fe-lâ ye'menu mekra'llâhi illa'l-qavmu'l-xâsirûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'e' + 'fe' + PERF + izafet + 'fe' + 'lâ' + IMPF + izafet + 'illâ' + belirli + belirli", "soru; INTG ('e-fe-eminû' 1. kelime), NEG ('fe-lâ' 4. kelime), RES ('illâ' 8. kelime)", "أله ×2, أمن ×2, مكر ×2", "3MP 2 · 3MS 1, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'ın tuzağından emin oluş sorusu; ziyana uğrayanlara özgü emin oluş", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi soru → soru (ayetler arası)")
D[100] = blok(100, "e-ve-lem yahdi li'llezîne yerisûne'l-arda min ba'di ehlihâ en lev neşâ'u esabnâhum bi-zunûbihim ve natba'u 'alâ qulûbihim fe-hum lâ yesma'ûn",
 "'e' + 've' + 'lem' + IMPF 3MS I. bab + 'li' + 'ellezî' + IMPF 3MP I. bab + belirli 'ard' + 'min' + 'ba'd' + 'ehl' + 3FS + 'en' + 'lev' + IMPF 1P I. bab + PERF 1P IV. bab + 3MP + 'bi' + çoğul 'zenb' + 3MP + 've' + IMPF 1P I. bab + ''alâ' + çoğul 'qalb' + 3MP + 'fe' + 3MP + 'lâ' + IMPF 3MP I. bab",
 "ölçüm edim soru, şart, kip COND 1 · INTG 1 · NEG 2; 1P 4 · 3FS 1 · 3MP 8 · 3MS 1; bab I. bab ×5 · IV. bab ×1",
 "Ölçüm COND 1: 'lev' (10. kelime); INTG 1: 'e-ve-lem' (1. kelime; 'e'); NEG 2: 'e-ve-lem' (1. kelime; 'lem'), 'lâ' (18. kelime); 'e-ve-lem' (1.) kelimesindeki 've' CONJ; 'en' (9.) SUB; 've natba'u' (14.) kelimesindeki 've' CONJ; 'fe-hum' (17.) kelimesindeki 'fe' REM (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=19 (n z=0,70); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:99 ن → 7:100 ن); ölçüm '{{simetri \\[3, 1, 15, 1\\]}}' — satır aynen; ölçüm '{{harf 80 → harf3 78, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "", cumle(say('say 7:100 1-8', "e-ve-lem yahdi li'llezîne yerisûne'l-arda min ba'di ehlihâ", True), say('say 7:100 9-13', "en lev neşâ'u esabnâhum bi-zunûbihim", True), say('say 7:100 14-16', "ve natba'u 'alâ qulûbihim", True), say('dizi 7 100 14 16', "tabe'a 'alâ qalb"), say('say 7:100 17-19', "fe-hum lâ yesma'ûn", True)),
 "Ölçüm xref yok; 10:74 (emsal olarak basıldı) lemma dizisiyle.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'e' + 've' + 'lem' + IMPF + 'li' + 'ellezî' + IMPF + belirli + 'min' + 'ba'd' + izafet + 'en' + 'lev' + IMPF + PERF + 'bi' + izafet + 've' + IMPF + ''alâ' + izafet + 'fe' + zamir + 'lâ' + IMPF", "soru, şart; COND ('lev' 10. kelime), INTG ('e-ve-lem' 1. kelime), NEG ('e-ve-lem' 1. kelime, 'lâ' 18. kelime)", "10:74 eşi", "1P 4 · 3FS 1 · 3MP 8 · 3MS 1, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "yeryüzünü miras alanlara yol gösterme sorusu; dilenirse günahlarla musibet; kalplerin mühürlenmesi ve işitmeyiş", "—",
 "şart → cevap (ayet içi; COND 'lev' 10. kelime: 'en lev neşâ'u' / 'esabnâhum' (12. kelime) — cevap lâmsız); şahıs geçişi yok (ayetler arası); edim geçişi soru → soru, şart (ayetler arası)", k="K1 'l-arda' (5. kelime).", b="B3 'qulûbihim' (16. kelime), 'yesma'ûn' (19. kelime).")
D[101] = blok(101, "tilke'l-qurâ nequssu 'aleyke min enbâ'ihâ ve le-qad câ'ethum rusuluhum bi'l-beyyinâti fe-mâ kânû li-yu'minû bi-mâ kezzebû min qablu kezâlike yatba'u'llâhu 'alâ qulûbi'l-kâfirîn",
 "'tilke' + belirli çoğul 'qarye' + IMPF 1P I. bab + ''alâ' + 2MS + 'min' + çoğul 'nebe'' + 3FS + 've' + 'le' + 'qad' + PERF 3FS I. bab + 3MP + çoğul 'rasûl' + 3MP + 'bi' + belirli çoğul 'beyyine' + 'fe' + 'mâ' + PERF 3MP I. bab + 'li' + IMPF 3MP IV. bab + 'bi' + 'mâ' + PERF 3MP II. bab + 'min' + 'qabl' + 'ke' + 'zâ' + IMPF 3MS I. bab + 'allâh' + ''alâ' + çoğul 'qalb' + belirli çoğul etken ortaç 'kâfir'",
 "ölçüm edim haber, kip CERT 1 · EMPH 1 · NEG 1; 1P 1 · 2MS 1 · 3FS 2 · 3MP 8 · 3MS 1; bab I. bab ×4 · II. bab ×1 · IV. bab ×1",
 "Ölçüm CERT 1: 've le-qad' (7. kelime; 'qad'); EMPH 1: 've le-qad' (7. kelime; 'le'); NEG 1: 'fe-mâ' (11. kelime; 'mâ'); 've le-qad' (7.) kelimesindeki 've' REM; 'fe-mâ' (11.) kelimesindeki 'fe' REM; 'li-yu'minû' (13.) PRP; 'tilke' (1.) ve 'kezâlike' (18.) DEM (okuma). ",
 "Allah lafzı 20. sırada (ölçüm allah z=0,34); Rab yok; esmâ yok (ölçüm); ölçüm '{{aktör: adsız `karye` 2. sırada}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=23 (n z=1,12); ölçüm '{{fâsıla " + _F[4] + " → ن, N sınıfı}}' — satır aynen (7:100 ن → 7:101 ن); ölçüm '{{simetri \\[3, 5, 14, 1\\]}}' — satır aynen; ölçüm '{{harf 106 → harf3 100, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "", cumle(say('say 7:101 3-6', "nequssu 'aleyke min enbâ'ihâ", True), say('say 7:101 7-10', "ve le-qad câ'ethum rusuluhum bi'l-beyyinâti", True), say('say 7:101 9-10', "rusuluhum bi'l-beyyinâti", True), say('dizi 7 101 8 13', "câ'e rasûl beyyine mâ kâne âmene")) + ' ' + cumle(say('say 7:101 11-17', "fe-mâ kânû li-yu'minû bi-mâ kezzebû min qablu", True), say('dizi 7 101 11 15', "mâ kâne âmene mâ kezzebe"), say('dizi 7 101 10 15', "beyyine mâ kâne âmene mâ kezzebe"), say('say 7:101 18-23', "kezâlike yatba'u'llâhu 'alâ qulûbi'l-kâfirîn", True)),
 "Ölçüm xref 10:13, 10:74 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'tilke' + belirli + IMPF + ''alâ' + 'min' + izafet + 've' + 'le' + 'qad' + PERF + izafet + 'bi' + belirli + 'fe' + 'mâ' + PERF + 'li' + IMPF + 'bi' + 'mâ' + PERF + 'min' + 'qabl' + 'ke' + 'zâ' + IMPF + lafız + ''alâ' + izafet + belirli", "haber; CERT ('ve le-qad' 7. kelime), EMPH ('ve le-qad' 7. kelime), NEG ('fe-mâ' 11. kelime)", "10:13 eşi, 10:74 eşi", "1P 1 · 2MS 1 · 3FS 2 · 3MP 8 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör adsız 'l-qurâ' (2. kelime; ölçüm karye)", "kasabaların haberlerinin anlatılışı; elçilerin apaçık delillerle gelişi; önce yalanlananın inanılmayışı; inkâr edenlerin kalplerinin mühürlenişi", "—",
 "muhatap 2MS (ayet içi, ''aleyke' 4. kelime — hitap); şahıs geçişi yok (ayetler arası); edim geçişi soru, şart → haber (ayetler arası)", b="B3 'qulûbi' (22. kelime).")
D[102] = blok(102, "ve mâ vecednâ li-ekserihim min 'ahdin ve in vecednâ ekserahum le-fâsiqîn",
 "'ve' + 'mâ' + PERF 1P I. bab + 'li' + 'ekser' + 3MP + 'min' + nekre ''ahd' + 've' + 'in' + PERF 1P I. bab + 'ekser' + 3MP + 'le' + çoğul etken ortaç 'fâsiq'",
 "ölçüm edim şart, kip COND 1 · EMPH 1 · NEG 1; 1P 4 · 3MP 2; bab I. bab ×2",
 "Ölçüm COND 1: 've in' (6. kelime; 'in'); EMPH 1: 'le-fâsiqîn' (9. kelime; 'le'); NEG 1: 've mâ' (1. kelime; 'mâ'); 've mâ' (1.) ve 've in' (6.) kelimelerindeki 've' REM (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=9 (n z=-0,36); ölçüm '{{fâsıla " + _F[5] + " → ن, N sınıfı}}' — satır aynen (7:101 ن → 7:102 ن); ölçüm '{{sayı işareti \\S+, \\S+}}' — satır aynen; ölçüm '{{simetri \\[4, 1, 6, 1\\]}}' — satır aynen; ölçüm '{{harf 42 → harf3 40, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) كثر ×2 ('li-ekserihim' 3. / 'ekserahum' 8. kelime); وجد ×2 ('vecednâ' 2. / 'vecednâ' 7. kelime) (okuma). ",
 cumle(say('say 7:102 1-5', "ve mâ vecednâ li-ekserihim min 'ahdin", True), say('say 7:102 6-9', "ve in vecednâ ekserahum le-fâsiqîn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'mâ' + PERF + 'li' + izafet + 'min' + nekre + 've' + 'in' + PERF + izafet + 'le' + çoğul", "şart; COND ('ve in' 6. kelime), EMPH ('le-fâsiqîn' 9. kelime), NEG ('ve mâ' 1. kelime)", "كثر ×2, وجد ×2", "1P 4 · 3MP 2, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "çoğunda ahde vefa bulunmayışı; çoğunun yoldan çıkmış bulunuşu", "—",
 "şart → cevap (ayet içi; COND 'in' 6. kelime: 've in vecednâ ekserahum' / 'le-fâsiqîn' (9. kelime) — cevap lâmı); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi haber → şart (ayetler arası); bölüm kapanışı")
out = ['# ── blok 7:97-102 (2026-11-29) ──', 'MEAL28 = {']
for n in range(97, 103):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M28 = {']
for n in range(97, 103):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL28); M.update(M28)']
open('/home/claude/yamalar/metin_7_97_102.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
