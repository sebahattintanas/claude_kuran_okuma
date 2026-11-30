# sûre 7 blok 33 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b33/say2.txt'
os.environ['OLC'] = '/home/claude/b33/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b33')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Firavun kavmi; belalar; denizde boğulma' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0))
_AK2 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[1]).group(0))
_ES3 = _esc(re.search(r'esmâ \S+ 12\. sırada, SON konum, MÜHÜRSÜZ', _OL[2]).group(0))
_HP4 = _esc(re.search(r'HAPAKS: .*? — hapaks z=6,79', _OL[3]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
EMS = "esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — "
T = {}
T[130] = ("konuşan 1P (adsız; 'exaznâ' — 2. kelime); 'le'allehum' 3MP eki (adsız; gönderge 'âle' 3. kelime, 9. kelime); 'yezzekkerûn' 3MP (adsız; gönderge 'âle' 3. kelime, 10. kelime)")
T[131] = ("'câ'ethumu' 3FS (fiil uyumu; 2. kelime — fail 3. kelime); 'câ'ethumu', 'tusibhum' 3MP eki (adsız; gönderge 7:130 3. kelime — 2. ve 8. kelime); 'qâlû' 3MP (adsız; gönderge 7:130 3. kelime, 4. kelime); konuşan 1P eki (adsız; söz içi; 'lenâ' — 5. kelime); 'tusibhum' 3FS (fiil uyumu; 8. kelime — fail 9. kelime); "
          "'yettayyerû' 3MP (adsız; gönderge 7:130 3. kelime, 10. kelime); 'ma'ahû' 3MS eki (adsız; gönderge 'bi-mûsâ' 11. kelime, 13. kelime); 'tâ'iruhum', 'ekserahum' 3MP eki (adsız; gönderge 7:130 3. kelime — 16. ve 20. kelime); 'ya'lemûn' 3MP (adsız; gönderge 7:130 3. kelime, 22. kelime)")
T[132] = ("'ve qâlû' 3MP (adsız; gönderge 7:130 3. kelime, 1. kelime); muhatap 2MS (adsız; söz içi; 'te'tinâ', 'li-tesharenâ' — 3. ve 7. kelime); konuşan 1P eki (adsız; söz içi; 'te'tinâ', 'li-tesharenâ' — 3. ve 7. kelime); 'bihî' 3MS eki (adsız; söz içi; gönderge 'mehmâ' 2. kelime, 4. kelime); 'bihâ' 3FS eki (adsız; söz içi; gönderge 'âyetin' 6. kelime, 8. kelime); "
          "konuşan 1P zamiri (adsız; söz içi; 'nahnu' — 10. kelime); muhatap 2MS eki (adsız; söz içi; 'leke' — 11. kelime)")
T[133] = ("konuşan 1P (adsız; 'fe-erselnâ' — 1. kelime); ''aleyhimu' 3MP eki (adsız; gönderge 7:130 3. kelime, 2. kelime); 'fe'stekberû', 've kânû' 3MP (adsız; gönderge 7:130 3. kelime — 10. ve 11. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 129
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[130] = blok(130, "ve le-qad exaznâ âle fir'avne bi's-sinîne ve naqsin mine's-semerâti le'allehum yezzekkerûn",
 "'ve' + 'le' + 'qad' + PERF 1P I. bab + 1P + 'âl' + özel ad 'fir'avn' + 'bi' + belirli çoğul 'sinîn' + 've' + nekre 'naqs' + 'min' + belirli çoğul 'semere' + 'le'alle' + 3MP + IMPF 3MP V. bab",
 "ölçüm edim haber, kip CERT 1 · EMPH 1; 1P 2 · 3MP 3; bab I. bab ×1 · V. bab ×1",
 "Ölçüm CERT 1: 've le-qad' (1. kelime; 'qad'); EMPH 1: 've le-qad' (1. kelime; 'le'); 've le-qad' (1.) kelimesindeki 've' REM; 'le'allehum' (9.) ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:129 ن → 7:130 ن); ölçüm '{{harf 48 → harf3 47, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "", cumle(say('say 7:130 1-8', "ve le-qad exaznâ âle fir'avne bi's-sinîne ve naqsin mine's-semerâti", True), say('say 7:130 9-10', "le'allehum yezzekkerûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'le' + 'qad' + PERF + izafet + 'bi' + belirli + 've' + nekre + 'min' + belirli + 'le'alle' + IMPF", "haber; CERT ('ve le-qad' 1. kelime), EMPH ('ve le-qad' 1. kelime)", "—", "1P 2 · 3MP 3, sahset ['1', '3'], iltifât 0",
 "aktör adlı 'fir'avne' (4. kelime; ölçüm rol mecrur)", "Firavun hanedanının kıtlık yılları ve ürün eksikliğiyle yakalanışı; düşünme umudu", "—",
 "bölüm içi; şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)", k="K2 's-sinîne' (5. kelime).")
D[131] = blok(131, "fe-izâ câ'ethumu'l-hasenetu qâlû lenâ hâzihî ve in tusibhum seyyi'etun yettayyerû bi-mûsâ ve men ma'ahû elâ innemâ tâ'iruhum 'inde'llâhi ve lâkinne ekserahum lâ ya'lemûn",
 "'fe' + 'izâ' + PERF 3FS I. bab + 3MP + belirli 'hasene' + PERF 3MP I. bab + 'li' + 1P + 'hâ' + 'zâ' + 've' + 'in' + IMPF 3FS IV. bab + 3MP + nekre 'seyyi'e' + IMPF 3MP V. bab + 'bi' + özel ad 'mûsâ' + 've' + 'men' + 'ma'a' + 3MS + 'elâ' + 'inne' + 'mâ' + etken ortaç 'tâ'ir' + 3MP + ''ind' + lafız + 've' + 'lâkinne' + 'ekser' + 3MP + 'lâ' + IMPF 3MP I. bab",
 "ölçüm edim şart, kip COND 1 · NEG 1; 1P 1 · 3FS 2 · 3MP 10 · 3MS 1; bab I. bab ×3 · IV. bab ×1 · V. bab ×1",
 "Ölçüm COND 1: 've in' (7. kelime; 'in'); NEG 1: 'lâ' (21. kelime); ölçüm biçim DIKKAT; 'fe-izâ' (1.) kelimesindeki 'fe' REM; 'fe-izâ' (1.) kelimesindeki 'izâ' T; 'hâzihî' (6.) ATT ve DEM; 've in' (7.) kelimesindeki 've' CONJ; 've men' (12.) kelimesindeki 've' CONJ; 've men' (12.) kelimesindeki 'men' REL; 'ma'ahû' (13.) LOC; 'elâ' (14.) ATT; 'innemâ' (15.) ACC ve PREV; ''inde' (17.) LOC; 've lâkinne' (19.) kelimesindeki 've' REM; 've lâkinne' (19.) kelimesindeki 'lâkinne' ACC (okuma). ",
 "Allah lafzı 18. sırada (ölçüm allah z=0,38); Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK2 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=22 (n z=1,02); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:130 ن → 7:131 ن); ölçüm '{{sayı işareti أَكْثَر}}' — satır aynen; ölçüm '{{simetri \\[4, 5, 11, 1\\]}}' — satır aynen; ölçüm '{{harf 100 → harf3 93, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) طير ×2 ('yettayyerû' 10. / 'tâ'iruhum' 16. kelime) (okuma). ",
 cumle(say('say 7:131 1-3', "fe-izâ câ'ethumu'l-hasenetu", True), say('say 7:131 4-6', "qâlû lenâ hâzihî", True), say('say 7:131 7-9', "ve in tusibhum seyyi'etun", True), say('say 7:131 10-13', "yettayyerû bi-mûsâ ve men ma'ahû", True))
 + ' ' + cumle(say('say 7:131 15-18', "innemâ tâ'iruhum 'inde'llâhi", True), say('say 7:131 17-18', "'inde'llâhi", True), say('dizi 7 131 16 18', "tâ'ir 'inde allâh"), say('say 7:131 17-20', "'inde'llâhi ve lâkinne ekserahum", True), say('dizi 7 131 17 20', "'inde allâh lâkinne ekser"), say('say 7:131 19-22', "ve lâkinne ekserahum lâ ya'lemûn", True)),
 "Ölçüm xref 27:47 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: ''inde allâh lâkinne ekser' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + 'izâ' + PERF + belirli + PERF + 'li' + 'hâ' + 'zâ' + 've' + 'in' + IMPF + nekre + IMPF + 'bi' + özel ad + 've' + 'men' + 'ma'a' + 'elâ' + 'inne' + 'mâ' + izafet + ''ind' + lafız + 've' + 'lâkinne' + izafet + 'lâ' + IMPF", "şart; COND ('ve in' 7. kelime), NEG ('lâ' 21. kelime)", "27:47 eşi, طير ×2", "1P 1 · 3FS 2 · 3MP 10 · 3MS 1, sahset ['1', '3'], iltifât 0",
 "aktör adlı 'bi-mûsâ' (11. kelime; ölçüm rol mecrur)", "iyiliği kendilerine, kötülüğü Mûsâ'ya ve beraberindekilere yorma; uğursuzluğun Allah katında oluşu", "'lenâ hâzihî' (söz içi, 5-6. kelime)",
 "söz açılır (5. kelime); söz kapanır (6. kelime, ayet içi); şart → cevap (ayet içi; COND 'in' 7. kelime: 'tusibhum seyyi'etun' / 'yettayyerû' (10. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi haber → şart (ayetler arası)", b="B1 'yettayyerû' (10. kelime), 'tâ'iruhum' (16. kelime).")
D[132] = blok(132, "ve qâlû mehmâ te'tinâ bihî min âyetin li-tesharenâ bihâ fe-mâ nahnu leke bi-mu'minîn",
 "'ve' + PERF 3MP I. bab + 'mehmâ' + IMPF 2MS I. bab + 1P + 'bi' + 3MS + 'min' + nekre 'âye' + 'li' + IMPF 2MS I. bab + 1P + 'bi' + 3FS + 'fe' + 'mâ' + 1P + 'li' + 2MS + 'bi' + çoğul etken ortaç 'mu'min'",
 "ölçüm edim şart, kip COND 1 · NEG 1; 1P 3 · 2MS 3 · 3FS 1 · 3MP 2 · 3MS 1; bab I. bab ×3",
 "Ölçüm COND 1: 'mehmâ' (2. kelime); NEG 1: 'fe-mâ' (9. kelime; 'mâ'); 've qâlû' (1.) kelimesindeki 've' CONJ; 'li-tesharenâ' (7.) kelimesindeki 'li' PRP; 'fe-mâ' (9.) kelimesindeki 'fe' RSLT (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{" + _ES3 + "}}' — satır aynen; " + EMS + "'bi-mu'minîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (Firavun kavminin olumsuz nitelemesi) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=12 (n z=-0,04); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:131 ن → 7:132 ن); ölçüm '{{simetri \\[4, 2, 8, 1\\]}}' — satır aynen; ölçüm '{{harf 51 → harf3 48, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "", cumle(say('say 7:132 2-8', "mehmâ te'tinâ bihî min âyetin li-tesharenâ bihâ", True), say('say 7:132 9-12', "fe-mâ nahnu leke bi-mu'minîn", True), say('say 7:132 10-12', "nahnu leke bi-mu'minîn", True)),
 "Ölçüm xref okunmuş 2 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + 'mehmâ' + IMPF + 'bi' + 'min' + nekre + 'li' + IMPF + 'bi' + 'fe' + 'mâ' + zamir + 'li' + 'bi' + çoğul", "şart; COND ('mehmâ' 2. kelime), NEG ('fe-mâ' 9. kelime)", "—", "1P 3 · 2MS 3 · 3FS 1 · 3MP 2 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Mûsâ'ya getirilecek her âyeti büyü sayıp inanmayacaklarını söyleyişleri", "'mehmâ te'tinâ bihî min âyetin li-tesharenâ bihâ fe-mâ nahnu leke bi-mu'minîn' (söz içi, 2-12. kelime)",
 "söz açılır (2. kelime); söz kapanır (12. kelime, ayet içi); muhatap 2MS (ayet içi, 'te'tinâ' 3. kelime — hitap); şart → cevap (ayet içi; COND 'mehmâ' 2. kelime: 'te'tinâ bihî min âyetin li-tesharenâ bihâ' / 'fe-mâ nahnu leke bi-mu'minîn' (9. kelime)); şahıs sayısında toplam farkı (2MS 3 · 3. şahıs 4 — kelime başına 3 / 3; ölçüm baskın 2); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi şart → şart (ayetler arası)")
D[133] = blok(133, "fe-erselnâ 'aleyhimu't-tûfâne ve'l-cerâde ve'l-qummale ve'd-dafâdi'a ve'd-deme âyâtin mufassalâtin fe'stekberû ve kânû qavmen mucrimîn",
 "'fe' + PERF 1P IV. bab + 1P + ''alâ' + 3MP + belirli 'tûfân' + 've' + belirli 'cerâd' + 've' + belirli çoğul 'qummal' + 've' + belirli çoğul 'dafâdi'' + 've' + belirli 'dem' + nekre çoğul 'âye' + nekre çoğul edilgen ortaç 'mufassal' + 'fe' + PERF 3MP X. bab + 've' + PERF 3MP I. bab + nekre 'qavm' + çoğul etken ortaç 'mucrim'",
 "ölçüm edim haber, kip yok; 1P 2 · 3MP 5; bab I. bab ×1 · IV. bab ×1 · X. bab ×1",
 "'fe-erselnâ' (1.) kelimesindeki 'fe' REM; 've'l-cerâde' (4.) kelimesindeki 've' CONJ; 've'l-qummale' (5.) kelimesindeki 've' CONJ; 've'd-dafâdi'a' (6.) kelimesindeki 've' CONJ; 've'd-deme' (7.) kelimesindeki 've' CONJ; 'fe'stekberû' (10.) kelimesindeki 'fe' REM; 've kânû' (11.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=6,79); ölçüm '{{" + _HP4 + "}}' — satır aynen (yeni kök karşılıkları 'haşere' ve 'kurbağa'); n=13 (n z=0,06); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:132 ن → 7:133 ن); ölçüm '{{harf 84 → harf3 79, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "", cumle(say('say 7:133 1-9', "fe-erselnâ 'aleyhimu't-tûfâne ve'l-cerâde ve'l-qummale ve'd-dafâdi'a ve'd-deme âyâtin mufassalâtin", True), say('say 7:133 10-13', "fe'stekberû ve kânû qavmen mucrimîn", True), say('dizi 7 133 10 13', "istekbere kâne qavm mucrim"), say('say 7:133 12-13', "qavmen mucrimîn", True)),
 "Ölçüm xref 10:75 (emsal olarak basıldı), 45:31 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + PERF + ''alâ' + belirli + 've' + belirli + 've' + belirli + 've' + belirli + 've' + belirli + nekre + nekre + 'fe' + PERF + 've' + PERF + nekre + çoğul", "haber; kip yok", "10:75 eşi, 45:31 eşi", "1P 2 · 3MP 5, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "tufan, çekirge, haşere, kurbağa ve kanın ayrıntılı âyetler olarak gönderilişi; büyüklenip suçlu bir kavim oluşları", "—",
 "şahıs geçişi 2 → 3 (ayetler arası); edim geçişi şart → haber (ayetler arası)")
out = ['# ── blok 7:130-133 (2026-11-30) ──', 'MEAL33 = {']
for n in range(130, 134):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M33 = {']
for n in range(130, 134):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL33); M.update(M33)']
open('/home/claude/yamalar/metin_7_130_133.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
