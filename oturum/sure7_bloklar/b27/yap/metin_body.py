# sûre 7 blok 27 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b27/say2.txt'
os.environ['OLC'] = '/home/claude/b27/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
from sayim import say
from kes import kes

BOLUM = "'Kentlerin sınanması; kalplerin mühürlenmesi' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]


def cumle(*parts):
    return '; '.join(parts) + '.'


MEAL = {
 94: "Hangi kasabaya bir nebi gönderdiysek mutlaka halkını darlık ve sıkıntıyla yakaladık; ola ki yalvarırlar.",
 95: "Sonra kötülüğün yerine iyiliği getirdik; sonunda çoğaldılar ve dediler ki: Atalarımıza da sıkıntı ve bolluk dokunmuştu. Bunun üzerine onları farkında olmazlarken ansızın yakaladık.",
 96: "Eğer kasabaların halkı iman edip sakınsalardı elbette onlara gökten ve yerden bereketler açardık; fakat yalanladılar, bu yüzden onları kazanmakta olduklarıyla yakaladık.",
}

T = {}
T[94] = ("konuşan 1P (adsız; 'erselnâ', 'exaznâ' — 2. ve 8. kelime); 'ehlehâ' 3FS eki (adsız; gönderge 'qaryetin' 4. kelime, 9. kelime); "
         "'le'allehum' 3MP eki (adsız; sayı uyumsuz, topluluk anlamı; gönderge 'ehlehâ' 9. kelime, 12. kelime); 'yeddarra'ûn' 3MP (adsız; sayı uyumsuz, topluluk anlamı; gönderge 'ehlehâ' 9. kelime, 13. kelime)")
T[95] = ("konuşan 1P (adsız; 'beddelnâ', 'fe-exaznâhum' — 2. ve 14. kelime); ''afev', 've qâlû' 3MP (adsız; gönderge 7:94 9. kelime — 7. ve 8. kelime); 'messe' 3MS (fiil uyumu; söz içi; cinsiyet farkı; 10. kelime — fail 12. kelime); "
         "konuşan 1P eki (adsız; söz içi; 'âbâ'ene' — 11. kelime); 'fe-exaznâhum' 3MP eki (adsız; gönderge 7:94 9. kelime, 14. kelime); 've hum' 3MP zamiri (adsız; gönderge 7:94 9. kelime, 16. kelime); 'yeş'urûn' 3MP (adsız; gönderge 7:94 9. kelime, 18. kelime)")
T[96] = ("'âmenû', 've'tteqav' 3MP (adsız; sayı uyumsuz, topluluk anlamı; gönderge 'ehle' 3. kelime — 5. ve 6. kelime); konuşan 1P (adsız; 'le-fetahnâ', 'fe-exaznâhum' — 7. ve 15. kelime); "
         "''aleyhim' 3MP eki (adsız; sayı uyumsuz, topluluk anlamı; gönderge 'ehle' 3. kelime, 8. kelime); 'kezzebû', 'kânû', 'yeksibûn' 3MP (adsız; sayı uyumsuz, topluluk anlamı; gönderge 'ehle' 3. kelime — 14., 17. ve 18. kelime); "
         "'fe-exaznâhum' 3MP eki (adsız; sayı uyumsuz, topluluk anlamı; gönderge 'ehle' 3. kelime, 15. kelime)")

D = {}
D[94] = ("◇ 've mâ erselnâ fî qaryetin min nebiyyin illâ exaznâ ehlehâ bi'l-be'sâ'i ve'd-darrâ'i le'allehum yeddarra'ûn' — "
 "'ve' + 'mâ' + PERF 1P IV. bab + 'fî' + nekre 'qarye' + 'min' + nekre 'nebiyy' + 'illâ' + PERF 1P I. bab + 'ehl' + 3FS + 'bi' + belirli 'be'sâ'' + 've' + belirli 'darrâ'' + 'le'alle' + 3MP + IMPF 3MP V. bab "
 "(ölçüm edim haber, kip NEG 1 · RES 1; 1P 4 · 3FS 1 · 3MP 3; bab I. bab ×1 · IV. bab ×1 · V. bab ×1). "
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{1|aktör: adsız `karye` 4. sırada}}' — satır aynen; ölçüm biçim HASR ('illâ' 7. kelime); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
 "Ölçüm '{{1|yıldız yok}}' — satır aynen; n=13 (n z=0,06); ölçüm '{{1|fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:93 ن → 7:94 ن); "
 "ölçüm '{{1|simetri \\[3, 1, 5, 1\\]}}' — satır aynen; ölçüm '{{1|harf 60 → harf3 59, isaret 1}}' — satır aynen; ölçüm '{{1|dış düğüm 1}}' — satır aynen. "
 "Ölçüm NEG 1: 've mâ' (1. kelime; 'mâ'); RES 1: 'illâ' (7. kelime); 've mâ' (1.) kelimesindeki 've' REM; 'le'allehum' (12.) ACC (okuma). "
 + T[94] + " (okuma). "
 + cumle(say('say 7:94 1-2', "ve mâ erselnâ", True) + " (--medde 11 ayet: 've mâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 7:94 1-6', "ve mâ erselnâ fî qaryetin min nebiyyin", True), say('say 7:94 7-11', "illâ exaznâ ehlehâ bi'l-be'sâ'i ve'd-darrâ'i", True), say('say 7:94 10-11', "bi'l-be'sâ'i ve'd-darrâ'i", True), say('say 7:94 12-13', "le'allehum yeddarra'ûn", True), say('dizi 7 94 10 13', "be'sâ' darrâ' le'alle yetedarra'u")) + ' ' +
 "Ölçüm xref 6:42 (basılmış). "
 "Ölçüm nakarat3 kalıbı yok. "
 "Karşıt çift (aday 1039, okuma): ayet içi: yok — ayetler arası: 7:94 / 7:95 ('d-darrâ'i' / 've's-serrâ'u').",
 "◈K — —",
 "◈B — —",
 "◈D — D1 've' + 'mâ' + PERF + 'fî' + nekre + 'min' + nekre + 'illâ' + PERF + izafet + 'bi' + belirli + 've' + belirli + 'le'alle' + IMPF; "
 "D2 haber; NEG ('ve mâ' 1. kelime), RES ('illâ' 7. kelime); D3 —; D4 1P 4 · 3FS 1 · 3MP 3, sahset ['1', '3'], iltifât 0.",
 "◈A — A1 " + T[94] + "; aktör adsız 'qaryetin' (4. kelime; ölçüm karye); A2 nebi gönderilen kasaba halkının darlık ve sıkıntıyla yakalanışı; yalvarma umudu; "
 "A3 —; "
 "A4 " + BOLUM + "; bölüm açılışı; söz yok; şahıs geçişi yok (ayetler arası); şahıs sayısında beraberlik (1P 4 · 3. şahıs 4 — ölçüm baskın 1); edim geçişi soru, nida → haber (ayetler arası).",
)

D[95] = ("◇ 'summe beddelnâ mekâne's-seyyi'eti'l-hasenete hattâ 'afev ve qâlû qad messe âbâ'ene'd-darrâ'u ve's-serrâ'u fe-exaznâhum bağteten ve hum lâ yeş'urûn' — "
 "'summe' + PERF 1P II. bab + 'mekân' + belirli 'seyyi'e' + belirli 'hasene' + 'hattâ' + PERF 3MP I. bab + 've' + PERF 3MP I. bab + 'qad' + PERF 3MS I. bab + çoğul 'âbâ'' + 1P + belirli 'darrâ'' + 've' + belirli 'serrâ'' + 'fe' + PERF 1P I. bab + 3MP + nekre 'bağte' + 've' + 3MP + 'lâ' + IMPF 3MP I. bab "
 "(ölçüm edim haber, kip CERT 1 · NEG 1; 1P 5 · 3MP 8 · 3MS 1; bab I. bab ×5 · II. bab ×1). "
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
 "Ölçüm '{{2|yıldız yok}}' — satır aynen; n=18 (n z=0,59); ölçüm '{{2|fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:94 ن → 7:95 ن); "
 "ölçüm '{{2|harf 85 → harf3 82, isaret 3}}' — satır aynen; ölçüm '{{2|dış düğüm 0}}' — satır aynen. "
 "Ölçüm CERT 1: 'qad' (9. kelime); NEG 1: 'lâ' (17. kelime); 'summe' (1.) CONJ; 'hattâ' (6.) INC; 've qâlû' (8.) kelimesindeki 've' CONJ; 've's-serrâ'u' (13.) kelimesindeki 've' CONJ; 'fe-exaznâhum' (14.) kelimesindeki 'fe' CONJ; 've hum' (16.) kelimesindeki 've' CIRC (okuma). "
 + T[95] + " (okuma). "
 + cumle(say('say 7:95 1-5', "summe beddelnâ mekâne's-seyyi'eti'l-hasenete", True), say('say 7:95 6-7', "hattâ 'afev", True), say('say 7:95 9-13', "qad messe âbâ'ene'd-darrâ'u ve's-serrâ'u", True), say('say 7:95 14-18', "fe-exaznâhum bağteten ve hum lâ yeş'urûn", True), say('say 7:95 16-18', "ve hum lâ yeş'urûn", True)) + ' ' +
 "Ölçüm xref yok. "
 "Ölçüm nakarat3 kalıbı yok. "
 "Karşıt çift (aday 1039, okuma): ayet içi: 's-seyyi'eti' / 'l-hasenete'; 'd-darrâ'u' / 've's-serrâ'u' — ayetler arası: 7:94 / 7:95 ('d-darrâ'i' / 've's-serrâ'u').",
 "◈K — —",
 "◈B — —",
 "◈D — D1 'summe' + PERF + izafet + belirli + belirli + 'hattâ' + PERF + 've' + PERF + 'qad' + PERF + izafet + belirli + 've' + belirli + 'fe' + PERF + nekre + 've' + zamir + 'lâ' + IMPF; "
 "D2 haber; CERT ('qad' 9. kelime), NEG ('lâ' 17. kelime); D3 —; D4 1P 5 · 3MP 8 · 3MS 1, sahset ['1', '3'], iltifât 0.",
 "◈A — A1 " + T[95] + "; aktör yok (ölçüm); A2 kötülüğün yerine iyiliğin getirilişi; çoğalış; atalara da sıkıntı ve bolluk dokunduğu sözü; farkında olmazlarken ansızın yakalanış; "
 "A3 'qad messe âbâ'ene'd-darrâ'u ve's-serrâ'u' (söz içi, 9-13. kelime); "
 "A4 " + BOLUM + "; söz açılır (9. kelime); söz kapanır (13. kelime, ayet içi); şahıs geçişi 1 → 3 (ayetler arası); edim geçişi haber → haber (ayetler arası).",
)

D[96] = ("◇ 've lev enne ehle'l-qurâ âmenû ve'tteqav le-fetahnâ 'aleyhim berakâtin mine's-semâ'i ve'l-ardi ve lâkin kezzebû fe-exaznâhum bi-mâ kânû yeksibûn' — "
 "'ve' + 'lev' + 'enne' + 'ehl' + belirli çoğul 'qarye' + PERF 3MP IV. bab + 've' + PERF 3MP VIII. bab + 'le' + PERF 1P I. bab + ''alâ' + 3MP + nekre çoğul 'bereke' + 'min' + belirli 'semâ'' + 've' + belirli 'ard' + 've' + 'lâkin' + PERF 3MP II. bab + 'fe' + PERF 1P I. bab + 3MP + 'bi' + 'mâ' + PERF 3MP I. bab + IMPF 3MP I. bab "
 "(ölçüm edim şart, kip COND 1 · EMPH 1; 1P 4 · 3MP 12; bab I. bab ×4 · II. bab ×1 · IV. bab ×1 · VIII. bab ×1). "
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{3|aktör: adsız `karye` 4. sırada}}' — satır aynen; esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
 "Ölçüm '{{3|yıldız yok}}' — satır aynen; n=18 (n z=0,59); ölçüm '{{3|fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:95 ن → 7:96 ن); "
 "ölçüm '{{3|harf 89 → harf3 84, isaret 5}}' — satır aynen; ölçüm '{{3|dış düğüm 0}}' — satır aynen. "
 "Ölçüm COND 1: 've lev' (1. kelime; 'lev'); EMPH 1: 'le-fetahnâ' (7. kelime; 'le'); 've lev' (1.) kelimesindeki 've' REM; 'enne' (2.) ACC; 've'tteqav' (6.) kelimesindeki 've' CONJ; 've'l-ardi' (12.) kelimesindeki 've' CONJ; 've lâkin' (13.) kelimesindeki 've' REM, 'lâkin' AMD; 'fe-exaznâhum' (15.) kelimesindeki 'fe' CAUS (okuma). "
 + T[96] + " (okuma). "
 + cumle(say('say 7:96 1-6', "ve lev enne ehle'l-qurâ âmenû ve'tteqav", True), say('say 7:96 7-12', "le-fetahnâ 'aleyhim berakâtin mine's-semâ'i ve'l-ardi", True), say('say 7:96 11-12', "s-semâ'i ve'l-ardi", True), say('say 7:96 13-14', "ve lâkin kezzebû", True)) + ' '
 + cumle(say('say 7:96 15-18', "fe-exaznâhum bi-mâ kânû yeksibûn", True), say('say 7:96 16-18', "bi-mâ kânû yeksibûn", True), say('dizi 7 96 16 18', "mâ kâne kesebe")) + ' ' +
 "Ölçüm xref yok. "
 "Ölçüm nakarat3 kalıbı: 'bi-mâ kâne kesebe' süzgeç GEÇMEZ. "
 "Karşıt çift (aday 1039, okuma): ayet içi: 's-semâ'i' / 've'l-ardi' — ayetler arası: yok.",
 "◈K — K1 's-semâ'i' (11. kelime), 'l-ardi' (12. kelime).",
 "◈B — —",
 "◈D — D1 've' + 'lev' + 'enne' + izafet + belirli + PERF + 've' + PERF + 'le' + PERF + ''alâ' + nekre + 'min' + belirli + 've' + belirli + 've' + 'lâkin' + PERF + 'fe' + PERF + 'bi' + 'mâ' + PERF + IMPF; "
 "D2 şart; COND ('ve lev' 1. kelime), EMPH ('le-fetahnâ' 7. kelime); D3 —; D4 1P 4 · 3MP 12, sahset ['1', '3'], iltifât 0.",
 "◈A — A1 " + T[96] + "; aktör adsız 'l-qurâ' (4. kelime; ölçüm karye); A2 iman ve takva şartına bağlı bereket; yalanlama ve kazanılanla yakalanış; "
 "A3 —; "
 "A4 " + BOLUM + "; şart → cevap (ayet içi; COND 'lev' 1. kelime: 've lev enne ehle'l-qurâ âmenû ve'tteqav' / 'le-fetahnâ' (7. kelime) — cevap lâmı); cevap edatı kapsam dışı (morph CAUS 'fe-exaznâhum' 15. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → şart (ayetler arası).",
)
out = ['# ── blok 7:94-96 (2026-11-29) ──', 'MEAL27 = {']
for n in range(94, 97):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M27 = {']
for n in range(94, 97):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL27); M.update(M27)']
open('/home/claude/yamalar/metin_7_94_96.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
