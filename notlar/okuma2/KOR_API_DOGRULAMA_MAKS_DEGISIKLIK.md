# `kor_api.py` — doğrulama modunda `max_tokens` bayrağı (araç onarımı, Seviye 1 aday)

Tarih: 2026-12-11. Atıf: KARARLAR md. 136 (okuyucu A = `claude-opus-5-5`, okuyucu B = `claude-fable-5-2`, B doğrulanmadı);
`notlar/OTURUM_2026-12-11_KAPANIS.md` "Bekleyen 1". API çağrısı yapılmadı; Kur'an metni gönderilmedi.

## Ne
- Yeni bayrak `--dogrulama-maks` (tamsayı, **varsayılan 500 = eski sabit**). `dogrulama` modu önceden `cagir(..., maks=500)` sabitini
  kullanıyordu; `--maks` (16000) bu moda geçmiyordu. Bu yüzden md. 136'nın "`max_tokens` 16000 iki modelde eşit" sınaması yapılamıyordu.
- Kayda yalnız EKLENEN alanlar (eski alanlar ve değerleri değişmedi):
  - üst düzey: `dogrulama_maks`;
  - her çağrıda (`cagir` dönüşü; bu yüzden `oku` ve `sure_tahmin` kayıtlarına da eklenir): `max_tokens_gonderilen`,
    `icerik_turleri` (yanıt içerik blok türleri), `dusunme_blok_sayisi` (`thinking` + `redacted_thinking`),
    `dusunme_belirtec` (`usage.output_tokens_details.thinking_tokens`; Q-26'da düşünme bu alanda geldi, yoksa `null`).
  - Zaten vardı: `model_yanit` (yanıtın `model` alanı), `durma` (`stop_reason`), `kullanim` (`usage`, girdi / çıktı belirteci).
- Soru metinleri (`DOGRULAMA_SORULARI`), gövde biçimi, `temperature` gönderilmemesi DEĞİŞMEDİ.

## Neden
md. 136 doğrulaması B modelinin 16000'i kabul ettiğini (API 400 vermediğini) ve A ile eşitliği sınar. Eski varsayılan 500 olarak
kalır; böylece Q-26 / 2026-12-08 doğrulama kayıtları aynı gövdeyle yeniden üretilebilir.

## SHA
| | sha256 |
|---|---|
| eski `betikler/kor/kor_api.py` | `12bb59ae5042d23b8fd908fb124007e02da557fdf037f810ff7dd738575ffc34` |
| yeni `betikler/kor/kor_api.py` | `763eb5183d74d9d5f988524967621e23b1e9f8df6c90a7131a7e00f481b5e3d0` |

## Gövde SHA karşılaştırması (kuru sınama, API yok)
Yöntem: `urllib.request.urlopen` sahte işlevle değiştirildi, gönderilen gövde yakalandı; eski (yedek) ve yeni sürüm aynı
4 soruyla çalıştırıldı (`PYTHONHASHSEED=0`).

- **Varsayılan (500):** eski ve yeni sürüm gövdeleri bayt bayt aynı, iki modelde de. `claude-opus-5-5` için 4 SHA,
  depodaki gerçek kayıt `ciktilar/kor/dogrulama_2026-12-08.json` içindeki `gonderilen_sha256` değerleriyle de birebir aynı
  (`14728ed8…`, `f0b11342…`, `c8e48325…`, `caab13de…`). Soru dizgeleri de kayıttakiyle aynı.
- **`--dogrulama-maks 16000`:** gövde yalnız `max_tokens` alanında farklıdır (diff ile: `max_tokens` çıkarılınca gövdeler eşit),
  bu yüzden `gonderilen_sha256` 500'lük kayıtlardan FARKLIDIR; bu beklenen durumdur. Beklenen değerler:

| model | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| claude-opus-5-5, 16000 | `482f437b1305d628f98f97785a3496b6d9601e3d747e15a2a77bdd4df6983e5c` | `e2a859ee0747b2f434b97e7ec4012477857322ccb753418f9075eb4ad67f8713` | `685b32bd4745a5a32a4c6150d74edb97209859bb1b6a52ae4eac4d544af27fb3` | `802096c6e849d11f849bdaa9008ac885ae3138a85547b7c1da24b3dcf0c156c6` |
| claude-fable-5-2, 16000 | `452cc3eea60ecb57569b8a33d765b253dad33a661d3e8f4ac54b9cfa446a4055` | `79dc652f133b88ebc35545c01084e98dd87a6603c54ecb2463719238ea164fd8` | `7b771fabe1e6dbea7b94228e5916cafc454ccc35cc7b64be2fa0e5adfb066db7` | `c918ba16214dc2e274c392a0515a4ae7403c6a023d3b9cce970eb4dbd00e5113` |

`temperature` hiçbir gövdede yok (denetlendi).

## Sınırlar
- Kuru sınama yalnız gövdeyi ve kayıt alanlarını sınar; gerçek API davranışını (16000 kabulü, düşünme, güvenlik önlemleri) sınamaz.
- API 400 dönerse betik `sys.exit` ile durur ve JSON kaydı YAZILMAZ; hata metni yalnız konsoldadır. Sonuç elle kayda geçirilmelidir
  (davranış değiştirilmedi).
- Doğrulama soruları kısa yanıt üretir; 16000 kabulü (400 yok) sınanır, uzun çıktının 16000 içinde bitip bitmediği sınanmaz
  (o, md. 140 P-4 / pilot çağrılarının işi).
- Yeni alanlar `cagir` üzerinden `oku` ve `sure_tahmin` kayıtlarına da eklenir (yalnız ekleme; gönderilen gövde değişmez).
