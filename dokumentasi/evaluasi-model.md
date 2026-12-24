> Arsip versi empat kelas. Lihat [hasil terbaru dengan kelas Sehat](lima-kelas.md).

# Evaluasi Model Klasifikasi Penyakit Daun Padi

## 1. Tujuan

Evaluasi dilakukan untuk mengetahui kemampuan algoritma
Gaussian Naive Bayes dan K-Nearest Neighbor (KNN) dalam
mengklasifikasikan penyakit daun padi berdasarkan fitur citra.

Evaluasi juga bertujuan membandingkan performa kedua
algoritma menggunakan data pengujian yang sama.

## 2. Dataset

Dataset terdiri dari empat kelas penyakit daun padi.

| Kelas Penyakit | Data Awal | Data Unik |
|---|---:|---:|
| Bacterial Blight | 1584 | 1326 |
| Blast | 1440 | 960 |
| Brown Spot | 1600 | 1200 |
| Tungro | 1308 | 1308 |
| Total | 5932 | 4794 |

Sebanyak 1138 gambar duplikat dikeluarkan dari dataset.

## 3. Pembagian Dataset

| Jenis Data | Jumlah |
|---|---:|
| Data Latih | 3824 |
| Data Uji | 970 |
| Total | 4794 |

Pemisahan dataset dilakukan dengan memperhatikan kelompok
gambar untuk mengurangi risiko kebocoran data antara
data latih dan data uji.

## 4. Algoritma Klasifikasi

### 4.1 Gaussian Naive Bayes

Gaussian Naive Bayes merupakan algoritma klasifikasi
berbasis probabilitas yang menggunakan Teorema Bayes
dengan asumsi independensi bersyarat antarfitur.

Algoritma ini menggunakan distribusi Gaussian untuk
memodelkan nilai fitur kontinu pada setiap kelas.

### 4.2 K-Nearest Neighbor

K-Nearest Neighbor merupakan algoritma klasifikasi
yang menentukan kelas berdasarkan kedekatan fitur
terhadap sejumlah data latih terdekat.

Nilai K yang digunakan berdasarkan hasil pemilihan
parameter melalui validasi silang adalah 9.

## 5. Metode Evaluasi

Evaluasi menggunakan beberapa metrik berikut.

### 5.1 Akurasi

Akurasi merupakan perbandingan jumlah prediksi benar
terhadap seluruh data pengujian.

Akurasi = (Jumlah Prediksi Benar / Total Data Uji) x 100%

### 5.2 Precision

Precision mengukur proporsi prediksi suatu kelas
yang sesuai dengan kelas sebenarnya.

### 5.3 Recall

Recall mengukur kemampuan model dalam mengenali
seluruh data yang sebenarnya termasuk dalam suatu kelas.

### 5.4 F1-Score

F1-Score merupakan rata-rata harmonik antara
precision dan recall.

Macro F1-Score memberikan bobot yang sama kepada
setiap kelas dalam perhitungan rata-rata F1-Score.

### 5.5 Confusion Matrix

Confusion matrix digunakan untuk mengetahui distribusi
prediksi benar dan salah pada masing-masing kelas penyakit.

## 6. Hasil Pengujian

| Parameter | Gaussian Naive Bayes | KNN |
|---|---:|---:|
| Akurasi | 66,80% | 85,77% |
| Macro F1-Score | 63,98% | 83,76% |
| Prediksi Benar | 648 | 832 |
| Prediksi Salah | 322 | 138 |
| Jumlah Data Uji | 970 | 970 |

## 7. Analisis Hasil

Berdasarkan hasil pengujian terhadap 970 citra daun padi,
algoritma KNN memperoleh akurasi sebesar 85,77%,
sedangkan Gaussian Naive Bayes memperoleh akurasi
sebesar 66,80%.

Selisih akurasi kedua algoritma mencapai 18,97 poin
persentase.

KNN berhasil mengklasifikasikan 832 gambar dengan benar,
sedangkan Gaussian Naive Bayes berhasil mengklasifikasikan
648 gambar dengan benar.

KNN juga memperoleh Macro F1-Score yang lebih tinggi,
yaitu 83,76%, dibandingkan Gaussian Naive Bayes
sebesar 63,98%.

Salah satu kemungkinan penyebab perbedaan performa
adalah adanya hubungan antarfitur yang kurang sesuai
dengan asumsi independensi Gaussian Naive Bayes.

Dugaan tersebut masih memerlukan analisis tambahan
terhadap distribusi dan korelasi fitur.

## 8. Pengujian Integritas

Pengujian dilakukan untuk memastikan:

- Jumlah data sesuai dengan hasil pemeriksaan dataset.
- Tidak terdapat duplikasi berdasarkan SHA-256.
- Kelompok data latih dan data uji tidak bertumpang tindih.
- Jumlah prediksi sesuai dengan jumlah data uji.
- Hasil prediksi sesuai dengan catatan evaluasi.
- Prediksi gambar contoh dapat direproduksi.

Hasil pengujian menunjukkan seluruh pemeriksaan
integritas berhasil dilalui.

## 9. Cara Menjalankan Program

Aktifkan lingkungan virtual Python terlebih dahulu.

### Pelatihan Model

    python -m src.latih

### Pengujian Model

    python -m src.uji

## 10. Berkas Hasil

| Berkas | Keterangan |
|---|---|
| hasil/audit.json | Informasi pemeriksaan dataset |
| hasil/manifest.csv | Daftar gambar dan pembagian dataset |
| hasil/fitur.csv | Hasil ekstraksi fitur |
| hasil/evaluasi.json | Hasil evaluasi kedua algoritma |
| hasil/prediksi.csv | Hasil prediksi setiap gambar uji |
| hasil/validasi.csv | Hasil validasi silang |
| hasil/versi.txt | Informasi versi lingkungan |
| docs/model.js | Parameter model untuk website |

## 11. Kesimpulan

Berdasarkan hasil pengujian pada dataset yang digunakan,
KNN dengan nilai K sebesar 9 menghasilkan performa
terbaik berdasarkan akurasi dan Macro F1-Score.

Kedua algoritma tetap digunakan dalam pengembangan
website DeteksiPadi agar pengguna dapat membandingkan
hasil klasifikasi penyakit daun padi.

Hasil evaluasi ini terbatas pada dataset yang digunakan.
Pengujian dengan gambar baru dari kondisi lapangan
diperlukan untuk mengetahui kemampuan generalisasi model.