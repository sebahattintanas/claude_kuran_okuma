# sûre 7 blok 44 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b44/say2.txt'
os.environ['OLC'] = '/home/claude/b44/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b44')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Cumartesi; Kitab'ın mirasçıları; dağın kaldırılması' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[166] = ("''atev', 'nuhû' 3MP (adsız; gönderge 7:165 12. kelime — 2. ve 5. kelime); 'nuhû' 3MP faili (adsız; edilgen, 5. kelime; nâib fâil zamir — gönderge 7:165 12. kelime); ''anhu' 3MS eki (adsız; gönderge 'mâ' 4. kelime, 6. kelime); konuşan 1P (adsız; 'qulnâ' — 7. kelime); 'lehumu' 3MP zamiri (adsız; gönderge 7:165 12. kelime, 8. kelime); muhatap 2MP (adsız; söz içi; 'kûnû' — 9. kelime)")
T[167] = ("'te'ezzene' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); muhatap 2MS eki (adsız; 'rabbuke', 'rabbeke' — 3. ve 14. kelime); 'le-yeb'asenne' 3MS (adsız; gönderge 'rabbuke' 3. kelime, 4. kelime); ''aleyhim' 3MP eki (adsız; gönderge 7:166 8. kelime, 5. kelime); 'yesûmuhum' 3MS (adsız; gönderge 'men' 9. kelime, 10. kelime); 'yesûmuhum' 3MP eki (adsız; gönderge 7:166 8. kelime, 10. kelime); 've innehû' 3MS eki (adsız; gönderge 'rabbeke' 14. kelime, 17. kelime)")
T[168] = ("konuşan 1P (adsız; 've qatta'nâhum', 've belevnâhum' — 1. ve 10. kelime); 've qatta'nâhum', 've belevnâhum' 3MP eki (adsız; gönderge 7:166 8. kelime — 1. ve 10. kelime); 'minhumu', 've minhum' 3MP eki (adsız; gönderge 7:166 8. kelime — 5. ve 7. kelime); 'le'allehum' 3MP eki (adsız; gönderge 7:166 8. kelime, 13. kelime); 'yerci'ûn' 3MP (adsız; gönderge 7:166 8. kelime, 14. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 165
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[166] = blok(166, "fe-lemmâ 'atev 'an mâ nuhû 'anhu qulnâ lehumu kûnû qiradeten xâsi'în",
 "'fe' + 'lemmâ' + PERF 3MP I. bab + ''an' + 'mâ' + edilgen PERF 3MP I. bab + ''an' + 3MS + PERF 1P I. bab + 'li' + zamir + IMPV 2MP I. bab + nekre çoğul 'qirade' + çoğul etken ortaç 'xâsi''",
 "ölçüm edim emir, kip IMPV 1; 1P 2 · 2MP 2 · 3MP 5 · 3MS 1; bab I. bab ×4",
 "Ölçüm IMPV 1: 'kûnû' (9. kelime); 'fe-lemmâ' (1.) kelimesindeki 'fe' REM ve 'lemmâ' T; 'mâ' (4.) REL (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:165 ن → 7:166 ن); ölçüm '{{simetri \\[3, 1, 4, 1\\]}}' — satır aynen; ölçüm '{{harf 43 → harf3 40, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen; ölçüm '{{EDİLGEN 1/4 fiil, pas z=1,10}}' — satır aynen ('nuhû' 5. kelime).",
 "",
 cumle(say('say 7:166 1-6', "fe-lemmâ 'atev 'an mâ nuhû 'anhu", True), say('say 7:166 7-8 --on', "qulnâ lehumu", True), say('say 7:166 9-11', "kûnû qiradeten xâsi'în", True), say('say 7:166 8-11', "lehumu kûnû qiradeten xâsi'în", True), say('say 7:166 7-11 --on', "qulnâ lehumu kûnû qiradeten xâsi'în", True), say('dizi 7 166 8 11', "_ kâne qirade xâsi'")),
 "Ölçüm xref 2:65 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + 'lemmâ' + PERF + ''an' + 'mâ' + PERF + ''an' + PERF + 'li' + zamir + IMPV + nekre + etken ortaç", "emir; IMPV ('kûnû' 9. kelime)", "2:65 eşi", "1P 2 · 2MP 2 · 3MP 5 · 3MS 1, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "yasaklandıkları şeyden baş kaldıranlara aşağılanmış maymunlar olun denmesi", "'kûnû qiradeten xâsi'în' (söz içi, 9-11. kelime)",
 "edilgen 'nuhû' (5. kelime); söz açılır (9. kelime); söz kapanır (11. kelime, ayet içi); şahıs geçişi yok (ayetler arası); edim geçişi haber → emir (ayetler arası)")
D[167] = blok(167, "ve iz te'ezzene rabbuke le-yeb'asenne 'aleyhim ilâ yevmi'l-qiyâmeti men yesûmuhum sû'e'l-'azâbi inne rabbeke le-serî'u'l-'iqâbi ve innehû le-ğafûrun rahîm",
 "'ve' + 'iz' + PERF 3MS V. bab + 'rabb' + 2MS + 'le' + IMPF 3MS I. bab + 'n' + ''alâ' + 3MP + 'ilâ' + 'yevm' + belirli 'qiyâme' + 'men' + IMPF 3MS I. bab + 3MP + 'sû'' + belirli ''azâb' + 'inne' + 'rabb' + 2MS + 'le' + 'serî'' + belirli ''iqâb' + 've' + 'inne' + 3MS + 'le' + nekre 'ğafûr' + nekre 'rahîm'",
 "ölçüm edim haber, kip EMPH 4; 2MS 2 · 3MP 2 · 3MS 4; bab I. bab ×2 · V. bab ×1",
 "Ölçüm EMPH 4: 'le-yeb'asenne' (4. kelime; 'le'), 'le-yeb'asenne' (4. kelime; 'n'), 'le-serî'u' (15. kelime; 'le'), 'le-ğafûrun' (18. kelime; 'le'); 've iz' (1.) kelimesindeki 've' REM ve 'iz' T; 'men' (9.) REL; 'inne' (13.) ACC; 've innehû' (17.) kelimesindeki 've' CONJ ve 'inne' ACC (okuma). ",
 "Lafız yok; Rab 3. ve 14. sırada (ölçüm rab z=1,92); ölçüm '{{esmâ غَفُور 18. sırada, SON konum, MÜHÜR \\| رَحِيم 19. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 've innehû le-ğafûrun rahîm', kural ''inne/enne' haberi → ilahi' (Rab) ve 'rahîm' için kural ''inne/enne' haberi → ilahi' (Rab; morph ADJ ile 'ğafûr'un sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak rab, z=1,92); n=19 (n z=0,70); ölçüm '{{fâsıla " + _F[1] + " → م, N sınıfı}}' — satır aynen (7:166 ن → 7:167 م); ölçüm '{{harf 84 → harf3 79, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 3}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) ربب ×2 ('rabbuke' 3. / 'rabbeke' 14. kelime) (okuma). ",
 cumle(say('say 7:167 1-12', "ve iz te'ezzene rabbuke le-yeb'asenne 'aleyhim ilâ yevmi'l-qiyâmeti men yesûmuhum sû'e'l-'azâbi", True), say('say 7:167 10-12', "yesûmuhum sû'e'l-'azâbi", True), say('dizi 7 167 10 12', "yesûmu sû' 'azâb"), say('say 7:167 13-16', "inne rabbeke le-serî'u'l-'iqâbi", True), say('say 7:167 17-19', "ve innehû le-ğafûrun rahîm", True), say('say 7:167 18-19', "le-ğafûrun rahîm", True), say('dizi 7 167 13 19', "inne rabb serî' 'iqâb inne ğafûr rahîm")),
 "Ölçüm xref 2:49 (basılmış), 6:165 (basılmış), 7:141 (basılmış), 14:6 (basılmış).", "Ölçüm nakarat3 kalıbı: 'yesûmu sû' 'azâb' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'iz' + PERF + izafet + 'le' + IMPF + 'n' + ''alâ' + 'ilâ' + izafet + belirli + 'men' + IMPF + izafet + belirli + 'inne' + izafet + 'le' + izafet + belirli + 've' + 'inne' + 'le' + nekre + nekre", "haber; EMPH ('le' 4., 15. ve 18. kelime; 'n' 4. kelime)", "ربب ×2", "2MS 2 · 3MP 2 · 3MS 4, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Rabbin kıyamet gününe kadar onlara azabın kötüsünü tattıracak kimseyi göndereceğini bildirmesi; Rabbin cezasının çabukluğu, bağışlayıcılığı ve merhameti", "—",
 "muhatap 2MS (ayet içi, 'rabbuke' 3. kelime); şahıs geçişi yok (ayetler arası); edim geçişi emir → haber (ayetler arası)", k="K2 'yevmi' (7. kelime).")
D[168] = blok(168, "ve qatta'nâhum fi'l-ardi umemen minhumu's-sâlihûne ve minhum dûne zâlike ve belevnâhum bi'l-hasenâti ve's-seyyiâti le'allehum yerci'ûn",
 "'ve' + PERF 1P II. bab + 3MP + 'fî' + belirli 'ard' + nekre çoğul 'umme' + 'min' + 3MP + belirli çoğul etken ortaç 'sâlih' + 've' + 'min' + 3MP + 'dûn' + 'zâ' + 've' + PERF 1P I. bab + 3MP + 'bi' + belirli çoğul 'hasene' + 've' + belirli çoğul 'seyyi'e' + 'le'alle' + 3MP + IMPF 3MP I. bab",
 "ölçüm edim haber, kip yok; 1P 4 · 3MP 7; bab I. bab ×2 · II. bab ×1",
 "Ölçüm kip yok; 've qatta'nâhum' (1.) kelimesindeki 've' REM; 've minhum' (7.), 've belevnâhum' (10.) ve 've's-seyyiâti' (12.) kelimelerindeki 've' CONJ; 'dûne' (8.) LOC; 'zâlike' (9.) DEM; 'le'allehum' (13.) ACC (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=14 (n z=0,17); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:167 م → 7:168 ن); ölçüm '{{harf 76 → harf3 73, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:168 1-4', "ve qatta'nâhum fi'l-ardi umemen", True), say('say 7:168 5-9', "minhumu's-sâlihûne ve minhum dûne zâlike", True), say('say 7:168 10-12', "ve belevnâhum bi'l-hasenâti ve's-seyyiâti", True), say('say 7:168 13-14', "le'allehum yerci'ûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: 'l-hasenâti' / 's-seyyiâti' — ayetler arası: yok",
 "'ve' + PERF + 'fî' + belirli + nekre + 'min' + belirli + 've' + 'min' + izafet + 'zâ' + 've' + PERF + 'bi' + belirli + 've' + belirli + 'le'alle' + IMPF", "haber; kip yok", "—", "1P 4 · 3MP 7, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "onların yeryüzünde ümmetlere ayrılışı; aralarında salihler ve başkaları; iyiliklerle ve kötülüklerle sınanışları, dönmeleri umudu", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)", k="K1 'l-ardi' (3. kelime).")
out = ['# ── blok 7:166-168 (2026-12-01) ──', 'MEAL44 = {']
for n in range(166, 169):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M44 = {']
for n in range(166, 169):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL44); M.update(M44)']
open('/home/claude/yamalar/metin_7_166_168.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
