# sûre 8 blok 11 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b11/say2.txt'
os.environ['OLC'] = '/home/claude/b11/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b11')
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
T[33] = ("muhatap 2MS zamiri (adsız; 've ente' — 5. kelime); 'kâne'llâhu' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); 'li-yu'azzibehum' 3MS (adsız; gönderge 'llâhu' 3. kelime — 4. kelime); 'li-yu'azzibehum', 'mu'azzibehum' 3MP eki (adsız; gönderge 8:30 4. kelime — 4. ve 10. kelime); 'fîhim' 3MP eki (adsız; gönderge 8:30 4. kelime — 6. kelime); 'kâne'llâhu' 3MS (fiil uyumu; 8. kelime — fail 9. kelime); 've hum' 3MP zamiri (adsız; gönderge 8:30 4. kelime — 11. kelime); 'yesteğfirûn' 3MP (adsız; gönderge 8:30 4. kelime — 12. kelime)")
T[34] = ("'lehum' 3MP zamiri (adsız; gönderge 8:30 4. kelime — 2. kelime); 'yu'azzibehumu'llâhu' 3MS (fiil uyumu; 4. kelime — fail 5. kelime); 'yu'azzibehumu' 3MP eki (adsız; gönderge 8:30 4. kelime — 4. kelime); 've hum' 3MP zamiri (adsız; gönderge 8:30 4. kelime — 6. kelime); 'yesuddûne', 'kânû', 'ya'lemûn' 3MP (adsız; gönderge 8:30 4. kelime — 7., 12. ve 21. kelime); 'evliyâ'ehû', 'evliyâ'uhû' 3MS eki (adsız; gönderge 'l-mescidi' 9. kelime — 13. ve 15. kelime); 'ekserahum' 3MP eki (adsız; gönderge 8:30 4. kelime — 19. kelime)")
T[35] = ("'kâne' 3MS (fiil uyumu; 2. kelime — fail 3. kelime; cinsiyet uyumsuz — fail dişil, fiil eril); 'salâtuhum' 3MP eki (adsız; gönderge 8:30 4. kelime — 3. kelime); muhatap 2MP (adsız; 'zûqu', 'kuntum', 'tekfurûn' — 9., 12. ve 13. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 32
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

_HP35 = _esc(re.search(r'HAPAKS: .*? — hapaks z=3,28', _OL[2]).group(0))
ES34 = "ölçüm '{{esmâ وَلِيّ 13\\. sırada, ORTA konum, MÜHÜRSÜZ \\| وَلِيّ 15\\. sırada, ORTA konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'evliyâ'ehû' ve 'evliyâ'uhû', kural 'esmâ adı esmâ dışı göndergeyle → degil' (Mescid'in velileri) (okuma)."
D = {}
D[33] = blok(33, "ve mâ kâne'llâhu li-yu'azzibehum ve ente fîhim ve mâ kâne'llâhu mu'azzibehum ve hum yesteğfirûn",
 "'ve' + 'mâ' + PERF 3MS I. bab + özel ad 'allâh' + 'li' + IMPF 3MS II. bab + 3MP + 've' + 2MS + 'fî' + 3MP + 've' + 'mâ' + PERF 3MS I. bab + özel ad 'allâh' + etken ortaç 'mu'azzib' + 3MP + 've' + 3MP + IMPF 3MP X. bab + 3MP",
 "ölçüm edim haber, kip NEG 2; 2MS 1 · 3MP 6 · 3MS 3; bab I. bab ×2 · II. bab ×1 · X. bab ×1",
 "Ölçüm NEG 2: 've mâ' (1. kelime), 've mâ' (7. kelime); 've mâ' (1.) kelimesindeki 've' REM; 'li-yu'azzibehum' (4.) kelimesindeki 'li' PRP; 've ente' (5.) ve 've hum' (11.) kelimelerindeki 've' CIRC; 've mâ' (7.) kelimesindeki 've' CONJ (okuma). ",
 "Allah lafzı 3. ve 9. sırada (ölçüm allah z=2,80); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak allah, z=2,80); n=12 (n z=-0,04); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:32 م → 8:33 ن); ölçüm '{{simetri \\[6, 1, 7, 2\\]}}' — satır aynen; ölçüm '{{harf 53 → harf3 52, isaret 1}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) أله ×2 ('llâhu' 3. / 'llâhu' 9. kelime); عذب ×2 ('li-yu'azzibehum' 4. / 'mu'azzibehum' 10. kelime); كون ×2 ('kâne' 2. / 'kâne' 8. kelime) (okuma). ",
 cumle(say('say 8:33 1-12', "ve mâ kâne'llâhu li-yu'azzibehum ve ente fîhim ve mâ kâne'llâhu mu'azzibehum ve hum yesteğfirûn", True), say('say 8:33 1-4', "ve mâ kâne'llâhu li-yu'azzibehum", True), say('say 8:33 1-2', "ve mâ kâne", True), say('say 8:33 5-6', "ve ente fîhim", True))
 + ' ' + cumle(say('say 8:33 7-10', "ve mâ kâne'llâhu mu'azzibehum", True), say('say 8:33 7-8', "ve mâ kâne", True), say('say 8:33 11-12', "ve hum yesteğfirûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'mâ' + PERF + lafız + 'li' + IMPF + 've' + zamir + 'fî' + 've' + 'mâ' + PERF + lafız + etken ortaç + 've' + zamir + IMPF", "haber; NEG ('ve mâ' 1. kelime, 've mâ' 7. kelime)", "أله ×2, عذب ×2, كون ×2", "2MS 1 · 3MP 6 · 3MS 3, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "elçi aralarındayken ve onlar bağışlanma dilerken Allah'ın azap etmeyişi", "—",
 "muhatap 2MS (ayet içi, 've ente' 5. kelime); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir, nida, şart → haber (ayetler arası)")
D[34] = blok(34, "ve mâ lehum ellâ yu'azzibehumu'llâhu ve hum yesuddûne 'ani'l-mescidi'l-harâmi ve mâ kânû evliyâ'ehû in evliyâ'uhû ille'l-muttaqûne ve lâkinne ekserahum lâ ya'lemûn",
 "'ve' + 'mâ' + 'li' + 3MP + 'en' + 'lâ' + IMPF 3MS II. bab + 3MP + özel ad 'allâh' + 've' + 3MP + IMPF 3MP I. bab + 3MP + ''an' + belirli 'mescid' + belirli 'harâm' + 've' + 'mâ' + PERF 3MP I. bab + 3MP + çoğul 'veliyy' + 3MS + 'in' + çoğul 'veliyy' + 3MS + 'illâ' + belirli çoğul etken ortaç 'muttaqî' + 've' + 'lâkinne' + 'ekser' + 3MP + 'lâ' + IMPF 3MP I. bab + 3MP",
 "ölçüm edim soru, kip INTG 1 · NEG 4 · RES 1; 3MP 10 · 3MS 3; bab I. bab ×3 · II. bab ×1",
 "Ölçüm INTG 1: 've mâ' (1. kelime); NEG 4: 'ellâ' (3. kelime; 'lâ'), 've mâ' (11. kelime), 'in' (14. kelime), 'lâ' (20. kelime); RES 1: 'ille' (16. kelime); ölçüm biçim HASR; 've mâ' (1.), 've mâ' (11.) ve 've lâkinne' (18.) kelimelerindeki 've' REM; 'ellâ' (3.) kelimesindeki 'en' SUB; 've hum' (6.) kelimesindeki 've' CIRC; 've lâkinne' (18.) kelimesindeki 'lâkinne' ACC (okuma). ",
 "Allah lafzı 5. sırada (ölçüm allah z=0,42); Rab yok; " + ES34 + " Aktör yok (ölçüm). Ölçüm '{{yıldız yok}}' — satır aynen; n=21 (n z=0,91); ölçüm '{{sayı işareti أَكْثَر}}' — satır aynen; ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:33 ن → 8:34 ن); ölçüm '{{simetri \\[3, 1, 6, 1\\]}}' — satır aynen; ölçüm '{{harf 97 → harf3 93, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) ولي ×2 ('evliyâ'ehû' 13. / 'evliyâ'uhû' 15. kelime) (okuma). ",
 cumle(say('say 8:34 1-21', "ve mâ lehum ellâ yu'azzibehumu'llâhu ve hum yesuddûne 'ani'l-mescidi'l-harâmi ve mâ kânû evliyâ'ehû in evliyâ'uhû ille'l-muttaqûne ve lâkinne ekserahum lâ ya'lemûn", True), say('say 8:34 1-5', "ve mâ lehum ellâ yu'azzibehumu'llâhu", True), say('say 8:34 6-10', "ve hum yesuddûne 'ani'l-mescidi'l-harâmi", True), say('say 8:34 8-10', "'ani'l-mescidi'l-harâmi", True), say('dizi 8 34 7 10', "sadde 'an mescid harâm"))
 + ' ' + cumle(say('say 8:34 11-13', "ve mâ kânû evliyâ'ehû", True), say('say 8:34 14-17', "in evliyâ'uhû ille'l-muttaqûne", True), say('say 8:34 18-21', "ve lâkinne ekserahum lâ ya'lemûn", True)),
 "Ölçüm xref 5:2 (emsal olarak basıldı), 48:25 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'mâ' + 'li' + zamir + 'en' + 'lâ' + IMPF + lafız + 've' + zamir + IMPF + ''an' + belirli + belirli + 've' + 'mâ' + PERF + izafet + 'in' + izafet + 'illâ' + belirli + 've' + 'lâkinne' + izafet + 'lâ' + IMPF", "soru; INTG ('ve mâ' 1. kelime), NEG ('ellâ' 3., 've mâ' 11., 'in' 14., 'lâ' 20. kelime), RES ('ille' 16. kelime)", "5:2, 48:25 eşi; ولي ×2", "3MP 10 · 3MS 3, sahset ['3'], iltifât 0",
 "aktör yok (ölçüm)", "Mescid-i Harâm'dan alıkoyanlara azabın hak oluşu; Mescid'in velilerinin ancak sakınanlar oluşu", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → soru (ayetler arası)")
D[35] = blok(35, "ve mâ kâne salâtuhum 'inde'l-beyti illâ mukâ'en ve tasdiyeten fe-zûqu'l-'azâbe bi-mâ kuntum tekfurûn",
 "'ve' + 'mâ' + PERF 3MS I. bab + 'salâ' + 3MP + ''ind' + belirli 'beyt' + 'illâ' + nekre masdar 'mukâ'' + 've' + nekre masdar 'tasdiye' + 'fe' + IMPV 2MP I. bab + 2MP + belirli ''azâb' + 'bi' + 'mâ' + PERF 2MP I. bab + 2MP + IMPF 2MP I. bab + 2MP",
 "ölçüm edim emir, kip IMPV 1 · NEG 1 · RES 1; 2MP 6 · 3MP 1 · 3MS 1; bab I. bab ×4",
 "Ölçüm IMPV 1: 'fe-zûqu' (9. kelime); NEG 1: 've mâ' (1. kelime); RES 1: 'illâ' (6. kelime); ölçüm biçim HASR; 've mâ' (1.) ve 've tasdiyeten' (8.) kelimelerindeki 've' CONJ; ''inde' (4.) LOC; 'fe-zûqu' (9.) kelimesindeki 'fe' REM; 'bi-mâ' (11.) kelimesindeki 'mâ' REL (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak hapaks, z=3,28); n=13 (n z=0,06); ölçüm '{{" + _HP35 + "}}' — satır aynen ('mukâ'en' 7. kelime; kök bu blokta tabloya eklendi); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (8:34 ن → 8:35 ن); ölçüm '{{simetri \\[3, 1, 11, 1\\]}}' — satır aynen; ölçüm '{{harf 62 → harf3 58, isaret 4}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) كون ×2 ('kâne' 2. / 'kuntum' 12. kelime) (okuma). ",
 cumle(say('say 8:35 1-13', "ve mâ kâne salâtuhum 'inde'l-beyti illâ mukâ'en ve tasdiyeten fe-zûqu'l-'azâbe bi-mâ kuntum tekfurûn", True), say('say 8:35 1-8', "ve mâ kâne salâtuhum 'inde'l-beyti illâ mukâ'en ve tasdiyeten", True), say('say 8:35 1-2', "ve mâ kâne", True), say('say 8:35 9-13', "fe-zûqu'l-'azâbe bi-mâ kuntum tekfurûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'mâ' + PERF + izafet + ''ind' + belirli + 'illâ' + nekre + 've' + nekre + 'fe' + IMPV + belirli + 'bi' + 'mâ' + PERF + IMPF", "emir; IMPV ('fe-zûqu' 9. kelime), NEG ('ve mâ' 1. kelime), RES ('illâ' 6. kelime)", "كون ×2", "2MP 6 · 3MP 1 · 3MS 1, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Beyt'in yanındaki namazlarının ıslık ve el çırpmaktan ibaret oluşu; inkâr yüzünden azabı tatma buyruğu", "—",
 "muhatap 2MP (ayet içi, 'zûqu' 9. kelime); muhatap geçişi 3 → 2MP (ayet içi, 'fe-zûqu' 9. kelime — anlatıdan hitaba); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi soru → emir (ayetler arası)")
out = ['# ── blok 8:33-35 (2026-12-03) ──', 'MEAL11 = {']
for n in range(33, 36):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M11 = {']
for n in range(33, 36):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL11); M.update(M11)']
open('/home/claude/yamalar/metin_8_33_35.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
