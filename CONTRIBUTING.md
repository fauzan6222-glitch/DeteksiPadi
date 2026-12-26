# Panduan kontribusi DeteksiPadi

Panduan ini ditujukan untuk anggota Kelompok 13 dan kontributor yang ingin memperbaiki dokumentasi, mengembangkan aplikasi, atau mengulang eksperimen klasifikasi daun padi.

Untuk mencoba aplikasi, buka [demo DeteksiPadi](https://fauzan6222-glitch.github.io/DeteksiPadi/). Untuk mengubah proyek, ikuti langkah di bawah sesuai bagian yang dikerjakan.

## 1. Tentukan ruang lingkup perubahan

| Bidang | Berkas utama | Pemeriksaan yang disarankan |
|---|---|---|
| Dataset dan fitur | [Audit data](src/check_dataset.py) dan [ekstraksi fitur](src/fitur.py) | Periksa duplikasi, kelompok visual, pembagian data, dan urutan fitur. |
| Pelatihan dan evaluasi | [Pelatihan](src/latih.py) dan [prediksi](src/prediksi.py) | Cocokkan parameter, metrik, dan prediksi per foto. |
| Aplikasi web | [Klasifikasi](docs/klasifikasi.js) dan [antarmuka](docs/app.js) | Bandingkan hasil dengan Python dan uji interaksi pengguna. |
| Pengujian | [Uji model](src/uji.py) dan [uji web](src/uji_web.py) | Jelaskan kondisi yang diuji, hasil yang diharapkan, dan hasil aktual. |
| Dokumentasi | [README](README.md) dan [catatan pengerjaan](dokumentasi/logbook.md) | Buka pratinjau Markdown, periksa tautan, dan cocokkan angka dengan hasil eksperimen. |

Lihat [pembagian tugas anggota](dokumentasi/team.md) dan [rencana pengembangan](dokumentasi/roadmap.md) untuk memilih rekan yang sesuai untuk meninjau perubahan.

## 2. Siapkan proyek

Di GitHub Desktop, pilih **File → Clone repository → URL**, masukkan alamat repositori, lalu pilih folder penyimpanan dan klik **Clone**. Jika menggunakan terminal, jalankan perintah berikut.

```sh
git clone https://github.com/fauzan6222-glitch/DeteksiPadi.git
cd DeteksiPadi
```

Jika hanya mengedit dokumentasi, cukup buka folder proyek di VS Code dan gunakan **Ctrl+Shift+V** untuk melihat pratinjau Markdown.

Untuk menguji model di Windows, buka terminal pada folder yang memuat `jalankan.py`. Gunakan Python 3.12 dan jalankan perintah berikut. Pemanggilan Python secara langsung dari `.venv` dapat digunakan di Command Prompt maupun PowerShell tanpa mengaktifkan skrip lingkungan virtual.

```cmd
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m src.uji
```

Pengujian awal menggunakan model dan hasil yang sudah tersedia di repositori. Unduhan dataset mentah hanya diperlukan jika ingin mengulang proses dari citra sumber.

## 3. Kerjakan perubahan di branch terpisah

1. Buka [Issues](https://github.com/fauzan6222-glitch/DeteksiPadi/issues). Cari pekerjaan terkait atau buat Issue yang menjelaskan tujuan dan kriteria selesai.
2. Di GitHub Desktop, pilih **Current branch → main**, klik **Fetch origin**, lalu **Pull origin** jika tersedia.
3. Pilih **Current branch → New branch**. Buat branch dari `main` dan gunakan nama yang menggambarkan pekerjaan.
4. Buka proyek di VS Code, kerjakan perubahan, lalu lakukan pemeriksaan yang sesuai.
5. Kembali ke tab **Changes**. Periksa isi perubahan dan pilih hanya berkas yang berkaitan dengan pekerjaan.
6. Isi **Summary**, klik **Commit to** pada branch yang aktif, lalu pilih **Publish branch** untuk pengiriman pertama atau **Push origin** untuk pengiriman berikutnya.
7. Pilih **Create Pull Request**. Pastikan tujuan penggabungan adalah `main` dan minta rekan untuk meninjau perubahan.

## 4. Penamaan branch dan pesan commit

Gunakan awalan sesuai tujuan perubahan. Usahakan setiap commit memiliki satu tujuan yang mudah ditinjau.

| Tujuan | Contoh branch | Contoh pesan commit |
|---|---|---|
| Fitur | `feat/kelas-sehat` | `feat: tambahkan kelas sehat pada hasil klasifikasi` |
| Perbaikan | `fix/validasi-gambar` | `fix: tolak unggahan gambar yang tidak valid` |
| Dokumentasi | `docs/evaluasi-model` | `docs: jelaskan cara membaca matriks kebingungan` |
| Pengujian | `test/klasifikasi-web` | `test: cocokkan prediksi web dengan Python` |
| Penataan kode | `refactor/ekstraksi-fitur` | `refactor: pisahkan perhitungan histogram warna` |
| Pemeliharaan | `chore/dependensi` | `chore: selaraskan versi dependensi eksperimen` |
| Otomatisasi | `ci/uji-model` | `ci: jalankan pengujian model pada pull request` |

## 5. Standar kode dan dokumentasi

- **Python** — Gunakan indentasi empat spasi, nama fungsi yang menjelaskan tujuannya, dan jalur berkas relatif terhadap proyek. Pisahkan pengolahan data, pelatihan, prediksi, dan pengujian.
- **Aplikasi web** — Jaga urutan fitur dan kelas agar sesuai dengan model Python. Periksa tampilan pada layar ponsel dan komputer.
- **Dokumentasi** — Gunakan bahasa Indonesia yang jelas, tautan relatif untuk berkas proyek, serta angka dari hasil pengujian yang dapat ditelusuri. Jelaskan alasan perubahan jika memengaruhi interpretasi hasil.

## 6. Pengelolaan data dan eksperimen

- Catat sumber, lisensi, revisi, dan hasil pemeriksaan integritas dataset. Ikuti [panduan data](data/README.md).
- Periksa duplikasi dan pastikan foto dari kelompok visual yang sama tetap berada dalam satu subset. Jaga pemisahan kelompok saat validasi silang.
- Hitung parameter standardisasi dari data latih setiap lipatan. Pilih nilai K melalui validasi pada data latih dan gunakan data uji untuk evaluasi akhir.
- Jika fitur berubah, perbarui ekstraksi Python dan JavaScript, latih ulang model, dan periksa kembali ekspor parameter ke website.
- Catat versi dependensi, parameter, jumlah data, metrik, dan keterbatasan. Bedakan hasil eksperimen empat kelas dari [evaluasi lima kelas](dokumentasi/lima-kelas.md).

Untuk mengulang eksperimen dari awal, ikuti [petunjuk pelatihan](README.md#mereproduksi-pelatihan-di-windows). Proses ini menulis ulang berkas hasil, model web, dan contoh foto. Periksa perbedaannya sebelum membuat commit.

## 7. Pengujian sebelum mengajukan perubahan

### Model

```cmd
.venv\Scripts\python.exe -m src.uji
```

Periksa apakah seluruh tes lulus. Jika ada kegagalan, catat perintah yang dijalankan dan pesan kesalahan agar rekan dapat mengulanginya.

### Demo lokal

```cmd
py -3.12 jalankan.py
```

Buka [aplikasi lokal](http://127.0.0.1:8000/). Coba foto contoh dan unggahan, buka rincian perhitungan, lalu periksa unduhan JSON. Tekan **Ctrl+C** di terminal untuk menghentikan server.

### Pengujian otomatis website

```cmd
.venv\Scripts\python.exe -m pip install -r requirements-demo.txt
.venv\Scripts\python.exe -m playwright install chromium
.venv\Scripts\python.exe -m src.uji_web
```

Pengujian ini menjalankan server sementara secara mandiri. Lihat [daftar skenario pengujian](dokumentasi/pengujian-lima-kelas.md) untuk memeriksa cakupannya.

## 8. Pull request dan peninjauan

Gunakan [templat pull request](.github/pull_request_template.md). Ganti seluruh teks contoh, termasuk `[isi]` dan `#N`, dengan keterangan yang sesuai. Jelaskan tujuan, alasan perubahan, langkah pengujian, hasil aktual, dan kendala yang masih ada.

- Gunakan `Refs #7` jika perubahan berkaitan dengan Issue #7 dan masih ada pekerjaan lanjutan.
- Gunakan `Closes #7` jika seluruh kriteria Issue #7 sudah terpenuhi dan Issue tersebut perlu ditutup saat perubahan digabungkan ke branch utama.

Angka 7 hanya contoh. Gunakan nomor **Issue** yang dituju. Jika tidak ada Issue terkait, hapus baris contoh tersebut.

### Daftar periksa

Centang hanya hal yang sudah diperiksa. Jelaskan jika suatu pemeriksaan tidak berlaku.

- [ ] Perubahan sesuai dengan tujuan pekerjaan.
- [ ] Pengujian yang relevan dan hasil aktual telah dicatat.
- [ ] Tautan, angka evaluasi, dan dokumentasi terkait telah diperiksa.
- [ ] Berkas pribadi, kredensial, dan dataset mentah tidak ikut terkirim.
- [ ] Rekan telah memeriksa perubahan dan temuan penting telah ditindaklanjuti.

Setelah penggabungan, periksa status Issue terkait dan tambahkan tautan ke bukti pekerjaan pada [catatan pengerjaan](dokumentasi/logbook.md) bila ada tahapan penting yang perlu dicatat.

## 9. Berkas lokal dan integritas akademik

Periksa [aturan pengabaian berkas](.gitignore) dan tab **Changes** sebelum setiap commit. Simpan lingkungan virtual, cache, konfigurasi pribadi, kredensial, dataset mentah, dan keluaran sementara di perangkat lokal.

Setiap anggota bertanggung jawab menjelaskan kontribusinya. Cantumkan sumber data, kode, dan referensi dari pihak lain sesuai lisensi. Laporkan hasil pengujian yang benar-benar dijalankan, termasuk kegagalan dan keterbatasan yang masih perlu ditangani.

---

**DeteksiPadi · Kelompok 13**
Kecerdasan Buatan · S1 Teknik Komputer · Fakultas Teknik Elektro · Universitas Telkom
Tahun Akademik 2026/2027
