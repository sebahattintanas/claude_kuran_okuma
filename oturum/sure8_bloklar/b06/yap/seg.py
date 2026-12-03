# sûre 8 blok 6 meal kesimleri
SEG = {
 18: [
  ("İşte bu böyledir", "zâlikum", ["'zâ' 1. kelimede 'İşte bu' ile (morph DEM; DIST ve ADDR parçası 1. kelime — uzaklık ve hitap eki karşılıksız)", "'böyle' takdiri (işaret haberi)", "'-dir' takdiri ('böyledir' içinde)", 'sıralama: haber sona alındı']),
  ("Allah kâfirlerin tuzağını zayıflatandır", "ve enna'llâhe mûhinu keydi'l-kâfirîn", ["'ve' 2. kelimede karşılıksız (morph CONJ; noktalı virgül)", "'enne' 2. kelimede karşılıksız (morph ACC)", "'Allah' 'allâh' karşılığı (3. kelime)", "'zayıflatan' 'mûhin' açılımı (4. kelime; IV. bab etken ortaç)", "'-dır' takdiri ('zayıflatandır' içinde)", "'tuzak' 'keyd' karşılığı (5. kelime; iyelik ve belirtme eki ile 'tuzağını')", "'kâfir' 'kâfir' karşılığı (6. kelime; belirli — takdirsiz; I. bab etken ortaç; çoğul '-ler'; tamlayan eki ile 'kâfirlerin')", 'sıralama: tamlama öne, haber sona alındı']),
 ],
 19: [
  ("Eğer fetih istiyorsanız", "in testeftihû", ["'in' 1. kelimede 'Eğer' ile (morph COND)", "'fetih iste-' 'testeftihû' açılımı (2. kelime; X. bab; 2MP; cezm; '-iyorsanız'; LEM 'istefteha' (morph LEM ham biçim))", 'sıralama: fiil sonda']),
  ("işte size fetih geldi", "fe-qad câ'akumu'l-fethu", ["'fe' 3. kelimede karşılıksız (morph RSLT; cevap başı)", "'qad' 3. kelimede 'işte' ile (morph CERT)", "'gel-' 'câ'akumu' karşılığı (4. kelime; I. bab; 3MS; '-di')", "'kum' 4. kelimede 'size' ile (fiil yönetimi takdiri)", "'fetih' 'feth' karşılığı (5. kelime; belirli — takdirsiz)", 'sıralama: tümleç ve özne öne, fiil sona alındı']),
  ("Eğer vazgeçerseniz", "ve in tentehû", ["'ve' 6. kelimede karşılıksız (morph CONJ; cümle başı)", "'in' 6. kelimede 'Eğer' ile (morph COND)", "'vazgeç-' 'tentehû' karşılığı (7. kelime; VIII. bab; 2MP; cezm; '-erseniz')", 'sıralama: fiil sonda']),
  ("bu sizin için daha hayırlıdır", "fe-huve xayrun lekum", ["'fe' 8. kelimede karşılıksız (morph RSLT; cevap başı)", "'huve' 8. kelimede 'bu' ile", "'daha hayırlı' 'xayr' açılımı (9. kelime; nekre — takdirsiz; üstünlük)", "'-dır' takdiri ('hayırlıdır' içinde)", "'li' 10. kelimede 'için' ile", "'kum' 10. kelimede 'sizin' ile", 'sıralama: tümleç öne, haber sona alındı']),
  ("Eğer dönerseniz biz de döneriz", "ve in te'ûdû na'ud", ["'ve' 11. kelimede karşılıksız (morph CONJ; cümle başı)", "'in' 11. kelimede 'Eğer' ile (morph COND)", "'dön-' 'te'ûdû' karşılığı (12. kelime; I. bab; 2MP; cezm; '-erseniz')", "'dön-' 'na'ud' karşılığı (13. kelime; I. bab; 1P; cezm; '-eriz')", "'biz' takdiri (özne vurgusu)", "'de' takdiri (karşılık)", 'sıralama: şart öne, cevap sona alındı']),
  ("topluluğunuz çok da olsa size hiçbir şey kazandırmaz", "ve len tuğniye 'ankum fi'etukum şey'en ve lev kesuret", ["'ve' 14. kelimede karşılıksız (morph REM; noktalı virgül)", "'len' 14. kelimede '-maz' ile ('kazandırmaz' içinde; morph NEG; ortak — 'tuğniye' ile)", "'kazandır-' 'tuğniye' karşılığı (15. kelime; IV. bab; 3FS; '-maz'; LEM 'eğnet' (morph LEM ham biçim))", "''an' 16. kelimede yönelme eki ile ('size' içinde)", "'kum' 16. kelimede 'size' ile (fiil yönetimi takdiri)", "'topluluk' 'fi'e' karşılığı (17. kelime)", "'kum' 17. kelimede iyelik eki ile ('topluluğunuz' içinde)", "'şey' 'şey'' karşılığı (18. kelime; nekre 'hiçbir')", "'ve' 19. kelimede karşılıksız (morph REM; virgül)", "'lev' 19. kelimede '-sa' ile ('olsa' içinde; morph COND; ortak — 'kesuret' ile)", "'çok ol-' 'kesuret' açılımı (20. kelime; I. bab; 3FS; '-sa')", "'da' takdiri (ödünleme)", 'sıralama: ödünleme cümlesi öne, fiil sona alındı']),
  ("Ve Allah iman edenlerle beraberdir", "ve enna'llâhe ma'a'l-mu'minîn", ["'ve' 21. kelimede 'Ve' ile (morph CONJ)", "'enne' 21. kelimede karşılıksız (morph ACC)", "'Allah' 'allâh' karşılığı (22. kelime)", "'beraber' 'ma'a' karşılığı (23. kelime; morph LOC)", "'-dir' takdiri ('beraberdir' içinde)", "'iman eden' 'mu'min' açılımı (24. kelime; belirli — takdirsiz; IV. bab etken ortaç; çoğul '-ler'; '-le' ile 'edenlerle')", 'sıralama: tümleç öne, haber sona alındı']),
 ],
}

def meals():
    out = []
    for n in range(18, 20):
        out.append('8:%d ' % n + '; '.join("'%s' ('%s', %s)" % (tr, ar, ', '.join(it)) for tr, ar, it in SEG[n]))
    return tuple(out)
