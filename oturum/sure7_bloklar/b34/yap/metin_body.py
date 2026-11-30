# sûre 7 blok 34 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b34/say2.txt'
os.environ['OLC'] = '/home/claude/b34/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b34')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Firavun kavmi; belalar; denizde boğulma' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol fail\+muhatap\) · adlı .*?rol mecrur\)', _OL[0]).group(0))
_AK4 = _esc(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol fail\)', _OL[3]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[134] = ("'veqa'a' 3MS (fiil uyumu; 2. kelime — fail 4. kelime); ''aleyhimu' 3MP eki (adsız; gönderge 7:130 3. kelime, 3. kelime); 'qâlû' 3MP (adsız; gönderge 7:130 3. kelime, 5. kelime); muhatap 2MS (adsız; söz içi; 'ud'u', 'keşefte' — 7. ve 14. kelime); konuşan 1P eki (adsız; söz içi; 'lenâ', ''annâ' — 8. ve 15. kelime); "
          "muhatap 2MS eki (adsız; söz içi; 'rabbeke', ''indeke', 'leke', 'ma'ake' — 9., 12., 18. ve 20. kelime); ''ahide' 3MS (adsız; söz içi; gönderge 'rabbeke' 9. kelime, 11. kelime); konuşan 1P (adsız; söz içi; 'le-nu'minenne', 've le-nursilenne' — 17. ve 19. kelime)")
T[135] = ("konuşan 1P (adsız; 'keşefnâ' — 2. kelime); ''anhumu' 3MP eki (adsız; gönderge 7:130 3. kelime, 3. kelime); 'hum' 3MP zamiri (adsız; gönderge 7:130 3. kelime — 7. ve 10. kelime); 'bâliğûhu' 3MS eki (adsız; gönderge 'ecelin' 6. kelime, 8. kelime); 'yenkusûn' 3MP (adsız; gönderge 7:130 3. kelime, 11. kelime)")
T[136] = ("konuşan 1P (adsız; 'fe'ntaqamnâ', 'fe-ağraqnâhum' — 1. ve 3. kelime); 'minhum', 'fe-ağraqnâhum', 'bi-ennehum' 3MP eki (adsız; gönderge 7:130 3. kelime — 2., 3. ve 6. kelime); 'kezzebû', 've kânû' 3MP (adsız; gönderge 7:130 3. kelime — 7. ve 9. kelime); konuşan 1P eki (adsız; 'bi-âyâtinâ' — 8. kelime); ''anhâ' 3FS eki (adsız; gönderge 'bi-âyâtinâ' 8. kelime, 10. kelime)")
T[137] = ("konuşan 1P (adsız; 've evrasnâ', 'bâraknâ', 've dammarnâ' — 1., 10. ve 21. kelime); 'kânû' 3MP (adsız; gönderge 'l-qavme' 2. kelime, 4. kelime); 'yustad'afûne' 3MP (adsız; edilgen, naib-i faili zamir; gönderge 'l-qavme' 2. kelime, 5. kelime); 've meğâribehâ', 'fîhâ' 3FS eki (adsız; gönderge 'l-ardi' 7. kelime — 8. ve 11. kelime); "
          "'ve temmet' 3FS (fiil uyumu; 12. kelime — fail 13. kelime); muhatap 2MS eki (adsız; 'rabbike' — 14. kelime); 'saberû' 3MP (adsız; gönderge 'benî' 17. kelime, 20. kelime); 'kâne' 3MS (fiil uyumu; 23. kelime — fail 25. kelime); 'yasna'u' 3MS (fiil uyumu; 24. kelime — fail 25. kelime); 've qavmuhû' 3MS eki (adsız; gönderge 'fir'avnu' 25. kelime, 26. kelime); "
          "'kânû', 'ya'rişûn' 3MP (adsız; gönderge 've qavmuhû' 26. kelime — 28. ve 29. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 133
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[134] = blok(134, "ve lemmâ veqa'a 'aleyhimu'r-riczu qâlû yâ mûsâ ud'u lenâ rabbeke bi-mâ 'ahide 'indeke le-in keşefte 'annâ'r-ricze le-nu'minenne leke ve le-nursilenne ma'ake benî isrâ'îl",
 "'ve' + 'lemmâ' + PERF 3MS I. bab + ''alâ' + 3MP + belirli 'ricz' + PERF 3MP I. bab + 'yâ' + özel ad 'mûsâ' + IMPV 2MS I. bab + 'li' + 1P + 'rabb' + 2MS + 'bi' + 'mâ' + PERF 3MS I. bab + ''ind' + 2MS + 'le' + 'in' + PERF 2MS I. bab + ''an' + 1P + belirli 'ricz' + 'le' + IMPF 1P IV. bab + 'n' + 'li' + 2MS + 've' + 'le' + IMPF 1P IV. bab + 'n' + 'ma'a' + 2MS + çoğul 'bunayy' + özel ad 'isrâ'îl'",
 "ölçüm edim emir, nida, şart, kip COND 1 · EMPH 5 · IMPV 1 · VOC 1; 1P 4 · 2MS 7 · 3MP 3 · 3MS 2; bab I. bab ×5 · IV. bab ×2",
 "Ölçüm COND 1: 'le-in' (13. kelime; 'in'); EMPH 5: 'le-in' (13. kelime; 'le'), 'le-nu'minenne' (17. kelime; 'le' ve 'n'), 've le-nursilenne' (19. kelime; 'le' ve 'n'); IMPV 1: 'ud'u' (7. kelime); VOC 1: 'yâ mûsâ' (6. kelime; 'yâ'); 've lemmâ' (1.) kelimesindeki 've' REM; 've lemmâ' (1.) kelimesindeki 'lemmâ' T; 'bi-mâ' (10.) kelimesindeki 'mâ' SUB; ''indeke' (12.) LOC; 've le-nursilenne' (19.) kelimesindeki 've' CONJ; 'ma'ake' (20.) LOC (okuma). ",
 "Allah lafzı yok; Rab 9. sırada (ölçüm rab z=0,65); esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak n, z=1,02; kafiye kırığı); n=22 (n z=1,02); ölçüm '{{fâsıla " + _F[0] + " → ل, ل sınıfı — KAFİYE KIRILMASI}}' — satır aynen (7:133 ن → 7:134 ل); ölçüm '{{simetri \\[6, 1, 13, 2\\]}}' — satır aynen; ölçüm '{{harf 90 → harf3 88, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 5}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) رجز ×2 ('r-riczu' 4. / 'r-ricze' 16. kelime) (okuma). ",
 cumle(say('say 7:134 1-4', "ve lemmâ veqa'a 'aleyhimu'r-riczu", True), say('say 7:134 7-12', "ud'u lenâ rabbeke bi-mâ 'ahide 'indeke", True), say('dizi 7 134 7 12', "de'â _ rabb mâ 'ahide 'inde"), say('say 7:134 7-10', "ud'u lenâ rabbeke bi-mâ", True), say('say 7:134 7-9', "ud'u lenâ rabbeke", True), say('dizi 7 134 7 9', "de'â _ rabb"))
 + ' ' + cumle(say('say 7:134 13-16', "le-in keşefte 'annâ'r-ricze", True), say('say 7:134 17-18', "le-nu'minenne leke", True), say('say 7:134 19-22', "ve le-nursilenne ma'ake benî isrâ'îl", True), say('say 7:134 21-22', "benî isrâ'îl", True)),
 "Ölçüm xref 2:68 (emsal olarak basıldı), 2:69 (emsal olarak basıldı), 2:70 (emsal olarak basıldı), 43:49 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lemmâ' + PERF + ''alâ' + belirli + PERF + 'yâ' + özel ad + IMPV + 'li' + izafet + 'bi' + 'mâ' + PERF + ''ind' + 'le' + 'in' + PERF + ''an' + belirli + 'le' + IMPF + 'n' + 'li' + 've' + 'le' + IMPF + 'n' + 'ma'a' + izafet + özel ad", "emir, nida, şart; IMPV ('ud'u' 7. kelime), VOC ('yâ mûsâ' 6. kelime), COND ('le-in' 13. kelime), EMPH ('le-in' 13. kelime, 'le-nu'minenne' 17. kelime, 've le-nursilenne' 19. kelime)", "43:49 eşi, 2:68 eşi, 2:69 eşi, 2:70 eşi, رجز ×2", "1P 4 · 2MS 7 · 3MP 3 · 3MS 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (6. kelime; ölçüm rol fail+muhatap), 'isrâ'îl' (22. kelime; ölçüm rol mecrur)", "bela düşünce Mûsâ'dan dua isteme; belanın kaldırılması karşılığında iman ve İsrâiloğullarını gönderme sözü", "'yâ mûsâ ud'u lenâ rabbeke bi-mâ 'ahide 'indeke le-in keşefte 'annâ'r-ricze le-nu'minenne leke ve le-nursilenne ma'ake benî isrâ'îl' (söz içi, 6-22. kelime)",
 "söz açılır (6. kelime); söz kapanır (22. kelime, ayet içi); muhatap 2MS (ayet içi, 'yâ mûsâ' 6. kelime — hitap); şart → cevap (ayet içi; COND 'in' 13. kelime: 'keşefte 'annâ'r-ricze' / 'le-nu'minenne' (17. kelime) — cevap yemin lâmı); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → emir, nida, şart (ayetler arası)")
D[135] = blok(135, "fe-lemmâ keşefnâ 'anhumu'r-ricze ilâ ecelin hum bâliğûhu izâ hum yenkusûn",
 "'fe' + 'lemmâ' + PERF 1P I. bab + 1P + ''an' + 3MP + belirli 'ricz' + 'ilâ' + nekre 'ecel' + 3MP + çoğul etken ortaç 'bâliğ' + 3MS + 'izâ' + 3MP + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 1P 2 · 3MP 5 · 3MS 1; bab I. bab ×2",
 "'fe-lemmâ' (1.) kelimesindeki 'fe' CONJ; 'fe-lemmâ' (1.) kelimesindeki 'lemmâ' T; 'izâ' (9.) SUR (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:134 ل → 7:135 ن); ölçüm '{{simetri \\[3, 1, 5, 1\\]}}' — satır aynen; ölçüm '{{harf 42 → harf3 42, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "", cumle(say('say 7:135 1-8', "fe-lemmâ keşefnâ 'anhumu'r-ricze ilâ ecelin hum bâliğûhu", True), say('say 7:135 9-11', "izâ hum yenkusûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + 'lemmâ' + PERF + ''an' + belirli + 'ilâ' + nekre + zamir + çoğul + 'izâ' + zamir + IMPF", "haber; kip yok", "—", "1P 2 · 3MP 5 · 3MS 1, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "belanın belirli bir süreye kadar kaldırılışı; verilen sözün bozuluşu", "—",
 "söz kapanışı gerekçesi (7:134 22. kelimede kapanan söz; 'fe-lemmâ' 1. kelime morph CONJ — anlatıya dönüş, 1P anlatıcı); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, nida, şart → haber (ayetler arası)", k="K2 'ecelin' (6. kelime).")
D[136] = blok(136, "fe'ntaqamnâ minhum fe-ağraqnâhum fi'l-yemmi bi-ennehum kezzebû bi-âyâtinâ ve kânû 'anhâ ğâfilîn",
 "'fe' + PERF 1P VIII. bab + 1P + 'min' + 3MP + 'fe' + PERF 1P IV. bab + 1P + 3MP + 'fî' + belirli 'yemm' + 'bi' + 'enne' + 3MP + PERF 3MP II. bab + 'bi' + çoğul 'âye' + 1P + 've' + PERF 3MP I. bab + ''an' + 3FS + çoğul etken ortaç 'ğâfil'",
 "ölçüm edim haber, kip yok; 1P 5 · 3FS 1 · 3MP 7; bab I. bab ×1 · II. bab ×1 · IV. bab ×1 · VIII. bab ×1",
 "'fe'ntaqamnâ' (1.) kelimesindeki 'fe' CAUS; 'fe-ağraqnâhum' (3.) kelimesindeki 'fe' CONJ; 'bi-ennehum' (6.) kelimesindeki 'enne' ACC; 've kânû' (9.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:135 ن → 7:136 ن); ölçüm '{{harf 60 → harf3 58, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{İÇ düğüm 3}}' — satır aynen.",
 "", cumle(say('say 7:136 1-2', "fe'ntaqamnâ minhum", True), say('say 7:136 3-5', "fe-ağraqnâhum fi'l-yemmi", True), say('say 7:136 6-11', "bi-ennehum kezzebû bi-âyâtinâ ve kânû 'anhâ ğâfilîn", True), say('dizi 7 136 6 11', "enne kezzebe âye kâne 'an ğâfil")),
 "Ölçüm xref 7:64 (basılmış), 7:72 (basılmış), 21:77 (basılmış), okunmamış 1 ayet (sûre içi 1).", "Ölçüm nakarat3 kalıbı: 'bi-enne kezzebe âye kâne 'an ğâfil' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + PERF + 'min' + 'fe' + PERF + 'fî' + belirli + 'bi' + 'enne' + PERF + 'bi' + izafet + 've' + PERF + ''an' + çoğul", "haber; kip yok", "—", "1P 5 · 3FS 1 · 3MP 7, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "âyetleri yalanlayıp onlardan habersiz kalanlardan öç alınışı; denize gömülüş", "—",
 "cevap edatı kapsam dışı (morph CAUS 'fe'ntaqamnâ' 1. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[137] = blok(137, "ve evrasnâ'l-qavme'llezîne kânû yustad'afûne meşâriqa'l-ardi ve meğâribehâ'lletî bâraknâ fîhâ ve temmet kelimetu rabbike'l-husnâ 'alâ benî isrâ'île bi-mâ saberû ve dammarnâ mâ kâne yasna'u fir'avnu ve qavmuhû ve mâ kânû ya'rişûn",
 "'ve' + PERF 1P IV. bab + 1P + belirli 'qavm' + 'ellezî' + PERF 3MP I. bab + IMPF 3MP X. bab edilgen + çoğul 'meşriq' + belirli 'ard' + 've' + çoğul 'mağrib' + 3FS + 'ellezî' + PERF 1P III. bab + 1P + 'fî' + 3FS + 've' + PERF 3FS I. bab + 'kelime' + 'rabb' + 2MS + belirli 'husnâ' + ''alâ' + çoğul 'bunayy' + özel ad 'isrâ'îl' + 'bi' + 'mâ' + PERF 3MP I. bab + 've' + PERF 1P II. bab + 1P + 'mâ' + PERF 3MS I. bab + IMPF 3MS I. bab + özel ad 'fir'avn' + 've' + 'qavm' + 3MS + 've' + 'mâ' + PERF 3MP I. bab + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 1P 6 · 2MS 1 · 3FS 3 · 3MP 10 · 3MS 3; bab I. bab ×7 · II. bab ×1 · III. bab ×1 · IV. bab ×1 · X. bab ×1",
 "'ve evrasnâ' (1.) kelimesindeki 've' CONJ; 'llezîne' (3.) REL; 've meğâribehâ' (8.) kelimesindeki 've' CONJ; 'lletî' (9.) REL; 've temmet' (12.) kelimesindeki 've' CONJ; 'bi-mâ' (19.) kelimesindeki 'mâ' SUB; 've dammarnâ' (21.) kelimesindeki 've' CONJ; 'mâ' (22.) REL; 've qavmuhû' (26.) kelimesindeki 've' CONJ; 've mâ' (27.) kelimesindeki 've' CONJ; 've mâ' (27.) kelimesindeki 'mâ' REL (okuma). ",
 "Allah lafzı yok; Rab 14. sırada (ölçüm rab z=0,41); esmâ yok (ölçüm); ölçüm '{{" + _AK4 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak n, z=1,76); n=29 (n z=1,76); ölçüm '{{EDİLGEN 1/11 fiil, pas z=0,19}}' — satır aynen; ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:136 ن → 7:137 ن); ölçüm '{{simetri \\[4, 2, 26, 1\\]}}' — satır aynen; ölçüm '{{harf 141 → harf3 135, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) قوم ×2 ('l-qavme' 2. / 've qavmuhû' 26. kelime); كون ×3 ('kânû' 4. / 'kâne' 23. / 'kânû' 28. kelime) (okuma). ",
 cumle(say('say 7:137 1-11', "ve evrasnâ'l-qavme'llezîne kânû yustad'afûne meşâriqa'l-ardi ve meğâribehâ'lletî bâraknâ fîhâ", True), say('say 7:137 12-20', "ve temmet kelimetu rabbike'l-husnâ 'alâ benî isrâ'île bi-mâ saberû", True), say('say 7:137 17-18', "benî isrâ'île", True))
 + ' ' + cumle(say('say 7:137 21-29', "ve dammarnâ mâ kâne yasna'u fir'avnu ve qavmuhû ve mâ kânû ya'rişûn", True)),
 "Ölçüm xref 6:115 (basılmış), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + belirli + 'ellezî' + PERF + IMPF + izafet + belirli + 've' + izafet + 'ellezî' + PERF + 'fî' + 've' + PERF + izafet + izafet + belirli + ''alâ' + izafet + özel ad + 'bi' + 'mâ' + PERF + 've' + PERF + 'mâ' + PERF + IMPF + özel ad + 've' + izafet + 've' + 'mâ' + PERF + IMPF", "haber; kip yok", "قوم ×2, كون ×3", "1P 6 · 2MS 1 · 3FS 3 · 3MP 10 · 3MS 3, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'isrâ'île' (18. kelime; ölçüm rol mecrur), 'fir'avnu' (25. kelime; ölçüm rol fail)", "zayıf sayılan kavme yerin doğularının ve batılarının miras kılınışı; Rabbin güzel sözünün tamamlanışı; Firavun'un yaptıklarının yerle bir edilişi", "—",
 "muhatap 2MS (ayet içi, 'rabbike' 14. kelime — hitap); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası); bölüm kapanışı", k="K1 'l-ardi' (7. kelime).")
out = ['# ── blok 7:134-137 (2026-11-30) ──', 'MEAL34 = {']
for n in range(134, 138):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M34 = {']
for n in range(134, 138):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL34); M.update(M34)']
open('/home/claude/yamalar/metin_7_134_137.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
