# DeteksiPadi · Klasifikasi penyakit daun padi dengan Naive Bayes dan KNN

**Tugas Besar Kecerdasan Buatan · Pengenalan Pola · Teknik Komputer, Universitas Telkom · 2026–2027**

[Demo lokal](#demo-lokal) · [Simulasi satu foto](dokumentasi/simulasi.md) · [Evaluasi](#evaluasi-lima-kelas) · [Data dan lisensi](data/README.md) · [Riwayat pengerjaan](dokumentasi/logbook.md) · [Tim](dokumentasi/team.md)

Apakah ciri warna dan tekstur dapat membedakan daun yang tampak sehat dari empat penyakit padi? DeteksiPadi mengubah satu foto menjadi 29 angka dan membandingkan dua cara mengambil keputusan. Gaussian Naive Bayes memilih kelas dengan skor log terbesar. KNN melihat kelas yang paling sering muncul di antara tetangga terdekat.

**Temuan utama.** KNN mengklasifikasikan 950 dari 1.103 foto uji dengan benar (86,13%). Gaussian Naive Bayes benar pada 685 foto (62,10%). Pada 24 foto berpenyakit, keduanya keliru memilih Sehat. Hasil ini menunjukkan mengapa kesepakatan dua model belum cukup untuk memastikan kondisi tanaman.

![Hasil pada foto uji sehat-0002.jpg di Chromium. Kedua model memilih Sehat.](dokumentasi/demo-sehat.jpg)

## Demo lokal

Buka salinan repositori pada folder yang memuat `jalankan.py`. Gunakan Python 3.12. Model sudah tersedia. Demo hanya memakai pustaka standar Python untuk menjalankan server lokal.

| Sistem | Perintah dari folder proyek |
|---|---|
| Windows | `py -3.12 jalankan.py` |
| Linux atau macOS | `python3 jalankan.py` |

1. Buka [halaman klasifikasi](http://127.0.0.1:8000/#analisis). Pilih **Sehat** lalu **Lihat perhitungan**. Contoh ini menghasilkan 11 suara Sehat dari 11 tetangga. [Telusuri hitungannya](dokumentasi/simulasi.md).
2. Pilih **Unduh hasil** untuk memeriksa 29 fitur, skor log dan suara dalam JSON. Klik **Mulai ulang**, lalu coba **Blast** atau unggah JPG, PNG atau WebP hingga 10 MB.
3. Buka **Evaluasi model** untuk melihat dua matriks kebingungan dan pemilihan K. Buka **Metode** untuk meninjau pembagian data dan ciri visual tiap kondisi. Tekan Ctrl+C di terminal untuk menghentikan server.

Foto unggahan diproses di browser. Python digunakan untuk mengolah data, melatih, mengevaluasi dan mengekspor model. JavaScript menggunakan parameter yang sama untuk prediksi tanpa mengirim foto ke server.

## Dari foto ke keputusan

| Tahap | Proses yang dapat diperiksa |
|---|---|
| 1. Data | [Unduh dan verifikasi SHA-256](src/download_dataset.py). Empat penyakit berasal dari Sethy melalui AgML. Kelas Sehat berasal dari bagian Healthy milik minhhungg. |
| 2. Pembersihan | [Penyaringan dan pengelompokan](src/check_dataset.py). Dari 1.882 foto sehat, 655 lolos seleksi latar terang. Dari 5.932 foto penyakit, 1.138 salinan identik dikeluarkan. |
| 3. Pembagian | [Manifest](hasil/manifest.csv) mencatat nama, label, hash, kelompok visual dan subset. Sebanyak 971 kelompok dipisahkan agar foto sangat mirip tidak tersebar antara latih dan uji. |
| 4. Fitur | [Ekstraksi Python](src/fitur.py) mengambil sampel pada kisi 160 × 160. Rata-rata dan simpangan baku R, G, B, saturasi, kecerahan, proporsi hijau, proporsi merah dan tekstur menghasilkan 16 angka. Histogram 12 rentang rona dan 1 kategori netral melengkapinya menjadi **29 fitur**. |
| 5. Pelatihan | [Standardisasi dan validasi](src/latih.py) memakai parameter dari data latih setiap lipatan. Setelah K dipilih, model dilatih pada seluruh data latih dan dinilai dengan data uji terpisah. |
| 6. Prediksi | Bandingkan [implementasi Python](src/prediksi.py) dengan [perhitungan browser](docs/klasifikasi.js). [Kode antarmuka](docs/app.js) menampilkan hasil dan peringatan ketika kedua model berbeda. |

### Distribusi data

| Kondisi | Latih | Uji | Unik |
|---|---:|---:|---:|
| Hawar daun bakteri (Bacterial Blight) | 1.038 | 288 | 1.326 |
| Blas (Blast) | 768 | 192 | 960 |
| Bercak cokelat (Brown Spot) | 966 | 234 | 1.200 |
| Tungro | 1.052 | 256 | 1.308 |
| Sehat | 522 | 133 | 655 |
| **Jumlah** | **4.346** | **1.103** | **5.449** |

Kelas Sehat ditambahkan agar foto yang tampak sehat tidak selalu dipaksa masuk ke kelas penyakit. Leaf Smut tidak tercakup dalam data yang digunakan. [Distribusi dan grafik](hasil/distribusi.md) · [Asal data, lisensi dan cara mengunduh](data/README.md)

### Mengapa K = 11?

K dipilih dengan validasi silang lima lipatan berbasis kelompok pada 4.346 foto latih. F1 makro memberi bobot yang sama pada tiap kelas.

| K | 3 | 5 | 7 | 9 | 11 |
|---|---:|---:|---:|---:|---:|
| Rerata F1 makro | 79,90% | 79,89% | 80,31% | 80,27% | **80,48%** |

K = 11 unggul sekitar 0,16 poin persentase atas K = 7 sebelum pembulatan. Selisihnya kecil dan hanya berlaku untuk kandidat serta pembagian ini. [Skor setiap lipatan](hasil/validasi.csv)

## Evaluasi lima kelas

| Model | Benar | Akurasi | Presisi makro | Recall makro | F1 makro |
|---|---:|---:|---:|---:|---:|
| Gaussian Naive Bayes | 685 | 62,10% | 60,23% | 63,79% | 59,59% |
| KNN (K = 11) | 950 | **86,13%** | **84,50%** | **85,73%** | **84,92%** |

**Kesalahan yang perlu diperhatikan.** KNN mengenali 130 dari 133 foto sehat, tetapi juga menyebut 24 dari 970 foto berpenyakit sebagai sehat. Untuk Blast, KNN mengenali 108 dari 192 foto (56,25%). Sebanyak 36 foto Blast diprediksi sebagai hawar daun bakteri. Analisis per kelas memperlihatkan kesalahan yang mudah terlewat jika hanya melihat akurasi.

<details>
<summary>Buka kedua matriks kebingungan dan contoh perhitungan metrik</summary>

Baris menunjukkan label sebenarnya. Kolom menunjukkan prediksi. BB = Bacterial Blight, BL = Blast, BS = Brown Spot, TU = Tungro, SH = Sehat.

**Gaussian Naive Bayes**

| Aktual | BB | BL | BS | TU | SH |
|---|---:|---:|---:|---:|---:|
| BB | 96 | 66 | 12 | 12 | 102 |
| BL | 48 | 60 | 36 | 12 | 36 |
| BS | 12 | 30 | 168 | 0 | 24 |
| TU | 0 | 0 | 9 | 246 | 1 |
| SH | 5 | 1 | 11 | 1 | 115 |

**KNN**

| Aktual | BB | BL | BS | TU | SH |
|---|---:|---:|---:|---:|---:|
| BB | 252 | 24 | 0 | 0 | 12 |
| BL | 36 | 108 | 24 | 12 | 12 |
| BS | 0 | 30 | 204 | 0 | 0 |
| TU | 0 | 0 | 0 | 256 | 0 |
| SH | 1 | 1 | 0 | 1 | 130 |

Contoh untuk kelas Sehat pada KNN. Presisi = 130 / (130 + 24) = 84,42%. Recall = 130 / (130 + 3) = 97,74%. F1 = 260 / (260 + 24 + 3) = 90,59%. Metrik makro adalah rata-rata nilai per kelas. Akurasi = jumlah diagonal / jumlah gambar uji.

</details>

[Prediksi per foto](hasil/prediksi.csv) · [Metrik lengkap](hasil/evaluasi.json) · [Analisis kelas sehat](dokumentasi/lima-kelas.md)

**Batas penggunaan.** Data sehat dan penyakit berasal dari dua sumber berbeda. Kamera, pencahayaan dan latar dapat memengaruhi keputusan. Model tetap memilih salah satu dari lima kelas saat menerima objek lain. Uji lanjutan perlu memakai foto berlabel dari lokasi dan perangkat yang sama untuk seluruh kelas, dengan tanaman uji yang tidak digunakan saat pelatihan.

## Memeriksa program Python

Setelah memasang dependensi dengan tiga perintah pertama di bawah, jalankan `python -m src.uji` dari lingkungan virtual untuk memeriksa model yang sudah disertakan tanpa mengunduh data mentah. [Kode pengujian](src/uji.py) memeriksa jumlah data, pemisahan kelompok, matriks kebingungan, serta hasil lima contoh. [Versi lingkungan eksperimen](hasil/versi.txt).

### Mereproduksi pelatihan di Windows

```cmd
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m src.download_dataset
.venv\Scripts\python.exe -m src.check_dataset
.venv\Scripts\python.exe -m src.latih
.venv\Scripts\python.exe -m src.uji
```

Unduhan dua sumber memerlukan sekitar 857 MB. Proses ini menulis ulang
hasil evaluasi, parameter model, dan foto contoh. Gunakan branch kerja.
Baca [sumber dan lisensi](data/README.md) serta
[evaluasi lima kelas](dokumentasi/lima-kelas.md).

## Dokumentasi kelompok

- [Pembagian tugas](dokumentasi/team.md)
- [Rencana pengembangan](dokumentasi/roadmap.md)
- [Catatan pengerjaan](dokumentasi/logbook.md)
- [Panduan kontribusi](CONTRIBUTING.md)
- [Evaluasi awal empat kelas](dokumentasi/evaluasi-model.md)
- [Pengujian website empat kelas](dokumentasi/pengujian-website.md)

## Transparansi penggunaan AI

ChatGPT dan Codex digunakan untuk merancang alur, menulis dan memperbaiki kode, mengolah data, melatih dan menguji model, menafsirkan metrik, menulis dokumentasi serta membuat sebagian commit dan Pull Request. [Riwayat pengerjaan](dokumentasi/logbook.md) membedakan bukti perubahan dari pembagian peran. Versi empat kelas disimpan sebagai arsip. Gunakan hasil lima kelas untuk membahas versi sekarang.
