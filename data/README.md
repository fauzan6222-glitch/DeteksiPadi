# Sumber data

Sethy, Prabira Kumar (2024). Rice Leaf Disease Image Samples. Mendeley Data, V2, [DOI 10.17632/fwcj7stb8r.2](https://doi.org/10.17632/fwcj7stb8r.2). Lisensi [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Versi yang dibaca adalah [AgML di Hugging Face](https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_india) dalam format Parquet. Foto contoh di docs/contoh disalin apa adanya dari empat berkas uji penyakit. Versi turunan memakai deduplikasi, pengelompokan visual, ekstraksi ciri, model dan evaluasi. Tidak ada klaim dukungan dari penyedia dataset.

- Otomatis dengan perintah `python -m src.download_dataset`, sekitar 857 MB untuk kedua sumber.
- Manual lewat [tautan unduhan](https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_india/resolve/main/data/train-00000-of-00001.parquet?download=true). Simpan di folder ini dengan nama rice.parquet. Jangan ganti ekstensi arsip 7z Mendeley menjadi parquet.
- SHA-256 yang digunakan adalah 115a480f48f385f36911168ee149cd4c1aa68fa7ab5c7dc7a36e5c104f88fc84.
- Jika versi terbaru berbeda, ambil [revisi yang diuji](https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_india/resolve/07f0debab8a2b52f731759bf7b859ab3f10dd3b1/data/train-00000-of-00001.parquet?download=true).
- Folder foto dan arsip diabaikan oleh Git. Hanya README ini yang masuk ke repositori dari folder data.

## Daun sehat

[Dataset minhhungg](https://huggingface.co/datasets/minhhungg/rice-disease-dataset)
bagian Healthy, revisi c8ed15d1572a5bdcd6368cb5aa6e2b0de36a44c3.
[Lisensi Apache 2.0](../dokumentasi/LICENSE-Healthy.txt).
[Unduh manual](https://huggingface.co/datasets/minhhungg/rice-disease-dataset/resolve/c8ed15d1572a5bdcd6368cb5aa6e2b0de36a44c3/data/healthy-00000-of-00001.parquet)
sebagai sehat.parquet di folder ini. SHA-256:
784e28e8746cc76bc60924f02a8bcbdab071362a7926883a2bb04c74b4e8a7f4.

Nomor pada sehat-NNNN.jpg adalah indeks baris mulai dari nol. Foto contoh
docs/contoh/4.jpg disalin tanpa perubahan dari data uji. Untuk mengurangi
pengaruh latar studio, gambar sehat disaring menggunakan pratinjau RGB
64 × 64. Gambar dikeluarkan jika minimal 30% piksel memiliki semua kanal
di atas 140 dan selisih kanal terbesar dan terkecil di bawah 48.
Ini heuristik latar, bukan penilaian kesehatan tanaman.
