![DeteksiPadi — Klasifikasi kondisi daun padi dari foto](dokumentasi/sampul.svg)

# DeteksiPadi · Klasifikasi penyakit daun padi dengan Naive Bayes dan KNN

**Tugas Besar Kecerdasan Buatan**<br>
Kelompok 13 · TK-48-07 · Tahun Akademik 2026/2027<br>
S1 Teknik Komputer · Fakultas Teknik Elektro · Universitas Telkom<br>
**Dosen Pengampu:** Dr. Budhi Irawan, S.Si., M.T.

## Anggota Kelompok

| Nama | NIM | Tanggung Jawab |
|---|---|---|
| Farid Khaliq Ahmad | 101032400086 | Pengolahan dataset dan ekstraksi fitur |
| Muhammad Fauzan Firmansyah | 101032430024 | Pengembangan dan evaluasi model pembelajaran mesin |
| M Khairy Dzzaky Sudrajat | 101032400222 | Pengembangan website dan integrasi model |

## Tentang DeteksiPadi

**DeteksiPadi** adalah aplikasi web yang membandingkan prediksi **Gaussian Naive Bayes** dan **K-Nearest Neighbors (KNN)** dari satu foto daun padi. Unggah foto atau pilih contoh untuk melihat apakah kedua model mengenali salah satu dari empat penyakit atau menilai daun tampak sehat.

[![Coba DeteksiPadi](https://img.shields.io/badge/Coba-DeteksiPadi-12684b?style=for-the-badge)](https://fauzan6222-glitch.github.io/DeteksiPadi/)

[Contoh penggunaan](#coba-dalam-satu-menit) · [Cara kerja](#dari-foto-ke-keputusan) · [Hasil pengujian](#evaluasi-lima-kelas) · [Panduan teknis](#panduan-teknis) · [Informasi akademik](#informasi-akademik) · [Dokumentasi](#dokumentasi-kelompok)

## Mengapa DeteksiPadi dibuat?

Penyakit daun padi bisa mengganggu pertumbuhan tanaman. Salah satu tantangan dalam mengenalinya adalah kemiripan gejala pada daun. Bandingkan foto blas dan bercak cokelat di bawah. Bercak blas bisa memanjang dengan ujung meruncing, sementara bercak cokelat cenderung bulat atau lonjong. Ketika hanya sebagian daun terlihat atau pencahayaannya berubah, perbedaan ini bisa sulit dikenali.

![Lima contoh foto uji dari kiri ke kanan. Hawar daun bakteri, blas, bercak cokelat, tungro, dan daun sehat.](dokumentasi/visualisasi/kondisi-daun.jpg)

*Contoh dari [galeri foto uji](docs/contoh/). Foto penyakit berasal dari Prabira Kumar Sethy (2024) dan foto sehat dari minhhungg. Gambar dipotong dan disusun ulang untuk galeri. [Sumber dan lisensi](data/README.md).*

**Mengapa ada kelas sehat?** Jika semua pilihan berupa penyakit, model tetap akan memberi nama penyakit pada foto daun sehat. Dengan lima pilihan, model bisa mengenali pola daun yang tampak sehat. Kami kemudian menguji dua jenis kesalahan, yaitu daun sehat yang dianggap sakit dan daun sakit yang justru dianggap sehat.

### Bagaimana kedua model mengenali kondisi daun?

Tujuan penelitian ini adalah mengetahui model mana yang lebih tepat membedakan lima kondisi daun. Kami menggunakan foto latih, foto uji, dan **29 ciri warna serta tekstur** yang sama untuk kedua model. Contohnya, program mengukur seberapa hijau daun terlihat dan seberapa besar perbedaan terang-gelap antara piksel yang bersebelahan.

- **Gaussian Naive Bayes** menghitung kecocokan ciri foto dengan pola setiap kelas. Kelas dengan skor tertinggi menjadi prediksi.
- **KNN** mencari 11 foto latih yang paling mirip berdasarkan ciri tersebut. Setiap foto menyumbang satu suara, lalu kelas dengan suara terbanyak menjadi prediksi.

### Seberapa baik hasilnya?

Pada **1.103 foto uji**, KNN mengklasifikasikan **950 foto dengan benar (86,13%)** dan Gaussian Naive Bayes **685 foto (62,10%)**. Selisihnya 265 foto. Blas paling sulit dikenali oleh kedua model. KNN hanya mengenali 108 dari 192 foto blas.

> **Apakah dua prediksi “Sehat” selalu benar?** Pada 24 foto berpenyakit, kedua model sama-sama memilih Sehat. Gunakan hasil sebagai petunjuk awal, lalu periksa kondisi tanaman secara langsung. [Lihat analisis kesalahan](#analisis-kesalahan).

## Coba dalam satu menit

1. Buka [halaman klasifikasi](https://fauzan6222-glitch.github.io/DeteksiPadi/#analisis) tanpa akun atau instalasi. Pilih contoh **Sehat** atau unggah foto JPG, PNG, atau WebP hingga 10 MB. Foto diproses di peramban.
2. Pilih **Lihat perhitungan**. Pada contoh Sehat, skor Naive Bayes tertinggi dan seluruh 11 suara KNN mengarah ke kelas Sehat. [Ikuti perhitungannya dari piksel hingga prediksi](dokumentasi/simulasi.md).
3. Pilih **Unduh hasil** untuk menyimpan rincian dalam format JSON. Klik **Mulai ulang** dan coba **Blast**. Bandingkan satu prediksi itu dengan [hasil seluruh data uji](https://fauzan6222-glitch.github.io/DeteksiPadi/#evaluasi).

![Contoh hasil klasifikasi daun sehat dengan dua model di DeteksiPadi](dokumentasi/demo-sehat.jpg)

[Panduan pengguna](dokumentasi/panduan-pengguna.md) · [Galeri tampilan](dokumentasi/galeri/README.md) · [Metode di aplikasi](https://fauzan6222-glitch.github.io/DeteksiPadi/#metode) · [Jalankan secara lokal](#demo-lokal)

## Dari foto ke keputusan

Kami melatih kedua model dengan Python dan mengekspor parameter serta data yang diperlukan KNN ke [model.js](docs/model.js). Saat pengguna memilih foto, JavaScript di peramban menghitung 29 ciri dan menjalankan kedua model tanpa melatihnya kembali.

| Tahap | Proses yang dapat diperiksa |
|---|---|
| 1. Data | [Unduh dan verifikasi SHA-256](src/download_dataset.py). Empat penyakit berasal dari Sethy melalui AgML. Kelas Sehat berasal dari bagian Healthy milik minhhungg. |
| 2. Pembersihan | [Penyaringan dan pengelompokan](src/check_dataset.py). Dari 1.882 foto sehat, 655 lolos seleksi latar terang. Dari 5.932 foto penyakit, 1.138 salinan identik dikeluarkan. |
| 3. Pembagian | [Manifest](hasil/manifest.csv) mencatat nama, label, hash, kelompok visual dan subset. Sebanyak 971 kelompok dipisahkan agar foto sangat mirip tidak tersebar antara latih dan uji. |
| 4. Fitur | [Ekstraksi Python](src/fitur.py) mengambil sampel pada kisi 160 × 160. Rata-rata dan simpangan baku R, G, B, saturasi, kecerahan, proporsi hijau, proporsi merah dan tekstur menghasilkan 16 angka. Histogram 12 rentang rona dan 1 kategori netral melengkapinya menjadi **29 fitur**. |
| 5. Pelatihan | [Standardisasi dan validasi](src/latih.py) memakai parameter dari data latih setiap lipatan. Setelah K dipilih, model dilatih pada seluruh data latih dan dinilai dengan data uji terpisah. |
| 6. Prediksi | Bandingkan [implementasi Python](src/prediksi.py) dengan [perhitungan di peramban](docs/klasifikasi.js). [Kode antarmuka](docs/app.js) menampilkan hasil dan peringatan ketika kedua model berbeda. |

### Distribusi data

| Kondisi | Latih | Uji | Unik |
|---|---:|---:|---:|
| Hawar daun bakteri (Bacterial Blight) | 1.038 | 288 | 1.326 |
| Blas (Blast) | 768 | 192 | 960 |
| Bercak cokelat (Brown Spot) | 966 | 234 | 1.200 |
| Tungro | 1.052 | 256 | 1.308 |
| Sehat | 522 | 133 | 655 |
| **Jumlah** | **4.346** | **1.103** | **5.449** |

Penyakit lain, termasuk *leaf smut*, berada di luar cakupan model. [Distribusi dan grafik](hasil/distribusi.md) · [Asal data, lisensi dan cara mengunduh](data/README.md)

### Mengapa K = 11?

K dipilih dengan validasi silang lima lipatan berbasis kelompok pada 4.346 foto latih. F1 makro memberi bobot yang sama pada tiap kelas.

| K | 3 | 5 | 7 | 9 | 11 |
|---|---:|---:|---:|---:|---:|
| Rerata F1 makro | 79,90% | 79,89% | 80,31% | 80,27% | **80,48%** |

K = 11 unggul sekitar 0,16 poin persentase atas K = 7 sebelum pembulatan. Selisihnya kecil dan hanya berlaku untuk kandidat serta pembagian ini. [Skor setiap lipatan](hasil/validasi.csv)

## Evaluasi lima kelas

Akurasi menunjukkan proporsi foto yang dikenali dengan benar. Presisi mengukur seberapa sering prediksi suatu kelas benar, sedangkan *recall* mengukur berapa banyak foto dari kelas itu yang berhasil ditemukan. F1 menggabungkan keduanya. Rata-rata makro memberi bobot yang sama kepada setiap kelas.

| Model | Benar | Akurasi | Presisi makro | Recall makro | F1 makro |
|---|---:|---:|---:|---:|---:|
| Gaussian Naive Bayes | 685 | 62,10% | 60,23% | 63,79% | 59,59% |
| KNN (K = 11) | 950 | **86,13%** | **84,50%** | **85,73%** | **84,92%** |

![Kinerja dua model pada data uji](dokumentasi/visualisasi/performa.png)

### Analisis kesalahan

| Pertanyaan pada data uji | Gaussian Naive Bayes | KNN |
|---|---:|---:|
| Berapa foto sehat yang dianggap sakit? | 18 dari 133 | 3 dari 133 |
| Berapa foto sakit yang dianggap sehat? | 163 dari 970 | 24 dari 970 |
| Berapa foto blas yang dikenali dengan benar? | 60 dari 192 | 108 dari 192 |

**Contoh yang bisa diperiksa.** Cari `BLAST4_074.jpg` di [prediksi per foto](hasil/prediksi.csv). Label aslinya *Blast*, tetapi kedua model memilih Sehat. Kasus ini termasuk dalam 24 foto sakit yang sama-sama terlewat oleh kedua model.

Ketika nama berkas dicocokkan dengan [kelompok visual](hasil/manifest.csv), 12 foto blas berasal dari kelompok `1240` dan 12 foto hawar daun bakteri dari kelompok `2223`. Beberapa foto merupakan variasi yang sangat mirip. Angka 24 menghitung foto, sehingga kita tidak bisa menyimpulkan ada 24 tanaman berbeda.

![Dua matriks kebingungan pada skala warna yang sama](dokumentasi/visualisasi/matriks.png)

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

### Batas penggunaan

Aplikasi tidak memeriksa apakah objek pada foto benar-benar daun padi. Data sehat dan penyakit berasal dari dua sumber berbeda. Kamera, pencahayaan dan latar dapat memengaruhi keputusan. Model tetap memilih salah satu dari lima kelas saat menerima objek lain. Uji lanjutan perlu memakai foto berlabel dari lokasi dan perangkat yang sama untuk seluruh kelas, dengan tanaman uji yang tidak digunakan saat pelatihan.

## Panduan teknis

![Python 3.12](https://img.shields.io/badge/Python-3.12-245980) ![scikit-learn](https://img.shields.io/badge/scikit--learn-1.8.0-E7A346) ![5 kelas](https://img.shields.io/badge/Kelas-5-14644A) ![5.449 foto unik](https://img.shields.io/badge/Foto_unik-5.449-14644A) ![29 fitur](https://img.shields.io/badge/Fitur-29-14644A)

| Tujuan | Akses cepat |
|---|---|
| Mencoba aplikasi | [Demo daring](https://fauzan6222-glitch.github.io/DeteksiPadi/) · [Demo lokal](#demo-lokal) · [Panduan pengguna](dokumentasi/panduan-pengguna.md) · [Publikasi GitHub Pages](dokumentasi/publikasi.md) |
| Menelusuri satu prediksi | [Simulasi lengkap](dokumentasi/simulasi.md) · [Ekstraksi fitur](src/fitur.py) · [Pelatihan Python](src/latih.py) |
| Memeriksa eksperimen | [Hasil dan matriks](#evaluasi-lima-kelas) · [Arsitektur dan tujuh grafik](dokumentasi/arsitektur.md) · [25 skenario pengujian](dokumentasi/pengujian-lima-kelas.md) |
| Meninjau sumber | [Data dan lisensi](data/README.md) · [Referensi ilmiah](dokumentasi/referensi-ilmiah.md) · [Riwayat pengerjaan](dokumentasi/logbook.md) · [Tim](dokumentasi/team.md) |

### Demo lokal

Dari folder yang memuat [jalankan.py](jalankan.py), jalankan salah satu perintah berikut. Model sudah disertakan. Demo memakai pustaka standar Python untuk melayani halaman dan tidak membutuhkan unduhan dataset.

| Sistem | Perintah |
|---|---|
| Windows | `py -3.12 jalankan.py` |
| Linux atau macOS | `python3 jalankan.py` |

1. Buka [halaman klasifikasi](http://127.0.0.1:8000/#analisis) di komputer yang menjalankan server. Pilih **Sehat → Lihat perhitungan**. Hasilnya 11 suara Sehat dari 11 tetangga. [Telusuri angka per fitur](dokumentasi/simulasi.md).
2. Pilih **Unduh hasil** untuk memeriksa fitur, skor log dan suara dalam JSON. Klik **Mulai ulang** untuk mencoba foto lain atau unggah JPG, PNG atau WebP hingga 10 MB.
3. Buka **Evaluasi model** untuk melihat kedua matriks dan pemilihan K. Buka **Metode** untuk meninjau distribusi data dan ciri visual. Tekan Ctrl+C di terminal untuk menghentikan server.

### Peta kode sumber

| Tahap | Berkas dan fungsinya |
|---|---|
| Persiapan | [download_dataset.py](src/download_dataset.py) mengunduh dan memeriksa sumber. [check_dataset.py](src/check_dataset.py) membersihkan data, mengelompokkan foto dan membagi data. |
| Representasi | [fitur.py](src/fitur.py) menghasilkan 29 fitur. [klasifikasi.js](docs/klasifikasi.js) menjalankan perhitungan di peramban. |
| Eksperimen | [latih.py](src/latih.py) memilih K, mengevaluasi dan mengekspor parameter. [prediksi.py](src/prediksi.py) memprediksi satu foto di Python. |
| Pemeriksaan | [uji.py](src/uji.py) memeriksa integritas dan prediksi. [uji_web.py](src/uji_web.py) menguji antarmuka. [visualisasi.py](src/visualisasi.py) menghasilkan tujuh grafik. |
| Demo | [jalankan.py](jalankan.py) melayani folder [docs](docs/) secara lokal. [app.js](docs/app.js) mengatur unggahan, hasil dan ekspor JSON. |

### Memeriksa program Python

Untuk memeriksa model yang sudah disertakan tanpa mengunduh data mentah, jalankan perintah berikut dari direktori utama proyek di Windows.

```cmd
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m src.uji
```

[Kode pengujian](src/uji.py) memeriksa jumlah data, pemisahan kelompok, matriks kebingungan, serta hasil lima contoh. [Versi lingkungan eksperimen](hasil/versi.txt).

### Mereproduksi pelatihan di Windows

Setelah menyiapkan lingkungan di atas, lanjutkan dengan perintah berikut untuk mengulang eksperimen dari data mentah.

```cmd
.venv\Scripts\python.exe -m src.download_dataset
.venv\Scripts\python.exe -m src.check_dataset
.venv\Scripts\python.exe -m src.latih
.venv\Scripts\python.exe -m src.uji
```

Unduhan dua sumber memerlukan sekitar 857 MB. Proses ini menulis ulang
hasil evaluasi, parameter model, dan foto contoh. Gunakan cabang kerja terpisah.
Baca [sumber dan lisensi](data/README.md) serta
[evaluasi lima kelas](dokumentasi/lima-kelas.md).

### Mengulang pengujian dan membuat grafik

Setelah memasang dependensi utama, aktifkan lingkungan virtual. Di CMD Windows gunakan `.venv\Scripts\activate.bat`.

```sh
python -m pip install -r requirements-demo.txt
python -m playwright install chromium
python -m src.uji_web
python -m src.visualisasi
```

[Uji peramban](src/uji_web.py) menggunakan server sementara pada jalur /DeteksiPadi/. [Pembuatan grafik](src/visualisasi.py) memakai berkas hasil yang sudah tersedia. [Lihat semua grafik dan metodologi](dokumentasi/arsitektur.md).

## Informasi akademik

| Keterangan | Detail |
|---|---|
| Mata Kuliah | Kecerdasan Buatan |
| Kode Mata Kuliah | ACK3BAA3 |
| Program Studi | S1 Teknik Komputer |
| Fakultas | Teknik Elektro |
| Institusi | Universitas Telkom |
| Tahun Akademik | 2026/2027 |

## Dokumentasi kelompok

- [Pembagian tugas](dokumentasi/team.md)
- [Rencana pengembangan](dokumentasi/roadmap.md)
- [Catatan pengerjaan](dokumentasi/logbook.md)
- [Panduan kontribusi](CONTRIBUTING.md)
- [Evaluasi awal empat kelas](dokumentasi/evaluasi-model.md)
- [Pengujian website empat kelas](dokumentasi/pengujian-website.md)
