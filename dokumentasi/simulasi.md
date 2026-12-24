# Menelusuri satu prediksi dari piksel sampai label

[Foto uji sehat-0002.jpg](../docs/contoh/4.jpg) berasal dari kelas Sehat. Contoh ini memakai model lima kelas yang tersimpan dalam [model.js](../docs/model.js). Angka di bawah dibulatkan setelah dihitung.

## 1. Mengubah piksel menjadi fitur

Kisi 160 × 160 menghasilkan 25.600 sampel. Fitur pertama adalah rata-rata intensitas merah. Nilainya 102,35691. Rata-rata data latih untuk fitur ini 112,00862 dan simpangan bakunya 19,82567.

$$z_j=\frac{x_j-\mu_j}{s_j} \tag{1}$$

Dengan demikian, z pertama = (102,35691 − 112,00862) / 19,82567 = −0,48683. Prosedur yang sama berlaku pada 28 fitur lainnya.

## 2. Gaussian Naive Bayes

Untuk kelas c, gunakan peluang awal berdasarkan proporsi kelas pada data latih dan varians v dari fitur terstandardisasi. Model menjumlahkan kontribusi log tiap fitur.

$$S_c=\ln P(c)-\frac{1}{2}\sum_{j=1}^{29}\left[\ln(2\pi v_{cj})+\frac{(z_j-\mu_{cj})^2}{v_{cj}}\right] \tag{2}$$

Untuk Sehat, peluang awal = 522 / 4.346. Pada fitur merah, rata-rata kelas = −0,91085 dan varians = 0,83668. Kontribusi fitur pertama ≈ −0,93723. Setelah menjumlahkan 29 kontribusi, tambahkan log peluang awal satu kali.

| Kelas | Peluang awal | Jumlah kontribusi 29 fitur | Skor akhir |
|---|---:|---:|---:|
| Bacterial Blight | 0,23884 | −30,91503 | −32,34699 |
| Blast | 0,17671 | −48,85024 | −50,58346 |
| Brown Spot | 0,22227 | −16,89406 | −18,39790 |
| Tungro | 0,24206 | −52,83293 | −54,25150 |
| Sehat | 0,12011 | −11,26016 | **−13,37950** |

Skor tertinggi adalah −13,37950. Gaussian Naive Bayes memilih **Sehat**.

## 3. KNN

Hitung jarak Euclidean dari vektor foto uji ke setiap vektor latih, lalu urutkan dari jarak terkecil.

$$d(z,t_i)=\sqrt{\sum_{j=1}^{29}(z_j-t_{ij})^2} \tag{3}$$

| Urutan | Foto latih | Jarak | Suara |
|---:|---|---:|---|
| 1 | sehat-1151.jpg | 0,8788 | Sehat |
| 2 | sehat-1532.jpg | 1,2006 | Sehat |
| 3 | sehat-1656.jpg | 1,2570 | Sehat |
| 4 | sehat-0001.jpg | 1,3649 | Sehat |
| 5 | sehat-1082.jpg | 1,5105 | Sehat |
| 6 | sehat-1624.jpg | 1,8922 | Sehat |
| 7 | sehat-1497.jpg | 2,4396 | Sehat |
| 8 | sehat-0654.jpg | 2,5854 | Sehat |
| 9 | sehat-0629.jpg | 2,6345 | Sehat |
| 10 | sehat-0458.jpg | 2,6987 | Sehat |
| 11 | sehat-1617.jpg | 2,7481 | Sehat |

Seluruh 11 tetangga memilih **Sehat**. Suara bulat tidak menjamin diagnosis benar. Pada [evaluasi lengkap](lima-kelas.md), kedua model juga menyebut 24 foto berpenyakit sebagai sehat.
