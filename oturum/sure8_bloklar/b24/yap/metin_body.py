# sûre 8 blok 24 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b24/say2.txt'
os.environ['OLC'] = '/home/claude/b24/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b24')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Sayı oranı; esirler' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

T = {}
T[67] = ("'kâne' 3MS (adsız; ismi 'en yekûne' cümlesi — 2. kelime); 'yekûne' 3MS (fiil uyumu; 5. kelime — fail 7. kelime; sayı farkı — fail çoğul, fiil öne geçmiş); 'yusxine' 3MS (adsız; gönderge 'li-nebiyyin' 3. kelime — 9. kelime); muhatap 2MP (adsız; 'turîdûne' — 12. kelime); 'yurîdu' 3MS (adsız; gönderge 've'llâhu' 15. kelime — 16. kelime); 'lehû' 3MS zamiri (adsız; gönderge 'li-nebiyyin' 3. kelime — 6. kelime)")
T[68] = ("'sebeqa' 3MS (adsız; gönderge 'kitâbun' 2. kelime — 5. kelime); 'le-messekum' 3MS (fiil uyumu; 6. kelime — fail 9. kelime); muhatap 2MP (adsız; 'exaztum' — 8. kelime); muhatap 2MP eki (adsız; 'le-messekum' — 6. kelime)")
T[69] = ("muhatap 2MP (adsız; 'kulû', 'ğanimtum', 'ttequ' — 1., 3. ve 6. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 66
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

TR67 = "mâ kâne li-nebiyyin en yekûne lehû esrâ hattâ yusxine fi'l-ardi turîdûne 'arada'd-dunyâ ve'llâhu yurîdu'l-âxirate ve'llâhu 'azîzun hakîm"
TR68 = "levlâ kitâbun mine'llâhi sebeqa le-messekum fîmâ exaztum 'azâbun 'azîm"
TR69 = "fe-kulû mimmâ ğanimtum halâlen tayyiben ve'ttequ'llâhe inna'llâhe ğafûrun rahîm"
D = {}
D[67] = blok(67, TR67,
 "'mâ' + PERF 3MS I. bab + 'li' + nekre 'nebiyy' + 'en' + IMPF 3MS I. bab + 'li' + 3MS + çoğul 'esîr' + 'hattâ' + IMPF 3MS IV. bab + 'fî' + belirli 'ard' + IMPF 2MP IV. bab + 2MP + ''arad' + belirli 'dunyâ' + 've' + özel ad 'allâh' + IMPF 3MS IV. bab + belirli 'âxir' + 've' + özel ad 'allâh' + nekre ''azîz' + nekre 'hakîm'",
 "ölçüm edim haber, kip NEG 1; 2MP 2 · 3MS 5; bab I. bab ×2 · IV. bab ×3",
 "Ölçüm NEG 1: 'mâ' (1. kelime); 'li-nebiyyin' (3.) kelimesindeki 'li' P; 'en' (4.) SUB; 'lehû' (6.) kelimesindeki 'li' P; 'hattâ' (8.) P; 'fi'l-ardi' içindeki 'fî' (10.) P; 've'llâhu' (15.), 've'llâhu' (18.) kelimelerindeki 've' CONJ (okuma). ",
 "Allah lafzı 15. ve 18. sırada (ölçüm allah z=1,47); Rab yok; ölçüm '{{esmâ آخِر 17\\. sırada, ORTA konum, MÜHÜR \\| عَزِيز 19\\. sırada, SON konum, MÜHÜR \\| حَكِيم 20\\. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'degil' — 'l-âxirate', kural 'esmâ adı esmâ dışı göndergeyle → degil' (âhiret); esma_el kaydı 'ilahi' — 've'llâhu 'azîzun hakîm', kural ''ve'llâhu X' kuralı → ilahi' (Allah) ve 'hakîm' için kural ''ve'llâhu X' kuralı → ilahi' (Allah; morph ADJ ile ''azîz'in sıfatı) (okuma); Aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=20 (n z=0,81); ölçüm '{{fâsıla " + _F[0] + " → م, N sınıfı}}' — satır aynen (8:66 ن → 8:67 م); ölçüm '{{simetri \\[3, 1, 4, 1\\]}}' — satır aynen; ölçüm '{{harf 83 → harf3 79, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhu' 15. / 'llâhu' 18. kelime); رود ×2 ('turîdûne' 12. / 'yurîdu' 16. kelime); كون ×2 ('kâne' 2. / 'yekûne' 5. kelime) (okuma). ",
 cumle(say('say 8:67 1-20', TR67, True), say('say 8:67 1-11', "mâ kâne li-nebiyyin en yekûne lehû esrâ hattâ yusxine fi'l-ardi", True), say('say 8:67 1-7', "mâ kâne li-nebiyyin en yekûne lehû esrâ", True), say('dizi 8 67 1 3', "mâ kâne nebiyy"), say('say 8:67 8-11', "hattâ yusxine fi'l-ardi", True))
 + ' ' + cumle(say('say 8:67 12-17', "turîdûne 'arada'd-dunyâ ve'llâhu yurîdu'l-âxirate", True), say('say 8:67 12-14', "turîdûne 'arada'd-dunyâ", True), say('say 8:67 15-17', "ve'llâhu yurîdu'l-âxirate", True), say('dizi 8 67 16 17', "erâde âxir"), say('say 8:67 18-20', "ve'llâhu 'azîzun hakîm", True), say('dizi 8 67 18 20', "allâh 'azîz hakîm"), say('dizi 8 67 19 20', "'azîz hakîm")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'allâh 'azîz hakîm' süzgeç GEÇER.", "ayet içi: 'd-dunyâ' / 'l-âxirate' — ayetler arası: yok",
 "'mâ' + PERF + 'li' + nekre + 'en' + IMPF + 'li' + zamir + çoğul + 'hattâ' + IMPF + 'fî' + belirli + IMPF + izafet + belirli + 've' + lafız + IMPF + belirli + 've' + lafız + nekre + nekre",
 "haber; NEG ('mâ' 1. kelime)", "أله ×2, رود ×2, كون ×2", "2MP 2 · 3MS 5, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "bir nebi için yeryüzünde ağır basıncaya kadar esirlerinin olmasının olmayışı; muhatapların dünyanın geçici malını, Allah'ın âhireti istemesi; Allah'ın güçlü, hüküm ve hikmet sahibi oluşu", "—",
 "muhatap 2MP (ayet içi, 'turîdûne' 12. kelime); şahıs geçişi yok (ayetler arası); edim geçişi şart → haber (ayetler arası)", k="K1 'l-ardi' (11. kelime).")
D[68] = blok(68, TR68,
 "'levlâ' + nekre 'kitâb' + 'min' + özel ad 'allâh' + PERF 3MS I. bab + 'le' + PERF 3MS I. bab + 2MP + 'fî' + 'mâ' + PERF 2MP I. bab + 2MP + nekre ''azâb' + nekre ''azîm'",
 "ölçüm edim şart, kip COND 1 · EMPH 1; 2MP 3 · 3MS 2; bab I. bab ×3",
 "Ölçüm COND 1: 'levlâ' (1. kelime); EMPH 1: 'le-messekum' (6. kelime); 'mine' (3.) P; 'fîmâ' (7.) kelimesindeki 'fî' P ve 'mâ' REL (okuma). ",
 "Allah lafzı 4. sırada (ölçüm allah z=1,47); Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[1] + " → م, N sınıfı}}' — satır aynen (8:67 م → 8:68 م); ölçüm '{{harf 40 → harf3 38, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:68 1-10', TR68, True), say('say 8:68 1-5', "levlâ kitâbun mine'llâhi sebeqa", True), say('say 8:68 6-10', "le-messekum fîmâ exaztum 'azâbun 'azîm", True), say('say 8:68 9-10', "'azâbun 'azîm", True), say('dizi 8 68 9 10', "'azâb 'azîm")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'levlâ' + nekre + 'min' + lafız + PERF + 'le' + PERF + 'fî' + 'mâ' + PERF + nekre + nekre",
 "şart; COND ('levlâ' 1. kelime), EMPH ('le-messekum' 6. kelime)", "—", "2MP 3 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'tan öne geçmiş kitap olmasaydı alınan şeyde büyük azabın dokunacak oluşu", "—",
 "şart → cevap (ayet içi; COND 'levlâ' 1. kelime: 'sebeqa' / 'le-messekum' (6. kelime)); muhatap 2MP (ayet içi, 'le-messekum' 6. kelime); toplam farkı (şahıs toplamları 2: 3 · 3: 2 — ölçüm baskın 2); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → şart (ayetler arası)")
D[69] = blok(69, TR69,
 "'fe' + IMPV 2MP I. bab + 2MP + 'min' + 'mâ' + PERF 2MP I. bab + 2MP + nekre 'halâl' + nekre 'tayyib' + 've' + IMPV 2MP VIII. bab + 2MP + özel ad 'allâh' + 'inne' + özel ad 'allâh' + nekre 'ğafûr' + nekre 'rahîm'",
 "ölçüm edim emir, kip IMPV 2; 2MP 6; bab I. bab ×2 · VIII. bab ×1",
 "Ölçüm IMPV 2: 'fe-kulû' (1. kelime), 've'ttequ' (6. kelime); 'fe-kulû' (1.) kelimesindeki 'fe' CAUS; 'mimmâ' (2.) kelimesindeki 'min' P ve 'mâ' REL; 've'ttequ' (6.) kelimesindeki 've' CONJ; 'inna' (8.) ACC (okuma). ",
 "Allah lafzı 7. ve 9. sırada (ölçüm allah z=3,11); Rab yok; ölçüm '{{esmâ غَفُور 10\\. sırada, SON konum, MÜHÜR \\| رَحِيم 11\\. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 'inna'llâhe ğafûrun rahîm', kural ''inne/enne' haberi → ilahi' (Allah) ve 'rahîm' için kural ''inne/enne' haberi → ilahi' (Allah; morph ADJ ile 'ğafûr'un sıfatı) (okuma); Aktör yok (ölçüm). Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak allah, z=3,11); n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[2] + " → م, N sınıfı}}' — satır aynen (8:68 م → 8:69 م); ölçüm '{{harf 53 → harf3 45, isaret 8}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhe' 7. / 'llâhe' 9. kelime) (okuma). ",
 cumle(say('say 8:69 1-11', TR69, True), say('say 8:69 1-5', "fe-kulû mimmâ ğanimtum halâlen tayyiben", True), say('say 8:69 4-5', "halâlen tayyiben", True), say('dizi 8 69 4 5', "halâl tayyib"), say('say 8:69 6-7', "ve'ttequ'llâhe", True), say('dizi 8 69 6 7', "ittaqâ allâh"), say('say 8:69 6-11', "ve'ttequ'llâhe inna'llâhe ğafûrun rahîm", True))
 + ' ' + cumle(say('say 8:69 7-9', "llâhe inna'llâhe", True), say('dizi 8 69 7 9', "allâh inne allâh"), say('say 8:69 8-11', "inna'llâhe ğafûrun rahîm", True), say('say 8:69 9-11', "llâhe ğafûrun rahîm", True), say('dizi 8 69 9 11', "allâh ğafûr rahîm"), say('dizi 8 69 10 11', "ğafûr rahîm")),
 "Ölçüm xref 5:88 (basılmış).", "Ölçüm nakarat3 kalıpları: 'allâh inne allâh' süzgeç GEÇER, 'allâh ğafûr rahîm' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + IMPV + 'min' + 'mâ' + PERF + nekre + nekre + 've' + IMPV + lafız + 'inne' + lafız + nekre + nekre",
 "emir; IMPV ('fe-kulû' 1. kelime, 've'ttequ' 6. kelime)", "أله ×2", "2MP 6, sahset ['2'], iltifât 0",
 "aktör yok (ölçüm)", "ganimet olarak alınandan helâl ve temiz olarak yeme ve Allah'tan sakınma buyruğu; Allah'ın bağışlayan, merhamet eden oluşu", "—",
 "cevap başı 'fe' (ayetler arası; sebep — 8:68 / 'fe-kulû' (1. kelime)); muhatap 2MP (ayet içi, 'fe-kulû' 1. kelime); şahıs geçişi yok (ayetler arası); edim geçişi şart → emir (ayetler arası)")
out = ['# ── blok 8:67-69 (2026-12-03) ──', 'MEAL24 = {']
for n in range(67, 70):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M24 = {']
for n in range(67, 70):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL24); M.update(M24)']
open('/home/claude/yamalar/metin_8_67_69.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
