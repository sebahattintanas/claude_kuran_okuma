# sûre 8 blok 23 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b23/say2.txt'
os.environ['OLC'] = '/home/claude/b23/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b23')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Sayı oranı; esirler' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

T = {}
T[64] = ("'ttebe'ake' 3MS (adsız; gönderge 've meni' 5. kelime — 6. kelime); muhatap 2MS eki (adsız; 'hasbuke', 'ttebe'ake' — 3. ve 6. kelime)")
T[65] = ("muhatap 2MS (adsız; 'harridi' — 3. kelime); 'yekun' 3MS (fiil uyumu; 8. kelime — fail 10. kelime); 'yağlibû' 3MP (adsız; gönderge ''işrûne' 10. kelime — 12. kelime); 'yekun' 3MS (fiil uyumu; 15. kelime — fail 17. kelime; cinsiyet uyumsuz — fail dişil, fiil eril); 'yağlibû' 3MP (adsız; sayı ve cins uyumsuz; gönderge 'mi'etun' 17. kelime — 18. kelime); 'keferû' 3MP (adsız; gönderge 'llezîne' 21. kelime — 22. kelime); 'yefqahûn' 3MP (adsız; gönderge 'qavmun' 24. kelime — 26. kelime); muhatap 2MP eki (adsız; 'minkum', 'minkum' — 9. ve 16. kelime); 'bi-ennehum' 3MP eki (adsız; gönderge 'llezîne' 21. kelime — 23. kelime)")
T[66] = ("'xaffefe' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); 've 'alime' 3MS (adsız; gönderge 'llâhu' 3. kelime — 5. kelime); 'yekun' 3MS (fiil uyumu; 10. kelime — fail 12. kelime; cinsiyet uyumsuz — fail dişil, fiil eril); 'yağlibû' 3MP (adsız; sayı ve cins uyumsuz; gönderge 'mi'etun' 12. kelime — 14. kelime); 'yekun' 3MS (fiil uyumu; 17. kelime — fail 19. kelime); 'yağlibû' 3MP (adsız; gönderge 'elfun' 19. kelime — 20. kelime); muhatap 2MP eki (adsız; ''ankum', 'fîkum', 'minkum', 'minkum' — 4., 7., 11. ve 18. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 63
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

TR64 = "yâ eyyuhe'n-nebiyyu hasbuke'llâhu ve meni'ttebe'ake mine'l-mu'minîn"
TR65 = "yâ eyyuhe'n-nebiyyu harridi'l-mu'minîne 'ale'l-qitâli in yekun minkum 'işrûne sâbirûne yağlibû mi'eteyni ve in yekun minkum mi'etun yağlibû elfen mine'llezîne keferû bi-ennehum qavmun lâ yefqahûn"
TR66 = "el-âne xaffefe'llâhu 'ankum ve 'alime enne fîkum da'fen fe-in yekun minkum mi'etun sâbiratun yağlibû mi'eteyni ve in yekun minkum elfun yağlibû elfeyni bi-izni'llâhi ve'llâhu ma'a's-sâbirîn"
D = {}
D[64] = blok(64, TR64,
 "'yâ' + 'eyy' + belirli 'nebiyy' + 'hasb' + 2MS + özel ad 'allâh' + 've' + 'men' + PERF 3MS VIII. bab + 2MS + 'min' + belirli çoğul etken ortaç 'mu'min'",
 "ölçüm edim nida, kip VOC 1; 2MS 2 · 3MS 1; bab VIII. bab ×1",
 "Ölçüm VOC 1: 'yâ eyyuhe' (1. kelime); ölçüm biçim DIKKAT; 've meni' (5.) kelimesindeki 've' CONJ ve 'men' REL; 'mine' (7.) P (okuma). ",
 "Allah lafzı 4. sırada (ölçüm allah z=1,97); Rab yok; ölçüm '{{esmâ مُؤْمِن 8\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'mine'l-mu'minîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenler) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,97); n=8 (n z=-0,47); ölçüm '{{biçim DIKKAT}}' — satır aynen; ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:63 م → 8:64 ن); ölçüm '{{harf 36 → harf3 36, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:64 1-8', TR64, True), say('say 8:64 1-2', "yâ eyyuhe'n-nebiyyu", True), say('dizi 8 64 1 2', "eyy nebiyy"), say('say 8:64 3-8', "hasbuke'llâhu ve meni'ttebe'ake mine'l-mu'minîn", True), say('say 8:64 3-4', "hasbuke'llâhu", True), say('dizi 8 64 3 4', "hasb allâh"), say('say 8:64 5-8', "ve meni'ttebe'ake mine'l-mu'minîn", True), say('dizi 8 64 5 8', "men ittebe'a min mu'min")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'yâ' + 'eyy' + belirli + izafet + lafız + 've' + 'men' + PERF + 'min' + belirli",
 "nida; VOC ('yâ eyyuhe' 1. kelime)", "—", "2MS 2 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Nebi'ye nidâ; Allah'ın ona ve iman edenlerden ona uyanlara yetmesi", "—",
 "nidâ (1. kelime); muhatap 2MS (ayet içi, 'hasbuke' 3. kelime); şahıs geçişi yok (ayetler arası); edim geçişi şart → nida (ayetler arası); bölüm açılışı")
D[65] = blok(65, TR65,
 "'yâ' + 'eyy' + belirli 'nebiyy' + IMPV 2MS II. bab + belirli çoğul etken ortaç 'mu'min' + ''alâ' + belirli 'qitâl' + 'in' + IMPF 3MS I. bab + 'min' + 2MP + çoğul ''işrûn' + çoğul etken ortaç 'sâbir' + IMPF 3MP I. bab + 3MP + ikil 'mi'e' + 've' + 'in' + IMPF 3MS I. bab + 'min' + 2MP + nekre 'mi'e' + IMPF 3MP I. bab + 3MP + nekre 'elf' + 'min' + 'ellezî' + PERF 3MP I. bab + 3MP + 'bi' + 'enne' + 3MP + nekre 'qavm' + 'lâ' + IMPF 3MP I. bab + 3MP",
 "ölçüm edim emir, nida, şart, kip COND 2 · IMPV 1 · NEG 1 · VOC 1; 2MP 2 · 2MS 1 · 3MP 9 · 3MS 2; bab I. bab ×6 · II. bab ×1",
 "Ölçüm COND 2: 'in' (7. kelime), 've in' (14. kelime); IMPV 1: 'harridi' (3. kelime); NEG 1: 'lâ' (25. kelime); VOC 1: 'yâ eyyuhe' (1. kelime); ölçüm biçim DIKKAT; ''ale' (5.) P; 'minkum' (9.), 'minkum' (16.) kelimelerindeki 'min' P; 've in' (14.) kelimesindeki 've' CONJ; 'mine' (20.) P; 'llezîne' (21.) REL; 'bi-ennehum' (23.) kelimesindeki 'bi' P ve 'enne' ACC (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{esmâ مُؤْمِن 4\\. sırada, ORTA konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' — ölçüm MÜHÜRSÜZ ile uyuşuyor; esma_el kaydı 'degil' — 'harridi'l-mu'minîne', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenler) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=26 (n z=1,44); ölçüm '{{biçim DIKKAT}}' — satır aynen; ölçüm '{{sayı işareti عِشْرُون, أَلْف}}' — satır aynen; ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:64 ن → 8:65 ن); ölçüm '{{simetri \\[4, 7, 14, 1\\]}}' — satır aynen; ölçüm '{{harf 123 → harf3 113, isaret 10}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) غلب ×2 ('yağlibû' 12. / 'yağlibû' 18. kelime); كون ×2 ('yekun' 8. / 'yekun' 15. kelime); مأي ×2 ('mi'eteyni' 13. / 'mi'etun' 17. kelime) (okuma). ",
 cumle(say('say 8:65 1-26', TR65, True), say('say 8:65 1-2', "yâ eyyuhe'n-nebiyyu", True), say('dizi 8 65 1 2', "eyy nebiyy"), say('say 8:65 3-6', "harridi'l-mu'minîne 'ale'l-qitâli", True), say('say 8:65 7-13', "in yekun minkum 'işrûne sâbirûne yağlibû mi'eteyni", True), say('say 8:65 8-9', "yekun minkum", True), say('say 8:65 12-13', "yağlibû mi'eteyni", True), say('say 8:65 12-16', "yağlibû mi'eteyni ve in yekun minkum", True), say('dizi 8 65 12 16', "ğalebu mi'e in kâne min"), say('dizi 8 65 15 17', "kâne min mi'e"))
 + ' ' + cumle(say('say 8:65 14-22', "ve in yekun minkum mi'etun yağlibû elfen mine'llezîne keferû", True), say('say 8:65 14-15', "ve in yekun", True), say('say 8:65 14-16', "ve in yekun minkum", True), say('say 8:65 15-16', "yekun minkum", True), say('say 8:65 15-17', "yekun minkum mi'etun", True), say('say 8:65 16-17', "minkum mi'etun", True), say('say 8:65 20-22', "mine'llezîne keferû", True), say('say 8:65 23-26', "bi-ennehum qavmun lâ yefqahûn", True), say('dizi 8 65 23 26', "enne qavm lâ yefqahu"), say('dizi 8 65 24 26', "qavm lâ yefqahu")),
 "Ölçüm xref okunmuş 1 ayet.", "Ölçüm nakarat3 kalıpları: 'ğalebu mi'e in kâne min' süzgeç GEÇER, 'kâne min mi'e' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'yâ' + 'eyy' + belirli + IMPV + belirli + ''alâ' + belirli + 'in' + IMPF + 'min' + çoğul + çoğul + IMPF + ikil + 've' + 'in' + IMPF + 'min' + nekre + IMPF + nekre + 'min' + 'ellezî' + PERF + 'bi' + 'enne' + nekre + 'lâ' + IMPF",
 "emir, nida, şart; COND ('in' 7. kelime, 've in' 14. kelime), IMPV ('harridi' 3. kelime), NEG ('lâ' 25. kelime), VOC ('yâ eyyuhe' 1. kelime)", "9:127, 59:13 eşi; غلب ×2, كون ×2, مأي ×2", "2MP 2 · 2MS 1 · 3MP 9 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Nebi'ye nidâ; iman edenleri savaşa teşvik buyruğu; sabreden yirmi kişinin iki yüze, yüz kişinin inkâr edenlerden bine üstün gelmesi; onların anlamayan bir kavim oluşu", "—",
 "nidâ (1. kelime); şart → cevap (ayet içi; COND 'in' 7. kelime: 'yekun' / 'yağlibû' (12. kelime)); şart → cevap (ayet içi; COND 'in' 14. kelime: 'yekun' / 'yağlibû' (18. kelime)); muhatap 2MS (ayet içi, 'harridi' 3. kelime); muhatap 2MP (ayet içi, 'minkum' 9. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'harridi' 3. kelime / 'minkum' 9. kelime); muhatap geçişi 2MS → 2MS, 2MP (ayetler arası); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi nida → emir, nida, şart (ayetler arası)")
D[66] = blok(66, TR66,
 "belirli 'el-ân' + PERF 3MS II. bab + özel ad 'allâh' + ''an' + 2MP + 've' + PERF 3MS I. bab + 'enne' + 'fî' + 2MP + nekre 'da'f' + 'fe' + 'in' + IMPF 3MS I. bab + 'min' + 2MP + nekre 'mi'e' + nekre etken ortaç 'sâbira' + IMPF 3MP I. bab + 3MP + ikil 'mi'e' + 've' + 'in' + IMPF 3MS I. bab + 'min' + 2MP + nekre 'elf' + IMPF 3MP I. bab + 3MP + ikil 'elf' + 'bi' + 'izn' + özel ad 'allâh' + 've' + özel ad 'allâh' + 'ma'a' + belirli çoğul etken ortaç 'sâbir'",
 "ölçüm edim şart, kip COND 2; 2MP 4 · 3MP 4 · 3MS 4; bab I. bab ×5 · II. bab ×1",
 "Ölçüm COND 2: 'fe-in' (9. kelime), 've in' (16. kelime); ''ankum' (4.) kelimesindeki ''an' P; 've 'alime' (5.) kelimesindeki 've' CONJ; 'enne' (6.) ACC; 'fîkum' (7.) kelimesindeki 'fî' P; 'fe-in' (9.) kelimesindeki 'fe' REM; 'minkum' (11.), 'minkum' (18.) kelimelerindeki 'min' P; 've in' (16.) kelimesindeki 've' CONJ; 'bi-izni' (22.) kelimesindeki 'bi' P; 've'llâhu' (24.) kelimesindeki 've' REM; 'ma'a' (25.) LOC (okuma). ",
 "Allah lafzı 3., 23. ve 24. sırada (ölçüm allah z=1,78); Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,78); n=26 (n z=1,44); ölçüm '{{sayı işareti أَلْف, أَلْف}}' — satır aynen; ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (8:65 ن → 8:66 ن); ölçüm '{{simetri \\[4, 9, 16, 1\\]}}' — satır aynen; ölçüm '{{harf 117 → harf3 106, isaret 11}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) ألف ×2 ('elfun' 19. / 'elfeyni' 21. kelime); أله ×3 ('llâhu' 3. / 'llâhi' 23. / 'llâhu' 24. kelime); صبر ×2 ('sâbiratun' 13. / 's-sâbirîn' 26. kelime); غلب ×2 ('yağlibû' 14. / 'yağlibû' 20. kelime); كون ×2 ('yekun' 10. / 'yekun' 17. kelime); مأي ×2 ('mi'etun' 12. / 'mi'eteyni' 15. kelime) (okuma). ",
 cumle(say('say 8:66 1-26', TR66, True), say('say 8:66 1-4', "el-âne xaffefe'llâhu 'ankum", True), say('say 8:66 5-8', "ve 'alime enne fîkum da'fen", True), say('say 8:66 9-15', "fe-in yekun minkum mi'etun sâbiratun yağlibû mi'eteyni", True), say('say 8:66 10-11', "yekun minkum", True), say('say 8:66 10-12', "yekun minkum mi'etun", True), say('say 8:66 11-12', "minkum mi'etun", True), say('dizi 8 66 10 12', "kâne min mi'e"), say('say 8:66 14-15', "yağlibû mi'eteyni", True), say('say 8:66 14-18', "yağlibû mi'eteyni ve in yekun minkum", True), say('dizi 8 66 14 18', "ğalebu mi'e in kâne min"))
 + ' ' + cumle(say('say 8:66 16-23', "ve in yekun minkum elfun yağlibû elfeyni bi-izni'llâhi", True), say('say 8:66 16-17', "ve in yekun", True), say('say 8:66 16-18', "ve in yekun minkum", True), say('say 8:66 17-18', "yekun minkum", True), say('say 8:66 22-26', "bi-izni'llâhi ve'llâhu ma'a's-sâbirîn", True), say('dizi 8 66 22 26', "izn allâh allâh ma'a sâbir"), say('say 8:66 22-23', "bi-izni'llâhi", True), say('say 8:66 24-26', "ve'llâhu ma'a's-sâbirîn", True), say('dizi 8 66 24 26', "allâh ma'a sâbir")),
 "Ölçüm xref 2:249 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıpları: 'ğalebu mi'e in kâne min' süzgeç GEÇER, 'allâh ma'a sâbir' süzgeç GEÇMEZ, 'kâne min mi'e' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "belirli + PERF + lafız + ''an' + 've' + PERF + 'enne' + 'fî' + nekre + 'fe' + 'in' + IMPF + 'min' + nekre + nekre + IMPF + ikil + 've' + 'in' + IMPF + 'min' + nekre + IMPF + ikil + 'bi' + izafet + lafız + 've' + lafız + 'ma'a' + belirli",
 "şart; COND ('fe-in' 9. kelime, 've in' 16. kelime)", "2:249 eşi; ألف ×2, أله ×3, صبر ×2, غلب ×2, كون ×2, مأي ×2", "2MP 4 · 3MP 4 · 3MS 4, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'ın hafifletmesi ve zayıflığı bilmesi; sabreden yüz kişinin iki yüze, bin kişinin Allah'ın izniyle iki bine üstün gelmesi; Allah'ın sabredenlerle beraber oluşu", "—",
 "şart → cevap (ayet içi; COND 'in' 9. kelime: 'yekun' / 'yağlibû' (14. kelime)); şart → cevap (ayet içi; COND 'in' 16. kelime: 'yekun' / 'yağlibû' (20. kelime)); muhatap 2MP (ayet içi, ''ankum' 4. kelime); muhatap geçişi 2MS, 2MP → 2MP (ayetler arası); şahıs geçişi yok (ayetler arası); edim geçişi emir, nida, şart → şart (ayetler arası)")
out = ['# ── blok 8:64-66 (2026-12-03) ──', 'MEAL23 = {']
for n in range(64, 67):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M23 = {']
for n in range(64, 67):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL23); M.update(M23)']
open('/home/claude/yamalar/metin_8_64_66.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
