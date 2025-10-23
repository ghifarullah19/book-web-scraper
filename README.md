# Web Scraper: books.toscrape.com

Skrip python sederhana untuk melakukan scraping data pada situs web [books.toscrape.com](http://books.toscrape.com/).
Skrip ini dibuat untuk ekstraksi data spesifik dari situs web tersebut, seperti judul buku, harga, dan rating. Lalu, data yang diekstraksi juga berupa kategori buku.
Skrip ini dibangun menggunakan library `Selenium` untuk mengotomatisasi browser dan `BeautifulSoup` untuk parsing HTML.

## Fitur Utama

- Membuka halaman utama situs web dan mengambil total jumlah buku yang ada.
- Mengambil daftar kategori buku yang tersedia.
- Masuk ke halaman `Historical Fiction` dan mengekstrak informasi buku seperti judul, harga, dan rating.
- Menangani pagination untuk mengekstrak data dari semua halaman dalam kategori tersebut.
- Menyimpan semua data yang terkumpul ke dalam satu file book.json

## Teknologi yang Digunakan

- Python 3.x
- Selenium
- BeautifulSoup
- WebDriver (msedgedriver)

## Cara Menggunakan

- Pastikan Anda telah menginstal Python 3.x di sistem Anda.
- Instal library yang diperlukan dengan menjalankan perintah berikut:
  ```bash
  pip install selenium beautifulsoup4
  ```
- Siapkan webdriver (msedgedriver) dan pastikan berada di PATH sistem Anda:
  - Unduh dari [situs resmi Microsoft Edge WebDriver](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/).
  - Letakkan file di direktori yang sama dengan skrip.
- Jalankan skrip Python:
  ```bash
  python main.py
  ```

## Struktur Folder

```
Web Scrapper/
├── main.py # Skrip utama scraper
├── msedgedriver.exe # Driver browser yang kamu download
└── book.json # (File ini akan terbuat setelah skrip dijalankan)
```

## Contoh Output

```json
{
  "metadata": {
    "source_url": "https://books.toscrape.com/",
    "total_books_scraped_from_homepage": 1000
  },
  "all_book_categories": [
    "Travel",
    "Mystery",
    "HistoricalFiction",
    "SequentialArt",
    "Classics"
    // ... (dan 45 kategori lainnya)
  ],
  "historical_fiction_books": [
    {
      "title": "Tipping the Velvet",
      "price_gbp": 53.74,
      "rating_stars": 1
    },
    {
      "title": "Forever and Forever: The Courtship of Henry Longfellow and Fanny Appleton",
      "price_gbp": 29.69,
      "rating_stars": 3
    },
    {
      "title": "A Flight of Arrows (The Pathfinders #2)",
      "price_gbp": 55.53,
      "rating_stars": 5
    }
    // ... (dan semua buku lainnya di kategori ini)
  ]
}
```
