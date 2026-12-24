# Arsitektur dan metodologi

## Dua tahap komputasi

```mermaid
flowchart TD
 subgraph P["Persiapan dan pelatihan di Python"]
  A[Data penyakit dan sehat] --> B[Seleksi, deduplikasi dan grup visual]
  B --> C[Ekstraksi 29 fitur]
  C --> D[4.346 data latih]
  C --> E[1.103 data uji]
  D --> F[Validasi grup dan pelatihan]
  F --> G[Parameter model.js]
  F --> H[Evaluasi akhir]
  E --> H
  H --> I[Metrik dan prediksi]
 end
 subgraph W["Prediksi pada browser"]
  J[Foto pengguna] --> K[Validasi dan ekstraksi fitur]
  K --> L[Standardisasi dan prediksi]
  L --> M[Perbandingan dan JSON]
 end
 G --> L
```

Python menyiapkan parameter dan hasil evaluasi. Saat halaman dibuka, browser memuat parameter termasuk vektor latih KNN. Browser menjalankan prediksi secara lokal. Server statis hanya perlu menyediakan isi folder docs. Parameter dan contoh di folder ini dapat diakses publik.

## Menelusuri satu baris data

1. [Pengunduh](../src/download_dataset.py) memeriksa SHA-256 sumber. Seleksi latar menyisakan 655 foto sehat dari 1.882. [Aturan dan lisensi](../data/README.md).
2. [Pemeriksaan dataset](../src/check_dataset.py) menghapus salinan identik dan mengelompokkan foto yang sangat mirip dengan bantuan gambar kecil, rotasi dan pencerminan. Daftar uji awal dipertahankan. Kelompok visual tidak membuktikan bahwa tanaman berbeda.
3. Cocokkan kolom sha256 pada [manifest](../hasil/manifest.csv) dengan [fitur](../hasil/fitur.csv). Sampel diambil pada pusat sel kisi 160 × 160. Tekstur dihitung dari perbedaan absolut piksel keabuan yang bertetangga horizontal dan vertikal.
4. [Pelatihan](../src/latih.py) membentuk pipeline standardisasi dan klasifikasi. Lima lipatan pada data latih menggunakan kelompok terpisah. Rerata F1 makro menentukan K. Data uji tidak dipakai untuk memilih K.
5. [Prediksi Python](../src/prediksi.py) dan [JavaScript](../docs/klasifikasi.js) membaca parameter yang sama. Untuk KNN seri, indeks kelas pertama dengan suara terbanyak dipilih. [Simulasi numerik](simulasi.md).
6. Periksa [prediksi per berkas](../hasil/prediksi.csv) dan [evaluasi](../hasil/evaluasi.json). Uji lima foto contoh memeriksa konsistensi implementasi pada contoh itu saja.

## Grafik untuk laporan

![Jumlah sebelum dan sesudah deduplikasi](visualisasi/seleksi.png)

*Gambar 1. Seleksi latar kelas sehat dilakukan sebelum perbandingan ini.*

![Distribusi data](visualisasi/pembagian.png)

*Gambar 2. Setiap kelas memiliki data latih dan data uji.*

![Intensitas RGB](visualisasi/warna.png)

*Gambar 3. Distribusi RGB pada satu foto sehat. Model memakai statistik kanal dan histogram rona 13 kategori, bukan tiga histogram RGB sebagai masukan.*

![Validasi K](visualisasi/validasi.png)

*Gambar 4. Rentang sumbu vertikal diperbesar. K = 11 unggul tipis dari K = 7.*

![Perbandingan model](visualisasi/performa.png)

*Gambar 5. Metrik akhir pada data uji. Presisi, recall dan F1 menggunakan rata-rata makro.*

![Recall](visualisasi/recall.png)

*Gambar 6. Blas memiliki recall terendah untuk kedua model.*

![Matriks](visualisasi/matriks.png)

*Gambar 7. Diagonal menunjukkan prediksi benar. Baca kesalahan dari baris aktual menuju kolom prediksi.*

## Membuat ulang grafik

Setelah memasang dependensi utama, jalankan dari akar repositori dengan lingkungan virtual aktif.

```sh
python -m pip install -r requirements-demo.txt
python -m src.visualisasi
```

[Program visualisasi](../src/visualisasi.py) membaca hasil evaluasi, validasi dan foto kelima (indeks 4). Tidak perlu melatih ulang.
