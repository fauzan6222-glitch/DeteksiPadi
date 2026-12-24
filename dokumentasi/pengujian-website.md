# Pengujian Website DeteksiPadi

## 1. Tujuan

Pengujian dilakukan untuk memastikan bahwa website
DeteksiPadi dapat menjalankan fungsi klasifikasi
penyakit daun padi menggunakan Gaussian Naive Bayes
dan K-Nearest Neighbor.

Pengujian juga dilakukan untuk memeriksa konsistensi
hasil prediksi antara implementasi Python dan JavaScript.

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

Aktifkan lingkungan virtual Python dan jalankan
perintah berikut dari direktori utama proyek.

```cmd
python jalankan.py
```

Buka alamat berikut melalui browser.

http://127.0.0.1:8000

## 4. Pengujian Fungsional

| ID | Skenario | Hasil yang Diharapkan | Status |
|---|---|---|---|
| U01 | Membuka website | Halaman utama tampil | Lulus |
| U02 | Menekan tombol pilih foto | Pemilih berkas terbuka | Perlu konfirmasi |
| U03 | Mengunggah JPG | Gambar berhasil diproses | Lulus |
| U04 | Mengunggah PNG | Gambar berhasil diproses | Belum diuji |
| U05 | Mengunggah WebP | Gambar berhasil diproses | Belum diuji |
| U06 | Memilih gambar contoh | Hasil klasifikasi muncul | Lulus |
| U07 | Menampilkan Naive Bayes | Prediksi ditampilkan | Lulus |
| U08 | Menampilkan KNN | Prediksi ditampilkan | Lulus |
| U09 | Membuka detail perhitungan | Skor dan suara tampil | Lulus |
| U10 | Mengunduh hasil | Berkas JSON tersedia | Belum diuji |
| U11 | Menekan mulai ulang | Halaman kembali ke kondisi awal | Belum diuji |
| U12 | Membuka evaluasi model | Metrik evaluasi tampil | Lulus |
| U13 | Membuka metode | Penjelasan metode tampil | Lulus |
| U14 | Mengunggah berkas selain gambar | Berkas ditolak | Belum diuji |
| U15 | Mengunggah gambar lebih dari 10 MB | Gambar ditolak | Belum diuji |
| U16 | Mengunggah gambar seragam | Pesan kesalahan tampil | Belum diuji |
| U17 | Menggunakan drag and drop | Gambar berhasil diproses | Belum diuji |
| U18 | Membuka melalui layar kecil | Tampilan dapat digunakan | Belum diuji |

## 5. Pengujian Konsistensi Prediksi

| Gambar | GaussianNB Python | KNN Python | Status Browser |
|---|---|---|---|
| 0.jpg | Bacterial Blight | Bacterial Blight | Belum diuji |
| 1.jpg | Blast | Brown Spot | Sesuai |
| 2.jpg | Brown Spot | Brown Spot | Sesuai |
| 3.jpg | Tungro | Tungro | Belum diuji |

Hasil pengujian browser pada gambar Blast dan Brown Spot
menunjukkan bahwa prediksi kedua algoritma konsisten
dengan hasil pengujian Python.

## 6. Hasil Pengujian Klasifikasi

### 6.1 Pengujian Brown Spot

Pengujian dilakukan menggunakan gambar 2.jpg.

| Kelas | Skor Log Naive Bayes | Suara KNN |
|---|---:|---:|
| Bacterial Blight | -34,28 | 0 |
| Blast | -67,44 | 0 |
| Brown Spot | -21,09 | 9 |
| Tungro | -81,97 | 0 |

Gaussian Naive Bayes menghasilkan prediksi Brown Spot
karena kelas tersebut memiliki skor log terbesar.

KNN menghasilkan prediksi Brown Spot karena seluruh
sembilan tetangga terdekat berasal dari kelas tersebut.

Kedua algoritma menghasilkan prediksi yang sesuai
dengan label gambar.

![Pengujian Brown Spot](bukti-pengujian/01-unggah-brown-spot.webp)

### 6.2 Pengujian Blast

Pengujian dilakukan menggunakan gambar BLAST1_026.jpg.

| Kelas | Skor Log Naive Bayes | Suara KNN |
|---|---:|---:|
| Bacterial Blight | -147,41 | 0 |
| Blast | -38,59 | 0 |
| Brown Spot | -2114,48 | 9 |
| Tungro | -72,77 | 0 |

Gaussian Naive Bayes menghasilkan prediksi Blast,
sedangkan KNN menghasilkan prediksi Brown Spot.

Gaussian Naive Bayes berhasil mengenali kelas sebenarnya
pada gambar tersebut.

KNN mengalami kesalahan klasifikasi karena sembilan
tetangga terdekat berasal dari kelas Brown Spot.

Perbedaan ini memperlihatkan karakteristik pengambilan
keputusan masing-masing algoritma.

![Pengujian Blast](bukti-pengujian/04-klasifikasi-blast.webp)

## 7. Pengujian Halaman Evaluasi

Halaman evaluasi berhasil menampilkan hasil performa
kedua algoritma klasifikasi.

| Metrik | Gaussian Naive Bayes | KNN |
|---|---:|---:|
| Akurasi | 66,80% | 85,77% |
| Macro F1-Score | 63,98% | 83,76% |
| Prediksi Benar | 648 | 832 |
| Prediksi Salah | 322 | 138 |
| Total Data Uji | 970 | 970 |

### 7.1 Recall Setiap Kelas

| Penyakit | Gaussian Naive Bayes | KNN |
|---|---:|---:|
| Bacterial Blight | 52,08% | 91,67% |
| Blast | 31,25% | 56,25% |
| Brown Spot | 82,05% | 87,18% |
| Tungro | 96,09% | 100% |

Tungro memiliki nilai recall tertinggi pada kedua model.

Blast memiliki nilai recall terendah pada kedua model
sehingga menjadi salah satu fokus pengembangan lebih lanjut.

### 7.2 Pemilihan Parameter K

| Nilai K | Rata-rata Macro F1 Validasi |
|---|---:|
| 3 | 77,80% |
| 5 | 77,77% |
| 7 | 77,85% |
| 9 | 77,88% |
| 11 | 77,57% |

Nilai K sebesar 9 dipilih berdasarkan rata-rata
Macro F1 tertinggi dari kandidat yang diuji
menggunakan validasi silang lima lipatan.

![Halaman Evaluasi](bukti-pengujian/03-evaluasi-model.webp)

## 8. Pengujian Halaman Metode

Halaman metode berhasil menampilkan informasi berikut:

- Sumber dataset.
- Jumlah gambar awal.
- Jumlah gambar unik.
- Pembagian data latih dan data uji.
- Pengelompokan gambar untuk mengurangi kebocoran data.
- Ekstraksi 29 fitur warna dan tekstur.
- Standardisasi fitur.
- Prinsip kerja Gaussian Naive Bayes.
- Prinsip kerja K-Nearest Neighbor.

![Halaman Metode](bukti-pengujian/02-halaman-metode.webp)

## 9. Kriteria Keberhasilan

Pengujian dinyatakan berhasil apabila:

- Website dapat dijalankan.
- Gambar yang memenuhi persyaratan dapat diproses.
- Kedua algoritma menghasilkan prediksi.
- Hasil prediksi konsisten dengan pengujian Python.
- Berkas yang tidak sesuai dapat ditolak.
- Informasi evaluasi dapat ditampilkan.
- Hasil klasifikasi dapat diunduh.

## 10. Keterbatasan Sistem

Model klasifikasi hanya mengenali empat kelas penyakit.

- Bacterial Blight
- Blast
- Brown Spot
- Tungro

Model belum memiliki kelas daun sehat dan objek
selain daun padi.

Hasil klasifikasi merupakan prediksi komputasional
yang memerlukan verifikasi lebih lanjut dalam
penggunaan di lapangan.

## 11. Kesimpulan Sementara

Pengujian awal menunjukkan bahwa fungsi utama
klasifikasi website dapat dijalankan.

Website berhasil memproses gambar JPG, menampilkan
prediksi Gaussian Naive Bayes dan KNN, menampilkan
detail perhitungan, serta menyajikan informasi
evaluasi dan metode penelitian.

Hasil prediksi pada dua gambar yang diperiksa melalui
browser sesuai dengan hasil prediksi Python.

Sebanyak 8 dari 18 skenario pengujian fungsional
telah terverifikasi lulus berdasarkan bukti yang tersedia.

Pengujian tambahan diperlukan untuk memastikan
seluruh fungsi website berjalan sesuai kebutuhan.