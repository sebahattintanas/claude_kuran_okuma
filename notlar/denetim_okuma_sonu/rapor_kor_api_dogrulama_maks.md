# Denetim: `kor_api.py` `--dogrulama-maks` (md. 136 doğrulaması için araç onarımı)

Tarih: 2026-12-11 · Denetçi (bağımsız, salt okur; API çağrısı yok, commit yok).
Denetlenen: `betikler/kor/kor_api.py` çalışma ağacı değişikliği (HEAD `12bb59ae…` → çalışma ağacı `763eb518…`),
`notlar/okuma2/KOR_API_DOGRULAMA_MAKS_DEGISIKLIK.md`.

## Sonuç: **GEÇER** (araç değişikliği ve not). Gerçek koşudan önce B1 düzeltilmeli (komut; araç değil).

## Yöntem
- `git show HEAD:betikler/kor/kor_api.py` (eski) ve çalışma ağacı (yeni) ayrı dosyalara kopyalandı; `sha256sum`:
  eski `12bb59ae5042d23b8fd908fb124007e02da557fdf037f810ff7dd738575ffc34`, yeni `763eb5183d74d9d5f988524967621e23b1e9f8df6c90a7131a7e00f481b5e3d0` — notla eşit.
- `urllib.request.urlopen` sahte işlevle değiştirildi (gövde yakalanır; yanıt: thinking + redacted_thinking + text bloklu, `usage.output_tokens_details.thinking_tokens`=7),
  sahte anahtar, `PYTHONHASHSEED=0`, betikler `runpy` ile gerçek argparse yolundan (`__main__`) koşturuldu. Ağ yok.

## İddia–kanıt
| İddia | Sonuç |
|---|---|
| Varsayılan (500) eski davranışı bayt bayt korur | DOĞRU. 2 model × 4 soru: eski ve yeni gövdeler bayt bayt eşit. |
| Varsayılanla opus 4 SHA = `dogrulama_2026-12-08.json` `gonderilen_sha256` | DOĞRU (14728ed8…, f0b11342…, c8e48325…, caab13de…); `q26/dogrulama_q26.json` ile de eşit. |
| 16000'de yalnız `max_tokens` farklı | DOĞRU. JSON alan karşılaştırması: fark kümesi = {max_tokens}; anahtar sırası aynı; ayrıca bayt düzeyinde `"max_tokens": 500` → `"max_tokens": 16000` yer değiştirmesi 16000 gövdesini birebir verir. |
| Nottaki 16000 SHA tablosu (8 değer) | DOĞRU, bağımsız olarak aynı 8 değer üretildi. |
| `temperature` gönderilmez | DOĞRU; bütün gövdelerde anahtarlar yalnız `max_tokens, messages, model`. |
| Kayda yalnız alan eklenir | DOĞRU. Üst düzeyde yalnız `dogrulama_maks`; yanıt başına yalnız 4 alan; eski alanların değerleri eşit (zaman hariç) ve eski anahtar sırası yeni sıranın öneki. |
| `oku` gövdesi değişmez (Q-26) | DOĞRU. Q-26 talimat + paket ile eski = yeni = `e70518d9…` = `q26/manifest.json` beklenen değeri = `yanit_t1/t2/t3.json` `gonderilen_sha256`. |
| `sure_tahmin` gövdesi değişmez | DOĞRU (`kural_ozeti_paket_TASLAK0.md`, 2 tekrar: eski = yeni = `eada7831…`). |
| Yeni alanlar `oku`/`sure_tahmin` kayıtlarına da eklenir | DOĞRU (yalnız ekleme). |
| Uç durum: `usage` içinde `output_tokens_details` yok | `dusunme_belirtec` = None, `dusunme_blok_sayisi` = 0, hata yok. |

Otomatik denetimler: `turkce_denetim.py` 0 karşılıksız kök. `anahtar_denetim.py` (PYTHONHASHSEED=0) tabanla tek fark
"taranan 83827 / taban 83696", BOZUK 258 eşit — önceden bilinen fark (kapanış Bekleyen 6), bu değişiklikle ilgisiz (kor_api.py Arapça anahtar içermez).
`boyut_denetim.py` okuma metni değişmediği için uygulanmadı.

## Seviye değerlendirmesi
Seviye 1 "sonucu etkilemeyen araç onarımı" sınıfına UYAR: varsayılan yol gönderilen gövdeyi değiştirmez, geçmiş kayıtlar yeniden üretilebilir,
kayda yalnız alan eklenir; betik dondurulmamış (docstring "Dondurulmadı"; depoda eski SHA'ya atıf yapan donmuş manifest yok — grep: yalnız bu not).
Ancak 16000 ile yapılacak gerçek koşu Seviye 3'tür (md. 136 zaten kullanıcı onaylı; "oturum başına 1 gerçek koşu" kotası için bkz. B2).

## Bulgular
- **B1 (gerçek koşudan önce zorunlu; komut):** Denetlenen notta PowerShell komutu YOK. Tek hazır komut `notlar/OTURUM_2026-12-11_KAPANIS.md` sat. 42'dedir ve
  `--dogrulama-maks 16000` içermez; olduğu gibi koşulursa yine 500 gider ve md. 136 sınanmaz. Komut şu biçimde güncellenmeli (argümanlar betikle uyumlu, sınandı):
  `& "$HOME\kapi-venv\Scripts\python.exe" betikler\kor\kor_api.py dogrulama --model claude-fable-5-2 --dogrulama-maks 16000 --cikti ciktilar\kor\dogrulama_fable_16000.json`
  Koşu sonrası denetim: 4 `gonderilen_sha256` nottaki fable 16000 satırına eşit; her yanıtta `max_tokens_gonderilen`=16000.
- **B2 (karar / kota):** "16000 iki modelde eşit" için opus tarafı: Q-26 `oku` çağrıları zaten 16000 ile 200 döndü (`manifest` beklenen gövde max_tokens 16000; t1–t3 kayıtlı).
  Yönetici bunu opus kanıtı sayacaksa yazılı belirtmeli; opus'u da `dogrulama --dogrulama-maks 16000` ile koşmak isteniyorsa ikinci gerçek koşu olur → kota sorusu kullanıcıya.
- **B3 (hata yolu; engel değil):** HTTPError'da `sys.exit`, JSON kaydı yazılmaz (eski ve yeni aynı davranış; sahte 400 ile sınandı: 1 çağrı, dosya yok).
  Engel değildir: md. 136'da 400 zaten "başarısız → (b) düşer" sonucudur ve konsol iletisi (kod + gövdenin ilk 500 karakteri) bunu taşır. İki risk: (i) 2.–4. çağrıda hata olursa önceki başarılı
  yanıtlar yalnız konsolda kalır; (ii) 404 (model adı yok) ile 400 (max_tokens) aynı yoldan çıkar. Öneri: kullanıcı konsol çıktısını aynen kopyalasın, yönetici hata kodu + iletiyi kayda geçirsin.
  Hata kaydı yazan bir değişiklik istenirse ayrı araç onarımı olarak yapılır (Seviye 1), bu koşu için gerekmez. `URLError` (ağ) yakalanmaz — önceden de öyleydi.
- **B4 (küçük; belge):** kod yorumu "Q-26'da blok yokken de bu alanda geldi" — eski kayıtlar içerik blok türlerini saklamadığı için "blok yoktu" kısmı kayıttan doğrulanamaz
  (yalnız `thinking_tokens` > 0 doğrulanır: 2026-12-08 76/158/72/135; Q-26 oku 5481/3825/4518). Yorum "kayıtta blok türü tutulmuyordu" diye yumuşatılabilir. Sonucu etkilemez.
- **B5 (küçük; belge):** docstring "Kullanım" bölümünde `--dogrulama-maks` yok; kapanış notu "sat. 64" atfı artık bayat (sabit kalktı, çağrı sat. 75). İsteğe bağlı.
- **B6 (commit hijyeni):** çalışma ağacında ilgisiz değişiklikler var (`ONKAYIT_okuma2_sema_taslak.md`, `PILOT_KRITIK_YOL.md`, `KART_KA4/5/6_TASLAK.md`, `SEMA_117_DEGISIKLIK.md`).
  Bu onarımın commit'i yalnız `betikler/kor/kor_api.py` + `notlar/okuma2/KOR_API_DOGRULAMA_MAKS_DEGISIKLIK.md` (+ bu rapor) yollarıyla yapılmalı; `git add -A` kullanılmamalı.
  Commit'ten sonra `git show HEAD:betikler/kor/kor_api.py | sha256sum` = `763eb518…` denetlenmeli. Windows tarafında `git pull` sonrası aynı SHA (md. 120 `-text`).
