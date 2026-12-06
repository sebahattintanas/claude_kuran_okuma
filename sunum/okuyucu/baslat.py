#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kur'an okuyucu (v2) — tek komutla başlat.

    python baslat.py            # gerekirse veriyi üretir, Diyanet'i dener, sunucuyu açar, tarayıcıyı açar
    python baslat.py --port 8800
    python baslat.py --yeniden  # site verisini zorla yeniden üret
    python baslat.py --tarayicisiz

Sunucu yalnız 127.0.0.1'e (bu bilgisayara) bağlanır; ağdaki başka makineler erişemez.
Kapatmak için: Ctrl+C.
"""
import argparse
import functools
import http.server
import json
import socket
import sys
import threading
import webbrowser
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path.insert(0, str(BURASI))
import uret  # noqa: E402


def _utf8():
    for akis in (sys.stdout, sys.stderr):
        if hasattr(akis, "reconfigure"):
            try:
                akis.reconfigure(encoding="utf-8")
            except Exception:
                pass


def veri_guncel_mi():
    kaynak = uret.VERI / "kaynak.json"
    if not kaynak.exists() or not (uret.VERI / "indeks.json").exists():
        return False, "site verisi yok"
    try:
        k = json.loads(kaynak.read_text(encoding="utf-8"))
        if k.get("surum") != uret.SURUM:
            return False, f"betik sürümü değişti ({k.get('surum')} → {uret.SURUM})"
        for rel, sha in k.get("girdiler", {}).items():
            yol = uret.DEPO / rel
            if not yol.exists() or uret.sha256_dosya(yol) != sha:
                return False, f"girdi değişti: {rel}"
    except Exception as e:
        return False, f"kaynak.json okunamadı: {e}"
    return True, "güncel"


def bos_port(tercih):
    for p in [tercih] + list(range(tercih + 1, tercih + 30)):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", p))
                return p
            except OSError:
                continue
    raise SystemExit("Boş port bulunamadı.")


class Isleyici(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".json": "application/json; charset=utf-8",
                      ".js": "text/javascript; charset=utf-8",
                      ".css": "text/css; charset=utf-8",
                      ".html": "text/html; charset=utf-8",
                      ".svg": "image/svg+xml"}

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def log_message(self, *a):  # sessiz
        pass


def main():
    _utf8()
    ap = argparse.ArgumentParser(description="Kur'an okuyucuyu yerelde başlat")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--yeniden", action="store_true", help="site verisini zorla yeniden üret")
    ap.add_argument("--tarayicisiz", action="store_true", help="tarayıcıyı açma")
    ap.add_argument("--diyanetsiz", action="store_true", help="Diyanet indirmeyi deneme")
    arg = ap.parse_args()

    # 1) Diyanet: yoksa indirmeyi dene; olmazsa site 'indirilmedi' der.
    diyanet_yeni = False
    if not (uret.YEREL / "diyanet.json").exists() and not arg.diyanetsiz:
        try:
            uret.diyanet_indir(zaman_asimi=30)
            diyanet_yeni = True
        except Exception as e:
            print(f"Diyanet meali indirilemedi ({e.__class__.__name__}: {e}).")
            print("  Site Diyanet sütununda 'indirilmedi' gösterecek. Sonra tekrar: python uret.py --diyanet")

    # 2) Site verisi
    guncel, neden = veri_guncel_mi()
    if arg.yeniden or not guncel:
        print(f"Site verisi üretiliyor ({'zorla' if arg.yeniden else neden})…")
        try:
            uret.uret()
        except uret.TestHatasi as e:
            print(f"\nHATA: {e}\nSite verisi üretilemedi; sunucu başlatılmadı.")
            return 1
    else:
        print("Site verisi güncel.")
        # Diyanet ve katmanlar her açılışta tazelenir (ucuz)
        try:
            kv = json.loads((uret.DEPO / uret.GIRDILER["kuran_veri"]).read_text(encoding="utf-8-sig"))
            sayilar = {s["no"]: len(s["ayetler"]) for s in kv["sureler"]}
            if diyanet_yeni or not (uret.VERI / "diyanet.json").exists() or \
                    (uret.YEREL / "diyanet.json").exists() and \
                    (uret.YEREL / "diyanet.json").stat().st_mtime > (uret.VERI / "diyanet.json").stat().st_mtime:
                uret.diyanet_site(sayilar)
        except uret.TestHatasi as e:
            print(f"UYARI: Diyanet testi düştü, Diyanet gösterilmeyecek: {e}")
            hedef = uret.VERI / "diyanet.json"
            if hedef.exists():
                hedef.unlink()
        uret.katmanlari_topla()
        uret.kok_notlari_topla(uret.site_kokleri())  # ekip notları da her açılışta tazelenir

    # 3) Sunucu (yalnız localhost)
    port = bos_port(arg.port)
    isleyici = functools.partial(Isleyici, directory=str(uret.SITE))
    sunucu = http.server.ThreadingHTTPServer(("127.0.0.1", port), isleyici)
    adres = f"http://127.0.0.1:{port}/"
    print(f"\nOkuyucu açık: {adres}\nKapatmak için Ctrl+C.")
    if not arg.tarayicisiz:
        threading.Timer(0.6, lambda: webbrowser.open(adres)).start()
    try:
        sunucu.serve_forever()
    except KeyboardInterrupt:
        print("\nKapatıldı.")
    finally:
        sunucu.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
