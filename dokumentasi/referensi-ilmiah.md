# Dasar ilmiah DeteksiPadi

## Penelitian sejenis

1. [Rice Leaf Disease Image Classifications Using KNN Based On GLCM Feature Extraction](https://doi.org/10.1088/1742-6596/1641/1/012080), *Journal of Physics: Conference Series* 1641 (2020). Penelitian ini memasangkan fitur tekstur GLCM dengan KNN. DeteksiPadi juga memakai KNN tetapi mengukur tekstur melalui selisih intensitas piksel bertetangga. Membandingkan kedua pendekatan pada pembagian gambar yang sama merupakan eksperimen lanjutan yang relevan.
2. [Classification of Rice Leaf Diseases Using Support Vector Machine with HSV and GLCM-Based Feature Extraction](https://doi.org/10.30871/jaic.v9i5.10403), *Journal of Applied Informatics and Computing* (2025). Penelitian ini menggabungkan warna dan tekstur dengan SVM. DeteksiPadi memakai ciri warna, termasuk rona dan saturasi, untuk membandingkan dua klasifikator dengan input identik.

Angka akurasi antarpublikasi tidak dapat langsung diperingkat karena perbedaan kelas, dataset, ekstraksi fitur dan cara pemisahan data.

## Landasan metode

3. Cover dan Hart (1967). [Nearest neighbor pattern classification](https://doi.org/10.1109/TIT.1967.1053964). Landasan keputusan berdasarkan kedekatan pola. K = 11 pada proyek ini berasal dari [validasi sendiri](../hasil/validasi.csv).
4. John dan Langley (1995). [Estimating Continuous Distributions in Bayesian Classifiers](https://mlanthology.org/uai/1995/john1995uai-estimating/). Membahas pemodelan atribut kontinu. DeteksiPadi memakai asumsi Gaussian bersyarat kelas untuk setiap fitur. Korelasi kanal warna merupakan salah satu alasan untuk menguji asumsi ini lebih lanjut.
5. Roberts dkk. (2017). [Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure](https://doi.org/10.1111/ecog.02881). Pembahasan tentang ketergantungan antarsampel mendasari pentingnya memisahkan kelompok. Pengelompokan berdasarkan kemiripan gambar di DeteksiPadi merupakan pilihan implementasi proyek.
6. Pedregosa dkk. (2011). [Scikit-learn: Machine Learning in Python](https://www.jmlr.org/papers/v12/pedregosa11a.html). Pustaka yang digunakan untuk pipeline klasifikasi, standardisasi, validasi dan evaluasi.

## Implementasi dan sumber data

- [GaussianNB](https://scikit-learn.org/stable/modules/naive_bayes.html) dan [StratifiedGroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html).
- [Asal gambar, versi, lisensi, dan penyaringan](../data/README.md).
- [IRRI Rice Knowledge Bank](https://www.knowledgebank.irri.org/step-by-step-production/growth/pests-and-diseases/diseases) untuk informasi gejala.
