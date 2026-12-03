# sûre 8 blok 15 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b15/say2.txt'
os.environ['OLC'] = '/home/claude/b15/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b15')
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
T[43] = ("'yurîkehumu'llâhu' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); 'erâkehum' 3MS (adsız; gönderge 'llâhu' 3. kelime — 8. kelime); muhatap 2MP (adsız; 'feşiltum', 'tenâza'tum' — 10. ve 11. kelime); 'selleme' 3MS (adsız; gönderge 'llâhe' 15. kelime — 16. kelime); muhatap 2MS eki (adsız; 'yurîkehumu', 'menâmike' — 2. ve 5. kelime); 3MP eki (adsız; gönderge 8:42 5. kelime; 'yurîkehumu', 'erâkehum' — 2. ve 8. kelime); 'innehû' 3MS eki (adsız; gönderge 'llâhe' 15. kelime — 17. kelime)")
T[44] = ("'yurîkumûhum' 3MS (adsız; gönderge 8:43 15. kelime — 2. kelime); muhatap 2MP (adsız; 'l-teqaytum' — 4. kelime); 'yuqallilukum' 3MS (adsız; gönderge 8:43 15. kelime — 8. kelime); 'li-yaqdiya'llâhu' 3MS (fiil uyumu; 11. kelime — fail 12. kelime); 'kâne' 3MS (adsız; gönderge 'emran' 13. kelime — 14. kelime); 'turce'u'l-umûr' 3FS (fiil uyumu; edilgen, naib-i faili; cinsiyet farkı — kırık çoğul, fiil dişil; 18. kelime — fail 19. kelime); muhatap 2MP eki (adsız; 'yurîkumûhum', 'a'yunikum', 'yuqallilukum' — 2., 6. ve 8. kelime); 3MP eki (adsız; gönderge 8:42 5. kelime; 'yurîkumûhum', 'a'yunihim' — 2. ve 10. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 42
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

ES43 = "ölçüm '{{esmâ عَلِيم 18\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu); esma_el kaydı 'ilahi' — 'innehû 'alîmun bi-zâti's-sudûr', kural ''inne/enne' haberi → ilahi' (Allah) (okuma)."
TR43 = "iz yurîkehumu'llâhu fî menâmike qalîlen ve lev erâkehum kesîran le-feşiltum ve le-tenâza'tum fi'l-emri ve lâkinna'llâhe selleme innehû 'alîmun bi-zâti's-sudûr"
TR44 = "ve iz yurîkumûhum izi'l-teqaytum fî a'yunikum qalîlen ve yuqallilukum fî a'yunihim li-yaqdiya'llâhu emran kâne mef'ûlen ve ile'llâhi turce'u'l-umûr"
D = {}
D[43] = blok(43, TR43,
 "'iz' + IMPF 3MS IV. bab + 2MS + 3MP + özel ad 'allâh' + 'fî' + 'menâm' + 2MS + nekre 'qalîl' + 've' + 'lev' + PERF 3MS I. bab + 3MP + nekre 'kesîr' + 'le' + PERF 2MP I. bab + 2MP + 've' + 'le' + PERF 2MP VI. bab + 2MP + 'fî' + belirli 'emr' + 've' + 'lâkinne' + özel ad 'allâh' + PERF 3MS II. bab + 'inne' + 3MS + nekre ''alîm' + 'bi' + 'zû' + belirli çoğul 'sadr'",
 "ölçüm edim şart, kip COND 1 · EMPH 2; 2MP 4 · 2MS 2 · 3MP 2 · 3MS 4; bab I. bab ×2 · II. bab ×1 · IV. bab ×1 · VI. bab ×1",
 "Ölçüm COND 1: 've lev' (7. kelime; 'lev'); EMPH 2: 'le-feşiltum' (10. kelime; 'le'), 've le-tenâza'tum' (11. kelime; 'le'); 'iz' (1.) T; 'fî' (4.) ve 'fi' (12.) P; 've lev' (7.) kelimesindeki 've' REM; 've le-tenâza'tum' (11.) kelimesindeki 've' CONJ; 've lâkinna' (14.) kelimesindeki 've' REM ve 'lâkinne' ACC; 'innehû' (17.) kelimesindeki 'inne' ACC; 'bi-zâti' (19.) kelimesindeki 'bi' P (okuma). ",
 "Allah lafzı 3. ve 15. sırada (ölçüm allah z=1,47); Rab yok; " + ES43 + " Aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=20 (n z=0,81); ölçüm '{{sayı işareti قَلِيل, كَثِير}}' — satır aynen; ölçüm '{{fâsıla " + _F[0] + " → ر, R sınıfı}}' — satır aynen (8:42 م → 8:43 ر); ölçüm '{{simetri \\[3, 12, 17, 1\\]}}' — satır aynen; ölçüm '{{harf 93 → harf3 87, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhu' 3. / 'llâhe' 15. kelime); رأي ×2 ('yurîkehumu' 2. / 'erâkehum' 8. kelime) (okuma). ",
 cumle(say('say 8:43 1-20', TR43, True), say('say 8:43 1-6', "iz yurîkehumu'llâhu fî menâmike qalîlen", True), say('say 8:43 7-9', "ve lev erâkehum kesîran", True), say('say 8:43 10-13', "le-feşiltum ve le-tenâza'tum fi'l-emri", True), say('say 8:43 12-13', "fi'l-emri", True), say('dizi 8 43 10 13', "feşil tenâza'u fî emr"))
 + ' ' + cumle(say('say 8:43 14-16', "ve lâkinna'llâhe selleme", True), say('say 8:43 17-20', "innehû 'alîmun bi-zâti's-sudûr", True), say('say 8:43 18-20', "'alîmun bi-zâti's-sudûr", True), say('dizi 8 43 18 20', "'alîm zû sadr")),
 "Ölçüm xref 3:152 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: 'qalîlen' / 'kesîran' — ayetler arası: yok",
 "'iz' + IMPF + lafız + 'fî' + izafet + nekre + 've' + 'lev' + PERF + nekre + 'le' + PERF + 've' + 'le' + PERF + 'fî' + belirli + 've' + 'lâkinne' + lafız + PERF + 'inne' + nekre + 'bi' + 'zû' + belirli",
 "şart; COND ('ve lev' 7. kelime), EMPH ('le-feşiltum' 10. kelime, 've le-tenâza'tum' 11. kelime)", "3:152 eşi; أله ×2, رأي ×2", "2MP 4 · 2MS 2 · 3MP 2 · 3MS 4, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'ın onları uykuda az göstermesi; çok gösterilseydi yılgınlığa düşülüp işte çekişilmesi; Allah'ın koruması; Allah'ın göğüslerin içindekini bilen oluşu", "—",
 "T 'iz' kapsam dışı (1. kelime — geçmiş zaman zarfı, şart değil); muhatap geçişi 2MP → 2MS (ayetler arası, 'yurîkehumu' 2. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'feşiltum' 10. kelime); şart → cevap (ayet içi; COND 'lev' 7. kelime: 'erâkehum' / 'le-feşiltum' (10. kelime), 'le-tenâza'tum' (11. kelime)); beraberlik (şahıs toplamları 2: 6 · 3: 6 — ölçüm baskın 3; kelime başına 2: 4 · 3: 4); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi şart → şart (ayetler arası)")
D[44] = blok(44, TR44,
 "'ve' + 'iz' + IMPF 3MS IV. bab + 2MP + 3MP + 'iz' + PERF 2MP VIII. bab + 2MP + 'fî' + çoğul ''ayn' + 2MP + nekre 'qalîl' + 've' + IMPF 3MS II. bab + 2MP + 'fî' + çoğul ''ayn' + 3MP + 'li' + IMPF 3MS I. bab + özel ad 'allâh' + nekre 'emr' + PERF 3MS I. bab + nekre edilgen ortaç 'mef'ûl' + 've' + 'ilâ' + özel ad 'allâh' + IMPF 3FS I. bab edilgen + belirli çoğul 'emr'",
 "ölçüm edim haber, kip yok; 2MP 5 · 3FS 1 · 3MP 2 · 3MS 4; bab I. bab ×3 · II. bab ×1 · IV. bab ×1 · VIII. bab ×1",
 "Ölçüm kip yok; 've iz' (1.) kelimesindeki 've' CONJ ve 'iz' T; 'izi' (3.) T; 'fî' (5.) ve 'fî' (9.) P; 've yuqallilukum' (8.) kelimesindeki 've' CONJ; 'li-yaqdiya' (11.) kelimesindeki 'li' PRP; 've ile' (16.) kelimesindeki 've' REM ve 'ilâ' P (okuma). ",
 "Allah lafzı 12. ve 17. sırada (ölçüm allah z=1,58); Rab yok; esmâ yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,58); n=19 (n z=0,70); ölçüm '{{EDİLGEN 1/6 fiil, pas z=0,62}}' — satır aynen ('turce'u' 18. kelime); ölçüm '{{sayı işareti قَلِيل, يُقَلِّلُ}}' — satır aynen; ölçüm '{{fâsıla " + _F[1] + " → ر, R sınıfı}}' — satır aynen (8:43 ر → 8:44 ر); ölçüm '{{simetri \\[3, 5, 9, 1\\]}}' — satır aynen; ölçüm '{{harf 92 → harf3 88, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhu' 12. / 'llâhi' 17. kelime); أمر ×2 ('emran' 13. / 'l-umûr' 19. kelime); عين ×2 ('a'yunikum' 6. / 'a'yunihim' 10. kelime); قلل ×2 ('qalîlen' 7. / 'yuqallilukum' 8. kelime) (okuma). ",
 cumle(say('say 8:44 1-19', TR44, True), say('say 8:44 1-7', "ve iz yurîkumûhum izi'l-teqaytum fî a'yunikum qalîlen", True), say('say 8:44 1-4', "ve iz yurîkumûhum izi'l-teqaytum", True), say('say 8:44 8-10', "ve yuqallilukum fî a'yunihim", True))
 + ' ' + cumle(say('say 8:44 11-15', "li-yaqdiya'llâhu emran kâne mef'ûlen", True), say('dizi 8 44 11 15', "qadâ allâh emr kâne mef'ûl"), say('say 8:44 16-19', "ve ile'llâhi turce'u'l-umûr", True), say('dizi 8 44 16 19', "ilâ allâh race'a emr")),
 "Ölçüm xref 8:42 (basılmış), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı: 'qadâ allâh emr kâne mef'ûl' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'iz' + IMPF + 'iz' + PERF + 'fî' + izafet + nekre + 've' + IMPF + 'fî' + izafet + 'li' + IMPF + lafız + nekre + PERF + nekre + 've' + 'ilâ' + lafız + IMPF + belirli",
 "haber; kip yok", "أله ×2, أمر ×2, عين ×2, قلل ×2", "2MP 5 · 3FS 1 · 3MP 2 · 3MS 4, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "karşılaşmada onların gözlerinizde az, sizin onların gözlerinde az gösterilmesi; Allah'ın yapılmış işi hükme bağlaması; işlerin Allah'a döndürülmesi", "—",
 "T 'iz' kapsam dışı (1. ve 3. kelime — geçmiş zaman zarfı, şart değil); muhatap geçişi 2MS, 2MP → 2MP (ayetler arası); toplam farkı (şahıs toplamları 2: 5 · 3: 7 — ölçüm baskın 2; kelime başına 2: 4 · 3: 6); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi şart → haber (ayetler arası); bölüm kapanışı", b="B3 'a'yunikum' (6. kelime), 'a'yunihim' (10. kelime).")
out = ['# ── blok 8:43-44 (2026-12-03) ──', 'MEAL15 = {']
for n in range(43, 45):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M15 = {']
for n in range(43, 45):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL15); M.update(M15)']
open('/home/claude/yamalar/metin_8_43_44.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
