# sûre 7 blok 25 metin dosyası oluşturucu — ölçüm alıntıları olcum.txt'ten (kes), sayımlar say2'den
import sys, os, re
os.environ['SAY2'] = '/home/claude/b25/say2.txt'
os.environ['OLC'] = '/home/claude/b25/olcum.txt'
sys.path.insert(0, '/home/claude/sunum')
from sayim import say
from kes import kes

BOLUM = "'Şuayb ve Medyen' bölümünde"
_OL = [l.replace('**', '') for l in open(os.environ['OLC'], encoding='utf-8').read().split('\n\n') if l.strip()]
_F = [re.search(r'fâsıla (\S+) →', l).group(1) for l in _OL]
def _esc(t):
    for c in '.()[]|+*': t = t.replace(c, '\\' + c)
    return t
_AK1 = _esc(re.search(r'aktör: adlı .*?rol meful\+muhatap\)', _OL[0]).group(0))


def cumle(*parts):
    return '; '.join(parts) + '.'


MEAL = {
 88: "Kavminden büyüklenen ileri gelenler dedi ki: Ey Şuayb seni ve seninle birlikte iman edenleri mutlaka kasabamızdan çıkaracağız ya da mutlaka dinimize döneceksiniz. Dedi ki: Hoşlanmayanlar olsak da mı?",
 89: "Allah bizi ondan kurtardıktan sonra sizin dininize dönersek Allah'a karşı yalan uydurmuş oluruz. Rabbimiz Allah dilemedikçe ona dönmemiz bizim için olmaz. Rabbimiz her şeyi bilgiyle kuşattı. Allah'a dayandık. Rabbimiz, bizimle kavmimiz arasında hak ile hüküm ver. Sen hüküm verenlerin en hayırlısısın.",
}

T = {}
T[88] = ("'qâle' 3MS (fiil uyumu; 1. kelime — fail 2. kelime); 'stekberû' 3MP (adsız; gönderge 'llezîne' 3. kelime, 4. kelime); 'qavmihî' 3MS eki (adsız; gönderge 'şu'aybu' 8. kelime, 6. kelime); "
         "konuşan 1P (adsız; söz içi; 'le-nuxricenneke' — 7. kelime); muhatap 2MS eki (adsız; söz içi; 'le-nuxricenneke', 'ma'ake' — 7. ve 11. kelime); 'âmenû' 3MP (adsız; söz içi; gönderge 'llezîne' 9. kelime, 10. kelime); "
         "konuşan 1P eki (adsız; söz içi; 'qaryetinâ', 'milletinâ' — 13. ve 17. kelime); muhatap 2MP (adsız; söz içi; 'le-te'ûdunne' — 15. kelime); 'qâle' 3MS (adsız; gönderge 'şu'aybu' 8. kelime, 18. kelime); konuşan 1P (adsız; söz içi; 'kunnâ' — 20. kelime)")
T[89] = ("konuşan 1P (adsız; söz içi; 'ftereynâ', ''udnâ', 'ne'ûde', 'tevekkelnâ' — 2., 7., 19. ve 33. kelime); muhatap 2MP eki (adsız; söz içi; 'milletikum' — 9. kelime); 'necceyena' 3MS (fiil uyumu; söz içi; 12. kelime — fail 13. kelime); "
         "konuşan 1P eki (adsız; söz içi; 'necceyena', 'lenâ', 'rabbunâ', 'rabbunâ', 'rabbene', 'beynenâ', 'qavminâ' — 12., 17., 25., 27., 34., 36. ve 38. kelime); 'minhâ' 3FS eki (adsız; söz içi; gönderge 'milletikum' 9. kelime, 14. kelime); "
         "'yekûnu' 3MS (fiil uyumu; söz içi; 16. kelime — fail 19. kelime); 'fîhâ' 3FS eki (adsız; söz içi; gönderge 'milletikum' 9. kelime, 20. kelime); 'yeşâ'e' 3MS (fiil uyumu; söz içi; 23. kelime — fail 24. kelime); "
         "'vesi'a' 3MS (fiil uyumu; söz içi; 26. kelime — fail 27. kelime); muhatap 2MS (adsız; söz içi; 'ftah' — 35. kelime); muhatap 2MS zamiri (adsız; söz içi; 've ente' — 40. kelime)")

D = {}
D[88] = ("◇ 'qâle'l-mele'u'llezîne'stekberû min qavmihî le-nuxricenneke yâ şu'aybu ve'llezîne âmenû ma'ake min qaryetinâ ev le-te'ûdunne fî milletinâ qâle e-ve-lev kunnâ kârihîn' — "
 "PERF 3MS I. bab + belirli 'mele'' + 'ellezî' + PERF 3MP X. bab + 'min' + 'qavm' + 3MS + 'le' + IMPF 1P IV. bab + 'n' + 2MS + 'yâ' + özel ad 'şu'ayb' + 've' + 'ellezî' + PERF 3MP IV. bab + 'ma'a' + 2MS + 'min' + 'qarye' + 1P + 'ev' + 'le' + IMPF 2MP I. bab + 'n' + 'fî' + 'mille' + 1P + PERF 3MS I. bab + 'e' + 've' + 'lev' + PERF 1P I. bab + çoğul etken ortaç 'kârih' "
 "(ölçüm edim soru, nida, şart, kip COND 1 · EMPH 4 · INTG 1 · VOC 1; 1P 5 · 2MP 1 · 2MS 2 · 3MP 4 · 3MS 3; bab I. bab ×4 · IV. bab ×2 · X. bab ×1). "
 "Lafız yok, Rab yok; esmâ yok (ölçüm); ölçüm '{{1|" + _AK1 + "}}' — satır aynen; ölçüm 'adsız `karye` 13. sırada' (okuma: kasaba); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
 "Ölçüm '{{1|yıldız yok}}' — satır aynen; n=21 (n z=0,91); ölçüm '{{1|fâsıla " + _F[0] + " → ن, N sınıfı}}' — satır aynen (7:87 ن → 7:88 ن); "
 "ölçüm '{{1|simetri \\[3, 3, 9, 1\\]}}' — satır aynen; ölçüm '{{1|harf 97 → harf3 92, isaret 5}}' — satır aynen; ölçüm '{{1|dış düğüm 0}}' — satır aynen. "
 "Ölçüm COND 1: 'e-ve-lev' (19. kelime; 'lev'); EMPH 4: 'le-nuxricenneke' (7. kelime; 'le' ve pekiştirme nûnu), 'le-te'ûdunne' (15. kelime; 'le' ve pekiştirme nûnu); INTG 1: 'e-ve-lev' (19. kelime; 'e'); VOC 1: 'yâ şu'aybu' (8. kelime; 'yâ'); "
 "'ve'llezîne' (9.) kelimesindeki 've' CONJ; 'ev' (14.) CONJ; 'e-ve-lev' (19.) kelimesindeki 've' CIRC; 'ma'ake' (11.) LOC (okuma). "
 "Kök ikilemesi (ölçüm) قول ×2 ('qâle' 1. / 'qâle' 18. kelime) (okuma). "
 + T[88] + " (okuma). "
 + cumle(say('say 7:88 1-6', "qâle'l-mele'u'llezîne'stekberû min qavmihî", True), say('dizi 7 88 1 6', "qâle mele' ellezî istekbere min qavm"), say('dizi 7 88 1 3', "qâle mele' ellezî")) + ' '
 + cumle(say('say 7:88 7-13', "le-nuxricenneke yâ şu'aybu ve'llezîne âmenû ma'ake min qaryetinâ", True), say('say 7:88 14-17', "ev le-te'ûdunne fî milletinâ", True), say('dizi 7 88 15 17', "'âde fî mille"), say('say 7:88 19-21', "e-ve-lev kunnâ kârihîn", True)) + ' ' +
 "Ölçüm xref yok. "
 "Ölçüm nakarat3 kalıbı: 'qâle mele' ellezî istekbere min qavm' süzgeç GEÇER; 'qâle mele' ellezî' süzgeç GEÇER; ''âde fî mille' süzgeç GEÇMEZ. "
 "Karşıt çift (aday 1039, okuma): ayet içi: yok — ayetler arası: yok.",
 "◈K — —",
 "◈B — —",
 "◈D — D1 PERF + belirli + 'ellezî' + PERF + 'min' + izafet + 'le' + IMPF + 'yâ' + özel ad + 've' + 'ellezî' + PERF + 'ma'a' + 'min' + izafet + 'ev' + 'le' + IMPF + 'fî' + izafet + PERF + 'e' + 've' + 'lev' + PERF + çoğul; "
 "D2 soru, nida, şart; COND ('e-ve-lev' 19. kelime), EMPH ('le-nuxricenneke' 7. kelime, 'le-te'ûdunne' 15. kelime), INTG ('e-ve-lev' 19. kelime), VOC ('yâ şu'aybu' 8. kelime); D3 قول ×2; D4 1P 5 · 2MP 1 · 2MS 2 · 3MP 4 · 3MS 3, sahset ['1', '2', '3'], iltifât 0.",
 "◈A — A1 " + T[88] + "; aktör adlı 'şu'aybu' (8. kelime; ölçüm rol meful+muhatap), adsız 'qaryetinâ' (13. kelime; ölçüm karye); A2 büyüklenen ileri gelenlerin çıkarma tehdidi; dine dönüş dayatması; Şuayb'ın hoşlanmama sorusu; "
 "A3 'le-nuxricenneke yâ şu'aybu ve'llezîne âmenû ma'ake min qaryetinâ ev le-te'ûdunne fî milletinâ' (söz içi, 7-17. kelime); 'e-ve-lev kunnâ kârihîn' (söz içi, 19-21. kelime; ayet sonunda kapanmıyor); "
 "A4 " + BOLUM + "; söz açılır (7. kelime); söz kapanır (17. kelime, ayet içi); söz açılır (19. kelime); şart → cevap (ayet içi; COND 'lev' 19. kelime: 'e-ve-lev kunnâ kârihîn' — cevap mahzuf); muhatap geçişi 2MS → 2MP (ayet içi, 'le-nuxricenneke' / 'le-te'ûdunne'); şahıs geçişi 3 → 1 (ayetler arası); şahıs sayısında toplam farkı (1P 5 · 3. şahıs 7 — ölçüm baskın 1); edim geçişi emir, şart → soru, nida, şart (ayetler arası).",
)

D[89] = ("◇ 'qadi'ftereynâ 'ala'llâhi kezîben in 'udnâ fî milletikum ba'de iz necceyena'llâhu minhâ ve mâ yekûnu lenâ en ne'ûde fîhâ illâ en yeşâ'e'llâhu rabbunâ vesi'a rabbunâ kulle şey'in 'ilmen 'ala'llâhi tevekkelnâ rabbene'ftah beynenâ ve beyne qavminâ bi'l-haqqi ve ente xayru'l-fâtihîn' — "
 "'qad' + PERF 1P VIII. bab + ''alâ' + 'allâh' + nekre 'kezib' + 'in' + PERF 1P I. bab + 'fî' + 'mille' + 2MP + 'ba'd' + 'iz' + PERF 3MS II. bab + 1P + 'allâh' + 'min' + 3FS + 've' + 'mâ' + IMPF 3MS I. bab + 'li' + 1P + 'en' + IMPF 1P I. bab + 'fî' + 3FS + 'illâ' + 'en' + IMPF 3MS I. bab + 'allâh' + 'rabb' + 1P + PERF 3MS I. bab + 'rabb' + 1P + 'kull' + nekre 'şey'' + nekre ''ilm' + ''alâ' + 'allâh' + PERF 1P V. bab + 'rabb' + 1P + IMPV 2MS I. bab + 'beyn' + 1P + 've' + 'beyne' + 'qavm' + 1P + 'bi' + belirli 'haqq' + 've' + 2MS + 'xayr' + belirli çoğul etken ortaç 'fâtih' "
 "(ölçüm edim emir, şart, kip CERT 1 · COND 1 · IMPV 1 · NEG 1; 1P 14 · 2MP 1 · 2MS 2 · 3FS 2 · 3MS 4; bab I. bab ×6 · II. bab ×1 · V. bab ×1 · VIII. bab ×1). "
 "Allah lafzı 4., 13., 24. ve 32. sırada (ölçüm allah z=1,38); Rab 25., 27. ve 34. sırada (ölçüm rab z=1,20); esmâ yok, aktör yok (ölçüm); esma_kayit çıktısı 'mühür hayır' (uyuşuyor). "
 "Ölçüm '{{2|yıldız ★★★}}' — satır aynen (kaynak n, z=3,14); n=42 (n z=3,14); ölçüm '{{2|fâsıla " + _F[1] + " → ن, N sınıfı}}' — satır aynen (7:88 ن → 7:89 ن); "
 "ölçüm '{{2|simetri \\[6, 3, 15, 2\\]}}' — satır aynen; ölçüm '{{2|harf 162 → harf3 158, isaret 4}}' — satır aynen; ölçüm '{{2|dış düğüm 7}}' — satır aynen. "
 "Ölçüm CERT 1: 'qadi'ftereynâ' (1. kelime; 'qad'); COND 1: 'in' (6. kelime); IMPV 1: 'ftah' (35. kelime); NEG 1: 've mâ' (15. kelime; 'mâ'); ölçüm biçim ISTISNA ('illâ' 21. kelime); "
 "'ve mâ' (15.) kelimesindeki 've' REM; 'iz' (11.) T; 'en' (18., 22.) SUB; 've beyne' (37.) kelimesindeki 've' CONJ; 've ente' (40.) kelimesindeki 've' CONJ (okuma). "
 "Kök ikilemesi (ölçüm) أله ×4 ('llâhi' 4. / 'llâhu' 13. / 'llâhu' 24. / 'llâhi' 32. kelime); بين ×2 ('beynenâ' 36. / 've beyne' 37. kelime); ربب ×3 ('rabbunâ' 25. / 'rabbunâ' 27. / 'rabbene' 34. kelime); شيأ ×2 ('yeşâ'e' 23. / 'şey'in' 29. kelime); عود ×2 (''udnâ' 7. / 'ne'ûde' 19. kelime); فتح ×2 ('ftah' 35. / 'l-fâtihîn' 42. kelime) (okuma). "
 + T[89] + " (okuma). "
 + cumle(say('say 7:89 1-5', "qadi'ftereynâ 'ala'llâhi kezîben", True), say('dizi 7 89 2 5', "ifterâ 'alâ allâh kezib"), say('say 7:89 6-9', "in 'udnâ fî milletikum", True), say('dizi 7 89 7 9', "'âde fî mille")) + ' '
 + cumle(say('say 7:89 10-14', "ba'de iz necceyena'llâhu minhâ", True), say('say 7:89 15-20', "ve mâ yekûnu lenâ en ne'ûde fîhâ", True)) + ' '
 + cumle(say('say 7:89 21-25', "illâ en yeşâ'e'llâhu rabbunâ", True), say('say 7:89 21-24', "illâ en yeşâ'e'llâhu", True), say('dizi 7 89 21 24', "illâ en şâ'e allâh"), say('dizi 7 89 21 25', "illâ en şâ'e allâh rabb"), say('say 7:89 26-30', "vesi'a rabbunâ kulle şey'in 'ilmen", True)) + ' '
 + cumle(say('say 7:89 31-33', "'ala'llâhi tevekkelnâ", True), say('say 7:89 31-34', "'ala'llâhi tevekkelnâ rabbene", True), say('dizi 7 89 31 34', "'alâ allâh tevekkel rabb")) + ' '
 + cumle(say('say 7:89 35-39', "ftah beynenâ ve beyne qavminâ bi'l-haqqi", True), say('say 7:89 36-37', "beynenâ ve beyne", True), say('dizi 7 89 36 37', "beyn beyn"), say('dizi 7 89 36 38', "beyn beyn qavm"), say('say 7:89 40-42', "ve ente xayru'l-fâtihîn", True)) + ' ' +
 "Ölçüm xref 5:25 (emsal olarak basıldı), 6:80 (basılmış), 6:128 (basılmış), 10:85 (emsal olarak basıldı), 81:29 (emsal olarak basıldı), okunmuş 2 ayet. "
 "Ölçüm nakarat3 kalıbı: 'ifterâ 'alâ allâh kezib' süzgeç GEÇER; ''âde fî mille' süzgeç GEÇMEZ. "
 "Karşıt çift (aday 1039, okuma): ayet içi: 'kezîben' / 'bi'l-haqqi' — ayetler arası: yok.",
 "◈K — —",
 "◈B — —",
 "◈D — D1 'qad' + PERF + ''alâ' + lafız + nekre + 'in' + PERF + 'fî' + izafet + 'ba'd' + 'iz' + PERF + lafız + 'min' + 've' + 'mâ' + IMPF + 'li' + 'en' + IMPF + 'fî' + 'illâ' + 'en' + IMPF + lafız + izafet + PERF + izafet + 'kull' + nekre + nekre + ''alâ' + lafız + PERF + izafet + IMPV + izafet + 've' + 'beyn' + izafet + 'bi' + belirli + 've' + zamir + izafet + belirli; "
 "D2 emir, şart; CERT ('qadi'ftereynâ' 1. kelime), COND ('in' 6. kelime), IMPV ('ftah' 35. kelime), NEG ('ve mâ' 15. kelime); D3 81:29 eşi, 10:85 eşi, 5:25 eşi, أله ×4, بين ×2, ربب ×3, شيأ ×2, عود ×2, فتح ×2; D4 1P 14 · 2MP 1 · 2MS 2 · 3FS 2 · 3MS 4, sahset ['1', '2', '3'], iltifât 0.",
 "◈A — A1 " + T[89] + "; aktör yok (ölçüm); A2 dine dönüşün Allah'a iftira sayılması; Allah'ın dilemesine bağlanan istisna; Rabbin bilgiyle kuşatması; Allah'a dayanma; kavimle aralarında hak ile hüküm isteği; "
 "A3 'qadi'ftereynâ 'ala'llâhi kezîben in 'udnâ fî milletikum ba'de iz necceyena'llâhu minhâ ve mâ yekûnu lenâ en ne'ûde fîhâ illâ en yeşâ'e'llâhu rabbunâ vesi'a rabbunâ kulle şey'in 'ilmen 'ala'llâhi tevekkelnâ rabbene'ftah beynenâ ve beyne qavminâ bi'l-haqqi ve ente xayru'l-fâtihîn' (söz sürüyor (7:88 19. kelimeden, 1-42. kelime)); "
 "A4 " + BOLUM + "; söz kapanır (42. kelime); REM sapması 7:89 (15. kelime) — söz içi 've', olumsuz cümle başı; şart → cevap (ayet içi; COND 'in' 6. kelime: 'in 'udnâ fî milletikum' / 'qadi'ftereynâ' (1. kelime) — cevap öne alınmış); muhatap geçişi 2MP → 2MS (ayet içi, 'milletikum' / 'ftah'); şahıs geçişi yok (ayetler arası); edim geçişi soru, nida, şart → emir, şart (ayetler arası).",
)
out = ['# ── blok 7:88-89 (2026-11-29) ──', 'MEAL25 = {']
for n in range(88, 90):
    assert '\\' not in MEAL[n] and '"' not in MEAL[n]
    out.append(' %d: "%s",' % (n, MEAL[n]))
out += ['}', 'M25 = {']
for n in range(88, 90):
    lines = [kes(l) for l in D[n]]
    for l in lines:
        assert '"' not in l and '\\' not in l and '{{' not in l, (n, l[:80])
    s = ' %d: "%s\\n"\n' % (n, lines[0])
    s += '\n'.join('    "%s\\n"' % l for l in lines[1:-1]) + '\n'
    s += '    "%s",' % lines[-1]
    out.append(s)
out += ['}', 'MEAL.update(MEAL25); M.update(M25)']
open('/home/claude/yamalar/metin_7_88_89.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('yazıldı')
