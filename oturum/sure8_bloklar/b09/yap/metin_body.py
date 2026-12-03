# sûre 8 blok 9 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b09/say2.txt'
os.environ['OLC'] = '/home/claude/b09/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b09')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Allah'a ve elçiye icabet; emanet; furkan' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[27] = ("muhatap 2MP (adsız; 'texûnu', 'texûnû', 'ta'lemûn' — 5., 8. ve 11. kelime); muhatap 2MP zamiri (adsız; 've entum' — 10. kelime); muhatap 2MP eki (adsız; 'emânâtikum' — 9. kelime); 'âmenû' 3MP (adsız; gönderge 'llezîne' 2. kelime — 3. kelime)")
T[28] = ("muhatap 2MP (adsız; ''lemû' — 1. kelime); muhatap 2MP eki (adsız; 'emvâlukum', 'evlâdukum' — 3. ve 4. kelime); ''indehû' 3MS eki (adsız; gönderge 'llâhe' 7. kelime — 8. kelime)")
T[29] = ("muhatap 2MP (adsız; 'tettequ' — 5. kelime); muhatap 2MP eki (adsız; 'lekum', ''ankum', 'seyyi'âtikum', 'lekum' — 8., 11., 12. ve 14. kelime); 'âmenû' 3MP (adsız; gönderge 'llezîne' 2. kelime — 3. kelime); 'yec'al', 've yukeffir', 've yağfir' 3MS (adsız; gönderge 'llâhe' 6. kelime — 7., 10. ve 13. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 26
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[27] = blok(27, "yâ eyyuhe'llezîne âmenû lâ texûnu'llâhe ve'r-rasûle ve texûnû emânâtikum ve entum ta'lemûn",
 "'yâ' + 'eyy' + 'ellezî' + PERF 3MP IV. bab + 3MP + 'lâ' + IMPF 2MP I. bab + 2MP + özel ad 'allâh' + 've' + belirli 'rasûl' + 've' + IMPF 2MP I. bab + 2MP + çoğul 'emâne' + 2MP + 've' + 2MP + IMPF 2MP I. bab + 2MP",
 "ölçüm edim yasak, nida, kip PRO 1 · VOC 1; 2MP 8 · 3MP 2; bab I. bab ×3 · IV. bab ×1",
 "Ölçüm PRO 1: 'lâ' (4. kelime); VOC 1: 'yâ eyyuhe' (1. kelime); ölçüm biçim DIKKAT + NEHY; 'llezîne' (2.) REL; 've'r-rasûle' (7.) ve 've texûnû' (8.) kelimelerindeki 've' CONJ; 've entum' (10.) kelimesindeki 've' CIRC (okuma). ",
 "Allah lafzı 6. sırada (ölçüm allah z=1,29); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:26 ن → 8:27 ن); ölçüm '{{harf 62 → harf3 59, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أمن ×2 ('âmenû' 3. / 'emânâtikum' 9. kelime); خون ×2 ('texûnu' 5. / 'texûnû' 8. kelime) (okuma). ",
 cumle(say('say 8:27 1-11', "yâ eyyuhe'llezîne âmenû lâ texûnu'llâhe ve'r-rasûle ve texûnû emânâtikum ve entum ta'lemûn", True), say('say 8:27 1-3', "yâ eyyuhe'llezîne âmenû", True), say('dizi 8 27 1 3', "eyy ellezî âmene"), say('say 8:27 1-2', "yâ eyyuhe'llezîne", True), say('say 8:27 2-3', "llezîne âmenû", True), say('say 8:27 4-7', "lâ texûnu'llâhe ve'r-rasûle", True))
 + ' ' + cumle(say('say 8:27 8-9', "ve texûnû emânâtikum", True), say('say 8:27 10-11', "ve entum ta'lemûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'eyy _ âmene' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'yâ' + 'eyy' + 'ellezî' + PERF + 'lâ' + IMPF + lafız + 've' + belirli + 've' + IMPF + izafet + 've' + zamir + IMPF", "yasak, nida; PRO ('lâ' 4. kelime), VOC ('yâ eyyuhe' 1. kelime)", "أمن ×2, خون ×2", "2MP 8 · 3MP 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "iman edenlere Allah'a, elçiye ve emanetlere hıyanet yasağı", "—",
 "nidâ (1. kelime); muhatap 2MP (ayet içi, 'texûnu' 5. kelime); şahıs geçişi yok (ayetler arası); edim geçişi emir → yasak, nida (ayetler arası)")
D[28] = blok(28, "ve'lemû ennemâ emvâlukum ve evlâdukum fitnetun ve enna'llâhe 'indehû ecrun 'azîm",
 "'ve' + IMPV 2MP I. bab + 2MP + 'enne' + 'mâ' + çoğul 'mâl' + 2MP + 've' + çoğul 'veled' + 2MP + nekre 'fitne' + 've' + 'enne' + özel ad 'allâh' + ''ind' + 3MS + nekre 'ecr' + nekre ''azîm'",
 "ölçüm edim emir, kip IMPV 1; 2MP 4 · 3MS 1; bab I. bab ×1",
 "Ölçüm IMPV 1: 've'lemû' (1. kelime); 've'lemû' (1.) kelimesindeki 've' REM; 'ennemâ' (2.) kelimesindeki 'enne' ACC ve 'mâ' PREV; 've evlâdukum' (4.) ve 've enna' (6.) kelimelerindeki 've' CONJ; 've enna' (6.) kelimesindeki 'enne' ACC; ''indehû' (8.) LOC (okuma). ",
 "Allah lafzı 7. sırada (ölçüm allah z=1,47); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[1] + " → م, N sınıfı}}' — satır aynen (8:27 ن → 8:28 م); ölçüm '{{harf 50 → harf3 46, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm '{{esit2 → 64:15 oran 0,8750 kademe BENZER}}' — satır aynen (64:15 emsal olarak basıldı).",
 "",
 cumle(say('say 8:28 1-10', "ve'lemû ennemâ emvâlukum ve evlâdukum fitnetun ve enna'llâhe 'indehû ecrun 'azîm", True), say('say 8:28 2-5', "ennemâ emvâlukum ve evlâdukum fitnetun", True), say('say 8:28 3-5', "emvâlukum ve evlâdukum fitnetun", True), say('dizi 8 28 3 5', "mâl veled fitne"), say('say 8:28 6-10', "ve enna'llâhe 'indehû ecrun 'azîm", True), say('say 8:28 7-10', "llâhe 'indehû ecrun 'azîm", True), say('dizi 8 28 7 10', "allâh 'ind ecr 'azîm")),
 "Ölçüm xref 64:15 (emsal olarak basıldı), 9:22 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPV + 'enne' + 'mâ' + izafet + 've' + izafet + nekre + 've' + 'enne' + lafız + ''ind' + nekre + nekre", "emir; IMPV ('ve'lemû' 1. kelime)", "64:15, 9:22 eşi", "2MP 4 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "malların ve çocukların bir sınav oluşu; Allah katında büyük ödül", "—",
 "muhatap 2MP (ayet içi, ''lemû' 1. kelime); şahıs geçişi yok (ayetler arası); edim geçişi yasak, nida → emir (ayetler arası)")
D[29] = blok(29, "yâ eyyuhe'llezîne âmenû in tettequ'llâhe yec'al lekum furqânen ve yukeffir 'ankum seyyi'âtikum ve yağfir lekum ve'llâhu zu'l-fadli'l-'azîm",
 "'yâ' + 'eyy' + 'ellezî' + PERF 3MP IV. bab + 3MP + 'in' + IMPF 2MP VIII. bab + 2MP + özel ad 'allâh' + IMPF 3MS I. bab + 'li' + 2MP + nekre 'furqân' + 've' + IMPF 3MS II. bab + ''an' + 2MP + çoğul 'seyyi'e' + 2MP + 've' + IMPF 3MS I. bab + 'li' + 2MP + 've' + özel ad 'allâh' + 'zû' + belirli 'fadl' + belirli ''azîm'",
 "ölçüm edim nida, şart, kip COND 1 · VOC 1; 2MP 6 · 3MP 2 · 3MS 3; bab I. bab ×2 · II. bab ×1 · IV. bab ×1 · VIII. bab ×1",
 "Ölçüm COND 1: 'in' (4. kelime); VOC 1: 'yâ eyyuhe' (1. kelime); ölçüm biçim DIKKAT; 'llezîne' (2.) REL; 've yukeffir' (10.), 've yağfir' (13.) ve 've'llâhu' (15.) kelimelerindeki 've' CONJ (okuma). ",
 "Allah lafzı 6. ve 15. sırada (ölçüm allah z=1,69); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,69); n=18 (n z=0,59); ölçüm '{{fâsıla " + _F[2] + " → م, N sınıfı}}' — satır aynen (8:28 م → 8:29 م); ölçüm '{{simetri \\[3, 2, 14, 1\\]}}' — satır aynen; ölçüm '{{harf 86 → harf3 82, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhe' 6. / 've'llâhu' 15. kelime) (okuma). ",
 cumle(say('say 8:29 1-18', "yâ eyyuhe'llezîne âmenû in tettequ'llâhe yec'al lekum furqânen ve yukeffir 'ankum seyyi'âtikum ve yağfir lekum ve'llâhu zu'l-fadli'l-'azîm", True), say('say 8:29 1-3', "yâ eyyuhe'llezîne âmenû", True), say('dizi 8 29 1 3', "eyy ellezî âmene"), say('say 8:29 1-2', "yâ eyyuhe'llezîne", True), say('say 8:29 2-3', "llezîne âmenû", True), say('say 8:29 4-6', "in tettequ'llâhe", True), say('dizi 8 29 5 7', "ittaqâ allâh ce'ale"), say('say 8:29 7-9', "yec'al lekum furqânen", True))
 + ' ' + cumle(say('say 8:29 10-12', "ve yukeffir 'ankum seyyi'âtikum", True), say('say 8:29 13-14', "ve yağfir lekum", True), say('say 8:29 13-15', "ve yağfir lekum ve'llâhu", True), say('dizi 8 29 13 15', "ğafera _ allâh"), say('say 8:29 15-18', "ve'llâhu zu'l-fadli'l-'azîm", True)),
 "Ölçüm xref okunmuş 2 ayet.", "Ölçüm nakarat3 kalıpları: 'eyy _ âmene' süzgeç GEÇER, 'ğafera _ allâh' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'yâ' + 'eyy' + 'ellezî' + PERF + 'in' + IMPF + lafız + IMPF + 'li' + zamir + nekre + 've' + IMPF + ''an' + izafet + 've' + IMPF + 'li' + zamir + 've' + lafız + izafet + belirli", "nida, şart; COND ('in' 4. kelime), VOC ('yâ eyyuhe' 1. kelime)", "أله ×2", "2MP 6 · 3MP 2 · 3MS 3, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "sakınana furkan, kötülüklerin örtülmesi ve bağışlanma; Allah'ın büyük lütuf sahibi oluşu", "—",
 "nidâ (1. kelime); şart → cevap (ayet içi; COND 'in' 4. kelime: 'tettequ' / 'yec'al' (7. kelime)); muhatap 2MP (ayet içi, 'tettequ' 5. kelime); şahıs geçişi yok (ayetler arası); edim geçişi emir → nida, şart (ayetler arası); bölüm kapanışı")
out = ['# ── blok 8:27-29 (2026-12-03) ──', 'MEAL9 = {']
for n in range(27, 30):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M9 = {']
for n in range(27, 30):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL9); M.update(M9)']
open('/home/claude/yamalar/metin_8_27_29.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
