# sûre 7 blok 50 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b50/say2.txt'
os.environ['OLC'] = '/home/claude/b50/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
sys.path.insert(0, '/home/claude/b50')
from sayim import say
from kes import kes
from meal import M as MEAL

BOLUM = "'En güzel isimler; mühlet; saat' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]

def cumle(*parts):
    return '; '.join(parts) + '.'

ES = "esma_kayit çıktısı 'mühür hayır' (uyuşuyor)."
T = {}
T[187] = ("'yes'elûneke', 'yes'elûneke' 3MP (adsız; tartışmalı; gönderge 7:182 1. kelime — 1. ve 24. kelime); muhatap 2MS eki (adsız; 'yes'elûneke', 'yes'elûneke', 'ke-enneke' — 1., 24. ve 25. kelime); 'mursâhâ' 3FS eki (adsız; gönderge 's-sâ'ati' 3. kelime — 5. kelime); muhatap 2MS (adsız; 'qul', 'qul' — 6. ve 28. kelime); "
          "''ilmuhâ', ''ilmuhâ' 3FS eki (adsız; söz içi; gönderge 's-sâ'ati' 3. kelime — 8. ve 30. kelime); konuşan 1S eki (adsız; söz içi; 'rabbî' — 10. kelime); 'yucellîhâ' 3MS (adsız; söz içi; gönderge 'rabbî' 10. kelime, 12. kelime); 'yucellîhâ', 'li-vaqtihâ' 3FS eki (adsız; söz içi; gönderge 's-sâ'ati' 3. kelime — 12. ve 13. kelime); 'huve' 3MS zamiri (adsız; söz içi; gönderge 'rabbî' 10. kelime — 15. kelime); "
          "'sequlet', 'te'tîkum' 3FS (adsız; söz içi; gönderge 's-sâ'ati' 3. kelime — 16. ve 21. kelime); muhatap 2MP eki (adsız; söz içi; 'te'tîkum' — 21. kelime); ''anhâ' 3FS eki (adsız; gönderge 's-sâ'ati' 3. kelime — 27. kelime); 'ya'lemûn' 3MP (adsız; söz içi; gönderge 'n-nâsi' 35. kelime, 37. kelime)")
T[188] = ("muhatap 2MS (adsız; 'qul' — 1. kelime); konuşan 1S (adsız; söz içi; 'emliku', 'kuntu', 'a'lemu', 'le-steksertu' — 3., 13., 14. ve 16. kelime); konuşan 1S eki (adsız; söz içi; 'li-nefsî', 'messeniye' — 4. ve 20. kelime); 'şâ'a' 3MS (fiil uyumu; söz içi; 10. kelime — fail 11. kelime); "
          "'messeniye' 3MS (fiil uyumu; söz içi; 20. kelime — fail 21. kelime); konuşan 1S zamiri (adsız; söz içi; 'ene' — 23. kelime); 'yu'minûn' 3MP (adsız; söz içi; tartışmalı; sayı uyumsuz; gönderge 'qavmin' 27. kelime, 28. kelime)")

def blok(n, tr, zin, olc, kip, oz, ikile, says, xref, nak, karsit, d1, d2, d3, d4, a1x, a2, a3, a4, k='—', b='—'):
    i = n - 186
    return ("◇ '" + tr + "' — " + zin + " (" + olc + "). " + oz.replace('{{', '{{%d|' % i) + " " + kip + ikile + T[n] + " (okuma). " + says + " " + xref + " " + nak + " Karşıt çift (aday 1039, okuma): " + karsit + ".",
            "◈K — " + k, "◈B — " + b, "◈D — D1 " + d1 + "; D2 " + d2 + "; D3 " + d3 + "; D4 " + d4 + ".",
            "◈A — A1 " + T[n] + "; " + a1x + "; A2 " + a2 + "; A3 " + a3 + "; A4 " + BOLUM + "; " + a4 + ".")

D = {}
D[187] = blok(187, "yes'elûneke 'ani's-sâ'ati eyyâne mursâhâ qul innemâ 'ilmuhâ 'inde rabbî lâ yucellîhâ li-vaqtihâ illâ huve sequlet fi's-semâvâti ve'l-ardi lâ te'tîkum illâ bağteten yes'elûneke ke-enneke hafiyyun 'anhâ qul innemâ 'ilmuhâ 'inda'llâhi ve lâkinne eksera'n-nâsi lâ ya'lemûn",
 "IMPF 3MP I. bab + 2MS + ''an' + belirli 'sâ'a' + 'eyyân' + edilgen ortaç 'mursâ' + 3FS + IMPV 2MS I. bab + 'inne' + 'mâ' + ''ilm' + 3FS + ''ind' + 'rabb' + 1S + 'lâ' + IMPF 3MS II. bab + 3FS + 'li' + 'vaqt' + 3FS + 'illâ' + 3MS + PERF 3FS I. bab + 'fî' + belirli çoğul 'semâ'' + 've' + belirli 'ard' + 'lâ' + IMPF 3FS I. bab + 2MP + 'illâ' + nekre 'bağte' + IMPF 3MP I. bab + 2MS + 'ke-enne' + 2MS + nekre 'hafiyy' + ''an' + 3FS + IMPV 2MS I. bab + 'inne' + 'mâ' + ''ilm' + 3FS + ''ind' + özel ad 'allâh' + 've' + 'lâkinne' + 'ekser' + belirli çoğul 'nâs' + 'lâ' + IMPF 3MP I. bab",
 "ölçüm edim soru, emir, kip IMPV 2 · INTG 1 · NEG 3 · RES 2; 1S 1 · 2MP 1 · 2MS 5 · 3FS 8 · 3MP 6 · 3MS 2; bab I. bab ×7 · II. bab ×1",
 "Ölçüm IMPV 2: 'qul' (6. ve 28. kelime); INTG 1: 'eyyâne' (4. kelime); NEG 3: 'lâ' (11., 20. ve 36. kelime); RES 2: 'illâ' (14. ve 22. kelime); ölçüm biçim HASR; 'innemâ' (7. ve 29.) ACC ve PREV; 'ke-enneke' (25.) ACC; 've lâkinne' (33.) kelimesindeki 've' REM ve 'lâkinne' ACC (okuma). ",
 "Allah lafzı 32. sırada (ölçüm allah z=0,01); Rab 10. sırada (ölçüm rab z=0,25); esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★★}}' — satır aynen (kaynak n, z=2,61); n=37 (n z=2,61); ölçüm '{{sayı işareti أَكْثَر}}' — satır aynen; ölçüm '{{fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:186 ن → 7:187 ن); ölçüm '{{simetri \\[9, 6, 28, 3\\]}}' — satır aynen; ölçüm '{{harf 158 → harf3 151, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 4}}' — satır aynen.",
 "Kök ikilemesi (ölçüm) سأل ×2 ('yes'elûneke' 1. / 'yes'elûneke' 24. kelime); علم ×3 (''ilmuhâ' 8. / ''ilmuhâ' 30. / 'ya'lemûn' 37. kelime); عند ×2 (''inde' 9. / ''inda' 31. kelime); قول ×2 ('qul' 6. / 'qul' 28. kelime) (okuma). ",
 cumle(say('say 7:187 1-3', "yes'elûneke 'ani's-sâ'ati", True), say('say 7:187 4-5', "eyyâne mursâhâ", True), say('say 7:187 1-5', "yes'elûneke 'ani's-sâ'ati eyyâne mursâhâ", True), say('dizi 7 187 1 5', "se'ele 'an sâ'a eyyân mursâ"), say('say 7:187 7-10', "innemâ 'ilmuhâ 'inde rabbî", True), say('say 7:187 9-11', "'inde rabbî lâ", True), say('dizi 7 187 9 11', "'inde rabb lâ"), say('say 7:187 11-15', "lâ yucellîhâ li-vaqtihâ illâ huve", True), say('say 7:187 16-19', "sequlet fi's-semâvâti ve'l-ardi", True), say('say 7:187 18-20', "s-semâvâti ve'l-ardi lâ", True), say('dizi 7 187 18 20', "semâ' ard lâ"))
 + ' ' + cumle(say('say 7:187 20-23', "lâ te'tîkum illâ bağteten", True), say('say 7:187 24-27', "yes'elûneke ke-enneke hafiyyun 'anhâ", True), say('say 7:187 28-32', "qul innemâ 'ilmuhâ 'inda'llâhi", True), say('dizi 7 187 28 32', "qâle innemâ 'ilm 'inde allâh"), say('say 7:187 29-32', "innemâ 'ilmuhâ 'inda'llâhi", True), say('say 7:187 31-34', "'inda'llâhi ve lâkinne eksera", True), say('dizi 7 187 31 34', "'inde allâh lâkinne ekser"), say('say 7:187 33-37', "ve lâkinne eksera'n-nâsi lâ ya'lemûn", True)),
 "Ölçüm xref 79:42 (emsal olarak basıldı), okunmuş 3 ayet.", "Ölçüm nakarat3 kalıpları: ''inde allâh lâkinne ekser' süzgeç GEÇER, 'semâ' ard lâ' süzgeç GEÇMEZ, ''inde rabb lâ' süzgeç GEÇMEZ.", "ayet içi: 's-semâvâti' / 've'l-ardi' — ayetler arası: yok",
 "IMPF + ''an' + belirli + 'eyyâne' + edilgen ortaç + IMPV + 'inne' + 'mâ' + izafet + ''ind' + izafet + 'lâ' + IMPF + 'li' + izafet + 'illâ' + zamir + PERF + 'fî' + belirli + 've' + belirli + 'lâ' + IMPF + 'illâ' + nekre + IMPF + 'ke-enne' + nekre + ''an' + IMPV + 'inne' + 'mâ' + izafet + ''ind' + lafız + 've' + 'lâkinne' + izafet + belirli + 'lâ' + IMPF", "soru, emir; IMPV ('qul' 6. ve 28. kelime), INTG ('eyyâne' 4. kelime), NEG ('lâ' 11., 20. ve 36. kelime), RES ('illâ' 14. ve 22. kelime)", "79:42 eşi, 33:63 eşi; سأل ×2, علم ×3, عند ×2, قول ×2", "1S 1 · 2MP 1 · 2MS 5 · 3FS 8 · 3MP 6 · 3MS 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "saatin ne zaman geleceği sorusu; bilgisinin yalnız Rabbin katında oluşu, göklerde ve yerde ağırlığı ve ansızın gelişi", "'innemâ 'ilmuhâ 'inde rabbî lâ yucellîhâ li-vaqtihâ illâ huve sequlet fi's-semâvâti ve'l-ardi lâ te'tîkum illâ bağteten' (söz içi, 7-23. kelime); 'innemâ 'ilmuhâ 'inda'llâhi ve lâkinne eksera'n-nâsi lâ ya'lemûn' (söz içi, 29-37. kelime)",
 "söz açılır (7. kelime); söz kapanır (23. kelime, ayet içi); söz açılır (29. kelime); söz kapanır (37. kelime, ayet içi); muhatap 2MS (ayet içi, 'yes'elûneke' 1. kelime); muhatap geçişi 2MS → 2MP (ayet içi, 'te'tîkum' 21. kelime); muhatap geçişi 2MP → 2MS (ayet içi, 'yes'elûneke' 24. kelime); REM sapması 7:187 (33. kelime) — söz içi 've', istidrak cümlesi başı; şahıs geçişi 3 → 2 (ayetler arası); edim geçişi şart → soru, emir (ayetler arası)", k="K1 's-semâvâti' (18. kelime), 'l-ardi' (19. kelime); K2 's-sâ'ati' (3. kelime).", b="B1 'n-nâsi' (35. kelime).")
D[188] = blok(188, "qul lâ emliku li-nefsî nef'an ve lâ darran illâ mâ şâ'a'llâh ve lev kuntu a'lemu'l-ğaybe le-steksertu mine'l-xayri ve mâ messeniye's-sû'u in ene illâ nezîrun ve beşîrun li-qavmin yu'minûn",
 "IMPV 2MS I. bab + 'lâ' + IMPF 1S I. bab + 'li' + 'nefs' + 1S + nekre 'nef'' + 've' + 'lâ' + nekre 'darr' + 'illâ' + 'mâ' + PERF 3MS I. bab + özel ad 'allâh' + 've' + 'lev' + PERF 1S I. bab + 1S + IMPF 1S I. bab + belirli 'ğayb' + 'le' + PERF 1S X. bab + 1S + 'min' + belirli 'xayr' + 've' + 'mâ' + PERF 3MS I. bab + 1S + belirli 'sû'' + 'in' + 1S + 'illâ' + nekre 'nezîr' + 've' + nekre 'beşîr' + 'li' + nekre 'qavm' + IMPF 3MP IV. bab",
 "ölçüm edim emir, şart, kip COND 1 · EMPH 1 · IMPV 1 · NEG 4 · RES 1; 1S 9 · 2MS 1 · 3MP 2 · 3MS 2; bab I. bab ×6 · IV. bab ×1 · X. bab ×1",
 "Ölçüm COND 1: 've lev' (12. kelime; 'lev'); EMPH 1: 'le-steksertu' (16. kelime; 'le'); IMPV 1: 'qul' (1. kelime); NEG 4: 'lâ' (2. kelime), 've lâ' (6. kelime; 'lâ'), 've mâ' (19. kelime; 'mâ'), 'in' (22. kelime); RES 1: 'illâ' (24. kelime); ölçüm biçim HASR + ISTISNA; 'illâ' (8.) EXP; 'mâ' (9.) REL; 've lâ' (6.) ve 've mâ' (19.) kelimelerindeki 've' CONJ; 've lev' (12.) kelimesindeki 've' REM; 've beşîrun' (26.) kelimesindeki 've' CONJ (okuma). ",
 "Allah lafzı 11. sırada (ölçüm allah z=0,19); Rab yok; esmâ yok, aktör yok (ölçüm); " + ES + " Ölçüm '{{yıldız ★}}' — satır aynen (kaynak n, z=1,65); n=28 (n z=1,65); ölçüm '{{sayı işareti اسْتَكْثَرْ}}' — satır aynen; ölçüm '{{fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:187 ن → 7:188 ن); ölçüm '{{simetri \\[3, 6, 17, 1\\]}}' — satır aynen; ölçüm '{{harf 111 → harf3 104, isaret 7}}' — satır aynen; ölçüm '{{dış düğüm 3}}' — satır aynen.",
 "",
 cumle(say('say 7:188 1-2', "qul lâ", True) + " (--medde 14 ayet: 'lâ' yazım farkı ile; harekesiz sayım elif / medde yazımına bağlı)", say('say 7:188 2-11', "lâ emliku li-nefsî nef'an ve lâ darran illâ mâ şâ'a'llâh", True), say('say 7:188 12-15', "ve lev kuntu a'lemu'l-ğaybe", True), say('say 7:188 16-18', "le-steksertu mine'l-xayri", True), say('say 7:188 19-21', "ve mâ messeniye's-sû'u", True), say('say 7:188 22-25', "in ene illâ nezîrun", True), say('dizi 7 188 22 25', "in _ illâ nezîr"), say('say 7:188 22-28', "in ene illâ nezîrun ve beşîrun li-qavmin yu'minûn", True), say('dizi 7 188 22 28', "in _ illâ nezîr beşîr qavm âmene")),
 "Ölçüm xref 10:49 (basılmış), okunmuş 2 ayet.", "Ölçüm nakarat3 kalıbı yok.", "ayet içi: 'nef'an' / 'darran'; 'l-xayri' / 's-sû'u' — ayetler arası: yok",
 "IMPV + 'lâ' + IMPF + 'li' + izafet + nekre + 've' + 'lâ' + nekre + 'illâ' + 'mâ' + PERF + lafız + 've' + 'lev' + PERF + IMPF + belirli + 'le' + PERF + 'min' + belirli + 've' + 'mâ' + PERF + belirli + 'in' + zamir + 'illâ' + nekre + 've' + nekre + 'li' + nekre + IMPF", "emir, şart; COND ('lev' 12. kelime), EMPH ('le' 16. kelime), IMPV ('qul' 1. kelime), NEG ('lâ' 2. ve 6., 'mâ' 19., 'in' 22. kelime), RES ('illâ' 24. kelime)", "26:115 eşi", "1S 9 · 2MS 1 · 3MP 2 · 3MS 2, sahset ['1', '2', '3'], iltifât 0",
 "aktör yok (ölçüm)", "elçinin Allah'ın dilediği dışında kendine fayda ve zarar veremeyişi; gaybı bilmeyişi ve uyarıcı ile müjdeci oluşu", "'lâ emliku li-nefsî nef'an ve lâ darran illâ mâ şâ'a'llâh ve lev kuntu a'lemu'l-ğaybe le-steksertu mine'l-xayri ve mâ messeniye's-sû'u in ene illâ nezîrun ve beşîrun li-qavmin yu'minûn' (söz içi, 2-28. kelime)",
 "söz açılır (2. kelime); söz kapanır (28. kelime, ayet içi); şart → cevap (ayet içi; COND 'lev' 12. kelime: 'kuntu' / 'le-steksertu' (16. kelime)); REM sapması 7:188 (12. kelime) — söz içi 've', şart cümlesi başı; muhatap 2MS (ayet içi, 'qul' 1. kelime); şahıs geçişi 3 → 1 (ayetler arası); bölüm kapanışı; edim geçişi soru, emir → emir, şart (ayetler arası)")
out = ['# ── blok 7:187-188 (2026-12-02) ──', 'MEAL50 = {']
for n in range(187, 189):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M50 = {']
for n in range(187, 189):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL50); M.update(M50)']
open('/home/claude/yamalar/metin_7_187_188.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
