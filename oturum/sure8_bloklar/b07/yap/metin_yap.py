# sûre 8 blok 7 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b07/say2.txt'
os.environ['OLC'] = '/home/claude/b07/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b07')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Allah'a ve elçiye icabet; emanet; furkan' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[20] = ("muhatap 2MP (adsız; 'atî'û', 'tevellev', 'tesme'ûn' — 4., 8. ve 11. kelime); muhatap 2MP zamiri (adsız; 've entum' — 10. kelime); 'âmenû' 3MP (adsız; gönderge 'llezîne' 2. kelime — 3. kelime); 've rasûlehû' 3MS eki (adsız; gönderge 'llâhe' 5. kelime — 6. kelime); ''anhu' 3MS eki (adsız; gönderge 'rasûlehû' 6. kelime — 9. kelime)")
T[21] = ("muhatap 2MP (adsız; 'tekûnû' — 2. kelime); 'qâlû' 3MP (adsız; gönderge 'ke'llezîne' 3. kelime — 4. kelime); konuşan 1P (adsız; söz içi; gönderge 'ke'llezîne' 3. kelime; 'semi'nâ' — 5. kelime); 've hum' 3MP zamiri (adsız; gönderge 'ke'llezîne' 3. kelime — 6. kelime); 'yesme'ûn' 3MP (adsız; gönderge 'ke'llezîne' 3. kelime — 8. kelime)")
T[22] = ("'ya'qilûn' 3MP (adsız; gönderge 'llezîne' 8. kelime — 10. kelime)")
T[23] = ("''alima' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); 'fîhim' 3MP eki (adsız; gönderge 8:22 8. kelime — 4. kelime); 'le-esme'ahum' 3MS (adsız; gönderge 'llâhu' 3. kelime — 6. kelime); 'le-esme'ahum' 3MP eki (adsız; gönderge 8:22 8. kelime — 6. kelime); 've lev esme'ahum' 3MS (adsız; gönderge 'llâhu' 3. kelime — 8. kelime); 've lev esme'ahum' 3MP eki (adsız; gönderge 8:22 8. kelime — 8. kelime); 'le-tevellev' 3MP (adsız; gönderge 8:22 8. kelime — 9. kelime); 've hum' 3MP zamiri (adsız; gönderge 8:22 8. kelime — 10. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 19
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[20] = blok(20, "yâ eyyuhe'llezîne âmenû atî'û'llâhe ve rasûlehû ve lâ tevellev 'anhu ve entum tesme'ûn",
 "'yâ' + 'eyy' + 'ellezî' + PERF 3MP IV. bab + 3MP + IMPV 2MP IV. bab + 2MP + özel ad 'allâh' + 've' + 'rasûl' + 3MS + 've' + 'lâ' + IMPF 2MP V. bab + 2MP + ''an' + 3MS + 've' + 2MP + IMPF 2MP I. bab + 2MP",
 "ölçüm edim emir, yasak, nida, kip IMPV 1 · PRO 1 · VOC 1; 2MP 7 · 3MP 2 · 3MS 2; bab I. bab ×1 · IV. bab ×2 · V. bab ×1",
 "Ölçüm IMPV 1: 'atî'û' (4. kelime); PRO 1: 've lâ' (7. kelime); VOC 1: 'yâ eyyuhe' (1. kelime); ölçüm biçim DIKKAT + NEHY; 'llezîne' (2.) REL; 've rasûlehû' (6.) ve 've lâ' (7.) kelimelerindeki 've' CONJ; 've entum' (10.) kelimesindeki 've' CIRC (okuma). ",
 "Allah lafzı 5. sırada (ölçüm allah z=1,29); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:19 ن → 8:20 ن); ölçüm '{{harf 58 → harf3 54, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 3}}' — satır aynen.",
 "",
 cumle(say('say 8:20 1-11', "yâ eyyuhe'llezîne âmenû atî'û'llâhe ve rasûlehû ve lâ tevellev 'anhu ve entum tesme'ûn", True), say('say 8:20 1-3', "yâ eyyuhe'llezîne âmenû", True), say('dizi 8 20 1 3', "eyy ellezî âmene"), say('say 8:20 1-5', "yâ eyyuhe'llezîne âmenû atî'û'llâhe", True), say('dizi 8 20 1 5', "eyy ellezî âmene etâ'a allâh"), say('say 8:20 4-5', "atî'û'llâhe", True))
 + ' ' + cumle(say('say 8:20 4-6', "atî'û'llâhe ve rasûlehû", True), say('dizi 8 20 4 6', "etâ'a allâh rasûl"), say('say 8:20 4-7', "atî'û'llâhe ve rasûlehû ve lâ", True), say('dizi 8 20 4 7', "etâ'a allâh rasûl lâ"), say('say 8:20 7-9', "ve lâ tevellev 'anhu", True), say('say 8:20 10-11', "ve entum tesme'ûn", True)),
 "Ölçüm xref 3:32 (emsal olarak basıldı), 4:59 (emsal olarak basıldı), 47:33 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıpları: 'etâ'a allâh rasûl _' süzgeç GEÇER, 'eyy _ âmene' süzgeç GEÇER, 'etâ'a allâh rasûl' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'yâ' + 'eyy' + 'ellezî' + PERF + IMPV + lafız + 've' + izafet + 've' + 'lâ' + IMPF + ''an' + 've' + zamir + IMPF", "emir, yasak, nida; IMPV ('atî'û' 4. kelime), PRO ('ve lâ' 7. kelime), VOC ('yâ eyyuhe' 1. kelime)", "3:32, 4:59, 47:33 eşi", "2MP 7 · 3MP 2 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "iman edenlere Allah'a ve elçisine itaat buyruğu; işitirken ondan yüz çevirme yasağı", "—",
 "nidâ (1. kelime); muhatap 2MP (ayet içi, 'atî'û' 4. kelime); şahıs geçişi yok (ayetler arası); edim geçişi şart → emir, yasak, nida (ayetler arası); bölüm açılışı", b="B3 'tesme'ûn' (11. kelime).")
D[21] = blok(21, "ve lâ tekûnû ke'llezîne qâlû semi'nâ ve hum lâ yesme'ûn",
 "'ve' + 'lâ' + IMPF 2MP I. bab + 2MP + 'ke' + 'ellezî' + PERF 3MP I. bab + 3MP + PERF 1P I. bab + 1P + 've' + 3MP + 'lâ' + IMPF 3MP I. bab + 3MP",
 "ölçüm edim yasak, kip NEG 1 · PRO 1; 1P 2 · 2MP 2 · 3MP 5; bab I. bab ×4",
 "Ölçüm NEG 1: 'lâ' (7. kelime); PRO 1: 've lâ' (1. kelime); ölçüm biçim NEHY; 've lâ' (1.) kelimesindeki 've' CONJ; 'ke'llezîne' (3.) kelimesindeki 'ellezî' REL; 've hum' (6.) kelimesindeki 've' CIRC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=8 (n z=-0,47); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:20 ن → 8:21 ن); ölçüm '{{simetri \\[3, 3, 6, 1\\]}}' — satır aynen; ölçüm '{{harf 38 → harf3 36, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) سمع ×2 ('semi'nâ' 5. / 'yesme'ûn' 8. kelime) (okuma). ",
 cumle(say('say 8:21 1-8', "ve lâ tekûnû ke'llezîne qâlû semi'nâ ve hum lâ yesme'ûn", True), say('say 8:21 1-5', "ve lâ tekûnû ke'llezîne qâlû semi'nâ", True), say('say 8:21 1-3', "ve lâ tekûnû ke'llezîne", True), say('dizi 8 21 1 3', "lâ kâne ellezî"), say('say 8:21 4-5', "qâlû semi'nâ", True), say('say 8:21 6-8', "ve hum lâ yesme'ûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: '_ kâne _' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lâ' + IMPF + 'ke' + 'ellezî' + PERF + PERF + 've' + zamir + 'lâ' + IMPF", "yasak; PRO ('ve lâ' 1. kelime), NEG ('lâ' 7. kelime)", "سمع ×2", "1P 2 · 2MP 2 · 3MP 5, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "işitmedikleri hâlde işittik diyenler gibi olma yasağı", "'semi'nâ' (söz içi, 5. kelime)",
 "muhatap 2MP (ayet içi, 'tekûnû' 2. kelime); söz açılır (5. kelime); konuşan 1P (ayet içi, 'semi'nâ' 5. kelime); söz kapanır (5. kelime, ayet içi); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, yasak, nida → yasak (ayetler arası)", b="B3 'semi'nâ' (5. kelime); B3 'yesme'ûn' (8. kelime).")
D[22] = blok(22, "inne şerra'd-devâbbi 'inda'llâhi's-summu'l-bukmu'llezîne lâ ya'qilûn",
 "'inne' + 'şerr' + belirli çoğul 'dâbbe' + ''ind' + özel ad 'allâh' + belirli çoğul 'esamm' + belirli çoğul 'ebkem' + 'ellezî' + 'lâ' + IMPF 3MP I. bab + 3MP",
 "ölçüm edim haber, kip NEG 1; 3MP 2; bab I. bab ×1",
 "Ölçüm NEG 1: 'lâ' (9. kelime); 'inne' (1.) ACC; ''inda'llâhi' (4.) kelimesindeki ''ind' LOC; 'llezîne' (8.) REL (okuma). ",
 "Allah lafzı 5. sırada (ölçüm allah z=1,47); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (8:21 ن → 8:22 ن); ölçüm '{{harf 40 → harf3 39, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:22 1-10', "inne şerra'd-devâbbi 'inda'llâhi's-summu'l-bukmu'llezîne lâ ya'qilûn", True), say('say 8:22 1-5', "inne şerra'd-devâbbi 'inda'llâhi", True), say('dizi 8 22 1 5', "inne şerr dâbbe 'ind allâh"), say('say 8:22 6-7', "s-summu'l-bukmu", True), say('say 8:22 8-10', "llezîne lâ ya'qilûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: '_ şerr dâbbe 'ind allâh' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'inne' + izafet + belirli + izafet + lafız + belirli + belirli + 'ellezî' + 'lâ' + IMPF", "haber; NEG ('lâ' 9. kelime)", "—", "3MP 2, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah katında canlıların en kötüsünün akletmeyen sağırlar ve dilsizler oluşu", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi yasak → haber (ayetler arası)", b="B1 'devâbbi' (3. kelime).")
D[23] = blok(23, "ve lev 'alima'llâhu fîhim xayran le-esme'ahum ve lev esme'ahum le-tevellev ve hum mu'ridûn",
 "'ve' + 'lev' + PERF 3MS I. bab + özel ad 'allâh' + 'fî' + 3MP + nekre 'xayr' + 'le' + PERF 3MS IV. bab + 3MP + 've' + 'lev' + PERF 3MS IV. bab + 3MP + 'le' + PERF 3MP V. bab + 3MP + 've' + 3MP + çoğul etken ortaç 'mu'rid'",
 "ölçüm edim şart, kip COND 2 · EMPH 2; 3MP 6 · 3MS 3; bab I. bab ×1 · IV. bab ×2 · V. bab ×1",
 "Ölçüm COND 2: 've lev' (1. kelime), 've lev' (7. kelime); EMPH 2: 'le-esme'ahum' (6. kelime), 'le-tevellev' (9. kelime); 've lev' (1.) kelimesindeki 've' REM; 've lev' (7.) kelimesindeki 've' CONJ; 've hum' (10.) kelimesindeki 've' CIRC (okuma). ",
 "Allah lafzı 3. sırada (ölçüm allah z=1,29); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (8:22 ن → 8:23 ن); ölçüm '{{harf 52 → harf3 49, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) سمع ×2 ('le-esme'ahum' 6. / 'esme'ahum' 8. kelime) (okuma). ",
 cumle(say('say 8:23 1-11', "ve lev 'alima'llâhu fîhim xayran le-esme'ahum ve lev esme'ahum le-tevellev ve hum mu'ridûn", True), say('say 8:23 1-5', "ve lev 'alima'llâhu fîhim xayran", True), say('say 8:23 7-8', "ve lev esme'ahum", True), say('say 8:23 10-11', "ve hum mu'ridûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lev' + PERF + lafız + 'fî' + nekre + 'le' + PERF + 've' + 'lev' + PERF + 'le' + PERF + 've' + zamir + etken ortaç", "şart; COND ('ve lev' 1. kelime, 've lev' 7. kelime), EMPH ('le-esme'ahum' 6. kelime, 'le-tevellev' 9. kelime)", "سمع ×2", "3MP 6 · 3MS 3, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah onlarda hayır bilseydi işittireceği; işittirse bile yüz çevirecekleri", "—",
 "şart → cevap (ayet içi; COND 'lev' 1. kelime: ''alima' / 'le-esme'ahum' (6. kelime)); şart → cevap (ayet içi; COND 'lev' 7. kelime: 'esme'ahum' / 'le-tevellev' (9. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi haber → şart (ayetler arası)", b="B3 'esme'ahum' (6. kelime); B3 'esme'ahum' (8. kelime).")
out = ['# ── blok 8:20-23 (2026-12-03) ──', 'MEAL7 = {']
for n in range(20, 24):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M7 = {']
for n in range(20, 24):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL7); M.update(M7)']
open('/home/claude/yamalar/metin_8_20_23.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
