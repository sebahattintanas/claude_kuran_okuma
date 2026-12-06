# T2 — M adaylarının ailelere kümelenmesi (kümeleyici talimatı)

Bağlam: Bir Kuran korpusu nicel-dilbilim çalışmasında 230 aday "mekanik teste çevrilebilir" (M) sınıflandı
(`/home/claude/claude_kuran_okuma/tablolar/t2_tur/kaynak/m_adaylar.json`). Her kaydın bir test taslağı var
(`olcu`, `veri`, `null`, `yon`, `dislanan`) ve neredeyse hepsinde tanımda insan kararı gereken bir nokta (`belirsizlik`).
Amaç: adayları **aynı veriyi, aynı türden ölçüyü ve aynı tanım kararlarını paylaşan ailelere** ayırmak; böylece kullanıcı
ortak tanım kararlarını aile başına bir kez verir, aile tek ön-kayıtla sınanır.

## Kurallar
- Hiçbir ölçüm koşma, sayı / istatistik hesaplama (körlük). Git kullanma, depoda dosya değiştirme.
- `/home/claude/t2_out/kume/` altında yalnız kendi çıktı dosyana yaz; başka kümeleyicinin dosyasını açma.
- Her aday **tam bir aileye** girer. Hiçbir aileye uymayanlar `TEKIL` ailesine.
- Hedef 8–25 aile; aile en az 3 aday (TEKIL hariç). Aile ölçütü konu değil **ölçüm altyapısı**dır: ortak veri alanı,
  ortak birim (token / ayet / sûre / sûre çifti), ortak null türü ve ortak açık tanım kararları.
- `ortak_kararlar`: ailedeki adayların `belirsizlik` alanlarında tekrar eden tanım soruları; her biri için 2–4 seçenek
  ve kaç adayı ilgilendirdiği (`etkilenen`: numara listesi). Yalnız tek adaya özgü kararları `aday_ozel_kararlar` altına yaz.

## Çıktı (tek JSON, UTF-8)
```json
{"kumeleyici": "K1",
 "aileler": [
  {"kod": "F01", "ad": "fâsıla sınıfı dağılımı", "tanim": "1-2 cümle: ortak veri, birim, null türü",
   "uyeler": [184, 427, 509],
   "ortak_kararlar": [{"soru": "fâsıla sınıf tanımı", "secenekler": ["...", "..."], "etkilenen": [184, 427, 509]}],
   "aday_ozel_kararlar": [{"no": 509, "soru": "..."}]}
 ]}
```
Bitince doğrula (`python3`): 230 numaranın her biri tam bir kez. Son mesajında yalnız: dosya yolu, aile sayısı,
her ailenin kodu-adı-üye sayısı (tek satırda), TEKIL sayısı.
