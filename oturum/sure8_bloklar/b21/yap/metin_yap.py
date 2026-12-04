# sûre 8 blok 21 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b21/say2.txt'
os.environ['OLC'] = '/home/claude/b21/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b21')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Ahdi bozanlar; kuvvet hazırlığı; barışa yönelme' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

T = {}
T[59] = ("'yahsebenne' 3MS (adsız; sayı uyumsuz, fiil failden önce; gönderge 'llezîne' 3. kelime — 2. kelime); 'keferû' 3MP (adsız; gönderge 'llezîne' 3. kelime — 4. kelime); 'sebeqû' 3MP (adsız; gönderge 'llezîne' 3. kelime — 5. kelime); 'yu'cizûn' 3MP (adsız; gönderge 'llezîne' 3. kelime — 8. kelime); 'innehum' 3MP eki (adsız; gönderge 'llezîne' 3. kelime — 6. kelime)")
T[60] = ("muhatap 2MP (adsız; 've e'iddû', 'steta'tum', 'turhibûne', 'ta'lemûnehumu', 'tunfiqû' — 1., 4., 10., 19. ve 23. kelime); 'ya'lemuhum' 3MS (adsız; gönderge 'llâhu' 20. kelime — 21. kelime); 'yuveffe' 3MS (adsız; edilgen, naib-i faili 'mâ' 22. kelime; faili (adsız) — 29. kelime); muhatap 2MP (adsız; edilgen, naib-i faili; faili (adsız); 'tuzlemûn' — 33. kelime); "
         "'lehum' 3MP zamiri (adsız; gönderge 8:59 3. kelime — 2. kelime); 'bihî' 3MS zamiri (adsız; gönderge 'mâ' 3. kelime — 11. kelime); muhatap 2MP eki (adsız; 've 'aduvvekum', 'ileykum' — 14. ve 30. kelime); 'dûnihim' 3MP eki (adsız; gönderge 8:59 3. kelime — 17. kelime); 'ta'lemûnehumu' 3MP eki (adsız; gönderge 've âxarîne' 15. kelime; 'ta'lemûnehumu', 'ya'lemuhum' — 19. ve 21. kelime); muhatap 2MP zamiri (adsız; 've entum' — 31. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 58
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

TR59 = "ve lâ yahsebenne'llezîne keferû sebeqû innehum lâ yu'cizûn"
TR60 = "ve e'iddû lehum mâ'steta'tum min quvvetin ve min ribâti'l-xayli turhibûne bihî 'aduvva'llâhi ve 'aduvvekum ve âxarîne min dûnihim lâ ta'lemûnehumu'llâhu ya'lemuhum ve mâ tunfiqû min şey'in fî sebîli'llâhi yuveffe ileykum ve entum lâ tuzlemûn"
ESY = "esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
D = {}
D[59] = blok(59, TR59,
 "'ve' + 'lâ' + IMPF 3MS I. bab + 'n' + 'ellezî' + PERF 3MP I. bab + 3MP + PERF 3MP I. bab + 3MP + 'inne' + 3MP + 'lâ' + IMPF 3MP IV. bab + 3MP",
 "ölçüm edim haber, kip EMPH 1 · NEG 2; 3MP 7 · 3MS 1; bab I. bab ×3 · IV. bab ×1",
 "Ölçüm EMPH 1: 'yahsebenne' (2. kelime); NEG 2: 've lâ' (1. kelime), 'lâ' (7. kelime); 've lâ' (1.) kelimesindeki 've' REM; 'llezîne' (3.) REL; 'innehum' (6.) ACC (okuma). ",
 "Lafız yok, Rab yok; " + ESY + "Ölçüm '{{yıldız yok}}' — satır aynen; n=8 (n z=-0,47); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:58 ن → 8:59 ن); ölçüm '{{harf 38 → harf3 35, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:59 1-8', TR59, True), say('say 8:59 1-5', "ve lâ yahsebenne'llezîne keferû sebeqû", True), say('say 8:59 1-4', "ve lâ yahsebenne'llezîne keferû", True), say('dizi 8 59 1 4', "lâ hasibe ellezî kefera"), say('say 8:59 6-8', "innehum lâ yu'cizûn", True), say('dizi 8 59 6 8', "inne lâ yu'cize")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lâ' + IMPF + 'ellezî' + PERF + PERF + 'inne' + 'lâ' + IMPF",
 "haber; EMPH ('yahsebenne' 2. kelime), NEG ('ve lâ' 1. kelime, 'lâ' 7. kelime)", "3:178 eşi", "3MP 7 · 3MS 1, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "inkâr edenlerin öne geçtiklerini sanmamaları; onların âciz bırakamayışı", "—",
 "şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, şart → haber (ayetler arası)")
D[60] = blok(60, TR60,
 "'ve' + IMPV 2MP IV. bab + 2MP + 'li' + 3MP + 'mâ' + PERF 2MP X. bab + 2MP + 'min' + nekre 'quvve' + 've' + 'min' + 'ribât' + belirli 'xayl' + IMPF 2MP IV. bab + 2MP + 'bi' + 3MS + ''aduvv' + özel ad 'allâh' + 've' + ''aduvv' + 2MP + 've' + çoğul 'âxar' + 'min' + 'dûn' + 3MP + 'lâ' + IMPF 2MP I. bab + 2MP + 3MP + özel ad 'allâh' + IMPF 3MS I. bab + 3MP + 've' + 'mâ' + IMPF 2MP IV. bab + 2MP + 'min' + nekre 'şey'' + 'fî' + 'sebîl' + özel ad 'allâh' + IMPF 3MS II. bab edilgen + 'ilâ' + 2MP + 've' + 2MP + 'lâ' + IMPF 2MP I. bab edilgen + 2MP",
 "ölçüm edim emir, yasak, şart, kip COND 1 · IMPV 1 · NEG 1 · PRO 1; 2MP 15 · 3MP 4 · 3MS 3; bab I. bab ×3 · II. bab ×1 · IV. bab ×3 · X. bab ×1",
 "Ölçüm COND 1: 've mâ' (22. kelime); IMPV 1: 've e'iddû' (1. kelime); NEG 1: 'lâ' (18. kelime); PRO 1: 'lâ' (32. kelime); ölçüm biçim NEHY; 've e'iddû' (1.) kelimesindeki 've' REM; 'lehum' (2.) kelimesindeki 'li' P; 'mâ'steta'tum' içindeki 'mâ' (3.) REL; 'min' (5.) P; 've min' (7.) kelimesindeki 've' CONJ ve 'min' P; 'bihî' (11.) kelimesindeki 'bi' P; 've 'aduvvekum' (14.) ve 've âxarîne' (15.) kelimelerindeki 've' CONJ; 'min' (16.) P; 've mâ' (22.) kelimesindeki 've' REM; 'min' (24.) P; 'fî' (26.) P; 'ileykum' (30.) kelimesindeki 'ilâ' P; 've entum' (31.) kelimesindeki 've' REM (okuma). ",
 "Allah lafzı 13., 20. ve 28. sırada (ölçüm allah z=1,29); Rab yok; " + ESY + "Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak n, z=2,19); n=33 (n z=2,19); ölçüm '{{biçim NEHY}}' — satır aynen; ölçüm '{{EDİLGEN 2/8 fiil, pas z=1,10}}' — satır aynen ('yuveffe' 29. kelime, 'tuzlemûn' 33. kelime); ölçüm '{{sayı işareti أَعَدَّ}}' — satır aynen; ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:59 ن → 8:60 ن); ölçüm '{{simetri \\[3, 2, 30, 1\\]}}' — satır aynen; ölçüm '{{harf 141 → harf3 135, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×3 ('llâhi' 13. / 'llâhu' 20. / 'llâhi' 28. kelime); عدو ×2 (''aduvva' 12. / ''aduvvekum' 14. kelime); علم ×2 ('ta'lemûnehumu' 19. / 'ya'lemuhum' 21. kelime) (okuma). ",
 cumle(say('say 8:60 1-33', TR60, True), say('say 8:60 1-9', "ve e'iddû lehum mâ'steta'tum min quvvetin ve min ribâti'l-xayli", True), say('say 8:60 10-21', "turhibûne bihî 'aduvva'llâhi ve 'aduvvekum ve âxarîne min dûnihim lâ ta'lemûnehumu'llâhu ya'lemuhum", True), say('say 8:60 12-13', "'aduvva'llâhi", True), say('dizi 8 60 12 13', "'aduvv allâh"))
 + ' ' + cumle(say('say 8:60 22-30', "ve mâ tunfiqû min şey'in fî sebîli'llâhi yuveffe ileykum", True), say('dizi 8 60 22 30', "mâ enfeqa min şey' fî sebîl allâh veffâ ilâ"), say('say 8:60 26-28', "fî sebîli'llâhi", True), say('dizi 8 60 26 28', "fî sebîl allâh"), say('say 8:60 29-33', "yuveffe ileykum ve entum lâ tuzlemûn", True), say('dizi 8 60 29 33', "veffâ ilâ _ lâ zaleme"), say('dizi 8 60 29 30', "veffâ ilâ"), say('dizi 8 60 32 33', "lâ zaleme"), say('say 8:60 31-33', "ve entum lâ tuzlemûn", True), say('dizi 8 60 31 33', "_ lâ zaleme")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'fî sebîl allâh' süzgeç GEÇER.", "ayet içi: 'lâ ta'lemûnehumu' / 'ya'lemuhum' — ayetler arası: yok",
 "'ve' + IMPV + 'li' + zamir + 'mâ' + PERF + 'min' + nekre + 've' + 'min' + izafet + belirli + IMPF + 'bi' + zamir + izafet + lafız + 've' + izafet + 've' + çoğul + 'min' + izafet + 'lâ' + IMPF + lafız + IMPF + 've' + 'mâ' + IMPF + 'min' + nekre + 'fî' + izafet + lafız + edilgen IMPF + 'ilâ' + 've' + zamir + 'lâ' + edilgen IMPF",
 "emir, yasak, şart; COND ('ve mâ' 22. kelime), IMPV ('ve e'iddû' 1. kelime), NEG ('lâ' 18. kelime), PRO ('lâ' 32. kelime)", "2:272 eşi; أله ×3, عدو ×2, علم ×2", "2MP 15 · 3MP 4 · 3MS 3, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "onlara karşı güç yettiğince kuvvet ve bağlı atlar hazırlama buyruğu; bununla Allah'ın düşmanının, muhatapların düşmanının ve bilinmeyen başkalarının korkutulması; Allah yolunda infak edilenin tam ödenmesi ve haksızlığa uğratılmama", "—",
 "şart → cevap (ayet içi; COND 'mâ' 22. kelime: 'tunfiqû' / 'yuveffe' (29. kelime)); muhatap 2MP (ayet içi, 've e'iddû' 1. kelime); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → emir, yasak, şart (ayetler arası)")
out = ['# ── blok 8:59-60 (2026-12-03) ──', 'MEAL21 = {']
for n in range(59, 61):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M21 = {']
for n in range(59, 61):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL21); M.update(M21)']
open('/home/claude/yamalar/metin_8_59_60.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
