# sûre 7 blok 47 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b47/say2.txt'
os.environ['OLC'] = '/home/claude/b47/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b47')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Âdemoğullarından alınan söz; âyetlerden sıyrılan; gafiller' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t

_AK1 = _esc(re.search(r'aktör: adlı .*?rol fail\)', _OL[0]).group(0))

def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[175] = ("muhatap 2MS (adsız; 've-tlu' — 1. kelime); ''aleyhim' 3MP eki (adsız; tartışmalı; gönderge 7:172 5. kelime — 2. kelime); konuşan 1P (adsız; 'âteynâhu' — 5. kelime); 'âteynâhu' 3MS eki (adsız; gönderge 'llezî' 4. kelime — 5. kelime); konuşan 1P eki (adsız; 'âyâtinâ' — 6. kelime); "
          "'fe-nselexa' 3MS (adsız; gönderge 'llezî' 4. kelime, 7. kelime); 'minhâ' 3FS eki (adsız; gönderge 'âyâtinâ' 6. kelime — 8. kelime); 'fe-etbe'ahu' 3MS (fiil uyumu; 9. kelime — fail 10. kelime); 'fe-etbe'ahu' 3MS nesne eki (adsız; gönderge 'llezî' 4. kelime — 9. kelime); 'fe-kâne' 3MS (adsız; gönderge 'llezî' 4. kelime, 11. kelime)")
T[176] = ("konuşan 1P (adsız; 'şi'nâ', 'le-rafa'nâhu' — 2. ve 3. kelime); 'le-rafa'nâhu' 3MS eki (adsız; gönderge 7:175 4. kelime — 3. kelime); 'bihâ' 3FS zamiri (adsız; gönderge 7:175 6. kelime, 4. kelime); 've lâkinnehû' 3MS eki (adsız; gönderge 7:175 4. kelime — 5. kelime); 'axlede', 've-ttebe'a' 3MS (adsız; gönderge 7:175 4. kelime — 6. ve 9. kelime); 'hevâhu', 'fe-meseluhû' 3MS eki (adsız; gönderge 7:175 4. kelime — 10. ve 11. kelime); "
          "muhatap 2MS (adsız; 'tahmil', 'terkuhu' — 15. ve 19. kelime); ''aleyhi', 'terkuhu' 3MS eki (adsız; gönderge 'l-kelbi' 13. kelime — 16. ve 19. kelime); 'yelhes' 3MS (adsız; gönderge 'l-kelbi' 13. kelime, 17. kelime); 'yelhes' 3MS (fiil uyumu; gönderge 'l-kelbi' 13. kelime; 20. kelime — fail 22. kelime değil, 'meselu' isim cümlesi mübtedası); 'kezzebû' 3MP (adsız; gönderge 'llezîne' 24. kelime, 25. kelime); konuşan 1P eki (adsız; 'bi-âyâtinâ' — 26. kelime); muhatap 2MS (adsız; 'fa-qsusi' — 27. kelime); 'le'allehum' 3MP eki (adsız; gönderge 'l-qavmi' 23. kelime — 29. kelime); 'yetefekkerûn' 3MP (adsız; gönderge 'l-qavmi' 23. kelime, 30. kelime)")
T[177] = ("'sâ'e' 3MS (fiil uyumu; zem fiili; 1. kelime — fail 3. kelime, mahsûs; temyiz 'meselen' 2. kelime); 'kezzebû' 3MP (adsız; gönderge 'llezîne' 4. kelime, 5. kelime); konuşan 1P eki (adsız; 'bi-âyâtinâ' — 6. kelime); 've enfusehum' 3MP eki (adsız; gönderge 'l-qavmu' 3. kelime — 7. kelime); 'kânû', 'yazlimûn' 3MP (adsız; gönderge 'l-qavmu' 3. kelime — 8. ve 9. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 174
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[175] = blok(175, "ve-tlu 'aleyhim nebe'e'llezî âteynâhu âyâtinâ fe-nselexa minhâ fe-etbe'ahu'ş-şeytânu fe-kâne mine'l-ğâvîn",
 "'ve' + IMPV 2MS I. bab + ''alâ' + 3MP + 'nebe'' + 'ellezî' + PERF 1P IV. bab + 1P + 3MS + çoğul 'âye' + 1P + 'fe' + PERF 3MS VII. bab + 'min' + 3FS + 'fe' + PERF 3MS IV. bab + 3MS + belirli özel ad 'şeytân' + 'fe' + PERF 3MS I. bab + 'min' + belirli çoğul etken ortaç 'ğâvî'",
 "ölçüm edim emir, kip IMPV 1; 1P 3 · 2MS 1 · 3FS 1 · 3MP 1 · 3MS 5; bab I. bab ×2 · IV. bab ×2 · VII. bab ×1",
 "Ölçüm IMPV 1: 've-tlu' (1. kelime); 've-tlu' (1.) kelimesindeki 've' CONJ; 'llezî' (4.) REL; 'fe-nselexa' (7.) kelimesindeki 'fe' REM; 'fe-etbe'ahu' (9.) ve 'fe-kâne' (11.) kelimelerindeki 'fe' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=13 (n z=0,06); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:174 ن → 7:175 ن); ölçüm '{{harf 63 → harf3 63, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:175 1-6', "ve-tlu 'aleyhim nebe'e'llezî âteynâhu âyâtinâ", True), say('say 7:175 7-8', "fe-nselexa minhâ", True), say('say 7:175 9-10', "fe-etbe'ahu'ş-şeytânu", True), say('dizi 7 175 9 10', "etbe'a şeytân"), say('say 7:175 11-13', "fe-kâne mine'l-ğâvîn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPV + ''alâ' + 'nebe'' + 'ellezî' + PERF + izafet + 'fe' + PERF + 'min' + 'fe' + PERF + belirli + 'fe' + PERF + 'min' + belirli", "emir; IMPV ('ve-tlu' 1. kelime)", "—", "1P 3 · 2MS 1 · 3FS 1 · 3MP 1 · 3MS 5, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı şeytan (10. kelime; ölçüm rol fail)", "âyetleri verilen kişinin haberinin okunması; onun âyetlerden sıyrılışı, şeytanın onu peşine takışı ve azgınlardan oluşu", "—",
 "muhatap 2MS (ayet içi, 've-tlu' 1. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → emir (ayetler arası)")
D[176] = blok(176, "ve lev şi'nâ le-rafa'nâhu bihâ ve lâkinnehû axlede ile'l-ardi ve-ttebe'a hevâhu fe-meseluhû ke-meseli'l-kelbi in tahmil 'aleyhi yelhes ev terkuhu yelhes zâlike meselu'l-qavmi'llezîne kezzebû bi-âyâtinâ fa-qsusi'l-qasasa le'allehum yetefekkerûn",
 "'ve' + 'lev' + PERF 1P I. bab + 'le' + PERF 1P I. bab + 1P + 3MS + 'bi' + 3FS + 've' + 'lâkinne' + 3MS + PERF 3MS IV. bab + 'ilâ' + belirli 'ard' + 've' + PERF 3MS VIII. bab + 'hevâ' + 3MS + 'fe' + 'mesel' + 3MS + 'ke' + 'mesel' + belirli 'kelb' + 'in' + IMPF 2MS I. bab + ''alâ' + 3MS + IMPF 3MS I. bab + 'ev' + IMPF 2MS I. bab + 3MS + IMPF 3MS I. bab + 'zâ' + 'li' + 'ke' + 'mesel' + belirli 'qavm' + 'ellezîne' + PERF 3MP II. bab + 'bi' + çoğul 'âye' + 1P + 'fe' + IMPV 2MS I. bab + belirli 'qasas' + 'le'alle' + 3MP + IMPF 3MP V. bab",
 "ölçüm edim emir, şart, kip COND 2 · EMPH 1 · IMPV 1; 1P 5 · 2MS 3 · 3FS 1 · 3MP 5 · 3MS 10; bab I. bab ×7 · II. bab ×1 · IV. bab ×1 · V. bab ×1 · VIII. bab ×1",
 "Ölçüm COND 2: 've lev' (1. kelime; 'lev'), 'in' (14. kelime); EMPH 1: 'le-rafa'nâhu' (3. kelime; 'le'); IMPV 1: 'fa-qsusi' (27. kelime); 've lev' (1.) ve 've lâkinnehû' (5.) kelimelerindeki 've' REM; 'lâkinnehû' (5.) ACC; 've-ttebe'a' (9.) kelimesindeki 've' CONJ; 'fe-meseluhû' (11.) ve 'fa-qsusi' (27.) kelimelerindeki 'fe' REM; 'ev' (18.) CONJ; 'zâlike' (21.) DEM; 'llezîne' (24.) REL; 'le'allehum' (29.) ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=3,28); ölçüm '{{HAPAKS: لهث \\*\\(dil sarkıtıp soluma \\(yelhes; korpusta 2 kelime\\)\\)\\* — hapaks z=3,28}}' — satır aynen (yeni kök karşılığı 'dilini sarkıtıp solu-'); n=30 (n z=1,87); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:175 ن → 7:176 ن); ölçüm '{{mm2: \\[27, قصص \\*\\(anlatma; iz sürme\\)\\*\\]}}' — satır aynen; ölçüm '{{simetri \\[3, 5, 14, 1\\]}}' — satır aynen; ölçüm '{{harf 137 → harf3 131, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) قصص ×2 ('fa-qsusi' 27. / 'l-qasasa' 28. kelime); لهث ×2 ('yelhes' 17. / 'yelhes' 20. kelime); مثل ×3 ('fe-meseluhû' 11. / 'ke-meseli' 12. / 'meselu' 22. kelime) (okuma). ",
 cumle(say('say 7:176 1-2', "ve lev şi'nâ", True), say('say 7:176 3-4', "le-rafa'nâhu bihâ", True), say('say 7:176 5-8', "ve lâkinnehû axlede ile'l-ardi", True), say('say 7:176 9-10', "ve-ttebe'a hevâhu", True), say('say 7:176 11-13', "fe-meseluhû ke-meseli'l-kelbi", True))
 + ' ' + cumle(say('say 7:176 22-25', "meselu'l-qavmi'llezîne kezzebû", True), say('say 7:176 23-24', "l-qavmi'llezîne", True), say('say 7:176 23-25', "l-qavmi'llezîne kezzebû", True), say('say 7:176 23-26', "l-qavmi'llezîne kezzebû bi-âyâtinâ", True), say('say 7:176 24-25', "llezîne kezzebû", True), say('say 7:176 25-26', "kezzebû bi-âyâtinâ", True))
 + ' ' + cumle(say('say 7:176 14-17', "in tahmil 'aleyhi yelhes", True), say('say 7:176 18-20', "ev terkuhu yelhes", True), say('say 7:176 21-26', "zâlike meselu'l-qavmi'llezîne kezzebû bi-âyâtinâ", True), say('say 7:176 22-26', "meselu'l-qavmi'llezîne kezzebû bi-âyâtinâ", True), say('dizi 7 176 22 26', "mesel qavm ellezî kezzebe âye"), say('say 7:176 24-26', "llezîne kezzebû bi-âyâtinâ", True), say('dizi 7 176 24 26', "ellezî kezzebe âye"))
 + ' ' + cumle(say('say 7:176 27-28', "fa-qsusi'l-qasasa", True), say('say 7:176 29-30', "le'allehum yetefekkerûn", True), say('dizi 7 176 29 30', "le'alle yetefekkeru")),
 "Ölçüm xref 7:177 (bu blok), 62:5 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'mesel qavm ellezî kezzebe âye' süzgeç GEÇER, 'ellezî kezzebe âye' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lev' + PERF + 'le' + PERF + 'bi' + zamir + 've' + 'lâkinne' + PERF + 'ilâ' + belirli + 've' + PERF + izafet + 'fe' + izafet + 'ke' + izafet + belirli + 'in' + IMPF + ''alâ' + IMPF + 'ev' + IMPF + IMPF + 'zâ' + izafet + belirli + 'ellezîne' + PERF + 'bi' + izafet + 'fe' + IMPV + belirli + 'le'alle' + IMPF", "emir, şart; COND ('lev' 1., 'in' 14. kelime), IMPV ('fa-qsusi' 27. kelime)", "قصص ×2, لهث ×2, مثل ×3; 62:5 ve 25:36 eşi", "1P 5 · 2MS 3 · 3FS 1 · 3MP 5 · 3MS 10, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "dilenseydi âyetlerle yükseltilecek olanın yere saplanışı ve hevesine uyuşu; dilini sarkıtıp soluyan köpek benzetmesi; âyetleri yalanlayan kavmin durumu ve kıssanın anlatılması emri", "—",
 "şart → cevap (ayet içi; COND 'lev' 1. kelime: 'şi'nâ' / 'le-rafa'nâhu' (3. kelime)); şart → cevap (ayet içi; COND 'in' 14. kelime: 'tahmil' / 'yelhes' (17. kelime)); muhatap 2MS (ayet içi, 'tahmil' 15. kelime); şahıs geçişi yok (ayetler arası); edim geçişi emir → emir, şart (ayetler arası)", k="K1 'l-ardi' (8. kelime); B2 'tahmil' (15. kelime).")
D[177] = blok(177, "sâ'e meselen el-qavmu'llezîne kezzebû bi-âyâtinâ ve enfusehum kânû yazlimûn",
 "PERF 3MS I. bab + nekre 'mesel' + belirli 'qavm' + 'ellezîne' + PERF 3MP II. bab + 'bi' + çoğul 'âye' + 1P + 've' + çoğul 'nefs' + 3MP + PERF 3MP I. bab + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 1P 1 · 3MP 7 · 3MS 1; bab I. bab ×3 · II. bab ×1",
 "Ölçüm kip yok; 'llezîne' (4.) REL; 've enfusehum' (7.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=9 (n z=-0,36); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:176 ن → 7:177 ن); ölçüm '{{harf 49 → harf3 47, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "",
 cumle(say('say 7:177 1-6', "sâ'e meselen el-qavmu'llezîne kezzebû bi-âyâtinâ", True), say('say 7:177 2-6', "meselen el-qavmu'llezîne kezzebû bi-âyâtinâ", True), say('dizi 7 177 2 6', "mesel qavm ellezî kezzebe âye"), say('say 7:177 4-6', "llezîne kezzebû bi-âyâtinâ", True), say('dizi 7 177 4 6', "ellezî kezzebe âye"), say('say 7:177 7-9', "ve enfusehum kânû yazlimûn", True))
 + ' ' + cumle(say('say 7:177 3-4', "el-qavmu'llezîne", True), say('say 7:177 3-5', "el-qavmu'llezîne kezzebû", True), say('say 7:177 3-6', "el-qavmu'llezîne kezzebû bi-âyâtinâ", True), say('say 7:177 4-5', "llezîne kezzebû", True), say('say 7:177 5-6', "kezzebû bi-âyâtinâ", True)),
 "Ölçüm xref 7:176 (bu blok), 62:5 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'mesel qavm ellezî kezzebe âye' süzgeç GEÇER, 'ellezî kezzebe âye' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "PERF + nekre + belirli + 'ellezîne' + PERF + 'bi' + izafet + 've' + izafet + PERF + IMPF", "haber; kip yok", "62:5 ve 25:36 eşi", "1P 1 · 3MP 7 · 3MS 1, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "âyetleri yalanlayan kavmin durumunun kötülüğü; kendilerine zulmedişleri", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi emir, şart → haber (ayetler arası)")
out = ['# ── blok 7:175-177 (2026-12-01) ──', 'MEAL47 = {']
for n in range(175, 178):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M47 = {']
for n in range(175, 178):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL47); M.update(M47)']
open('/home/claude/yamalar/metin_7_175_177.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
