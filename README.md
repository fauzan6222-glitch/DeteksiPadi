![DeteksiPadi — Klasifikasi kondisi daun padi dari foto](dokumentasi/sampul.svg)

# DeteksiPadi · Gaussian Naive Bayes dan KNN

**Tugas Besar Kecerdasan Buatan** · Teknik Komputer · Fakultas Teknik Elektro · Universitas Telkom · 2026–2027

[![Buka Website DeteksiPadi](https://img.shields.io/badge/Buka%20Website-DeteksiPadi-12684b?style=for-the-badge)](https://fauzan6222-glitch.github.io/DeteksiPadi/)

[**Coba klasifikasi**](https://fauzan6222-glitch.github.io/DeteksiPadi/#analisis) · [Evaluasi model](https://fauzan6222-glitch.github.io/DeteksiPadi/#evaluasi) · [Metode](https://fauzan6222-glitch.github.io/DeteksiPadi/#metode) · [Galeri tampilan](dokumentasi/galeri/README.md)

![Python 3.12](https://img.shields.io/badge/Python-3.12-245980) ![scikit-learn](https://img.shields.io/badge/scikit--learn-1.8.0-E7A346) ![5 kelas](https://img.shields.io/badge/Kelas-5-14644A) ![5.449 foto unik](https://img.shields.io/badge/Foto_unik-5.449-14644A) ![29 fitur](https://img.shields.io/badge/Fitur-29-14644A)

**Seberapa baik dua model mengenali penyakit dari warna dan tekstur daun?** Pada 1.103 foto uji yang sama, KNN mengenali **950 foto (86,13%)** dan Gaussian Naive Bayes mengenali **685 foto (62,10%)**. Keduanya keliru menyebut 24 foto berpenyakit sebagai sehat. Kesepakatan dua model belum cukup untuk memastikan kondisi tanaman.

| Tujuan | Akses cepat |
|---|---|
| Mencoba aplikasi | [Demo online](https://fauzan6222-glitch.github.io/DeteksiPadi/) · [Demo lokal](#demo-lokal) · [Panduan pengguna](dokumentasi/panduan-pengguna.md) · [Publikasi GitHub Pages](dokumentasi/publikasi.md) |
| Menelusuri satu prediksi | [Simulasi lengkap](dokumentasi/simulasi.md) · [Ekstraksi fitur](src/fitur.py) · [Pelatihan Python](src/latih.py) |
| Memeriksa eksperimen | [Hasil dan matriks](#evaluasi-lima-kelas) · [Arsitektur dan tujuh grafik](dokumentasi/arsitektur.md) · [25 skenario pengujian](dokumentasi/pengujian-lima-kelas.md) |
| Meninjau sumber | [Data dan lisensi](data/README.md) · [Referensi ilmiah](dokumentasi/referensi-ilmiah.md) · [Riwayat pengerjaan](dokumentasi/logbook.md) · [Tim](dokumentasi/team.md) |

## Coba dalam satu menit

1. Buka [DeteksiPadi](https://fauzan6222-glitch.github.io/DeteksiPadi/) tanpa login atau instalasi. Pilih **Sehat** lalu **Lihat perhitungan** untuk membandingkan skor log dan 11 suara KNN.
2. Klik **Mulai ulang**, pilih **Blast**, lalu buka [Evaluasi model](https://fauzan6222-glitch.github.io/DeteksiPadi/#evaluasi). KNN benar pada contoh tersebut, tetapi hanya mengenali 108 dari 192 foto Blast pada data uji.
3. Telusuri [simulasi satu foto](dokumentasi/simulasi.md) atau [prediksi seluruh data uji](hasil/prediksi.csv) untuk memeriksa hasilnya.

## Demo lokal

Dari folder yang memuat [jalankan.py](jalankan.py), jalankan salah satu perintah berikut. Model sudah disertakan. Demo memakai pustaka standar Python untuk melayani halaman dan tidak membutuhkan unduhan dataset.

| Sistem | Perintah |
|---|---|
| Windows | `py -3.12 jalankan.py` |
| Linux atau macOS | `python3 jalankan.py` |

1. Buka [halaman klasifikasi](http://127.0.0.1:8000/#analisis) di komputer yang menjalankan server. Pilih **Sehat → Lihat perhitungan**. Hasilnya 11 suara Sehat dari 11 tetangga. [Telusuri angka per fitur](dokumentasi/simulasi.md).
2. Pilih **Unduh hasil** untuk memeriksa fitur, skor log dan suara dalam JSON. Klik **Mulai ulang** untuk mencoba foto lain atau unggah JPG, PNG atau WebP hingga 10 MB.
3. Buka **Evaluasi model** untuk melihat kedua matriks dan pemilihan K. Buka **Metode** untuk meninjau distribusi data dan ciri visual. Tekan Ctrl+C di terminal untuk menghentikan server.

![Tampilan hasil prediksi contoh sehat pada Chromium](dokumentasi/demo-sehat.jpg)

*Contoh foto uji sehat-0002.jpg. Foto diproses di browser. Aplikasi tidak memverifikasi bahwa objek yang diunggah adalah daun padi.*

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

![Kinerja dua model pada data uji](dokumentasi/visualisasi/performa.png)

**Kesalahan yang perlu diperhatikan.** KNN mengenali 130 dari 133 foto sehat, tetapi juga menyebut 24 dari 970 foto berpenyakit sebagai sehat. Untuk Blast, KNN mengenali 108 dari 192 foto (56,25%). Sebanyak 36 foto Blast diprediksi sebagai hawar daun bakteri. Analisis per kelas memperlihatkan kesalahan yang mudah terlewat jika hanya melihat akurasi.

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

**Batas penggunaan.** Data sehat dan penyakit berasal dari dua sumber berbeda. Kamera, pencahayaan dan latar dapat memengaruhi keputusan. Model tetap memilih salah satu dari lima kelas saat menerima objek lain. Uji lanjutan perlu memakai foto berlabel dari lokasi dan perangkat yang sama untuk seluruh kelas, dengan tanaman uji yang tidak digunakan saat pelatihan.

## Peta kode sumber

| Tahap | Berkas dan fungsinya |
|---|---|
| Persiapan | [download_dataset.py](src/download_dataset.py) mengunduh dan memeriksa sumber. [check_dataset.py](src/check_dataset.py) membersihkan data, mengelompokkan foto dan membagi data. |
| Representasi | [fitur.py](src/fitur.py) menghasilkan 29 fitur. [klasifikasi.js](docs/klasifikasi.js) menjalankan perhitungan di browser. |
| Eksperimen | [latih.py](src/latih.py) memilih K, mengevaluasi dan mengekspor parameter. [prediksi.py](src/prediksi.py) memprediksi satu foto di Python. |
| Pemeriksaan | [uji.py](src/uji.py) memeriksa integritas dan prediksi. [uji_web.py](src/uji_web.py) menguji antarmuka. [visualisasi.py](src/visualisasi.py) menghasilkan tujuh grafik. |
| Demo | [jalankan.py](jalankan.py) melayani folder [docs](docs/) secara lokal. [app.js](docs/app.js) mengatur unggahan, hasil dan ekspor JSON. |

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

## Mengulang pengujian dan membuat grafik

Setelah memasang dependensi utama, aktifkan lingkungan virtual. Di CMD Windows gunakan `.venv\Scripts\activate.bat`.

```sh
python -m pip install -r requirements-demo.txt
python -m playwright install chromium
python -m src.uji_web
python -m src.visualisasi
```

[Uji browser](src/uji_web.py) menggunakan server sementara pada jalur /DeteksiPadi/. [Pembuatan grafik](src/visualisasi.py) memakai berkas hasil yang sudah tersedia. [Lihat semua grafik dan metodologi](dokumentasi/arsitektur.md).

## Dokumentasi kelompok

- [Pembagian tugas](dokumentasi/team.md)
- [Rencana pengembangan](dokumentasi/roadmap.md)
- [Catatan pengerjaan](dokumentasi/logbook.md)
- [Panduan kontribusi](CONTRIBUTING.md)
- [Evaluasi awal empat kelas](dokumentasi/evaluasi-model.md)
- [Pengujian website empat kelas](dokumentasi/pengujian-website.md)
