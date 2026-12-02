# sûre 8 blok 1 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b01/say2.txt'
os.environ['OLC'] = '/home/claude/b01/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b01')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Enfâl sorusu; müminlerin nitelikleri' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."

T = {}
T[1] = ("'yes'elûneke' 3MP (adsız; tartışmalı; soranlar metinde adsız — 1. kelime); muhatap 2MS eki (adsız; 'yes'elûneke' — 1. kelime); muhatap 2MS (adsız; 'qul' — 4. kelime); muhatap 2MP (adsız; söz içi; 'fe'tteqû', 've aslihû', 've atî'û', 'kuntum' — 8., 10., 13. ve 17. kelime); muhatap 2MP eki (adsız; söz içi; 'beynikum' — 12. kelime); 'rasûlehû' 3MS eki (adsız; söz içi; gönderge 'llâhe' 14. kelime — 15. kelime)")
T[2] = ("'zukira' 3MS (adsız; edilgen, naib-i faili 'llâhu' 6. kelime, 5. kelime); 'vecilet' 3FS (fiil uyumu; 7. kelime — fail 8. kelime); 'qulûbuhum' 3MP eki (adsız; gönderge 'llezîne' 3. kelime — 8. kelime); 'tuliyet' 3FS (adsız; edilgen, naib-i faili 'âyâtuhû' 12. kelime, 10. kelime); ''aleyhim' 3MP eki (adsız; gönderge 'llezîne' 3. kelime — 11. kelime); 'âyâtuhû' 3MS eki (adsız; gönderge 'llâhu' 6. kelime — 12. kelime); "
        "'zâdethum' 3FS (adsız; gönderge 'âyâtuhû' 12. kelime, 13. kelime); 'zâdethum' 3MP eki (adsız; gönderge 'llezîne' 3. kelime — 13. kelime); 'rabbihim' 3MP eki (adsız; gönderge 'llezîne' 3. kelime — 16. kelime); 'yetevekkelûn' 3MP (adsız; gönderge 'llezîne' 3. kelime, 17. kelime)")
T[3] = ("'yuqîmûne', 'yunfiqûn' 3MP (adsız; gönderge 8:2 3. kelime — 2. ve 6. kelime); konuşan 1P (adsız; 'razaqnâhum' — 5. kelime); 'razaqnâhum' 3MP eki (adsız; gönderge 8:2 3. kelime — 5. kelime)")
T[4] = ("'hum' 3MP zamiri (adsız; gönderge 8:2 3. kelime — 2. kelime); 'lehum' 3MP zamiri (adsız; gönderge 8:2 3. kelime — 5. kelime); 'rabbihim' 3MP eki (adsız; gönderge 8:2 3. kelime — 8. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[1] = blok(1, "yes'elûneke 'ani'l-enfâli qul el-enfâlu li'llâhi ve'r-rasûli fe'tteqû'llâhe ve aslihû zâte beynikum ve atî'û'llâhe ve rasûlehû in kuntum mu'minîn",
 "IMPF 3MP I. bab + 3MP + 2MS + ''an' + belirli çoğul 'enfâl' + IMPV 2MS I. bab + belirli çoğul 'enfâl' + 'li' + özel ad 'allâh' + 've' + belirli 'rasûl' + 'fe' + IMPV 2MP VIII. bab + 2MP + özel ad 'allâh' + 've' + IMPV 2MP IV. bab + 2MP + 'zû' + 'beyn' + 2MP + 've' + IMPV 2MP IV. bab + 2MP + özel ad 'allâh' + 've' + 'rasûl' + 3MS + 'in' + PERF 2MP I. bab + 2MP + çoğul etken ortaç 'mu'min'",
 "ölçüm edim emir, şart, kip COND 1 · IMPV 4; 2MP 9 · 2MS 2 · 3MP 2 · 3MS 1; bab I. bab ×3 · IV. bab ×2 · VIII. bab ×1",
 "Ölçüm COND 1: 'in' (16. kelime); IMPV 4: 'qul' (4. kelime), 'fe'tteqû' (8. kelime), 've aslihû' (10. kelime), 've atî'û' (13. kelime); 'fe'tteqû' (8.) kelimesindeki 'fe' REM; 've'r-rasûli' (7.), 've aslihû' (10.), 've atî'û' (13.) ve 've rasûlehû' (15.) kelimelerindeki 've' CONJ (okuma). ",
 "Allah lafzı 6., 9. ve 14. sırada (ölçüm allah z=2,80); Rab yok; ölçüm '{{esmâ مُؤْمِن 18. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'in kuntum mu'minîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenler) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak allah, z=2,80); n=18 (n z=0,59); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (sûre açılışı); ölçüm '{{simetri \\[3, 6, 14, 1\\]}}' — satır aynen; ölçüm '{{harf 115 → harf3 85, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×3 ('llâhi' 6. / 'llâhe' 9. / 'llâhe' 14. kelime); رسل ×2 ('r-rasûli' 7. / 'rasûlehû' 15. kelime); نفل ×2 ('l-enfâli' 3. / 'enfâlu' 5. kelime) (okuma). ",
 cumle(say('say 8:1 1-18', "yes'elûneke 'ani'l-enfâli qul el-enfâlu li'llâhi ve'r-rasûli fe'tteqû'llâhe ve aslihû zâte beynikum ve atî'û'llâhe ve rasûlehû in kuntum mu'minîn", True), say('say 8:1 1-3', "yes'elûneke 'ani'l-enfâli", True), say('say 8:1 5-7', "el-enfâlu li'llâhi ve'r-rasûli", True), say('say 8:1 8-9', "fe'tteqû'llâhe", True))
 + ' ' + cumle(say('say 8:1 10-12', "ve aslihû zâte beynikum", True), say('say 8:1 13-15', "ve atî'û'llâhe ve rasûlehû", True), say('dizi 8 1 13 15', "etâ'a allâh rasûl"), say('dizi 8 1 13 14', "etâ'a allâh"), say('say 8:1 16-18', "in kuntum mu'minîn", True)),
 "Ölçüm xref okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı: 'etâ'a allâh rasûl' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "IMPF + ''an' + belirli + IMPV + belirli + 'li' + lafız + 've' + belirli + 'fe' + IMPV + lafız + 've' + IMPV + izafet + 've' + IMPV + lafız + 've' + izafet + 'in' + PERF + etken ortaç", "emir, şart; COND ('in' 16. kelime), IMPV ('qul' 4., 'fe'tteqû' 8., 've aslihû' 10., 've atî'û' 13. kelime)", "58:13 eşi; أله ×3, رسل ×2, نفل ×2", "2MP 9 · 2MS 2 · 3MP 2 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "ganimetlerin sorulması; ganimetlerin Allah'a ve elçiye ait oluşu; sakınma, aradakini düzeltme ve itaat buyruğu", "'el-enfâlu li'llâhi ve'r-rasûli fe'tteqû'llâhe ve aslihû zâte beynikum ve atî'û'llâhe ve rasûlehû in kuntum mu'minîn' (söz içi, 5-18. kelime)",
 "muhatap 2MS (ayet içi, 'yes'elûneke' 1. kelime); söz açılır (5. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'fe'tteqû' 8. kelime); REM sapması 8:1 (8. kelime) — söz içi 'fe', emir cümlesi başı; şart → cevap (ayet içi; COND 'in' 16. kelime: 'kuntum' / 've atî'û' (13. kelime)); söz kapanır (18. kelime, ayet içi); bölüm açılışı; sûre açılışı")
D[2] = blok(2, "innema'l-mu'minûne'llezîne izâ zukira'llâhu vecilet qulûbuhum ve izâ tuliyet 'aleyhim âyâtuhû zâdethum îmânen ve 'alâ rabbihim yetevekkelûn",
 "'inne' + 'mâ' + belirli çoğul etken ortaç 'mu'min' + 'ellezî' + 'izâ' + PERF 3MS I. bab edilgen + özel ad 'allâh' + PERF 3FS I. bab + çoğul 'qalb' + 3MP + 've' + 'izâ' + PERF 3FS I. bab edilgen + ''alâ' + 3MP + çoğul 'âye' + 3MS + PERF 3FS I. bab + 3MP + nekre mastar 'îmân' + 've' + ''alâ' + 'rabb' + 3MP + IMPF 3MP V. bab + 3MP",
 "ölçüm edim haber, kip yok; 3FS 3 · 3MP 6 · 3MS 2; bab I. bab ×4 · V. bab ×1",
 "Ölçüm kip yok; 'innema' (1.) kelimesindeki 'inne' ACC ve 'mâ' PREV; 'llezîne' (3.) REL; 'izâ' (4.) T; 've izâ' (9.) kelimesindeki 've' CONJ ve 'izâ' T; 've 'alâ' (15.) kelimesindeki 've' REM (okuma). ",
 "Allah lafzı 6. sırada (ölçüm allah z=0,65); Rab 16. sırada (ölçüm rab z=0,93); ölçüm '{{esmâ مُؤْمِن 2. sırada, ORTA konum, MÜHÜRSÜZ}}' — satır aynen; " + ES + " esma_el kaydı 'degil' — 'innema'l-mu'minûne', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenler) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak pas, z=1,95); n=17 (n z=0,49); ölçüm '{{EDİLGEN 2/5 fiil, pas z=1,95}}' — satır aynen ('zukira' 5. kelime, 'tuliyet' 10. kelime); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:1 ن → 8:2 ن); ölçüm '{{simetri \\[3, 1, 9, 1\\]}}' — satır aynen; ölçüm '{{harf 83 → harf3 81, isaret 2}}' — satır aynen; ölçüm '{{dış düğüm 1}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أمن ×2 ('mu'minûne' 2. / 'îmânen' 14. kelime) (okuma). ",
 cumle(say('say 8:2 1-17', "innema'l-mu'minûne'llezîne izâ zukira'llâhu vecilet qulûbuhum ve izâ tuliyet 'aleyhim âyâtuhû zâdethum îmânen ve 'alâ rabbihim yetevekkelûn", True), say('say 8:2 1-3', "innema'l-mu'minûne'llezîne", True), say('say 8:2 4-8', "izâ zukira'llâhu vecilet qulûbuhum", True), say('say 8:2 3-8', "ellezîne izâ zukira'llâhu vecilet qulûbuhum", True), say('dizi 8 2 3 8', "ellezî izâ zekera allâh vecilet qalb"))
 + ' ' + cumle(say('say 8:2 9-14', "ve izâ tuliyet 'aleyhim âyâtuhû zâdethum îmânen", True), say('say 8:2 9-12', "ve izâ tuliyet 'aleyhim âyâtuhû", True), say('dizi 8 2 9 12', "izâ telâ 'alâ âye"), say('say 8:2 15-17', "ve 'alâ rabbihim yetevekkelûn", True)),
 "Ölçüm xref 22:35 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı: 'izâ telâ 'alâ âye' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'inne' + 'mâ' + belirli + 'ellezî' + 'izâ' + PERF + lafız + PERF + izafet + 've' + 'izâ' + PERF + ''alâ' + izafet + PERF + nekre + 've' + ''alâ' + izafet + IMPF", "haber; kip yok", "22:35 eşi; أمن ×2", "3FS 3 · 3MP 6 · 3MS 2, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "iman edenlerin tanımı: Allah anılınca kalbin ürpermesi, âyetlerle imanın artması ve Rabbe dayanma", "—",
 "şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, şart → haber (ayetler arası)", b="B3 'qulûbuhum' (8. kelime).")
D[3] = blok(3, "ellezîne yuqîmûne's-salâte ve mimmâ razaqnâhum yunfiqûn",
 "'ellezî' + IMPF 3MP IV. bab + 3MP + belirli 'salâ' + 've' + 'min' + 'mâ' + PERF 1P I. bab + 1P + 3MP + IMPF 3MP IV. bab + 3MP",
 "ölçüm edim haber, kip yok; 1P 2 · 3MP 5; bab I. bab ×1 · IV. bab ×2",
 "Ölçüm kip yok; 'ellezîne' (1.) REL; 've mimmâ' (4.) kelimesindeki 've' CONJ ve 'mâ' REL (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=6 (n z=-0,68); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (8:2 ن → 8:3 ن); ölçüm '{{harf 33 → harf3 33, isaret 0}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "",
 cumle(say('say 8:3 1-6', "ellezîne yuqîmûne's-salâte ve mimmâ razaqnâhum yunfiqûn", True), say('say 8:3 1-3', "ellezîne yuqîmûne's-salâte", True), say('say 8:3 4-6', "ve mimmâ razaqnâhum yunfiqûn", True), say('dizi 8 3 3 6', "salâ mimmâ razaqa enfeqa")),
 "Ölçüm xref 22:35 (emsal olarak basıldı), okunmuş 1 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ellezî' + IMPF + belirli + 've' + 'min' + 'mâ' + PERF + IMPF", "haber; kip yok", "22:35 eşi", "1P 2 · 3MP 5, sahset ['1', '3'], iltifât 0",
 "aktör yok (ölçüm)", "namazı kılma ve verilen rızıktan infak", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[4] = blok(4, "ulâ'ike humu'l-mu'minûne haqqan lehum derecâtun 'inde rabbihim ve mağfiretun ve rizqun kerîm",
 "'zâ' + 3MP + belirli çoğul etken ortaç 'mu'min' + nekre 'haqq' + 'li' + 3MP + nekre çoğul 'derece' + ''ind' + 'rabb' + 3MP + 've' + nekre 'mağfire' + 've' + nekre 'rizq' + nekre 'kerîm'",
 "ölçüm edim haber, kip yok; 3MP 3; bab yok",
 "Ölçüm kip yok; 'ulâ'ike' (1.) DEM ve ADDR; 've mağfiretun' (9.) ve 've rizqun' (10.) kelimelerindeki 've' CONJ (okuma). ",
 "Lafız yok; Rab 8. sırada (ölçüm rab z=1,62); ölçüm '{{esmâ مُؤْمِن 3. sırada, ORTA konum, MÜHÜRSÜZ \\| كَرِيم 11. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'ulâ'ike humu'l-mu'minûne', kural 'esmâ adı esmâ dışı göndergeyle → degil' (iman edenler) ve 've rizqun kerîm' için kural 'esmâ adı esmâ dışı göndergeyle → degil' (rızkın sıfatı) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak rab, z=1,62); n=11 (n z=-0,15); ölçüm '{{fâsıla " + _F[3] + " → م, N sınıfı}}' — satır aynen (8:3 ن → 8:4 م); ölçüm '{{harf 52 → harf3 46, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:4 1-11', "ulâ'ike humu'l-mu'minûne haqqan lehum derecâtun 'inde rabbihim ve mağfiretun ve rizqun kerîm", True), say('say 8:4 1-4', "ulâ'ike humu'l-mu'minûne haqqan", True), say('say 8:4 1-5', "ulâ'ike humu'l-mu'minûne haqqan lehum", True), say('say 8:4 1-5', "ulâ'ike humu'l-mu'minûne haqqan lehum", True), say('dizi 8 4 1 5', "zâ _ mu'min haqq _"))
 + ' ' + cumle(say('say 8:4 5-11', "lehum derecâtun 'inde rabbihim ve mağfiretun ve rizqun kerîm", True), say('say 8:4 9-11', "ve mağfiretun ve rizqun kerîm", True), say('dizi 8 4 9 11', "mağfire rizq kerîm")),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıpları: '_ _ mu'min haqq _' süzgeç GEÇER, 'mağfire rizq kerîm' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'zâ' + zamir + belirli + nekre + 'li' + zamir + nekre + ''ind' + izafet + 've' + nekre + 've' + nekre + nekre", "haber; kip yok", "—", "3MP 3, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "gerçek iman edenler ve onlara Rableri katında verilen dereceler, bağışlanma ve rızık", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası); bölüm kapanışı")
out = ['# ── blok 8:1-4 (2026-12-02) ──', 'MEAL1 = {']
for n in range(1, 5):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M1 = {']
for n in range(1, 5):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL1); M.update(M1)']
open('/home/claude/yamalar/metin_8_1_4.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
