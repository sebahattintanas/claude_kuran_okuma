# sûre 7 blok 46 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b46/say2.txt'
os.environ['OLC'] = '/home/claude/b46/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b46')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Âdemoğullarından alınan söz; âyetlerden sıyrılan; gafiller' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t

_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0))

def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[172] = ("'exaze' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); muhatap 2MS eki (adsız; 'rabbuke' — 3. kelime); 'zuhûrihim', 'zurriyyetehum' 3MP eki (adsız; gönderge 'benî' 5. kelime — 8. ve 9. kelime); 've eşhedehum' 3MS (adsız; gönderge 'rabbuke' 3. kelime, 10. kelime); 'eşhedehum', 'enfusihim' 3MP eki (adsız; gönderge 'benî' 5. kelime — 10. ve 12. kelime); "
          "konuşan 1S (adsız; söz içi; 'e-lestu' — 13. kelime); muhatap 2MP eki (adsız; söz içi; 'bi-rabbikum' — 14. kelime); 'qâlû' 3MP (adsız; gönderge 'benî' 5. kelime, 15. kelime); konuşan 1P (adsız; söz içi; 'şehidnâ' — 17. kelime); muhatap 2MP (adsız; 'teqûlû' — 19. kelime); konuşan 1P eki (adsız; söz içi; 'innâ' — 22. kelime); konuşan 1P (adsız; söz içi; 'kunnâ' — 23. kelime)")
T[173] = ("muhatap 2MP (adsız; 'teqûlû' — 2. kelime); 'eşreke' 3MS (fiil uyumu; söz içi; 4. kelime — fail 5. kelime); konuşan 1P eki (adsız; söz içi; 'âbâunâ' — 5. kelime); konuşan 1P (adsız; söz içi; 've kunnâ' — 8. kelime); 'ba'dihim' 3MP eki (adsız; söz içi; gönderge 'âbâunâ' 5. kelime, 11. kelime); "
          "muhatap 2MS (adsız; söz içi; 'e-fe-tuhlikunâ' — 12. kelime); konuşan 1P eki (adsız; söz içi; 'e-fe-tuhlikunâ' — 12. kelime); 'fe'ale' 3MS (fiil uyumu; söz içi; 14. kelime — fail 15. kelime)")
T[174] = ("konuşan 1P (adsız; 'nufassilu' — 2. kelime); 've le'allehum' 3MP eki (adsız; tartışmalı; gönderge 7:172 5. kelime, 4. kelime); 'yerci'ûn' 3MP (adsız; tartışmalı; gönderge 7:172 5. kelime, 5. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 171
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[172] = blok(172, "ve iz exaze rabbuke min benî âdeme min zuhûrihim zurriyyetehum ve eşhedehum 'alâ enfusihim e-lestu bi-rabbikum qâlû belâ şehidnâ en teqûlû yevme'l-qiyâmeti innâ kunnâ 'an hâzâ ğâfilîn",
 "'ve' + 'iz' + PERF 3MS I. bab + 'rabb' + 2MS + 'min' + çoğul 'bunayy' + özel ad 'âdem' + 'min' + çoğul 'zahr' + 3MP + 'zurriyye' + 3MP + 've' + PERF 3MS IV. bab + 3MP + ''alâ' + çoğul 'nefs' + 3MP + 'e' + PERF 1S I. bab + 1S + 'bi' + 'rabb' + 2MP + PERF 3MP I. bab + 'belâ' + PERF 1P I. bab + 'en' + IMPF 2MP I. bab + 'yevm' + belirli 'qiyâme' + 'inne' + 1P + PERF 1P I. bab + ''an' + 'hâ' + 'zâ' + çoğul etken ortaç 'ğâfil'",
 "ölçüm edim soru, kip INTG 1; 1P 5 · 1S 2 · 2MP 3 · 2MS 1 · 3MP 6 · 3MS 2; bab I. bab ×6 · IV. bab ×1",
 "Ölçüm INTG 1: 'e-lestu' (13. kelime; 'e'); ölçüm biçim DIKKAT; 've iz' (1.) kelimesindeki 've' CONJ ve 'iz' T; 've eşhedehum' (10.) kelimesindeki 've' CONJ; 'belâ' (16.) ANS; 'en' (18.) SUB; 'yevme' (20.) T; 'innâ' (22.) ACC; 'hâzâ' (25.) ATT + DEM (okuma). ",
 "Lafız yok; Rab 3. ve 14. sırada (ölçüm rab z=1,32); esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=26 (n z=1,44); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:171 ن → 7:172 ن); ölçüm '{{simetri \\[3, 16, 22, 1\\]}}' — satır aynen; ölçüm '{{harf 109 → harf3 103, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) ربب ×2 ('rabbuke' 3. / 'bi-rabbikum' 14. kelime); شهد ×2 ('ve eşhedehum' 10. / 'şehidnâ' 17. kelime); قول ×2 ('qâlû' 15. / 'teqûlû' 19. kelime) (okuma). ",
 cumle(say('say 7:172 1-9', "ve iz exaze rabbuke min benî âdeme min zuhûrihim zurriyyetehum", True), say('say 7:172 5-6', "benî âdeme", True), say('say 7:172 10-12', "ve eşhedehum 'alâ enfusihim", True), say('say 7:172 13-14', "e-lestu bi-rabbikum", True))
 + ' ' + cumle(say('say 7:172 15-17', "qâlû belâ şehidnâ", True), say('say 7:172 18-21', "en teqûlû yevme'l-qiyâmeti", True), say('say 7:172 22-26', "innâ kunnâ 'an hâzâ ğâfilîn", True), say('dizi 7 172 22 26', "inne kâne 'an zâ ğâfil")),
 "Ölçüm xref 6:19 (basılmış).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'iz' + PERF + izafet + 'min' + izafet + 'min' + izafet + izafet + 've' + PERF + ''alâ' + izafet + 'e' + PERF + 'bi' + izafet + PERF + 'belâ' + PERF + 'en' + IMPF + izafet + belirli + 'inne' + PERF + ''an' + 'hâ' + 'zâ' + etken ortaç", "soru; INTG ('e' 13. kelime)", "ربب ×2, شهد ×2, قول ×2", "1P 5 · 1S 2 · 2MP 3 · 2MS 1 · 3MP 6 · 3MS 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'âdem' (6. kelime; ölçüm rol mecrur)", "Rabbin Âdemoğullarının sırtlarından soylarını alışı ve onları kendilerine şahit tutuşu; Rab oluşunun sorulması ve 'Evet' cevabı; kıyamet günü habersizlik bahanesinin önlenişi", "'belâ şehidnâ' (söz içi, 16-17. kelime); 'innâ kunnâ 'an hâzâ ğâfilîn' (söz içi, 22-26. kelime); 'e-lestu bi-rabbikum' (söz biçimli içerik, 13. kelimeden)",
 "bölüm açılışı; muhatap 2MS (ayet içi, 'rabbuke' 3. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'rabbuke' / 'bi-rabbikum'); soru → cevap (ayet içi; INTG 'e' 13. kelime: 'e-lestu' / 'belâ' (16. kelime)); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir → soru (ayetler arası)", k="K2 'yevme' (20. kelime).")
D[173] = blok(173, "ev teqûlû innemâ eşreke âbâunâ min qablu ve kunnâ zurriyyeten min ba'dihim e-fe-tuhlikunâ bimâ fe'ale'l-mubtilûn",
 "'ev' + IMPF 2MP I. bab + 'inne' + 'mâ' + PERF 3MS IV. bab + çoğul 'âbâ'' + 1P + 'min' + 'qabl' + 've' + PERF 1P I. bab + nekre 'zurriyye' + 'min' + 'ba'd' + 3MP + 'e' + 'fe' + IMPF 2MS IV. bab + 1P + 'bi' + 'mâ' + PERF 3MS I. bab + belirli çoğul etken ortaç 'mubtil'",
 "ölçüm edim soru, kip INTG 1; 1P 4 · 2MP 2 · 2MS 1 · 3MP 1 · 3MS 2; bab I. bab ×3 · IV. bab ×2",
 "Ölçüm INTG 1: 'e-fe-tuhlikunâ' (12. kelime; 'e'); 'ev' (1.) CONJ; 'innemâ' (3.) ACC + PREV; 've kunnâ' (8.) kelimesindeki 've' CONJ; 'e-fe-tuhlikunâ' (12.) kelimesindeki 'fe' SUP; 'bimâ' (13.) kelimesindeki 'mâ' REL (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=15 (n z=0,27); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:172 ن → 7:173 ن); ölçüm '{{harf 69 → harf3 65, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:173 1-2', "ev teqûlû", True), say('say 7:173 3-7', "innemâ eşreke âbâunâ min qablu", True), say('say 7:173 8-11', "ve kunnâ zurriyyeten min ba'dihim", True), say('say 7:173 12-15', "e-fe-tuhlikunâ bimâ fe'ale'l-mubtilûn", True), say('say 7:173 12-14', "e-fe-tuhlikunâ bimâ fe'ale", True), say('dizi 7 173 12 14', "ehleke mâ fe'ale")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'ehleke bi-mâ fe'ale' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ev' + IMPF + 'inne' + 'mâ' + PERF + izafet + 'min' + 'qabl' + 've' + PERF + nekre + 'min' + izafet + 'e' + 'fe' + IMPF + 'bi' + 'mâ' + PERF + belirli", "soru; INTG ('e' 12. kelime)", "—", "1P 4 · 2MP 2 · 2MS 1 · 3MP 1 · 3MS 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "atalara yüklenen ortak koşma bahanesinin önlenişi; bâtıla uyanların yaptıkları yüzünden helâk edilme itirazı", "'innemâ eşreke âbâunâ min qablu ve kunnâ zurriyyeten min ba'dihim e-fe-tuhlikunâ bimâ fe'ale'l-mubtilûn' (söz içi, 3-15. kelime)",
 "söz açılır (3. kelime); söz kapanır (15. kelime, ayet içi); muhatap 2MS (ayet içi, 'e-fe-tuhlikunâ' 12. kelime); muhatap geçişi 2MP → 2MS (ayet içi, 'teqûlû' / 'e-fe-tuhlikunâ'); şahıs sayısında toplam farkı (1. şahıs 4 · 2. şahıs 3 · 3. şahıs 3 — kelime başına 3 / 2 / 3; ölçüm baskın 1); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi soru → soru (ayetler arası)")
D[174] = blok(174, "ve kezâlike nufassilu'l-âyâti ve le'allehum yerci'ûn",
 "'ve' + 'ke' + 'zâ' + IMPF 1P II. bab + belirli çoğul 'âye' + 've' + 'le'alle' + 3MP + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 1P 1 · 3MP 3; bab I. bab ×1 · II. bab ×1",
 "Ölçüm kip yok; 've kezâlike' (1.) kelimesindeki 've' REM; 'kezâlike' (1.) DEM; 've le'allehum' (4.) kelimesindeki 've' REM; 'le'allehum' (4.) ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=5 (n z=-0,79); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:173 ن → 7:174 ن); ölçüm '{{harf 27 → harf3 27, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:174 1-3', "ve kezâlike nufassilu'l-âyâti", True), say('say 7:174 2-3', "nufassilu'l-âyâti", True), say('dizi 7 174 1 3', "zâ fassale âye"), say('say 7:174 4-5', "ve le'allehum yerci'ûn", True), say('dizi 7 174 4 5', "le'alle raca'a")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'ke' + 'zâ' + IMPF + belirli + 've' + 'le'alle' + IMPF", "haber; kip yok", "10:24 ve 30:28 eşi", "1P 1 · 3MP 3, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "âyetlerin böyle ayrıntılı açıklanışı ve dönüş umudu", "—",
 "şahıs geçişi 1 → 3 (ayetler arası); edim geçişi soru → haber (ayetler arası)")
out = ['# ── blok 7:172-174 (2026-12-01) ──', 'MEAL46 = {']
for n in range(172, 175):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M46 = {']
for n in range(172, 175):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL46); M.update(M46)']
open('/home/claude/yamalar/metin_7_172_174.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
