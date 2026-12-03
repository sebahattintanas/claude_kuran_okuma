# sûre 8 blok 6 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b06/say2.txt'
os.environ['OLC'] = '/home/claude/b06/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b06')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Geri dönmemek; atan Allah'tır' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[18] = ("şahıs işaret yok (ölçüm)")
T[19] = ("muhatap 2MP (adsız; 'testeftihû', 'tentehû', 'te'ûdû' — 2., 7. ve 12. kelime); muhatap 2MP eki (adsız; 'câ'akumu', 'lekum', ''ankum', 'fi'etukum' — 4., 10., 16. ve 17. kelime); 'câ'akumu'l-fethu' 3MS (fiil uyumu; 4. kelime — fail 5. kelime); 'fe-huve' 3MS zamiri (adsız; gönderge 'tentehû' 7. kelime — 8. kelime); konuşan 1P (adsız; 'na'ud' — 13. kelime); 'tuğniye' 3FS (fiil uyumu; 15. kelime — fail 17. kelime); 'kesuret' 3FS (adsız; gönderge 'fi'etukum' 17. kelime — 20. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 17
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[18] = blok(18, "zâlikum ve enna'llâhe mûhinu keydi'l-kâfirîn",
 "'zâ' + 've' + 'enne' + özel ad 'allâh' + etken ortaç 'mûhin' + 'keyd' + belirli çoğul etken ortaç 'kâfir'",
 "ölçüm edim haber, kip yok; şahıs işaret yok; bab yok",
 "Ölçüm kip yok; 'zâlikum' (1.) DEM, DIST ve ADDR; 've enna'llâhe' (2.) kelimesindeki 've' CONJ ve 'enne' ACC (okuma). ",
 "Allah lafzı 3. sırada (ölçüm allah z=2,80); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak allah, z=2,80); n=6 (n z=-0,68); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:17 م → 8:18 ن); ölçüm '{{harf 25 → harf3 25, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:18 1-6', "zâlikum ve enna'llâhe mûhinu keydi'l-kâfirîn", True), say('say 8:18 2-6', "ve enna'llâhe mûhinu keydi'l-kâfirîn", True), say('say 8:18 2-3', "ve enna'llâhe", True), say('say 8:18 5-6', "keydi'l-kâfirîn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'zâ' + 've' + 'enne' + lafız + etken ortaç + izafet + belirli", "haber; kip yok", "—", "şahıs işaret yok, sahset —, iltifât 0",
 "aktör yok (ölçüm)", "Allah'ın kâfirlerin tuzağını zayıflatması", "—",
 "şahıs işaret yok (ölçüm baskın —); edim geçişi haber → haber (ayetler arası)")
D[19] = blok(19, "in testeftihû fe-qad câ'akumu'l-fethu ve in tentehû fe-huve xayrun lekum ve in te'ûdû na'ud ve len tuğniye 'ankum fi'etukum şey'en ve lev kesuret ve enna'llâhe ma'a'l-mu'minîn",
 "'in' + IMPF 2MP X. bab + 2MP + 'fe' + 'qad' + PERF 3MS I. bab + 2MP + belirli 'feth' + 've' + 'in' + IMPF 2MP VIII. bab + 2MP + 'fe' + 3MS + nekre 'xayr' + 'li' + 2MP + 've' + 'in' + IMPF 2MP I. bab + 2MP + IMPF 1P I. bab + 've' + 'len' + IMPF 3FS IV. bab + ''an' + 2MP + 'fi'e' + 2MP + nekre 'şey'' + 've' + 'lev' + PERF 3FS I. bab + 've' + 'enne' + özel ad 'allâh' + 'ma'a' + belirli çoğul etken ortaç 'mu'min'",
 "ölçüm edim şart, kip CERT 1 · COND 4 · NEG 1; 1P 1 · 2MP 10 · 3FS 2 · 3MS 2; bab I. bab ×4 · IV. bab ×1 · VIII. bab ×1 · X. bab ×1",
 "Ölçüm CERT 1: 'fe-qad' (3. kelime); COND 4: 'in' (1. kelime), 've in' (6. kelime), 've in' (11. kelime), 've lev' (19. kelime); NEG 1: 've len' (14. kelime); 'fe-qad' (3.) ve 'fe-huve' (8.) kelimelerindeki 'fe' RSLT; 've in' (6.) ve 've in' (11.) kelimelerindeki 've' CONJ; 've len' (14.) ve 've lev' (19.) kelimelerindeki 've' REM; 've enna'llâhe' (21.) kelimesindeki 've' CONJ ve 'enne' ACC (okuma). ",
 "Allah lafzı 22. sırada (ölçüm allah z=0,31); Rab yok; ölçüm '{{esmâ مُؤْمِن 24. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'ma'a'l-mu'minîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenler) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=24 (n z=1,23); ölçüm '{{sayı işareti كَثُرَ}}' — satır aynen; ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:18 ن → 8:19 ن); ölçüm '{{simetri \\[3, 1, 6, 1\\]}}' — satır aynen; ölçüm '{{harf 104 → harf3 97, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) عود ×2 ('te'ûdû' 12. / 'na'ud' 13. kelime); فتح ×2 ('testeftihû' 2. / 'l-fethu' 5. kelime) (okuma). ",
 cumle(say('say 8:19 1-24', "in testeftihû fe-qad câ'akumu'l-fethu ve in tentehû fe-huve xayrun lekum ve in te'ûdû na'ud ve len tuğniye 'ankum fi'etukum şey'en ve lev kesuret ve enna'llâhe ma'a'l-mu'minîn", True), say('say 8:19 1-2', "in testeftihû", True), say('say 8:19 3-5', "fe-qad câ'akumu'l-fethu", True), say('say 8:19 3-4', "fe-qad câ'akumu", True), say('say 8:19 6-7', "ve in tentehû", True), say('say 8:19 8-10', "fe-huve xayrun lekum", True))
 + ' ' + cumle(say('say 8:19 11-13', "ve in te'ûdû na'ud", True), say('say 8:19 14-20', "ve len tuğniye 'ankum fi'etukum şey'en ve lev kesuret", True), say('say 8:19 21-24', "ve enna'llâhe ma'a'l-mu'minîn", True), say('say 8:19 21-23', "ve enna'llâhe ma'a", True), say('say 8:19 21-22', "ve enna'llâhe", True), say('dizi 8 19 21 23', "enne allâh ma'a"), say('dizi 8 19 22 23', "allâh ma'a")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: '_ allâh ma'a' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'in' + IMPF + 'fe' + 'qad' + PERF + belirli + 've' + 'in' + IMPF + 'fe' + zamir + nekre + 'li' + zamir + 've' + 'in' + IMPF + IMPF + 've' + 'len' + IMPF + ''an' + izafet + nekre + 've' + 'lev' + PERF + 've' + 'enne' + lafız + 'ma'a' + belirli", "şart; COND ('in' 1., 've in' 6., 've in' 11., 've lev' 19. kelime), CERT ('fe-qad' 3. kelime), NEG ('ve len' 14. kelime)", "عود ×2, فتح ×2", "1P 1 · 2MP 10 · 3FS 2 · 3MS 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "fetih isteyenlere fethin gelişi; vazgeçmenin hayırlı oluşu; dönüşe karşılık dönüş; topluluğun çokluğunun yetmeyişi; Allah'ın iman edenlerle birlikte oluşu", "—",
 "şart → cevap (ayet içi; COND 'in' 1. kelime: 'testeftihû' / 'fe-qad' (3. kelime)); şart → cevap (ayet içi; COND 'in' 6. kelime: 'tentehû' / 'fe-huve' (8. kelime)); şart → cevap (ayet içi; COND 'in' 11. kelime: 'te'ûdû' / 'na'ud' (13. kelime)); muhatap 2MP (ayet içi, 'testeftihû' 2. kelime); şart → cevap (ayet içi; COND 'lev' 19. kelime: 've lev kesuret' — cevap mahzuf (okuma)); konuşan 1P (ayet içi, 'na'ud' 13. kelime); edim geçişi haber → şart (ayetler arası); bölüm kapanışı")
out = ['# ── blok 8:18-19 (2026-12-03) ──', 'MEAL6 = {']
for n in range(18, 20):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M6 = {']
for n in range(18, 20):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL6); M.update(M6)']
open('/home/claude/yamalar/metin_8_18_19.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
