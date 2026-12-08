# İ'râb tartışmalıları uygulaması — KARARLAR md. 104b–c / 105a–c (2026-12-08)

Öncül: `notlar/IRAB_UYGULAMA_md89.md` §5 (9 tartışmalı kayıt). Uygulayan: dilbilimci. Commit yöneticide.

## Ne yapıldı
- `tablolar/morph_duzeltme.json` listesine **5 kayıt** eklendi (sona). Kayıt sayısı 276'dan **281**'e çıktı.

  | morph adresi | biçim | geçiş | karar |
  |---|---|---|---|
  | 12:43:14:2 | أُخَرَ | NOM → ACC | md. 104b |
  | 12:43:15:1 | يَابِسَٰتٍ | GEN → ACC | md. 104b |
  | 72:23:5:2 | رِسَٰلَٰتِهِۦ | GEN → ACC | md. 104c |
  | 2:200:9:1 | أَشَدَّ | GEN → ACC | md. 105a |
  | 11:71:9:1 | يَعْقُوبَ | GEN → ACC | md. 105b |

- **4 teyit** (ACC kalıyor, düzeltme kaydı değil): bunlar yalnız `_meta.teyit_md105` alanına adres + "ACC teyit" + madde olarak yazıldı.
  4:77:25:1 أَشَدَّ (md. 105a) · 10:61:34:1 أَصْغَرَ · 10:61:38:1 أَكْبَرَ · 58:7:30:1 أَكْثَرَ (md. 105c).
- Adresler `tablolar/irab_tarama_oneri.json` dosyasının tartışmalı kayıtlarından okundu. O dosya değişmedi (SHA `4220fe65…`, önce ve sonra aynı).
- `veri/morph.txt` değişmedi: `742bfac59941b2cb09736d5b7aae694af50792261fb8450cbf6afafcc340645f`.
- `_meta` değişiklikleri: `kayit` 276'dan 281'e çıktı. Yeni alanlar `ek_md105` ve `teyit_md105` eklendi. Öteki alanlar aynı kaldı; bu da assert ile doğrulandı.
- Betik: `betikler/onarim_md105/irab_tartismali_uygula.py`, SHA-256 `6c2a1f7174203428a6358e7c2ee2f1ab70e2d904e1cdcc8b079a8ce8ef1685fa`.
  - Tek seferliktir. İkinci koşuda "DUR" deyip çıkış 1 verir; bu sınandı.
  - `--dogrula` kipi salt okurdur ve GEÇTİ.
  - md. 89a betiğinin yardımcılarını içe aktarır. Bu yüzden yazım biçimi ve yükleyici dökümü önceki uygulamayla aynıdır.

| | `morph_duzeltme.json` SHA-256 |
|---|---|
| eski (276 kayıt) | `06577655e872ac25378bc9398baf64a48747dad071d574a2a9ccd71cc4617c67` |
| yeni (281 kayıt) | `f0ab71003bf76d2a8d7d359f1a433d2e257c87819714c832664c824ae459c7b8` |

## Kontroller (hepsi assert; hepsi geçti)
1. Tartışmalı kayıtlar tam 9 tane. Adresleri 5 değişiklik + 4 teyit kümesine eşit. Her kayıtta kullanıcı kararı öneri dosyasındaki `onerilen` / `egilim` ile aynı.
2. Adresler benzersiz. 5 yeni adres önceki 276 kayıtla çakışmıyor. Teyit adreslerinin hiçbiri düzeltme listesinde değil.
3. Morph etiketindeki hal `mevcut` ile aynı. `cikar` etiket içinde tam bir kez geçiyor (ham ve `|` sınırlı). Uygulanınca hal ACC oluyor ve etiketin öteki alanları değişmiyor.
4. Teyit adreslerinin morph etiketi ACC.
5. Önceki 276 kayıt bayt düzeyinde aynı. Eski dosyanın kayıt bloğu yeni dosyada aynen var (`,\n` ile devam ediyor).
   `git diff -U0` çıktısında değişen yerler yalnız şunlar:
   - `kayit` satırı;
   - `ek_md89a` satırı (yalnız sona virgül aldı);
   - yeni `_meta` alanları;
   - sona eklenen 45 satır.
6. Yükleyici sınaması:
   - `sunum/okuyucu/uret.py` `morph_oku`: 276 kayıtlık taban ile 281 kayıtlık katman karşılaştırıldı. Uygulanan kayıt 276'dan 281'e çıktı. Değişen segment tam olarak bu 5 adres; her birinde hal ACC; kök, lemma, yüzey ve rol aynı.
   - `betikler/k3_olcum.py` `morph_kur(True)`: 281/281 kayıt uygulandı. Ham morph ile fark kümesi, dosyadaki 281 adresin tamamı (30 + 246 + 5). Teyit adreslerinde ham ile katman aynı, hal ACC.
7. `cd tablolar && python ../betikler/turkce_denetim.py` → TOPLAM 0.

## Notlar
- `betikler/onarim_md89/irab_uygula.py --dogrula` artık düşüyor. Bu beklenen bir durum: o betik 276 kayıtlık hâli doğrulamaya sabitlenmiştir (`kayit == 276` assert'i). md. 89a durumunun kaydı olarak tarihseldir.
- md. 89 raporunun §4 listesi aynen geçerli (okuyucu sitesinin yeniden üretimi, K3 parmağının SHA'sı, o7 betiğinin kayıtları silme riski, aktör tablosu ve defter). Bir ek: o7 yeniden koşulursa bu 5 kayıt ve `teyit_md105` alanı da silinir.
- 11:71 ve 10:61 / 58:7 için kıraat notlarının en-Neşr'den doğrulanması açık (md. 105b–c).
- md. 105'e göre altın küme (md. 101c) bu değişiklikten sonra donar.
