# Pengujian Website DeteksiPadi

## 1. Tujuan

Pengujian dilakukan untuk memastikan bahwa website
DeteksiPadi dapat menjalankan seluruh fungsi utama
klasifikasi penyakit daun padi dengan baik.

Pengujian juga bertujuan memeriksa konsistensi hasil
prediksi antara implementasi Python dan JavaScript.

## 2. Lingkungan Pengujian

| Komponen | Keterangan |
|---|---|
| Sistem Operasi | Windows |
| Bahasa Pemrograman | Python dan JavaScript |
| Versi Python | 3.12 |
| Browser | Microsoft Edge |
| Server | Server lokal Python |
| Alamat | http://127.0.0.1:8000 |
| Metode Pengujian | Black Box Testing |

## 3. Prosedur Menjalankan Website

Jalankan perintah berikut dari direktori utama proyek.

    python jalankan.py

Buka alamat berikut melalui browser.

    http://127.0.0.1:8000

## 4. Pengujian Fungsional

| ID | Skenario | Hasil yang Diharapkan | Status |
|---|---|---|---|
| U01 | Membuka website | Halaman utama tampil | Lulus |
| U02 | Menekan tombol pilih foto | Pemilih berkas terbuka | Belum diuji |
| U03 | Mengunggah JPG | Gambar berhasil diproses | Belum diuji |
| U04 | Mengunggah PNG | Gambar berhasil diproses | Belum diuji |
| U05 | Mengunggah WebP | Gambar berhasil diproses | Belum diuji |
| U06 | Memilih gambar contoh | Hasil klasifikasi muncul | Belum diuji |
| U07 | Menampilkan Naive Bayes | Prediksi ditampilkan | Belum diuji |
| U08 | Menampilkan KNN | Prediksi ditampilkan | Belum diuji |
| U09 | Membuka detail perhitungan | Skor dan suara tampil | Belum diuji |
| U10 | Mengunduh hasil | Berkas JSON tersedia | Belum diuji |
| U11 | Menekan mulai ulang | Halaman kembali ke kondisi awal | Belum diuji |
| U12 | Membuka evaluasi model | Metrik evaluasi tampil | Belum diuji |
| U13 | Membuka metode | Penjelasan metode tampil | Belum diuji |
| U14 | Mengunggah berkas selain gambar | Berkas ditolak | Belum diuji |
| U15 | Mengunggah gambar lebih dari 10 MB | Gambar ditolak | Belum diuji |
| U16 | Mengunggah gambar seragam | Pesan kesalahan tampil | Belum diuji |
| U17 | Menggunakan drag and drop | Gambar berhasil diproses | Belum diuji |
| U18 | Membuka melalui layar kecil | Tampilan dapat digunakan | Belum diuji |

## 5. Pengujian Konsistensi Prediksi

Hasil berikut merupakan acuan prediksi Python
untuk dibandingkan dengan hasil pada browser.

| Gambar | GaussianNB | KNN | Status Browser |
|---|---|---|---|
| 0.jpg | Bacterial Blight | Bacterial Blight | Belum diuji |
| 1.jpg | Blast | Brown Spot | Belum diuji |
| 2.jpg | Brown Spot | Brown Spot | Belum diuji |
| 3.jpg | Tungro | Tungro | Belum diuji |

## 6. Kriteria Keberhasilan

Pengujian dinyatakan berhasil apabila:

- Website dapat dijalankan.
- Gambar yang memenuhi persyaratan dapat diproses.
- Kedua algoritma menghasilkan prediksi.
- Hasil prediksi konsisten dengan pengujian Python.
- Berkas yang tidak sesuai dapat ditolak.
- Informasi evaluasi dapat ditampilkan.
- Hasil klasifikasi dapat diunduh.

## 7. Keterbatasan Sistem

Model klasifikasi hanya mengenali empat kelas penyakit.

- Bacterial Blight
- Blast
- Brown Spot
- Tungro

Model belum memiliki kelas daun sehat dan objek
selain daun padi.

Hasil klasifikasi merupakan prediksi komputasional
dan memerlukan verifikasi lebih lanjut untuk
penggunaan di lapangan.

## 8. Kesimpulan

Bagian ini akan dilengkapi setelah seluruh
skenario pengujian selesai dilaksanakan.