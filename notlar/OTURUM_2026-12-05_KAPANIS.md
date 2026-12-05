# Oturum kapanışı — 2026-12-05 (esmâ ön-kaydı H1-H4)

## Yapılan
- Esmâ ön-kaydı (`ONKAYIT_esma_katmanlari.md`) hazırlandı, tanımlar tek tek kullanıcı kararıyla kapatıldı
  (KARARLAR md. 15–36), `TANIM_esma_h14.md` sürüm 2 ve `betikler/esma_h14.py` donduruldu, **tek koşu** yapıldı.
- 14 bağımsız denetim eşlik etti (`DENETIM_esma_suzgec_2026-12-04.md`).

## Sonuç (ön-kayıt §8.15, §8.15a)
| Test | Sonuç | Hüküm |
|---|---|---|
| H1 (R payının sûreler arası yayılımı) | p = 0,0000024 | **desteklendi** — yalnız "sûreden sûreye rastlantıdan fazla değişiyor" |
| H4 (iki küme, siluet) | p = 0,519 | **desteklenmedi** |
| H2a / H2b (ton × sınıf) | p = 0,033 / 0,0102 | hükümsüz (körlük ihlâli, §8.14-20) |
| H3 (mühür × bant) | ana p = 0,0000024; esmâ tokenleri çıkınca p = 0,92 | hükümsüz — tanımsal örtüşme |

H1 sonrası keşif (ön-kayıtlı değil, `KESIF_h1_sonrasi.md`): fazla-yayılım bütün sınıf göstergelerinde var; baskın
eksen lafzın (A) sûreler arası dağılımı; ölçü R'ye özgü değil. Hükmü değiştirmez.

## Bekleyen — hepsi kullanıcı kararı
1. **H1 kontrol sorusu** (kavm, kitap, yevm gibi sık kelimelerde aynı yayılım var mı): BEKLİYOR. Koşudan önce sekiz
   nokta tanımlanacak (`KESIF_h1_sonrasi.md` §4); "körlük kısmen bozuk" etiketiyle ön-kayıt.
2. **ELENENLER'in birlikte yeniden okunması** (`ELENENLER.md`, `tablolar/elenenler.json`) — "Sonunda yeniden okuruz".
3. Aday 435 ekleri (Ek A/B/C; sekiz tanımsız nokta, `ONKAYIT_435_ek.md` §8) ve tanrısal 1P turu.
4. `TAM_OKUMA_SONU_LISTESI.md`'deki öteki K kararları, toplu eşitlemeler ve ön-kayıtlı testler.
5. H1'den doğabilecek yeni aday (R ayetlerinin söz/dua bağlamı) — yalnız fikir; kayıt açılmadı.

## Yeni oturum için
- Depo `sebahattintanas/claude_kuran_okuma`, `main`. Kurulum: temiz klon `k/`, itme ağacı `repo/`, düz çalışma
  kopyası `calisma/` (betikler, tablolar, veri, ciktilar, bulgular düz dizinde).
- Dondurulmuşlar değişmez: `betikler/esma_h14.py` (f94a41aa…), `notlar/TANIM_esma_h14.md` (0d950981…), ön-kayıtlar
  (değişiklik yalnız §8 sapma kaydı olarak eklenir). Kayıtlar geriye dönük yeniden yazılmaz.
- Taban denetimi: `PYTHONHASHSEED=0 python3 betikler/anahtar_denetim.py` → BOZUK 70.
- Git: yalnız `main`'e itme; `checkout` / `reset` / zorla itme yok.
- Usul: her adımda bağımsız denetçi; tanımsız her nokta kullanıcıya tek tek sorulur; kararlar kullanıcının sözüyle
  `KARARLAR_okuma_sonu.md`'ye (sıradaki madde 37); ön-kayıtsız her bakış "keşif" etiketi taşır.
- İlk okunacaklar: bu dosya → `KARARLAR_okuma_sonu.md` md. 15–36 → `KESIF_h1_sonrasi.md` → `ELENENLER.md` →
  `TAM_OKUMA_SONU_LISTESI.md`.
