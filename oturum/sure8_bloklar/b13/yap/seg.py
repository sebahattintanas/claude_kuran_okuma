# sûre 8 blok 13 meal kesimleri
SEG = {
 39: [
  ("Fitne kalmayıncaya ve din tümüyle Allah'ın oluncaya kadar onlarla savaşın", "ve qâtilûhum hattâ lâ tekûne fitnetun ve yekûne'd-dînu kulluhû li'llâhi", ["'ve' 1. kelimede karşılıksız (morph REM; cümle başı)", "'savaş-' 'qâtilû' karşılığı (1. kelime; III. bab; emir, 2MP; '-ın')", "'hum' 1. kelimede 'onlarla' ile (fiil yönetimi takdiri)", "'hattâ' 2. kelimede 'kadar' ile (morph P; sınır)", "'lâ' 3. kelimede '-ma-' ile ('kalmayıncaya' içinde; morph NEG)", "'kal-' 'tekûne' karşılığı (4. kelime; I. bab; 3FS; nasb; '-ıncaya')", "'fitne' 'fitne' karşılığı (5. kelime; nekre — takdirsiz)", "'ve' 6. kelimede 've' ile (morph CONJ)", "'ol-' 'yekûne' karşılığı (6. kelime; I. bab; 3MS; nasb; '-uncaya')", "'din' 'dîn' karşılığı (7. kelime; belirli — takdirsiz)", "'tüm' 'kull' karşılığı (8. kelime; '-üyle' ile 'tümüyle')", "'hû' 8. kelimede karşılıksız (gönderge 'din')", "'li' 9. kelimede tamlayan eki ile ('Allah'ın' içinde)", "'Allah' 'allâh' karşılığı (9. kelime)", 'sıralama: tümleç öne, fiil sona alındı']),
  ("Eğer vazgeçerlerse Allah yaptıklarını görendir", "fe-ini'ntehev fe-inna'llâhe bi-mâ ya'melûne basîr", ["'fe' 10. kelimede karşılıksız (morph REM; cümle başı)", "'in' 10. kelimede 'Eğer' ile (morph COND)", "'vazgeç-' 'ntehev' karşılığı (11. kelime; VIII. bab; 3MP; '-erlerse')", "'fe' 12. kelimede karşılıksız (morph RSLT; cevap başı)", "'inne' 12. kelimede karşılıksız (morph ACC; vurgu)", "'Allah' 'allâh' karşılığı (13. kelime)", "'bi' 14. kelimede karşılıksız (fiil yönetimi)", "'mâ' 14. kelimede karşılıksız (morph REL; 'yaptıklarını' sıfat-fiili ile karşılandı)", "'yap-' 'ya'melûne' karşılığı (15. kelime; I. bab; 3MP; '-tıklarını')", "'gören' 'basîr' karşılığı (16. kelime; nekre — takdirsiz)", "'-dir' takdiri ('görendir' içinde)", 'sıralama: şart öne, cevap sona alındı']),
 ],
 40: [
  ("Eğer yüz çevirirlerse", "ve in tevellev", ["'ve' 1. kelimede karşılıksız (morph CONJ; cümle başı)", "'in' 1. kelimede 'Eğer' ile (morph COND)", "'yüz çevir-' 'tevellev' açılımı (2. kelime; V. bab; 3MP; '-irlerse')", 'sıralama: fiil sonda']),
  ("bilin ki Allah sizin mevlânızdır", "fa'lemû enna'llâhe mevlâkum", ["'fe' 3. kelimede karşılıksız (morph RSLT; cevap başı)", "'bil-' ''lemû' karşılığı (3. kelime; I. bab; emir, 2MP; '-in')", "'enne' 4. kelimede 'ki' ile (morph ACC)", "'Allah' 'allâh' karşılığı (5. kelime)", "'mevlâ' 'mevlâ' karşılığı (6. kelime; iyelik eki ile 'mevlânızdır')", "'kum' 6. kelimede 'sizin' ile", "'-dır' takdiri ('mevlânızdır' içinde)", 'sıralama: haber sona alındı']),
  ("Ne güzel mevlâ, ne güzel yardımcı", "ni'me'l-mevlâ ve ni'me'n-nasîr", ["'ne güzel' 'ni'me' karşılığı (7. kelime; I. bab; 3MS; övgü fiili)", "'mevlâ' 'mevlâ' karşılığı (8. kelime; belirli — takdirsiz)", "'ve' 9. kelimede karşılıksız (morph CONJ; virgül)", "'ne güzel' 'ni'me' karşılığı (9. kelime; I. bab; 3MS; övgü fiili)", "'yardımcı' 'nasîr' karşılığı (10. kelime; belirli — takdirsiz)", 'sıralama: fiil başta']),
 ],
}

def meals():
    out = []
    for n in range(39, 41):
        out.append('8:%d ' % n + '; '.join("'%s' ('%s', %s)" % (tr, ar, ', '.join(it)) for tr, ar, it in SEG[n]))
    return tuple(out)
