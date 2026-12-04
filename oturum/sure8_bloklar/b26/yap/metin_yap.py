# sûre 8 blok 26 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b26/say2.txt'
os.environ['OLC'] = '/home/claude/b26/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b26')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Hicret, cihad ve velâyet' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

T = {}
T[72] = ("'âmenû', 've hâcerû', 've câhedû' 3MP (adsız; gönderge 'llezîne' 2. kelime — 3., 4. ve 5. kelime); 'âvev', 've nasarû' 3MP (adsız; gönderge 've'llezîne' 11. kelime — 12. ve 13. kelime); 'âmenû', 'yuhâcirû', 'yuhâcirû', 'stensarûkum' 3MP (adsız; gönderge 've'llezîne' 18. kelime — 19., 21., 29. ve 31. kelime); muhatap 2MP (adsız; 'ta'melûne' — 44. kelime); 'bi-emvâlihim', 've enfusihim' 3MP eki (adsız; gönderge 'llezîne' 2. kelime — 6. ve 7. kelime); 'ba'duhum' 3MP eki (adsız; gönderge 'ulâ'ike' 14. kelime — 15. kelime); 'velâyetihim' 3MP eki (adsız; gönderge 've'llezîne' 18. kelime — 25. kelime); 've beynehum' 3MP eki (adsız; sayı uyumsuz, topluluk adı; gönderge 'qavmin' 38. kelime — 40. kelime); muhatap 2MP zamiri (adsız; 'lekum' — 23. kelime); muhatap 2MP eki (adsız; 'stensarûkum', 'fe-'aleykumu', 'beynekum' — 31., 34. ve 39. kelime)")
T[73] = ("'keferû' 3MP (adsız; gönderge 've'llezîne' 1. kelime — 2. kelime); muhatap 2MP (adsız; 'tef'alûhu' — 7. kelime); 'tekun' 3FS (fiil uyumu; 8. kelime — fail 9. kelime); 'ba'duhum' 3MP eki (adsız; gönderge 've'llezîne' 1. kelime — 3. kelime); 'tef'alûhu' 3MS eki (adsız; tartışmalı; gönderge 8:72 35. kelime — 7. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 71
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

TR72 = "inne'llezîne âmenû ve hâcerû ve câhedû bi-emvâlihim ve enfusihim fî sebîli'llâhi ve'llezîne âvev ve nasarû ulâ'ike ba'duhum evliyâ'u ba'din ve'llezîne âmenû ve lem yuhâcirû mâ lekum min velâyetihim min şey'in hattâ yuhâcirû ve ini'stensarûkum fi'd-dîni fe-'aleykumu'n-nasru illâ 'alâ qavmin beynekum ve beynehum mîsâqun ve'llâhu bi-mâ ta'melûne basîr"
TR73 = "ve'llezîne keferû ba'duhum evliyâ'u ba'din illâ tef'alûhu tekun fitnetun fi'l-ardi ve fesâdun kebîr"
D = {}
D[72] = blok(72, TR72,
 "'inne' + 'ellezî' + PERF 3MP IV. bab + 3MP + 've' + PERF 3MP III. bab + 3MP + 've' + PERF 3MP III. bab + 3MP + 'bi' + çoğul 'mâl' + 3MP + 've' + çoğul 'nefs' + 3MP + 'fî' + 'sebîl' + özel ad 'allâh' + 've' + 'ellezî' + PERF 3MP IV. bab + 3MP + 've' + PERF 3MP I. bab + 3MP + 'zâ' + 'ba'd' + 3MP + çoğul 'veliyy' + nekre 'ba'd' + 've' + 'ellezî' + PERF 3MP IV. bab + 3MP + 've' + 'lem' + IMPF 3MP III. bab + 3MP + 'mâ' + 'li' + 2MP + 'min' + 'velâye' + 3MP + 'min' + nekre 'şey'' + 'hattâ' + IMPF 3MP III. bab + 3MP + 've' + 'in' + PERF 3MP X. bab + 3MP + 2MP + 'fî' + belirli 'dîn' + 'fe' + ''alâ' + 2MP + belirli 'nasr' + 'illâ' + ''alâ' + nekre 'qavm' + 'beyn' + 2MP + 've' + 'beyn' + 3MP + nekre 'mîsâq' + 've' + özel ad 'allâh' + 'bi' + 'mâ' + IMPF 2MP I. bab + 2MP + nekre 'basîr'",
 "ölçüm edim şart, kip COND 1 · NEG 2; 2MP 6 · 3MP 23; bab I. bab ×2 · III. bab ×4 · IV. bab ×3 · X. bab ×1",
 "Ölçüm COND 1: 've ini' (30. kelime); NEG 2: 've lem' (20. kelime), 'mâ' (22. kelime); ölçüm biçim ISTISNA; 'inne' (1.) ACC; 'llezîne' (2.) REL; 've hâcerû' (4.), 've câhedû' (5.), 've enfusihim' (7.), 've nasarû' (13.), 've lem' (20.), 've beynehum' (40.) kelimelerindeki 've' CONJ; 'bi-emvâlihim' (6.) kelimesindeki 'bi' P; 'fî' (8.) P; 've'llezîne' (11.) kelimesindeki 've' CONJ ve 'llezîne' REL; 've'llezîne' (18.) kelimesindeki 've' CONJ ve 'llezîne' REL; 'lekum' (23.) kelimesindeki 'li' P; 'min' (24.) P; 'min' (26.) P; 'hattâ' (28.) P; 've ini' (30.) kelimesindeki 've' REM; 'fi'd-dîni' içindeki 'fî' (32.) P; 'fe-'aleykumu' (34.) kelimesindeki 'fe' RSLT ve ''alâ' P; 'illâ' (36.) EXP; ''alâ' (37.) P; 'beynekum' (39.) LOC; 've beynehum' (40.) kelimesindeki 'beyn' LOC; 've'llâhu' (42.) kelimesindeki 've' REM; 'bi-mâ' (43.) kelimesindeki 'bi' P ve 'mâ' REL (okuma). ",
 "Allah lafzı 10. ve 42. sırada (ölçüm allah z=0,36); Rab yok; ölçüm '{{esmâ وَلِيّ 16\\. sırada, ORTA konum, MÜHÜRSÜZ \\| بَصِير 45\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu); esma_el kaydı 'degil' — 'ba'duhum evliyâ'u ba'din', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenlerin velileri); esma_el kaydı 'ilahi' — 've'llâhu bi-mâ ta'melûne basîr', kural ''ve'llâhu X' kuralı → ilahi' (Allah) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak n, z=3,46); n=45 (n z=3,46); ölçüm '{{biçim ISTISNA}}' — satır aynen; ölçüm '{{fâsıla " + _F[0] + " → ر, R sınıfı}}' — satır aynen (8:71 م → 8:72 ر); ölçüm '{{simetri \\[7, 18, 26, 2\\]}}' — satır aynen; ölçüm '{{harf 224 → harf3 208, isaret 16}}' — satır aynen; ölçüm '{{dış düğüm 9}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhi' 10. / 'llâhu' 42. kelime); أمن ×2 ('âmenû' 3. / 'âmenû' 19. kelime); بعض ×2 ('ba'duhum' 15. / 'ba'din' 17. kelime); بين ×2 ('beynekum' 39. / 'beynehum' 40. kelime); نصر ×3 ('nasarû' 13. / 'stensarûkum' 31. / 'n-nasru' 35. kelime); هجر ×3 ('hâcerû' 4. / 'yuhâcirû' 21. / 'yuhâcirû' 29. kelime); ولي ×2 ('evliyâ'u' 16. / 'velâyetihim' 25. kelime) (okuma). ",
 cumle(say('say 8:72 1-45', TR72, True), say('say 8:72 1-10', "inne'llezîne âmenû ve hâcerû ve câhedû bi-emvâlihim ve enfusihim fî sebîli'llâhi", True), say('say 8:72 2-5', "llezîne âmenû ve hâcerû ve câhedû", True), say('dizi 8 72 2 5', "ellezî âmene hâcera câhede"), say('dizi 8 72 3 5', "âmene hâcera câhede"), say('say 8:72 5-10', "ve câhedû bi-emvâlihim ve enfusihim fî sebîli'llâhi", True), say('dizi 8 72 5 10', "câhede mâl nefs fî sebîl allâh"), say('say 8:72 6-10', "bi-emvâlihim ve enfusihim fî sebîli'llâhi", True), say('say 8:72 8-10', "fî sebîli'llâhi", True), say('dizi 8 72 8 10', "fî sebîl allâh"))
 + ' ' + cumle(say('say 8:72 8-14', "fî sebîli'llâhi ve'llezîne âvev ve nasarû ulâ'ike", True), say('dizi 8 72 8 14', "fî sebîl allâh ellezî âvâ nasara zâ"), say('say 8:72 11-13', "ve'llezîne âvev ve nasarû", True), say('say 8:72 14-17', "ulâ'ike ba'duhum evliyâ'u ba'din", True), say('say 8:72 15-17', "ba'duhum evliyâ'u ba'din", True), say('say 8:72 15-16', "ba'duhum evliyâ'u", True), say('say 8:72 16-17', "evliyâ'u ba'din", True), say('dizi 8 72 15 17', "ba'd veliyy ba'd"), say('say 8:72 18-21', "ve'llezîne âmenû ve lem yuhâcirû", True), say('say 8:72 22-29', "mâ lekum min velâyetihim min şey'in hattâ yuhâcirû", True))
 + ' ' + cumle(say('say 8:72 30-35', "ve ini'stensarûkum fi'd-dîni fe-'aleykumu'n-nasru", True), say('say 8:72 36-41', "illâ 'alâ qavmin beynekum ve beynehum mîsâqun", True), say('say 8:72 38-41', "qavmin beynekum ve beynehum mîsâqun", True), say('dizi 8 72 38 41', "qavm beyn beyn mîsâq"), say('say 8:72 42-45', "ve'llâhu bi-mâ ta'melûne basîr", True), say('dizi 8 72 42 45', "allâh mâ 'amile basîr"), say('say 8:72 42-44', "ve'llâhu bi-mâ ta'melûne", True), say('dizi 8 72 42 44', "allâh mâ 'amile")),
 "Ölçüm xref 9:20 (emsal olarak basıldı), 4:92 (emsal olarak basıldı), 49:15 (emsal olarak basıldı), okunmuş 6 ayet, henüz okunmamış 1 ayet (sûre içi 1).", "Ölçüm nakarat3 kalıpları: 'fî sebîl allâh _ âvâ nasara _' süzgeç GEÇER, 'allâh _ 'amile basîr' süzgeç GEÇER, 'allâh _ 'amile' süzgeç GEÇER, 'fî sebîl allâh' süzgeç GEÇER, 'âmene hâcera câhede' süzgeç GEÇMEZ, 'ba'd veliyy ba'd' süzgeç GEÇMEZ.", "ayet içi: 've hâcerû' / 've lem yuhâcirû' — ayetler arası: yok",
 "'inne' + 'ellezî' + PERF + 've' + PERF + 've' + PERF + 'bi' + izafet + 've' + izafet + 'fî' + izafet + lafız + 've' + 'ellezî' + PERF + 've' + PERF + 'zâ' + izafet + çoğul + nekre + 've' + 'ellezî' + PERF + 've' + 'lem' + IMPF + 'mâ' + 'li' + zamir + 'min' + izafet + 'min' + nekre + 'hattâ' + IMPF + 've' + 'in' + PERF + 'fî' + belirli + 'fe' + ''alâ' + belirli + 'illâ' + ''alâ' + nekre + izafet + 've' + izafet + nekre + 've' + lafız + 'bi' + 'mâ' + IMPF + nekre",
 "şart; COND ('ve ini' 30. kelime), NEG ('ve lem' 20. kelime, 'mâ' 22. kelime)", "9:20, 49:15, 4:92 eşi; أله ×2, أمن ×2, بعض ×2, بين ×2, نصر ×3, هجر ×3, ولي ×2", "2MP 6 · 3MP 23, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "iman edip hicret eden, mallarıyla ve canlarıyla Allah yolunda cihad edenler ile barındırıp yardım edenlerin kimi kiminin velisi oluşu; hicret etmeyenlerin velâyetinden hicret edinceye kadar bir şey olmayışı; din konusunda yardım isterlerse yardımın düşmesi, antlaşma bulunan kavme karşı olmaksızın; Allah'ın yapılanları görmesi", "—",
 "şart → cevap (ayet içi; COND 'in' 30. kelime: 'stensarûkum' / 'fe-'aleykumu' (34. kelime)); muhatap 2MP (ayet içi, 'lekum' 23. kelime); muhatap geçişi 2MS → 2MP (ayetler arası); şahıs geçişi yok (ayetler arası); edim geçişi şart → şart (ayetler arası); bölüm açılışı", b="B3 'basîr' (45. kelime).")
D[73] = blok(73, TR73,
 "'ve' + 'ellezî' + PERF 3MP I. bab + 3MP + 'ba'd' + 3MP + çoğul 'veliyy' + nekre 'ba'd' + 'in' + 'lâ' + IMPF 2MP I. bab + 2MP + 3MS + IMPF 3FS I. bab + nekre 'fitne' + 'fî' + belirli 'ard' + 've' + nekre 'fesâd' + nekre 'kebîr'",
 "ölçüm edim şart, kip COND 1 · NEG 1; 2MP 2 · 3FS 1 · 3MP 3 · 3MS 1; bab I. bab ×3",
 "Ölçüm COND 1: 'in' (6. kelime); NEG 1: 'lâ' (6. kelime; 'illâ' içinde); 've'llezîne' (1.) kelimesindeki 've' REM ve 'llezîne' REL; 'fi'l-ardi' içindeki 'fî' (10.) P; 've fesâdun' (12.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{esmâ وَلِيّ 4\\. sırada, ORTA konum, MÜHÜRSÜZ \\| كَبِير 13\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton celâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'ba'duhum evliyâ'u ba'din', kural 'esmâ adı esmâ dışı göndergeyle → degil' (inkâr edenlerin velileri); esma_el kaydı 'degil' — 've fesâdun kebîr', kural 'esmâ adı esmâ dışı göndergeyle → degil' (bozgunun sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=13 (n z=0,06); ölçüm '{{fâsıla " + _F[1] + " → ر, R sınıfı}}' — satır aynen (8:72 ر → 8:73 ر); ölçüm '{{harf 62 → harf3 57, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) بعض ×2 ('ba'duhum' 3. / 'ba'din' 5. kelime) (okuma). ",
 cumle(say('say 8:73 1-13', TR73, True), say('say 8:73 1-5', "ve'llezîne keferû ba'duhum evliyâ'u ba'din", True), say('say 8:73 3-5', "ba'duhum evliyâ'u ba'din", True), say('say 8:73 3-4', "ba'duhum evliyâ'u", True), say('say 8:73 4-5', "evliyâ'u ba'din", True), say('dizi 8 73 3 5', "ba'd veliyy ba'd"), say('say 8:73 6-13', "illâ tef'alûhu tekun fitnetun fi'l-ardi ve fesâdun kebîr", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'ba'd veliyy ba'd' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'ellezî' + PERF + izafet + çoğul + nekre + 'in' + 'lâ' + IMPF + IMPF + nekre + 'fî' + belirli + 've' + nekre + nekre",
 "şart; COND ('in' 6. kelime), NEG ('lâ' 6. kelime)", "بعض ×2", "2MP 2 · 3FS 1 · 3MP 3 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "inkâr edenlerin kimi kiminin velisi oluşu; bu yapılmazsa yeryüzünde fitne ve büyük bozgun olacağı", "—",
 "şart → cevap (ayet içi; COND 'in' 6. kelime: 'tef'alûhu' / 'tekun' (8. kelime)); muhatap 2MP (ayet içi, 'tef'alûhu' 7. kelime); şahıs geçişi yok (ayetler arası); edim geçişi şart → şart (ayetler arası)", k="K1 'l-ardi' (11. kelime).")
out = ['# ── blok 8:72-73 (2026-12-03) ──', 'MEAL26 = {']
for n in range(72, 74):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M26 = {']
for n in range(72, 74):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL26); M.update(M26)']
open('/home/claude/yamalar/metin_8_72_73.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
