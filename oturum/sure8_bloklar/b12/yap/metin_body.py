# sûre 8 blok 11 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b12/say2.txt'
os.environ['OLC'] = '/home/claude/b12/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b12')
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
T[36] = ("'keferû' 3MP (adsız; gönderge 'llezîne' 2. kelime — 3. kelime); 'yunfiqûne', 'li-yesuddû', 'fe-seyunfiqûnehâ' 3MP (adsız; gönderge 'llezîne' 2. kelime — 4., 6. ve 10. kelime); 'emvâlehum' 3MP eki (adsız; gönderge 'llezîne' 2. kelime — 5. kelime); 'fe-seyunfiqûnehâ' 3FS eki (adsız; gönderge 'emvâlehum' 5. kelime — 10. kelime); 'tekûnu' 3FS (adsız; gönderge 'fe-seyunfiqûnehâ' 10. kelime — 12. kelime); ''aleyhim' 3MP eki (adsız; gönderge 'llezîne' 2. kelime — 13. kelime); 'yuğlebûn' 3MP (adsız; edilgen, naib-i faili; gönderge 'llezîne' 2. kelime; faili (adsız) — 16. kelime); 'keferû' 3MP (adsız; gönderge 'llezîne' 17. kelime — 18. kelime); 'yuhşerûn' 3MP (adsız; edilgen, naib-i faili; gönderge 'llezîne' 17. kelime; faili (adsız) — 21. kelime)")
T[37] = ("'li-yemîza'llâhu' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); 've yec'ale', 'fe-yerkumehû', 'fe-yec'alehû' 3MS (adsız; gönderge 'llâhu' 2. kelime — 6., 11. ve 13. kelime); 'ba'dahû' 3MS eki (adsız; gönderge 'l-xabîse' 7. kelime — 8. kelime); 'fe-yerkumehû', 'fe-yec'alehû' 3MS eki (adsız; gönderge 'l-xabîse' 7. kelime — 11. ve 13. kelime); 'humu' 3MP zamiri (adsız; ayırma; gönderge 'ulâ'ike' 16. kelime — 17. kelime)")
T[38] = ("muhatap 2MS (adsız; 'qul' — 1. kelime); 'keferû' 3MP (adsız; gönderge 'llezîne' 2. kelime — 3. kelime); 'yentehû', 'ye'ûdû' 3MP (adsız; söz içi; gönderge 'llezîne' 2. kelime — 5. ve 12. kelime); 'yuğfer' 3MS (adsız; söz içi; edilgen, naib-i faili 'mâ' 8. kelime; faili (adsız) — 6. kelime); 'lehum' 3MP zamiri (adsız; söz içi; gönderge 'llezîne' 2. kelime — 7. kelime); 'selef' 3MS (adsız; söz içi; gönderge 'mâ' 8. kelime — 10. kelime); 'madat' 3FS (fiil uyumu; söz içi; 14. kelime — fail 15. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 35
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

_AK36 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[0]).group(0))
_AK37 = _esc(re.search(r'aktör: adlı .*?rol mecrur\)', _OL[1]).group(0))
ES38 = "esma_kayit çıktısı 'mühür EVET ton denge' — ölçüm esmâ yok ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esma_el kaydı 'degil' — 'sunnetu'l-evvelîn', kural 'esmâ adı esmâ dışı göndergeyle → degil' (öncekiler) (okuma)."
D = {}
D[36] = blok(36, "inne'llezîne keferû yunfiqûne emvâlehum li-yesuddû 'an sebîli'llâhi fe-seyunfiqûnehâ summe tekûnu 'aleyhim hasraten summe yuğlebûn ve'llezîne keferû ilâ cehenneme yuhşerûn",
 "'inne' + 'ellezî' + PERF 3MP I. bab + 3MP + IMPF 3MP IV. bab + 3MP + çoğul 'mâl' + 3MP + 'li' + IMPF 3MP I. bab + 3MP + ''an' + 'sebîl' + özel ad 'allâh' + 'fe' + 'se' + IMPF 3MP IV. bab + 3MP + 3FS + 'summe' + IMPF 3FS I. bab + ''alâ' + 3MP + nekre 'hasra' + 'summe' + IMPF 3MP I. bab edilgen + 3MP + 've' + 'ellezî' + PERF 3MP I. bab + 3MP + 'ilâ' + özel ad 'cehennem' + IMPF 3MP I. bab edilgen + 3MP",
 "ölçüm edim haber, kip FUT 1; 3FS 2 · 3MP 16; bab I. bab ×6 · IV. bab ×2",
 "Ölçüm FUT 1: 'fe-seyunfiqûnehâ' (10. kelime; 'se'); 'inne' (1.) ACC; 'llezîne' (2.) REL; 'li-yesuddû' (6.) kelimesindeki 'li' PRP; 'fe-seyunfiqûnehâ' (10.) kelimesindeki 'fe' REM; 'summe' (11.) ve 'summe' (15.) CONJ; 've'llezîne' (17.) kelimesindeki 've' REM ve 'llezîne' REL (okuma). ",
 "Allah lafzı 9. sırada (ölçüm allah z=0,42); Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK36 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=21 (n z=0,91); ölçüm '{{EDİLGEN 2/8 fiil, pas z=1,10}}' — satır aynen ('yuğlebûn' 16. kelime, 'yuhşerûn' 21. kelime); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (8:35 ن → 8:36 ن); ölçüm '{{simetri \\[3, 1, 19, 1\\]}}' — satır aynen; ölçüm '{{harf 103 → harf3 97, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) كفر ×2 ('keferû' 3. / 'keferû' 18. kelime); نفق ×2 ('yunfiqûne' 4. / 'fe-seyunfiqûnehâ' 10. kelime) (okuma). ",
 cumle(say('say 8:36 1-21', "inne'llezîne keferû yunfiqûne emvâlehum li-yesuddû 'an sebîli'llâhi fe-seyunfiqûnehâ summe tekûnu 'aleyhim hasraten summe yuğlebûn ve'llezîne keferû ilâ cehenneme yuhşerûn", True), say('say 8:36 1-9', "inne'llezîne keferû yunfiqûne emvâlehum li-yesuddû 'an sebîli'llâhi", True), say('say 8:36 6-9', "li-yesuddû 'an sebîli'llâhi", True), say('dizi 8 36 6 9', "sadde 'an sebîl allâh"))
 + ' ' + cumle(say('say 8:36 10-14', "fe-seyunfiqûnehâ summe tekûnu 'aleyhim hasraten", True), say('say 8:36 11-14', "summe tekûnu 'aleyhim hasraten", True), say('say 8:36 15-16', "summe yuğlebûn", True), say('say 8:36 17-21', "ve'llezîne keferû ilâ cehenneme yuhşerûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı: 'sadde 'an sebîl allâh' süzgeç GEÇER.", "ayet içi: yok — ayetler arası: yok",
 "'inne' + 'ellezî' + PERF + IMPF + izafet + 'li' + IMPF + ''an' + izafet + lafız + 'fe' + 'se' + IMPF + 'summe' + IMPF + ''alâ' + nekre + 'summe' + IMPF + 've' + 'ellezî' + PERF + 'ilâ' + özel ad + IMPF", "haber; FUT ('fe-seyunfiqûnehâ' 10. kelime)", "كفر ×2, نفق ×2", "3FS 2 · 3MP 16, sahset ['3'], iltifât 0",
 "aktör adlı 'cehenneme' (20. kelime; ölçüm rol mecrur)", "inkârcıların mallarını Allah yolundan alıkoymak için harcaması; harcamanın hasrete dönüşü, yenilgi ve cehenneme toplanma", "—",
 "şahıs geçişi 2 → 3 (ayetler arası); edim geçişi emir → haber (ayetler arası)")
D[37] = blok(37, "li-yemîza'llâhu'l-xabîse mine't-tayyibi ve yec'ale'l-xabîse ba'dahû 'alâ ba'din fe-yerkumehû cemî'an fe-yec'alehû fî cehenneme ulâ'ike humu'l-xâsirûn",
 "'li' + IMPF 3MS I. bab + özel ad 'allâh' + belirli 'xabîs' + 'min' + belirli 'tayyib' + 've' + IMPF 3MS I. bab + belirli 'xabîs' + 'ba'd' + 3MS + ''alâ' + nekre 'ba'd' + 'fe' + IMPF 3MS I. bab + 3MS + nekre 'cemî'' + 'fe' + IMPF 3MS I. bab + 3MS + 'fî' + özel ad 'cehennem' + 'ulâ'i' + 'ke' + 3MP + belirli çoğul etken ortaç 'xâsir'",
 "ölçüm edim haber, kip yok; 3MP 1 · 3MS 7; bab I. bab ×4",
 "Ölçüm kip yok; 'li-yemîza'llâhu' (1.) kelimesindeki 'li' PRP; 've yec'ale' (6.) kelimesindeki 've' CONJ; 'fe-yerkumehû' (11.) ve 'fe-yec'alehû' (13.) kelimelerindeki 'fe' CONJ; 'ulâ'ike' (16.) DEM; 'humu' (17.) PRON (okuma). ",
 "Allah lafzı 2. sırada (ölçüm allah z=0,58); Rab yok; esmâ yok (ölçüm); ölçüm '{{" + _AK37 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=18 (n z=0,59); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (8:36 ن → 8:37 ن); ölçüm '{{harf 87 → harf3 80, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) بعض ×2 ('ba'dahû' 8. / 'ba'din' 10. kelime); جعل ×2 ('yec'ale' 6. / 'fe-yec'alehû' 13. kelime); خبث ×2 ('l-xabîse' 3. / 'l-xabîse' 7. kelime) (okuma). ",
 cumle(say('say 8:37 1-18', "li-yemîza'llâhu'l-xabîse mine't-tayyibi ve yec'ale'l-xabîse ba'dahû 'alâ ba'din fe-yerkumehû cemî'an fe-yec'alehû fî cehenneme ulâ'ike humu'l-xâsirûn", True), say('say 8:37 1-5', "li-yemîza'llâhu'l-xabîse mine't-tayyibi", True), say('say 8:37 6-10', "ve yec'ale'l-xabîse ba'dahû 'alâ ba'din", True))
 + ' ' + cumle(say('say 8:37 11-15', "fe-yerkumehû cemî'an fe-yec'alehû fî cehenneme", True), say('say 8:37 16-18', "ulâ'ike humu'l-xâsirûn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'li' + IMPF + lafız + belirli + 'min' + belirli + 've' + IMPF + belirli + izafet + ''alâ' + nekre + 'fe' + IMPF + nekre + 'fe' + IMPF + 'fî' + özel ad + 'ulâ'i' + zamir + belirli", "haber; kip yok", "بعض ×2, جعل ×2, خبث ×2", "3MP 1 · 3MS 7, sahset ['3'], iltifât 0",
 "aktör adlı 'cehenneme' (15. kelime; ölçüm rol mecrur)", "Allah'ın pisi temizden ayırması, pisi üst üste yığıp cehenneme koyması; ziyana uğrayanlar", "—",
 "şahıs geçişi yok (ayetler arası); edim geçişi haber → haber (ayetler arası)")
D[38] = blok(38, "qul li'llezîne keferû in yentehû yuğfer lehum mâ qad selef ve in ye'ûdû fe-qad madat sunnetu'l-evvelîn",
 "IMPV 2MS I. bab + 'li' + 'ellezî' + PERF 3MP I. bab + 3MP + 'in' + IMPF 3MP VIII. bab + 3MP + IMPF 3MS I. bab edilgen + 'li' + 3MP + 'mâ' + 'qad' + PERF 3MS I. bab + 've' + 'in' + IMPF 3MP I. bab + 3MP + 'fe' + 'qad' + PERF 3FS I. bab + 'sunne' + belirli çoğul 'evvel'",
 "ölçüm edim emir, şart, kip CERT 2 · COND 2 · IMPV 1; 2MS 1 · 3FS 1 · 3MP 7 · 3MS 2; bab I. bab ×6 · VIII. bab ×1",
 "Ölçüm CERT 2: 'qad' (9. kelime), 'fe-qad' (13. kelime); COND 2: 'in' (4. kelime), 've in' (11. kelime); IMPV 1: 'qul' (1. kelime); 'li'llezîne' (2.) kelimesindeki 'li' P ve 'llezîne' REL; 'mâ' (8.) REL; 've in' (11.) kelimesindeki 've' CONJ; 'fe-qad' (13.) kelimesindeki 'fe' RSLT (okuma). ",
 "Lafız yok, Rab yok; esmâ yok, aktör yok (ölçüm); " + ES38 + " Ölçüm '{{yıldız yok}}' — satır aynen; n=16 (n z=0,38); ölçüm '{{EDİLGEN 1/7 fiil, pas z=0,48}}' — satır aynen ('yuğfer' 6. kelime); ölçüm '{{fâsıla " + _F[2] + " → ن, N sınıfı}}' — satır aynen (8:37 ن → 8:38 ن); ölçüm '{{simetri \\[3, 2, 7, 1\\]}}' — satır aynen; ölçüm '{{harf 62 → harf3 59, isaret 3}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen.",
 "",
 cumle(say('say 8:38 1-16', "qul li'llezîne keferû in yentehû yuğfer lehum mâ qad selef ve in ye'ûdû fe-qad madat sunnetu'l-evvelîn", True), say('say 8:38 1-3', "qul li'llezîne keferû", True), say('say 8:38 4-10', "in yentehû yuğfer lehum mâ qad selef", True))
 + ' ' + cumle(say('say 8:38 11-16', "ve in ye'ûdû fe-qad madat sunnetu'l-evvelîn", True), say('say 8:38 13-16', "fe-qad madat sunnetu'l-evvelîn", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "IMPV + 'li' + 'ellezî' + PERF + 'in' + IMPF + IMPF + 'li' + zamir + 'mâ' + 'qad' + PERF + 've' + 'in' + IMPF + 'fe' + 'qad' + PERF + izafet", "emir, şart; CERT ('qad' 9. kelime, 'fe-qad' 13. kelime), COND ('in' 4. kelime, 've in' 11. kelime), IMPV ('qul' 1. kelime)", "—", "2MS 1 · 3FS 1 · 3MP 7 · 3MS 2, sahset ['2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "vazgeçerlerse geçmişin bağışlanması; dönerlerse öncekilerin sünnetinin gerçekleşmiş oluşu", "'in yentehû yuğfer lehum mâ qad selef ve in ye'ûdû fe-qad madat sunnetu'l-evvelîn' (söz içi, 4-16. kelime)",
 "muhatap 2MS (ayet içi, 'qul' 1. kelime); söz açılır (4. kelime); şart → cevap (ayet içi; COND 'in' 4. kelime: 'yentehû' / 'yuğfer' (6. kelime)); şart → cevap (ayet içi; COND 'in' 11. kelime: 'ye'ûdû' / 'fe-qad' (13. kelime)); söz kapanır (16. kelime, ayet içi); şahıs geçişi yok (ayetler arası); edim geçişi haber → emir, şart (ayetler arası)")
out = ['# ── blok 8:36-38 (2026-12-03) ──', 'MEAL12 = {']
for n in range(36, 39):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M12 = {']
for n in range(36, 39):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL12); M.update(M12)']
open('/home/claude/yamalar/metin_8_36_38.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
