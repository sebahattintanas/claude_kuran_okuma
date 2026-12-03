# sûre 8 blok 11 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b13/say2.txt'
os.environ['OLC'] = '/home/claude/b13/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b13')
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
T[39] = ("muhatap 2MP (adsız; 've qâtilûhum' — 1. kelime); 've qâtilûhum' 3MP eki (adsız; gönderge 8:38 2. kelime — 1. kelime); 'tekûne' 3FS (fiil uyumu; 4. kelime — fail 5. kelime); 've yekûne' 3MS (fiil uyumu; 6. kelime — fail 7. kelime); 'kulluhû' 3MS eki (adsız; gönderge 'd-dînu' 7. kelime — 8. kelime); 'ntehev', 'ya'melûne' 3MP (adsız; gönderge 8:38 2. kelime — 11. ve 15. kelime)")
T[40] = ("'tevellev' 3MP (adsız; gönderge 8:38 2. kelime — 2. kelime); muhatap 2MP (adsız; 'fa'lemû' — 3. kelime); muhatap 2MP eki (adsız; 'mevlâkum' — 6. kelime); 'ni'me'l-mevlâ' 3MS (fiil uyumu; 7. kelime — fail 8. kelime); 've ni'me'n-nasîr' 3MS (fiil uyumu; 9. kelime — fail 10. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 38
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

ES39 = "ölçüm '{{esmâ بَصِير 16\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu); esma_el kaydı 'ilahi' — 'fe-inna'llâhe bi-mâ ya'melûne basîr', kural ''inne/enne' haberi → ilahi' (Allah) (okuma)."
ES40 = "ölçüm '{{esmâ مَوْلَى 6\\. sırada, ORTA konum, MÜHÜRSÜZ \\| مَوْلَى 8\\. sırada, ORTA konum, MÜHÜRSÜZ \\| نَصِير 10\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT) ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu); esma_el kaydı 'ilahi' — 'fa'lemû enna'llâhe mevlâkum', kural ''inne/enne' haberi → ilahi' (Allah); 'l-mevlâ' ve 'n-nasîr' övgü fiilinin faili — kapalı listede kural yok, esma_el kaydı yok, tam okuma sonu (okuma)."
D = {}
D[39] = blok(39, "ve qâtilûhum hattâ lâ tekûne fitnetun ve yekûne'd-dînu kulluhû li'llâhi fe-ini'ntehev fe-inna'llâhe bi-mâ ya'melûne basîr",
 "'ve' + IMPV 2MP III. bab + 2MP + 3MP + 'hattâ' + 'lâ' + IMPF 3FS I. bab + nekre 'fitne' + 've' + IMPF 3MS I. bab + belirli 'dîn' + 'kull' + 3MS + 'li' + özel ad 'allâh' + 'fe' + 'in' + PERF 3MP VIII. bab + 3MP + 'fe' + 'inne' + özel ad 'allâh' + 'bi' + 'mâ' + IMPF 3MP I. bab + 3MP + nekre 'basîr'",
 "ölçüm edim emir, şart, kip COND 1 · IMPV 1 · NEG 1; 2MP 2 · 3FS 1 · 3MP 5 · 3MS 2; bab I. bab ×3 · III. bab ×1 · VIII. bab ×1",
 "Ölçüm COND 1: 'fe-ini' (10. kelime; 'in'); IMPV 1: 've qâtilûhum' (1. kelime); NEG 1: 'lâ' (3. kelime); 've qâtilûhum' (1.) kelimesindeki 've' REM; 'hattâ' (2.) P; 've yekûne' (6.) kelimesindeki 've' CONJ; 'li'llâhi' (9.) kelimesindeki 'li' P; 'fe-ini' (10.) kelimesindeki 'fe' REM; 'fe-inna'llâhe' (12.) kelimesindeki 'fe' RSLT ve 'inne' ACC; 'bi-mâ' (14.) kelimesindeki 'mâ' REL (okuma). ",
 "Allah lafzı 9. ve 13. sırada (ölçüm allah z=1,97); Rab yok; " + ES39 + " Aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,97); n=16 (n z=0,38); ölçüm '{{fâsıla " + _F[0] + " → ر, R sınıfı}}' — satır aynen (8:38 ن → 8:39 ر); ölçüm '{{simetri \\[3, 9, 13, 1\\]}}' — satır aynen; ölçüm '{{harf 70 → harf3 65, isaret 5}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhi' 9. / 'llâhe' 13. kelime); كون ×2 ('tekûne' 4. / 've yekûne' 6. kelime) (okuma). ",
 cumle(say('say 8:39 1-16', "ve qâtilûhum hattâ lâ tekûne fitnetun ve yekûne'd-dînu kulluhû li'llâhi fe-ini'ntehev fe-inna'llâhe bi-mâ ya'melûne basîr", True), say('say 8:39 1-9', "ve qâtilûhum hattâ lâ tekûne fitnetun ve yekûne'd-dînu kulluhû li'llâhi", True), say('say 8:39 1-7', "ve qâtilûhum hattâ lâ tekûne fitnetun ve yekûne'd-dînu", True), say('dizi 8 39 1 7', "qâtele hattâ lâ kâne fitne kâne dîn"))
 + ' ' + cumle(say('say 8:39 10-16', "fe-ini'ntehev fe-inna'llâhe bi-mâ ya'melûne basîr", True), say('say 8:39 13-16', "llâhe bi-mâ ya'melûne basîr", True), say('dizi 8 39 13 16', "allâh mâ 'amile basîr"), say('say 8:39 13-15', "llâhe bi-mâ ya'melûne", True), say('dizi 8 39 13 15', "allâh mâ 'amile")),
 "Ölçüm xref 2:193 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıpları: 'allâh _ 'amile basîr' süzgeç GEÇER, 'allâh _ 'amile' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPV + 'hattâ' + 'lâ' + IMPF + nekre + 've' + IMPF + belirli + izafet + 'li' + lafız + 'fe' + 'in' + PERF + 'fe' + 'inne' + lafız + 'bi' + 'mâ' + IMPF + nekre", "emir, şart; COND ('fe-ini' 10. kelime), IMPV ('ve qâtilûhum' 1. kelime), NEG ('lâ' 3. kelime)", "2:193 eşi; أله ×2, كون ×2", "2MP 2 · 3FS 1 · 3MP 5 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "fitne kalmayıncaya ve din tümüyle Allah'ın oluncaya kadar savaş buyruğu; vazgeçerlerse Allah'ın yaptıklarını görmesi", "—",
 "muhatap 2MP (ayet içi, 've qâtilûhum' 1. kelime); şart → cevap (ayet içi; COND 'in' 10. kelime: 'ntehev' / 'fe-inna'llâhe' (12. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi emir, şart → emir, şart (ayetler arası)", b="B3 'basîr' (16. kelime).")
D[40] = blok(40, "ve in tevellev fa'lemû enna'llâhe mevlâkum ni'me'l-mevlâ ve ni'me'n-nasîr",
 "'ve' + 'in' + PERF 3MP V. bab + 3MP + 'fe' + IMPV 2MP I. bab + 2MP + 'enne' + özel ad 'allâh' + 'mevlâ' + 2MP + PERF 3MS I. bab + belirli 'mevlâ' + 've' + PERF 3MS I. bab + belirli 'nasîr'",
 "ölçüm edim emir, şart, kip COND 1 · IMPV 1; 2MP 3 · 3MP 2 · 3MS 2; bab I. bab ×3 · V. bab ×1",
 "Ölçüm COND 1: 've in' (1. kelime); IMPV 1: 'fa'lemû' (3. kelime); 've in' (1.) kelimesindeki 've' CONJ; 'fa'lemû' (3.) kelimesindeki 'fe' RSLT; 'enna' (4.) ACC; 've ni'me'n-nasîr' (9.) kelimesindeki 've' CONJ (okuma). ",
 "Allah lafzı 5. sırada (ölçüm allah z=1,47); Rab yok; " + ES40 + " Aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[1] + " → ر, R sınıfı}}' — satır aynen (8:39 ر → 8:40 ر); ölçüm '{{harf 49 → harf3 46, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) نعم ×2 ('ni'me' 7. / 've ni'me' 9. kelime); ولي ×3 ('tevellev' 2. / 'mevlâkum' 6. / 'l-mevlâ' 8. kelime) (okuma). ",
 cumle(say('say 8:40 1-10', "ve in tevellev fa'lemû enna'llâhe mevlâkum ni'me'l-mevlâ ve ni'me'n-nasîr", True), say('say 8:40 1-2', "ve in tevellev", True), say('say 8:40 3-6', "fa'lemû enna'llâhe mevlâkum", True), say('say 8:40 3-5', "fa'lemû enna'llâhe", True), say('dizi 8 40 3 5', "'alime enne allâh"))
 + ' ' + cumle(say('say 8:40 6-10', "mevlâkum ni'me'l-mevlâ ve ni'me'n-nasîr", True), say('say 8:40 7-10', "ni'me'l-mevlâ ve ni'me'n-nasîr", True), say('say 8:40 8-10', "'l-mevlâ ve ni'me'n-nasîr", True), say('dizi 8 40 6 10', "mevlâ ni'me mevlâ ni'me nasîr")),
 "Ölçüm xref 22:78 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: ''alime _ allâh' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'in' + PERF + 'fe' + IMPV + 'enne' + lafız + izafet + PERF + belirli + 've' + PERF + belirli", "emir, şart; COND ('ve in' 1. kelime), IMPV ('fa'lemû' 3. kelime)", "22:78 eşi; نعم ×2, ولي ×3", "2MP 3 · 3MP 2 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "yüz çevirirlerse Allah'ın mevlâ oluşunun bilinmesi; mevlâ ve yardımcı olarak övülmesi", "—",
 "şart → cevap (ayet içi; COND 'in' 1. kelime: 'tevellev' / 'fa'lemû' (3. kelime)); muhatap 2MP (ayet içi, 'fa'lemû' 3. kelime); toplam farkı (şahıs toplamları 2: 3 · 3: 4 — ölçüm baskın 2; kelime başına 2: 2 · 3: 3); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi emir, şart → emir, şart (ayetler arası); bölüm kapanışı")
out = ['# ── blok 8:39-40 (2026-12-03) ──', 'MEAL13 = {']
for n in range(39, 41):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M13 = {']
for n in range(39, 41):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL13); M.update(M13)']
open('/home/claude/yamalar/metin_8_39_40.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
