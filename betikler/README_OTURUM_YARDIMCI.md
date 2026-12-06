# oturum_* — okuma yardımcıları (ölçüm üretmez)

Karar: KARARLAR_okuma_sonu md. 53a (2026-12-06, kullanıcı "A").

`oturum_ortak.py`, `oturum_say.py`, `oturum_lem.py`, `oturum_lemdizi.py`, `oturum_tetik.py`, `oturum_tetik_s1.py`, `oturum_xy.py`
sûre 43 oturumunda (2026-10-12) yeniden yazılıp depoya kondu. Hepsi **salt-okur**: hiçbir kayda, tabloya ya da
ölçüm alanına yazmaz; yalnız okuma metnindeki iddiaları (harekesiz kalıp, lemma / kök sayımı, tetik ↔ satır,
mercek [x/y] ↔ ölçüm) sayar ve denetler. Bu yüzden okuma boyunca geçerli olan araç dondurma kuralını ihlal etmez;
ön-kayıtlı testlerin girdisi değildir.

Notlardaki komut satırları bu yollarla yazıldığı için betikler yerinde kalır (taşınmaz).

**S2 notu:** `oturum_tetik.py` ◈K tetik listesinde `فلك` kökünü kısıtsız tarar (S1 kısıtları uygulanır, S2 uygulanmaz).
Okuma bittiği için betik değiştirilmedi. Yeniden kullanılırsa S2 (`notlar/ONKAYIT_mercekler.md` §8) uygulanmalı:
فلك yalnız lemma فَلَك (2 token) ile tetikler; فُلْك tetiklemez.
