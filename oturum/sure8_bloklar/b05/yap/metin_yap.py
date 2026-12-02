# sûre 8 blok 5 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b05/say2.txt'
os.environ['OLC'] = '/home/claude/b05/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b05')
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

_HP15 = _esc(re.search(r'HAPAKS: .*? — hapaks z=3,28', _OL[0]).group(0))
_HP16 = _esc(re.search(r'HAPAKS: .*? — hapaks z=3,28', _OL[1]).group(0))
_AK16 = _esc(re.search(r'aktör: adlı .*?rol fail\)', _OL[1]).group(0))
ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[15] = ("muhatap 2MP (adsız; 'laqîtumu', 'tuvellûhumu' — 5. ve 10. kelime); 'âmenû' 3MP (adsız; gönderge 'llezîne' 2. kelime — 3. kelime); 'keferû' 3MP (adsız; gönderge 'llezîne' 6. kelime — 7. kelime); 'tuvellûhumu' 3MP eki (adsız; gönderge 'llezîne' 6. kelime — 10. kelime)")
T[16] = ("'yuvellihim' 3MS (adsız; gönderge 'men' 1. kelime — 2. kelime); 'yuvellihim' 3MP eki (adsız; gönderge 8:15 6. kelime — 2. kelime); 'duburahû' 3MS eki (adsız; gönderge 'men' 1. kelime — 4. kelime); 'bâ'e' 3MS (adsız; gönderge 'men' 1. kelime — 13. kelime); 've me'vâhu' 3MS eki (adsız; gönderge 'men' 1. kelime — 17. kelime); 've bi'se'l-masîr' 3MS (fiil uyumu; 19. kelime — fail 20. kelime)")
T[17] = ("muhatap 2MP (adsız; 'taqtulûhum' — 2. kelime); 'taqtulûhum' 3MP eki (adsız; gönderge 8:15 6. kelime — 2. kelime); 'qatelehum' 3MS (adsız; gönderge 'llâhe' 4. kelime — 5. kelime); 'qatelehum' 3MP eki (adsız; gönderge 8:15 6. kelime — 5. kelime); muhatap 2MS (adsız; 'rameyte', 'rameyte' — 7. ve 9. kelime); 'ramâ' 3MS (adsız; gönderge 'llâhe' 11. kelime — 12. kelime); 've li-yubliye' 3MS (adsız; gönderge 'llâhe' 11. kelime — 13. kelime); 'minhu' 3MS eki (adsız; gönderge 'llâhe' 11. kelime — 15. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 14
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[15] = blok(15, "yâ eyyuhe'llezîne âmenû izâ laqîtumu'llezîne keferû zahfen fe-lâ tuvellûhumu'l-edbâr",
 "'yâ' + 'eyy' + 'ellezî' + PERF 3MP IV. bab + 3MP + 'izâ' + PERF 2MP I. bab + 2MP + 'ellezî' + PERF 3MP I. bab + 3MP + nekre 'zahf' + 'fe' + 'lâ' + IMPF 2MP II. bab + 2MP + 3MP + belirli çoğul 'dubur'",
 "ölçüm edim yasak, nida, kip PRO 1 · VOC 1; 2MP 4 · 3MP 5; bab I. bab ×2 · II. bab ×1 · IV. bab ×1",
 "Ölçüm PRO 1: 'fe-lâ' (9. kelime); VOC 1: 'yâ eyyuhe' (1. kelime); ölçüm biçim DIKKAT + NEHY; 'llezîne' (2.) ve 'llezîne' (6.) REL; 'izâ' (4.) T; 'fe-lâ' (9.) kelimesindeki 'fe' RSLT (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=3,28); n=11 (n z=-0,15); ölçüm '{{" + _HP15 + "}}' — satır aynen ('zahfen' 8. kelime; kök bu blokta tabloya eklendi); ölçüm '{{fâsıla " + _F[0] + " → ر, R sınıfı}}' — satır aynen (8:14 ر → 8:15 ر); ölçüm '{{harf 57 → harf3 54, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:15 1-11', "yâ eyyuhe'llezîne âmenû izâ laqîtumu'llezîne keferû zahfen fe-lâ tuvellûhumu'l-edbâr", True), say('say 8:15 1-3', "yâ eyyuhe'llezîne âmenû", True), say('dizi 8 15 1 3', "eyy ellezî âmene"), say('say 8:15 1-5', "yâ eyyuhe'llezîne âmenû izâ laqîtumu", True), say('dizi 8 15 1 5', "eyy ellezî âmene izâ laqu"))
 + ' ' + cumle(say('say 8:15 4-8', "izâ laqîtumu'llezîne keferû zahfen", True), say('say 8:15 9-11', "fe-lâ tuvellûhumu'l-edbâr", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıpları: 'eyy _ âmene _ laqu' süzgeç GEÇER, 'eyy _ âmene' süzgeç GEÇER.", "ayet içi: 'âmenû' / 'keferû' — ayetler arası: yok",
 "'yâ' + 'eyy' + 'ellezî' + PERF + 'izâ' + PERF + 'ellezî' + PERF + nekre + 'fe' + 'lâ' + IMPF + belirli", "yasak, nida; PRO ('fe-lâ' 9. kelime), VOC ('yâ eyyuhe' 1. kelime)", "—", "2MP 4 · 3MP 5, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "iman edenlere toplu ilerleyen inkârcılarla karşılaşınca arka dönme yasağı", "—",
 "nidâ (1. kelime); şart → cevap (ayet içi; T 'izâ' 4. kelime: 'laqîtumu' / 'fe-lâ tuvellûhumu' (9. kelime)); muhatap 2MP (ayet içi, 'laqîtumu' 5. kelime); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir → yasak, nida (ayetler arası); bölüm açılışı")
D[16] = blok(16, "ve men yuvellihim yevme'izin duburahû illâ mutaharrifen li-qitâlin ev mutehayyizen ilâ fi'etin fe-qad bâ'e bi-ğadabin mina'llâhi ve me'vâhu cehennemu ve bi'se'l-masîr",
 "'ve' + 'men' + IMPF 3MS II. bab + 3MP + 'yevm' + 'iz' + 'dubur' + 3MS + 'illâ' + nekre etken ortaç 'mutaharrif' + 'li' + nekre 'qitâl' + 'ev' + nekre etken ortaç 'mutehayyiz' + 'ilâ' + nekre 'fi'e' + 'fe' + 'qad' + PERF 3MS I. bab + 'bi' + nekre 'ğadab' + 'min' + özel ad 'allâh' + 've' + 'me'vâ' + 3MS + özel ad 'cehennem' + 've' + PERF 3MS I. bab + belirli 'masîr'",
 "ölçüm edim şart, kip CERT 1 · COND 1 · RES 1; 3MP 1 · 3MS 5; bab I. bab ×2 · II. bab ×1",
 "Ölçüm CERT 1: 'fe-qad' (12. kelime); COND 1: 've men' (1. kelime); RES 1: 'illâ' (5. kelime); ölçüm biçim HASR; 've men' (1.) kelimesindeki 've' REM; 'yevme'izin' (3.) kelimesindeki 'yevm' ve 'iz' T; 'ev' (8.) CONJ; 'fe-qad' (12.) kelimesindeki 'fe' RSLT; 've me'vâhu' (17.) ve 've bi'se'l-masîr' (19.) kelimelerindeki 've' REM (okuma). ",
 "Allah lafzı 16. sırada (ölçüm allah z=0,47); Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK16 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=3,28); n=20 (n z=0,81); ölçüm '{{" + _HP16 + "}}' — satır aynen ('mutehayyizen' 9. kelime; kök bu blokta tabloya eklendi); ölçüm '{{fâsıla " + _F[1] + " → ر, R sınıfı}}' — satır aynen (8:15 ر → 8:16 ر); ölçüm '{{harf 87 → harf3 81, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 3}}' — satır aynen.",
 "",
 cumle(say('say 8:16 1-20', "ve men yuvellihim yevme'izin duburahû illâ mutaharrifen li-qitâlin ev mutehayyizen ilâ fi'etin fe-qad bâ'e bi-ğadabin mina'llâhi ve me'vâhu cehennemu ve bi'se'l-masîr", True), say('say 8:16 1-4', "ve men yuvellihim yevme'izin duburahû", True), say('say 8:16 5-11', "illâ mutaharrifen li-qitâlin ev mutehayyizen ilâ fi'etin", True))
 + ' ' + cumle(say('say 8:16 12-16', "fe-qad bâ'e bi-ğadabin mina'llâhi", True), say('say 8:16 14-16', "bi-ğadabin mina'llâhi", True), say('dizi 8 16 13 16', "bâ'e ğadab min allâh"), say('say 8:16 15-20', "mina'llâhi ve me'vâhu cehennemu ve bi'se'l-masîr", True), say('dizi 8 16 15 20', "min allâh me'vâ cehennem bi'se masîr"), say('say 8:16 17-20', "ve me'vâhu cehennemu ve bi'se'l-masîr", True), say('say 8:16 17-18', "ve me'vâhu cehennemu", True), say('say 8:16 19-20', "ve bi'se'l-masîr", True), say('dizi 8 16 17 20', "me'vâ cehennem bi'se masîr")),
 "Ölçüm xref 2:61 (basılmış), 3:112 (emsal olarak basıldı), 3:162 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'men' + IMPF + 'yevm' + 'iz' + izafet + 'illâ' + nekre + 'li' + nekre + 'ev' + nekre + 'ilâ' + nekre + 'fe' + 'qad' + PERF + 'bi' + nekre + 'min' + lafız + 've' + izafet + özel ad + 've' + PERF + belirli", "şart; COND ('ve men' 1. kelime), CERT ('fe-qad' 12. kelime), RES ('illâ' 5. kelime)", "3:112, 3:162 eşi", "3MP 1 · 3MS 5, sahset ['3'], iltifât 0",
 "aktör adlı 'cehennemu' (18. kelime; ölçüm rol fail)", "o gün arka dönenin, savaş için yön değiştiren ya da topluluğa katılan dışında, Allah'tan gazaba uğraması; barınağının cehennem oluşu", "—",
 "şart → cevap (ayet içi; COND 'men' 1. kelime: 'yuvellihim' / 'fe-qad' (12. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi yasak, nida → şart (ayetler arası)", k="K2 'yevme'izin' (3. kelime).")
D[17] = blok(17, "fe-lem taqtulûhum ve lâkinna'llâhe qatelehum ve mâ rameyte iz rameyte ve lâkinna'llâhe ramâ ve li-yubliye'l-mu'minîne minhu belâ'en hasenen inna'llâhe semî'un 'alîm",
 "'fe' + 'lem' + IMPF 2MP I. bab + 2MP + 3MP + 've' + 'lâkinne' + özel ad 'allâh' + PERF 3MS I. bab + 3MP + 've' + 'mâ' + PERF 2MS I. bab + 2MS + 'iz' + PERF 2MS I. bab + 2MS + 've' + 'lâkinne' + özel ad 'allâh' + PERF 3MS I. bab + 've' + 'li' + IMPF 3MS IV. bab + belirli çoğul etken ortaç 'mu'min' + 'min' + 3MS + nekre 'belâ'' + nekre 'hasen' + 'inne' + özel ad 'allâh' + nekre 'semî'' + nekre ''alîm'",
 "ölçüm edim haber, kip NEG 2; 2MP 2 · 2MS 4 · 3MP 2 · 3MS 4; bab I. bab ×5 · IV. bab ×1",
 "Ölçüm NEG 2: 'fe-lem' (1. kelime; 'lem'), 'mâ' (6. kelime); 'fe-lem' (1.) kelimesindeki 'fe' REM; 've lâkinna'llâhe' (3.) ve 've lâkinna'llâhe' (10.) kelimelerindeki 've' REM ve 'lâkinne' ACC; 've mâ' (6.) kelimesindeki 've' REM; 'iz' (8.) T; 've li-yubliye'l-mu'minîne' (13.) kelimesindeki 've' CONJ ve 'li' PRP; 'inna'llâhe' (18-19.) kelimelerindeki 'inne' ACC (okuma). ",
 "Allah lafzı 4., 11. ve 19. sırada (ölçüm allah z=2,33); Rab yok; ölçüm '{{esmâ مُؤْمِن 14. sırada, ORTA konum, MÜHÜR \\| سَمِيع 20. sırada, SON konum, MÜHÜR \\| عَلِيم 21. sırada, SON konum, MÜHÜR}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT)' — ölçüm MÜHÜR ile uyuşuyor; esma_el kaydı 'degil' — 've li-yubliye'l-mu'minîne', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenler); esma_el kaydı 'ilahi' — 'inna'llâhe semî'un 'alîm', kural ''inne/enne' haberi → ilahi' (Allah) ve ''alîm' için kural ''inne/enne' haberi → ilahi' (Allah; morph ADJ ile 'semî''in sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak allah, z=2,33); n=21 (n z=0,91); ölçüm '{{fâsıla " + _F[2] + " → م, N sınıfı}}' — satır aynen (8:16 ر → 8:17 م); ölçüm '{{simetri \\[4, 1, 8, 1\\]}}' — satır aynen; ölçüm '{{harf 90 → harf3 86, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×3 ('llâhe' 4. / 'llâhe' 11. / 'llâhe' 19. kelime); بلو ×2 ('li-yubliye' 13. / 'belâ'en' 16. kelime); رمي ×3 ('rameyte' 7. / 'rameyte' 9. / 'ramâ' 12. kelime); قتل ×2 ('taqtulûhum' 2. / 'qatelehum' 5. kelime) (okuma). ",
 cumle(say('say 8:17 1-21', "fe-lem taqtulûhum ve lâkinna'llâhe qatelehum ve mâ rameyte iz rameyte ve lâkinna'llâhe ramâ ve li-yubliye'l-mu'minîne minhu belâ'en hasenen inna'llâhe semî'un 'alîm", True), say('say 8:17 1-2', "fe-lem taqtulûhum", True), say('say 8:17 3-5', "ve lâkinna'llâhe qatelehum", True), say('say 8:17 6-9', "ve mâ rameyte iz rameyte", True), say('say 8:17 10-12', "ve lâkinna'llâhe ramâ", True))
 + ' ' + cumle(say('say 8:17 13-17', "ve li-yubliye'l-mu'minîne minhu belâ'en hasenen", True), say('say 8:17 18-21', "inna'llâhe semî'un 'alîm", True), say('dizi 8 17 18 21', "inne allâh semî' 'alîm"), say('say 8:17 19-21', "llâhe semî'un 'alîm", True), say('dizi 8 17 19 21', "allâh semî' 'alîm")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıpları: '_ allâh semî' 'alîm' süzgeç GEÇER, 'allâh semî' 'alîm' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'fe' + 'lem' + IMPF + 've' + 'lâkinne' + lafız + PERF + 've' + 'mâ' + PERF + 'iz' + PERF + 've' + 'lâkinne' + lafız + PERF + 've' + 'li' + IMPF + belirli + 'min' + nekre + nekre + 'inne' + lafız + nekre + nekre", "haber; NEG ('fe-lem' 1. kelime, 've mâ' 6. kelime)", "أله ×3, بلو ×2, رمي ×3, قتل ×2", "2MP 2 · 2MS 4 · 3MP 2 · 3MS 4, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "öldürmenin ve atmanın gerçekte Allah'a ait oluşu; iman edenlerin güzel bir sınavla sınanması; Allah'ın işitmesi ve bilmesi", "—",
 "muhatap 2MP (ayet içi, 'taqtulûhum' 2. kelime); muhatap geçişi 2MP → 2MS (ayet içi, 'rameyte' 7. kelime); T 'iz' kapsam dışı (8. kelime — geçmiş zaman zarfı, şart değil); şahıs sayısında beraberlik (2MP 2 · 2MS 4 · 3MP 2 · 3MS 4 — ölçüm baskın 3); şahıs geçişi yok (ayetler arası); edim geçişi şart → haber (ayetler arası)", b="B3 'semî'un' (20. kelime).")
out = ['# ── blok 8:15-17 (2026-12-02) ──', 'MEAL5 = {']
for n in range(15, 18):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M5 = {']
for n in range(15, 18):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL5); M.update(M5)']
open('/home/claude/yamalar/metin_8_15_17.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
