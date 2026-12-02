# sûre 7 blok 48 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b48/say2.txt'
os.environ['OLC'] = '/home/claude/b48/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b48')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Âdemoğullarından alınan söz; âyetlerden sıyrılan; gafiller' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t

_AK1 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[1]).group(0))

def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[178] = ("'yehdi' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); 'fe-huve' 3MS zamiri (adsız; gönderge 'men' 1. kelime — 4. kelime); 'yudlil' 3MS (adsız; gönderge 'llâhu' 3. kelime, 7. kelime); 'humu' 3MP zamiri (adsız; gönderge 'men' 6. kelime — 9. kelime)")
T[179] = ("konuşan 1P (adsız; 'zere'nâ' — 2. kelime); 'lehum' 3MP zamiri (adsız; tartışmalı; gönderge 'kesîren' 4. kelime — 8., 13. ve 18. kelime); 'yefqahûne', 'yubsirûne', 'yesme'ûne' 3MP (adsız; tartışmalı; gönderge 'kesîren' 4. kelime — 11., 16. ve 21. kelime); 'bihâ' 3FS zamiri (adsız; gönderge 'qulûbun' 9. kelime — 12. kelime); 'bihâ' 3FS zamiri (adsız; gönderge 'a'yunun' 14. kelime — 17. kelime); 'bihâ' 3FS zamiri (adsız; gönderge 'âzânun' 19. kelime — 22. kelime); 'hum', 'humu' 3MP zamiri (adsız; tartışmalı; gönderge 'kesîren' 4. kelime — 26. ve 29. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 177
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[178] = blok(178, "men yehdi'llâhu fe-huve'l-muhtedî ve men yudlil fe-ulâ'ike humu'l-xâsirûn",
 "'men' + IMPF 3MS I. bab + özel ad 'allâh' + 'fe' + 3MS + belirli etken ortaç 'muhtedî' + 've' + 'men' + IMPF 3MS IV. bab + 'fe' + 'zâ' + 3MP + belirli çoğul etken ortaç 'xâsir'",
 "ölçüm edim şart, kip COND 2; 3MP 1 · 3MS 3; bab I. bab ×1 · IV. bab ×1",
 "Ölçüm COND 2: 'men' (1. kelime), 've men' (6. kelime; 'men'); 'fe-huve' (4.) ve 'fe-ulâ'ike' (8.) kelimelerindeki 'fe' RSLT; 've men' (6.) kelimesindeki 've' CONJ; 'fe-ulâ'ike' (8.) DEM (okuma). ",
 "Allah lafzı 3. sırada (ölçüm allah z=1,47); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=10 (n z=-0,26); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:177 ن → 7:178 ن); ölçüm '{{harf 43 → harf3 41, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) هدي ×2 ('yehdi' 2. / 'l-muhtedî' 5. kelime) (okuma). ",
 cumle(say('say 7:178 1-3', "men yehdi'llâhu", True), say('say 7:178 1-4', "men yehdi'llâhu fe-huve", True), say('dizi 7 178 1 3', "men hedâ allâh"), say('say 7:178 4-5', "fe-huve'l-muhtedî", True), say('say 7:178 6-7', "ve men yudlil", True), say('say 7:178 8-10', "fe-ulâ'ike humu'l-xâsirûn", True), say('dizi 7 178 8 10', "zâ _ xâsir")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'men' + IMPF + özel ad + 'fe' + zamir + belirli + 've' + 'men' + IMPF + 'fe' + 'zâ' + zamir + belirli", "şart; COND ('men' 1. ve 6. kelime)", "هدي ×2; 18:17 eşi", "3MP 1 · 3MS 3, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "Allah'ın doğru yola ilettiğinin doğru yolu bulmuşluğu; saptırdıklarının ziyana uğrayışı", "—",
 "şart → cevap (ayet içi; COND 'men' 1. kelime: 'yehdi' / 'fe-huve' (4. kelime)); şart → cevap (ayet içi; COND 'men' 6. kelime: 'yudlil' / 'fe-ulâ'ike' (8. kelime)); şahıs geçişi yok (ayetler arası); edim geçişi haber → şart (ayetler arası)")
D[179] = blok(179, "ve le-qad zere'nâ li-cehenneme kesîren mine'l-cinni ve'l-insi lehum qulûbun lâ yefqahûne bihâ ve lehum a'yunun lâ yubsirûne bihâ ve lehum âzânun lâ yesme'ûne bihâ ulâ'ike ke'l-en'âmi bel hum edallu ulâ'ike humu'l-ğâfilûn",
 "'ve' + 'le' + 'qad' + PERF 1P I. bab + 1P + 'li' + özel ad 'cehennem' + nekre 'kesîr' + 'min' + belirli 'cinn' + 've' + belirli 'ins' + 'li' + 3MP + nekre çoğul 'qalb' + 'lâ' + IMPF 3MP I. bab + 'bi' + 3FS + 've' + 'li' + 3MP + nekre çoğul ''ayn' + 'lâ' + IMPF 3MP IV. bab + 'bi' + 3FS + 've' + 'li' + 3MP + nekre çoğul 'uzun' + 'lâ' + IMPF 3MP I. bab + 'bi' + 3FS + 'zâ' + 'ke' + belirli çoğul 'na'am' + 'bel' + 3MP + 'edall' + 'zâ' + 3MP + belirli çoğul etken ortaç 'ğâfil'",
 "ölçüm edim haber, kip CERT 1 · EMPH 1 · NEG 3; 1P 2 · 3FS 3 · 3MP 11; bab I. bab ×3 · IV. bab ×1",
 "Ölçüm CERT 1: 've le-qad' (1. kelime; 'qad'); EMPH 1: 've le-qad' (1. kelime; 'le'); NEG 3: 'lâ' (10. kelime), 'lâ' (15. kelime), 'lâ' (20. kelime); ölçüm biçim IDRAB; 've le-qad' (1.) kelimesindeki 've' REM; 've'l-insi' (7.), 've lehum' (13.) ve 've lehum' (18.) kelimelerindeki 've' CONJ; 'ulâ'ike' (23.) ve 'ulâ'ike' (28.) DEM; 'bel' (25.) RET (okuma). ",
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak n, z=1,87); n=30 (n z=1,87); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:178 ن → 7:179 ن); ölçüm '{{sayı işareti كَثِير}}' — satır aynen; ölçüm '{{simetri \\[6, 8, 18, 2\\]}}' — satır aynen; ölçüm '{{harf 130 → harf3 121, isaret 9}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 7:179 1-7', "ve le-qad zere'nâ li-cehenneme kesîren mine'l-cinni ve'l-insi", True), say('say 7:179 5-7', "mine'l-cinni ve'l-insi", True), say('dizi 7 179 5 7', "min cinn ins"), say('say 7:179 8-12', "lehum qulûbun lâ yefqahûne bihâ", True), say('say 7:179 13-17', "ve lehum a'yunun lâ yubsirûne bihâ", True), say('say 7:179 18-22', "ve lehum âzânun lâ yesme'ûne bihâ", True), say('say 7:179 21-22', "yesme'ûne bihâ", True) + " (--medde 3 ayet: 'bihâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)")
 + ' ' + cumle(say('say 7:179 23-24', "ulâ'ike ke'l-en'âmi", True), say('say 7:179 24-27', "ke'l-en'âmi bel hum edallu", True), say('dizi 7 179 24 27', "na'am bel _ edall"), say('say 7:179 25-27', "bel hum edallu", True), say('say 7:179 29-30', "humu'l-ğâfilûn", True), say('dizi 7 179 29 30', "_ ğâfil"), say('dizi 7 179 28 30', "zâ _ ğâfil")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'min cinn ins' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'le' + 'qad' + PERF + 'li' + özel ad + nekre + 'min' + belirli + 've' + belirli + 'li' + zamir + nekre + 'lâ' + IMPF + 'bi' + zamir + 've' + 'li' + zamir + nekre + 'lâ' + IMPF + 'bi' + zamir + 've' + 'li' + zamir + nekre + 'lâ' + IMPF + 'bi' + zamir + 'zâ' + 'ke' + belirli + 'bel' + zamir + 'edall' + 'zâ' + zamir + belirli", "haber; CERT ('qad' 1. kelime), NEG ('lâ' 10., 15., 20. kelime)", "25:44 ve 16:108 eşi", "1P 2 · 3FS 3 · 3MP 11, sahset ['1', '3'], iltifât 0",
 "aktör adlı cehennem (3. kelime; ölçüm rol mecrur)", "cin ve insten birçoğunun cehennem için yaratılışı; kavramayan kalp, görmeyen göz, işitmeyen kulak; davarlara benzetiliş ve habersizlik", "—",
 "bölüm kapanışı; şahıs geçişi yok (ayetler arası); edim geçişi şart → haber (ayetler arası)", k="B1 'l-insi' (7. kelime), 'l-en'âmi' (24. kelime); B3 'qulûbun' (9. kelime), 'a'yunun' (14. kelime), 'yubsirûne' (16. kelime), 'yesme'ûne' (21. kelime).")
out = ['# ── blok 7:178-179 (2026-12-01) ──', 'MEAL48 = {']
for n in range(178, 180):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M48 = {']
for n in range(178, 180):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL48); M.update(M48)']
open('/home/claude/yamalar/metin_7_178_179.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
