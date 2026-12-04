# sûre 8 blok 27 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b27/say2.txt'
os.environ['OLC'] = '/home/claude/b27/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b27')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Hicret, cihad ve velâyet' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

T = {}
T[74] = ("'âmenû', 've hâcerû', 've câhedû' 3MP (adsız; gönderge 've'llezîne' 1. kelime — 2., 3. ve 4. kelime); 'âvev', 've nasarû' 3MP (adsız; gönderge 've'llezîne' 8. kelime — 9. ve 10. kelime); 'humu', 'lehum' 3MP zamiri (adsız; gönderge 'ulâ'ike' 11. kelime — 12. ve 15. kelime)")
T[75] = ("'âmenû', 've hâcerû', 've câhedû' 3MP (adsız; gönderge 've'llezîne' 1. kelime — 2., 5. ve 6. kelime); 'ba'duhum' 3MP eki (adsız; gönderge 've ulû' 10. kelime — 12. kelime); muhatap 2MP eki (adsız; 'ma'akum', 'minkum' — 7. ve 9. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 73
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

TR74 = "ve'llezîne âmenû ve hâcerû ve câhedû fî sebîli'llâhi ve'llezîne âvev ve nasarû ulâ'ike humu'l-mu'minûne haqqan lehum mağfiretun ve rizqun kerîm"
TR75 = "ve'llezîne âmenû min ba'du ve hâcerû ve câhedû ma'akum fe-ulâ'ike minkum ve ulû'l-erhâmi ba'duhum evlâ bi-ba'din fî kitâbi'llâhi inna'llâhe bi-kulli şey'in 'alîm"
D = {}
D[74] = blok(74, TR74,
 "'ve' + 'ellezî' + PERF 3MP IV. bab + 3MP + 've' + PERF 3MP III. bab + 3MP + 've' + PERF 3MP III. bab + 3MP + 'fî' + 'sebîl' + özel ad 'allâh' + 've' + 'ellezî' + PERF 3MP IV. bab + 3MP + 've' + PERF 3MP I. bab + 3MP + 'zâ' + 3MP + belirli çoğul etken ortaç 'mu'min' + nekre 'haqq' + 'li' + 3MP + nekre 'mağfire' + 've' + nekre 'rizq' + nekre 'kerîm'",
 "ölçüm edim haber, kip yok; 3MP 12; bab I. bab ×1 · III. bab ×2 · IV. bab ×2",
 "Ölçüm kip yok; 've'llezîne' (1.) kelimesindeki 've' REM ve 'llezîne' REL; 've hâcerû' (3.), 've câhedû' (4.) kelimelerindeki 've' CONJ; 'fî' (5.) P; 've'llezîne' (8.) kelimesindeki 've' CONJ ve 'llezîne' REL; 've nasarû' (10.) kelimesindeki 've' CONJ; 'lehum' (15.) kelimesindeki 'li' P; 've rizqun' (17.) kelimesindeki 've' CONJ (okuma). ",
 "Allah lafzı 7. sırada (ölçüm allah z=0,58); Rab yok; ölçüm '{{esmâ مُؤْمِن 13\\. sırada, ORTA konum, MÜHÜRSÜZ \\| كَرِيم 18\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'ulâ'ike humu'l-mu'minûne', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenler); esma_el kaydı 'degil' — 've rizqun kerîm', kural 'esmâ adı esmâ dışı göndergeyle → degil' (rızkın sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=18 (n z=0,59); ölçüm '{{fâsıla " + _F[0] + " → م, N sınıfı}}' — satır aynen (8:73 ر → 8:74 م); ölçüm '{{harf 97 → harf3 86, isaret 11}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen; ölçüm '{{İÇ düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أمن ×2 ('âmenû' 2. / 'l-mu'minûne' 13. kelime) (okuma). ",
 cumle(say('say 8:74 1-18', TR74, True), say('say 8:74 1-7', "ve'llezîne âmenû ve hâcerû ve câhedû fî sebîli'llâhi", True), say('say 8:74 1-2', "ve'llezîne âmenû", True), say('say 8:74 2-4', "âmenû ve hâcerû ve câhedû", True), say('dizi 8 74 2 4', "âmene hâcera câhede"), say('say 8:74 3-4', "ve hâcerû ve câhedû", True), say('dizi 8 74 3 4', "hâcera câhede"), say('say 8:74 3-7', "ve hâcerû ve câhedû fî sebîli'llâhi", True), say('dizi 8 74 3 7', "hâcera câhede fî sebîl allâh"), say('say 8:74 5-7', "fî sebîli'llâhi", True), say('dizi 8 74 5 7', "fî sebîl allâh"))
 + ' ' + cumle(say('say 8:74 5-11', "fî sebîli'llâhi ve'llezîne âvev ve nasarû ulâ'ike", True), say('dizi 8 74 5 11', "fî sebîl allâh ellezî âvâ nasara zâ"), say('say 8:74 8-14', "ve'llezîne âvev ve nasarû ulâ'ike humu'l-mu'minûne haqqan", True), say('say 8:74 8-10', "ve'llezîne âvev ve nasarû", True), say('say 8:74 11-14', "ulâ'ike humu'l-mu'minûne haqqan", True), say('say 8:74 11-15', "ulâ'ike humu'l-mu'minûne haqqan lehum", True), say('dizi 8 74 11 15', "zâ _ mu'min haqq _"), say('say 8:74 15-18', "lehum mağfiretun ve rizqun kerîm", True), say('dizi 8 74 15 18', "_ mağfire rizq kerîm"), say('say 8:74 16-18', "mağfiretun ve rizqun kerîm", True), say('dizi 8 74 16 18', "mağfire rizq kerîm")),
 "Ölçüm xref 8:72 (basılmış), 9:20 (basılmış), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıpları: 'fî sebîl allâh _ âvâ nasara _' süzgeç GEÇER, '_ _ mu'min haqq _' süzgeç GEÇER, 'fî sebîl allâh' süzgeç GEÇER, 'mağfire rizq kerîm' süzgeç GEÇMEZ, 'âmene hâcera câhede' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'ellezî' + PERF + 've' + PERF + 've' + PERF + 'fî' + izafet + lafız + 've' + 'ellezî' + PERF + 've' + PERF + 'zâ' + zamir + belirli + nekre + 'li' + zamir + nekre + 've' + nekre + nekre",
 "haber; kip yok", "22:50 eşi; أمن ×2", "3MP 12, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "iman, hicret ve cihad edenlerle barındırıp yardım edenlerin gerçekten iman edenler oluşu; onlara bağışlanma ve değerli rızık", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi şart → haber (ayetler arası)")
D[75] = blok(75, TR75,
 "'ve' + 'ellezî' + PERF 3MP IV. bab + 3MP + 'min' + 'ba'd' + 've' + PERF 3MP III. bab + 3MP + 've' + PERF 3MP III. bab + 3MP + 'ma'a' + 2MP + 'fe' + 'zâ' + 'min' + 2MP + 've' + çoğul 'ulû' + belirli çoğul 'erhâm' + 'ba'd' + 3MP + 'evlâ' + 'bi' + nekre 'ba'd' + 'fî' + 'kitâb' + özel ad 'allâh' + 'inne' + özel ad 'allâh' + 'bi' + 'kull' + nekre 'şey'' + nekre ''alîm'",
 "ölçüm edim haber, kip yok; 2MP 2 · 3MP 7; bab III. bab ×2 · IV. bab ×1",
 "Ölçüm kip yok; 've'llezîne' (1.) kelimesindeki 've' REM ve 'llezîne' REL; 'min' (3.) P; 've hâcerû' (5.), 've câhedû' (6.) kelimelerindeki 've' CONJ; 'ma'akum' (7.) LOC; 'fe-ulâ'ike' (8.) kelimesindeki 'fe' SUP; 'minkum' (9.) kelimesindeki 'min' P; 've ulû' (10.) kelimesindeki 've' REM; 'bi-ba'din' (14.) kelimesindeki 'bi' P; 'fî' (15.) P; 'inna' (18.) ACC; 'bi-kulli' (20.) kelimesindeki 'bi' P (okuma). ",
 "Allah lafzı 17. ve 19. sırada (ölçüm allah z=1,29); Rab yok; ölçüm '{{esmâ عَلِيم 22\\. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu); esma_el kaydı 'ilahi' — 'inna'llâhe bi-kulli şey'in 'alîm', kural ''inne/enne' haberi → ilahi' (Allah) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=22 (n z=1,02); ölçüm '{{fâsıla " + _F[1] + " → م, N sınıfı}}' — satır aynen (8:74 م → 8:75 م); ölçüm '{{simetri \\[3, 1, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 106 → harf3 95, isaret 11}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhi' 17. / 'llâhe' 19. kelime); بعض ×2 ('ba'duhum' 12. / 'bi-ba'din' 14. kelime) (okuma). ",
 cumle(say('say 8:75 1-22', TR75, True), say('say 8:75 1-7', "ve'llezîne âmenû min ba'du ve hâcerû ve câhedû ma'akum", True), say('say 8:75 1-2', "ve'llezîne âmenû", True), say('say 8:75 5-6', "ve hâcerû ve câhedû", True), say('dizi 8 75 5 6', "hâcera câhede"), say('say 8:75 8-9', "fe-ulâ'ike minkum", True))
 + ' ' + cumle(say('say 8:75 10-17', "ve ulû'l-erhâmi ba'duhum evlâ bi-ba'din fî kitâbi'llâhi", True), say('dizi 8 75 10 17', "zû erhâm ba'd evlâ ba'd fî kitâb allâh"), say('say 8:75 10-11', "ve ulû'l-erhâmi", True), say('say 8:75 12-14', "ba'duhum evlâ bi-ba'din", True), say('say 8:75 15-17', "fî kitâbi'llâhi", True), say('say 8:75 17-19', "llâhi inna'llâhe", True), say('dizi 8 75 17 19', "allâh inne allâh"), say('say 8:75 18-22', "inna'llâhe bi-kulli şey'in 'alîm", True)),
 "Ölçüm xref 33:6 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı: 'allâh inne allâh' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'ellezî' + PERF + 'min' + izafet + 've' + PERF + 've' + PERF + izafet + 'fe' + 'zâ' + 'min' + 've' + çoğul + belirli + izafet + izafet + 'bi' + nekre + 'fî' + izafet + lafız + 'inne' + lafız + 'bi' + izafet + nekre + nekre",
 "haber; kip yok", "33:6 eşi; أله ×2, بعض ×2", "2MP 2 · 3MP 7, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "sonradan iman edip hicret eden ve birlikte cihad edenlerin muhataplardan sayılışı; akrabaların Allah'ın Kitabı'nda kimi kimine daha yakın oluşu; Allah'ın her şeyi bilmesi", "—",
 "muhatap 2MP (ayet içi, 'ma'akum' 7. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası); bölüm kapanışı; sûre kapanışı")
out = ['# ── blok 8:74-75 (2026-12-03) ──', 'MEAL27 = {']
for n in range(74, 76):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M27 = {']
for n in range(74, 76):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL27); M.update(M27)']
open('/home/claude/yamalar/metin_8_74_75.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
