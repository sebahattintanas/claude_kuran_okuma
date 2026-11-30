# sûre 7 blok 35 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b35/say2.txt'
os.environ['OLC'] = '/home/claude/b35/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b35')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Denizi geçiş; Mûsâ'nın buluşması; levhalar' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol fail\+muhatap\)', _OL[0]).group(0))
_AK4 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[3]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[138] = ("konuşan 1P (adsız; 've câveznâ' — 1. kelime); 'fe-etev' 3MP (adsız; gönderge 'bi-benî' 2. kelime, 5. kelime); 'ya'kufûne' 3MP (adsız; gönderge 'qavmin' 7. kelime, 8. kelime); 'lehum' 3MP eki (adsız; gönderge 'qavmin' 7. kelime, 11. kelime); 'lehum' 3MP eki (adsız; söz içi; gönderge 'qavmin' 7. kelime, 18. kelime); 'qâlû' 3MP (adsız; gönderge 'bi-benî' 2. kelime, 12. kelime); "
          "muhatap 2MS (adsız; söz içi; 'ic'al' — 14. kelime); konuşan 1P eki (adsız; söz içi; 'lenâ' — 15. kelime); 'qâle' 3MS (adsız; gönderge 'mûsâ' 13. kelime, 20. kelime); muhatap 2MP eki (adsız; söz içi; 'innekum' — 21. kelime); muhatap 2MP (adsız; söz içi; 'techelûn' — 23. kelime)")
T[139] = ("'hum' 3MP zamiri (adsız; söz içi; gönderge 'hâ'ulâ'i' 2. kelime, 5. kelime); 'fîhi' 3MS eki (adsız; söz içi; gönderge 'mâ' 4. kelime, 6. kelime); 'kânû', 'ya'melûn' 3MP (adsız; söz içi; gönderge 'hâ'ulâ'i' 2. kelime — 9. ve 10. kelime)")
T[140] = ("'qâle' 3MS (adsız; gönderge 7:138 13. kelime, 1. kelime); konuşan 1S (adsız; söz içi; 'ebğîkum' — 4. kelime); muhatap 2MP eki (adsız; söz içi; 'ebğîkum', 'faddalekum' — 4. ve 7. kelime); 'huve' 3MS zamiri (adsız; söz içi; gönderge 'llâhi' 3. kelime, 6. kelime); 'faddalekum' 3MS (adsız; söz içi; gönderge 'llâhi' 3. kelime, 7. kelime)")
T[141] = ("konuşan 1P (adsız; 'enceynâkum' — 2. kelime); muhatap 2MP eki (adsız; 'enceynâkum', 'yesûmûnekum', 'ebnâ'ekum', 'nisâ'ekum', 'rabbikum' — 2., 6., 10., 12. ve 17. kelime); 'yesûmûnekum', 'yuqattilûne', 've yestahyûne' 3MP (adsız; gönderge 'âli' 4. kelime — 6., 9. ve 11. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 137
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[138] = blok(138, "ve câveznâ bi-benî isrâ'île'l-bahra fe-etev 'alâ qavmin ya'kufûne 'alâ asnâmin lehum qâlû yâ mûsâ ic'al lenâ ilâhen kemâ lehum âlihetun qâle innekum qavmun techelûn",
 "'ve' + PERF 1P III. bab + 1P + 'bi' + çoğul 'bunayy' + özel ad 'isrâ'îl' + belirli 'bahr' + 'fe' + PERF 3MP I. bab + ''alâ' + nekre 'qavm' + IMPF 3MP I. bab + ''alâ' + nekre çoğul 'asnâm' + 'li' + 3MP + PERF 3MP I. bab + 'yâ' + özel ad 'mûsâ' + IMPV 2MS I. bab + 'li' + 1P + nekre 'ilâh' + 'ke' + 'mâ' + 'li' + 3MP + nekre çoğul 'ilâh' + PERF 3MS I. bab + 'inne' + 2MP + nekre 'qavm' + IMPF 2MP I. bab",
 "ölçüm edim emir, nida, kip IMPV 1 · VOC 1; 1P 3 · 2MP 3 · 2MS 1 · 3MP 8 · 3MS 1; bab I. bab ×6 · III. bab ×1",
 "Ölçüm IMPV 1: 'ic'al' (14. kelime); VOC 1: 'yâ mûsâ' (13. kelime; 'yâ'); 've câveznâ' (1.) kelimesindeki 've' CONJ; 'fe-etev' (5.) kelimesindeki 'fe' REM; 'kemâ' (17.) kelimesindeki 'mâ' SUB; 'innekum' (21.) ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=23 (n z=1,12); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:137 ن → 7:138 ن); ölçüm '{{simetri \\[3, 6, 21, 1\\]}}' — satır aynen; ölçüm '{{harf 106 → harf3 97, isaret 9}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('ilâhen' 16. / 'âlihetun' 19. kelime); قول ×2 ('qâlû' 12. / 'qâle' 20. kelime); قوم ×2 ('qavmin' 7. / 'qavmun' 22. kelime) (okuma). ",
 cumle(say('say 7:138 1-4', "ve câveznâ bi-benî isrâ'île'l-bahra", True), say('dizi 7 138 1 4', "câveze bunayy isrâ'îl bahr"), say('say 7:138 5-11', "fe-etev 'alâ qavmin ya'kufûne 'alâ asnâmin lehum", True))
 + ' ' + cumle(say('say 7:138 14-19', "ic'al lenâ ilâhen kemâ lehum âlihetun", True), say('say 7:138 21-23', "innekum qavmun techelûn", True)),
 "Ölçüm xref 10:90 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + 'bi' + izafet + özel ad + belirli + 'fe' + PERF + ''alâ' + nekre + IMPF + ''alâ' + nekre + 'li' + PERF + 'yâ' + özel ad + IMPV + 'li' + nekre + 'ke' + 'mâ' + 'li' + nekre + PERF + 'inne' + nekre + IMPF", "emir, nida; IMPV ('ic'al' 14. kelime), VOC ('yâ mûsâ' 13. kelime)", "10:90 eşi, أله ×2, قول ×2, قوم ×2", "1P 3 · 2MP 3 · 2MS 1 · 3MP 8 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'isrâ'île' (3. kelime; ölçüm rol mecrur), 'mûsâ' (13. kelime; ölçüm rol fail+muhatap)", "İsrâiloğullarının denizden geçirilişi; putlara kapanan bir kavme varış; kendilerine de ilâh isteyişleri ve Mûsâ'nın cevabı", "'yâ mûsâ ic'al lenâ ilâhen kemâ lehum âlihetun' (söz içi, 13-19. kelime); 'innekum qavmun techelûn' (söz içi, 21-23. kelime; ayet sonunda kapanmıyor)",
 "bölüm açılışı; söz açılır (13. kelime); söz kapanır (19. kelime, ayet içi); söz açılır (21. kelime); muhatap 2MS (ayet içi, 'yâ mûsâ' 13. kelime — hitap); muhatap geçişi 2MS → 2MP (ayet içi, 'ic'al' / 'innekum'); şahıs geçişi yok (ayetler arası); edim geçişi haber → emir, nida (ayetler arası)", k="K1 'l-bahra' (4. kelime).")
D[139] = blok(139, "inne hâ'ulâ'i mutebberun mâ hum fîhi ve bâtılun mâ kânû ya'melûn",
 "'inne' + 'hâ' + 'ulâ'' + nekre edilgen ortaç 'mutebber' + 'mâ' + 3MP + 'fî' + 3MS + 've' + nekre etken ortaç 'bâtıl' + 'mâ' + PERF 3MP I. bab + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok, biçim DIKKAT; 3MP 5 · 3MS 1; bab I. bab ×2",
 "Ölçüm kip yok; ölçüm biçim DIKKAT; 'inne' (1.) ACC; 'hâ'ulâ'i' (2.) ATT ve DEM; 'mâ' (4.) REL; 've bâtılun' (7.) kelimesindeki 've' CONJ; 'mâ' (8.) REL (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:138 ن → 7:139 ن); ölçüm '{{simetri \\[4, 1, 5, 1\\]}}' — satır aynen; ölçüm '{{harf 38 → harf3 35, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "", cumle(say('say 7:139 1-6', "inne hâ'ulâ'i mutebberun mâ hum fîhi", True), say('say 7:139 7-10', "ve bâtılun mâ kânû ya'melûn", True), say('dizi 7 139 6 10', "fî bâtıl mâ kâne 'amile"), say('say 7:139 8-10', "mâ kânû ya'melûn", True), say('dizi 7 139 8 10', "mâ kâne 'amile")),
 "Ölçüm xref 11:16 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'mâ kâne 'amile' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'inne' + 'hâ' + 'ulâ'' + nekre + 'mâ' + zamir + 'fî' + 've' + nekre + 'mâ' + PERF + IMPF", "haber; kip yok", "11:16 eşi", "3MP 5 · 3MS 1, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "putlara kapananların içinde bulundukları şeyin yok edilişi ve işlediklerinin geçersizliği", "'inne hâ'ulâ'i mutebberun mâ hum fîhi ve bâtılun mâ kânû ya'melûn' (söz sürüyor (7:138 21. kelimeden; 1-10. kelime))",
 "söz kapanır (10. kelime); şahıs geçişi yok (ayetler arası); edim geçişi emir, nida → haber (ayetler arası)")
D[140] = blok(140, "qâle e-ğayra'llâhi ebğîkum ilâhen ve huve faddalekum 'ale'l-'âlemîn",
 "PERF 3MS I. bab + 'e' + 'ğayr' + lafız + IMPF 1S I. bab + 2MP + nekre 'ilâh' + 've' + 3MS + PERF 3MS II. bab + 2MP + ''alâ' + belirli çoğul ''âlem'",
 "ölçüm edim soru, kip INTG 1; 1S 1 · 2MP 2 · 3MS 3; bab I. bab ×2 · II. bab ×1",
 "Ölçüm INTG 1: 'e-ğayra' (2. kelime; 'e'); 've huve' (6.) kelimesindeki 've' CIRC (okuma). ",
 "Allah lafzı 3. sırada (ölçüm allah z=1,69); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,69); n=9 (n z=-0,36); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:139 ن → 7:140 ن); ölçüm '{{harf 40 → harf3 39, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 3}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhi' 3. / 'ilâhen' 5. kelime) (okuma). ",
 cumle(say('say 7:140 2-5', "e-ğayra'llâhi ebğîkum ilâhen", True), say('say 7:140 6-9', "ve huve faddalekum 'ale'l-'âlemîn", True)),
 "Ölçüm xref 6:14 (basılmış), 6:164 (basılmış), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "PERF + 'e' + 'ğayr' + lafız + IMPF + nekre + 've' + zamir + PERF + ''alâ' + belirli", "soru; INTG ('e-ğayra' 2. kelime)", "أله ×2", "1S 1 · 2MP 2 · 3MS 3, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Mûsâ'nın âlemlere üstün kılınmış kavmine Allah'tan başka ilâh aramayı reddedişi", "'e-ğayra'llâhi ebğîkum ilâhen ve huve faddalekum 'ale'l-'âlemîn' (söz içi, 2-9. kelime)",
 "söz açılır (2. kelime); söz kapanır (9. kelime, ayet içi); şahıs geçişi yok (ayetler arası); edim geçişi haber → soru (ayetler arası)")
D[141] = blok(141, "ve iz enceynâkum min âli fir'avne yesûmûnekum sû'e'l-'azâbi yuqattilûne ebnâ'ekum ve yestahyûne nisâ'ekum ve fî zâlikum belâ'un min rabbikum 'azîm",
 "'ve' + 'iz' + PERF 1P IV. bab + 1P + 2MP + 'min' + 'âl' + özel ad 'fir'avn' + IMPF 3MP I. bab + 2MP + 'sû'' + belirli ''azâb' + IMPF 3MP II. bab + çoğul 'ibn' + 2MP + 've' + IMPF 3MP X. bab + çoğul 'nisâ'' + 2MP + 've' + 'fî' + 'zâ' + nekre 'belâ'' + 'min' + 'rabb' + 2MP + nekre ''azîm'",
 "ölçüm edim haber, kip yok; 1P 2 · 2MP 5 · 3MP 6; bab I. bab ×1 · II. bab ×1 · IV. bab ×1 · X. bab ×1",
 "'ve iz' (1.) kelimesindeki 've' REM; 've iz' (1.) kelimesindeki 'iz' T; 've yestahyûne' (11.) kelimesindeki 've' CONJ; 've fî' (13.) kelimesindeki 've' REM; 'zâlikum' (14.) DEM, DIST ve ADDR (okuma). ",
 "Allah lafzı yok; Rab 17. sırada (ölçüm rab z=0,86); esmâ yok (ölçüm); ölçüm '{{" + _AK4 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=18 (n z=0,59); ölçüm '{{fâsıla " + _F[3] + " → م, N sınıfı}}' — satır aynen (7:140 ن → 7:141 م); ölçüm '{{simetri \\[3, 1, 14, 1\\]}}' — satır aynen; ölçüm '{{harf 89 → harf3 85, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen; ölçüm esit2 2:49 (oran 0,9518, kademe YAKIN).",
 "", cumle(say('say 7:141 1-5', "ve iz enceynâkum min âli fir'avne", True), say('say 7:141 6-12', "yesûmûnekum sû'e'l-'azâbi yuqattilûne ebnâ'ekum ve yestahyûne nisâ'ekum", True), say('say 7:141 9-12', "yuqattilûne ebnâ'ekum ve yestahyûne nisâ'ekum", True), say('dizi 7 141 9 12', "qutillu ibn yestahyî nisâ'"), say('say 7:141 11-12', "ve yestahyûne nisâ'ekum", True))
 + ' ' + cumle(say('say 7:141 13-18', "ve fî zâlikum belâ'un min rabbikum 'azîm", True), say('say 7:141 13-14', "ve fî zâlikum", True), say('dizi 7 141 13 18', "fî zâ belâ' min rabb 'azîm"), say('dizi 7 141 10 18', "ibn yestahyî nisâ' fî zâ belâ' min rabb 'azîm")),
 "Ölçüm xref 2:49 (emsal olarak basıldı), 14:6 (emsal olarak basıldı), okunmamış 1 ayet (sûre içi 1).", "Ölçüm nakarat3 kalıpları: 'qutillu ibn yestahyî nisâ'' süzgeç GEÇER, 'yesûmu sû' 'azâb' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'iz' + PERF + 'min' + izafet + özel ad + IMPF + izafet + belirli + IMPF + izafet + 've' + IMPF + izafet + 've' + 'fî' + 'zâ' + nekre + 'min' + izafet + nekre", "haber; kip yok", "2:49 eşi, 14:6 eşi", "1P 2 · 2MP 5 · 3MP 6, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'fir'avne' (5. kelime; ölçüm rol mecrur)", "Firavun hanedanından kurtarılışın hatırlatılması; azap, oğulların öldürülüşü ve kadınların sağ bırakılışı; Rabden büyük sınama", "—",
 "şahıs sayısında toplam farkı (2MP 5 · 3. şahıs 6 — kelime başına 5 / 3; ölçüm baskın 3); şahıs geçişi yok (ayetler arası); edim geçişi soru → haber (ayetler arası)", b="B4 'yestahyûne' (11. kelime).")
out = ['# ── blok 7:138-141 (2026-11-30) ──', 'MEAL35 = {']
for n in range(138, 142):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M35 = {']
for n in range(138, 142):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL35); M.update(M35)']
open('/home/claude/yamalar/metin_7_138_141.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
