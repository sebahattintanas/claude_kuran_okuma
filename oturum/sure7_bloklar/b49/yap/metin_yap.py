# sûre 7 blok 49 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b49/say2.txt'
os.environ['OLC'] = '/home/claude/b49/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b49')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'En güzel isimler; mühlet; saat' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t

_ES1 = _esc(re.search(r'esit2 → .*?kademe TAM · .*?kademe TAM', _OL[3]).group(0))

def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
ESM = "esma_kayit çıktısı 'mühür EVET' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor)"
T = {}
T[180] = ("muhatap 2MP (adsız; 'fe-d'ûhu', 've zerû' — 4. ve 6. kelime); 'fe-d'ûhu' 3MS eki (adsız; gönderge 'li'llâhi' 1. kelime — 4. kelime); 'bihâ' 3FS zamiri (adsız; gönderge 'l-esmâ'u' 2. kelime — 5. kelime); 'yulhidûne' 3MP (adsız; gönderge 'llezîne' 7. kelime, 8. kelime); 'esmâ'ihî' 3MS eki (adsız; gönderge 'li'llâhi' 1. kelime — 10. kelime); "
          "'se-yuczevne' 3MP faili (adsız; edilgen, 11. kelime; nâib fâil takdirli — gönderge 'llezîne' 7. kelime); 'kânû', 'ya'melûn' 3MP (adsız; gönderge 'llezîne' 7. kelime — 13. ve 14. kelime)")
T[181] = ("konuşan 1P (adsız; 'xalaqnâ' — 2. kelime); 'yehdûne', 'ya'dilûn' 3MP (adsız; tartışmalı; cins uyumsuz; gönderge 'ummetun' 3. kelime — 4. ve 7. kelime); 've bihî' 3MS zamiri (adsız; gönderge 'l-haqqi' 5. kelime — 6. kelime)")
T[182] = ("'kezzebû' 3MP (adsız; gönderge 'llezîne' 1. kelime, 2. kelime); konuşan 1P eki (adsız; 'bi-âyâtinâ' — 3. kelime); konuşan 1P (adsız; 'se-nestedricuhum' — 4. kelime); 'se-nestedricuhum' 3MP eki (adsız; gönderge 'llezîne' 1. kelime — 4. kelime); 'ya'lemûn' 3MP (adsız; gönderge 'llezîne' 1. kelime, 8. kelime)")
T[183] = ("konuşan 1S (adsız; 've umlî' — 1. kelime); 'lehum' 3MP zamiri (adsız; gönderge 7:182 1. kelime — 2. kelime); konuşan 1S eki (adsız; 'keydî' — 4. kelime)")
T[184] = ("'yetefekkerû' 3MP (adsız; gönderge 7:182 1. kelime, 2. kelime); 'bi-sâhibihim' 3MP eki (adsız; gönderge 7:182 1. kelime — 4. kelime); 'huve' 3MS zamiri (adsız; gönderge 'sâhibihim' 4. kelime — 8. kelime)")
T[185] = ("'yenzurû', 'yu'minûn' 3MP (adsız; gönderge 7:182 1. kelime — 2. ve 22. kelime); 'xalaqa' 3MS (fiil uyumu; 8. kelime — fail 9. kelime); ''asâ', 'yekûne' 3MS (adsız; umma fiili ve şe'n zamiri — 13. ve 15. kelime); 'qtarabe' 3MS (fiil uyumu; 17. kelime — fail 18. kelime); 'eceluhum' 3MP eki (adsız; gönderge 7:182 1. kelime — 18. kelime); 'ba'dehû' 3MS eki (adsız; tartışmalı; gönderge 'hadîsin' 20. kelime — 21. kelime)")
T[186] = ("'yudlili' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); 'lehû' 3MS zamiri (adsız; gönderge 'men' 1. kelime — 6. kelime); 've yezeruhum' 3MS (adsız; gönderge 'llâhu' 3. kelime, 7. kelime); 've yezeruhum', 'tuğyânihim' 3MP eki (adsız; tartışmalı; gönderge 'men' 1. kelime — 7. ve 9. kelime); 'ya'mehûn' 3MP (adsız; tartışmalı; gönderge 'men' 1. kelime, 10. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 179
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[180] = blok(180, "ve li'llâhi'l-esmâ'u'l-husnâ fe-d'ûhu bihâ ve zerû'llezîne yulhidûne fî esmâ'ihî se-yuczevne mâ kânû ya'melûn",
 "'ve' + 'li' + özel ad 'allâh' + belirli çoğul 'ism' + belirli 'husnâ' + 'fe' + IMPV 2MP I. bab + 2MP + 3MS + 'bi' + 3FS + 've' + IMPV 2MP I. bab + 2MP + 'ellezî' + IMPF 3MP IV. bab + 'fî' + çoğul 'ism' + 3MS + 'se' + IMPF 3MP I. bab edilgen + 'mâ' + PERF 3MP I. bab + IMPF 3MP I. bab",
 "ölçüm edim emir, kip FUT 1 · IMPV 2; 2MP 4 · 3FS 1 · 3MP 8 · 3MS 2; bab I. bab ×5 · IV. bab ×1",
 "Ölçüm FUT 1: 'se-yuczevne' (11. kelime; 'se'); IMPV 2: 'fe-d'ûhu' (4. kelime), 've zerû' (6. kelime); 've li'llâhi' (1.) kelimesindeki 've' REM; 'fe-d'ûhu' (4.) kelimesindeki 'fe' REM; 've zerû' (6.) kelimesindeki 've' CONJ; 'llezîne' (7.) REL; 'mâ' (12.) REL (okuma). ",
 "Allah lafzı 1. sırada (ölçüm allah z=0,90); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=14 (n z=0,17); ölçüm '{{EDİLGEN 1/6 fiil, pas z=0,62}}' — satır aynen; ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:179 ن → 7:180 ن); ölçüm '{{harf 73 → harf3 68, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) سمو ×2 ('l-esmâ'u' 2. / 'esmâ'ihî' 10. kelime) (okuma). ",
 cumle(say('say 7:180 1-3', "ve li'llâhi'l-esmâ'u'l-husnâ", True), say('say 7:180 4-5', "fe-d'ûhu bihâ", True), say('say 7:180 6-10', "ve zerû'llezîne yulhidûne fî esmâ'ihî", True), say('say 7:180 11-14', "se-yuczevne mâ kânû ya'melûn", True), say('say 7:180 12-14', "mâ kânû ya'melûn", True), say('dizi 7 180 12 14', "mâ kâne 'amile")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'mâ kâne 'amile' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'li' + özel ad + belirli + belirli + 'fe' + IMPV + 'bi' + zamir + 've' + IMPV + 'ellezî' + IMPF + 'fî' + izafet + 'se' + IMPF + 'mâ' + PERF + IMPF", "emir; FUT ('se' 11. kelime), IMPV ('fe-d'ûhu' 4., 've zerû' 6. kelime)", "سمو ×2", "2MP 4 · 3FS 1 · 3MP 8 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "en güzel isimlerin Allah'a aidiyeti ve onlarla dua emri; isimleri hakkında sapkınlık edenlerin bırakılması ve cezalandırılacakları", "—",
 "bölüm açılışı; muhatap 2MP (ayet içi, 'fe-d'ûhu' 4. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → emir (ayetler arası)")
D[181] = blok(181, "ve mimmen xalaqnâ ummetun yehdûne bi'l-haqqi ve bihî ya'dilûn",
 "'ve' + 'min' + 'men' + PERF 1P I. bab + 1P + nekre 'umme' + IMPF 3MP I. bab + 'bi' + belirli 'haqq' + 've' + 'bi' + 3MS + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 1P 2 · 3MP 4 · 3MS 1; bab I. bab ×3",
 "Ölçüm kip yok; 've mimmen' (1.) kelimesindeki 've' REM ve 'men' REL; 've bihî' (6.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=7 (n z=-0,58); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:180 ن → 7:181 ن); ölçüm '{{harf 33 → harf3 31, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:181 1-7', "ve mimmen xalaqnâ ummetun yehdûne bi'l-haqqi ve bihî ya'dilûn", True), say('say 7:181 3-7', "ummetun yehdûne bi'l-haqqi ve bihî ya'dilûn", True), say('dizi 7 181 3 7', "umme hedâ haqq _ 'adele")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'umme hedâ haqq _ 'adele' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'min' + 'men' + PERF + nekre + IMPF + 'bi' + belirli + 've' + 'bi' + zamir + IMPF", "haber; kip yok", "—", "1P 2 · 3MP 4 · 3MS 1, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "yaratılanlar arasında hakla ileten ve onunla adaletle davranan bir ümmetin varlığı", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi emir → haber (ayetler arası)", b="B2 'xalaqnâ' (2. kelime).")
D[182] = blok(182, "ve'llezîne kezzebû bi-âyâtinâ se-nestedricuhum min haysu lâ ya'lemûn",
 "'ve' + 'ellezî' + PERF 3MP II. bab + 'bi' + çoğul 'âye' + 1P + 'se' + IMPF 1P X. bab + 3MP + 'min' + 'haysu' + 'lâ' + IMPF 3MP I. bab",
 "ölçüm edim haber, kip FUT 1 · NEG 1; 1P 2 · 3MP 5; bab I. bab ×1 · II. bab ×1 · X. bab ×1",
 "Ölçüm FUT 1: 'se-nestedricuhum' (4. kelime; 'se'); NEG 1: 'lâ' (7. kelime); 've'llezîne' (1.) kelimesindeki 've' REM ve 'llezîne' REL; 'haysu' (6.) LOC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=8 (n z=-0,47); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:181 ن → 7:182 ن); ölçüm '{{harf 41 → harf3 40, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "",
 cumle(say('say 7:182 1-3', "ve'llezîne kezzebû bi-âyâtinâ", True), say('dizi 7 182 1 3', "ellezî kezzebe âye"), say('say 7:182 4-8', "se-nestedricuhum min haysu lâ ya'lemûn", True), say('dizi 7 182 4 8', "nestedricu min haysu lâ 'alime"), say('say 7:182 5-7', "min haysu lâ", True), say('dizi 7 182 5 7', "min haysu lâ")),
 "Ölçüm xref 68:44 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'ellezî kezzebe âye' süzgeç GEÇER, 'min haysu lâ' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'ellezî' + PERF + 'bi' + izafet + 'se' + IMPF + 'min' + 'haysu' + 'lâ' + IMPF", "haber; FUT ('se' 4. kelime), NEG ('lâ' 7. kelime)", "68:44 eşi", "1P 2 · 3MP 5, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "âyetleri yalanlayanların bilmedikleri yerden adım adım yaklaştırılışı", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[183] = blok(183, "ve umlî lehum inne keydî metîn",
 "'ve' + IMPF 1S IV. bab + 'li' + 3MP + 'inne' + 'keyd' + 1S + nekre 'metîn'",
 "ölçüm edim haber, kip yok; 1S 2 · 3MP 1; bab IV. bab ×1",
 "Ölçüm kip yok; 've umlî' (1.) kelimesindeki 've' CONJ; 'inne' (3.) ACC (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{esmâ مَتِين 5. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; " + ESM + "; esma_el kaydı 'degil' — 'inne keydî metîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (düzenin niteliği) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=5 (n z=-0,79); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:182 ن → 7:183 ن); ölçüm '{{" + _ES1 + "}}' — satır aynen (68:45 emsal olarak basıldı); ölçüm '{{harf 19 → harf3 18, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "",
 cumle(say('say 7:183 1-2', "ve umlî lehum", True), say('say 7:183 3-5', "inne keydî metîn", True), say('say 7:183 1-5', "ve umlî lehum inne keydî metîn", True), say('dizi 7 183 1 5', "emlâ _ inne keyd metîn")),
 "Ölçüm xref 68:45 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPF + 'li' + zamir + 'inne' + izafet + nekre", "haber; kip yok", "68:45 eşi", "1S 2 · 3MP 1, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "mühlet verilişi ve düzenin sağlamlığı", "—",
 "şahıs geçişi 3 → 1 (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[184] = blok(184, "e-ve-lem yetefekkerû mâ bi-sâhibihim min cinnetin in huve illâ nezîrun mubîn",
 "'e' + 've' + 'lem' + IMPF 3MP V. bab + 'mâ' + 'bi' + 'sâhib' + 3MP + 'min' + nekre 'cinne' + 'in' + 3MS + 'illâ' + nekre 'nezîr' + nekre etken ortaç 'mubîn'",
 "ölçüm edim soru, kip INTG 1 · NEG 3 · RES 1; 3MP 3 · 3MS 1; bab V. bab ×1",
 "Ölçüm INTG 1: 'e-ve-lem' (1. kelime; 'e'); NEG 3: 'e-ve-lem' (1. kelime; 'lem'), 'mâ' (3. kelime), 'in' (7. kelime); RES 1: 'illâ' (9. kelime); ölçüm biçim HASR; 'e-ve-lem' (1.) kelimesindeki 've' SUP (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{esmâ مُبِين 11. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; " + ESM + "; esma_el kaydı 'degil' — 'nezîrun mubîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (uyarıcının sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[4] + " → ن, N sınıfı}}' — satır aynen (7:183 ن → 7:184 ن); ölçüm '{{simetri \\[3, 1, 5, 1\\]}}' — satır aynen; ölçüm '{{harf 44 → harf3 40, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "",
 cumle(say('say 7:184 1-2', "e-ve-lem yetefekkerû", True), say('say 7:184 3-6', "mâ bi-sâhibihim min cinnetin", True), say('say 7:184 7-11', "in huve illâ nezîrun mubîn", True), say('dizi 7 184 7 11', "in _ illâ nezîr mubîn")),
 "Ölçüm xref okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'e' + 've' + 'lem' + IMPF + 'mâ' + 'bi' + izafet + 'min' + nekre + 'in' + zamir + 'illâ' + nekre + nekre", "soru; INTG ('e' 1. kelime), NEG ('lem' 1., 'mâ' 3., 'in' 7. kelime), RES ('illâ' 9. kelime)", "—", "3MP 3 · 3MS 1, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "düşünmeye çağrı; arkadaşlarında delilik olmayışı ve onun apaçık uyarıcılığı", "—",
 "şahıs geçişi 1 → 3 (ayetler arası); edim geçişi haber → soru (ayetler arası)")
D[185] = blok(185, "e-ve-lem yenzurû fî melekûti's-semâvâti ve'l-ardi ve mâ xalaqa'llâhu min şey'in ve en 'asâ en yekûne qadi'qtarabe eceluhum fe-bi-eyyi hadîsin ba'dehû yu'minûn",
 "'e' + 've' + 'lem' + IMPF 3MP I. bab + 'fî' + 'melekût' + belirli çoğul 'semâ'' + 've' + belirli 'ard' + 've' + 'mâ' + PERF 3MS I. bab + özel ad 'allâh' + 'min' + nekre 'şey'' + 've' + 'en' + PERF 3MS I. bab + 'en' + IMPF 3MS I. bab + 'qad' + PERF 3MS VIII. bab + 'ecel' + 3MP + 'fe' + 'bi' + 'eyy' + nekre 'hadîs' + 'ba'd' + 3MS + IMPF 3MP IV. bab",
 "ölçüm edim soru, kip CERT 1 · INTG 2 · NEG 1; 3MP 5 · 3MS 5; bab I. bab ×4 · IV. bab ×1 · VIII. bab ×1",
 "Ölçüm CERT 1: 'qadi' (16. kelime); INTG 2: 'e-ve-lem' (1. kelime; 'e'), 'fe-bi-eyyi' (19. kelime; 'eyy'); NEG 1: 'e-ve-lem' (1. kelime; 'lem'); 'e-ve-lem' (1.) kelimesindeki 've' SUP; 've'l-ardi' (6.), 've mâ' (7.) ve 've en' (12.) kelimelerindeki 've' CONJ; 'mâ' (7.) REL; 'en' (12.) ve 'en' (14.) SUB; 'fe-bi-eyyi' (19.) kelimesindeki 'fe' REM; 'ba'dehû' (21.) T (okuma). ",
 "Allah lafzı 9. sırada (ölçüm allah z=0,38); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=22 (n z=1,02); ölçüm '{{fâsıla " + _F[5] + " → ن, N sınıfı}}' — satır aynen (7:184 ن → 7:185 ن); ölçüm '{{simetri \\[3, 1, 10, 1\\]}}' — satır aynen; ölçüm '{{harf 91 → harf3 86, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 6}}' — satır aynen.",
 "",
 cumle(say('say 7:185 1-2', "e-ve-lem yenzurû", True), say('say 7:185 3-6', "fî melekûti's-semâvâti ve'l-ardi", True), say('say 7:185 7-11', "ve mâ xalaqa'llâhu min şey'in", True), say('say 7:185 12-18', "ve en 'asâ en yekûne qadi'qtarabe eceluhum", True), say('say 7:185 19-22', "fe-bi-eyyi hadîsin ba'dehû yu'minûn", True), say('dizi 7 185 19 22', "eyy hadîs ba'd âmene")),
 "Ölçüm xref 6:75 (basılmış), 77:50 (emsal olarak basıldı), okunmuş 4 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'e' + 've' + 'lem' + IMPF + 'fî' + izafet + belirli + 've' + belirli + 've' + 'mâ' + PERF + özel ad + 'min' + nekre + 've' + 'en' + PERF + 'en' + IMPF + 'qad' + PERF + izafet + 'fe' + 'bi' + 'eyy' + nekre + izafet + IMPF", "soru; CERT ('qadi' 16. kelime), INTG ('e' 1., 'eyy' 19. kelime), NEG ('lem' 1. kelime)", "77:50 eşi", "3MP 5 · 3MS 5, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "göklerin ve yerin hükümranlığına, yaratılanlara ve ecelin yakınlığına bakmaya çağrı; bundan sonra hangi söze inanacakları sorusu", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi soru → soru (ayetler arası)", k="K1 's-semâvâti' (5. kelime), 'l-ardi' (6. kelime); K2 'eceluhum' (18. kelime).", b="B2 'xalaqa' (8. kelime).")
D[186] = blok(186, "men yudlili'llâhu fe-lâ hâdiye lehû ve yezeruhum fî tuğyânihim ya'mehûn",
 "'men' + IMPF 3MS IV. bab + özel ad 'allâh' + 'fe' + 'lâ' + etken ortaç 'hâdî' + 'li' + 3MS + 've' + IMPF 3MS I. bab + 3MP + 'fî' + masdar 'tuğyân' + 3MP + IMPF 3MP I. bab",
 "ölçüm edim şart, kip COND 1 · NEG 1; 3MP 4 · 3MS 3; bab I. bab ×2 · IV. bab ×1",
 "Ölçüm COND 1: 'men' (1. kelime); NEG 1: 'fe-lâ' (4. kelime; 'lâ'); 'fe-lâ' (4.) kelimesindeki 'fe' RSLT; 've yezeruhum' (7.) kelimesindeki 've' REM (okuma). ",
 "Allah lafzı 3. sırada (ölçüm allah z=1,47); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[6] + " → ن, N sınıfı}}' — satır aynen (7:185 ن → 7:186 ن); ölçüm '{{harf 41 → harf3 39, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "",
 cumle(say('say 7:186 2-3', "yudlili'llâhu", True), say('say 7:186 4-6', "fe-lâ hâdiye lehû", True), say('say 7:186 7-10', "ve yezeruhum fî tuğyânihim ya'mehûn", True), say('dizi 7 186 7 10', "yezere fî tuğyân ya'mehu")),
 "Ölçüm xref 6:110 (basılmış).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'men' + IMPF + özel ad + 'fe' + 'lâ' + etken ortaç + 'li' + zamir + 've' + IMPF + 'fî' + izafet + IMPF", "şart; COND ('men' 1. kelime), NEG ('lâ' 4. kelime)", "—", "3MP 4 · 3MS 3, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'ın saptırdığına yol gösteren bulunmayışı; azgınlıkları içinde şaşkın dolaşır hâlde bırakılışları", "—",
 "şart → cevap (ayet içi; COND 'men' 1. kelime: 'yudlili' / 'fe-lâ' (4. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi soru → şart (ayetler arası)")
out = ['# ── blok 7:180-186 (2026-12-01) ──', 'MEAL49 = {']
for n in range(180, 187):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M49 = {']
for n in range(180, 187):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL49); M.update(M49)']
open('/home/claude/yamalar/metin_7_180_186.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
