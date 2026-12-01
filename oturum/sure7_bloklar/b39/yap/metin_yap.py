# sûre 7 blok 39 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b39/say2.txt'
os.environ['OLC'] = '/home/claude/b39/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b39')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Buzağı; Mûsâ'nın dönüşü; yetmiş kişi' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK4 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[3]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[151] = ("'qâle' 3MS (adsız; gönderge 7:150 3. kelime, 1. kelime); konuşan 1S eki (adsız; söz içi; 'rabbi', 'lî', 've li-exî' — 2., 4. ve 5. kelime); muhatap 2MS (adsız; söz içi; 'ğfir', 've edxilnâ' — 3. ve 6. kelime); konuşan 1P eki (adsız; söz içi; 've edxilnâ' — 6. kelime); "
          "muhatap 2MS eki (adsız; söz içi; 'rahmetike' — 8. kelime); muhatap 2MS zamiri (adsız; söz içi; 've ente' — 9. kelime)")
T[152] = ("'ttexazu' 3MP (adsız; gönderge 'llezîne' 2. kelime, 3. kelime); 'se-yenâluhum' 3MS (fiil uyumu; 5. kelime — fail 6. kelime); 'se-yenâluhum', 'rabbihim' 3MP eki (adsız; gönderge 'llezîne' 2. kelime — 5. ve 8. kelime); konuşan 1P (adsız; 'neczi' — 14. kelime)")
T[153] = ("''amilu', 'tâbû', 've âmenû' 3MP (adsız; gönderge 'llezîne' 1. kelime — 2., 5. ve 8. kelime); 'ba'dihâ' 3FS eki (adsız; gönderge 's-seyyiâti' 3. kelime — 7. ve 12. kelime); muhatap 2MS eki (adsız; 'rabbeke' — 10. kelime)")
T[154] = ("'sekete' 3MS (fiil uyumu; 2. kelime — fail 5. kelime); 'exaze' 3MS (adsız; gönderge 'mûse' 4. kelime, 6. kelime); 'nusxatihâ' 3FS eki (adsız; gönderge 'l-elvâh' 7. kelime, 9. kelime); 'hum' 3MP zamiri (adsız; gönderge 'llezîne' 12. kelime, 13. kelime); 'li-rabbihim' 3MP eki (adsız; gönderge 'llezîne' 12. kelime, 14. kelime); 'yerhebûn' 3MP (adsız; gönderge 'llezîne' 12. kelime, 15. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 150
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[151] = blok(151, "qâle rabbi'ğfir lî ve li-exî ve edxilnâ fî rahmetike ve ente erhamu'r-râhimîn",
 "PERF 3MS I. bab + 'rabb' + 1S + IMPV 2MS I. bab + 'li' + 1S + 've' + 'li' + 'ax' + 1S + 've' + IMPV 2MS IV. bab + 1P + 'fî' + 'rahme' + 2MS + 've' + 2MS + 'erham' + belirli çoğul etken ortaç 'râhim'",
 "ölçüm edim emir, kip IMPV 2; 1P 1 · 1S 3 · 2MS 4 · 3MS 1; bab I. bab ×2 · IV. bab ×1",
 "Ölçüm IMPV 2: 'ğfir' (3. kelime), 've edxilnâ' (6. kelime; 'edxil'); 've li-exî' (5.) ve 've edxilnâ' (6.) kelimelerindeki 've' CONJ; 've ente' (9.) kelimesindeki 've' REM (okuma). ",
 "Lafız yok; Rab 2. sırada (ölçüm rab z=1,62); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak rab, z=1,62); n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:150 ن → 7:151 ن); ölçüm '{{harf 46 → harf3 45, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) رحم ×3 ('rahmetike' 8. / 'erhamu' 10. / 'r-râhimîn' 11. kelime) (okuma). ",
 cumle(say('say 7:151 3-8', "iğfir lî ve li-exî ve edxilnâ fî rahmetik", True), say('say 7:151 9-11', "ve ente erhamu'r-râhimîn", True)),
 "Ölçüm xref okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "PERF + izafet + IMPV + 'li' + zamir + 've' + 'li' + izafet + 've' + IMPV + zamir + 'fî' + izafet + 've' + zamir + izafet + belirli", "emir; IMPV ('ğfir' 3. ve 've edxilnâ' 6. kelime)", "رحم ×3", "1P 1 · 1S 3 · 2MS 4 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Mûsâ'nın kendisi ve kardeşi için Rabbinden bağış dileyişi ve rahmetine sokulmayı isteyişi", "'rabbi'ğfir lî ve li-exî ve edxilnâ fî rahmetike ve ente erhamu'r-râhimîn' (söz içi, 2-11. kelime)",
 "söz açılır (2. kelime); söz kapanır (11. kelime, ayet içi); muhatap 2MS (ayet içi, 'ğfir' 3. kelime); şahıs sayısında beraberlik (1. şahıs 4 · 2MS 4 — ölçüm baskın 2); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi soru, yasak → emir (ayetler arası)")
D[152] = blok(152, "inne'llezîne'ttexazu'l-'icle se-yenâluhum ğadabun min rabbihim ve zilletun fi'l-hayâti'd-dunyâ ve kezâlike neczi'l-mufterîn",
 "'inne' + 'llezî' + PERF 3MP VIII. bab + belirli ''icl' + 'se' + IMPF 3MS I. bab + 3MP + nekre 'ğadab' + 'min' + 'rabb' + 3MP + 've' + nekre 'zille' + 'fî' + belirli 'hayât' + belirli 'dunyâ' + 've' + 'ke' + 'zâ' + IMPF 1P I. bab + belirli çoğul etken ortaç 'mufterî'",
 "ölçüm edim haber, kip FUT 1; 1P 1 · 3MP 4 · 3MS 1; bab I. bab ×2 · VIII. bab ×1",
 "Ölçüm FUT 1: 'se-yenâluhum' (5. kelime; 'se'); 'inne' (1.) ACC; 'llezîne' (2.) REL; 've zilletun' (9.) kelimesindeki 've' CONJ; 've kezâlike' (13.) kelimesindeki 've' REM (okuma). ",
 "Lafız yok; Rab 8. sırada (ölçüm rab z=1,10); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=15 (n z=0,27); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:151 ن → 7:152 ن); ölçüm '{{harf 73 → harf3 69, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:152 1-12', "inne'llezîne'ttexazu'l-'icle se-yenâluhum ğadabun min rabbihim ve zilletun fi'l-hayâti'd-dunyâ", True), say('say 7:152 10-12', "fi'l-hayâti'd-dunyâ", True), say('dizi 7 152 10 12', "fî hayâ dunyâ"), say('say 7:152 13-15', "ve kezâlike neczi'l-mufterîn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'fî hayâ dunyâ' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'inne' + 'llezî' + PERF + belirli + 'se' + IMPF + nekre + 'min' + izafet + 've' + nekre + 'fî' + belirli + belirli + 've' + 'ke' + 'zâ' + IMPF + belirli", "haber; FUT ('se-yenâluhum' 5. kelime)", "—", "1P 1 · 3MP 4 · 3MS 1, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "buzağıyı edinenlere Rablerinden öfke ve dünya hayatında zillet erişeceği; iftira edenlerin böyle cezalandırılışı", "—",
 "şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir → haber (ayetler arası)", b="B4 'l-hayâti' (11. kelime).")
D[153] = blok(153, "ve'llezîne 'amilu's-seyyiâti summe tâbû min ba'dihâ ve âmenû inne rabbeke min ba'dihâ le-ğafûrun rahîm",
 "'ve' + 'llezî' + PERF 3MP I. bab + belirli çoğul 'seyyi'e' + 'summe' + PERF 3MP I. bab + 'min' + 'ba'd' + 3FS + 've' + PERF 3MP IV. bab + 'inne' + 'rabb' + 2MS + 'min' + 'ba'd' + 3FS + 'le' + nekre 'ğafûr' + nekre 'rahîm'",
 "ölçüm edim haber, kip EMPH 1; 2MS 1 · 3FS 2 · 3MP 6; bab I. bab ×2 · IV. bab ×1",
 "Ölçüm EMPH 1: 'le-ğafûrun' (13. kelime; 'le'); 've'llezîne' (1.) kelimesindeki 've' REM; 'summe' (4.) CONJ; 've âmenû' (8.) kelimesindeki 've' CONJ; 'inne' (9.) ACC (okuma). ",
 "Lafız yok; Rab 10. sırada (ölçüm rab z=1,20); ölçüm '{{esmâ غَفُور 13. sırada, SON konum, MÜHÜR \\| رَحِيم 14. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 'inne rabbeke min ba'dihâ le-ğafûrun rahîm', kural ''inne/enne' haberi → ilahi' (Rab) ve 'rahîm' için kural ''inne/enne' haberi → ilahi' (Rab; morph ADJ ile 'ğafûr'un sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=14 (n z=0,17); ölçüm '{{fâsıla " + _F[2] + " → م, N sınıfı}}' — satır aynen (7:152 ن → 7:153 م); ölçüm '{{simetri \\[4, 4, 9, 1\\]}}' — satır aynen; ölçüm '{{harf 67 → harf3 60, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) بعد ×2 ('ba'dihâ' 7. / 'ba'dihâ' 12. kelime) (okuma). ",
 cumle(say('say 7:153 1-8', "ve'llezîne 'amilu's-seyyiâti summe tâbû min ba'dihâ ve âmenû", True), say('say 7:153 9-14', "inne rabbeke min ba'dihâ le-ğafûrun rahîm", True), say('dizi 7 153 9 14', "inne rabb min ba'd ğafûr rahîm")),
 "Ölçüm xref 16:110 (emsal olarak basıldı), 16:119 (basılmış).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'llezî' + PERF + belirli + 'summe' + PERF + 'min' + izafet + 've' + PERF + 'inne' + izafet + 'min' + izafet + 'le' + nekre + nekre", "haber; EMPH ('le-ğafûrun' 13. kelime)", "16:110 eşi, بعد ×2", "2MS 1 · 3FS 2 · 3MP 6, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "kötülük işleyip ardından tövbe ve iman edenler için Rabbin bağışlayıcılığı ve merhameti", "—",
 "muhatap 2MS (ayet içi, 'rabbeke' 10. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[154] = blok(154, "ve lemmâ sekete 'an mûse'l-ğadabu exaze'l-elvâh ve fî nusxatihâ huden ve rahmetun li'llezîne hum li-rabbihim yerhebûn",
 "'ve' + 'lemmâ' + PERF 3MS I. bab + ''an' + özel ad 'mûsâ' + belirli 'ğadab' + PERF 3MS I. bab + belirli çoğul 'levh' + 've' + 'fî' + 'nusxa' + 3FS + nekre 'hudâ' + 've' + nekre 'rahme' + 'li' + 'llezî' + 3MP + 'li' + 'rabb' + 3MP + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 3FS 1 · 3MP 4 · 3MS 2; bab I. bab ×3",
 "Ölçüm kip yok; 've lemmâ' (1.) kelimesindeki 've' REM ve 'lemmâ' T; 've fî' (8.) kelimesindeki 've' CIRC; 've rahmetun' (11.) kelimesindeki 've' CONJ; 'li'llezîne' (12.) REL (okuma). ",
 "Lafız yok; Rab 14. sırada (ölçüm rab z=1,10); esmâ yok (ölçüm); ölçüm '{{" + _AK4 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=3,28); ölçüm '{{HAPAKS: سكت \\*\\(susma, dinme \\(sekete; korpusta 1\\)\\)\\* — hapaks z=3,28}}' — satır aynen (yeni kök karşılığı 'yatış-'); n=15 (n z=0,27); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:153 م → 7:154 ن); ölçüm '{{simetri \\[3, 3, 12, 1\\]}}' — satır aynen; ölçüm '{{harf 66 → harf3 63, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:154 1-7', "ve lemmâ sekete 'an mûse'l-ğadabu exaze'l-elvâh", True), say('say 7:154 8-15', "ve fî nusxatihâ huden ve rahmetun li'llezîne hum li-rabbihim yerhebûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lemmâ' + PERF + ''an' + özel ad + belirli + PERF + belirli + 've' + 'fî' + izafet + nekre + 've' + nekre + 'li' + 'llezî' + zamir + 'li' + izafet + IMPF", "haber; kip yok", "—", "3FS 1 · 3MP 4 · 3MS 2, sahset ['3'], iltifât 0",
 "aktör adlı 'mûse' (4. kelime; ölçüm rol mecrur)", "Mûsâ'nın öfkesi yatışınca levhaları alışı; levhaların nüshasında Rablerinden korkanlar için yol gösterici ve rahmet", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
out = ['# ── blok 7:151-154 (2026-12-01) ──', 'MEAL39 = {']
for n in range(151, 155):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M39 = {']
for n in range(151, 155):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL39); M.update(M39)']
open('/home/claude/yamalar/metin_7_151_154.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
