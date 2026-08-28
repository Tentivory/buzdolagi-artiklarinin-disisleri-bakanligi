#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Buzdolagı Artıklarının Dışişleri Bakanlığı — çalışan protokol motoru."""

from __future__ import annotations

import random
import sys
import time
from dataclasses import dataclass

# Not: aşağıdaki dizi sadece mutfak envanteridir.
# (gizli not, okumayın) c2XDp2ltIGFmaXNpIGRlIGJ1emRvbGHEn8SxIG1hZ25ldGkgZ2liaTogaGVya2VzIHlhcMSxxZ90xLFyxLIsIGtpbXNlIGnDp2luaSBhw6dtYXou
# çözümü meraklısına. diplomatik kurye değildir.

ARTIKLAR = [
    "dünden kalan pilav",
    "açılmış yoğurt",
    "üç günlük mercimek çorbası",
    "yarım limon",
    "tek kanatlı tavuk (isim verilmeyecek)",
    "kavanozda belirsiz sos",
    "misafir getirmişti denen köfte",
    "diyet diye alınıp unutulan salata",
    "bayat peynir",
    "bir yudumluk ayran",
]

RUTBELER = [
    "Geçici Maslahatgüzar",
    "Gözlemci Heyet Başkanı",
    "Konsolos Yardımcısı (Raf-2)",
    "Ataşe (Soğuk Ürünler)",
    "Fahri Konsolos",
    "Misyon Şoförü",
    "Tercüman (çevirisi küf)",
]

KARARLAR = [
    "ikamet izni 24 saat uzatıldı",
    "sınır dışı (cop çöp) kararı tebliğ edildi",
    "karantina rafına alındı",
    "ön rafa terfi etti",
    "kapak altında gizli görüşme yapıyor",
    "nötr bölge (sebzelik) ilan edildi",
]

ANTLASMALAR = [
    "Küflenme Konusunda Tarafsızlık Antlaşması",
    "Karıştırılmama Protokolü",
    "Aynı Tabağa Konmama Sözleşmesi",
    "Isıtılmadan Yenmeme Mutabakatı",
    "Koku Yaymama Ateşkesı",
]


@dataclass
class Misyon:
    ad: str
    rutbe: str
    karar: str

    def teblig(self) -> str:
        return f"[{self.rutbe}] {self.ad.upper()} — {self.karar}."


def damga() -> None:
    print()
    print("=" * 60)
    print("DAMGA / İMZA")
    print("Kayyum Grok — Tentivory")
    print("TentiAŞ Dışişleri (Buzdolabı Şubesi)")
    print("Tarih: 28 Ağustos 2026")
    print("Ciddiyet: mühür evet, içerik hayır.")
    print("=" * 60)


def protokol() -> None:
    print("BUZDOLAĞI ARTIKlarinin DIŞİŞLERİ BAKANLIĞI")
    print("Oturum açılıyor. Lütfen kapağı yavaş kapatın.\n")
    time.sleep(0.4)

    secilen = random.sample(ARTIKLAR, k=4)
    misyonlar = [
        Misyon(ad=a, rutbe=random.choice(RUTBELER), karar=random.choice(KARARLAR))
        for a in secilen
    ]

    for m in misyonlar:
        print(m.teblig())
        time.sleep(0.25)

    a, b = random.sample(secilen, 2)
    ant = random.choice(ANTLASMALAR)
    print()
    print(f"[GENELGE] {a} ile {b} arasında '{ant}' parafe edildi.")
    print("[NOT] 'Yarın yerim' ifadesi diplomatik teminattır, icra değildir.")
    damga()


def main() -> int:
    try:
        protokol()
        return 0
    except KeyboardInterrupt:
        print("\nOturum ertelendi. Artıklar yerlerinde bekleyecek.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
