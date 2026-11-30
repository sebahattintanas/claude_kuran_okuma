# sûre 7 blok 36 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b36/say2.txt'
os.environ['OLC'] = '/home/claude/b36/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b36')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'Denizi geçiş; Mûsâ'nın buluşması; levhalar' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol fail\+konusan\+meful\) · adlı .*?rol fail\+konusan\+meful\) · adlı .*?rol mecrur\)', _OL[0]).group(0))
_AK2 = _esc(re.search(r'aktör: adlı .*?rol fail\) · adlı .*?rol fail\)', _OL[1]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[142] = ("konuşan 1P (adsız; 've vâ'adnâ', 've etmemnâhâ' — 1. ve 5. kelime); 'hâ' 3FS eki (adsız; gönderge 'leyleten' 4. kelime, 5. kelime); 'fe-temme' 3MS (fiil uyumu; 7. kelime — fail 8. kelime); 'rabbihî' 3MS eki (adsız; gönderge 'mûsâ' 2. kelime, 9. kelime); 've qâle' 3MS (fiil uyumu; 12. kelime — fail 13. kelime); 'li-exîhi' 3MS eki (adsız; gönderge 'mûsâ' 13. kelime, 14. kelime); "
          "muhatap 2MS (adsız; söz içi; 'xlufnî', 've aslih', 'tettebi'' — 16., 19. ve 21. kelime); konuşan 1S eki (adsız; söz içi; 'xlufnî', 'qavmî' — 16. ve 18. kelime)")
T[143] = ("'câ'e' 3MS (fiil uyumu; 2. kelime — fail 3. kelime); konuşan 1P eki (adsız; 'li-mîqâtinâ' — 4. kelime); 've kellemehû' 3MS (fiil uyumu; 5. kelime — fail 6. kelime); 've kellemehû', 'rabbuhû' 3MS eki (adsız; gönderge 'mûsâ' 3. kelime — 5. ve 6. kelime); 'qâle' 3MS (adsız; gönderge 'mûsâ' 3. kelime, 7. kelime); "
          "konuşan 1S (adsız; söz içi; 'rabbi', 'erinî', 'enzur' — 8., 9. ve 10. kelime); muhatap 2MS (adsız; söz içi; 'erinî', 'ileyk' — 9. ve 11. kelime); 'qâle' 3MS (adsız; gönderge 'rabbuhû' 6. kelime, 12. kelime); muhatap 2MS (adsız; söz içi; 'terânî', 'nzur', 'terânî' — 14., 16. ve 23. kelime); konuşan 1S eki (adsız; söz içi; 'terânî', 'terânî' — 14. ve 23. kelime); "
          "'steqarra' 3MS (adsız; söz içi; gönderge 'l-cebeli' 18. kelime, 20. kelime); 'tecellâ' 3MS (fiil uyumu; 25. kelime — fail 26. kelime); 'rabbuhû' 3MS eki (adsız; gönderge 'mûsâ' 3. kelime, 26. kelime); 'ce'alehû' 3MS (adsız; gönderge 'rabbuhû' 26. kelime, 28. kelime); 'mekânehû', 'ce'alehû' 3MS eki (adsız; gönderge 'l-cebeli' 18. ve 27. kelime — 21. ve 28. kelime); "
          "'ve xarra' 3MS (fiil uyumu; 30. kelime — fail 31. kelime); 'efâqa', 'qâle' 3MS (adsız; gönderge 'mûsâ' 31. kelime — 34. ve 35. kelime); muhatap 2MS eki (adsız; söz içi; 'subhâneke', 'ileyke' — 36. ve 38. kelime); konuşan 1S (adsız; söz içi; 'tubtu', 'ene' — 37. ve 39. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 141
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[142] = blok(142, "ve vâ'adnâ mûsâ selâsîne leyleten ve etmemnâhâ bi-'aşrin fe-temme mîqâtu rabbihî erba'îne leyleten ve qâle mûsâ li-exîhi hârûne'xlufnî fî qavmî ve aslih ve lâ tettebi' sebîle'l-mufsidîn",
 "'ve' + PERF 1P III. bab + 1P + özel ad 'mûsâ' + çoğul 'selâs' + nekre 'leyle' + 've' + PERF 1P IV. bab + 1P + 3FS + 'bi' + nekre ''aşr' + 'fe' + PERF 3MS I. bab + 'mîqât' + 'rabb' + 3MS + çoğul 'erba'' + nekre 'leyle' + 've' + PERF 3MS I. bab + özel ad 'mûsâ' + 'li' + 'ax' + 3MS + özel ad 'hârûn' + IMPV 2MS I. bab + 1S + 'fî' + 'qavm' + 1S + 've' + IMPV 2MS IV. bab + 've' + 'lâ' + IMPF 2MS VIII. bab + 'sebîl' + belirli çoğul 'mufsid'",
 "ölçüm edim emir, yasak, kip IMPV 2 · PRO 1; 1P 4 · 1S 2 · 2MS 3 · 3FS 1 · 3MS 4; bab I. bab ×3 · III. bab ×1 · IV. bab ×2 · VIII. bab ×1",
 "Ölçüm IMPV 2: 'xlufnî' (16. kelime), 've aslih' (19. kelime); PRO 1: 've lâ' (20. kelime; 'lâ'); ölçüm biçim NEHY; 've vâ'adnâ' (1.) kelimesindeki 've' CONJ; 've etmemnâhâ' (5.) kelimesindeki 've' CONJ; 'fe-temme' (7.) kelimesindeki 'fe' REM; 've qâle' (12.) kelimesindeki 've' CONJ; 've aslih' (19.) kelimesindeki 've' CONJ; 've lâ' (20.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok; Rab 9. sırada (ölçüm rab z=0,60); esmâ yok (ölçüm); ölçüm '{{" + _AK1 + "}}' — satır aynen; " + ES + " Ölçüm '{{yıldız yok}}' — satır aynen; n=23 (n z=1,12); ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:141 م → 7:142 ن); ölçüm '{{harf 110 → harf3 104, isaret 6}}' — satır aynen; ölçüm '{{dış düğüm 0}}' — satır aynen; ölçüm '{{sayı işareti ثَلاث, عَشْر, أَرْبَع}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) تمم ×2 ('etmemnâhâ' 5. / 'temme' 7. kelime); ليل ×2 ('leyleten' 4. / 'leyleten' 11. kelime) (okuma). ",
 cumle(say('say 7:142 1-4', "ve vâ'adnâ mûsâ selâsîne leyleten", True), say('say 7:142 5-6', "ve etmemnâhâ bi-'aşrin", True), say('say 7:142 7-11', "fe-temme mîqâtu rabbihî erba'îne leyleten", True), say('say 7:142 10-11', "erba'îne leyleten", True), say('dizi 7 142 10 11', "erba' leyle"))
 + ' ' + cumle(say('say 7:142 12-15', "ve qâle mûsâ li-exîhi hârûne", True), say('say 7:142 12-13', "ve qâle mûsâ", True), say('say 7:142 16-19', "xlufnî fî qavmî ve aslih", True), say('say 7:142 20-23', "ve lâ tettebi' sebîle'l-mufsidîn", True), say('say 7:142 20-21', "ve lâ tettebi'", True)),
 "Ölçüm xref yok.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + PERF + özel ad + 'selâs' + nekre + 've' + PERF + 'bi' + nekre + 'fe' + PERF + izafet + 'erba'' + nekre + 've' + PERF + özel ad + 'li' + izafet + özel ad + IMPV + 'fî' + izafet + 've' + IMPV + 've' + 'lâ' + IMPF + izafet + belirli", "emir, yasak; IMPV ('xlufnî' 16. kelime, 've aslih' 19. kelime), PRO ('ve lâ' 20. kelime)", "تمم ×2, ليل ×2", "1P 4 · 1S 2 · 2MS 3 · 3FS 1 · 3MS 4, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (2. kelime; ölçüm rol fail+konusan+meful), 'mûsâ' (13. kelime; ölçüm rol fail+konusan+meful), 'hârûne' (15. kelime; ölçüm rol mecrur)", "Mûsâ ile otuz gecelik buluşmanın on geceyle kırk geceye tamamlanışı; Mûsâ'nın Hârûn'u kavminde yerine bırakışı ve öğüdü", "'xlufnî fî qavmî ve aslih ve lâ tettebi' sebîle'l-mufsidîn' (söz içi, 16-23. kelime)",
 "söz açılır (16. kelime); söz kapanır (23. kelime, ayet içi); muhatap 2MS (ayet içi, 'xlufnî' 16. kelime); şahıs sayısında toplam farkı (1. şahıs 6 · 3. şahıs 5 — kelime başına 4 / 5; ölçüm baskın 1); şahıs geçişi 3 → 1 (ayetler arası); edim geçişi haber → emir, yasak (ayetler arası)", k="K1 'leyle' (4. kelime), 'leyle' (11. kelime).")
D[143] = blok(143, "ve lemmâ câ'e mûsâ li-mîqâtinâ ve kellemehû rabbuhû qâle rabbi erinî enzur ileyk qâle len terânî ve lâkini'nzur ile'l-cebeli fe-ini'steqarra mekânehû fe-sevfe terânî fe-lemmâ tecellâ rabbuhû li'l-cebeli ce'alehû dekken ve xarra mûsâ sa'iqan fe-lemmâ efâqa qâle subhâneke tubtu ileyke ve ene evvelu'l-mu'minîn",
 "'ve' + 'lemmâ' + PERF 3MS I. bab + özel ad 'mûsâ' + 'li' + 'mîqât' + 1P + 've' + PERF 3MS II. bab + 3MS + 'rabb' + 3MS + PERF 3MS I. bab + 'rabb' + 1S + IMPV 2MS IV. bab + 1S + IMPF 1S I. bab + 'ilâ' + 2MS + PERF 3MS I. bab + 'len' + IMPF 2MS I. bab + 1S + 've' + 'lâkin' + IMPV 2MS I. bab + 'ilâ' + belirli 'cebel' + 'fe' + 'in' + PERF 3MS X. bab + 'mekân' + 3MS + 'fe' + 'sevfe' + IMPF 2MS I. bab + 1S + 'fe' + 'lemmâ' + PERF 3MS I. bab + 'rabb' + 3MS + 'li' + belirli 'cebel' + PERF 3MS I. bab + 3MS + nekre 'dekk' + 've' + PERF 3MS I. bab + özel ad 'mûsâ' + nekre 'sa'iq' + 'fe' + 'lemmâ' + PERF 3MS IV. bab + PERF 3MS I. bab + 'subhân' + 2MS + PERF 1S I. bab + 1S + 'ilâ' + 2MS + 've' + 1S + 'evvel' + belirli çoğul 'mu'min'",
 "ölçüm edim emir, şart, kip COND 1 · FUT 1 · IMPV 2 · NEG 1; 1P 1 · 1S 8 · 2MS 7 · 3MS 15; bab I. bab ×12 · II. bab ×1 · IV. bab ×2 · X. bab ×1",
 "Ölçüm COND 1: 'fe-ini' (19. kelime; 'in'); FUT 1: 'fe-sevfe' (22. kelime; 'sevfe'); IMPV 2: 'erinî' (9. kelime), 'nzur' (16. kelime); NEG 1: 'len' (13. kelime); 've lemmâ' (1.) kelimesindeki 've' REM ve 'lemmâ' T; 've kellemehû' (5.) kelimesindeki 've' CONJ; 've lâkini' (15.) kelimesindeki 've' REM ve 'lâkin' AMD; 'fe-ini' (19.) kelimesindeki 'fe' REM; 'fe-sevfe' (22.) kelimesindeki 'fe' RSLT; 'fe-lemmâ' (24.) kelimesindeki 'fe' REM ve 'lemmâ' T; 've xarra' (30.) kelimesindeki 've' CONJ; 'fe-lemmâ' (33.) kelimesindeki 'fe' REM ve 'lemmâ' T; 've ene' (39.) kelimesindeki 've' CONJ (okuma). ",
 "Lafız yok; Rab 6., 8. ve 26. sırada (ölçüm rab z=1,24); ölçüm '{{esmâ مُؤْمِن 41. sırada, SON konum, MÜHÜRSÜZ}}' — satır aynen; esma_kayit çıktısı 'mühür EVET (ÇİFT) ton karma' — ölçüm MÜHÜRSÜZ ile uyuşmuyor (araç tanımı farkı; muhur_el hayır — ölçümle uyuşuyor); esmâ adları 'evvelu'l-mu'minîn' (40-41. kelime) — esma_el 'esmâ adı esmâ dışı göndergeyle → degil' (inananların öncüsü — Mûsâ'nın kendi nitelemesi) (okuma); ölçüm '{{" + _AK2 + "}}' — satır aynen; Ölçüm '{{yıldız ★★★}}' — satır aynen (kaynak n, z=3,04); n=41 (n z=3,04); ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:142 ن → 7:143 ن); ölçüm '{{simetri \\[6, 13, 22, 2\\]}}' — satır aynen; ölçüm '{{harf 174 → harf3 163, isaret 11}}' — satır aynen; ölçüm '{{dış düğüm 4}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) جبل ×2 ('l-cebeli' 18. / 'l-cebeli' 27. kelime); رأي ×3 ('erinî' 9. / 'terânî' 14. / 'terânî' 23. kelime); ربب ×3 ('rabbuhû' 6. / 'rabbi' 8. / 'rabbuhû' 26. kelime); قول ×3 ('qâle' 7. / 'qâle' 12. / 'qâle' 35. kelime); نظر ×2 ('enzur' 10. / 'nzur' 16. kelime) (okuma). ",
 cumle(say('say 7:143 1-6', "ve lemmâ câ'e mûsâ li-mîqâtinâ ve kellemehû rabbuhû", True), say('say 7:143 1-2', "ve lemmâ câ'e", True), say('say 7:143 6-8', "rabbuhû qâle rabbi", True), say('dizi 7 143 6 8', "rabb qâle rabb"), say('say 7:143 7-8', "qâle rabbi", True), say('say 7:143 8-9', "rabbi erinî", True), say('dizi 7 143 8 9', "rabb eray"), say('say 7:143 7-11', "qâle rabbi erinî enzur ileyk", True), say('say 7:143 9-11', "erinî enzur ileyk", True))
 + ' ' + cumle(say('say 7:143 12-14', "qâle len terânî", True), say('say 7:143 12-13', "qâle len", True), say('say 7:143 13-14', "len terânî", True), say('say 7:143 15-18', "ve lâkini'nzur ile'l-cebeli", True), say('say 7:143 19-23', "fe-ini'steqarra mekânehû fe-sevfe terânî", True), say('say 7:143 19-21', "fe-ini'steqarra mekânehû", True), say('say 7:143 22-23', "fe-sevfe terânî", True), say('say 7:143 24-29', "fe-lemmâ tecellâ rabbuhû li'l-cebeli ce'alehû dekken", True), say('say 7:143 30-32', "ve xarra mûsâ sa'iqan", True))
 + ' ' + cumle(say('say 7:143 33-35', "fe-lemmâ efâqa qâle", True), say('say 7:143 35-36', "qâle subhâneke", True), say('say 7:143 36-41', "subhâneke tubtu ileyke ve ene evvelu'l-mu'minîn", True), say('say 7:143 37-38', "tubtu ileyke", True), say('say 7:143 39-41', "ve ene evvelu'l-mu'minîn", True), say('say 7:143 39-40', "ve ene evvelu", True), say('say 7:143 40-41', "evvelu'l-mu'minîn", True)),
 "Ölçüm xref 2:260 (emsal olarak basıldı), 3:38 (emsal olarak basıldı), okunmuş 2 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: yok — ayetler arası: yok",
 "'ve' + 'lemmâ' + PERF + özel ad + 'li' + izafet + 've' + PERF + izafet + PERF + izafet + IMPV + IMPF + 'ilâ' + PERF + 'len' + IMPF + 've' + 'lâkin' + IMPV + 'ilâ' + belirli + 'fe' + 'in' + PERF + izafet + 'fe' + 'sevfe' + IMPF + 'fe' + 'lemmâ' + PERF + izafet + 'li' + belirli + PERF + nekre + 've' + PERF + özel ad + nekre + 'fe' + 'lemmâ' + PERF + PERF + izafet + PERF + 'ilâ' + 've' + zamir + izafet + belirli", "emir, şart; COND ('fe-ini' 19. kelime), FUT ('fe-sevfe' 22. kelime), IMPV ('erinî' 9. kelime, 'nzur' 16. kelime), NEG ('len' 13. kelime)", "2:260 eşi, 3:38 eşi, جبل ×2, رأي ×3, ربب ×3, قول ×3, نظر ×2", "1P 1 · 1S 8 · 2MS 7 · 3MS 15, sahset ['1', '2', '3'], iltifât 0",
 "aktör adlı 'mûsâ' (3. kelime; ölçüm rol fail), 'mûsâ' (31. kelime; ölçüm rol fail)", "Mûsâ'nın buluşma vaktine gelişi ve Rabbinin onunla konuşması; görme isteği ve cevabı; dağa tecelli, dağın darmadağın oluşu ve Mûsâ'nın bayılışı; ayılınca tenzih ve tövbe", "'rabbi erinî enzur ileyk' (söz içi, 8-11. kelime); 'len terânî ve lâkini'nzur ile'l-cebeli fe-ini'steqarra mekânehû fe-sevfe terânî' (söz içi, 13-23. kelime); 'subhâneke tubtu ileyke ve ene evvelu'l-mu'minîn' (söz içi, 36-41. kelime)",
 "söz açılır (8. kelime); söz kapanır (11. kelime, ayet içi); söz açılır (13. kelime); söz kapanır (23. kelime, ayet içi); söz açılır (36. kelime); şart → cevap (ayet içi; COND 'in' 19. kelime: 'steqarra mekânehû' / 'fe-sevfe' (22. kelime)); muhatap 2MS (ayet içi, 'rabbi' 8. kelime — nida); şahıs geçişi 1 → 3 (ayetler arası); edim geçişi emir, yasak → emir, şart (ayetler arası)", k="K1 'l-cebeli' (18. kelime), 'l-cebeli' (27. kelime).")
out = ['# ── blok 7:142-143 (2026-11-30) ──', 'MEAL36 = {']
for n in range(142, 144):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M36 = {']
for n in range(142, 144):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL36); M.update(M36)']
open('/home/claude/yamalar/metin_7_142_143.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
