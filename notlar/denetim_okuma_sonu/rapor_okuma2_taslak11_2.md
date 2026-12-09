# Yeniden denetim — ONKAYIT Okuma 2 şema taslağı 1.1 → 1.1.1

Denetçi, 2026-12-09 (Mercek Oturum 26). Girdi: çalışma ağacındaki taslak, SHA256 `a9c345a36a60d3ed401cd243bbb3907b580252b34938f81e36bc812a71bdab96` (doğrulandı).
1.1 metni HEAD (1.0) + ilk denetimdeki diff'ten yeniden kuruldu; 1.1 ↔ 1.1.1 tam diff'i (140 satır) okundu. Önceki rapor: `rapor_okuma2_taslak11.md`.

## Hüküm: **GEÇER**

## Bulguların işlenişi (tam diff ile)
| Bulgu | İşleniş | Sonuç |
|---|---|---|
| Z-1 | §5 C-4: "md. 103b'ye göre girer" kalktı → C-4 "Girer" listesi + §12-3 bağı | doğru |
| Z-2 | §11 kayıt notu: "eklendi: 276 → 281"; `_meta.ek_md105`, `_meta.teyit_md105` dosyada var, `duzeltmeler` = 281 | doğru |
| Z-3 | §2 çağrı alanları, §4 "Kör okuyucu tekrarları", §6 R = 3, §8 örneklem çekici; §12-4 kapandı | doğru (aşağıda MQ31 sınaması) |
| Z-4 | §11 Kalan 3: Q-12 dondurma (Seviye 3); md. 98b ve kuyruk alıntıları birebir | doğru |
| Ö-1 | §2 "üç sütunla" + `tasinabilirlik` (md. 95); §12-2 kapandı | doğru |
| Ö-2 | §12-1 rol sayısı 7; "8 rol" sayısı değiştirilmedi, §5 Y-3 ve §8'de işaretli; kullanıcı teyidinden sonra düzeltilecek | kabul edilebilir (önerilenden temkinli; çelişki yok) |
| Ö-3 | Tanımlar §4'te kaynak etiketiyle; metin kuyruk Q-33 DLKO İÇ EK B ile birebir; "Seviye 2 teyit bekliyor" | doğru |
| Ö-4 | §12-5'e not + Q-27 bağı | doğru |
| Ö-5 | §3 "açıldı"; §12-6'ya md. 92b; eşleme yazılmadı (uydurma yok) | doğru |
| Ö-6 | `hakem_kor: hayir` (md. 96c) | doğru |
| Ö-7 | §8'e 40 ayet (md. 102) + ~%10 alt örneklem (md. 97a) | doğru |
| Ö-8 | §11 madde 5 altına soru olarak, "yönetici önerisi" etiketli | doğru |
| Ö-9 | §0 parantezle md. 97b'ye bağlandı | doğru |
| Ö-10 | 1.1 satırına Q-12 atfı; 1.1 → 1.1.1 satırı 14 madde | doğru |

## Z-3: MQ31 dışında ayrıntı var mı
Eklenen metin kuyruk Q-31 (satır 251–256) ile karşılaştırıldı. Çağrı alanları (9 alan + 4 kural), K / U / Δ, "model içi tekrar uyumu", birincil / ikincil U, R = 3, 1092 / ≈ 108,
~%10 / R = 1, α + BCa, bant eşikleri, "kararsız" bayrağı ve tam eşleşme oranı birebir. "Seçilmedi (b) / (c)" kart seçenekleriyle aynı. Uyarlanan tek ifade
"§4'teki" → "bu bölümdeki" (aynı yer). **MQ31 dışında ayrıntı yok.**

## Yeni hata
Yok. Diff dışında değişen satır yok. Yeni tırnaklı alıntılar (md. 98b "dondurma ayrıca Seviye 3"; kuyruk sabah sırası) kaynakta birebir var.
`turkce_denetim.py` 0. (Taslak dışında kod / tablo değişmedi; `anahtar_denetim` ilk turda diff 0'dı.)

## Not (engel değil)
- Durum satırı "Q-27 açık" diyor. Artık iki Seviye 2 teyit de bekliyor: §12-1 rol sayısı, §12-3 tanım metni. Kapanış notunda ve kuyrukta bunlar Q-27'yle birlikte listelenmeli.
- Ö-2 temkinli işlendi: metinde "8 rol" sayısı kullanıcı teyidine kadar kalıyor. Bu sayı dondurmadan önce düzeltilmeli. §11 madde 10 bunu kapsıyor.
