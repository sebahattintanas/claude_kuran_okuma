# sûre 8 blok 10 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b10/say2.txt'
os.environ['OLC'] = '/home/claude/b10/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b10')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'İnkârcıların tuzağı ve harcamaları; fitne kalmayıncaya dek' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[30] = ("muhatap 2MS zamiri (adsız; 'bike' — 3. kelime); muhatap 2MS eki (adsız; 'li-yusbitûke', 'yaqtulûke', 'yuxricûke' — 6., 8. ve 10. kelime); 'yemkuru' 3MS (adsız; sayı uyumsuz, tekil fiil çoğul özneyle; gönderge 'llezîne' 4. kelime — 2. kelime); 'keferû' 3MP (adsız; gönderge 'llezîne' 4. kelime — 5. kelime); 'li-yusbitûke', 'yaqtulûke', 'yuxricûke' 3MP (adsız; gönderge 'llezîne' 4. kelime — 6., 8. ve 10. kelime); 've yemkurûne' 3MP (adsız; gönderge 'llezîne' 4. kelime — 11. kelime); 've yemkuru'llâhu' 3MS (fiil uyumu; 12. kelime — fail 13. kelime)")
T[31] = ("'tutlâ' 3FS (adsız; edilgen; naib-i faili 'âyâtunâ' 4. kelime; faili (adsız) — 2. kelime); ''aleyhim' 3MP eki (adsız; gönderge 8:30 4. kelime — 3. kelime); konuşan 1P eki (adsız; 'âyâtunâ' — 4. kelime); 'qâlû' 3MP (adsız; gönderge 8:30 4. kelime — 5. kelime); konuşan 1P (adsız; söz içi; gönderge 'qâlû' 5. kelime; 'semi'nâ', 'neşâ'u', 'le-qulnâ' — 7., 9. ve 10. kelime)")
T[32] = ("'qâlu' 3MP (adsız; gönderge 8:30 4. kelime — 2. kelime); 'kâne' 3MS (adsız; söz içi; gönderge 'hâzâ' 6. kelime — 5. kelime); 'huve' 3MS zamiri (adsız; söz içi; gönderge 'hâzâ' 6. kelime — 7. kelime); muhatap 2MS (adsız; söz içi; 'fe-emtir', 'i'tinâ' — 11. ve 17. kelime); muhatap 2MS eki (adsız; söz içi; ''indike' — 10. kelime); konuşan 1P eki (adsız; söz içi; ''aleynâ', 'i'tinâ' — 12. ve 17. kelime); aktör adlı 'llâhumme' (3. kelime; ölçüm rol konusan+meful)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 29
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

ES31 = "esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm esmâ yok ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'esâtîru'l-evvelîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (öncekiler) (okuma)."
D = {}
D[30] = blok(30, "ve iz yemkuru bike'llezîne keferû li-yusbitûke ev yaqtulûke ev yuxricûke ve yemkurûne ve yemkuru'llâhu ve'llâhu xayru'l-mâkirîn",
 "'ve' + 'iz' + IMPF 3MS I. bab + 'bi' + 2MS + 'ellezî' + PERF 3MP I. bab + 3MP + 'li' + IMPF 3MP IV. bab + 3MP + 2MS + 'ev' + IMPF 3MP I. bab + 3MP + 2MS + 'ev' + IMPF 3MP IV. bab + 3MP + 2MS + 've' + IMPF 3MP I. bab + 3MP + 've' + IMPF 3MS I. bab + özel ad 'allâh' + 've' + özel ad 'allâh' + 'xayr' + belirli çoğul etken ortaç 'mâkir'",
 "ölçüm edim haber, kip yok; 2MS 4 · 3MP 10 · 3MS 2; bab I. bab ×5 · IV. bab ×2",
 "Ölçüm kip yok; 've iz' (1.) kelimesindeki 've' REM ve 'iz' T; 'llezîne' (4.) REL; 'li-yusbitûke' (6.) kelimesindeki 'li' PRP; 'ev' (7.) ve 'ev' (9.) CONJ; 've yemkurûne' (11.) ve 've yemkuru' (12.) kelimelerindeki 've' CONJ; 've'llâhu' (14.) kelimesindeki 've' REM (okuma). ",
 "Allah lafzı 13. ve 14. sırada (ölçüm allah z=1,97); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,97); n=16 (n z=0,38); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:29 م → 8:30 ن); ölçüm '{{simetri \\[3, 1, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 76 → harf3 73, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhu' 13. / 've'llâhu' 14. kelime); مكر ×4 ('yemkuru' 2. / 've yemkurûne' 11. / 've yemkuru' 12. / 'l-mâkirîn' 16. kelime) (okuma). ",
 cumle(say('say 8:30 1-16', "ve iz yemkuru bike'llezîne keferû li-yusbitûke ev yaqtulûke ev yuxricûke ve yemkurûne ve yemkuru'llâhu ve'llâhu xayru'l-mâkirîn", True), say('say 8:30 1-5', "ve iz yemkuru bike'llezîne keferû", True), say('say 8:30 6-10', "li-yusbitûke ev yaqtulûke ev yuxricûke", True), say('say 8:30 11-13', "ve yemkurûne ve yemkuru'llâhu", True))
 + ' ' + cumle(say('say 8:30 11-16', "ve yemkurûne ve yemkuru'llâhu ve'llâhu xayru'l-mâkirîn", True), say('dizi 8 30 11 16', "mekera mekera allâh allâh xayr mâkir"), say('say 8:30 14-16', "ve'llâhu xayru'l-mâkirîn", True)),
 "Ölçüm xref 3:54 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'iz' + IMPF + 'bi' + zamir + 'ellezî' + PERF + 'li' + IMPF + 'ev' + IMPF + 'ev' + IMPF + 've' + IMPF + 've' + IMPF + lafız + 've' + lafız + izafet + belirli", "haber; kip yok", "3:54 eşi; أله ×2, مكر ×4", "2MS 4 · 3MP 10 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "inkâr edenlerin bağlama, öldürme ya da çıkarma tuzağı; Allah'ın tuzağı ve tuzak kuranların en hayırlısı oluşu", "—",
 "T 'iz' kapsam dışı (1. kelime — geçmiş zaman zarfı, şart değil); muhatap 2MS (ayet içi, 'bike' 3. kelime); muhatap geçişi 2MP → 2MS (ayetler arası, 'bike' 3. kelime); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi nida, şart → haber (ayetler arası); bölüm açılışı")
D[31] = blok(31, "ve izâ tutlâ 'aleyhim âyâtunâ qâlû qad semi'nâ lev neşâ'u le-qulnâ misle hâzâ in hâzâ illâ esâtîru'l-evvelîn",
 "'ve' + 'izâ' + IMPF edilgen 3FS I. bab + ''alâ' + 3MP + çoğul 'âye' + 1P + PERF 3MP I. bab + 3MP + 'qad' + PERF 1P I. bab + 1P + 'lev' + IMPF 1P I. bab + 'le' + PERF 1P I. bab + 1P + 'misl' + 'hâ' + 'zâ' + 'in' + 'hâ' + 'zâ' + 'illâ' + çoğul 'esâtîr' + belirli çoğul 'evvel'",
 "ölçüm edim şart, kip CERT 1 · COND 1 · EMPH 1 · NEG 1 · RES 1; 1P 6 · 3FS 1 · 3MP 3; bab I. bab ×5",
 "Ölçüm CERT 1: 'qad' (6. kelime); COND 1: 'lev' (8. kelime); EMPH 1: 'le-qulnâ' (10. kelime); NEG 1: 'in' (13. kelime); RES 1: 'illâ' (15. kelime); ölçüm biçim DIKKAT + HASR; 've izâ' (1.) kelimesindeki 've' CONJ ve 'izâ' T; 'hâzâ' (12.) ve 'hâzâ' (14.) DEM (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES31 + " Ölçüm '{{yıldız yok}}' — satır aynen; n=17 (n z=0,49); ölçüm '{{EDİLGEN 1/5 fiil, pas z=0,81}}' — satır aynen ('tutlâ' 2. kelime); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:30 ن → 8:31 ن); ölçüm '{{simetri \\[3, 1, 6, 1\\]}}' — satır aynen; ölçüm '{{harf 70 → harf3 68, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) قول ×2 ('qâlû' 5. / 'le-qulnâ' 10. kelime) (okuma). ",
 cumle(say('say 8:31 1-17', "ve izâ tutlâ 'aleyhim âyâtunâ qâlû qad semi'nâ lev neşâ'u le-qulnâ misle hâzâ in hâzâ illâ esâtîru'l-evvelîn", True), say('say 8:31 1-4', "ve izâ tutlâ 'aleyhim âyâtunâ", True), say('dizi 8 31 1 4', "izâ telâ 'alâ âye"), say('say 8:31 6-17', "qad semi'nâ lev neşâ'u le-qulnâ misle hâzâ in hâzâ illâ esâtîru'l-evvelîn", True))
 + ' ' + cumle(say('say 8:31 6-7', "qad semi'nâ", True), say('say 8:31 8-12', "lev neşâ'u le-qulnâ misle hâzâ", True), say('say 8:31 11-12', "misle hâzâ", True) + " (--medde 2 ayet: 'hâzâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 8:31 13-17', "in hâzâ illâ esâtîru'l-evvelîn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: '_ telâ _ âye' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'izâ' + IMPF + ''alâ' + izafet + PERF + 'qad' + PERF + 'lev' + IMPF + 'le' + PERF + izafet + 'zâ' + 'in' + 'zâ' + 'illâ' + izafet + belirli", "şart; CERT ('qad' 6. kelime), COND ('lev' 8. kelime), EMPH ('le-qulnâ' 10. kelime), NEG ('in' 13. kelime), RES ('illâ' 15. kelime)", "قول ×2", "1P 6 · 3FS 1 · 3MP 3, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "âyetler okununca işittik deyip benzerini söyleyebileceklerini iddia etmeleri; âyetleri öncekilerin masalı saymaları", "'qad semi'nâ lev neşâ'u le-qulnâ misle hâzâ in hâzâ illâ esâtîru'l-evvelîn' (söz içi, 6-17. kelime)",
 "şart → cevap (ayet içi; T 'izâ' 1. kelime: 'tutlâ' / 'qâlû' (5. kelime)); söz açılır (6. kelime); konuşan 1P (ayet içi, 'semi'nâ' 7. kelime); şart → cevap (ayet içi; COND 'lev' 8. kelime: 'neşâ'u' / 'le-qulnâ' (10. kelime)); söz kapanır (17. kelime, ayet içi); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi haber → şart (ayetler arası)", b="B3 'semi'nâ' (7. kelime).")
D[32] = blok(32, "ve iz qâlu'llâhumme in kâne hâzâ huve'l-haqqa min 'indike fe-emtir 'aleynâ hicâraten mine's-semâ'i ev i'tinâ bi-'azâbin elîm",
 "'ve' + 'iz' + PERF 3MP I. bab + 3MP + nidâ 'allâhumme' + 'mme' + 'in' + PERF 3MS I. bab + 'hâ' + 'zâ' + 3MS + belirli 'haqq' + 'min' + ''ind' + 2MS + 'fe' + IMPV 2MS IV. bab + ''alâ' + 1P + nekre 'hicâre' + 'min' + belirli 'semâ'' + 'ev' + IMPV 2MS I. bab + 1P + 'bi' + nekre ''azâb' + nekre 'alîm'",
 "ölçüm edim emir, nida, şart, kip COND 1 · IMPV 2 · VOC 1; 1P 2 · 2MS 3 · 3MP 2 · 3MS 2; bab I. bab ×3 · IV. bab ×1",
 "Ölçüm COND 1: 'in' (4. kelime); IMPV 2: 'fe-emtir' (11. kelime), 'i'tinâ' (17. kelime); VOC 1: 'llâhumme' (3. kelime; 'mme'); ölçüm biçim DIKKAT; 've iz' (1.) kelimesindeki 've' CONJ ve 'iz' T; 'hâzâ' (6.) DEM; 'fe-emtir' (11.) kelimesindeki 'fe' RSLT; 'ev' (16.) CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{aktör: adlı اللَّهُمَّ 3. sırada \\(diger, rol konusan\\+meful\\)}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=19 (n z=0,70); ölçüm '{{fâsıla " + _F[2] + " → م, N sınıfı}}' — satır aynen (8:31 ن → 8:32 م); ölçüm '{{simetri \\[3, 4, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 75 → harf3 72, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "",
 cumle(say('say 8:32 1-19', "ve iz qâlu'llâhumme in kâne hâzâ huve'l-haqqa min 'indike fe-emtir 'aleynâ hicâraten mine's-semâ'i ev i'tinâ bi-'azâbin elîm", True), say('say 8:32 1-2', "ve iz qâlu", True), say('say 8:32 3-19', "llâhumme in kâne hâzâ huve'l-haqqa min 'indike fe-emtir 'aleynâ hicâraten mine's-semâ'i ev i'tinâ bi-'azâbin elîm", True), say('say 8:32 4-10', "in kâne hâzâ huve'l-haqqa min 'indike", True))
 + ' ' + cumle(say('say 8:32 11-15', "fe-emtir 'aleynâ hicâraten mine's-semâ'i", True), say('say 8:32 16-19', "ev i'tinâ bi-'azâbin elîm", True), say('dizi 8 32 17 19', "etâ 'azâb alîm")),
 "Ölçüm xref okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'iz' + PERF + 'allâhumme' + 'in' + PERF + 'zâ' + zamir + belirli + 'min' + izafet + 'fe' + IMPV + ''alâ' + nekre + 'min' + belirli + 'ev' + IMPV + 'bi' + nekre + nekre", "emir, nida, şart; COND ('in' 4. kelime), IMPV ('fe-emtir' 11. kelime, 'i'tinâ' 17. kelime), VOC ('llâhumme' 3. kelime)", "—", "1P 2 · 2MS 3 · 3MP 2 · 3MS 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'llâhumme' (3. kelime; ölçüm rol konusan+meful)", "gerçekse üzerlerine gökten taş yağdırılması ya da acı azap getirilmesi dileği", "'llâhumme in kâne hâzâ huve'l-haqqa min 'indike fe-emtir 'aleynâ hicâraten mine's-semâ'i ev i'tinâ bi-'azâbin elîm' (söz içi, 3-19. kelime)",
 "T 'iz' kapsam dışı (1. kelime — geçmiş zaman zarfı, şart değil); söz açılır (3. kelime); nidâ (söz içi, 3. kelime); şart → cevap (ayet içi; COND 'in' 4. kelime: 'kâne' / 'fe-emtir' (11. kelime)); muhatap 2MS (ayet içi, ''indike' 10. kelime); konuşan 1P (ayet içi, ''aleynâ' 12. kelime); söz kapanır (19. kelime, ayet içi); toplam farkı (şahıs toplamları 1: 2 · 2: 3 · 3: 4 — ölçüm baskın 2; kelime başına 1: 2 · 2: 3 · 3: 3); şahıs geçişi 1 → 2 (ayetler arası); edim geçişi şart → emir, nida, şart (ayetler arası)", k="K1 's-semâ'i' (15. kelime).")
out = ['# ── blok 8:30-32 (2026-12-03) ──', 'MEAL10 = {']
for n in range(30, 33):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M10 = {']
for n in range(30, 33):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL10); M.update(M10)']
open('/home/claude/yamalar/metin_8_30_32.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
