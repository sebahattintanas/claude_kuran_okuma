# Denetim raporu 7 — Aile 3 Aşama 1 ön-kayıt sürüm 3.5 (e6cf17ff) — Mercek Oturum 22, 2026-12-08

Dar denetim: Z-6, md. 112'nin işlenişi, Kart 9 son metni, betik SHA'sı. Kur'an üzerinde istatistik hesaplanmadı.

## Karar: **GEÇER** (dar; Z-3 devreden, yöneticinin işi)

**Kart 9 gidebilir mi:** Evet.
**Denetçi satırı (Kart 9):** "Kart 9 gidebilir: Z-6 tek tanımla kapandı (elle örnekte her adım tek sonuç veriyor), şansla düşme yüzdeleri (%0,97 / %7,5 / %8,4) yeniden hesapta tutuyor, alıntılar kaynakla aynı ve Sade öngörüyü bilgi gibi sunmuyor."

## Otomatik denetimler
| Denetim | Sonuç |
|---|---|
| `turkce_denetim.py` (`tablolar/` içinden) | 0 karşılıksız kök (6236 ayet) ✓ |
| `anahtar_denetim.py` (`PYTHONHASHSEED=0`) ↔ tohum0 tabanı | diff 1 satır: taranan 83654 / taban 83629, BOZUK 258 = 258 → **Z-3 devreder** (rapor 3–6 ile aynı) |
| `betikler/aile3_t3.py` SHA256 | `63a2b1d44a796c8153af21393b398f2fafbda1d044bda8947394ac1a8f5bcb22` = kayıt ✓; 7da3dec7..e6cf17ff arasında `betikler/` değişmedi ✓ |
| Commit kapsamı | e6cf17ff yalnız `ONKAYIT_aile3_asama1.md`; `KARARLAR` değişikliği md. 112 commit'inde (cde49490) ✓ |

## 1. Z-6 — kapandı ✓
§8.2 D3v (2)(b) artık tek tanım: L önceki kaydırılmış sınırdan; L ≥ R → parça sonu, R = 0; değilse L'inci harfi içeren token'ın sonu; 1 ≤ R ≤ 7 → artık bu ayete; R = 0 → boy çekilişi durur, sıradaki çekiliş (c) sonek. Her çekilişte R ≥ 8 (başta ≥ 101; artık kuralı R'yi 1–7'de bırakmaz) ve L ≥ 8 olduğundan L'inci harf her zaman vardır; boş ayet doğmaz iddiası doğru.
Elle örnek (bağımsız küçük uygulama, `/tmp/den7/d3v.py`; Kur'an verisi okumaz):
- Token harf sayıları [3, 5, 4, 6, 2, 7, 3], çekilişler L = 10, 9: ayet 1 = token 1–3 (12 harf; 10. harf 3. tokende), R = 18; ayet 2: 9. harf 6. tokende, R = 3 → 7. token katılır, R = 0. **2 ayet, 2 boy çekilişi**, sonra (c). (A) okuması (Σ L = 10, 19) sınırları token 3 ve 5 sonuna koyardı: farklı dizi → seçilen tanım fark yaratıyor ve belgede açıkça (B).
- [4 × 10], L = 9, 9, 9: (B) → 3 ayet (3 / 3 / 4 token), 3 çekiliş; (A) → 4 sınır. Her adım tek sonuç.
V-1 özeti §8.2 ile tutarlı ("o boydaki son harfi içeren token" = L'inci harf).

## 2. md. 112 işlenişi ✓
- md. 112a / 112b kullanıcı sözleri ("(a) Koşulmasın", "(c) Yalnız raporlansın") günlükte ve §17'de aynen; seçilmeyenler (112a: (b), (c); 112b: (a) 0,179 aynen, (b) 0,5) yazılı.
- §8.2: karar (i) + (ii) + V-7; (iii) hesaplanır, kapıyı düşürmez; ana kapıda ve K6 kol kapısında aynı ✓. §0, §6.3, §13, §15, V-1 aynı dilde.
- §10 (vii) cümlesi md. 112'deki metinle **karakter karakter aynı** (program karşılaştırması: KARARLAR'da var, ön-kayıtta var).
- Şansla düşme (yeniden hesap): (i) P(Bin(500; 0,05) > 37) = 0,00766; (ii) P(ort < 0,468 | μ = 0,505, σ = 0,2887/√500) = 0,00208; koşul başına 1 − (1−a)(1−b) = 0,00972 ≈ %0,97 ✓; 8 koşul 1 − 0,9903⁸ = %7,50 ✓ (birleşim %7,8 ✓); 9 koşul %8,40 ✓; K6 tek koşul ≈ %1,0 ✓. Eski %8,7 / %9,7 / %1,1 yalnız tarihsel notlarda kalıyor.

## 3. Kart 9 son metni ✓
- Aynen alıntılar (matematikçi kart 6 Kart 8 / 9 / 12; denetçi rapor 6 Kart 8 / 9 / 12): 6 / 6 kaynakta birebir (boşluk normalleştirmesiyle).
- Sade teknik terimsiz; "göremeyebilir", "takılabilir" kipleri öngörüyü bilgi gibi sunmuyor (Z-5 / Z-7 tipi çelişki yok); seçeneklerin üçü de Sade'de anılıyor. Gövdede K6 uyarısı "öngörü; yön ve büyüklük ölçülmedi", süre "kestirim" ✓.

## Öneriler (bağlayıcı değil; kart gitmesini engellemez)
- **Ö-20** §6.3 (satır 561–562): "(iii) büyük olasılıkla düşer" / "(iii) düşer" md. 112b sonrasında "(iii) büyük olasılıkla aşılır" olmalı (hemen altındaki cümle doğru; kozmetik).
- **Ö-21** §17 Kart 9 denetçi satırı yanındaki "Sürüm 3.5'i denetçi ve matematikçi henüz görmedi" notu bu raporla eskidi; kart sorulmadan önce yönetici güncellemeli. Matematikçinin sürüm 3.5 incelemesi (dondurma ön şartı 2) hâlâ açık; Kart 9 için bağlayıcı şart yalnız Z-6'ydı.
- **Ö-22** §8.2 "parça ≥ 101 harftir" ifadesi parça boyunun boşluk dahil mi olduğunu söylemiyor; R boşluksuz sayılıyor. Tanımın tek anlamlılığını ve "boş ayet doğmaz"ı etkilemez (L ≥ 8 yeter); sürüm 4'te bir kelimeyle netleşebilir.
- **Z-3** (devreden; yöneticinin işi, ön şart 9).
