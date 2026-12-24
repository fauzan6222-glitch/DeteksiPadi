# Mencoba DeteksiPadi

[**Buka aplikasi**](https://fauzan6222-glitch.github.io/DeteksiPadi/) · [Galeri](galeri/README.md)

## Pemeriksaan singkat

1. Buka halaman **Klasifikasi**. Pilih foto contoh **Sehat**. Kedua model memilih Sehat. Buka **Lihat perhitungan** untuk melihat 11 suara dan lima skor log.
2. Klik **Unduh hasil**. Berkas JSON berisi nama foto, kelas, label asli jika memakai contoh, skor log, jumlah suara, K, simpulan dan 29 fitur. Nama berkas dapat mengandung informasi pribadi. Periksa sebelum membagikannya.
3. Klik **Mulai ulang**. Coba **Blast** dan bandingkan dengan [hitungan foto sehat](simulasi.md). Lima contoh hanya mendemonstrasikan alur. Gunakan 1.103 gambar uji untuk menilai kinerja.
4. Buka **Evaluasi model**. Pilih baris BL dan kolom BB pada tabel KNN. Nilai 36 berarti 36 foto Blast terbaca sebagai hawar daun bakteri.
5. Buka **Metode** untuk melihat ciri visual, sumber data, jumlah gambar, dan cara model mengambil keputusan.

## Menggunakan foto sendiri

Pilih atau tarik satu foto daun padi. Gunakan JPG, PNG atau WebP hingga 10 MB, minimal 40 piksel pada setiap sisi dan maksimal 25 megapiksel. Pastikan daun memenuhi bingkai dan bercak terlihat jelas. Seluruh gambar ikut dihitung, termasuk latar.

| Kondisi | Cara membaca hasil |
|---|---|
| Kedua model memilih Sehat | Foto menyerupai contoh sehat. Gejala awal dapat terlewat. |
| Hanya satu memilih Sehat | Kondisi belum pasti. Periksa daun lain dan ulangi foto dengan cahaya alami. |
| Nama penyakit berbeda | Bandingkan ciri kedua kelas. Jumlah suara dan skor log memakai skala berbeda. |
| Foto ditolak | Periksa ukuran, format, dimensi dan keseragaman warna. |
| Contoh tidak muncul | Pakai server lokal atau Pages. Jangan klik dua kali index.html. |

Aplikasi tidak memverifikasi bahwa objek adalah daun padi. Jangan memakai prediksi sebagai satu-satunya dasar penanganan tanaman.

[Demo lokal](../README.md#demo-lokal) · [Pengujian](pengujian-lima-kelas.md)
