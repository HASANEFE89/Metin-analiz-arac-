Metin Analiz Aracı

Verilen bir metni analiz eder ve bazı temel bilgileri gösterir.

ne yapar:

Toplam kelime sayısını hesaplar
En sık geçen kelimeleri listeler
Harflerin kaç kez kullanıldığını gösterir

gereksinimler:

* Python 3

Ek bir kütüphane gerektirmez!!!

# kullanım

1. Dosya ile kullanım:

Terminalden şu şekilde çalıştırılır:

```id="j5x9ra"
python main.py dosya.txt
```

---

2. Manuel metin girerek kullanım:

```id="c0o0cc"
python main.py
```

Program senden metin girmeni ister.
Metni yapıştırdıktan sonra:

Windows: `Ctrl + Z` yapılır sonrasında Enter basılır
Linux / Mac: `Ctrl + D`

---

Örnek çıktı:

```id="5ey2y1"
========================================
WORD COUNT
========================================
Total words: 120

========================================
TOP 10 MOST FREQUENT WORDS
========================================
  python               10
  code                 8

========================================
LETTER FREQUENCY
========================================
  a: 15
  b: 3
  c: 7
========================================
```

önemli notlar!!!

Büyük/küçük harf farkı dikkate alınmaz
Noktalama işaretleri kelime sayımına dahil edilmez
Sadece harfler harf frekansına dahil edilir

