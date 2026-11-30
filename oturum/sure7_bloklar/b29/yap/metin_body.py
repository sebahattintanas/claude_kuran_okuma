# sûre 7 blok 29 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b29/say2.txt'
os.environ['OLC'] = '/home/claude/b29/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b29')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Mûsâ Firavun'a; asa ve el; sihirbazlar' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0))
_AK2 = _esc(re.search(r'aktör: adlı .*?rol meful\+muhatap\)', _OL[1]).group(0))
_AK3 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[2]).group(0))
_ES5 = _esc(re.search(r'esmâ \S+ 6\. sırada, SON konum, MÜHÜRSÜZ', _OL[4]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

KP = "sayı uyumsuz, topluluk anlamı; "
T = {}
T[103] = ("konuşan 1P (adsız; 'be'asnâ' — 2. kelime); konuşan 1P eki (adsız; 'bi-âyâtinâ' — 6. kelime); 'ba'dihim' 3MP eki (adsız; gönderge 7:101 9. kelime, 4. kelime); 'mele'ihî' 3MS eki (adsız; gönderge 'fir'avne' 8. kelime, 9. kelime); "
          "'fe-zalemû' 3MP (adsız; " + KP + "gönderge 'mele'ihî' 9. kelime, 10. kelime); 'bihâ' 3FS eki (adsız; gönderge 'bi-âyâtinâ' 6. kelime, 11. kelime); muhatap 2MS (adsız; 'fe'nzur' — 12. kelime); 'kâne' 3MS (fiil uyumu; cinsiyet farkı; 14. kelime — fail 15. kelime)")
T[104] = ("'ve qâle' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); konuşan 1S eki (adsız; söz içi; 'innî' — 4. kelime)")
T[105] = ("konuşan 1S (adsız; söz içi; 'eqûle', 'ci'tukum' — 5. ve 11. kelime); konuşan 1S eki (adsız; söz içi; 'ma'iye' — 16. kelime); muhatap 2MP eki (adsız; söz içi; 'ci'tukum', 'rabbikum' — 11. ve 14. kelime); muhatap 2MS (adsız; söz içi; 'fe-ersil' — 15. kelime)")
T[106] = ("'qâle' 3MS (adsız; gönderge 7:104 3. kelime, 1. kelime); muhatap 2MS (adsız; söz içi; 'kunte', 'ci'te', 'fe'ti', 'kunte' — 3., 4., 6. ve 9. kelime); "
          "'bihâ' 3FS eki (adsız; söz içi; gönderge 'bi-âyetin' 5. kelime, 7. kelime)")
T[107] = ("'fe-elqâ' 3MS (adsız; gönderge 7:104 2. kelime, 1. kelime); ''asâhu' 3MS eki (adsız; gönderge 7:104 2. kelime, 2. kelime); 'hiye' 3FS zamiri (adsız; cinsiyet farkı; gönderge ''asâhu' 2. kelime, 4. kelime)")
T[108] = ("'ve neza'a' 3MS (adsız; gönderge 7:104 2. kelime, 1. kelime); 'yedehû' 3MS eki (adsız; gönderge 7:104 2. kelime, 2. kelime); 'hiye' 3FS zamiri (adsız; gönderge 'yedehû' 2. kelime, 4. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 102
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[103] = blok(103, "summe be'asnâ min ba'dihim mûsâ bi-âyâtinâ ilâ fir'avne ve mele'ihî fe-zalemû bihâ fe'nzur keyfe kâne 'âqibetu'l-mufsidîn",
 "'summe' + PERF 1P I. bab + 1P + 'min' + 'ba'd' + 3MP + özel ad 'mûsâ' + 'bi' + çoğul 'âye' + 1P + 'ilâ' + özel ad 'fir'avn' + 've' + 'mele'' + 3MS + 'fe' + PERF 3MP I. bab + 'bi' + 3FS + 'fe' + IMPV 2MS I. bab + 'keyfe' + PERF 3MS I. bab + ''âqibe' + belirli çoğul etken ortaç 'mufsid'",
 "ölçüm edim emir, kip IMPV 1; 1P 3 · 2MS 1 · 3FS 1 · 3MP 3 · 3MS 2; bab I. bab ×4",
 "Ölçüm IMPV 1: 'fe'nzur' (12. kelime); 'summe' (1.) CONJ; 've mele'ihî' (9.) kelimesindeki 've' CONJ; 'fe-zalemû' (10.) ve 'fe'nzur' (12.) kelimelerindeki 'fe' REM (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=16 (n z=0,38); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:102 ن → 7:103 ن); ölçüm '{{simetri \\[3, 1, 5, 1\\]}}' — satır aynen; ölçüm '{{harf 76 → harf3 71, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "", cumle(say('say 7:103 1-9', "summe be'asnâ min ba'dihim mûsâ bi-âyâtinâ ilâ fir'avne ve mele'ihî", True), say('say 7:103 3-4', "min ba'dihim", True), say('say 7:103 5-6', "mûsâ bi-âyâtinâ", True) + " (--medde 6 ayet: 'bi-âyâtinâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 7:103 5-8', "mûsâ bi-âyâtinâ ilâ fir'avne", True), say('say 7:103 6-9', "bi-âyâtinâ ilâ fir'avne ve mele'ihî", True), say('dizi 7 103 5 9', "mûsâ âye ilâ fir'avn mele'"))
 + ' ' + cumle(say('say 7:103 10-11', "fe-zalemû bihâ", True), say('say 7:103 12-16', "fe'nzur keyfe kâne 'âqibetu'l-mufsidîn", True), say('dizi 7 103 12 16', "nazara keyfe kâne 'âqibe mufsid"), say('say 7:103 12-15', "fe'nzur keyfe kâne 'âqibetu", True), say('dizi 7 103 12 15', "nazara keyfe kâne 'âqibe"), say('say 7:103 13-16', "keyfe kâne 'âqibetu'l-mufsidîn", True)),
 "Ölçüm xref 7:86 (basılmış), 27:14 (basılmış).", "Ölçüm nakarat3 kalıbı: 'nazara keyfe kâne 'âqibe mufsid' süzgeç GEÇER; 'nazara keyfe kâne 'âqibe' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'summe' + PERF + 'min' + izafet + özel ad + 'bi' + izafet + 'ilâ' + özel ad + 've' + izafet + 'fe' + PERF + 'bi' + 'fe' + IMPV + 'keyfe' + PERF + izafet + belirli", "emir; IMPV ('fe'nzur' 12. kelime)", "—", "1P 3 · 2MS 1 · 3FS 1 · 3MP 3 · 3MS 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (5. kelime; ölçüm rol meful), 'fir'avne' (8. kelime; ölçüm rol mecrur)", "Mûsâ'nın âyetlerle Firavun'a ve ileri gelenlerine gönderilişi; âyetlere zulüm; bozguncuların sonuna bakış", "—",
 "bölüm açılışı; muhatap 2MS (ayet içi, 'fe'nzur' 12. kelime — hitap); şahıs sayısında toplam farkı (1P 2 · 3. şahıs 5 — ölçüm baskın 1); şahıs geçişi yok (ayetler arası); edim geçişi şart → emir (ayetler arası)")
D[104] = blok(104, "ve qâle mûsâ yâ fir'avnu innî rasûlun min rabbi'l-'âlemîn",
 "'ve' + PERF 3MS I. bab + özel ad 'mûsâ' + 'yâ' + özel ad 'fir'avn' + 'inne' + 1S + nekre 'rasûl' + 'min' + 'rabb' + belirli çoğul ''âlem'",
 "ölçüm edim nida, kip VOC 1; 1S 1 · 3MS 1; bab I. bab ×1",
 "Ölçüm VOC 1: 'yâ fir'avnu' (3. kelime; 'yâ'); 've qâle' (1.) kelimesindeki 've' CONJ; 'innî' (4.) ACC (okuma). ",
 "Allah lafzı yok; Rab 7. sırada (ölçüm rab z=2,34); esmâ yok (ölçüm); ölçüm '{{" + _AK2 + "}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak rab, z=2,34); n=8 (n z=-0,47); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:103 ن → 7:104 ن); ölçüm '{{harf 33 → harf3 32, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm '{{İÇ düğüm 2}}' — satır aynen.",
 "", cumle(say('say 7:104 1-2', "ve qâle mûsâ", True), say('say 7:104 4-8', "innî rasûlun min rabbi'l-'âlemîn", True), say('say 7:104 4-5', "innî rasûlun", True), say('say 7:104 5-8', "rasûlun min rabbi'l-'âlemîn", True), say('dizi 7 104 5 8', "rasûl min rabb 'âlem"), say('say 7:104 7-8', "rabbi'l-'âlemîn", True)),
 "Ölçüm xref 7:61 (basılmış), 7:67 (basılmış), 26:16 (basılmış), 43:46 (basılmış).", "Ölçüm nakarat3 kalıbı: 'rasûl min rabb 'âlem' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + özel ad + 'yâ' + özel ad + 'inne' + nekre + 'min' + izafet + belirli", "nida; VOC ('yâ fir'avnu' 3. kelime)", "—", "1S 1 · 3MS 1, sahset ['1', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (2. kelime; ölçüm rol fail+konusan), 'fir'avnu' (3. kelime; ölçüm rol meful+muhatap)", "Mûsâ'nın Firavun'a âlemlerin Rabbinden elçi oluşunu bildirmesi", "'yâ fir'avnu innî rasûlun min rabbi'l-'âlemîn' (söz içi, 3-8. kelime; ayet sonunda kapanmıyor)",
 "söz açılır (3. kelime); şahıs sayısında beraberlik (1S 1 · 3. şahıs 1 — ölçüm baskın 3); şahıs geçişi 1 → 3 (ayetler arası); edim geçişi emir → nida (ayetler arası)")
D[105] = blok(105, "haqîqun 'alâ en lâ eqûle 'ala'llâhi illa'l-haqqa qad ci'tukum bi-beyyinetin min rabbikum fe-ersil ma'iye benî isrâ'îl",
 "nekre 'haqîq' + ''alâ' + 'en' + 'lâ' + IMPF 1S I. bab + ''alâ' + 'allâh' + 'illâ' + belirli 'haqq' + 'qad' + PERF 1S I. bab + 1S + 2MP + 'bi' + nekre 'beyyine' + 'min' + 'rabb' + 2MP + 'fe' + IMPV 2MS IV. bab + 'ma'a' + 1S + çoğul 'bunayy' + özel ad 'isrâ'îl'",
 "ölçüm edim emir, kip CERT 1 · IMPV 1 · NEG 1 · RES 1; 1S 4 · 2MP 2 · 2MS 1; bab I. bab ×2 · IV. bab ×1",
 "Ölçüm CERT 1: 'qad' (10. kelime); IMPV 1: 'fe-ersil' (15. kelime); NEG 1: 'lâ' (4. kelime); RES 1: 'illâ' (8. kelime); ölçüm biçim HASR; 'en' (3.) SUB; 'fe-ersil' (15.) kelimesindeki 'fe' CAUS; 'ma'iye' (16.) LOC (okuma). ",
 "Allah lafzı 7. sırada (ölçüm allah z=0,58); Rab 14. sırada (ölçüm rab z=0,86); esmâ yok (ölçüm); ölçüm '{{" + _AK3 + "}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak rab, z=0,86; kafiye kırığı); n=18 (n z=0,59); ölçüm '{{fâsıla " + _F[2] + " → ل, ل sınıfı — KAFİYE KIRILMASI}}' — satır aynen (7:104 ن → 7:105 ل); ölçüm '{{simetri \\[3, 2, 6, 1\\]}}' — satır aynen; ölçüm '{{harf 66 → harf3 64, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 6}}' — satır aynen; ölçüm '{{İÇ düğüm 3}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) حقق ×2 ('haqîqun' 1. / 'l-haqqa' 9. kelime) (okuma). ",
 cumle(say('say 7:105 1-9', "haqîqun 'alâ en lâ eqûle 'ala'llâhi illa'l-haqqa", True), say('say 7:105 3-9', "en lâ eqûle 'ala'llâhi illa'l-haqqa", True), say('dizi 7 105 3 9', "en lâ qâle 'alâ allâh illâ haqq"), say('say 7:105 5-7', "eqûle 'ala'llâhi", True), say('dizi 7 105 5 7', "qâle 'alâ allâh"), say('say 7:105 6-9', "'ala'llâhi illa'l-haqqa", True))
 + ' ' + cumle(say('say 7:105 10-14', "qad ci'tukum bi-beyyinetin min rabbikum", True), say('dizi 7 105 10 14', "qad câ'e beyyine min rabb"), say('say 7:105 13-14', "min rabbikum", True), say('say 7:105 15-18', "fe-ersil ma'iye benî isrâ'îl", True), say('dizi 7 105 15 18', "ersele ma'a bunayy isrâ'îl"), say('dizi 7 105 14 18', "rabb ersele ma'a bunayy isrâ'îl"), say('say 7:105 17-18', "benî isrâ'îl", True)),
 "Ölçüm xref 4:171 (basılmış), 6:157 (basılmış), 7:73 (basılmış), 7:85 (basılmış), 20:47 (emsal olarak basıldı), 40:28 (emsal olarak basıldı), 40:66 (basılmış), okunmuş 1 ayet ve okunmamış 1 ayet (sûre içi 1).",
 "Ölçüm nakarat3 kalıbı: 'en lâ qâle 'alâ allâh illâ haqq' süzgeç GEÇER; 'qad câ'e beyyine min rabb' süzgeç GEÇER; 'qâle 'alâ allâh' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "nekre + ''alâ' + 'en' + 'lâ' + IMPF + ''alâ' + lafız + 'illâ' + belirli + 'qad' + PERF + 'bi' + nekre + 'min' + izafet + 'fe' + IMPV + 'ma'a' + izafet + özel ad", "emir; CERT ('qad' 10. kelime), IMPV ('fe-ersil' 15. kelime), NEG ('lâ' 4. kelime), RES ('illâ' 8. kelime)", "40:28 eşi, 20:47 eşi, حقق ×2", "1S 4 · 2MP 2 · 2MS 1, sahset ['1', '2'], iltifât 0",
 "aktör adlı 'isrâ'îl' (18. kelime; ölçüm rol mecrur)", "Allah hakkında yalnız hakkı söyleme gerekliliği; Rabden apaçık delil getirilişi; İsrâiloğullarının gönderilmesi isteği", "söz sürüyor (7:104 3. kelimeden; 1-18. kelime)",
 "söz kapanır (18. kelime); şahıs sayısında toplam farkı (1. şahıs 4 · 2. şahıs 3 — kelime başına 3 / 3; ölçüm baskın 1); muhatap geçişi 2MP → 2MS (ayet içi, 'ci'tukum' / 'fe-ersil'); cevap edatı kapsam dışı (morph CAUS 'fe-ersil' 15. kelime — sebebiyye); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi nida → emir (ayetler arası)")
D[106] = blok(106, "qâle in kunte ci'te bi-âyetin fe'ti bihâ in kunte mine's-sâdiqîn",
 "PERF 3MS I. bab + 'in' + PERF 2MS I. bab + 2MS + PERF 2MS I. bab + 2MS + 'bi' + nekre 'âye' + 'fe' + IMPV 2MS I. bab + 'bi' + 3FS + 'in' + PERF 2MS I. bab + 2MS + 'min' + belirli çoğul etken ortaç 'sâdiq'",
 "ölçüm edim emir, şart, kip COND 2 · IMPV 1; 2MS 7 · 3FS 1 · 3MS 1; bab I. bab ×5",
 "Ölçüm COND 2: 'in' (2. kelime), 'in' (8. kelime); IMPV 1: 'fe'ti' (6. kelime); 'fe'ti' (6.) kelimesindeki 'fe' RSLT (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:105 ل → 7:106 ن); ölçüm '{{simetri \\[3, 2, 8, 1\\]}}' — satır aynen; ölçüm '{{harf 37 → harf3 36, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) كون ×2 ('kunte' 3. / 'kunte' 9. kelime) (okuma). ",
 cumle(say('say 7:106 2-5', "in kunte ci'te bi-âyetin", True), say('say 7:106 6-7', "fe'ti bihâ", True), say('say 7:106 6-11', "fe'ti bihâ in kunte mine's-sâdiqîn", True), say('dizi 7 106 6 11', "etâ _ in kâne min sâdiq"))
 + ' ' + cumle(say('say 7:106 8-11', "in kunte mine's-sâdiqîn", True), say('dizi 7 106 8 11', "in kâne min sâdiq"), say('dizi 7 106 8 10', "in kâne min")),
 "Ölçüm xref 26:31 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'in kâne min sâdiq' süzgeç GEÇER; 'in kâne min' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "PERF + 'in' + PERF + PERF + 'bi' + nekre + 'fe' + IMPV + 'bi' + 'in' + PERF + 'min' + belirli", "emir, şart; COND ('in' 2. kelime, 'in' 8. kelime), IMPV ('fe'ti' 6. kelime)", "26:31 eşi, كون ×2", "2MS 7 · 3FS 1 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Firavun'un getirilen âyeti göstermesini istemesi; doğruluk şartı", "'in kunte ci'te bi-âyetin fe'ti bihâ in kunte mine's-sâdiqîn' (söz içi, 2-11. kelime)",
 "söz açılır (2. kelime); söz kapanır (11. kelime, ayet içi); şart → cevap (ayet içi; COND 'in' 2. kelime: 'in kunte ci'te bi-âyetin' / 'fe'ti' (6. kelime) — cevap 'fe' edatı); şart → cevap (ayet içi; COND 'in' 8. kelime: 'in kunte mine's-sâdiqîn' / 'fe'ti' (6. kelime) — cevap önde); şahıs geçişi 1 → 2 (ayetler arası); edim geçişi emir → emir, şart (ayetler arası)")
D[107] = blok(107, "fe-elqâ 'asâhu fe-izâ hiye su'bânun mubîn",
 "'fe' + PERF 3MS IV. bab + ''asâ' + 3MS + 'fe' + 'izâ' + 3FS + nekre 'su'bân' + nekre etken ortaç 'mubîn'",
 "ölçüm edim haber, kip yok; 3FS 1 · 3MS 2; bab IV. bab ×1",
 "'fe-elqâ' (1.) kelimesindeki 'fe' REM; 'fe-izâ' (3.) kelimesindeki 'fe' CONJ; 'fe-izâ' (3.) kelimesindeki 'izâ' SUR (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{" + _ES5 + "}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'su'bânun mubîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (yılanın sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=6 (n z=-0,68); ölçüm '{{fâsıla " + _F[4] + " → ن, N sınıfı}}' — satır aynen (7:106 ن → 7:107 ن); ölçüm '{{harf 26 → harf3 24, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm esit2 26:32 (oran 1,0000, kademe TAM).",
 "", cumle(say('say 7:107 1-6', "fe-elqâ 'asâhu fe-izâ hiye su'bânun mubîn", True), say('dizi 7 107 1 6', "elqâ 'asâ izâ _ su'bân mubîn"), say('say 7:107 1-2', "fe-elqâ 'asâhu", True), say('say 7:107 3-6', "fe-izâ hiye su'bânun mubîn", True), say('say 7:107 3-4', "fe-izâ hiye", True), say('dizi 7 107 3 4', "izâ _")),
 "Ölçüm xref 26:32 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + PERF + izafet + 'fe' + 'izâ' + zamir + nekre + nekre", "haber; kip yok", "26:32 eşi, 26:33 eşi", "3FS 1 · 3MS 2, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "Mûsâ'nın asasını atışı; asanın apaçık bir yılana dönüşü", "—",
 "şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, şart → haber (ayetler arası)")
D[108] = blok(108, "ve neza'a yedehû fe-izâ hiye beydâ'u li'n-nâzirîn",
 "'ve' + PERF 3MS I. bab + 'yed' + 3MS + 'fe' + 'izâ' + 3FS + 'ebyad' + 'li' + belirli çoğul etken ortaç 'nâzir'",
 "ölçüm edim haber, kip yok; 3FS 1 · 3MS 2; bab I. bab ×1",
 "'ve neza'a' (1.) kelimesindeki 've' REM; 'fe-izâ' (3.) kelimesindeki 'fe' CONJ; 'fe-izâ' (3.) kelimesindeki 'izâ' SUR (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=6 (n z=-0,68); ölçüm '{{fâsıla " + _F[5] + " → ن, N sınıfı}}' — satır aynen (7:107 ن → 7:108 ن); ölçüm '{{harf 26 → harf3 25, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm esit2 26:33 (oran 0,9787, kademe YAKIN).",
 "", cumle(say('say 7:108 1-6', "ve neza'a yedehû fe-izâ hiye beydâ'u li'n-nâzirîn", True), say('dizi 7 108 1 6', "neza'a yed izâ _ ebyad nâzir"), say('say 7:108 1-2', "ve neza'a yedehû", True), say('say 7:108 3-6', "fe-izâ hiye beydâ'u li'n-nâzirîn", True), say('say 7:108 3-4', "fe-izâ hiye", True), say('dizi 7 108 3 4', "izâ _")),
 "Ölçüm xref 26:33 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + izafet + 'fe' + 'izâ' + zamir + 'ebyad' + 'li' + belirli", "haber; kip yok", "26:33 eşi, 26:32 eşi", "3FS 1 · 3MS 2, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "Mûsâ'nın elini çıkarışı; elin bakanlara bembeyaz görünüşü", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)", b="B3 'yedehû' (2. kelime).")
out = ['# ── blok 7:103-108 (2026-11-30) ──', 'MEAL29 = {']
for n in range(103, 109):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M29 = {']
for n in range(103, 109):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL29); M.update(M29)']
open('/home/claude/yamalar/metin_7_103_108.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
