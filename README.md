# Bookstore Sales Report / Kitapçı Satış Raporu

*[TR](#türkçe) | [EN](#english)*

---

## Türkçe

Bu proje, bir kitapçıya ait satış kayıtlarını içeren metin dosyasını okuyarak her kitabın toplam satış adedini ve toplam gelirini hesaplayan, sonuçları alfabetik sırayla bir rapor dosyasına yazan ve en çok gelir getiren kitabı döndüren bir Python uygulamasıdır.

### Özellikler
* **Dosya Okuma & Ayrıştırma:** `kitap,adet,birim_fiyat` formatındaki satırları okur; kampanya dönemlerindeki fiyat değişikliklerini satır bazında hesaplayarak toplar.
* **Veri Yapısı:** Kitap adlarını anahtar (key), `[toplam_adet, toplam_gelir]` listesini değer (value) olarak sözlükte (`dict`) saklar.
* **Alfabetik Raporlama:** Çıktı dosyasını kitap adlarına göre alfabetik sırayla (`sorted`) oluşturur.
* **En Çok Kazandıran Kitap:** En yüksek toplam geliri getiren kitabı döndürür. Eşitlik durumunda alfabetik olarak önce gelen kitap seçilir.
* **Boş Satır Kontrolü:** Veri dosyasındaki boş satırları atlayarak güvenli çalışır.

### Dosya Yapısı
* `bookstore_sales_report.py` — Ana Python kaynak kodu (`analyze_sales` fonksiyonu).
* `sales1.txt` — Örnek girdi veri dosyası.

### Kullanım

Program iki girdi alır:
1. Okunacak veri dosyasının adı (örnek: `sales1.txt`)
2. Oluşturulacak rapor dosyasının adı (örnek: `myreport1.txt`)

```bash
python3 bookstore_sales_report.py
```

#### Örnek Girdi (`sales1.txt`)
```text
Python,3,200
Algorithms,2,300
Networks,4,250
Python,2,200
Algorithms,1,300
Networks,2,250
```

#### Terminal Çıktısı
```text
Networks
```

#### Oluşturulan Rapor (`myreport1.txt`)
```text
Algorithms,3,900
Networks,6,1500
Python,5,1000
```

---

## English

This project is a Python script that reads bookstore sales records from a text file, calculates the total quantity sold and total revenue per book, writes the summary alphabetically to an output report file, and returns the highest-grossing book.

### Features
* **File Parsing & Calculation:** Reads lines in `book,quantity,unit_price` format and accumulates revenue per transaction to accurately handle varying/discounted prices.
* **Data Structure:** Uses a dictionary mapping each book title to a `[total_quantity, total_revenue]` list.
* **Alphabetical Output:** Writes the report sorted alphabetically by book title.
* **Top-Grossing Selection:** Returns the book with the highest total revenue (breaking ties alphabetically).
* **Empty Line Handling:** Safely skips blank lines in the input file.

### Usage

The program takes two inputs from standard input:
1. Input sales data filename (e.g., `sales1.txt`)
2. Output report filename (e.g., `myreport1.txt`)

```bash
python3 bookstore_sales_report.py
```

#### Sample Output (stdout)
```text
Networks
```

#### Generated Report (`myreport1.txt`)
```text
Algorithms,3,900
Networks,6,1500
Python,5,1000
```

---

**Author / Geliştirici:** [Sıla Mercan](https://github.com/mercansila03)
