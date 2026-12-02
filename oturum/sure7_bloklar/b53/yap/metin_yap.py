# sûre 7 blok 53 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b53/say2.txt'
os.environ['OLC'] = '/home/claude/b53/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b53')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Affı tut; Kur\'an okununca; Rabbini an' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t

_AK2 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[1]).group(0))
_AK3 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[2]).group(0))

def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[199] = ("muhatap 2MS (adsız; 'xuzi', 've'mur', 've a'rid' — 1., 3. ve 5. kelime)")
T[200] = ("'yenzeğanneke' 3MS (fiil uyumu; 2. kelime — fail 5. kelime); muhatap 2MS eki (adsız; 'yenzeğanneke' — 2. kelime); muhatap 2MS (adsız; 'fe'ste'iz' — 6. kelime); 'innehû' 3MS eki (adsız; gönderge 'llâhi' 7. kelime — 8. kelime)")
T[201] = ("'tteqav' 3MP (adsız; gönderge 'llezîne' 2. kelime, 3. kelime); 'messehum' 3MS (fiil uyumu; 5. kelime — fail 6. kelime); 'messehum' 3MP eki (adsız; gönderge 'llezîne' 2. kelime — 5. kelime); 'tezekkerû' 3MP (adsız; gönderge 'llezîne' 2. kelime, 9. kelime); 'hum' 3MP zamiri (adsız; gönderge 'llezîne' 2. kelime — 11. kelime)")
T[202] = ("'ixvânuhum' 3MP eki (adsız; tartışmalı; sayı uyumsuz; gönderge 7:201 8. kelime — 1. kelime); 'yemuddûnehum' 3MP (adsız; gönderge 'ixvânuhum' 1. kelime, 2. kelime); 'yemuddûnehum' 3MP eki (adsız; tartışmalı; gönderge 7:201 2. kelime — 2. kelime); 'yuqsirûn' 3MP (adsız; gönderge 'ixvânuhum' 1. kelime, 7. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 198
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[199] = blok(199, "xuzi'l-'afve ve'mur bi'l-'urfi ve a'rid 'ani'l-câhilîn",
 "IMPV 2MS I. bab + belirli ''afv' + 've' + IMPV 2MS I. bab + 'bi' + belirli ''urf' + 've' + IMPV 2MS IV. bab + ''an' + belirli çoğul etken ortaç 'câhil'",
 "ölçüm edim emir, kip IMPV 3; 2MS 3; bab I. bab ×2 · IV. bab ×1",
 "Ölçüm IMPV 3: 'xuzi' (1. kelime), 've'mur' (3. kelime), 've a'rid' (5. kelime); 've'mur' (3.) ve 've a'rid' (5.) kelimelerindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=7 (n z=-0,58); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:198 ن → 7:199 ن); ölçüm '{{harf 31 → harf3 31, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:199 1-7', "xuzi'l-'afve ve'mur bi'l-'urfi ve a'rid 'ani'l-câhilîn", True), say('say 7:199 1-2', "xuzi'l-'afve", True), say('say 7:199 3-4', "ve'mur bi'l-'urfi", True), say('say 7:199 5-7', "ve a'rid 'ani'l-câhilîn", True), say('say 7:199 5-6', "ve a'rid 'ani", True), say('dizi 7 199 5 6', "a'rada 'an")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "IMPV + belirli + 've' + IMPV + 'bi' + belirli + 've' + IMPV + ''an' + belirli", "emir; IMPV ('xuzi' 1., 've'mur' 3., 've a'rid' 5. kelime)", "15:94 eşi", "2MS 3, sahset ['2'], iltifât 0",
 "aktör yok (ölçüm)", "affı tutma, iyiliği emretme ve cahillerden yüz çevirme buyruğu", "—",
 "bölüm açılışı; muhatap 2MS (ayet içi, 'xuzi' 1. kelime); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi şart → emir (ayetler arası)")
D[200] = blok(200, "ve immâ yenzeğanneke mine'ş-şeytâni nezğun fe'ste'iz bi'llâhi innehû semî'un 'alîm",
 "'ve' + 'in' + 'mâ' + IMPF 3MS I. bab + 'n' + 2MS + 'min' + belirli özel ad 'şeytân' + nekre 'nezğ' + 'fe' + IMPV 2MS X. bab + 'bi' + özel ad 'allâh' + 'inne' + 3MS + nekre 'semî'' + nekre (morph ADJ, semî' sıfatı) ''alîm'",
 "ölçüm edim emir, şart, kip COND 1 · EMPH 1 · IMPV 1; 2MS 2 · 3MS 2; bab I. bab ×1 · X. bab ×1",
 "Ölçüm COND 1: 've immâ' (1. kelime; 'in'); EMPH 1: 'yenzeğanneke' (2. kelime; 'n'); IMPV 1: 'fe'ste'iz' (6. kelime); 've immâ' (1.) kelimesindeki 've' REM ve 'mâ' SUP; 'fe'ste'iz' (6.) kelimesindeki 'fe' RSLT; 'innehû' (8.) ACC (okuma). ",
 "Allah lafzı 7. sırada (ölçüm allah z=1,47); Rab yok; ölçüm '{{esmâ سَمِيع 9. sırada, SON konum, MÜHÜR \\| عَلِيم 10. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'ilahi' — 'innehû semî'un 'alîm', kural ''inne/enne' haberi → ilahi' (zamirin göndergesi lafız) ve ''alîm' için kural ''inne/enne' haberi → ilahi' (morph ADJ ile 'semî'' sıfatı) (okuma); ölçüm '{{" + _AK2 + "}}' — satır aynen. Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[1] + " → م, N sınıfı}}' — satır aynen (7:199 ن → 7:200 م); ölçüm '{{harf 46 → harf3 43, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) نزغ ×2 ('yenzeğanneke' 2. / 'nezğun' 5. kelime) (okuma). ",
 cumle(say('say 7:200 1-10', "ve immâ yenzeğanneke mine'ş-şeytâni nezğun fe'ste'iz bi'llâhi innehû semî'un 'alîm", True), say('say 7:200 1-5', "ve immâ yenzeğanneke mine'ş-şeytâni nezğun", True), say('say 7:200 3-4', "mine'ş-şeytâni", True), say('say 7:200 1-8', "ve immâ yenzeğanneke mine'ş-şeytâni nezğun fe'ste'iz bi'llâhi innehû", True), say('dizi 7 200 2 8', "nezeğa min şeytân nezğ ste'iz allâh inne"))
 + ' ' + cumle(say('say 7:200 6-7', "fe'ste'iz bi'llâhi", True), say('say 7:200 6-8', "fe'ste'iz bi'llâhi innehû", True), say('dizi 7 200 6 8', "ste'iz allâh inne"), say('say 7:200 8-10', "innehû semî'un 'alîm", True)),
 "Ölçüm xref 41:36 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'in' + 'mâ' + IMPF + 'n' + 'min' + belirli + nekre + 'fe' + IMPV + 'bi' + lafız + 'inne' + nekre + nekre", "emir, şart; COND ('in' 1. kelime), EMPH ('n' 2. kelime), IMPV ('fe'ste'iz' 6. kelime)", "41:36 eşi; نزغ ×2", "2MS 2 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör adlı şeytan (4. kelime; ölçüm rol mecrur)", "şeytandan gelen dürtüye karşı Allah'a sığınma buyruğu; Allah'ın işiten ve bilen oluşu", "—",
 "muhatap 2MS (ayet içi, 'yenzeğanneke' 2. kelime); şart → cevap (ayet içi; COND 'in' 1. kelime: 'yenzeğanneke' / 'fe'ste'iz' (6. kelime)); şahıs sayısında beraberlik (2MS 2 · 3. şahıs 2 — ölçüm baskın 3); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir → emir, şart (ayetler arası)", b="B3 'semî'un' (9. kelime).")
D[201] = blok(201, "inne'llezîne'tteqav izâ messehum tâ'ifun mine'ş-şeytâni tezekkerû fe-izâ hum mubsirûn",
 "'inne' + 'ellezî' + PERF 3MP VIII. bab + 3MP + 'izâ' + PERF 3MS I. bab + 3MP + nekre etken ortaç 'tâ'if' + 'min' + belirli özel ad 'şeytân' + PERF 3MP V. bab + 3MP + 'fe' + 'izâ' + 3MP + çoğul etken ortaç 'mubsir'",
 "ölçüm edim haber, kip yok; 3MP 6 · 3MS 1; bab I. bab ×1 · V. bab ×1 · VIII. bab ×1",
 "Ölçüm kip yok; 'inne' (1.) ACC; 'llezîne' (2.) REL; 'izâ' (4.) T; 'fe-izâ' (10.) kelimesindeki 'fe' REM ve 'izâ' SUR (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK3 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=12 (n z=-0,04); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (7:200 م → 7:201 ن); ölçüm '{{simetri \\[3, 1, 10, 1\\]}}' — satır aynen; ölçüm '{{harf 51 → harf3 48, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:201 1-12', "inne'llezîne'tteqav izâ messehum tâ'ifun mine'ş-şeytâni tezekkerû fe-izâ hum mubsirûn", True), say('say 7:201 1-3', "inne'llezîne'tteqav", True), say('say 7:201 4-8', "izâ messehum tâ'ifun mine'ş-şeytâni", True), say('say 7:201 7-8', "mine'ş-şeytâni", True), say('say 7:201 10-12', "fe-izâ hum mubsirûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'inne' + 'ellezî' + PERF + 'izâ' + PERF + nekre + 'min' + belirli + PERF + 'fe' + 'izâ' + zamir + etken ortaç", "haber; kip yok", "41:36 eşi", "3MP 6 · 3MS 1, sahset ['3'], iltifât 0",
 "aktör adlı şeytan (8. kelime; ölçüm rol mecrur)", "sakınanların şeytandan gelen dokunuşta hatırlayıp bir anda görür oluşu", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi emir, şart → haber (ayetler arası)", b="B3 'mubsirûn' (12. kelime).")
D[202] = blok(202, "ve ixvânuhum yemuddûnehum fi'l-ğayyi summe lâ yuqsirûn",
 "'ve' + çoğul 'ax' + 3MP + IMPF 3MP I. bab + 3MP + 3MP + 'fî' + belirli 'ğayy' + 'summe' + 'lâ' + IMPF 3MP IV. bab + 3MP",
 "ölçüm edim haber, kip NEG 1; 3MP 6; bab I. bab ×1 · IV. bab ×1",
 "Ölçüm NEG 1: 'lâ' (6. kelime); 've ixvânuhum' (1.) kelimesindeki 've' REM; 'summe' (5.) CONJ (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=7 (n z=-0,58); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (7:201 ن → 7:202 ن); ölçüm '{{harf 30 → harf3 30, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:202 1-7', "ve ixvânuhum yemuddûnehum fi'l-ğayyi summe lâ yuqsirûn", True), say('say 7:202 1-4', "ve ixvânuhum yemuddûnehum fi'l-ğayyi", True), say('say 7:202 5-7', "summe lâ yuqsirûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + izafet + IMPF + 'fî' + belirli + 'summe' + 'lâ' + IMPF", "haber; NEG ('lâ' 6. kelime)", "—", "3MP 6, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "kardeşlerinin onları azgınlık içinde desteklemesi ve geri durmayışları", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
out = ['# ── blok 7:199-202 (2026-12-02) ──', 'MEAL53 = {']
for n in range(199, 203):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M53 = {']
for n in range(199, 203):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL53); M.update(M53)']
open('/home/claude/yamalar/metin_7_199_202.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
