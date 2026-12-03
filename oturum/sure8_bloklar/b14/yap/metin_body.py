# sûre 8 blok 14 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b14/say2.txt'
os.environ['OLC'] = '/home/claude/b14/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b14')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Beşte bir; furkan günü; iki topluluğun karşılaşması' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

T = {}
T[41] = ("muhatap 2MP (adsız; ''lemû', 'ğanimtum' — 1. ve 3. kelime); 'xumusehû' 3MS eki (adsız; gönderge 'şey'in' 5. kelime — 8. kelime); muhatap 2MP (adsız; 'kuntum', 'âmentum' — 17. ve 18. kelime); konuşan 1P (adsız; 'enzelnâ' — 21. kelime); konuşan 1P eki (adsız; ''abdinâ' — 23. kelime); 'teqa'l-cem'âni' 3MS (fiil uyumu; 27. kelime — fail 28. kelime)")
T[42] = ("muhatap 2MP zamiri (adsız; 'entum' — 2. kelime); 've hum' 3MP zamiri (adsız; gönderge 8:38 2. kelime — 5. kelime); muhatap 2MP eki (adsız; 'minkum' — 10. kelime); muhatap 2MP (adsız; 'tevâ'adtum', 'xteleftum' — 12. ve 13. kelime); 'li-yaqdiya'llâhu' 3MS (fiil uyumu; 17. kelime — fail 18. kelime); 'kâne' 3MS (adsız; gönderge 'emran' 19. kelime — 20. kelime); 'li-yehlike' 3MS (adsız; gönderge 'men' 23. kelime — 22. kelime); 'heleke' 3MS (adsız; gönderge 'men' 23. kelime — 24. kelime); 've yahyâ' 3MS (adsız; gönderge 'men' 28. kelime — 27. kelime); 'hayye' 3MS (adsız; gönderge 'men' 28. kelime — 29. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 40
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

ES41 = "ölçüm '{{esmâ قَدِير 33\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton celâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu); esma_el kaydı 'ilahi' — 've'llâhu 'alâ kulli şey'in qadîr', kural ''ve'llâhu X' kuralı → ilahi' (Allah) (okuma)."
ES42 = "ölçüm '{{esmâ سَمِيع 34\\. sırada, SON konum, MÜHÜR \\| عَلِيم 35\\. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT) ton denge' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 've inna'llâhe le-semî'un 'alîm', kural ''inne/enne' haberi → ilahi' (Allah) ve ''alîm' için kural ''inne/enne' haberi → ilahi' (Allah; morph ADJ ile 'semî''in sıfatı) (okuma)."
TR41 = "ve'lemû ennemâ ğanimtum min şey'in fe-enne li'llâhi xumusehû ve li'r-rasûli ve li-zi'l-qurbâ ve'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli in kuntum âmentum bi'llâhi ve mâ enzelnâ 'alâ 'abdinâ yevme'l-furqâni yevme'l-teqa'l-cem'âni ve'llâhu 'alâ kulli şey'in qadîr"
TR42 = "iz entum bi'l-'udveti'd-dunyâ ve hum bi'l-'udveti'l-qusvâ ve'r-rakbu esfele minkum ve lev tevâ'adtum le'xteleftum fi'l-mî'âdi ve lâkin li-yaqdiya'llâhu emran kâne mef'ûlen li-yehlike men heleke 'an beyyinetin ve yahyâ men hayye 'an beyyinetin ve inna'llâhe le-semî'un 'alîm"
D = {}
D[41] = blok(41, TR41,
 "'ve' + IMPV 2MP I. bab + 2MP + 'enne' + 'mâ' + PERF 2MP I. bab + 2MP + 'min' + nekre 'şey'' + 'fe' + 'enne' + 'li' + özel ad 'allâh' + 'xumus' + 3MS + 've' + 'li' + belirli 'rasûl' + 've' + 'li' + 'zû' + belirli 'qurbâ' + 've' + belirli çoğul 'yetîm' + 've' + belirli çoğul 'miskîn' + 've' + 'ibn' + belirli 'sebîl' + 'in' + PERF 2MP I. bab + 2MP + PERF 2MP IV. bab + 2MP + 'bi' + özel ad 'allâh' + 've' + 'mâ' + PERF 1P IV. bab + 1P + ''alâ' + ''abd' + 1P + 'yevm' + belirli 'furqân' + 'yevm' + PERF 3MS VIII. bab + belirli ikil 'cem'' + 've' + özel ad 'allâh' + ''alâ' + 'kull' + nekre 'şey'' + nekre 'qadîr'",
 "ölçüm edim emir, şart, kip COND 1 · IMPV 1; 1P 3 · 2MP 8 · 3MS 2; bab I. bab ×3 · IV. bab ×2 · VIII. bab ×1",
 "Ölçüm COND 1: 'in' (16. kelime); IMPV 1: 've'lemû' (1. kelime); 've'lemû' (1.) kelimesindeki 've' CONJ; 'ennemâ' (2.) kelimesindeki 'enne' ACC ve 'mâ' REL; 'min' (4.) P; 'fe-enne' (6.) kelimesindeki 'fe' REM ve 'enne' ACC; 'li'llâhi' (7.) kelimesindeki 'li' P; 've li' (9.) ve 've li-zi' (10.) kelimelerindeki 've' CONJ ve 'li' P; 've'l-yetâmâ' (12.), 've'l-mesâkîni' (13.) ve 've'bni' (14.) kelimelerindeki 've' CONJ; 'bi'llâhi' (19.) kelimesindeki 'bi' P; 've mâ' (20.) kelimesindeki 've' CONJ ve 'mâ' SUB; ''alâ' (22.) ve ''alâ' (30.) P; 'yevme' (24.) ve 'yevme' (26.) T; 've'llâhu' (29.) kelimesindeki 've' REM (okuma). ",
 "Allah lafzı 7., 19. ve 29. sırada (ölçüm allah z=1,29); Rab yok; " + ES41 + " Aktör yok (ölçüm). Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak n, z=2,19); n=33 (n z=2,19); ölçüm '{{sayı işareti خُمُس}}' — satır aynen; ölçüm '{{fâsıla " + _F[0] + " → ر, R sınıfı}}' — satır aynen (8:40 ر → 8:41 ر); ölçüm '{{simetri \\[3, 2, 20, 1\\]}}' — satır aynen; ölçüm '{{harf 155 → harf3 149, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 6}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×3 ('li'llâhi' 7. / 'bi'llâhi' 19. / 've'llâhu' 29. kelime); شيأ ×2 ('şey'in' 5. / 'şey'in' 32. kelime); يوم ×2 ('yevme' 24. / 'yevme' 26. kelime) (okuma). ",
 cumle(say('say 8:41 1-33', TR41, True), say('say 8:41 1-5', "ve'lemû ennemâ ğanimtum min şey'in", True), say('say 8:41 6-15', "fe-enne li'llâhi xumusehû ve li'r-rasûli ve li-zi'l-qurbâ ve'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli", True), say('say 8:41 9-15', "ve li'r-rasûli ve li-zi'l-qurbâ ve'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli", True), say('dizi 8 41 9 15', "rasûl zû qurbâ yetîm miskîn ibn sebîl"), say('say 8:41 11-15', "l-qurbâ ve'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli", True), say('dizi 8 41 10 15', "zû qurbâ yetîm miskîn ibn sebîl"), say('say 8:41 12-15', "ve'l-yetâmâ ve'l-mesâkîni ve'bni's-sebîli", True), say('dizi 8 41 12 15', "yetîm miskîn ibn sebîl"))
 + ' ' + cumle(say('say 8:41 16-28', "in kuntum âmentum bi'llâhi ve mâ enzelnâ 'alâ 'abdinâ yevme'l-furqâni yevme'l-teqa'l-cem'âni", True), say('say 8:41 16-19', "in kuntum âmentum bi'llâhi", True), say('say 8:41 19-20', "bi'llâhi ve mâ", True) + " (--medde 6 ayet: 've mâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 8:41 26-28', "yevme'l-teqa'l-cem'âni", True), say('dizi 8 41 26 28', "yevm iltaqâ cem'"), say('say 8:41 29-33', "ve'llâhu 'alâ kulli şey'in qadîr", True)),
 "Ölçüm xref 2:177 (emsal olarak basıldı), 2:215 (emsal olarak basıldı), 3:155 (basılmış), 3:166 (emsal olarak basıldı), 59:7 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPV + 'enne' + 'mâ' + PERF + 'min' + nekre + 'fe' + 'enne' + 'li' + lafız + izafet + 've' + 'li' + belirli + 've' + 'li' + 'zû' + belirli + 've' + belirli + 've' + belirli + 've' + 'ibn' + belirli + 'in' + PERF + PERF + 'bi' + lafız + 've' + 'mâ' + PERF + ''alâ' + izafet + 'yevm' + belirli + 'yevm' + PERF + belirli + 've' + lafız + ''alâ' + 'kull' + nekre + nekre",
 "emir, şart; COND ('in' 16. kelime), IMPV ('ve'lemû' 1. kelime)", "2:177, 2:215, 3:166, 59:7 eşi; أله ×3, شيأ ×2, يوم ×2", "1P 3 · 2MP 8 · 3MS 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "ganimetin beşte bir payının Allah'a, elçiye, yakınlığı olana, yetimlere, yoksullara ve yolda kalmışa ait oluşu; furkan günü kula indirilene iman şartı; Allah'ın her şeye gücünün yetmesi", "—",
 "muhatap 2MP (ayet içi, ''lemû' 1. kelime); şart → cevap (ayet içi; COND 'in' 16. kelime: 'kuntum' / 've'lemû' (1. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi emir, şart → emir, şart (ayetler arası); bölüm açılışı", k="K2 'yevme' (24. kelime), 'yevme' (26. kelime).")
D[42] = blok(42, TR42,
 "'iz' + 2MP + 'bi' + belirli ''udve' + belirli 'dunyâ' + 've' + 3MP + 'bi' + belirli ''udve' + belirli 'qusvâ' + 've' + belirli 'rakb' + 'esfel' + 'min' + 2MP + 've' + 'lev' + PERF 2MP VI. bab + 2MP + 'le' + PERF 2MP VIII. bab + 2MP + 'fî' + belirli 'mî'âd' + 've' + 'lâkin' + 'li' + IMPF 3MS I. bab + özel ad 'allâh' + nekre 'emr' + PERF 3MS I. bab + nekre edilgen ortaç 'mef'ûl' + 'li' + IMPF 3MS I. bab + 'men' + PERF 3MS I. bab + ''an' + nekre 'beyyine' + 've' + IMPF 3MS I. bab + 'men' + PERF 3MS I. bab + ''an' + nekre 'beyyine' + 've' + 'inne' + özel ad 'allâh' + 'le' + nekre 'semî'' + nekre (morph ADJ, semî' sıfatı) ''alîm'",
 "ölçüm edim şart, kip COND 1 · EMPH 2; 2MP 6 · 3MP 1 · 3MS 6; bab I. bab ×6 · VI. bab ×1 · VIII. bab ×1",
 "Ölçüm COND 1: 've lev' (11. kelime; 'lev'); EMPH 2: 'le'xteleftum' (13. kelime; 'le'), 'le-semî'un' (34. kelime; 'le'); 'iz' (1.) T; 've hum' (5.) ve 've'r-rakbu' (8.) kelimelerindeki 've' CONJ; 'esfele' (9.) LOC; 've lev' (11.) kelimesindeki 've' REM; 've lâkin' (16.) kelimesindeki 've' REM ve 'lâkin' AMD; 'li-yaqdiya' (17.) ve 'li-yehlike' (22.) kelimelerindeki 'li' PRP; 'men' (23.) ve 'men' (28.) REL; 've yahyâ' (27.) kelimesindeki 've' CONJ; 've inna' (32.) kelimesindeki 've' REM ve 'inne' ACC (okuma). ",
 "Allah lafzı 18. ve 33. sırada (ölçüm allah z=0,61); Rab yok; " + ES42 + " Aktör yok (ölçüm). Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak n, z=2,40; kafiye kırığı); n=35 (n z=2,40); ölçüm '{{fâsıla " + _F[1] + " → م, N sınıfı — KAFİYE KIRILMASI}}' — satır aynen (8:41 ر → 8:42 م); ölçüm '{{simetri \\[4, 23, 28, 1\\]}}' — satır aynen; ölçüm '{{harf 157 → harf3 148, isaret 9}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhu' 18. / 'llâhe' 33. kelime); بين ×2 ('beyyinetin' 26. / 'beyyinetin' 31. kelime); حيي ×2 ('ve yahyâ' 27. / 'hayye' 29. kelime); عدو ×2 (''udveti' 3. / ''udveti' 6. kelime); هلك ×2 ('li-yehlike' 22. / 'heleke' 24. kelime); وعد ×2 ('tevâ'adtum' 12. / 'l-mî'âdi' 15. kelime) (okuma). ",
 cumle(say('say 8:42 1-35', TR42, True), say('say 8:42 1-7', "iz entum bi'l-'udveti'd-dunyâ ve hum bi'l-'udveti'l-qusvâ", True), say('say 8:42 1-2', "iz entum", True), say('say 8:42 8-10', "ve'r-rakbu esfele minkum", True), say('say 8:42 11-15', "ve lev tevâ'adtum le'xteleftum fi'l-mî'âdi", True))
 + ' ' + cumle(say('say 8:42 16-21', "ve lâkin li-yaqdiya'llâhu emran kâne mef'ûlen", True), say('say 8:42 17-21', "li-yaqdiya'llâhu emran kâne mef'ûlen", True), say('dizi 8 42 17 21', "qadâ allâh emr kâne mef'ûl"), say('say 8:42 22-26', "li-yehlike men heleke 'an beyyinetin", True), say('say 8:42 27-31', "ve yahyâ men hayye 'an beyyinetin", True), say('say 8:42 32-35', "ve inna'llâhe le-semî'un 'alîm", True), say('dizi 8 42 33 35', "allâh semî' 'alîm")),
 "Ölçüm xref okunmuş 1 ayet ve okunmamış 1 ayet (sûre içi 1).", "Ölçüm nakarat3 kalıpları: 'qadâ allâh emr kâne mef'ûl' süzgeç GEÇER, 'allâh semî' 'alîm' süzgeç GEÇER.", "ayet içi: 'd-dunyâ' / 'l-qusvâ'; 'heleke' / 'hayye' — ayetler arası: yok",
 "'iz' + zamir + 'bi' + belirli + belirli + 've' + zamir + 'bi' + belirli + belirli + 've' + belirli + 'esfel' + 'min' + 've' + 'lev' + PERF + 'le' + PERF + 'fî' + belirli + 've' + 'lâkin' + 'li' + IMPF + lafız + nekre + PERF + nekre + 'li' + IMPF + 'men' + PERF + ''an' + nekre + 've' + IMPF + 'men' + PERF + ''an' + nekre + 've' + 'inne' + lafız + 'le' + nekre + nekre",
 "şart; COND ('ve lev' 11. kelime), EMPH ('le'xteleftum' 13. kelime, 'le-semî'un' 34. kelime)", "أله ×2, بين ×2, حيي ×2, عدو ×2, هلك ×2, وعد ×2", "2MP 6 · 3MP 1 · 3MS 6, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "iki tarafın yakın ve uzak yamaçtaki konumu, kervanın aşağıda oluşu; sözleşilseydi buluşma yerinde ayrılığa düşülmesi; Allah'ın yapılmış olan işi hükme bağlaması, helâk olanın ve yaşayanın açık delille oluşu; Allah'ın işiten, bilen oluşu", "—",
 "T 'iz' kapsam dışı (1. kelime — geçmiş zaman zarfı, şart değil); muhatap 2MP (ayet içi, 'entum' 2. kelime); şart → cevap (ayet içi; COND 'lev' 11. kelime: 'tevâ'adtum' / 'le'xteleftum' (13. kelime)); vurgu 'le' şart dışı ('le-semî'un' (34. kelime) — 've inna' ile); toplam farkı (şahıs toplamları 2: 6 · 3: 7 — ölçüm baskın 2; kelime başına 2: 4 · 3: 7); şahıs geçişi yok (ayetler arası); edim geçişi emir, şart → şart (ayetler arası)", b="B3 'semî'un' (34. kelime); B4 'yahyâ' (27. kelime), 'hayye' (29. kelime).")
out = ['# ── blok 8:41-42 (2026-12-03) ──', 'MEAL14 = {']
for n in range(41, 43):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M14 = {']
for n in range(41, 43):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL14); M.update(M14)']
open('/home/claude/yamalar/metin_8_41_42.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
