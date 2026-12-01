# sûre 7 blok 41 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b41/say2.txt'
os.environ['OLC'] = '/home/claude/b41/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b41')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Ümmî elçi; on iki oymak' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol mecrur\)', _OL[0]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[157] = ("'yettebi'ûne' 3MP (adsız; gönderge 'llezîne' 1. kelime, 2. kelime); 'yecidûnehû' 3MP (adsız; gönderge 'llezîne' 1. kelime, 7. kelime); 'yecidûnehû' 3MS eki (adsız; gönderge 'r-rasûle' 3. kelime, 7. kelime); ''indehum' 3MP eki (adsız; gönderge 'llezîne' 1. kelime, 9. kelime); "
          "'ye'muruhum', 've yenhâhum', 've yuhillu', 've yuharrimu', 've yeda'u' 3MS (adsız; gönderge 'r-rasûle' 3. kelime — 13., 15., 18., 21. ve 24. kelime); 'ye'muruhum', 've yenhâhum', 'lehumu', ''aleyhimu', ''anhum', 'israhum', ''aleyhim' 3MP eki (adsız; gönderge 'llezîne' 1. kelime — 13., 15., 19., 22., 25., 26. ve 30. kelime); 'kânet' 3FS (adsız; gönderge 've'l-ağlâle' 27. kelime, 29. kelime); "
          "'âmenû', 've 'azzerûhu', 've nasarûhu', 've'ttebe'u' 3MP (adsız; gönderge 'llezîne' 31. kelime — 32., 34., 35. ve 36. kelime); 'bihî', 've 'azzerûhu', 've nasarûhu' 3MS eki (adsız; gönderge 'r-rasûle' 3. kelime — 33., 34. ve 35. kelime); 'unzile' 3MS faili (adsız; edilgen, 39. kelime; nâib fâil 'llezî' 38. kelime — gönderge 'n-nûra' 37. kelime); 'ma'ahû' 3MS eki (adsız; gönderge 'r-rasûle' 3. kelime, 40. kelime); 'hum' 3MP zamiri (adsız; gönderge 'llezîne' 31. kelime, 42. kelime)")
T[158] = ("muhatap 2MS (adsız; 'qul' — 1. kelime); konuşan 1S eki (adsız; söz içi; 'innî' — 4. kelime); muhatap 2MP eki (adsız; söz içi; 'ileykum', 'le'allekum' — 7. ve 30. kelime); 'lehû' 3MS eki (adsız; söz içi; gönderge lafız 6. kelime, 10. kelime); 'huve' 3MS zamiri (adsız; söz içi; gönderge lafız 6. kelime, 17. kelime); 'yuhyî', 've yumîtu' 3MS (adsız; söz içi; gönderge lafız 6. kelime — 18. ve 19. kelime); "
          "muhatap 2MP (adsız; söz içi; 'fe-âminû', 've'ttebi'ûhu', 'tehtedûn' — 20., 29. ve 31. kelime); 've rasûlihi', 've kelimâtihî' 3MS eki (adsız; söz içi; gönderge lafız 21. ve 27. kelime — 22. ve 28. kelime); 'yu'minu' 3MS (adsız; söz içi; gönderge 'llezî' 25. kelime, 26. kelime); 've'ttebi'ûhu' 3MS eki (adsız; söz içi; gönderge 've rasûlihi' 22. kelime, 29. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 156
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[157] = blok(157, "ellezîne yettebi'ûne'r-rasûle'n-nebiyye'l-ummiyye'llezî yecidûnehû mektûben 'indehum fi't-tevrâti ve'l-incîli ye'muruhum bi'l-ma'rûfi ve yenhâhum 'ani'l-munkeri ve yuhillu lehumu't-tayyibâti ve yuharrimu 'aleyhimu'l-xabâ'ise ve yeda'u 'anhum israhum ve'l-ağlâle'lletî kânet 'aleyhim fe'llezîne âmenû bihî ve 'azzerûhu ve nasarûhu ve'ttebe'u'n-nûra'llezî unzile ma'ahû ulâ'ike humu'l-muflihûn",
 "'llezî' + IMPF 3MP VIII. bab + belirli 'rasûl' + belirli 'nebiyy' + belirli 'ummiyy' + 'llezî' + IMPF 3MP I. bab + 3MS + nekre edilgen ortaç 'mektûb' + ''ind' + 3MP + 'fî' + özel ad 'tevrâ' + 've' + özel ad 'incîl' + IMPF 3MS I. bab + 3MP + 'bi' + belirli edilgen ortaç 'ma'rûf' + 've' + IMPF 3MS I. bab + 3MP + ''an' + belirli edilgen ortaç 'munker' + 've' + IMPF 3MS IV. bab + 'li' + zamir + belirli çoğul 'tayyibe' + 've' + IMPF 3MS II. bab + ''alâ' + 3MP + belirli çoğul 'xabîse' + 've' + IMPF 3MS I. bab + ''an' + 3MP + 'isr' + 3MP + 've' + belirli çoğul 'ğıll' + 'llezî' + PERF 3FS I. bab + ''alâ' + 3MP + 'fe' + 'llezî' + PERF 3MP IV. bab + 'bi' + zamir + 've' + PERF 3MP II. bab + 3MS + 've' + PERF 3MP I. bab + 3MS + 've' + PERF 3MP VIII. bab + belirli 'nûr' + 'llezî' + edilgen PERF 3MS IV. bab + 'ma'a' + 3MS + 'ulâ' + zamir + belirli çoğul etken ortaç 'muflih'",
 "ölçüm edim haber, kip yok; 3FS 1 · 3MP 21 · 3MS 11; bab I. bab ×6 · II. bab ×2 · IV. bab ×3 · VIII. bab ×2",
 "Ölçüm kip yok; 've'l-incîli' (12.), 've yenhâhum' (15.), 've yuhillu' (18.), 've yuharrimu' (21.), 've yeda'u' (24.), 've'l-ağlâle' (27.), 've 'azzerûhu' (34.), 've nasarûhu' (35.) ve 've'ttebe'u' (36.) kelimelerindeki 've' CONJ; 'fe'llezîne' (31.) kelimesindeki 'fe' REM; (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{esmâ نُور 37. sırada, ORTA konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esmâ adı 've'ttebe'u'n-nûra'llezî unzile ma'ahû' (36-40. kelime; esmâ adı 37. kelime) — esma_el 'esmâ adı esmâ dışı göndergeyle → degil' (indirilen nur — kitap) (okuma); ölçüm '{{" + _AK1 + "}}' — satır aynen. Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak n, z=3,25); n=43 (n z=3,25); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:156 ن → 7:157 ن); ölçüm '{{simetri \\[4, 10, 40, 1\\]}}' — satır aynen; ölçüm '{{harf 228 → harf3 220, isaret 8}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen; ölçüm '{{EDİLGEN 1/13 fiil, pas z=0,11}}' — satır aynen ('unzile' 39. kelime).",
 "Kök ikilemesi (ölçüm) تبع ×2 ('yettebi'ûne' 2. / 've'ttebe'u' 36. kelime) (okuma). ",
 cumle(say('say 7:157 1-12', "ellezîne yettebi'ûne'r-rasûle'n-nebiyye'l-ummiyye'llezî yecidûnehû mektûben 'indehum fi't-tevrâti ve'l-incîli", True), say('say 7:157 3-6', "r-rasûle'n-nebiyye'l-ummiyye'llezî", True), say('dizi 7 157 3 6', "rasûl nebiyy ummiyy ellezî"), say('say 7:157 4-5', "n-nebiyye'l-ummiyye", True), say('say 7:157 4-6', "n-nebiyye'l-ummiyye'llezî", True), say('say 7:157 5-6', "l-ummiyye'llezî", True), say('say 7:157 13-17', "ye'muruhum bi'l-ma'rûfi ve yenhâhum 'ani'l-munkeri", True), say('say 7:157 18-23', "ve yuhillu lehumu't-tayyibâti ve yuharrimu 'aleyhimu'l-xabâ'ise", True))
 + ' ' + cumle(say('say 7:157 24-30', "ve yeda'u 'anhum israhum ve'l-ağlâle'lletî kânet 'aleyhim", True), say('say 7:157 31-40', "fe'llezîne âmenû bihî ve 'azzerûhu ve nasarûhu ve'ttebe'u'n-nûra'llezî unzile ma'ahû", True), say('say 7:157 41-43 --on', "ulâ'ike humu'l-muflihûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'rasûl nebiyy ummiyy ellezî' süzgeç GEÇER.", "ayet içi: 'l-ma'rûfi' / 'l-munkeri'; 't-tayyibâti' / 'l-xabâ'ise'; 've yuhillu' / 've yuharrimu' — ayetler arası: yok",
 "'llezî' + IMPF + belirli + belirli + belirli + 'llezî' + IMPF + nekre + izafet + 'fî' + özel ad + 've' + özel ad + IMPF + 'bi' + belirli + 've' + IMPF + ''an' + belirli + 've' + IMPF + 'li' + zamir + belirli + 've' + IMPF + ''alâ' + belirli + 've' + IMPF + ''an' + izafet + 've' + belirli + 'llezî' + PERF + ''alâ' + 'fe' + 'llezî' + PERF + 'bi' + zamir + 've' + PERF + 've' + PERF + 've' + PERF + belirli + 'llezî' + PERF + izafet + 'ulâ' + zamir + belirli", "haber; kip yok", "تبع ×2", "3FS 1 · 3MP 21 · 3MS 11, sahset ['3'], iltifât 0",
 "aktör adlı 'tevrâti' (11. kelime; ölçüm rol mecrur), adlı 'l-incîli' (12. kelime; ölçüm rol mecrur)", "Tevrat ve İncil'de yazılı bulunan ümmî nebi elçiye uyanlar; elçinin ma'rufu emretmesi, münkeri yasaklaması, temizleri helâl ve pisleri haram kılması, yükleri ve zincirleri kaldırması; ona iman edip uyanların kurtuluşu", "—",
 "bölüm açılışı; edilgen 'unzile' (39. kelime); şahıs geçişi yok (ayetler arası); edim geçişi emir → haber (ayetler arası)", b="B2 'yeda'u' (24. kelime).")
D[158] = blok(158, "qul yâ eyyuhe'n-nâsu innî rasûlu'llâhi ileykum cemî'an ellezî lehû mulku's-semâvâti ve'l-ardi lâ ilâhe illâ huve yuhyî ve yumîtu fe-âminû bi'llâhi ve rasûlihi'n-nebiyyi'l-ummiyyi'llezî yu'minu bi'llâhi ve kelimâtihî ve'ttebi'ûhu le'allekum tehtedûn",
 "IMPV 2MS I. bab + 'yâ' + 'eyy' + 'hâ' + belirli çoğul 'nâs' + 'inne' + 1S + 'rasûl' + lafız + 'ilâ' + 2MP + nekre 'cemî'' + 'llezî' + 'li' + zamir + 'mulk' + belirli çoğul 'semâ'' + 've' + belirli 'ard' + 'lâ' + 'ilâh' + 'illâ' + zamir + IMPF 3MS IV. bab + 've' + IMPF 3MS IV. bab + 'fe' + IMPV 2MP IV. bab + 'bi' + lafız + 've' + 'rasûl' + 3MS + belirli 'nebiyy' + belirli 'ummiyy' + 'llezî' + IMPF 3MS IV. bab + 'bi' + lafız + 've' + çoğul 'kelime' + 3MS + 've' + IMPV 2MP VIII. bab + 3MS + 'le'alle' + 2MP + IMPF 2MP VIII. bab",
 "ölçüm edim emir, nida, kip IMPV 3 · NEG 1 · VOC 1; 1S 1 · 2MP 8 · 2MS 1 · 3MS 8; bab I. bab ×1 · IV. bab ×4 · VIII. bab ×2",
 "Ölçüm IMPV 3: 'qul' (1. kelime), 'fe-âminû' (20. kelime; 'âminû'), 've'ttebi'ûhu' (29. kelime; 'ttebi'û'); NEG 1: 'lâ' (14. kelime); VOC 1: 'yâ' (2. kelime); ölçüm biçim DIKKAT + ISTISNA; 'innî' (4.) ACC; 'illâ' (16.) EXP; 've yumîtu' (19.), 've rasûlihi' (22.), 've kelimâtihî' (28.) ve 've'ttebi'ûhu' (29.) kelimelerindeki 've' CONJ; 'fe-âminû' (20.) kelimesindeki 'fe' REM; 'le'allekum' (30.) ACC (okuma). ",
 "Allah lafzı 6., 21. ve 27. sırada (ölçüm allah z=1,41); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak n, z=1,97); n=31 (n z=1,97); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:157 ن → 7:158 ن); ölçüm '{{simetri \\[4, 7, 14, 1\\]}}' — satır aynen; ölçüm '{{harf 143 → harf3 137, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 4}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×4 ('llâhi' 6. / 'ilâhe' 15. / 'bi'llâhi' 21. / 'bi'llâhi' 27. kelime); أمن ×2 ('fe-âminû' 20. / 'yu'minu' 26. kelime); رسل ×2 ('rasûlu' 5. / 've rasûlihi' 22. kelime) (okuma). ",
 cumle(say('say 7:158 2-3', "yâ eyyuhe'n-nâsu", True), say('say 7:158 4-8', "innî rasûlu'llâhi ileykum cemî'an", True), say('say 7:158 9-13', "ellezî lehû mulku's-semâvâti ve'l-ardi", True), say('say 7:158 10-13', "lehû mulku's-semâvâti ve'l-ardi", True), say('dizi 7 158 10 13', "_ mulk semâ' ard"), say('say 7:158 12-14', "s-semâvâti ve'l-ardi lâ", True) + " (--medde 3 ayet: 'lâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 7:158 13-17', "ve'l-ardi lâ ilâhe illâ huve", True), say('dizi 7 158 12 14', "semâ' ard lâ"), say('dizi 7 158 12 17', "semâ' ard lâ ilâh illâ _"))
 + ' ' + cumle(say('say 7:158 14-17', "lâ ilâhe illâ huve", True), say('say 7:158 14-19', "lâ ilâhe illâ huve yuhyî ve yumîtu", True), say('dizi 7 158 14 19', "lâ ilâh illâ _ ahyâ emâte"), say('say 7:158 18-19', "yuhyî ve yumîtu", True), say('say 7:158 20-29', "fe-âminû bi'llâhi ve rasûlihi'n-nebiyyi'l-ummiyyi'llezî yu'minu bi'llâhi ve kelimâtihî ve'ttebi'ûhu", True), say('say 7:158 22-25', "ve rasûlihi'n-nebiyyi'l-ummiyyi'llezî", True), say('dizi 7 158 22 25', "rasûl nebiyy ummiyy ellezî"), say('say 7:158 23-24', "n-nebiyyi'l-ummiyyi", True), say('say 7:158 23-25', "n-nebiyyi'l-ummiyyi'llezî", True), say('say 7:158 24-25', "l-ummiyyi'llezî", True), say('say 7:158 30-31', "le'allekum tehtedûn", True)),
 "Ölçüm xref 39:44, 35:3, 44:8 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıpları: 'rasûl nebiyy ummiyy ellezî' süzgeç GEÇER, 'semâ' ard lâ' süzgeç GEÇMEZ.", "ayet içi: 'yuhyî' / 've yumîtu'; 's-semâvâti' / 've'l-ardi' — ayetler arası: yok",
 "IMPV + 'yâ' + 'eyy' + 'hâ' + belirli + 'inne' + izafet + lafız + 'ilâ' + nekre + 'llezî' + 'li' + zamir + izafet + belirli + 've' + belirli + 'lâ' + cins ismi + 'illâ' + zamir + IMPF + 've' + IMPF + 'fe' + IMPV + 'bi' + lafız + 've' + izafet + belirli + belirli + 'llezî' + IMPF + 'bi' + lafız + 've' + izafet + 've' + IMPV + 'le'alle' + IMPF", "emir, nida; IMPV ('qul' 1., 'fe-âminû' 20. ve 've'ttebi'ûhu' 29. kelime), NEG ('lâ' 14. kelime), VOC ('yâ' 2. kelime)", "39:44, 35:3 ve 44:8 eşi, أله ×4, أمن ×2, رسل ×2", "1S 1 · 2MP 8 · 2MS 1 · 3MS 8, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "elçinin bütün insanlara Allah'ın elçisi olduğunu bildirmesi; göklerin ve yerin mülkünün, diriltip öldürmenin O'na ait oluşu; Allah'a ve ümmî nebi elçisine iman ve ona uyma çağrısı", "'yâ eyyuhe'n-nâsu innî rasûlu'llâhi ileykum cemî'an ellezî lehû mulku's-semâvâti ve'l-ardi lâ ilâhe illâ huve yuhyî ve yumîtu fe-âminû bi'llâhi ve rasûlihi'n-nebiyyi'l-ummiyyi'llezî yu'minu bi'llâhi ve kelimâtihî ve'ttebi'ûhu le'allekum tehtedûn' (söz içi, 2-31. kelime)",
 "söz açılır (2. kelime); söz kapanır (31. kelime, ayet içi); REM sapması 7:158 (20. kelime) — söz içi 'fe', emir cümlesi başı; muhatap 2MS (ayet içi, 'qul' 1. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'ileykum' 7. kelime); şahıs sayısında toplam farkı (2. şahıs 9 · 3. şahıs 8 — kelime başına 6 / 8; ölçüm baskın 2); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → emir, nida (ayetler arası)", k="K1 's-semâvâti' (12. kelime), 'l-ardi' (13. kelime).", b="B1 'n-nâsu' (3. kelime); B4 'yuhyî' (18. kelime), 'yumîtu' (19. kelime).")
out = ['# ── blok 7:157-158 (2026-12-01) ──', 'MEAL41 = {']
for n in range(157, 159):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M41 = {']
for n in range(157, 159):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL41); M.update(M41)']
open('/home/claude/yamalar/metin_7_157_158.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
