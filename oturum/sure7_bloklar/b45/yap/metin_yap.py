# sûre 7 blok 45 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b45/say2.txt'
os.environ['OLC'] = '/home/claude/b45/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b45')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Cumartesi; Kitab'ın mirasçıları; dağın kaldırılması' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[169] = ("'fe-xalefe' 3MS (fiil uyumu; 1. kelime — fail 4. kelime); 'ba'dihim' 3MP eki (adsız; tartışmalı; gönderge 7:168 1. kelime, 3. kelime); 'verisu', 'ye'xuzûne', 've yeqûlûne', 'ye'xuzûhu', 'yeqûlû', 've deresû' 3MP (adsız; tartışmalı; sayı uyumsuz; gönderge 'xalfun' 4. kelime — 5., 7., 11., 18., 26. ve 31. kelime); "
          "'se-yuğferu' 3MS faili (adsız; söz içi; edilgen, 12. kelime; nâib fâil takdirli); konuşan 1P zamiri (adsız; söz içi; 'lenâ' — 13. kelime); 've in ye'tihim' 3MS (fiil uyumu; 15. kelime — fail 16. kelime); 'ye'tihim', ''aleyhim' 3MP eki (adsız; tartışmalı; sayı uyumsuz; gönderge 'xalfun' 4. kelime — 15. ve 21. kelime); 'misluhû' 3MS eki (adsız; gönderge ''arada' 8. kelime, 17. kelime); 'ye'xuzûhu' 3MS eki (adsız; gönderge ''aradun' 16. kelime, 18. kelime); "
          "'yu'xaz' 3MS faili (adsız; edilgen, 20. kelime; nâib fâil 'mîsâqu' 22. kelime); 'fîhi' 3MS eki (adsız; tartışmalı; gönderge 'l-kitâbi' 23. kelime, 33. kelime); 'yetteqûne' 3MP (adsız; gönderge 'llezîne' 37. kelime, 38. kelime); muhatap 2MP (adsız; 'ta'qilûn' — 40. kelime)")
T[170] = ("'yumessikûne', 've eqâmu' 3MP (adsız; gönderge 'llezîne' 1. kelime — 2. ve 4. kelime); konuşan 1P (adsız; 'innâ', 'nudî'u' — 6. ve 8. kelime)")
T[171] = ("konuşan 1P (adsız; 'neteqne' — 2. kelime); 'fevqahum' 3MP eki (adsız; tartışmalı; gönderge 7:168 1. kelime, 4. kelime); 'ke-ennehû', 'ennehû' 3MS eki (adsız; gönderge 'l-cebele' 3. kelime — 5. ve 8. kelime); 've zannû' 3MP (adsız; tartışmalı; gönderge 7:168 1. kelime, 7. kelime); 'bihim' 3MP zamiri (adsız; tartışmalı; gönderge 7:168 1. kelime, 10. kelime); "
          "muhatap 2MP (adsız; söz içi; 'xuzû', 've'zkurû', 'tetteqûn' — 11., 15. ve 19. kelime); konuşan 1P (adsız; söz içi; 'âteynâkum' — 13. kelime); muhatap 2MP eki (adsız; söz içi; 'âteynâkum', 'le'allekum' — 13. ve 18. kelime); 'fîhi' 3MS eki (adsız; söz içi; gönderge 'mâ' 16. kelime, 17. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 168
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[169] = blok(169, "fe-xalefe min ba'dihim xalfun verisu'l-kitâbe ye'xuzûne 'arada hâze'l-ednâ ve yeqûlûne se-yuğferu lenâ ve in ye'tihim 'aradun misluhû ye'xuzûhu e-lem yu'xaz 'aleyhim mîsâqu'l-kitâbi en lâ yeqûlû 'ala'llâhi illa'l-haqqa ve deresû mâ fîhi ve'd-dâru'l-âxiratu xayrun li'llezîne yetteqûne e-fe-lâ ta'qilûn",
 "'fe' + PERF 3MS I. bab + 'min' + 'ba'd' + 3MP + nekre 'xalf' + PERF 3MP I. bab + belirli 'kitâb' + IMPF 3MP I. bab + ''arad' + 'hâ' + 'zâ' + belirli 'ednâ' + 've' + IMPF 3MP I. bab + 'se' + edilgen IMPF 3MS I. bab + 'li' + zamir + 've' + 'in' + IMPF 3MS I. bab + 3MP + nekre ''arad' + 'misl' + 3MS + IMPF 3MP I. bab + 3MS + 'e' + 'lem' + edilgen IMPF 3MS I. bab + ''alâ' + 3MP + 'mîsâq' + belirli 'kitâb' + 'en' + 'lâ' + IMPF 3MP I. bab + ''alâ' + lafız + 'illâ' + belirli 'haqq' + 've' + PERF 3MP I. bab + 'mâ' + 'fî' + 3MS + 've' + belirli 'dâr' + belirli 'âxir' + nekre 'xayr' + 'li' + 'llezî' + IMPF 3MP VIII. bab + 'e' + 'fe' + 'lâ' + IMPF 2MP I. bab",
 "ölçüm edim soru, şart, kip COND 1 · FUT 1 · INTG 2 · NEG 3 · RES 1; 1P 1 · 2MP 2 · 3MP 17 · 3MS 7; bab I. bab ×11 · VIII. bab ×1",
 "Ölçüm FUT 1: 'se-yuğferu' (12. kelime; 'se'); COND 1: 've in' (14. kelime; 'in'); INTG 2: 'e-lem' (19. kelime; 'e'), 'e-fe-lâ' (39. kelime; 'e'); NEG 3: 'e-lem' (19. kelime; 'lem'), 'lâ' (25. kelime), 'e-fe-lâ' (39. kelime; 'lâ'); RES 1: 'illa' (29. kelime); ölçüm biçim DIKKAT + HASR; 'fe-xalefe' (1.) kelimesindeki 'fe' REM; 'hâze' (9.) ATT + DEM; 've yeqûlûne' (11.) kelimesindeki 've' CONJ; 've in' (14.) ve 've deresû' (31.) kelimelerindeki 've' CIRC; 'en' (24.) SUB; 'mâ' (32.) REL; 've'd-dâru' (34.) kelimesindeki 've' REM; 'llezîne' (37.) REL; 'e-fe-lâ' (39.) kelimesindeki 'fe' SUP (okuma). ",
 "Allah lafzı 28. sırada (ölçüm allah z=-0,03); Rab yok; ölçüm '{{esmâ آخِر 35. sırada, ORTA konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 've'd-dâru'l-âxiratu', kural 'esmâ adı esmâ dışı göndergeyle → degil' (yurdun sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak n, z=2,93); n=40 (n z=2,93); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:168 ن → 7:169 ن); ölçüm '{{simetri \\[3, 9, 24, 1\\]}}' — satır aynen; ölçüm '{{harf 181 → harf3 170, isaret 11}}' — satır aynen; ölçüm '{{dış düğüm 4}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen; ölçüm '{{EDİLGEN 2/12 fiil, pas z=0,62}}' — satır aynen ('se-yuğferu' 12. ve 'yu'xaz' 20. kelime).",
 "Kök ikilemesi (ölçüm) أخذ ×3 ('ye'xuzûne' 7. / 'ye'xuzûhu' 18. / 'yu'xaz' 20. kelime); خلف ×2 ('fe-xalefe' 1. / 'xalfun' 4. kelime); عرض ×2 (''arada' 8. / ''aradun' 16. kelime); قول ×2 ('yeqûlûne' 11. / 'yeqûlû' 26. kelime); كتب ×2 ('l-kitâbe' 6. / 'l-kitâbi' 23. kelime) (okuma). ",
 cumle(say('say 7:169 1-6', "fe-xalefe min ba'dihim xalfun verisu'l-kitâbe", True), say('say 7:169 1-4', "fe-xalefe min ba'dihim xalfun", True), say('say 7:169 1-3', "fe-xalefe min ba'dihim", True), say('dizi 7 169 1 4', "xalefe min ba'd xalf"), say('dizi 7 169 1 3', "xalefe min ba'd"), say('say 7:169 7-10', "ye'xuzûne 'arada hâze'l-ednâ", True), say('say 7:169 12-13 --on', "se-yuğferu lenâ", True), say('say 7:169 14-18', "ve in ye'tihim 'aradun misluhû ye'xuzûhu", True))
 + ' ' + cumle(say('say 7:169 19-30', "e-lem yu'xaz 'aleyhim mîsâqu'l-kitâbi en lâ yeqûlû 'ala'llâhi illa'l-haqqa", True), say('say 7:169 24-30', "en lâ yeqûlû 'ala'llâhi illa'l-haqqa", True), say('dizi 7 169 24 30', "en lâ qâle 'alâ allâh illâ haqq"), say('say 7:169 26-28', "yeqûlû 'ala'llâhi", True), say('dizi 7 169 26 28', "qâle 'alâ allâh"), say('say 7:169 31-33', "ve deresû mâ fîhi", True), say('say 7:169 32-33', "mâ fîhi", True), say('dizi 7 169 32 33', "mâ fî"), say('say 7:169 34-38', "ve'd-dâru'l-âxiratu xayrun li'llezîne yetteqûne", True), say('say 7:169 37-40', "li'llezîne yetteqûne e-fe-lâ ta'qilûn", True), say('dizi 7 169 34 40', "dâr âxir xayr ellezî ittaqâ lâ 'aqalu"), say('say 7:169 39-40', "e-fe-lâ ta'qilûn", True)),
 "Ölçüm xref 4:171 (basılmış), 6:32 (basılmış), 7:105 (basılmış), 19:59 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı: 'en lâ qâle 'alâ allâh illâ haqq' süzgeç GEÇER, 'qâle 'alâ allâh' süzgeç GEÇER, 'xalefe min ba'd' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + PERF + 'min' + izafet + nekre + PERF + belirli + IMPF + izafet + 'hâ' + 'zâ' + belirli + 've' + IMPF + 'se' + IMPF + 'li' + zamir + 've' + 'in' + IMPF + nekre + izafet + IMPF + 'e' + 'lem' + IMPF + ''alâ' + izafet + belirli + 'en' + 'lâ' + IMPF + ''alâ' + lafız + 'illâ' + belirli + 've' + PERF + 'mâ' + 'fî' + 've' + belirli + belirli + nekre + 'li' + 'llezî' + IMPF + 'e' + 'fe' + 'lâ' + IMPF", "soru, şart; FUT ('se-yuğferu' 12. kelime), COND ('in' 14. kelime), INTG ('e' 19. ve 39. kelime), NEG ('lem' 19., 'lâ' 25. ve 39. kelime), RES ('illa' 29. kelime)", "19:59 ve 2:63 eşi, أخذ ×3, خلف ×2, عرض ×2, قول ×2, كتب ×2", "1P 1 · 2MP 2 · 3MP 17 · 3MS 7, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Kitab'a vâris olan neslin gelişi; dünya malını alıp bağışlanacaklarını söyleyişleri; Allah hakkında haktan başkasını söylememe misakı; âhiret yurdunun sakınanlar için daha hayırlı oluşu", "'se-yuğferu lenâ' (söz içi, 12-13. kelime)",
 "edilgen 'se-yuğferu' (12. kelime); söz açılır (12. kelime); söz kapanır (13. kelime, ayet içi); şart → cevap (ayet içi; COND 'in' 14. kelime: 'ye'tihim' / 'ye'xuzûhu' (18. kelime)); edilgen 'yu'xaz' (20. kelime); muhatap 2MP (ayet içi, 'ta'qilûn' 40. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → soru, şart (ayetler arası)")
D[170] = blok(170, "ve'llezîne yumessikûne bi'l-kitâbi ve eqâmu's-salâte innâ lâ nudî'u ecra'l-muslihîn",
 "'ve' + 'llezî' + IMPF 3MP II. bab + 'bi' + belirli 'kitâb' + 've' + PERF 3MP IV. bab + belirli 'salâ' + 'inne' + 1P + 'lâ' + IMPF 1P IV. bab + 'ecr' + belirli çoğul etken ortaç 'muslih'",
 "ölçüm edim haber, kip NEG 1; 1P 2 · 3MP 4; bab II. bab ×1 · IV. bab ×2",
 "Ölçüm NEG 1: 'lâ' (7. kelime); 've'llezîne' (1.) kelimesindeki 've' REM; 've eqâmu' (4.) kelimesindeki 've' CONJ; 'innâ' (6.) ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:169 ن → 7:170 ن); ölçüm '{{harf 52 → harf3 51, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "",
 cumle(say('say 7:170 1-5', "ve'llezîne yumessikûne bi'l-kitâbi ve eqâmu's-salâte", True), say('say 7:170 4-5', "ve eqâmu's-salâte", True), say('say 7:170 6-10', "innâ lâ nudî'u ecra'l-muslihîn", True)),
 "Ölçüm xref okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'llezî' + IMPF + 'bi' + belirli + 've' + PERF + belirli + 'inne' + 'lâ' + IMPF + izafet + belirli", "haber; NEG ('lâ' 7. kelime)", "—", "1P 2 · 3MP 4, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Kitab'a sımsıkı sarılıp namazı kılanların, ıslah edenler olarak ücretlerinin zayi edilmeyişi", "—",
 "şahıs sayısında toplam farkı (1. şahıs 2 · 3. şahıs 4 — kelime başına 2 / 2; ölçüm baskın 3); şahıs geçişi yok (ayetler arası); edim geçişi soru, şart → haber (ayetler arası)")
D[171] = blok(171, "ve iz neteqne'l-cebele fevqahum ke-ennehû zulletun ve zannû ennehû vâqi'un bihim xuzû mâ âteynâkum bi-quvvetin ve'zkurû mâ fîhi le'allekum tetteqûn",
 "'ve' + 'iz' + PERF 1P I. bab + belirli 'cebel' + 'fevq' + 3MP + 'ke-enne' + 3MS + nekre 'zulle' + 've' + PERF 3MP I. bab + 'enne' + 3MS + nekre etken ortaç 'vâqi'' + 'bi' + zamir + IMPV 2MP I. bab + 'mâ' + PERF 1P IV. bab + 2MP + 'bi' + nekre 'quvve' + 've' + IMPV 2MP I. bab + 'mâ' + 'fî' + 3MS + 'le'alle' + 2MP + IMPF 2MP VIII. bab",
 "ölçüm edim emir, kip IMPV 2; 1P 4 · 2MP 8 · 3MP 4 · 3MS 3; bab I. bab ×4 · IV. bab ×1 · VIII. bab ×1",
 "Ölçüm IMPV 2: 'xuzû' (11. kelime), 've'zkurû' (15. kelime; 'zkurû'); 've iz' (1.) kelimesindeki 've' REM ve 'iz' T; 'ke-ennehû' (5.) ACC; 've zannû' (7.) kelimesindeki 've' REM; 'ennehû' (8.) ACC; 'mâ' (12., 16.) REL; 've'zkurû' (15.) kelimesindeki 've' CONJ; 'le'allekum' (18.) ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=3,28); ölçüm '{{HAPAKS: نتق \\*\\(sarsıp koparma, yerinden söküp kaldırma \\(nataqnâ; korpusta 1\\)\\)\\* — hapaks z=3,28}}' — satır aynen (yeni kök karşılığı 'sarsıp kaldır-'); n=19 (n z=0,70); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:170 ن → 7:171 ن); ölçüm '{{simetri \\[3, 8, 16, 1\\]}}' — satır aynen; ölçüm '{{harf 88 → harf3 79, isaret 9}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "",
 cumle(say('say 7:171 1-6', "ve iz neteqne'l-cebele fevqahum ke-ennehû zulletun", True), say('say 7:171 7-10', "ve zannû ennehû vâqi'un bihim", True), say('say 7:171 11-14', "xuzû mâ âteynâkum bi-quvvetin", True), say('say 7:171 11-13', "xuzû mâ âteynâkum", True), say('dizi 7 171 11 13', "exaze mâ âtâ"), say('dizi 7 171 11 14', "exaze mâ âtâ quvve"))
 + ' ' + cumle(say('say 7:171 11-19', "xuzû mâ âteynâkum bi-quvvetin ve'zkurû mâ fîhi le'allekum tetteqûn", True), say('dizi 7 171 11 19', "exaze mâ âtâ quvve zekere mâ fî le'alle ittaqâ"), say('say 7:171 15-17', "ve'zkurû mâ fîhi", True), say('say 7:171 16-17', "mâ fîhi", True), say('dizi 7 171 16 17', "mâ fî"), say('say 7:171 16-19', "mâ fîhi le'allekum tetteqûn", True), say('say 7:171 18-19', "le'allekum tetteqûn", True)),
 "Ölçüm xref 2:63 (emsal olarak basıldı), 2:93 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'exaze mâ âtâ' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'iz' + PERF + belirli + izafet + 'ke-enne' + nekre + 've' + PERF + 'enne' + nekre + 'bi' + zamir + IMPV + 'mâ' + PERF + 'bi' + nekre + 've' + IMPV + 'mâ' + 'fî' + 'le'alle' + IMPF", "emir; IMPV ('xuzû' 11. ve 'zkurû' 15. kelime)", "2:63 ve 2:93 eşi", "1P 4 · 2MP 8 · 3MP 4 · 3MS 3, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "dağın bir gölgelik gibi üstlerine kaldırılışı ve düşeceğini sanışları; verilenin sıkıca tutulması, içindekinin anılması buyruğu ve sakınma umudu", "'xuzû mâ âteynâkum bi-quvvetin ve'zkurû mâ fîhi le'allekum tetteqûn' (söz biçimli içerik, 11. kelimeden)",
 "bölüm kapanışı; şahıs sayısında toplam farkı (1. şahıs 4 · 2. şahıs 8 · 3. şahıs 7 — kelime başına 2 / 5 / 6; ölçüm baskın 2); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → emir (ayetler arası)", k="K1 'l-cebele' (3. kelime).")
out = ['# ── blok 7:169-171 (2026-12-01) ──', 'MEAL45 = {']
for n in range(169, 172):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M45 = {']
for n in range(169, 172):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL45); M.update(M45)']
open('/home/claude/yamalar/metin_7_169_171.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
