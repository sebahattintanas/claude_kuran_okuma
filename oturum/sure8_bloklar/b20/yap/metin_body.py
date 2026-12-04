# sûre 8 blok 20 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b20/say2.txt'
os.environ['OLC'] = '/home/claude/b20/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b20')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Ahdi bozanlar; kuvvet hazırlığı; barışa yönelme' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

T = {}
T[55] = ("'keferû' 3MP (adsız; gönderge 'llezîne' 6. kelime — 7. kelime); 'yu'minûn' 3MP (adsız; gönderge 'fe-hum' 8. kelime — 10. kelime); 'fe-hum' 3MP zamiri (adsız; gönderge 'llezîne' 6. kelime — 8. kelime)")
T[56] = ("muhatap 2MS (adsız; ''âhedte' — 2. kelime); 'yenqudûne' 3MP (adsız; gönderge 'ellezîne' 1. kelime — 5. kelime); 'yetteqûn' 3MP (adsız; gönderge 've hum' 10. kelime — 12. kelime); 'minhum' 3MP eki (adsız; gönderge 8:55 6. kelime — 3. kelime); ''ahdehum' 3MP eki (adsız; gönderge 'ellezîne' 1. kelime — 6. kelime); 've hum' 3MP zamiri (adsız; gönderge 'ellezîne' 1. kelime — 10. kelime)")
T[57] = ("muhatap 2MS (adsız; 'tesqafennehum', 'fe-şerrid' — 2. ve 5. kelime); 'yezzekkerûn' 3MP (adsız; gönderge 'men' 7. kelime — 10. kelime); 'tesqafennehum' 3MP eki (adsız; gönderge 8:56 1. kelime — 2. kelime); 'bihim' 3MP zamiri (adsız; gönderge 8:56 1. kelime — 6. kelime); 'xalfehum' 3MP eki (adsız; gönderge 8:56 1. kelime — 8. kelime); 'le'allehum' 3MP eki (adsız; gönderge 'men' 7. kelime — 9. kelime)")
T[58] = ("muhatap 2MS (adsız; 'texâfenne', 'fe'nbiz' — 2. ve 6. kelime); 'yuhibbu' 3MS (adsız; gönderge 'llâhe' 11. kelime — 13. kelime); 'ileyhim' 3MP eki (adsız; gönderge 'qavmin' 4. kelime — 7. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 54
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

_HP = _esc(re.search(r'HAPAKS: .*? — hapaks z=3,28', _OL[2]).group(0)).replace('?', '\\?')
TR55 = "inne şerra'd-devâbbi 'inda'llâhi'llezîne keferû fe-hum lâ yu'minûn"
TR56 = "ellezîne 'âhedte minhum summe yenqudûne 'ahdehum fî kulli merratin ve hum lâ yetteqûn"
TR57 = "fe-immâ tesqafennehum fi'l-harbi fe-şerrid bihim men xalfehum le'allehum yezzekkerûn"
TR58 = "ve immâ texâfenne min qavmin xiyâneten fe'nbiz ileyhim 'alâ sevâ'in inna'llâhe lâ yuhibbu'l-xâ'inîn"
ESY = "esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
D = {}
D[55] = blok(55, TR55,
 "'inne' + 'şerr' + belirli çoğul 'dâbbe' + ''ind' + özel ad 'allâh' + 'ellezî' + PERF 3MP I. bab + 3MP + 'fe' + 3MP + 'lâ' + IMPF 3MP IV. bab + 3MP",
 "ölçüm edim haber, kip NEG 1; 3MP 5; bab I. bab ×1 · IV. bab ×1",
 "Ölçüm NEG 1: 'lâ' (9. kelime); 'inne' (1.) ACC; ''inda'llâhi'llezîne' içindeki ''ind' (4.) LOC; 'llezîne' (6.) REL; 'fe-hum' (8.) kelimesindeki 'fe' CONJ (okuma). ",
 "Allah lafzı 5. sırada (ölçüm allah z=1,47); Rab yok; " + ESY + "Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:54 ن → 8:55 ن); ölçüm '{{harf 39 → harf3 38, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 4}}' — satır aynen.",
 "",
 cumle(say('say 8:55 1-10', TR55, True), say('say 8:55 1-7', "inne şerra'd-devâbbi 'inda'llâhi'llezîne keferû", True), say('say 8:55 1-5', "inne şerra'd-devâbbi 'inda'llâhi", True), say('dizi 8 55 1 5', "inne şerr dâbbe 'ind allâh"), say('say 8:55 4-5', "'inda'llâhi", True), say('dizi 8 55 4 5', "'ind allâh"))
 + ' ' + cumle(say('say 8:55 8-10', "fe-hum lâ yu'minûn", True), say('dizi 8 55 8 10', "_ lâ âmene"), say('say 8:55 9-10', "lâ yu'minûn", True), say('say 8:55 9-10 --on', "lâ yu'minûn", True), say('dizi 8 55 9 10', "lâ âmene")),
 "Ölçüm xref 4:46 (emsal olarak basıldı), 4:155 (emsal olarak basıldı), 41:52 (emsal olarak basıldı), 46:10 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: '_ şerr dâbbe 'ind allâh' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'inne' + izafet + belirli + izafet + lafız + 'ellezî' + PERF + 'fe' + zamir + 'lâ' + IMPF",
 "haber; NEG ('lâ' 9. kelime)", "4:46, 4:155, 41:52, 46:10 eşi", "3MP 5, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah katında canlıların en kötüsünün inkâr edenler oluşu; onların inanmayışı", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası); bölüm açılışı", b="B1 'devâbbi' (3. kelime).")
D[56] = blok(56, TR56,
 "'ellezî' + PERF 2MS III. bab + 2MS + 'min' + 3MP + 'summe' + IMPF 3MP I. bab + 3MP + ''ahd' + 3MP + 'fî' + 'kull' + nekre 'merra' + 've' + 3MP + 'lâ' + IMPF 3MP VIII. bab + 3MP",
 "ölçüm edim haber, kip NEG 1; 2MS 2 · 3MP 7; bab I. bab ×1 · III. bab ×1 · VIII. bab ×1",
 "Ölçüm NEG 1: 'lâ' (11. kelime); 'ellezîne' (1.) REL; 'minhum' (3.) kelimesindeki 'min' P; 'summe' (4.) CONJ; 'fî' (7.) P; 've hum' (10.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; " + ESY + "Ölçüm '{{yıldız yok}}' — satır aynen; n=12 (n z=-0,04); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:55 ن → 8:56 ن); ölçüm '{{simetri \\[3, 3, 10, 1\\]}}' — satır aynen; ölçüm '{{harf 44 → harf3 43, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) عهد ×2 (''âhedte' 2. / ''ahdehum' 6. kelime) (okuma). ",
 cumle(say('say 8:56 1-12', TR56, True), say('say 8:56 1-9', "ellezîne 'âhedte minhum summe yenqudûne 'ahdehum fî kulli merratin", True), say('say 8:56 7-9', "fî kulli merratin", True), say('say 8:56 10-12', "ve hum lâ yetteqûn", True), say('dizi 8 56 10 12', "_ lâ ittaqâ")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ellezî' + PERF + 'min' + 'summe' + IMPF + izafet + 'fî' + 'kull' + nekre + 've' + zamir + 'lâ' + IMPF",
 "haber; NEG ('lâ' 11. kelime)", "عهد ×2", "2MS 2 · 3MP 7, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "antlaşma yapılıp her defasında ahitlerini bozanlar; onların sakınmayışı", "—",
 "muhatap 2MS (ayet içi, ''âhedte' 2. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[57] = blok(57, TR57,
 "'fe' + 'in' + 'mâ' + IMPF 2MS I. bab + 'n' + 3MP + 'fî' + belirli 'harb' + 'fe' + IMPV 2MS II. bab + 'bi' + 3MP + 'men' + 'xalf' + 3MP + 'le'alle' + 3MP + IMPF 3MP V. bab + 3MP",
 "ölçüm edim emir, şart, kip COND 1 · EMPH 1 · IMPV 1; 2MS 2 · 3MP 6; bab I. bab ×1 · II. bab ×1 · V. bab ×1",
 "Ölçüm COND 1: 'fe-immâ' (1. kelime); EMPH 1: 'tesqafennehum' (2. kelime); IMPV 1: 'fe-şerrid' (5. kelime); 'fe-immâ' (1.) kelimesindeki 'fe' REM ve 'mâ' SUP; 'fi'l-harbi' içindeki 'fî' (3.) P; 'fe-şerrid' (5.) kelimesindeki 'fe' RSLT; 'bihim' (6.) kelimesindeki 'bi' P; 'men' (7.) REL; 'le'allehum' (9.) ACC (okuma). ",
 "Lafız yok, Rab yok; " + ESY + "Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=3,28); n=10 (n z=-0,26); ölçüm '{{HAPAKS: شرد \\*\\(\\?\\?\\?\\)\\* — hapaks z=3,28}}' — satır aynen ('fe-şerrid' 5. kelime; kök bu blokta tabloya eklendi); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (8:56 ن → 8:57 ن); ölçüm '{{simetri \\[3, 1, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 43 → harf3 43, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:57 1-10', TR57, True), say('say 8:57 1-4', "fe-immâ tesqafennehum fi'l-harbi", True), say('say 8:57 5-8', "fe-şerrid bihim men xalfehum", True), say('say 8:57 9-10', "le'allehum yezzekkerûn", True), say('dizi 8 57 9 10', "le'alle tezekkera")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + 'in' + 'mâ' + IMPF + 'fî' + belirli + 'fe' + IMPV + 'bi' + zamir + 'men' + izafet + 'le'alle' + IMPF",
 "emir, şart; COND ('fe-immâ' 1. kelime), EMPH ('tesqafennehum' 2. kelime), IMPV ('fe-şerrid' 5. kelime)", "—", "2MS 2 · 3MP 6, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "savaşta ele geçirilenlerle arkalarındakilerin dağıtılması buyruğu; ibret alma umudu", "—",
 "şart → cevap (ayet içi; COND 'in' 1. kelime: 'tesqafennehum' / 'fe-şerrid' (5. kelime)); muhatap 2MS (ayet içi, 'tesqafennehum' 2. kelime); şahıs geçişi yok (ayetler arası); edim geçişi haber → emir, şart (ayetler arası)")
D[58] = blok(58, TR58,
 "'ve' + 'in' + 'mâ' + IMPF 2MS I. bab + 'n' + 'min' + nekre 'qavm' + nekre 'xiyâne' + 'fe' + IMPV 2MS I. bab + 'ilâ' + 3MP + ''alâ' + nekre 'sevâ'' + 'inne' + özel ad 'allâh' + 'lâ' + IMPF 3MS IV. bab + belirli çoğul etken ortaç 'xâ'in'",
 "ölçüm edim emir, şart, kip COND 1 · EMPH 1 · IMPV 1 · NEG 1; 2MS 2 · 3MP 1 · 3MS 1; bab I. bab ×2 · IV. bab ×1",
 "Ölçüm COND 1: 'immâ' (1. kelime); EMPH 1: 'texâfenne' (2. kelime); IMPV 1: 'fe'nbiz' (6. kelime); NEG 1: 'lâ' (12. kelime); 've immâ' (1.) kelimesindeki 've' REM ve 'mâ' SUP; 'min' (3.) P; 'fe'nbiz' (6.) kelimesindeki 'fe' RSLT; 'ileyhim' (7.) kelimesindeki 'ilâ' P; ''alâ' (8.) P; 'inna' (10.) ACC (okuma). ",
 "Allah lafzı 11. sırada (ölçüm allah z=0,90); Rab yok; " + ESY + "Ölçüm '{{yıldız yok}}' — satır aynen; n=14 (n z=0,17); ölçüm '{{fâsıla " + _F[3] + " → ن, N sınıfı}}' — satır aynen (8:57 ن → 8:58 ن); ölçüm '{{simetri \\[3, 1, 8, 1\\]}}' — satır aynen; ölçüm '{{harf 58 → harf3 55, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) خون ×2 ('xiyâneten' 5. / 'l-xâ'inîn' 14. kelime) (okuma). ",
 cumle(say('say 8:58 1-14', TR58, True), say('say 8:58 1-5', "ve immâ texâfenne min qavmin xiyâneten", True), say('say 8:58 6-9', "fe'nbiz ileyhim 'alâ sevâ'in", True), say('say 8:58 10-14', "inna'llâhe lâ yuhibbu'l-xâ'inîn", True), say('say 8:58 10-12', "inna'llâhe lâ", True), say('dizi 8 58 10 12', "inne allâh lâ"), say('dizi 8 58 10 14', "inne allâh lâ ehbeb xâ'in")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'in' + 'mâ' + IMPF + 'min' + nekre + nekre + 'fe' + IMPV + 'ilâ' + ''alâ' + nekre + 'inne' + lafız + 'lâ' + IMPF + belirli",
 "emir, şart; COND ('immâ' 1. kelime), EMPH ('texâfenne' 2. kelime), IMPV ('fe'nbiz' 6. kelime), NEG ('lâ' 12. kelime)", "46:10 eşi; خون ×2", "2MS 2 · 3MP 1 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "bir kavimden hıyanet korkulursa antlaşmanın eşit biçimde atılması buyruğu; Allah'ın hainleri sevmeyişi", "—",
 "şart → cevap (ayet içi; COND 'in' 1. kelime: 'texâfenne' / 'fe'nbiz' (6. kelime)); muhatap 2MS (ayet içi, 'texâfenne' 2. kelime); beraberlik (şahıs toplamları 2: 2 · 3: 2 — ölçüm baskın 2); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi emir, şart → emir, şart (ayetler arası)")
out = ['# ── blok 8:55-58 (2026-12-03) ──', 'MEAL20 = {']
for n in range(55, 59):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M20 = {']
for n in range(55, 59):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL20); M.update(M20)']
open('/home/claude/yamalar/metin_8_55_58.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
