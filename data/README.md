# Sumber data

Sethy, Prabira Kumar (2024). Rice Leaf Disease Image Samples. Mendeley Data, V2, [DOI 10.17632/fwcj7stb8r.2](https://doi.org/10.17632/fwcj7stb8r.2). Lisensi [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Versi yang dibaca adalah [AgML di Hugging Face](https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_india) dalam format Parquet. Foto contoh di docs/contoh disalin apa adanya dari empat berkas uji. Versi turunan memakai deduplikasi, pengelompokan visual, ekstraksi ciri, model dan evaluasi. Tidak ada klaim dukungan dari penyedia dataset.

- Otomatis dengan perintah `python -m src.download_dataset`, sekitar 208 MB.
- Manual lewat [tautan unduhan](https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_india/resolve/main/data/train-00000-of-00001.parquet?download=true). Simpan di folder ini dengan nama rice.parquet. Jangan ganti ekstensi arsip 7z Mendeley menjadi parquet.
- SHA-256 yang digunakan adalah 115a480f48f385f36911168ee149cd4c1aa68fa7ab5c7dc7a36e5c104f88fc84.
- Jika versi terbaru berbeda, ambil [revisi yang diuji](https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_india/resolve/07f0debab8a2b52f731759bf7b859ab3f10dd3b1/data/train-00000-of-00001.parquet?download=true).
- Folder foto dan arsip diabaikan oleh Git. Hanya README ini yang masuk ke repositori dari folder data.
