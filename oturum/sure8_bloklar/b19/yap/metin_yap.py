# sûre 8 blok 19 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b19/say2.txt'
os.environ['OLC'] = '/home/claude/b19/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b19')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Sebat; şeytanın süslemesi; Firavun âilesinin âdeti' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

T = {}
T[53] = ("'yeku' 3MS (adsız; gönderge 'llâhe' 3. kelime — 5. kelime); 'en'amehâ' 3MS (adsız; gönderge 'llâhe' 3. kelime — 8. kelime); 'yuğayyirû' 3MP (adsız; gönderge 'qavmin' 10. kelime — 12. kelime); 'en'amehâ' 3FS eki (adsız; gönderge 'ni'meten' 7. kelime — 8. kelime); 'bi-enfusihim' 3MP eki (adsız; gönderge 'qavmin' 10. kelime — 14. kelime)")
T[54] = ("'kezzebû' 3MP (adsız; gönderge 've'llezîne' 4. kelime — 7. kelime); konuşan 1P (adsız; 'fe-ehleknâhum', 've ağraqnâ' — 10. ve 12. kelime); 'kânû' 3MP (adsız; gönderge 've kullun' 15. kelime — 16. kelime); 'qablihim' 3MP eki (adsız; gönderge 'âli' 2. kelime — 6. kelime); 'rabbihim' 3MP eki (adsız; gönderge 've'llezîne' 4. kelime; 'rabbihim', 'fe-ehleknâhum', 'bi-zunûbihim' — 9., 10. ve 11. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 52
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

ES53 = "ölçüm '{{esmâ سَمِيع 17\\. sırada, SON konum, MÜHÜR \\| عَلِيم 18\\. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 've enna'llâhe semî'un 'alîm', kural ''inne/enne' haberi → ilahi' (Allah) ve ''alîm' için kural ''inne/enne' haberi → ilahi' (Allah; morph ADJ ile 'semî''in sıfatı) (okuma);"
TR53 = "zâlike bi-enna'llâhe lem yeku muğayyiran ni'meten en'amehâ 'alâ qavmin hattâ yuğayyirû mâ bi-enfusihim ve enna'llâhe semî'un 'alîm"
TR54 = "ke-de'bi âli fir'avne ve'llezîne min qablihim kezzebû bi-âyâti rabbihim fe-ehleknâhum bi-zunûbihim ve ağraqnâ âle fir'avne ve kullun kânû zâlimîn"
D = {}
D[53] = blok(53, TR53,
 "'zâ' + 'bi' + 'enne' + özel ad 'allâh' + 'lem' + IMPF 3MS I. bab + nekre etken ortaç 'muğayyir' + nekre 'ni'me' + PERF 3MS IV. bab + 3FS + ''alâ' + nekre 'qavm' + 'hattâ' + IMPF 3MP II. bab + 3MP + 'mâ' + 'bi' + çoğul 'nefs' + 3MP + 've' + 'enne' + özel ad 'allâh' + nekre 'semî'' + nekre ''alîm'",
 "ölçüm edim haber, kip NEG 1; 3FS 1 · 3MP 3 · 3MS 2; bab I. bab ×1 · II. bab ×1 · IV. bab ×1",
 "Ölçüm NEG 1: 'lem' (4. kelime); 'zâlike' (1.) DEM; 'bi-enna' (2.) kelimesindeki 'bi' P ve 'enna' ACC; ''alâ' (9.) P; 'hattâ' (11.) P; 'mâ' (13.) REL; 'bi-enfusihim' (14.) kelimesindeki 'bi' P; 've enna' (15.) kelimesindeki 've' CONJ ve 'enna' ACC (okuma). ",
 "Allah lafzı 3. ve 16. sırada (ölçüm allah z=1,69); Rab yok; " + ES53 + " Aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,69); n=18 (n z=0,59); ölçüm '{{fâsıla " + _F[0] + " → م, N sınıfı}}' — satır aynen (8:52 ب → 8:53 م); ölçüm '{{simetri \\[3, 2, 9, 1\\]}}' — satır aynen; ölçüm '{{harf 72 → harf3 68, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhe' 3. / 'llâhe' 16. kelime); غير ×2 ('muğayyiran' 6. / 'yuğayyirû' 12. kelime); نعم ×2 ('ni'meten' 7. / 'en'amehâ' 8. kelime) (okuma). ",
 cumle(say('say 8:53 1-18', TR53, True), say('say 8:53 1-14', "zâlike bi-enna'llâhe lem yeku muğayyiran ni'meten en'amehâ 'alâ qavmin hattâ yuğayyirû mâ bi-enfusihim", True), say('say 8:53 11-14', "hattâ yuğayyirû mâ bi-enfusihim", True), say('dizi 8 53 11 14', "hattâ yuğayyiru mâ nefs"), say('say 8:53 10-14', "qavmin hattâ yuğayyirû mâ bi-enfusihim", True), say('say 8:53 10-14 --on', "qavmin hattâ yuğayyirû mâ bi-enfusihim", True), say('dizi 8 53 10 14', "qavm hattâ yuğayyiru mâ nefs"))
 + ' ' + cumle(say('say 8:53 15-18', "ve enna'llâhe semî'un 'alîm", True), say('dizi 8 53 15 18', "enne allâh semî' 'alîm"), say('dizi 8 53 16 18', "allâh semî' 'alîm")),
 "Ölçüm xref 13:11 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıpları: 'enne allâh semî' 'alîm' süzgeç GEÇER, 'allâh semî' 'alîm' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'zâ' + 'bi' + 'enne' + lafız + 'lem' + IMPF + nekre + nekre + PERF + ''alâ' + nekre + 'hattâ' + IMPF + 'mâ' + 'bi' + izafet + 've' + 'enne' + lafız + nekre + nekre",
 "haber; NEG ('lem' 4. kelime)", "13:11 eşi; أله ×2, غير ×2, نعم ×2", "3FS 1 · 3MP 3 · 3MS 2, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'ın bir kavme verdiği nimeti, onlar kendilerindekini değiştirmedikçe değiştirmemesi; Allah'ın işiten ve bilen oluşu", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)", b="B3 'semî'un' (17. kelime).")
D[54] = blok(54, TR54,
 "'ke' + 'de'b' + 'âl' + özel ad 'fir'avn' + 've' + 'ellezî' + 'min' + 'qabl' + 3MP + PERF 3MP II. bab + 3MP + 'bi' + çoğul 'âye' + 'rabb' + 3MP + 'fe' + PERF 1P IV. bab + 3MP + 'bi' + çoğul 'zenb' + 3MP + 've' + PERF 1P IV. bab + 'âl' + özel ad 'fir'avn' + 've' + nekre 'kull' + PERF 3MP I. bab + 3MP + çoğul etken ortaç 'zâlim'",
 "ölçüm edim haber, kip yok; 1P 4 · 3MP 8; bab I. bab ×1 · II. bab ×1 · IV. bab ×2",
 "'ke-de'bi' (1.) kelimesindeki 'ke' P; 've'llezîne' (4.) kelimesindeki 've' CONJ ve 'llezîne' REL; 'min' (5.) P; 'bi-âyâti' (8.) kelimesindeki 'bi' P; 'fe-ehleknâhum' (10.) kelimesindeki 'fe' CAUS; 'bi-zunûbihim' (11.) kelimesindeki 'bi' P; 've ağraqnâ' (12.) kelimesindeki 've' CONJ; 've kullun' (15.) kelimesindeki 've' REM (okuma). ",
 "Lafız yok; Rab 9. sırada (ölçüm rab z=0,93); esmâ yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{aktör: adlı فِرْعَوْن 3\\. sırada \\(kisi, rol mecrur\\) · adlı فِرْعَوْن 14\\. sırada \\(kisi, rol mecrur\\)}}' — satır aynen. Ölçüm '{{yıldız yok}}' — satır aynen; n=17 (n z=0,49); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:53 م → 8:54 ن); ölçüm '{{simetri \\[3, 2, 13, 1\\]}}' — satır aynen; ölçüm '{{harf 88 → harf3 82, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أول ×2 ('âli' 2. / 'âle' 13. kelime) (okuma). ",
 cumle(say('say 8:54 1-17', TR54, True), say('say 8:54 1-6', "ke-de'bi âli fir'avne ve'llezîne min qablihim", True), say('dizi 8 54 1 6', "de'b âl fir'avn ellezî min qabl"), say('say 8:54 2-3 --on', "âli fir'avne", True) + " (--medde 20 ayet: 'âli' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 8:54 7-9', "kezzebû bi-âyâti rabbihim", True), say('dizi 8 54 7 9', "kezzebe âye rabb"))
 + ' ' + cumle(say('say 8:54 10-11', "fe-ehleknâhum bi-zunûbihim", True), say('dizi 8 54 10 11', "ehleke zenb"), say('say 8:54 12-14', "ve ağraqnâ âle fir'avne", True), say('say 8:54 13-14 --on', "âle fir'avne", True) + " (--medde 20 ayet: 'âle' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 8:54 15-17', "ve kullun kânû zâlimîn", True)),
 "Ölçüm xref 3:11 (basılmış), 8:52 (basılmış), 6:27 (basılmış).", "Ölçüm nakarat3 kalıbı: 'de'b âl fir'avn ellezî min qabl' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ke' + izafet + özel ad + 've' + 'ellezî' + 'min' + izafet + PERF + 'bi' + izafet + izafet + 'fe' + PERF + 'bi' + izafet + 've' + PERF + izafet + 've' + nekre + PERF + ortaç",
 "haber; kip yok", "أول ×2", "1P 4 · 3MP 8, sahset ['1', '3'], iltifât 0",
 "aktör adlı 'fir'avne' (3. ve 14. kelime; ölçüm rol mecrur)", "Firavun hanedanı ve önceki kavimlerin yolunca Rablerinin âyetlerini yalanlamaları; günahları yüzünden helâk edilmeleri ve Firavun ailesinin boğulması; hepsinin zalim oluşu", "—",
 "cevap başı 'fe' (ayet içi; sebep — 'kezzebû' 7. kelime / 'fe-ehleknâhum' (10. kelime)); konuşan 1P (ayet içi, 'fe-ehleknâhum' 10. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası); bölüm kapanışı")
out = ['# ── blok 8:53-54 (2026-12-03) ──', 'MEAL19 = {']
for n in range(53, 55):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M19 = {']
for n in range(53, 55):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL19); M.update(M19)']
open('/home/claude/yamalar/metin_8_53_54.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
