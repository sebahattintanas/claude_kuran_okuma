# sûre 7 blok 37 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b37/say2.txt'
os.environ['OLC'] = '/home/claude/b37/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b37')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Denizi geçiş; Mûsâ'nın buluşması; levhalar' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol fail\+konusan\+muhatap\)', _OL[0]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[144] = ("'qâle' 3MS (adsız; gönderge 7:143 26. kelime, 1. kelime); ardındaki NOM münâdâ (1. kelime — fail 26. kelime 7:143'te); konuşan 1S (adsız; söz içi; 'stafeytuke', 'âteytuke' — 4. ve 11. kelime); konuşan 1S eki (adsız; söz içi; 'innî', 'bi-risâlâtî', 've bi-kelâmî' — 3., 7. ve 8. kelime); "
          "muhatap 2MS eki (adsız; söz içi; 'stafeytuke', 'âteytuke' — 4. ve 11. kelime); muhatap 2MS (adsız; söz içi; 'fe-xuz', 've kun' — 9. ve 12. kelime)")
T[145] = ("konuşan 1P (adsız; 've ketebnâ' — 1. kelime); 'lehû' 3MS eki (adsız; gönderge 7:144 2. kelime, 2. kelime); muhatap 2MS (adsız; 'fe-xuzhâ', 've'mur' — 12. ve 14. kelime); 'fe-xuzhâ', 'bi-ahsenihâ' 3FS eki (adsız; gönderge 'l-elvâhi' 4. kelime — 12. ve 17. kelime); "
          "muhatap 2MS eki (adsız; 'qavmeke' — 15. kelime); 'ye'xuzû' 3MP (adsız; gönderge 'qavmeke' 15. kelime, 16. kelime); konuşan 1S (adsız; 'se-urîkum' — 18. kelime); muhatap 2MP eki (adsız; 'se-urîkum' — 18. kelime)")
T[146] = ("konuşan 1S (adsız; 'se-asrifu' — 1. kelime); konuşan 1S eki (adsız; 'âyâtiye' — 3. kelime); 'yetekebberûne' 3MP (adsız; gönderge 'llezîne' 4. kelime, 5. kelime); 'yerev', 'yu'minû', 'yerev', 'yettexizûhu', 'yerev', 'yettexizûhu' 3MP (adsız; gönderge 'llezîne' 4. kelime — 11., 15., 18., 22., 25. ve 28. kelime); "
          "'bihâ' 3FS eki (adsız; gönderge 'âyetin' 13. kelime, 16. kelime); 'yettexizûhu', 'yettexizûhu' 3MS eki (adsız; gönderge 'sebîle' 19. ve 26. kelime — 22. ve 28. kelime); 'bi-ennehum' 3MP eki (adsız; gönderge 'llezîne' 4. kelime, 31. kelime); 'kezzebû', 've kânû' 3MP (adsız; gönderge 'llezîne' 4. kelime — 32. ve 34. kelime); "
          "konuşan 1P eki (adsız; 'bi-âyâtinâ' — 33. kelime); ''anhâ' 3FS eki (adsız; gönderge 'bi-âyâtinâ' 33. kelime, 35. kelime)")
T[147] = ("'kezzebû' 3MP (adsız; gönderge 'llezîne' 1. kelime, 2. kelime); konuşan 1P eki (adsız; 'bi-âyâtinâ' — 3. kelime); 'habitat' 3FS (fiil uyumu; 6. kelime — fail 7. kelime; cinsiyet farkı — kırık çoğul); 'a'mâluhum' 3MP eki (adsız; gönderge 'llezîne' 1. kelime, 7. kelime); "
          "'yuczevne' faili (adsız; edilgen, 9. kelime; nâib fâil zamir 3MP — gönderge 'llezîne' 1. kelime); 'kânû', 'ya'melûn' 3MP (adsız; gönderge 'llezîne' 1. kelime — 12. ve 13. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 143
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[144] = blok(144, "qâle yâ mûsâ innî'stafeytuke 'ale'n-nâsi bi-risâlâtî ve bi-kelâmî fe-xuz mâ âteytuke ve kun mine'ş-şâkirîn",
 "PERF 3MS I. bab + 'yâ' + özel ad 'mûsâ' + 'inne' + 1S + PERF 1S VIII. bab + 1S + 2MS + ''alâ' + belirli çoğul 'nâs' + 'bi' + 'risâle' + 1S + 've' + 'bi' + 'kelâm' + 1S + 'fe' + IMPV 2MS I. bab + 'mâ' + PERF 1S IV. bab + 1S + 2MS + 've' + IMPV 2MS I. bab + 'min' + belirli çoğul etken ortaç 'şâkir'",
 "ölçüm edim emir, nida, kip IMPV 2 · VOC 1; 1S 7 · 2MS 4 · 3MS 1; bab I. bab ×3 · IV. bab ×1 · VIII. bab ×1",
 "Ölçüm IMPV 2: 'fe-xuz' (9. kelime), 've kun' (12. kelime); VOC 1: 'yâ mûsâ' (2. kelime; 'yâ'); 'innî' (3.) ACC; 've bi-kelâmî' (8.) kelimesindeki 've' CONJ; 'fe-xuz' (9.) kelimesindeki 'fe' REM; 'mâ' (10.) REL; 've kun' (12.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{esmâ شاكِر 14. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esmâ adı 've kun mine'ş-şâkirîn' (14. kelime) — esma_el 'esmâ adı esmâ dışı göndergeyle → degil' (Mûsâ'ya emredilen nitelik) (okuma); ölçüm '{{" + _AK1 + "}}' — satır aynen. Ölçüm '{{yıldız yok}}' — satır aynen; n=14 (n z=0,17); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:143 ن → 7:144 ن); ölçüm '{{harf 61 → harf3 61, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:144 3-8', "innî'stafeytuke 'ale'n-nâsi bi-risâlâtî ve bi-kelâmî", True), say('say 7:144 5-6', "'ale'n-nâsi", True), say('say 7:144 9-11', "fe-xuz mâ âteytuke", True), say('dizi 7 144 9 11', "exaze mâ âtâ"), say('say 7:144 12-14', "ve kun mine'ş-şâkirîn", True), say('dizi 7 144 12 14', "kâne min şâkir"), say('say 7:144 13-14', "mine'ş-şâkirîn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıpları: 'exaze mâ âtâ' süzgeç GEÇMEZ, 'kâne min şâkir' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "PERF + 'yâ' + özel ad + 'inne' + PERF + ''alâ' + belirli + 'bi' + izafet + 've' + 'bi' + izafet + 'fe' + IMPV + 'mâ' + PERF + 've' + IMPV + 'min' + belirli", "emir, nida; IMPV ('fe-xuz' 9. kelime, 've kun' 12. kelime), VOC ('yâ mûsâ' 2. kelime)", "—", "1S 7 · 2MS 4 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (2. kelime; ölçüm rol fail+konusan+muhatap)", "Mûsâ'nın risalet ve sözle seçilişi; verileni alma ve şükredenlerden olma emri", "'yâ mûsâ innî'stafeytuke 'ale'n-nâsi bi-risâlâtî ve bi-kelâmî fe-xuz mâ âteytuke ve kun mine'ş-şâkirîn' (söz içi, 2-14. kelime)",
 "söz açılır (2. kelime); söz kapanır (14. kelime, ayet içi); muhatap 2MS (ayet içi, 'yâ mûsâ' 2. kelime — hitap); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi emir, şart → emir, nida (ayetler arası)", b="B1 'n-nâsi' (6. kelime).")
D[145] = blok(145, "ve ketebnâ lehû fi'l-elvâhi min kulli şey'in mev'izaten ve tafsîlen li-kulli şey'in fe-xuzhâ bi-quvvetin ve'mur qavmeke ye'xuzû bi-ahsenihâ se-urîkum dâra'l-fâsiqîn",
 "'ve' + PERF 1P I. bab + 1P + 'li' + 3MS + 'fî' + belirli çoğul 'levh' + 'min' + 'kull' + nekre 'şey'' + nekre 'mev'ize' + 've' + nekre masdar 'tafsîl' + 'li' + 'kull' + nekre 'şey'' + 'fe' + IMPV 2MS I. bab + 3FS + 'bi' + nekre 'quvve' + 've' + IMPV 2MS I. bab + 'qavm' + 2MS + IMPF 3MP I. bab + 'bi' + 'ahsen' + 3FS + 'se' + IMPF 1S IV. bab + 2MP + 'dâr' + belirli çoğul etken ortaç 'fâsiq'",
 "ölçüm edim emir, kip FUT 1 · IMPV 2; 1P 2 · 1S 1 · 2MP 1 · 2MS 3 · 3FS 2 · 3MP 2 · 3MS 1; bab I. bab ×4 · IV. bab ×1",
 "Ölçüm FUT 1: 'se-urîkum' (18. kelime; 'se'); IMPV 2: 'fe-xuzhâ' (12. kelime), 've'mur' (14. kelime); 've ketebnâ' (1.) kelimesindeki 've' REM; 've tafsîlen' (9.) kelimesindeki 've' CONJ; 'fe-xuzhâ' (12.) kelimesindeki 'fe' CONJ; 've'mur' (14.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=20 (n z=0,81); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:144 ن → 7:145 ن); ölçüm '{{simetri \\[3, 6, 10, 1\\]}}' — satır aynen; ölçüm '{{harf 98 → harf3 89, isaret 9}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أخذ ×2 ('fe-xuzhâ' 12. / 'ye'xuzû' 16. kelime); شيأ ×2 ('şey'in' 7. / 'şey'in' 11. kelime); كلل ×2 ('kulli' 6. / 'li-kulli' 10. kelime) (okuma). ",
 cumle(say('say 7:145 1-11', "ve ketebnâ lehû fi'l-elvâhi min kulli şey'in mev'izaten ve tafsîlen li-kulli şey'in", True), say('say 7:145 5-7', "min kulli şey'in", True), say('say 7:145 9-11', "ve tafsîlen li-kulli şey'in", True), say('say 7:145 10-11', "li-kulli şey'in", True))
 + ' ' + cumle(say('say 7:145 12-13', "fe-xuzhâ bi-quvvetin", True), say('say 7:145 14-15', "ve'mur qavmeke", True), say('say 7:145 16-17', "ye'xuzû bi-ahsenihâ", True), say('say 7:145 18-20', "se-urîkum dâra'l-fâsiqîn", True)),
 "Ölçüm xref 6:154 (basılmış), 12:111 (basılmış).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + 'li' + zamir + 'fî' + belirli + 'min' + izafet + nekre + nekre + 've' + nekre + 'li' + izafet + nekre + 'fe' + IMPV + 'bi' + nekre + 've' + IMPV + izafet + IMPF + 'bi' + izafet + 'se' + IMPF + izafet + belirli", "emir; FUT ('se-urîkum' 18. kelime), IMPV ('fe-xuzhâ' 12. kelime, 've'mur' 14. kelime)", "أخذ ×2, شيأ ×2, كلل ×2", "1P 2 · 1S 1 · 2MP 1 · 2MS 3 · 3FS 2 · 3MP 2 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "levhalara her şeyden öğüt ve açıklamanın yazılışı; levhaları kuvvetle alma ve kavme en güzeline tutunmayı emretme; fâsıkların yurdunun gösterileceği", "—",
 "muhatap 2MS (ayet içi, 'fe-xuzhâ' 12. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 've'mur' / 'se-urîkum'); şahıs sayısında toplam farkı (1. şahıs 3 · 2. şahıs 4 · 3. şahıs 5 — kelime başına 2 / 4 / 4; ölçüm baskın 2); şahıs geçişi 1 → 2 (ayetler arası); edim geçişi emir, nida → emir (ayetler arası)")
D[146] = blok(146, "se-asrifu 'an âyâtiye'llezîne yetekebberûne fi'l-ardi bi-ğayri'l-haqqi ve in yerev kulle âyetin lâ yu'minû bihâ ve in yerev sebîle'r-ruşdi lâ yettexizûhu sebîlen ve in yerev sebîle'l-ğayyi yettexizûhu sebîlen zâlike bi-ennehum kezzebû bi-âyâtinâ ve kânû 'anhâ ğâfilîn",
 "'se' + IMPF 1S I. bab + ''an' + çoğul 'âye' + 1S + 'ellezî' + IMPF 3MP V. bab + 'fî' + belirli 'ard' + 'bi' + 'ğayr' + belirli 'haqq' + 've' + 'in' + IMPF 3MP I. bab + 'kull' + nekre 'âye' + 'lâ' + IMPF 3MP IV. bab + 'bi' + 3FS + 've' + 'in' + IMPF 3MP I. bab + 'sebîl' + belirli 'ruşd' + 'lâ' + IMPF 3MP VIII. bab + 3MS + nekre 'sebîl' + 've' + 'in' + IMPF 3MP I. bab + 'sebîl' + belirli 'ğayy' + IMPF 3MP VIII. bab + 3MS + nekre 'sebîl' + 'zâ' + 'bi' + 'enne' + 3MP + PERF 3MP II. bab + 'bi' + çoğul 'âye' + 1P + 've' + PERF 3MP I. bab + ''an' + 3FS + çoğul etken ortaç 'ğâfil'",
 "ölçüm edim şart, kip COND 3 · FUT 1 · NEG 2; 1P 1 · 1S 2 · 3FS 2 · 3MP 19 · 3MS 2; bab I. bab ×5 · II. bab ×1 · IV. bab ×1 · V. bab ×1 · VIII. bab ×2",
 "Ölçüm COND 3: 've in' (10. kelime; 'in'), 've in' (17. kelime; 'in'), 've in' (24. kelime; 'in'); FUT 1: 'se-asrifu' (1. kelime; 'se'); NEG 2: 'lâ' (14. kelime), 'lâ' (21. kelime); 'llezîne' (4.) REL; 've in' (10.) kelimesindeki 've' REM; 've in' (17.) ve 've in' (24.) kelimelerindeki 've' CONJ; 'zâlike' (30.) DEM, DIST ve ADDR; 'bi-ennehum' (31.) kelimesindeki 'enne' ACC; 've kânû' (34.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak n, z=2,50); n=36 (n z=2,50); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:145 ن → 7:146 ن); ölçüm '{{simetri \\[6, 14, 21, 2\\]}}' — satır aynen; ölçüm '{{harf 163 → harf3 153, isaret 10}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm '{{İÇ düğüm 3}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أخذ ×2 ('yettexizûhu' 22. / 'yettexizûhu' 28. kelime); أيي ×3 ('âyâtiye' 3. / 'âyetin' 13. / 'bi-âyâtinâ' 33. kelime); رأي ×3 ('yerev' 11. / 'yerev' 18. / 'yerev' 25. kelime); سبل ×4 ('sebîle' 19. / 'sebîlen' 23. / 'sebîle' 26. / 'sebîlen' 29. kelime) (okuma). ",
 cumle(say('say 7:146 1-9', "se-asrifu 'an âyâtiye'llezîne yetekebberûne fi'l-ardi bi-ğayri'l-haqqi", True), say('say 7:146 6-9', "fi'l-ardi bi-ğayri'l-haqqi", True), say('say 7:146 10-16', "ve in yerev kulle âyetin lâ yu'minû bihâ", True), say('say 7:146 17-23', "ve in yerev sebîle'r-ruşdi lâ yettexizûhu sebîlen", True), say('say 7:146 17-18', "ve in yerev", True), say('say 7:146 24-29', "ve in yerev sebîle'l-ğayyi yettexizûhu sebîlen", True))
 + ' ' + cumle(say('say 7:146 30-36', "zâlike bi-ennehum kezzebû bi-âyâtinâ ve kânû 'anhâ ğâfilîn", True), say('say 7:146 31-36', "bi-ennehum kezzebû bi-âyâtinâ ve kânû 'anhâ ğâfilîn", True), say('dizi 7 146 31 36', "enne kezzebe âye kâne 'an ğâfil"), say('say 7:146 32-33', "kezzebû bi-âyâtinâ", True), say('say 7:146 32-33 --on', "kezzebû bi-âyâtinâ")),
 "Ölçüm xref 6:25 (basılmış), 7:64 (basılmış), 7:72 (basılmış), 7:136 (basılmış), 21:77 (basılmış).", "Ölçüm nakarat3 kalıbı: 'bi-enne kezzebe âye kâne 'an ğâfil' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'se' + IMPF + ''an' + izafet + 'ellezî' + IMPF + 'fî' + belirli + 'bi' + izafet + belirli + 've' + 'in' + IMPF + izafet + nekre + 'lâ' + IMPF + 'bi' + zamir + 've' + 'in' + IMPF + izafet + belirli + 'lâ' + IMPF + nekre + 've' + 'in' + IMPF + izafet + belirli + IMPF + nekre + 'zâ' + 'bi' + 'enne' + PERF + 'bi' + izafet + 've' + PERF + ''an' + çoğul", "şart; COND ('ve in' 10., 17. ve 24. kelime), FUT ('se-asrifu' 1. kelime), NEG ('lâ' 14. ve 21. kelime)", "30:16 eşi, أخذ ×2, أيي ×3, رأي ×3, سبل ×4", "1P 1 · 1S 2 · 3FS 2 · 3MP 19 · 3MS 2, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "haksız yere büyüklenenlerin âyetlerden çevrilişi; âyeti görüp inanmayışları, doğruluk yolunu bırakıp azgınlık yolunu tutuşları; sebebi yalanlama ve habersizlik", "—",
 "şart → cevap (ayet içi; COND 'in' 10. kelime: 'yerev kulle âyetin' / 'lâ yu'minû' (14. kelime)); şart → cevap (ayet içi; COND 'in' 17. kelime: 'yerev sebîle'r-ruşdi' / 'lâ yettexizûhu' (21. kelime)); şart → cevap (ayet içi; COND 'in' 24. kelime: 'yerev sebîle'l-ğayyi' / 'yettexizûhu' (28. kelime)); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir → şart (ayetler arası)", k="K1 'l-ardi' (7. kelime).")
D[147] = blok(147, "ve'llezîne kezzebû bi-âyâtinâ ve liqâ'i'l-âxirati habitat a'mâluhum hel yuczevne illâ mâ kânû ya'melûn",
 "'ve' + 'ellezî' + PERF 3MP II. bab + 'bi' + çoğul 'âye' + 1P + 've' + masdar 'liqâ'' + belirli 'âxir' + PERF 3FS I. bab + çoğul ''amel' + 3MP + 'hel' + IMPF 3MP I. bab edilgen + 'illâ' + 'mâ' + PERF 3MP I. bab + IMPF 3MP I. bab",
 "ölçüm edim soru, kip INTG 1 · RES 1; 1P 1 · 3FS 1 · 3MP 9; bab I. bab ×4 · II. bab ×1",
 "Ölçüm INTG 1: 'hel' (8. kelime); RES 1: 'illâ' (10. kelime); ölçüm biçim HASR; 've'llezîne' (1.) kelimesindeki 've' REM; 've liqâ'i' (4.) kelimesindeki 've' CONJ; 'mâ' (11.) REL (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{esmâ آخِر 5. sırada, ORTA konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esmâ adı 've liqâ'i'l-âxirati' (5. kelime) — esma_el 'esmâ adı esmâ dışı göndergeyle → degil' (âhiret günü) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=13 (n z=0,06); ölçüm '{{EDİLGEN 1/5 fiil, pas z=0,81}}' — satır aynen; ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:146 ن → 7:147 ن); ölçüm '{{harf 66 → harf3 63, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) عمل ×2 ('a'mâluhum' 7. / 'ya'melûn' 13. kelime) (okuma). ",
 cumle(say('say 7:147 1-7', "ve'llezîne kezzebû bi-âyâtinâ ve liqâ'i'l-âxirati habitat a'mâluhum", True), say('say 7:147 1-3', "ve'llezîne kezzebû bi-âyâtinâ", True), say('dizi 7 147 1 3', "ellezî kezzebe âye"), say('say 7:147 2-3', "kezzebû bi-âyâtinâ", True), say('dizi 7 147 2 5', "kezzebe âye liqâ' âxir"), say('say 7:147 6-7', "habitat a'mâluhum", True))
 + ' ' + cumle(say('say 7:147 8-13', "hel yuczevne illâ mâ kânû ya'melûn", True), say('say 7:147 11-13', "mâ kânû ya'melûn", True), say('dizi 7 147 11 13', "mâ kâne 'amile")),
 "Ölçüm xref 30:16 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıpları: 'mâ kâne 'amile' süzgeç GEÇER, 'ellezî kezzebe âye' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'ellezî' + PERF + 'bi' + izafet + 've' + masdar + belirli + PERF + izafet + 'hel' + IMPF + 'illâ' + 'mâ' + PERF + IMPF", "soru; INTG ('hel' 8. kelime), RES ('illâ' 10. kelime)", "30:16 eşi, عمل ×2", "1P 1 · 3FS 1 · 3MP 9, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "âyetleri ve âhirete kavuşmayı yalanlayanların işlerinin boşa çıkışı; işlediklerinin karşılığıyla cezalandırılışları", "—",
 "bölüm kapanışı; şahıs geçişi yok (ayetler arası); edim geçişi şart → soru (ayetler arası)")
out = ['# ── blok 7:144-147 (2026-11-30) ──', 'MEAL37 = {']
for n in range(144, 148):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M37 = {']
for n in range(144, 148):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL37); M.update(M37)']
open('/home/claude/yamalar/metin_7_144_147.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
