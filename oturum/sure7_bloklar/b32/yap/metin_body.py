# sûre 7 blok 32 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b32/say2.txt'
os.environ['OLC'] = '/home/claude/b32/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b32')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Firavun kavmi; belalar; denizde boğulma' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\) · adlı .*?rol meful\)', _OL[0]).group(0))
_AK2 = _esc(re.search(r'aktör: adlı .*?rol fail\+konusan\)', _OL[1]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[127] = ("'ve qâle' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); muhatap 2MS (adsız; söz içi; 'e-tezeru' — 6. kelime); 've qavmehû' 3MS eki (adsız; söz içi; gönderge 'mûsâ' 7. kelime, 8. kelime); 'li-yufsidû' 3MP (adsız; söz içi; gönderge 've qavmehû' 8. kelime, 9. kelime); 've yezereke' 3MS (adsız; söz içi; gönderge 'mûsâ' 7. kelime, 12. kelime); muhatap 2MS eki (adsız; söz içi; 've yezereke', 've âliheteke' — 12. ve 13. kelime); "
          "'qâle' 3MS (adsız; gönderge 'fir'avne' 5. kelime, 14. kelime); konuşan 1P (adsız; söz içi; 'se-nuqattilu', 've nestahyî' — 15. ve 17. kelime); konuşan 1P eki (adsız; söz içi; 've innâ' — 19. kelime); 'ebnâ'ehum', 'nisâ'ehum', 'fevqahum' 3MP eki (adsız; söz içi; gönderge 've qavmehû' 8. kelime — 16., 18. ve 20. kelime)")
T[128] = ("'qâle' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); 'li-qavmihî' 3MS eki (adsız; gönderge 'mûsâ' 2. kelime, 3. kelime); muhatap 2MP (adsız; söz içi; 'ista'înû', 've'sbirû' — 4. ve 6. kelime); 'yûrisuhâ' 3MS (adsız; söz içi; gönderge 'li'llâhi' 9. kelime, 10. kelime); 'yûrisuhâ' 3FS eki (adsız; söz içi; gönderge 'l-arda' 8. kelime, 10. kelime); "
          "'yeşâ'u' 3MS (adsız; söz içi; gönderge 'li'llâhi' 9. kelime, 12. kelime); ''ibâdihî' 3MS eki (adsız; söz içi; gönderge 'li'llâhi' 9. kelime, 14. kelime)")
T[129] = ("'qâlû' 3MP (adsız; gönderge 7:128 3. kelime, 1. kelime); konuşan 1P (adsız; söz içi; edilgen, naib-i faili zamir; 'ûzînâ' — 2. kelime); muhatap 2MS (adsız; söz içi; 'te'tiyenâ', 'ci'tenâ' — 6. ve 10. kelime); konuşan 1P eki (adsız; söz içi; 'te'tiyenâ', 'ci'tenâ' — 6. ve 10. kelime); 'qâle' 3MS (adsız; gönderge 7:128 2. kelime, 11. kelime); "
          "''asâ' 3MS (fiil uyumu; söz içi; 12. kelime — fail 13. kelime); muhatap 2MP eki (adsız; söz içi; 'rabbukum', ''aduvvekum', 've yestaxlifekum' — 13., 16. ve 17. kelime); 'yuhlike', 've yestaxlifekum', 'fe-yenzura' 3MS (adsız; söz içi; gönderge 'rabbukum' 13. kelime — 15., 17. ve 20. kelime); muhatap 2MP (adsız; söz içi; 'ta'melûn' — 22. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 126
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[129] = blok(129, "qâlû ûzînâ min qabli en te'tiyenâ ve min ba'di mâ ci'tenâ qâle 'asâ rabbukum en yuhlike 'aduvvekum ve yestaxlifekum fi'l-ardi fe-yenzura keyfe ta'melûn",
 "PERF 3MP I. bab + PERF 1P IV. bab edilgen + 'min' + 'qabl' + 'en' + IMPF 2MS I. bab + 1P + 've' + 'min' + 'ba'd' + 'mâ' + PERF 2MS I. bab + 1P + PERF 3MS I. bab + PERF 3MS I. bab ''asâ' + 'rabb' + 2MP + 'en' + IMPF 3MS IV. bab + ''aduvv' + 2MP + 've' + IMPF 3MS X. bab + 2MP + 'fî' + belirli 'ard' + 'fe' + IMPF 3MS I. bab + 'keyfe' + IMPF 2MP I. bab",
 "ölçüm edim haber, kip yok; 1P 4 · 2MP 5 · 2MS 3 · 3MP 2 · 3MS 5; bab I. bab ×7 · IV. bab ×2 · X. bab ×1",
 "'en' (5.) SUB; 've min' (7.) kelimesindeki 've' CONJ; 'mâ' (9.) SUB; 'en' (14.) SUB; 've yestaxlifekum' (17.) kelimesindeki 've' CONJ; 'fe-yenzura' (20.) kelimesindeki 'fe' CONJ (okuma). ",
 "Allah lafzı yok; Rab 13. sırada (ölçüm rab z=0,65); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=22 (n z=1,02); ölçüm '{{EDİLGEN 1/10 fiil, pas z=0,24}}' — satır aynen; ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:128 ن → 7:129 ن); ölçüm '{{simetri \\[3, 3, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 91 → harf3 88, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) قول ×2 ('qâlû' 1. / 'qâle' 11. kelime) (okuma). ",
 cumle(say('say 7:129 2-10', "ûzînâ min qabli en te'tiyenâ ve min ba'di mâ ci'tenâ", True), say('say 7:129 12-16', "'asâ rabbukum en yuhlike 'aduvvekum", True), say('say 7:129 12-14', "'asâ rabbukum en", True))
 + ' ' + cumle(say('say 7:129 17-19', "ve yestaxlifekum fi'l-ardi", True), say('say 7:129 18-19', "fi'l-ardi", True), say('dizi 7 129 18 19', "fî ard"), say('say 7:129 20-22', "fe-yenzura keyfe ta'melûn", True), say('say 7:129 21-22', "keyfe ta'melûn", True), say('dizi 7 129 20 22', "nazara keyfe 'amile")),
 "Ölçüm xref 10:14 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "PERF + PERF + 'min' + 'qabl' + 'en' + IMPF + 've' + 'min' + 'ba'd' + 'mâ' + PERF + PERF + PERF + izafet + 'en' + IMPF + izafet + 've' + IMPF + 'fî' + belirli + 'fe' + IMPF + 'keyfe' + IMPF", "haber; kip yok", "10:14 eşi, قول ×2", "1P 4 · 2MP 5 · 2MS 3 · 3MP 2 · 3MS 5, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "kavmin Mûsâ'dan önce ve sonra eziyet gördüklerini söylemesi; Mûsâ'nın düşmanın helâki ve yeryüzünde halifelik umudu", "'ûzînâ min qabli en te'tiyenâ ve min ba'di mâ ci'tenâ' (söz içi, 2-10. kelime); ''asâ rabbukum en yuhlike 'aduvvekum ve yestaxlifekum fi'l-ardi fe-yenzura keyfe ta'melûn' (söz içi, 12-22. kelime)",
 "söz açılır (2. kelime); söz kapanır (10. kelime, ayet içi); söz açılır (12. kelime); söz kapanır (22. kelime, ayet içi); muhatap geçişi 2MS → 2MP (ayet içi, 'te'tiyenâ' / 'rabbukum'); şahıs sayısında toplam farkı (2MP 5 · 2MS 3 · 3. şahıs 7 — kelime başına 6 / 6; ölçüm baskın 3); şahıs geçişi yok (ayetler arası); edim geçişi emir → haber (ayetler arası)", k="K1 'l-ardi' (19. kelime).")
D[127] = blok(127, "ve qâle'l-mele'u min qavmi fir'avne e-tezeru mûsâ ve qavmehû li-yufsidû fi'l-ardi ve yezereke ve âliheteke qâle se-nuqattilu ebnâ'ehum ve nestahyî nisâ'ehum ve innâ fevqahum qâhirûn",
 "'ve' + PERF 3MS I. bab + belirli 'mele'' + 'min' + 'qavm' + özel ad 'fir'avn' + 'e' + IMPF 2MS I. bab + özel ad 'mûsâ' + 've' + 'qavm' + 3MS + 'li' + IMPF 3MP IV. bab + 'fî' + belirli 'ard' + 've' + IMPF 3MS I. bab + 2MS + 've' + çoğul 'ilâh' + 2MS + PERF 3MS I. bab + 'se' + IMPF 1P II. bab + çoğul 'ibn' + 3MP + 've' + IMPF 1P X. bab + çoğul 'nisâ'' + 3MP + 've' + 'inne' + 1P + 'fevq' + 3MP + çoğul etken ortaç 'qâhir'",
 "ölçüm edim soru, kip FUT 1 · INTG 1; 1P 3 · 2MS 3 · 3MP 5 · 3MS 4; bab I. bab ×4 · II. bab ×1 · IV. bab ×1 · X. bab ×1",
 "Ölçüm FUT 1: 'se-nuqattilu' (15. kelime; 'se'); INTG 1: 'e-tezeru' (6. kelime; 'e'); 've qâle' (1.) kelimesindeki 've' REM; 've qavmehû' (8.) kelimesindeki 've' CONJ; 'li-yufsidû' (9.) kelimesindeki 'li' PRP; 've yezereke' (12.) kelimesindeki 've' CONJ; 've âliheteke' (13.) kelimesindeki 've' CONJ; 've nestahyî' (17.) kelimesindeki 've' CONJ; 've innâ' (19.) kelimesindeki 've' CIRC; 've innâ' (19.) kelimesindeki 'inne' ACC; 'fevqahum' (20.) LOC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=21 (n z=0,91); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:126 ن → 7:127 ن); ölçüm '{{simetri \\[3, 3, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 103 → harf3 99, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{İÇ düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) قول ×2 ('ve qâle' 1. / 'qâle' 14. kelime); قوم ×2 ('qavmi' 4. / 've qavmehû' 8. kelime); وذر ×2 ('e-tezeru' 6. / 've yezereke' 12. kelime) (okuma). ",
 cumle(say('say 7:127 1-5', "ve qâle'l-mele'u min qavmi fir'avne", True), say('dizi 7 127 1 5', "qâle mele' min qavm fir'avn"), say('say 7:127 1-4', "ve qâle'l-mele'u min qavmi", True), say('dizi 7 127 1 4', "qâle mele' min qavm"))
 + ' ' + cumle(say('say 7:127 6-13', "e-tezeru mûsâ ve qavmehû li-yufsidû fi'l-ardi ve yezereke ve âliheteke", True), say('say 7:127 9-11', "li-yufsidû fi'l-ardi", True), say('dizi 7 127 9 11', "efsedu fî ard"), say('say 7:127 10-11', "fi'l-ardi", True), say('dizi 7 127 10 11', "fî ard"))
 + ' ' + cumle(say('say 7:127 15-18', "se-nuqattilu ebnâ'ehum ve nestahyî nisâ'ehum", True), say('dizi 7 127 15 18', "qutillu ibn yestahyî nisâ'"), say('say 7:127 19-21', "ve innâ fevqahum qâhirûn", True)),
 "Ölçüm xref 7:60 (basılmış), 7:109 (basılmış), 23:33 (basılmış).", "Ölçüm nakarat3 kalıpları: 'qâle mele' min qavm fir'avn' süzgeç GEÇER, 'qâle mele' min qavm' süzgeç GEÇER, 'qutillu ibn yestahyî nisâ'' süzgeç GEÇER, 'efsedu fî ard' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + belirli + 'min' + izafet + özel ad + 'e' + IMPF + özel ad + 've' + izafet + 'li' + IMPF + 'fî' + belirli + 've' + IMPF + 've' + izafet + PERF + 'se' + IMPF + izafet + 've' + IMPF + izafet + 've' + 'inne' + izafet + çoğul", "soru; INTG ('e-tezeru' 6. kelime), FUT ('se-nuqattilu' 15. kelime)", "10:14 eşi, قول ×2, قوم ×2, وذر ×2", "1P 3 · 2MS 3 · 3MP 5 · 3MS 4, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'fir'avne' (5. kelime; ölçüm rol mecrur), 'mûsâ' (7. kelime; ölçüm rol meful)", "Firavun kavminin ileri gelenlerinin Mûsâ'yı bırakma sorusu; Firavun'un oğulları öldürme ve kadınları sağ bırakma kararı", "'e-tezeru mûsâ ve qavmehû li-yufsidû fi'l-ardi ve yezereke ve âliheteke' (söz içi, 6-13. kelime); 'se-nuqattilu ebnâ'ehum ve nestahyî nisâ'ehum ve innâ fevqahum qâhirûn' (söz içi, 15-21. kelime)",
 "bölüm açılışı; söz açılır (6. kelime); söz kapanır (13. kelime, ayet içi); söz açılır (15. kelime); söz kapanır (21. kelime, ayet içi); şahıs geçişi 1 → 3 (ayetler arası); edim geçişi emir → soru (ayetler arası)", k="K1 'l-ardi' (11. kelime).", b="B4 'nestahyî' (17. kelime).")
D[128] = blok(128, "qâle mûsâ li-qavmihî ista'înû bi'llâhi ve'sbirû inne'l-arda li'llâhi yûrisuhâ men yeşâ'u min 'ibâdihî ve'l-'âqibetu li'l-muttaqîn",
 "PERF 3MS I. bab + özel ad 'mûsâ' + 'li' + 'qavm' + 3MS + IMPV 2MP X. bab + 'bi' + lafız + 've' + IMPV 2MP I. bab + 'inne' + belirli 'ard' + 'li' + lafız + IMPF 3MS IV. bab + 3FS + 'men' + IMPF 3MS I. bab + 'min' + çoğul ''abd' + 3MS + 've' + belirli ''âqibe' + 'li' + belirli çoğul etken ortaç 'muttaqî'",
 "ölçüm edim emir, kip IMPV 2; 2MP 4 · 3FS 1 · 3MS 5; bab I. bab ×3 · IV. bab ×1 · X. bab ×1",
 "Ölçüm IMPV 2: 'ista'înû' (4. kelime), 've'sbirû' (6. kelime); 've'sbirû' (6.) kelimesindeki 've' CONJ; 'inne' (7.) ACC; 'men' (11.) REL; 've'l-'âqibetu' (15.) kelimesindeki 've' REM (okuma). ",
 "Allah lafzı 5. ve 9. sırada (ölçüm allah z=1,97); Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK2 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,97); n=16 (n z=0,38); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:127 ن → 7:128 ن); ölçüm '{{simetri \\[3, 5, 9, 1\\]}}' — satır aynen; ölçüm '{{harf 80 → harf3 75, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('bi'llâhi' 5. / 'li'llâhi' 9. kelime) (okuma). ",
 cumle(say('say 7:128 1-3', "qâle mûsâ li-qavmihî", True), say('say 7:128 4-6', "ista'înû bi'llâhi ve'sbirû", True), say('say 7:128 7-9', "inne'l-arda li'llâhi", True))
 + ' ' + cumle(say('say 7:128 10-14', "yûrisuhâ men yeşâ'u min 'ibâdihî", True), say('say 7:128 11-14', "men yeşâ'u min 'ibâdihî", True), say('say 7:128 15-16', "ve'l-'âqibetu li'l-muttaqîn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "PERF + özel ad + 'li' + izafet + IMPV + 'bi' + lafız + 've' + IMPV + 'inne' + belirli + 'li' + lafız + IMPF + 'men' + IMPF + 'min' + izafet + 've' + belirli + 'li' + belirli", "emir; IMPV ('ista'înû' 4. kelime, 've'sbirû' 6. kelime)", "أله ×2", "2MP 4 · 3FS 1 · 3MS 5, sahset ['2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (2. kelime; ölçüm rol fail+konusan)", "Mûsâ'nın kavmine Allah'tan yardım ve sabır buyruğu; yeryüzünün Allah'ın oluşu ve sonun sakınanlara kalışı", "'ista'înû bi'llâhi ve'sbirû inne'l-arda li'llâhi yûrisuhâ men yeşâ'u min 'ibâdihî ve'l-'âqibetu li'l-muttaqîn' (söz içi, 4-16. kelime)",
 "söz açılır (4. kelime); söz kapanır (16. kelime, ayet içi); şahıs geçişi yok (ayetler arası); edim geçişi soru → emir (ayetler arası)", k="K1 'l-arda' (8. kelime).")
out = ['# ── blok 7:127-129 (2026-11-30) ──', 'MEAL32 = {']
for n in range(127, 130):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M32 = {']
for n in range(127, 130):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL32); M.update(M32)']
open('/home/claude/yamalar/metin_7_127_129.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
