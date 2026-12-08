# Okuma 2 şeması, tur 4: kriptolog (uzlaştırma, 2026-12-08)

Bu kart öneridir, karar değildir. Okunanlar: taslak 0.2 §3 ve §10, tur 3 kartları (KR3, KZ3, DB3, MT3, DN3), `KUYRUK_okuma2.md` Q-10. Sûre 37 kullanılmadı, istatistik yapılmadı.

## §10-2 Kozmik alan: tek öneri
- **Eski:** KZ3 `uc` alanını silip yalnız betikle `uc_id[]` istiyor. KR3 ve DB3 §4.5 aynı alanı `kozmik_kutup` adıyla tutmayı istiyordu.
- **Yeni:** `uc` silinir ve **`kozmik_kutup` açılmaz**. Yalnız betik `uc_id[]` yazar; bağ, kutup lemması `k_tetik`'te ise kurulur. KR3 §2'deki ad önerimi geri çekiyorum. DB3'ün kaygısı ad çakışmasıydı, o da alan silinince ortadan kalkıyor.
- **Gerekçe:** Alanın içeriği zaten üç yerde karşılanıyor. Başlangıç / son K2 yönünde ve `sahne`'de var. Görünen / görünmeyen ancak metinde işaretliyse uç kaydına girer. Alanı ayrıca tutmak aynı bilgiyi iki kez kodlamak olur; bu da uyum ölçüsünü şişiren gizli bir çatal açar.
- **Kozmoloğun sorusu (md. 84b'ye aykırı mı):** Kendiliğinden aykırı değil. Mercek zaten bir dış mercektir ve md. 84b dış kuramı yasaklamaz, ikincil kılar. Aykırılık iki durumda doğar: (i) alan "uç" adı ya da benzeri bir adla uç grafına girerse; (ii) bir birincil filtreye `yontem_sinif: dış araç` etiketi olmadan girerse. Ayrı bir `kozmik_kutup` sınıflaması (i)'ye çok yakın durur. Bu yüzden silinmesi en temiz çözümdür. İleride bir konum sınıfı gerekirse K2'nin alt değeri olarak ve `dış araç` etiketiyle, yeni bir ön-kayıtla açılır.

## §10-3 `kaynagi_tanidi` ve uçta `bulus`
- **Eski:** {`hayir`, `kuran`, `buyuk_bolum`, `buyuk_bolum_ve_birim`, `beyan_yok`}, `emin_degil` eklenmesi tartışmalı.
- **Yeni:** `emin_degil` eklenir. `beyan_yok` ile aynı şey değildir: `beyan_yok` beyan yapılmadığını, `emin_degil` beyan yapıldığını ama kesin olmadığını gösterir. Kontrol turundaki `kaynak_tahmini` kümesiyle de simetri sağlar. Rastgele anahtar riski şu: `emin_degil`, okuyucunun her zaman seçebileceği bir kaçış değeridir ve tanıma asimetrisini gizleyebilir. Bu yüzden ön-kayda şu kural girer: `emin_degil` iki yönlü duyarlılıkla raporlanır (bir kez `hayir`, bir kez `kuran` sayılarak). `tahmin_adres` bu değerde isteğe bağlıdır. `emin_degil` oranı ayrıca raporlanır.
- **Eski:** KR3 §4.7 uç kaydında `kaynagi_tanidi` istiyordu.
- **Yeni:** Uç kaydında `bulus` {`okuma`, `konkordans`, `hafiza`} tutulur. `kaynagi_tanidi` tek yerde kalır (metin katmanı) ve uç kaydına `birim_no` üzerinden salt okunur olarak birleşir. `bulus: hafiza` olan uçlar birincil uç grafından çıkar ve ayrı tabloda tutulur; bu, kavram kenarlarındaki kuralla aynıdır. Kod kitabına bir not girer: pencere dışında kalan kutup için `konkordans` değeri doğrulayıcıda uyarı verir.

## §10-8 Q-10
- **Teyit:** DB3 §2'de "geri çekiyorum" diye açık bir cümle yok. Ama DB3 §2 ve §4.3, "dilbilimci karşıt kenar yazmaz; tek yazım yeri uç kaydı" diyor ve `karsit` işlevini kaldırıyor. DB2 B6'nın girdisi (karşıt kenarlar) böylece ortadan kalkmış oluyor. B6'nın **dayanağı düşmüştür**. Öte yandan DB3 uçların ne zaman yazılacağı hakkında hiçbir şey söylemiyor. Dilbilimciden bir satırlık açık teyit alınması önerilir.
- **Eski:** Kuyruktaki seçenekler (a) ayet anında, (b) sûre sonunda karşıt kenarlardan, (c) okuma sonu. DN3 C-1'e göre (c) uydurmadır.
- **Yeni (KR2 E1 özgün yazımı, kenar ifadesi çıkarılmış):** (a) Ayette kural işaret gösterir, okuyucu onaylar; sûre sonunda yalnız aynı kutup birleştirilir. (b) Yalnız ayette, elle, kural adayı olmadan. (c) Yalnız sûre sonunda, okuyucu sûreyi bitirince, kenar girdisi olmadan. Eğilimim (a) yönünde.
