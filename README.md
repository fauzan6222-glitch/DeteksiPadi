# DeteksiPadi

Website untuk membandingkan Gaussian Naive Bayes dan KNN pada foto daun padi.
Lima kelas yang didukung adalah Hawar Daun Bakteri, Blas, Bercak Cokelat,
Tungro, dan Sehat. Foto diproses di browser. Input di luar lima kelas
tetap dapat memperoleh label. Hasil tidak memastikan kondisi tanaman.

## Menjalankan website

Dari folder proyek, gunakan Python 3.12.

```cmd
py -3.12 jalankan.py
```

Buka http://127.0.0.1:8000/ dan coba lima foto di galeri.
Model tersedia dalam repositori sehingga tidak perlu dilatih ulang
untuk membuka website. Perbarui halaman dengan Ctrl+F5 setelah berganti versi.

## Mereproduksi pelatihan di Windows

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

## Dokumentasi kelompok

- [Pembagian tugas](dokumentasi/team.md)
- [Rencana pengembangan](dokumentasi/roadmap.md)
- [Catatan pengerjaan](dokumentasi/logbook.md)
- [Panduan kontribusi](CONTRIBUTING.md)
- [Evaluasi awal empat kelas](dokumentasi/evaluasi-model.md)
- [Pengujian website empat kelas](dokumentasi/pengujian-website.md)

Tim menggunakan GitHub untuk peninjauan dan riwayat perubahan.
Pengembangan fitur, pengujian, dan penulisan dokumentasi dibantu AI.
