# sûre 8 blok 25 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b25/say2.txt'
os.environ['OLC'] = '/home/claude/b25/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b25')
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
T[70] = ("muhatap 2MS (adsız; 'qul' — 3. kelime); 'ya'lemi' 3MS (fiil uyumu; söz içi; 10. kelime — fail 11. kelime); 'yu'tikum' 3MS (adsız; söz içi; gönderge 'llâhu' 11. kelime — 15. kelime); 'uxize' 3MS (adsız; söz içi; edilgen, naib-i faili 'mimmâ' 17. kelime; faili (adsız) — 18. kelime); 've yağfir' 3MS (adsız; söz içi; gönderge 'llâhu' 11. kelime — 20. kelime); muhatap 2MP eki (adsız; 'eydîkum' — 6. kelime); muhatap 2MP eki (adsız; söz içi; 'qulûbikum', 'yu'tikum', 'minkum' — 13., 15. ve 19. kelime); muhatap 2MP zamiri (adsız; söz içi; 'lekum' — 21. kelime)")
T[71] = ("'yurîdû' 3MP (adsız; gönderge 8:70 8. kelime — 2. kelime); 'xânu' 3MP (adsız; gönderge 8:70 8. kelime — 5. kelime); 'fe-emkene' 3MS (adsız; gönderge 'llâhe' 6. kelime — 9. kelime); muhatap 2MS eki (adsız; 'xiyâneteke' — 3. kelime); 'minhum' 3MP eki (adsız; gönderge 8:70 8. kelime — 10. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 69
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

TR70 = "yâ eyyuhe'n-nebiyyu qul li-men fî eydîkum mine'l-esrâ in ya'lemi'llâhu fî qulûbikum xayran yu'tikum xayran mimmâ uxize minkum ve yağfir lekum ve'llâhu ğafûrun rahîm"
TR71 = "ve in yurîdû xiyâneteke fe-qad xânu'llâhe min qablu fe-emkene minhum ve'llâhu 'alîmun hakîm"
D = {}
D[70] = blok(70, TR70,
 "'yâ' + 'eyy' + belirli 'nebiyy' + IMPV 2MS I. bab + 'li' + 'men' + 'fî' + çoğul 'yed' + 2MP + 'min' + belirli çoğul 'esîr' + 'in' + IMPF 3MS I. bab + özel ad 'allâh' + 'fî' + çoğul 'qalb' + 2MP + nekre 'xayr' + IMPF 3MS IV. bab + 2MP + nekre 'xayr' + 'min' + 'mâ' + PERF 3MS I. bab edilgen + 'min' + 2MP + 've' + IMPF 3MS I. bab + 'li' + 2MP + 've' + özel ad 'allâh' + nekre 'ğafûr' + nekre 'rahîm'",
 "ölçüm edim emir, nida, şart, kip COND 1 · IMPV 1 · VOC 1; 2MP 5 · 2MS 1 · 3MS 4; bab I. bab ×4 · IV. bab ×1",
 "Ölçüm COND 1: 'in' (9. kelime); IMPV 1: 'qul' (3. kelime); VOC 1: 'yâ eyyuhe' (1. kelime); ölçüm biçim DIKKAT; 'li-men' (4.) kelimesindeki 'li' P ve 'men' REL; 'fî' (5.) P; 'mine' (7.) P; 'fî' (12.) P; 'mimmâ' (17.) kelimesindeki 'min' P ve 'mâ' REL; 'minkum' (19.) kelimesindeki 'min' P; 've yağfir' (20.), 've'llâhu' (22.) kelimelerindeki 've' CONJ; 'lekum' (21.) kelimesindeki 'li' P (okuma). ",
 "Allah lafzı 11. ve 22. sırada (ölçüm allah z=1,14); Rab yok; ölçüm '{{esmâ غَفُور 23\\. sırada, SON konum, MÜHÜR \\| رَحِيم 24\\. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 've'llâhu ğafûrun rahîm', kural ''ve'llâhu X' kuralı → ilahi' (Allah) ve 'rahîm' için kural ''ve'llâhu X' kuralı → ilahi' (Allah; morph ADJ ile 'ğafûr'un sıfatı) (okuma); Aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=24 (n z=1,23); ölçüm '{{biçim DIKKAT}}' — satır aynen; ölçüm '{{EDİLGEN 1/5 fiil, pas z=0,81}}' — satır aynen ('uxize' 18. kelime); ölçüm '{{fâsıla " + _F[0] + " → م, N sınıfı}}' — satır aynen (8:69 م → 8:70 م); ölçüm '{{simetri \\[3, 5, 17, 1\\]}}' — satır aynen; ölçüm '{{harf 98 → harf3 93, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 5}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhu' 11. / 'llâhu' 22. kelime); خير ×2 ('xayran' 14. / 'xayran' 16. kelime); غفر ×2 ('yağfir' 20. / 'ğafûrun' 23. kelime) (okuma). ",
 cumle(say('say 8:70 1-24', TR70, True), say('say 8:70 1-3', "yâ eyyuhe'n-nebiyyu qul", True), say('dizi 8 70 1 3', "eyy nebiyy qâle"), say('say 8:70 1-2', "yâ eyyuhe'n-nebiyyu", True), say('dizi 8 70 1 2', "eyy nebiyy"), say('say 8:70 3-8', "qul li-men fî eydîkum mine'l-esrâ", True), say('say 8:70 9-14', "in ya'lemi'llâhu fî qulûbikum xayran", True), say('say 8:70 15-19', "yu'tikum xayran mimmâ uxize minkum", True))
 + ' ' + cumle(say('say 8:70 20-24', "ve yağfir lekum ve'llâhu ğafûrun rahîm", True), say('dizi 8 70 20 24', "ğafera _ allâh ğafûr rahîm"), say('say 8:70 20-21', "ve yağfir lekum", True), say('dizi 8 70 20 22', "ğafera _ allâh"), say('say 8:70 22-24', "ve'llâhu ğafûrun rahîm", True), say('dizi 8 70 22 24', "allâh ğafûr rahîm"), say('dizi 8 70 23 24', "ğafûr rahîm")),
 "Ölçüm xref 33:28 (emsal olarak basıldı), 57:28 (emsal olarak basıldı), okunmuş 3 ayet.", "Ölçüm nakarat3 kalıpları: 'ğafera _ allâh' süzgeç GEÇMEZ, 'allâh ğafûr rahîm' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'yâ' + 'eyy' + belirli + IMPV + 'li' + 'men' + 'fî' + izafet + 'min' + belirli + 'in' + IMPF + lafız + 'fî' + izafet + nekre + IMPF + nekre + 'min' + 'mâ' + edilgen PERF + 'min' + 've' + IMPF + 'li' + zamir + 've' + lafız + nekre + nekre",
 "emir, nida, şart; COND ('in' 9. kelime), IMPV ('qul' 3. kelime), VOC ('yâ eyyuhe' 1. kelime)", "33:28, 57:28 eşi; أله ×2, خير ×2, غفر ×2", "2MP 5 · 2MS 1 · 3MS 4, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Nebi'ye nidâ; eldeki esirlere söylenecek söz: Allah kalplerde hayır bilirse alınandan daha hayırlısını vermesi ve bağışlaması; Allah'ın bağışlayan, merhamet eden oluşu", "'in ya'lemi'llâhu fî qulûbikum xayran yu'tikum xayran mimmâ uxize minkum ve yağfir lekum ve'llâhu ğafûrun rahîm' (söz içi, 9-24. kelime)",
 "nidâ (1. kelime); muhatap 2MS (ayet içi, 'qul' 3. kelime); muhatap 2MP (ayet içi, 'eydîkum' 6. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'qul' 3. kelime / 'eydîkum' 6. kelime); söz açılır (9. kelime); şart → cevap (ayet içi; COND 'in' 9. kelime: 'ya'lemi' / 'yu'tikum' (15. kelime)); söz kapanır (24. kelime, ayet içi); muhatap geçişi 2MP → 2MS, 2MP (ayetler arası); şahıs geçişi yok (ayetler arası); edim geçişi emir → emir, nida, şart (ayetler arası)", b="B3 'eydîkum' (6. kelime), 'qulûbikum' (13. kelime).")
D[71] = blok(71, TR71,
 "'ve' + 'in' + IMPF 3MP IV. bab + 3MP + 'xiyâne' + 2MS + 'fe' + 'qad' + PERF 3MP I. bab + 3MP + özel ad 'allâh' + 'min' + 'qabl' + 'fe' + PERF 3MS IV. bab + 'min' + 3MP + 've' + özel ad 'allâh' + nekre ''alîm' + nekre 'hakîm'",
 "ölçüm edim şart, kip CERT 1 · COND 1; 2MS 1 · 3MP 5 · 3MS 1; bab I. bab ×1 · IV. bab ×2",
 "Ölçüm CERT 1: 'fe-qad' (4. kelime); COND 1: 've in' (1. kelime); 've in' (1.) kelimesindeki 've' CONJ; 'fe-qad' (4.) kelimesindeki 'fe' RSLT; 'min' (7.) P; 'fe-emkene' (9.) kelimesindeki 'fe' REM; 'minhum' (10.) kelimesindeki 'min' P; 've'llâhu' (11.) kelimesindeki 've' REM (okuma). ",
 "Allah lafzı 6. ve 11. sırada (ölçüm allah z=2,55); Rab yok; ölçüm '{{esmâ عَلِيم 12\\. sırada, SON konum, MÜHÜR \\| حَكِيم 13\\. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 've'llâhu 'alîmun hakîm', kural ''ve'llâhu X' kuralı → ilahi' (Allah) ve 'hakîm' için kural ''ve'llâhu X' kuralı → ilahi' (Allah; morph ADJ ile ''alîm'in sıfatı) (okuma); Aktör yok (ölçüm). Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak allah, z=2,55); n=13 (n z=0,06); ölçüm '{{fâsıla " + _F[1] + " → م, N sınıfı}}' — satır aynen (8:70 م → 8:71 م); ölçüm '{{harf 57 → harf3 54, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhe' 6. / 'llâhu' 11. kelime); خون ×2 ('xiyâneteke' 3. / 'xânu' 5. kelime) (okuma). ",
 cumle(say('say 8:71 1-13', TR71, True), say('say 8:71 1-3', "ve in yurîdû xiyâneteke", True), say('dizi 8 71 1 2', "in erâde"), say('say 8:71 4-8', "fe-qad xânu'llâhe min qablu", True), say('say 8:71 9-10', "fe-emkene minhum", True), say('say 8:71 11-13', "ve'llâhu 'alîmun hakîm", True), say('dizi 8 71 11 13', "allâh 'alîm hakîm"), say('dizi 8 71 12 13', "'alîm hakîm")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'in' + IMPF + izafet + 'fe' + 'qad' + PERF + lafız + 'min' + 'qabl' + 'fe' + PERF + 'min' + 've' + lafız + nekre + nekre",
 "şart; CERT ('fe-qad' 4. kelime), COND ('ve in' 1. kelime)", "أله ×2, خون ×2", "2MS 1 · 3MP 5 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "hıyanet etmek isterlerse önce Allah'a hıyanet etmiş oluşları ve Allah'ın onlara karşı imkân vermesi; Allah'ın bilen, hüküm ve hikmet sahibi oluşu", "—",
 "şart → cevap (ayet içi; COND 'in' 1. kelime: 'yurîdû' / 'fe-qad' (4. kelime)); muhatap 2MS (ayet içi, 'xiyâneteke' 3. kelime); muhatap geçişi 2MS, 2MP → 2MS (ayetler arası); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, nida, şart → şart (ayetler arası); söz kapanışı gerekçesi (8:70 sözü 2MP esirlere; 8:71 2MS muhataba dönüyor, esirler 3MP ile anılıyor); bölüm kapanışı")
out = ['# ── blok 8:70-71 (2026-12-03) ──', 'MEAL25 = {']
for n in range(70, 72):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M25 = {']
for n in range(70, 72):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL25); M.update(M25)']
open('/home/claude/yamalar/metin_8_70_71.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
