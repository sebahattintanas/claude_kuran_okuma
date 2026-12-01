# sûre 7 blok 40 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b40/say2.txt'
os.environ['OLC'] = '/home/claude/b40/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b40')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Buzağı; Mûsâ'nın dönüşü; yetmiş kişi' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?adsız `racül` 5\. sırada', _OL[0]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[155] = ("'ve'xtâra' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); 'qavmehû' 3MS eki (adsız; gönderge 'mûsâ' 2. kelime, 3. kelime); konuşan 1P eki (adsız; 'li-mîqâtinâ' — 6. kelime); 'exazethumu' 3FS (fiil uyumu; 8. kelime — fail 9. kelime); 'exazethumu' 3MP eki (adsız; gönderge 'raculen' 5. kelime, 8. kelime); 'qâle' 3MS (adsız; gönderge 'mûsâ' 2. kelime, 10. kelime); "
          "konuşan 1S eki (adsız; söz içi; 'rabbi' — 11. kelime); muhatap 2MS (adsız; söz içi; 'şi'te', 'ehlektehum', 'e-tuhlikunâ', 'tudillu', 'teşâ'u', 've tehdî', 'teşâ'u' — 13., 14., 18., 27., 30., 31. ve 33. kelime); 'ehlektehum' 3MP eki (adsız; söz içi; gönderge 'raculen' 5. kelime, 14. kelime); konuşan 1S zamiri (adsız; söz içi; 've iyyâye' — 17. kelime); konuşan 1P eki (adsız; söz içi; 'e-tuhlikunâ', 'minnâ' — 18. ve 22. kelime); "
          "'fe'ale' 3MS (fiil uyumu; 20. kelime — fail 21. kelime; söz içi); 'hiye' 3FS zamiri (adsız; söz içi; gönderge 'r-racfetu' 9. kelime, 24. kelime); muhatap 2MS eki (adsız; söz içi; 'fitnetuke' — 26. kelime); 'bihâ' 3FS eki (adsız; söz içi; gönderge 'fitnetuke' 26. kelime, 28. kelime); muhatap 2MS zamiri (adsız; söz içi; 'ente', 've ente' — 34. ve 39. kelime); konuşan 1P eki (adsız; söz içi; 'veliyyunâ', 'lenâ', 've'rhamnâ' — 35., 37. ve 38. kelime); muhatap 2MS (adsız; söz içi; 'fe'ğfir', 've'rhamnâ' — 36. ve 38. kelime)")
T[156] = ("muhatap 2MS (adsız; söz içi; 've'ktub' — 1. kelime); konuşan 1P eki (adsız; söz içi; 'lenâ', 'innâ' — 2. ve 9. kelime); konuşan 1P (adsız; söz içi; 'hudnâ' — 10. kelime); muhatap 2MS eki (adsız; söz içi; 'ileyk' — 11. kelime); 'qâle' 3MS (adsız; gönderge 7:155 11. kelime, 12. kelime); ''azâbî' ardındaki NOM mübteda ('qâle' faili değil; 12. kelime — fail 11. kelime 7:155'te); konuşan 1S eki (adsız; söz içi; ''azâbî', 've rahmetî' — 13. ve 18. kelime); konuşan 1S (adsız; söz içi; 'usîbu', 'eşâ'u', 'fe-se-ektubuhâ' — 14., 17. ve 22. kelime); "
          "'bihî' 3MS eki (adsız; söz içi; gönderge ''azâbî' 13. kelime, 15. kelime); 'vesi'at' 3FS (adsız; söz içi; gönderge 've rahmetî' 18. kelime, 19. kelime); 'fe-se-ektubuhâ' 3FS eki (adsız; söz içi; gönderge 've rahmetî' 18. kelime, 22. kelime); 'yetteqûne', 've yu'tûne', 'yu'minûn' 3MP (adsız; söz içi; gönderge 'llezîne' 23. ve 27. kelime — 24., 25. ve 30. kelime); 'hum' 3MP zamiri (adsız; söz içi; gönderge 'llezîne' 27. kelime, 28. kelime); konuşan 1P eki (adsız; söz içi; 'bi-âyâtinâ' — 29. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 154
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[155] = blok(155, "ve'xtâra mûsâ qavmehû seb'îne raculen li-mîqâtinâ fe-lemmâ exazethumu'r-racfetu qâle rabbi lev şi'te ehlektehum min qablu ve iyyâye e-tuhlikunâ bimâ fe'ale's-sufehâ'u minnâ in hiye illâ fitnetuke tudillu bihâ men teşâ'u ve tehdî men teşâ'u ente veliyyunâ fe'ğfir lenâ ve'rhamnâ ve ente xayru'l-ğâfirîn",
 "'ve' + PERF 3MS VIII. bab + özel ad 'mûsâ' + 'qavm' + 3MS + çoğul sayı 'seb'în' + nekre 'racul' + 'li' + 'mîqât' + 1P + 'fe' + 'lemmâ' + PERF 3FS I. bab + 3MP + belirli 'racfe' + PERF 3MS I. bab + 'rabb' + 1S + 'lev' + PERF 2MS I. bab + PERF 2MS IV. bab + 3MP + 'min' + 'qabl' + 've' + 'iyyâ' + 'e' + IMPF 2MS IV. bab + 1P + 'bi' + 'mâ' + PERF 3MS I. bab + belirli çoğul 'sefîh' + 'min' + 1P + 'in' + 3FS + 'illâ' + 'fitne' + 2MS + IMPF 2MS IV. bab + 'bi' + 3FS + 'men' + IMPF 2MS I. bab + 've' + IMPF 2MS I. bab + 'men' + IMPF 2MS I. bab + 2MS + 'velî' + 1P + 'fe' + IMPV 2MS I. bab + 'li' + 1P + 've' + IMPV 2MS I. bab + 1P + 've' + 2MS + 'xayr' + belirli çoğul etken ortaç 'ğâfir'",
 "ölçüm edim soru, emir, şart, kip COND 1 · IMPV 2 · INTG 1 · NEG 1 · RES 1; 1P 6 · 1S 2 · 2MS 14 · 3FS 3 · 3MP 2 · 3MS 4; bab I. bab ×9 · IV. bab ×3 · VIII. bab ×1",
 "Ölçüm COND 1: 'lev' (12. kelime); IMPV 2: 'fe'ğfir' (36. kelime; 'ğfir'), 've'rhamnâ' (38. kelime; 'rham'); INTG 1: 'e-tuhlikunâ' (18. kelime; 'e'); NEG 1: 'in' (23. kelime); RES 1: 'illâ' (25. kelime); ölçüm biçim HASR; 've'xtâra' (1.) kelimesindeki 've' CONJ; 'fe-lemmâ' (7.) kelimesindeki 'fe' REM ve 'lemmâ' T; 've iyyâye' (17.) kelimesindeki 've' CONJ; 'bimâ' (19.) kelimesindeki 'mâ' REL; 'men' (29., 32.) REL; 've tehdî' (31.) kelimesindeki 've' CONJ; 'fe'ğfir' (36.) kelimesindeki 'fe' REM; 've'rhamnâ' (38.) ve 've ente' (39.) kelimelerindeki 've' CONJ (okuma). ",
 "Lafız yok; Rab 11. sırada (ölçüm rab z=0,20); ölçüm '{{esmâ وَلِيّ 35. sırada, ORTA konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET ton cemâl' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el EVET — ölçümle uyuşmuyor, tam okuma sonu); esma_el kaydı 'ilahi' — 'ente veliyyunâ', kural 'zamirin haberi → ilahi' (Rab; muhatap 'ente') (okuma); ölçüm '{{" + _AK1 + "}}' — satır aynen. Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak n, z=3,04); n=41 (n z=3,04); ölçüm '{{sayı işareti سَبْع}}' — satır aynen; ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:154 ن → 7:155 ن); ölçüm '{{simetri \\[6, 12, 29, 2\\]}}' — satır aynen; ölçüm '{{harf 174 → harf3 167, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 2}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) خير ×2 ('ve'xtâra' 1. / 'xayru' 40. kelime); شيأ ×3 ('şi'te' 13. / 'teşâ'u' 30. / 'teşâ'u' 33. kelime); غفر ×2 ('fe'ğfir' 36. / 'l-ğâfirîn' 41. kelime); هلك ×2 ('ehlektehum' 14. / 'e-tuhlikunâ' 18. kelime) (okuma). ",
 cumle(say('say 7:155 1-6', "ve'xtâra mûsâ qavmehû seb'îne raculen li-mîqâtinâ", True), say('say 7:155 7-9', "fe-lemmâ exazethumu'r-racfetu", True), say('say 7:155 12-17', "lev şi'te ehlektehum min qablu ve iyyâye", True), say('say 7:155 18-22', "e-tuhlikunâ bimâ fe'ale's-sufehâ'u minnâ", True), say('say 7:155 18-20', "e-tuhlikunâ bimâ fe'ale", True), say('dizi 7 155 18 20', "ehleke mâ fe'ale"), say('say 7:155 23-26', "in hiye illâ fitnetuke", True))
 + ' ' + cumle(say('say 7:155 27-33', "tudillu bihâ men teşâ'u ve tehdî men teşâ'u", True), say('say 7:155 34-35', "ente veliyyunâ", True), say('say 7:155 36-38', "fe'ğfir lenâ ve'rhamnâ", True), say('say 7:155 36-39', "fe'ğfir lenâ ve'rhamnâ ve ente", True), say('dizi 7 155 36 38', "ğafera _ rahime"), say('dizi 7 155 36 40', "ğafera _ rahime _ xayr"), say('say 7:155 39-40', "ve ente xayru", True), say('dizi 7 155 39 40', "_ xayr"), say('say 7:155 39-41', "ve ente xayru'l-ğâfirîn", True)),
 "Ölçüm xref 23:109, 23:118 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıpları: 'ğafera _ rahime' süzgeç GEÇMEZ, 'ehleke mâ fe'ale' süzgeç GEÇMEZ.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + özel ad + izafet + sayı + nekre + 'li' + izafet + 'fe' + 'lemmâ' + PERF + belirli + PERF + izafet + 'lev' + PERF + PERF + 'min' + 'qabl' + 've' + zamir + 'e' + IMPF + 'bi' + 'mâ' + PERF + belirli + 'min' + 'in' + zamir + 'illâ' + izafet + IMPF + 'bi' + 'men' + IMPF + 've' + IMPF + 'men' + IMPF + zamir + izafet + 'fe' + IMPV + 'li' + 've' + IMPV + 've' + zamir + izafet + belirli", "soru, emir, şart; COND ('lev' 12. kelime), IMPV ('fe'ğfir' 36. ve 've'rhamnâ' 38. kelime), INTG ('e-tuhlikunâ' 18. kelime), NEG ('in' 23. kelime), RES ('illâ' 25. kelime)", "23:109 ve 23:118 eşi, خير ×2, شيأ ×3, غفر ×2, هلك ×2", "1P 6 · 1S 2 · 2MS 14 · 3FS 3 · 3MP 2 · 3MS 4, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (2. kelime; ölçüm rol fail), adsız 'raculen' (5. kelime)", "Mûsâ'nın buluşma vakti için kavminden yetmiş adam seçişi; sarsıntı yakalayınca Rabbine yakarışı; beyinsizlerin yaptığı yüzünden helâk edilmemeyi, bağış ve merhamet isteyişi", "'rabbi lev şi'te ehlektehum min qablu ve iyyâye e-tuhlikunâ bimâ fe'ale's-sufehâ'u minnâ in hiye illâ fitnetuke tudillu bihâ men teşâ'u ve tehdî men teşâ'u ente veliyyunâ fe'ğfir lenâ ve'rhamnâ ve ente xayru'l-ğâfirîn' (söz içi, 11-41. kelime; ayet sonunda kapanmıyor)",
 "söz açılır (11. kelime); şart → cevap (ayet içi; COND 'lev' 12. kelime: 'şi'te' / 'ehlektehum' (14. kelime)); REM sapması 7:155 (36. kelime) — söz içi 'fe', emir cümlesi başı; muhatap 2MS (ayet içi, 'şi'te' 13. kelime); şahıs geçişi 3 → 2 (ayetler arası); edim geçişi haber → soru, emir, şart (ayetler arası)")
D[156] = blok(156, "ve'ktub lenâ fî hâzihi'd-dunyâ haseneten ve fi'l-âxirati innâ hudnâ ileyk qâle 'azâbî usîbu bihî men eşâ'u ve rahmetî vesi'at kulle şey'in fe-se-ektubuhâ li'llezîne yetteqûne ve yu'tûne'z-zekâte ve'llezîne hum bi-âyâtinâ yu'minûn",
 "'ve' + IMPV 2MS I. bab + 'li' + 1P + 'fî' + 'hâ' + 'zâ' + belirli 'dunyâ' + nekre 'hasene' + 've' + 'fî' + belirli 'âxir' + 'inne' + 1P + PERF 1P I. bab + 'ilâ' + 2MS + PERF 3MS I. bab + ''azâb' + 1S + IMPF 1S IV. bab + 'bi' + 3MS + 'men' + IMPF 1S I. bab + 've' + 'rahme' + 1S + PERF 3FS I. bab + 'kull' + nekre 'şey'' + 'fe' + 'se' + IMPF 1S I. bab + 3FS + 'li' + 'llezî' + IMPF 3MP VIII. bab + 've' + IMPF 3MP IV. bab + belirli 'zekâ' + 've' + 'llezî' + 3MP + 'bi' + çoğul 'âye' + 1P + IMPF 3MP IV. bab",
 "ölçüm edim emir, kip FUT 1 · IMPV 1; 1P 5 · 1S 5 · 2MS 2 · 3FS 2 · 3MP 7 · 3MS 2; bab I. bab ×6 · IV. bab ×3 · VIII. bab ×1",
 "Ölçüm FUT 1: 'fe-se-ektubuhâ' (22. kelime; 'se'); IMPV 1: 've'ktub' (1. kelime; 'ktub'); ölçüm biçim DIKKAT; 've'ktub' (1.) ve 've fi'l-âxirati' (7.) kelimelerindeki 've' CONJ; 'hâzihi' (4.) ATT ve DEM; 'innâ' (9.) ACC; 'men' (16.) REL; 've rahmetî' (18.) kelimesindeki 've' CONJ; 'fe-se-ektubuhâ' (22.) kelimesindeki 'fe' REM; 'li'llezîne' (23.) REL; 've yu'tûne' (25.) ve 've'llezîne' (27.) kelimelerindeki 've' CONJ (okuma). ",
 "Lafız yok, Rab yok; ölçüm '{{esmâ آخِر 8. sırada, ORTA konum, MÜHÜRSÜZ}}' — satır aynen; " + ES + " Esmâ adı 've fi'l-âxirati' (8. kelime) — esma_el 'esmâ adı esmâ dışı göndergeyle → degil' (âhiret günü) (okuma); aktör yok (ölçüm). Ölçüm '{{yıldız ★}}' — satır aynen (kaynak n, z=1,87); n=30 (n z=1,87); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:155 ن → 7:156 ن); ölçüm '{{simetri \\[3, 1, 22, 1\\]}}' — satır aynen; ölçüm '{{harf 137 → harf3 130, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 4}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) شيأ ×2 ('eşâ'u' 17. / 'şey'in' 21. kelime); كتب ×2 ('ve'ktub' 1. / 'fe-se-ektubuhâ' 22. kelime) (okuma). ",
 cumle(say('say 7:156 1-8', "ve'ktub lenâ fî hâzihi'd-dunyâ haseneten ve fi'l-âxirati", True), say('say 7:156 5-6', "d-dunyâ haseneten", True), say('dizi 7 156 5 6', "dunyâ hasene"), say('say 7:156 5-8', "d-dunyâ haseneten ve fi'l-âxirati", True), say('dizi 7 156 5 8', "dunyâ hasene fî âxir"), say('say 7:156 9-11', "innâ hudnâ ileyk", True), say('say 7:156 13-17', "'azâbî usîbu bihî men eşâ'u", True))
 + ' ' + cumle(say('say 7:156 18-21', "ve rahmetî vesi'at kulle şey'in", True), say('say 7:156 19-21', "vesi'at kulle şey'in", True), say('dizi 7 156 19 21', "vesi'a kull şey'"), say('say 7:156 20-21', "kulle şey'in", True), say('say 7:156 22-30', "fe-se-ektubuhâ li'llezîne yetteqûne ve yu'tûne'z-zekâte ve'llezîne hum bi-âyâtinâ yu'minûn", True)),
 "Ölçüm xref 2:201, 16:122, 20:98, 40:7 (emsal olarak basıldı).", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + IMPV + 'li' + zamir + 'fî' + 'hâ' + 'zâ' + belirli + nekre + 've' + 'fî' + belirli + 'inne' + PERF + 'ilâ' + zamir + PERF + izafet + IMPF + 'bi' + zamir + 'men' + IMPF + 've' + izafet + PERF + 'kull' + nekre + 'fe' + 'se' + IMPF + 'li' + 'llezî' + IMPF + 've' + IMPF + belirli + 've' + 'llezî' + zamir + 'bi' + izafet + IMPF", "emir; FUT ('fe-se-ektubuhâ' 22. kelime), IMPV ('ve'ktub' 1. kelime)", "2:201, 16:122, 20:98 ve 40:7 eşi, شيأ ×2, كتب ×2", "1P 5 · 1S 5 · 2MS 2 · 3FS 2 · 3MP 7 · 3MS 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "Mûsâ'nın dünya ve âhiret için iyilik dileyişi; Rabbin azabını dilediğine eriştirmesi, rahmetinin her şeyi kuşatışı ve onu sakınanlara, zekât verenlere ve âyetlere inananlara yazışı", "söz sürüyor (7:155 11. kelimeden, 1-11. kelime); ''azâbî usîbu bihî men eşâ'u ve rahmetî vesi'at kulle şey'in fe-se-ektubuhâ li'llezîne yetteqûne ve yu'tûne'z-zekâte ve'llezîne hum bi-âyâtinâ yu'minûn' (söz içi, 13-30. kelime)",
 "bölüm kapanışı; söz kapanır (11. kelime); söz açılır (13. kelime); söz kapanır (30. kelime — ayet sonu); REM sapması 7:156 (22. kelime) — söz içi 'fe', gelecek cümlesi başı; muhatap 2MS (ayet içi, 've'ktub' 1. kelime); şahıs sayısında toplam farkı (1. şahıs 10 · 3. şahıs 11 — kelime başına 9 / 8; ölçüm baskın 3); şahıs geçişi 2 → 3 (ayetler arası); edim geçişi soru, emir, şart → emir (ayetler arası)")
out = ['# ── blok 7:155-156 (2026-12-01) ──', 'MEAL40 = {']
for n in range(155, 157):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M40 = {']
for n in range(155, 157):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL40); M.update(M40)']
open('/home/claude/yamalar/metin_7_155_156.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
