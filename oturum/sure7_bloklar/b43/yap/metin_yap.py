# sûre 7 blok 43 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b43/say2.txt'
os.environ['OLC'] = '/home/claude/b43/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b43')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Cumartesi; Kitab'ın mirasçıları; dağın kaldırılması' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adsız `karye` 3\. sırada', _OL[0]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[163] = ("muhatap 2MS (adsız; 've's'elhum' — 1. kelime); 've's'elhum' 3MP eki (adsız; tartışmalı; gönderge 7:159 2. kelime, 1. kelime); 'kânet' 3FS (adsız; gönderge 'l-qaryeti' 3. kelime, 5. kelime); "
          "'ya'dûne', 'yesbitûne', 'kânû', 'yefsuqûn' 3MP (adsız; tartışmalı; cins ve sayı uyumsuz; gönderge 'l-qaryeti' 3. kelime — 9., 20., 26. ve 27. kelime); 'te'tîhim', 'hîtânuhum', 'sebtihim', 'te'tîhim', 'nebluhum' 3MP eki (adsız; tartışmalı; cins ve sayı uyumsuz; gönderge 'l-qaryeti' 3. kelime — 13., 14., 16., 22. ve 24. kelime); "
          "'te'tîhim' 3FS (fiil uyumu; kırık çoğul; cinsiyet farkı; 13. kelime — fail 14. kelime); 'te'tîhim' 3FS (adsız; gönderge 'hîtânuhum' 14. kelime, 22. kelime); konuşan 1P (adsız; 'nebluhum' — 24. kelime)")
T[164] = ("'qâlet' 3FS (fiil uyumu; 2. kelime — fail 3. kelime); 'minhum' 3MP eki (adsız; tartışmalı; cins ve sayı uyumsuz; gönderge 7:163 3. kelime, 4. kelime); muhatap 2MP (adsız; söz içi; 'te'izûne' — 6. kelime); 'muhlikuhum', 'mu'azzibuhum' 3MP eki (adsız; söz içi; gönderge 'qavmen' 7. kelime — 9. ve 11. kelime); "
          "'qâlû' 3MP (adsız; tartışmalı; cins ve sayı uyumsuz; gönderge 7:163 3. kelime, 14. kelime); muhatap 2MP eki (adsız; söz içi; 'rabbikum' — 17. kelime); 've le'allehum' 3MP eki (adsız; söz içi; gönderge 'qavmen' 7. kelime, 18. kelime); 'yetteqûn' 3MP (adsız; söz içi; gönderge 'qavmen' 7. kelime, 19. kelime)")
T[165] = ("'nesû' 3MP (adsız; gönderge 7:164 7. kelime, 2. kelime); 'zukkirû' 3MP faili (adsız; edilgen, 4. kelime; nâib fâil zamir — gönderge 7:164 7. kelime); 'bihî' 3MS zamiri (adsız; gönderge 'mâ' 3. kelime, 5. kelime); konuşan 1P (adsız; 'enceyne', 've exazne' — 6. ve 11. kelime); "
          "'yenhevne' 3MP (adsız; gönderge 'llezîne' 7. kelime, 8. kelime); 'zalemû', 'kânû', 'yefsuqûn' 3MP (adsız; tartışmalı; gönderge 'llezîne' 12. kelime — 13., 17. ve 18. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 162
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[163] = blok(163, "ve's'elhum 'ani'l-qaryeti'lletî kânet hâdirate'l-bahri iz ya'dûne fi's-sebti iz te'tîhim hîtânuhum yevme sebtihim şurra'an ve yevme lâ yesbitûne lâ te'tîhim kezâlike nebluhum bimâ kânû yefsuqûn",
 "'ve' + IMPV 2MS I. bab + 3MP + ''an' + belirli 'qarye' + 'llezî' + PERF 3FS I. bab + etken ortaç 'hâdira' + belirli 'bahr' + 'iz' + IMPF 3MP I. bab + 'fî' + belirli 'sebt' + 'iz' + IMPF 3FS I. bab + 3MP + çoğul 'hût' + 3MP + 'yevm' + 'sebt' + 3MP + nekre çoğul 'şurra'' + 've' + 'yevm' + 'lâ' + IMPF 3MP I. bab + 'lâ' + IMPF 3FS I. bab + 3MP + 'ke' + 'zâ' + IMPF 1P I. bab + 3MP + 'bi' + 'mâ' + PERF 3MP I. bab + IMPF 3MP I. bab",
 "ölçüm edim emir, kip IMPV 1 · NEG 2; 1P 1 · 2MS 1 · 3FS 3 · 3MP 14; bab I. bab ×9",
 "Ölçüm IMPV 1: 've's'elhum' (1. kelime; 's'el'); NEG 2: 'lâ' (19. kelime), 'lâ' (21. kelime); 've's'elhum' (1.) kelimesindeki 've' REM; 'lletî' (4.) REL; 'iz' (8., 12.) T; 've yevme' (18.) kelimesindeki 've' CONJ; 'kezâlike' (23.) DEM; 'bimâ' (25.) kelimesindeki 'mâ' REL (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak n, z=1,55); n=27 (n z=1,55); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:162 ن → 7:163 ن); ölçüm '{{simetri \\[4, 2, 23, 1\\]}}' — satır aynen; ölçüm '{{harf 121 → harf3 117, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أتي ×2 ('te'tîhim' 13. / 'te'tîhim' 22. kelime); سبت ×3 ('s-sebti' 11. / 'sebtihim' 16. / 'yesbitûne' 20. kelime); كون ×2 ('kânet' 5. / 'kânû' 26. kelime); يوم ×2 ('yevme' 15. / 've yevme' 18. kelime) (okuma). ",
 cumle(say('say 7:163 1-7', "ve's'elhum 'ani'l-qaryeti'lletî kânet hâdirate'l-bahri", True), say('say 7:163 3-4', "l-qaryeti'lletî", True), say('say 7:163 3-5', "l-qaryeti'lletî kânet", True), say('dizi 7 163 3 5', "qarye ellezî kâne"), say('say 7:163 8-11', "iz ya'dûne fi's-sebti", True), say('say 7:163 12-17', "iz te'tîhim hîtânuhum yevme sebtihim şurra'an", True))
 + ' ' + cumle(say('say 7:163 18-22', "ve yevme lâ yesbitûne lâ te'tîhim", True), say('say 7:163 23-27', "kezâlike nebluhum bimâ kânû yefsuqûn", True), say('say 7:163 25-27', "bimâ kânû yefsuqûn", True), say('say 7:163 25-26', "bimâ kânû", True), say('say 7:163 26-27', "kânû yefsuqûn", True), say('dizi 7 163 25 27', "mâ kâne fesaqa")),
 "Ölçüm xref 12:82 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'bi-mâ kâne fesaqa' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPV + ''an' + belirli + 'llezî' + PERF + izafet + belirli + 'iz' + IMPF + 'fî' + belirli + 'iz' + IMPF + izafet + izafet + izafet + nekre + 've' + izafet + 'lâ' + IMPF + 'lâ' + IMPF + 'ke' + 'zâ' + IMPF + 'bi' + 'mâ' + PERF + IMPF", "emir; IMPV ('s'el' 1. kelime), NEG ('lâ' 19. ve 21. kelime)", "12:82 eşi, أتي ×2, سبت ×3, كون ×2, يوم ×2", "1P 1 · 2MS 1 · 3FS 3 · 3MP 14, sahset ['1', '2', '3'], iltifât 0",
 "aktör adsız 'l-qaryeti' (3. kelime)", "deniz kıyısındaki kasabanın sorulması; Cumartesi günü sınırın aşılışı, balıkların Cumartesi günleri su yüzüne çıkarak gelişi, Cumartesi tatili yapılmayan gün gelmeyişi; yoldan çıkmaları sebebiyle sınanışları", "—",
 "bölüm açılışı; muhatap 2MS (ayet içi, 've's'elhum' 1. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → emir (ayetler arası)", k="K1 'l-bahri' (7. kelime); K2 'yevme' (15. kelime), 'yevme' (18. kelime).")
D[164] = blok(164, "ve iz qâlet ummetun minhum lime te'izûne qavmeni'llâhu muhlikuhum ev mu'azzibuhum 'azâben şedîden qâlû ma'ziraten ilâ rabbikum ve le'allehum yetteqûn",
 "'ve' + 'iz' + PERF 3FS I. bab + nekre 'umme' + 'min' + 3MP + 'li' + 'mâ' + IMPF 2MP I. bab + nekre 'qavm' + lafız + etken ortaç 'muhlik' + 3MP + 'ev' + etken ortaç 'mu'azzib' + 3MP + nekre ''azâb' + nekre 'şedîd' + PERF 3MP I. bab + nekre 'ma'zire' + 'ilâ' + 'rabb' + 2MP + 've' + 'le'alle' + 3MP + IMPF 3MP VIII. bab",
 "ölçüm edim soru, kip INTG 1; 2MP 3 · 3FS 1 · 3MP 8; bab I. bab ×3 · VIII. bab ×1",
 "Ölçüm INTG 1: 'lime' (5. kelime; 'me'); 've iz' (1.) kelimesindeki 've' CONJ ve 'iz' T; 'ev' (10.) CONJ; 've le'allehum' (18.) kelimesindeki 've' REM; 'le'alle' (18.) ACC (okuma). ",
 "Allah lafzı 8. sırada (ölçüm allah z=0,52); Rab 17. sırada (ölçüm rab z=0,80); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=19 (n z=0,70); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:163 ن → 7:164 ن); ölçüm '{{simetri \\[3, 2, 14, 1\\]}}' — satır aynen; ölçüm '{{harf 87 → harf3 81, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) عذب ×2 ('mu'azzibuhum' 11. / ''azâben' 12. kelime); قول ×2 ('qâlet' 2. / 'qâlû' 14. kelime) (okuma). ",
 cumle(say('say 7:164 1-4', "ve iz qâlet ummetun minhum", True), say('say 7:164 5-13', "lime te'izûne qavmeni'llâhu muhlikuhum ev mu'azzibuhum 'azâben şedîden", True), say('say 7:164 12-13', "'azâben şedîden", True), say('say 7:164 11-13', "mu'azzibuhum 'azâben şedîden", True), say('dizi 7 164 11 13', "mu'azzib 'azâb şedîd"), say('dizi 7 164 10 13', "ev mu'azzib 'azâb şedîd"), say('say 7:164 15-17', "ma'ziraten ilâ rabbikum", True), say('say 7:164 18-19', "ve le'allehum yetteqûn", True)),
 "Ölçüm xref 17:58 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'iz' + PERF + nekre + 'min' + 'li' + 'mâ' + IMPF + nekre + lafız + izafet + 'ev' + izafet + nekre + nekre + PERF + nekre + 'ilâ' + izafet + 've' + 'le'alle' + IMPF", "soru; INTG ('lime' 5. kelime)", "17:58 eşi, عذب ×2, قول ×2", "2MP 3 · 3FS 1 · 3MP 8, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "onlardan bir ümmetin, helâk edilecek ya da şiddetli azaba uğratılacak bir kavme niçin öğüt verildiğini sorması; öğüt verenlerin Rablerine karşı mazeret ve kavmin sakınması umuduyla cevabı", "'lime te'izûne qavmeni'llâhu muhlikuhum ev mu'azzibuhum 'azâben şedîden' (söz içi, 5-13. kelime); 'ma'ziraten ilâ rabbikum ve le'allehum yetteqûn' (söz içi, 15-19. kelime)",
 "söz açılır (5. kelime); söz kapanır (13. kelime, ayet içi); soru → cevap (ayet içi; INTG 'lime' 5. kelime: 'te'izûne' / 'ma'ziraten' (15. kelime)); söz açılır (15. kelime); REM sapması 7:164 (18. kelime) — söz içi 've', umut cümlesi başı; söz kapanır (19. kelime, ayet içi); muhatap 2MP (ayet içi, 'te'izûne' 6. kelime); şahıs geçişi yok (ayetler arası); edim geçişi emir → soru (ayetler arası)")
D[165] = blok(165, "fe-lemmâ nesû mâ zukkirû bihî enceyne'llezîne yenhevne 'ani's-sû'i ve exazne'llezîne zalemû bi-'azâbin be'îsin bimâ kânû yefsuqûn",
 "'fe' + 'lemmâ' + PERF 3MP I. bab + 'mâ' + edilgen PERF 3MP II. bab + 'bi' + zamir + PERF 1P IV. bab + 'llezî' + IMPF 3MP I. bab + ''an' + belirli 'sû'' + 've' + PERF 1P I. bab + 'llezî' + PERF 3MP I. bab + 'bi' + nekre ''azâb' + nekre 'be'îs' + 'bi' + 'mâ' + PERF 3MP I. bab + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 1P 4 · 3MP 12 · 3MS 1; bab I. bab ×6 · II. bab ×1 · IV. bab ×1",
 "Ölçüm kip yok; 'fe-lemmâ' (1.) kelimesindeki 'fe' REM ve 'lemmâ' T; 'mâ' (3.) REL; 'llezîne' (7., 12.) REL; 've exazne' (11.) kelimesindeki 've' CONJ; 'bimâ' (16.) kelimesindeki 'mâ' REL (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=18 (n z=0,59); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:164 ن → 7:165 ن); ölçüm '{{simetri \\[3, 1, 5, 1\\]}}' — satır aynen; ölçüm '{{harf 86 → harf3 79, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen; ölçüm '{{EDİLGEN 1/8 fiil, pas z=0,38}}' — satır aynen ('zukkirû' 4. kelime).",
 "",
 cumle(say('say 7:165 1-5', "fe-lemmâ nesû mâ zukkirû bihî", True), say('say 7:165 6-10', "enceyne'llezîne yenhevne 'ani's-sû'i", True), say('say 7:165 11-18', "ve exazne'llezîne zalemû bi-'azâbin be'îsin bimâ kânû yefsuqûn", True), say('say 7:165 16-18', "bimâ kânû yefsuqûn", True), say('say 7:165 16-17', "bimâ kânû", True), say('say 7:165 17-18', "kânû yefsuqûn", True), say('dizi 7 165 16 18', "mâ kâne fesaqa")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'bi-mâ kâne fesaqa' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + 'lemmâ' + PERF + 'mâ' + PERF + 'bi' + zamir + PERF + 'llezî' + IMPF + ''an' + belirli + 've' + PERF + 'llezî' + PERF + 'bi' + nekre + nekre + 'bi' + 'mâ' + PERF + IMPF", "haber; kip yok", "—", "1P 4 · 3MP 12 · 3MS 1, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "hatırlatılanın unutuluşu; kötülüğü yasaklayanların kurtarılışı, zulmedenlerin yoldan çıkmaları sebebiyle çetin bir azapla yakalanışı", "—",
 "edilgen 'zukkirû' (4. kelime); şahıs geçişi yok (ayetler arası); edim geçişi soru → haber (ayetler arası)")
out = ['# ── blok 7:163-165 (2026-12-01) ──', 'MEAL43 = {']
for n in range(163, 166):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M43 = {']
for n in range(163, 166):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL43); M.update(M43)']
open('/home/claude/yamalar/metin_7_163_165.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
