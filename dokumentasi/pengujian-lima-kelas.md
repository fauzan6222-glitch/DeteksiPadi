# Pengujian DeteksiPadi versi lima kelas

Pengujian ulang pada 24 Desember 2026 memakai Chromium 131.0.6778.0 melalui Playwright, server lokal dan jalur /DeteksiPadi/. Berkas model berasal dari commit [f093774](https://github.com/fauzan6222-glitch/DeteksiPadi/commit/f093774a93016cd9d4c5e9ead4983052904a3323). Pengujian ini tidak mengonfirmasi bahwa GitHub Pages sudah aktif.

**25 skenario lulus.** Cakupan mencakup antarmuka, integrasi dan satu uji fungsi. Akurasi model diukur terpisah pada [1.103 gambar](lima-kelas.md).

| ID | Pemeriksaan yang lulus |
|---|---|
| U01–U03 | Lima contoh tampil, tombol memicu pemilih berkas dan JPG sehat diproses. |
| U04–U05 | PNG dan WebP hasil konversi foto contoh dapat diproses. |
| U06–U08 | Lima tombol contoh menghasilkan label GaussianNB dan KNN sesuai prediksi Python. |
| U09–U11 | Detail memuat lima kelas, JSON terbaca dengan 29 fitur, tombol ulang mengembalikan galeri. |
| U12–U13 | Navigasi Evaluasi model dan Metode menampilkan bagian yang dipilih. |
| U14–U16 | Berkas teks, unggahan lebih dari 10 MB dan gambar putih polos ditolak. Hasil lama disembunyikan. |
| U17 | Penjatuhan JPG Blast melalui peristiwa drop menampilkan dua label Blast. |
| U18 | Lebar halaman tidak melampaui layar pada 390 dan 1.280 piksel di tiga menu. Ini simulasi ukuran layar. |
| U19–U20 | Unggahan contoh sehat menampilkan dua prediksi Sehat dan JSON yang sesuai. |
| U21 | Fungsi simpulan dengan masukan Sehat dan Blast memberi peringatan belum pasti. Kasus ini memakai pasangan label sintetis. |
| U22 | Seluruh angka dua matriks 5 × 5 sesuai evaluasi.json. |
| U23 | Hasil kelima contoh dicocokkan dengan prediksi.csv. |
| U24 | Lima panduan tersedia dan ciri muncul untuk setiap contoh. |
| U25 | K pada JSON dan jumlah suara sama dengan 11. |

## Menjalankan kembali

Dari folder proyek dengan lingkungan virtual aktif dan dependensi utama terpasang, jalankan:

```sh
python -m pip install -r requirements-demo.txt
python -m playwright install chromium
python -m src.uji
python -m src.uji_web
```

Pengujian membuat salinan sementara docs dan menutup server setelah selesai. Untuk memakai Chromium yang sudah tersedia, tentukan variabel lingkungan CHROMIUM_PATH ke berkas program. Versi Chromium bawaan Playwright dapat berbeda.

[Pengujian browser](../src/uji_web.py) · [Pemeriksaan model](../src/uji.py) · [Bukti tampilan](demo-sehat.jpg)
