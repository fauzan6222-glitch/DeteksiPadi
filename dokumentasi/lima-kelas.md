# DeteksiPadi dengan kelas Sehat

## Perubahan dari pengujian awal

Empat penyakit tetap tersedia. Kedua algoritma kini juga bisa memilih
Sehat. Jika hanya satu model memilih Sehat, antarmuka menampilkan
“Kondisi belum pasti” dan ciri kedua kelas. Tidak ada pemungutan suara
tambahan yang mengubah prediksi model.

## Pemisahan data

- Dari 5.932 foto penyakit, 4.794 unik. Daftar 970 foto uji awal disimpan
  di src/uji_awal.txt agar penambahan data tidak memindahkan contoh lama.
- Dari 1.882 foto berlabel Healthy, 655 lolos [seleksi latar](../data/README.md).
  Sebanyak 522 menjadi data latih dan 133 menjadi data uji.
- Total 5.449 foto unik dalam 971 kelompok visual. Sebanyak 4.346 foto
  digunakan untuk pelatihan dan 1.103 untuk pengujian. Foto identik
  diperiksa dengan SHA-256 dan kelompok foto mirip tidak dibagi antarsubset.
  Kelompok visual tidak menjamin setiap tanaman atau lokasi berbeda.
- Parameter K dipilih dari 3, 5, 7, 9, dan 11 melalui lima lipatan
  berbasis kelompok pada data latih. K = 11 memberi rerata F1 makro 80,48%.

## Hasil pada 1.103 foto uji

| Metrik | Gaussian Naive Bayes | KNN |
|---|---:|---:|
| Akurasi lima kelas | 62,10% | 86,13% |
| F1 makro | 59,59% | 84,92% |
| Foto sehat dikenali | 115/133 | 130/133 |
| Foto sehat diberi label penyakit | 18/133 | 3/133 |
| Foto berpenyakit diberi label Sehat | 163/970 | 24/970 |
| Presisi kelas Sehat | 41,37% | 84,42% |

Dua dari 133 foto sehat diberi label penyakit oleh kedua model.
Sebaliknya, pada 24 foto berpenyakit kedua model memilih Sehat.
Kesepakatan kedua algoritma tidak memastikan tanaman bebas penyakit.

Data sehat dan penyakit berasal dari sumber berbeda. Warna, latar,
pencahayaan dan perangkat dapat memengaruhi keputusan model. Penyaringan
latar tidak menghapus semua perbedaan tersebut. Untuk mengukur kinerja
lapangan, gunakan data tambahan dari lokasi dan kamera yang sama untuk
semua kelas, dengan label yang diverifikasi dan tanpa tanaman yang juga
muncul pada data latih. Jangan membandingkan langsung akurasi keseluruhan
versi empat dan lima kelas karena data uji dan pilihan label berbeda.

## Pemeriksaan

- python -m src.uji memeriksa pemisahan kelompok, isi matriks kebingungan
  dan kesesuaian lima foto contoh dengan hasil prediksi.
- Chromium 131 melalui server lokal menghasilkan pasangan prediksi yang
  sama dengan Python pada kelima contoh, termasuk BLAST9_082.jpg dan
  sehat-0002.jpg. Unggah JPG sehat, unduhan JSON, tombol mulai ulang
  dan navigasi juga diuji. Lebar halaman diperiksa pada 390 dan 1280 piksel.
- Untuk mengulang pemeriksaan, ikuti [petunjuk proyek](../README.md).
  Buka setiap foto, bandingkan keluaran dengan [prediksi](../hasil/prediksi.csv)
  dan lihat [metrik lengkap](../hasil/evaluasi.json).
