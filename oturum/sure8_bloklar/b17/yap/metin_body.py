# sûre 8 blok 17 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b17/say2.txt'
os.environ['OLC'] = '/home/claude/b17/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b17')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Sebat; şeytanın süslemesi; Firavun âilesinin âdeti' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

T = {}
T[48] = ("'zeyyene' 3MS (fiil uyumu; 2. kelime — fail 4. kelime); 'qâle' 3MS (adsız; gönderge 'ş-şeytânu' 4. kelime — 6. kelime); 'terâ'ati' 3FS (fiil uyumu; 17. kelime — fail 18. kelime); 'nekese' 3MS (adsız; gönderge 'ş-şeytânu' 4. kelime — 19. kelime); 'qâle' 3MS (adsız; gönderge 'ş-şeytânu' 4. kelime — 22. kelime); konuşan 1S (adsız; söz içi; gönderge 'qâle' 22. kelime; 'erâ', 'exâfu' — 27. ve 32. kelime); muhatap 2MP (adsız; söz içi; 'terevne' — 30. kelime); "
         "'lehumu' 3MP zamiri (adsız; gönderge 8:47 3. kelime — 3. kelime); muhatap 2MP zamiri (adsız; söz içi; 'lekumu', 'lekum' — 9. ve 15. kelime); 'a'mâlehum' 3MP eki (adsız; gönderge 8:47 3. kelime — 5. kelime); konuşan 1S eki (adsız; söz içi; gönderge 'qâle' 6. kelime; 've innî' — 13. kelime); ''aqibeyhi' 3MS eki (adsız; gönderge 'ş-şeytânu' 4. kelime — 21. kelime); konuşan 1S eki (adsız; söz içi; gönderge 'qâle' 22. kelime; 'innî', 'innî', 'innî' — 23., 26. ve 31. kelime); muhatap 2MP eki (adsız; söz içi; 'minkum' — 25. kelime)")
T[49] = ("'yeqûlu' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); 'ğarra' 3MS (fiil uyumu; söz içi; 8. kelime — fail 10. kelime); 'yetevekkel' 3MS (adsız; gönderge 'men' 11. kelime — 12. kelime); 'qulûbihim' 3MP eki (adsız; gönderge 've'llezîne' 4. kelime — 6. kelime); 'dînuhum' 3MP eki (adsız; söz içi; gönderge 'hâ'ulâ'i' 9. kelime — 10. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 47
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

_AK48 = _esc(re.search(r'aktör: adlı .*?rol fail\)', _OL[0]).group(0))
_ES49 = _esc(re.search(r'esmâ عَزِيز .*?MÜHÜR \| حَكِيم .*?MÜHÜR', _OL[1]).group(0))
ES49 = "ölçüm '{{esmâ عَزِيز 17\\. sırada, SON konum, MÜHÜR \\| حَكِيم 18\\. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 'fe-inna'llâhe 'azîzun hakîm', kural ''inne/enne' haberi → ilahi' (Allah) ve 'hakîm' için kural ''inne/enne' haberi → ilahi' (Allah; morph ADJ ile ''azîz'in sıfatı) (okuma);"
TR48 = "ve iz zeyyene lehumu'ş-şeytânu a'mâlehum ve qâle lâ ğâlibe lekumu'l-yevme mine'n-nâsi ve innî cârun lekum fe-lemmâ terâ'ati'l-fi'etâni nekese 'alâ 'aqibeyhi ve qâle innî berî'un minkum innî erâ mâ lâ terevne innî exâfu'llâhe ve'llâhu şedîdu'l-'iqâb"
TR49 = "iz yeqûlu'l-munâfiqûne ve'llezîne fî qulûbihim maradun ğarra hâ'ulâ'i dînuhum ve men yetevekkel 'ale'llâhi fe-inna'llâhe 'azîzun hakîm"
D = {}
D[48] = blok(48, TR48,
 "'ve' + 'iz' + PERF 3MS II. bab + 'li' + 3MP + belirli özel ad 'şeytân' + çoğul ''amel' + 3MP + 've' + PERF 3MS I. bab + 'lâ' + etken ortaç 'ğâlib' + 'li' + 2MP + belirli 'yevm' + 'min' + belirli çoğul 'nâs' + 've' + 'inne' + 1S + nekre 'câr' + 'li' + 2MP + 'fe' + 'lemmâ' + PERF 3FS VI. bab + belirli ikil 'fi'e' + PERF 3MS I. bab + ''alâ' + ikil ''aqib' + 3MS + 've' + PERF 3MS I. bab + 'inne' + 1S + nekre 'berî'' + 'min' + 2MP + 'inne' + 1S + IMPF 1S I. bab + 'mâ' + 'lâ' + IMPF 2MP I. bab + 2MP + 'inne' + 1S + IMPF 1S I. bab + özel ad 'allâh' + 've' + özel ad 'allâh' + 'şedîd' + belirli ''iqâb'",
 "ölçüm edim haber, kip NEG 2; 1S 6 · 2MP 5 · 3FS 1 · 3MP 2 · 3MS 5; bab I. bab ×6 · II. bab ×1 · VI. bab ×1",
 "Ölçüm NEG 2: 'lâ' (7. kelime), 'lâ' (29. kelime); 've iz' (1.) kelimesindeki 've' CONJ ve 'iz' T; 'lehumu' (3.), 'lekumu' (9.) ve 'lekum' (15.) kelimelerindeki 'li' P; 've qâle' (6.), 've innî' (13.) ve 've qâle' (22.) kelimelerindeki 've' CONJ; 'mine' (11.) P; 've innî' (13.) kelimesindeki 'inne' ACC; 'fe-lemmâ' (16.) kelimesindeki 'fe' REM ve 'lemmâ' T; ''alâ' (20.) P; 'innî' (23.), 'innî' (26.) ve 'innî' (31.) ACC; 'minkum' (25.) kelimesindeki 'min' P; 'mâ' (28.) REL; 've'llâhu' (34.) kelimesindeki 've' REM (okuma). ",
 "Allah lafzı 33. ve 34. sırada (ölçüm allah z=0,58); Rab yok; esmâ yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). Ölçüm '{{aktör: adlı شَيْطان 4\\. sırada \\(gayb, rol fail\\)}}' — satır aynen. Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak n, z=2,50); n=36 (n z=2,50); ölçüm '{{fâsıla " + _F[0] + " → ب, ب sınıfı}}' — satır aynen (8:47 ط → 8:48 ب); ölçüm '{{simetri \\[4, 6, 22, 1\\]}}' — satır aynen; ölçüm '{{harf 142 → harf3 138, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 3}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhe' 33. / 've'llâhu' 34. kelime); رأي ×3 ('terâ'ati' 17. / 'erâ' 27. / 'terevne' 30. kelime); عقب ×2 (''aqibeyhi' 21. / 'l-'iqâb' 36. kelime); قول ×2 ('qâle' 6. / 'qâle' 22. kelime) (okuma). ",
 cumle(say('say 8:48 1-36', TR48, True), say('say 8:48 1-5', "ve iz zeyyene lehumu'ş-şeytânu a'mâlehum", True), say('say 8:48 3-5', "lehumu'ş-şeytânu a'mâlehum", True), say('say 8:48 7-12', "lâ ğâlibe lekumu'l-yevme mine'n-nâsi", True), say('say 8:48 10-11', "l-yevme mine", True), say('say 8:48 13-15', "ve innî cârun lekum", True))
 + ' ' + cumle(say('say 8:48 16-18', "fe-lemmâ terâ'ati'l-fi'etâni", True), say('say 8:48 19-21', "nekese 'alâ 'aqibeyhi", True), say('say 8:48 23-25', "innî berî'un minkum", True), say('say 8:48 26-30', "innî erâ mâ lâ terevne", True), say('say 8:48 31-33', "innî exâfu'llâhe", True), say('say 8:48 34-36', "ve'llâhu şedîdu'l-'iqâb", True), say('dizi 8 48 34 36', "allâh şedîd 'iqâb")),
 "Ölçüm xref 5:2 (basılmış), 59:4 (basılmış), 59:7 (basılmış).", "Ölçüm nakarat3 kalıbı: 'allâh şedîd 'iqâb' süzgeç GEÇER.", "ayet içi: 'cârun' / 'berî'un' — ayetler arası: yok",
 "'ve' + 'iz' + PERF + 'li' + zamir + belirli + izafet + 've' + PERF + 'lâ' + ortaç + 'li' + zamir + belirli + 'min' + belirli + 've' + 'inne' + nekre + 'li' + zamir + 'fe' + 'lemmâ' + PERF + belirli + PERF + ''alâ' + izafet + 've' + PERF + 'inne' + nekre + 'min' + 'inne' + IMPF + 'mâ' + 'lâ' + IMPF + 'inne' + IMPF + lafız + 've' + lafız + izafet",
 "haber; NEG ('lâ' 7. kelime, 'lâ' 29. kelime)", "أله ×2, رأي ×3, عقب ×2, قول ×2", "1S 6 · 2MP 5 · 3FS 1 · 3MP 2 · 3MS 5, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'ş-şeytânu' (4. kelime; ölçüm rol fail)", "şeytanın işlerini süslü göstermesi ve galip gelinmeyeceğini söyleyip koruyuculuk vaat etmesi; iki topluluk karşılaşınca geri dönüp uzak olduğunu, görmediklerini gördüğünü ve Allah'tan korktuğunu söylemesi; Allah'ın cezasının çetinliği",
 "'lâ ğâlibe lekumu'l-yevme mine'n-nâsi ve innî cârun lekum' (söz içi, 7-15. kelime); 'innî berî'un minkum innî erâ mâ lâ terevne innî exâfu'llâhe' (söz içi, 23-33. kelime)",
 "T 'iz' kapsam dışı (1. kelime — geçmiş zaman zarfı, şart değil); söz açılır (7. kelime); söz kapanır (15. kelime, ayet içi); şart → cevap (ayet içi; T 'lemmâ' 16. kelime: 'terâ'ati' / 'nekese' (19. kelime)); söz açılır (23. kelime); konuşan 1S (ayet içi, 'erâ' 27. kelime); söz kapanır (33. kelime, ayet içi); toplam farkı (şahıs toplamları 1: 6 · 2: 5 · 3: 8 — ölçüm baskın 1; kelime başına 1: 6 · 2: 4 · 3: 8); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi yasak → haber (ayetler arası)", k="K2 'l-yevme' (10. kelime).", b="B1 'n-nâsi' (12. kelime).")
D[49] = blok(49, TR49,
 "'iz' + IMPF 3MS I. bab + belirli çoğul etken ortaç 'munâfiq' + 've' + 'ellezî' + 'fî' + çoğul 'qalb' + 3MP + nekre 'marad' + PERF 3MS I. bab + 'hâ' + 'zâ' + 'dîn' + 3MP + 've' + 'men' + IMPF 3MS V. bab + ''alâ' + özel ad 'allâh' + 'fe' + 'inne' + özel ad 'allâh' + nekre ''azîz' + nekre 'hakîm'",
 "ölçüm edim şart, kip COND 1; 3MP 2 · 3MS 3; bab I. bab ×2 · V. bab ×1",
 "Ölçüm COND 1: 've men' (11. kelime); ölçüm biçim DIKKAT; 'iz' (1.) T; 've'llezîne' (4.) kelimesindeki 've' CONJ ve 'llezîne' REL; 'fî' (5.) P; 'hâ'ulâ'i' (9.) kelimesindeki 'hâ' ATT ve 'ulâ'i' DEM; 've men' (11.) kelimesindeki 've' REM; ''ale' (13.) P; 'fe-inna' (15.) kelimesindeki 'fe' RSLT ve 'inna' ACC (okuma). ",
 "Allah lafzı 14. ve 16. sırada (ölçüm allah z=1,69); Rab yok; " + ES49 + " Aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak allah, z=1,69); n=18 (n z=0,59); ölçüm '{{biçim DIKKAT}}' — satır aynen; ölçüm '{{fâsıla " + _F[1] + " → م, N sınıfı}}' — satır aynen (8:48 ب → 8:49 م); ölçüm '{{simetri \\[3, 9, 13, 1\\]}}' — satır aynen; ölçüm '{{harf 75 → harf3 73, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 3}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhi' 14. / 'llâhe' 16. kelime) (okuma). ",
 cumle(say('say 8:49 1-18', TR49, True), say('say 8:49 1-7', "iz yeqûlu'l-munâfiqûne ve'llezîne fî qulûbihim maradun", True), say('say 8:49 1-7 --on', "iz yeqûlu'l-munâfiqûne ve'llezîne fî qulûbihim maradun", True), say('dizi 8 49 1 7', "iz qâle munâfiq ellezî fî qalb marad"), say('say 8:49 3-7', "l-munâfiqûne ve'llezîne fî qulûbihim maradun", True), say('dizi 8 49 3 7', "munâfiq ellezî fî qalb marad"), say('say 8:49 8-10', "ğarra hâ'ulâ'i dînuhum", True))
 + ' ' + cumle(say('say 8:49 11-14', "ve men yetevekkel 'ale'llâhi", True), say('dizi 8 49 11 14', "men tevekkel 'alâ allâh"), say('say 8:49 12-14', "yetevekkel 'ale'llâhi", True), say('dizi 8 49 12 14', "tevekkel 'alâ allâh"), say('say 8:49 15-18', "fe-inna'llâhe 'azîzun hakîm", True), say('dizi 8 49 15 18', "inne allâh 'azîz hakîm"), say('say 8:49 16-18', "llâhe 'azîzun hakîm", True), say('dizi 8 49 16 18', "allâh 'azîz hakîm")),
 "Ölçüm xref 33:12 (emsal olarak basıldı), 33:60 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıpları: 'allâh 'azîz hakîm' süzgeç GEÇER, 'tevekkel 'alâ allâh' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'iz' + IMPF + belirli + 've' + 'ellezî' + 'fî' + izafet + nekre + PERF + 'zâ' + izafet + 've' + 'men' + IMPF + ''alâ' + lafız + 'fe' + 'inne' + lafız + nekre + nekre",
 "şart; COND ('ve men' 11. kelime)", "33:12, 33:60 eşi; أله ×2", "3MP 2 · 3MS 3, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "münafıkların ve kalplerinde hastalık olanların iman edenleri dinlerinin aldattığını söylemesi; Allah'a dayananın, Allah güçlü ve hikmet sahibi olduğu için, karşılığı", "'ğarra hâ'ulâ'i dînuhum' (söz içi, 8-10. kelime)",
 "T 'iz' kapsam dışı (1. kelime — geçmiş zaman zarfı, şart değil); söz açılır (8. kelime); söz kapanır (10. kelime, ayet içi); şart → cevap (ayet içi; COND 'men' 11. kelime: 'yetevekkel' / 'fe-inna' (15. kelime)); şahıs geçişi 1 → 3 (ayetler arası); edim geçişi haber → şart (ayetler arası)", b="B3 'qulûbihim' (6. kelime).")
out = ['# ── blok 8:48-49 (2026-12-03) ──', 'MEAL17 = {']
for n in range(48, 50):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M17 = {']
for n in range(48, 50):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL17); M.update(M17)']
open('/home/claude/yamalar/metin_8_48_49.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
