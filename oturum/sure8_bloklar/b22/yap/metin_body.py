# sûre 8 blok 22 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b22/say2.txt'
os.environ['OLC'] = '/home/claude/b22/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b22')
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
T[61] = ("'cenehû' 3MP (adsız; gönderge 8:59 3. kelime — 2. kelime); muhatap 2MS (adsız; 'fe'cneh', 've tevekkel' — 4. ve 6. kelime); 'lehâ' 3FS zamiri (adsız; cins uyumsuz, 'selm' müennes sayılır; gönderge 'li's-selmi' 3. kelime — 5. kelime); 'innehû' 3MS eki (adsız; gönderge 'llâhi' 8. kelime — 9. kelime); 'huve' 3MS zamiri (adsız; gönderge 'llâhi' 8. kelime — 10. kelime)")
T[62] = ("'yurîdû' 3MP (adsız; gönderge 8:59 3. kelime — 2. kelime); 'yaxde'ûke' 3MP (adsız; gönderge 8:59 3. kelime — 4. kelime); 'eyyedeke' 3MS (adsız; gönderge 'llâhu' 7. kelime — 10. kelime); muhatap 2MS eki (adsız; 'yaxde'ûke', 'hasbeke', 'eyyedeke' — 4., 6. ve 10. kelime); 'huve' 3MS zamiri (adsız; gönderge 'llâhu' 7. kelime — 8. kelime); 'bi-nasrihî' 3MS eki (adsız; gönderge 'llâhu' 7. kelime — 11. kelime)")
T[63] = ("'ve ellefe' 3MS (adsız; gönderge 8:62 7. kelime — 1. kelime); muhatap 2MS (adsız; 'enfeqte', 'ellefte' — 5. ve 11. kelime); 'ellefe' 3MS (adsız; gönderge 'llâhe' 15. kelime — 16. kelime); 'qulûbihim' 3MP eki (adsız; gönderge 8:62 12. kelime; 'qulûbihim', 'qulûbihim', 'beynehum' — 3., 13. ve 17. kelime); 'innehû' 3MS eki (adsız; gönderge 'llâhe' 15. kelime — 18. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 60
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

_SI = re.search(r'sayı işareti [^·]*?(?= · )', _OL[2]).group(0)
ES61 = "ölçüm '{{esmâ سَمِيع 11\\. sırada, SON konum, MÜHÜR \\| عَلِيم 12\\. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 'innehû huve's-semî'u'l-'alîm', kural ''inne/enne' haberi → ilahi' (Allah) ve ''alîm' için kural ''inne/enne' haberi → ilahi' (Allah; morph ADJ ile 'semî''in sıfatı) (okuma);"
ES62 = "ölçüm '{{esmâ مُؤْمِن 12\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 've bi'l-mu'minîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenler) (okuma); aktör yok (ölçüm)."
ES63 = "ölçüm '{{esmâ عَزِيز 19\\. sırada, SON konum, MÜHÜR \\| حَكِيم 20\\. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 'innehû 'azîzun hakîm', kural ''inne/enne' haberi → ilahi' (Allah) ve 'hakîm' için kural ''inne/enne' haberi → ilahi' (Allah; morph ADJ ile ''azîz'in sıfatı) (okuma);"
TR61 = "ve in cenehû li's-selmi fe'cneh lehâ ve tevekkel 'ale'llâhi innehû huve's-semî'u'l-'alîm"
TR62 = "ve in yurîdû en yaxde'ûke fe-inne hasbeke'llâhu huve'llezî eyyedeke bi-nasrihî ve bi'l-mu'minîn"
TR63 = "ve ellefe beyne qulûbihim lev enfeqte mâ fi'l-ardi cemî'an mâ ellefte beyne qulûbihim ve lâkinna'llâhe ellefe beynehum innehû 'azîzun hakîm"
D = {}
D[61] = blok(61, TR61,
 "'ve' + 'in' + PERF 3MP I. bab + 3MP + 'li' + belirli 'selm' + 'fe' + IMPV 2MS I. bab + 'li' + 3FS + 've' + IMPV 2MS V. bab + ''alâ' + özel ad 'allâh' + 'inne' + 3MS + 3MS + belirli 'semî'' + belirli ''alîm'",
 "ölçüm edim emir, şart, kip COND 1 · IMPV 2; 2MS 2 · 3FS 1 · 3MP 2 · 3MS 2; bab I. bab ×2 · V. bab ×1",
 "Ölçüm COND 1: 've in' (1. kelime); IMPV 2: 'fe'cneh' (4. kelime), 've tevekkel' (6. kelime); 've in' (1.) kelimesindeki 've' REM; 'li's-selmi' içindeki 'li' (3.) P; 'fe'cneh' (4.) kelimesindeki 'fe' RSLT; 'lehâ' (5.) kelimesindeki 'li' P; 've tevekkel' (6.) kelimesindeki 've' CONJ; ''ale' (7.) P; 'innehû' (9.) ACC (okuma). ",
 "Allah lafzı 8. sırada (ölçüm allah z=1,14); Rab yok; " + ES61 + " Aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=12 (n z=-0,04); ölçüm '{{fâsıla " + _F[0] + " → م, N sınıfı}}' — satır aynen (8:60 ن → 8:61 م); ölçüm '{{harf 54 → harf3 50, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) جنح ×2 ('cenehû' 2. / 'fe'cneh' 4. kelime) (okuma). ",
 cumle(say('say 8:61 1-12', TR61, True), say('say 8:61 1-5', "ve in cenehû li's-selmi fe'cneh lehâ", True), say('say 8:61 6-8', "ve tevekkel 'ale'llâhi", True), say('dizi 8 61 6 8', "tevekkel 'alâ allâh"), say('say 8:61 9-12', "innehû huve's-semî'u'l-'alîm", True), say('dizi 8 61 9 12', "inne _ semî' 'alîm"), say('dizi 8 61 11 12', "semî' 'alîm")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'tevekkel 'alâ allâh' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'in' + PERF + 'li' + belirli + 'fe' + IMPV + 'li' + zamir + 've' + IMPV + ''alâ' + lafız + 'inne' + zamir + belirli + belirli",
 "emir, şart; COND ('ve in' 1. kelime), IMPV ('fe'cneh' 4. kelime, 've tevekkel' 6. kelime)", "جنح ×2", "2MS 2 · 3FS 1 · 3MP 2 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "barışa yönelirlerse barışa yönelme ve Allah'a dayanma buyruğu; Allah'ın işiten ve bilen oluşu", "—",
 "şart → cevap (ayet içi; COND 'in' 1. kelime: 'cenehû' / 'fe'cneh' (4. kelime)); muhatap 2MS (ayet içi, 'fe'cneh' 4. kelime); muhatap geçişi 2MP → 2MS (ayetler arası); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, yasak, şart → emir, şart (ayetler arası)", b="B3 'semî'u' (11. kelime).")
D[62] = blok(62, TR62,
 "'ve' + 'in' + IMPF 3MP IV. bab + 3MP + 'en' + IMPF 3MP I. bab + 3MP + 2MS + 'fe' + 'inne' + 'hasb' + 2MS + özel ad 'allâh' + 3MS + 'ellezî' + PERF 3MS II. bab + 2MS + 'bi' + 'nasr' + 3MS + 've' + 'bi' + belirli çoğul etken ortaç 'mu'min'",
 "ölçüm edim şart, kip COND 1; 2MS 3 · 3MP 4 · 3MS 3; bab I. bab ×1 · II. bab ×1 · IV. bab ×1",
 "Ölçüm COND 1: 've in' (1. kelime); 've in' (1.) kelimesindeki 've' CONJ; 'en' (3.) SUB; 'fe-inne' (5.) kelimesindeki 'fe' RSLT ve 'inne' ACC; 'llezî' (9.) REL; 'bi-nasrihî' (11.) kelimesindeki 'bi' P; 've bi'l-mu'minîn' (12.) kelimesindeki 've' CONJ ve 'bi' P (okuma). ",
 "Allah lafzı 7. sırada (ölçüm allah z=1,14); Rab yok; " + ES62 + " Ölçüm '{{yıldız yok}}' — satır aynen; n=12 (n z=-0,04); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:61 م → 8:62 ن); ölçüm '{{harf 56 → harf3 53, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "",
 cumle(say('say 8:62 1-12', TR62, True), say('say 8:62 1-4', "ve in yurîdû en yaxde'ûke", True), say('say 8:62 5-7', "fe-inne hasbeke'llâhu", True), say('say 8:62 8-12', "huve'llezî eyyedeke bi-nasrihî ve bi'l-mu'minîn", True), say('say 8:62 10-11', "eyyedeke bi-nasrihî", True), say('dizi 8 62 10 11', "eyyede nasr"), say('say 8:62 11-11', "bi-nasrihî", True)),
 "Ölçüm xref 3:13 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'in' + IMPF + 'en' + IMPF + 'fe' + 'inne' + izafet + lafız + zamir + 'ellezî' + PERF + 'bi' + izafet + 've' + 'bi' + belirli",
 "şart; COND ('ve in' 1. kelime)", "3:13 eşi", "2MS 3 · 3MP 4 · 3MS 3, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "aldatmak isterlerse Allah'ın yetmesi; Allah'ın muhatabı yardımıyla ve iman edenlerle desteklemesi", "—",
 "şart → cevap (ayet içi; COND 'in' 1. kelime: 'yurîdû' / 'fe-inne' (5. kelime)); muhatap 2MS (ayet içi, 'yaxde'ûke' 4. kelime); şahıs geçişi yok (ayetler arası); edim geçişi emir, şart → şart (ayetler arası)")
D[63] = blok(63, TR63,
 "'ve' + PERF 3MS II. bab + 'beyn' + çoğul 'qalb' + 3MP + 'lev' + PERF 2MS IV. bab + 2MS + 'mâ' + 'fî' + belirli 'ard' + nekre 'cemî'' + 'mâ' + PERF 2MS II. bab + 2MS + 'beyn' + çoğul 'qalb' + 3MP + 've' + 'lâkinne' + özel ad 'allâh' + PERF 3MS II. bab + 'beyn' + 3MP + 'inne' + 3MS + nekre ''azîz' + nekre 'hakîm'",
 "ölçüm edim şart, kip COND 1 · NEG 1; 2MS 4 · 3MP 3 · 3MS 3; bab II. bab ×3 · IV. bab ×1",
 "Ölçüm COND 1: 'lev' (4. kelime); NEG 1: 'mâ' (10. kelime); 've ellefe' (1.) kelimesindeki 've' CONJ; 'mâ' (6.) REL; 'fi'l-ardi' içindeki 'fî' (7.) P; 've lâkinna' (14.) kelimesindeki 've' REM ve 'lâkinna' ACC; 'innehû' (18.) ACC (okuma). ",
 "Allah lafzı 15. sırada (ölçüm allah z=0,47); Rab yok; " + ES63 + " Aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=20 (n z=0,81); ölçüm '{{sayı işareti أَلَّفَ, أَلَّفَ, أَلَّفَ}}' — satır aynen; ölçüm '{{fâsıla " + _F[2] + " → م, N sınıfı}}' — satır aynen (8:62 ن → 8:63 م); ölçüm '{{simetri \\[6, 1, 11, 2\\]}}' — satır aynen; ölçüm '{{harf 81 → harf3 76, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) ألف ×3 ('ve ellefe' 1. / 'ellefte' 11. / 'ellefe' 16. kelime); بين ×3 ('beyne' 2. / 'beyne' 12. / 'beynehum' 17. kelime); قلب ×2 ('qulûbihim' 3. / 'qulûbihim' 13. kelime) (okuma). ",
 cumle(say('say 8:63 1-20', TR63, True), say('say 8:63 1-3', "ve ellefe beyne qulûbihim", True), say('dizi 8 63 1 3', "ellefe beyn qalb"), say('say 8:63 2-2', "beyne", True), say('say 8:63 4-13', "lev enfeqte mâ fi'l-ardi cemî'an mâ ellefte beyne qulûbihim", True), say('say 8:63 11-13', "ellefte beyne qulûbihim", True))
 + ' ' + cumle(say('say 8:63 14-17', "ve lâkinna'llâhe ellefe beynehum", True), say('say 8:63 18-20', "innehû 'azîzun hakîm", True), say('dizi 8 63 18 20', "inne 'azîz hakîm"), say('dizi 8 63 19 20', "'azîz hakîm")),
 "Ölçüm xref 3:103 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: 'mâ ellefte' / 'ellefe' — ayetler arası: yok",
 "'ve' + PERF + izafet + izafet + 'lev' + PERF + 'mâ' + 'fî' + belirli + nekre + 'mâ' + PERF + izafet + izafet + 've' + 'lâkinne' + lafız + PERF + izafet + 'inne' + nekre + nekre",
 "şart; COND ('lev' 4. kelime), NEG ('mâ' 10. kelime)", "3:103 eşi; ألف ×3, بين ×3, قلب ×2", "2MS 4 · 3MP 3 · 3MS 3, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'ın kalplerin arasını birleştirmesi; yeryüzündekilerin hepsi harcansa da muhatabın birleştiremeyeceği; Allah'ın güçlü, hüküm ve hikmet sahibi oluşu", "—",
 "şart → cevap (ayet içi; COND 'lev' 4. kelime: 'enfeqte' / 'mâ ellefte' (10. kelime)); muhatap 2MS (ayet içi, 'enfeqte' 5. kelime); toplam farkı (şahıs toplamları 2: 4 · 3: 6 — ölçüm baskın 2); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi şart → şart (ayetler arası); bölüm kapanışı", k="K1 'l-ardi' (8. kelime).", b="B3 'qulûbihim' (3. kelime), 'qulûbihim' (13. kelime).")
out = ['# ── blok 8:61-63 (2026-12-03) ──', 'MEAL22 = {']
for n in range(61, 64):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M22 = {']
for n in range(61, 64):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL22); M.update(M22)']
open('/home/claude/yamalar/metin_8_61_63.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
