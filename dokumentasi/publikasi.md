# Publikasi DeteksiPadi

[**Buka website publik**](https://fauzan6222-glitch.github.io/DeteksiPadi/) · [Evaluasi](https://fauzan6222-glitch.github.io/DeteksiPadi/#evaluasi) · [Metode](https://fauzan6222-glitch.github.io/DeteksiPadi/#metode)

## Hasil pemeriksaan 24 Desember 2026

Halaman utama merespons HTTP 200 tanpa login. Dua belas berkas publik (HTML, CSS, empat JavaScript, ilustrasi SVG dan lima JPG) berhasil diunduh. Isinya identik dengan berkas aplikasi yang diuji dari folder docs.

Koneksi langsung Chromium ke host publik tidak berhasil dari lingkungan uji. Salinan unduhan disajikan melalui HTTP lokal di jalur /DeteksiPadi/. Seluruh [25 skenario](pengujian-lima-kelas.md) lulus pada Chromium 131. [Galeri](galeri/README.md) menunjukkan hasil pengujian tersebut. Pengujian ini tidak mengukur kinerja jaringan pengguna.

## Memeriksa pengaturan penerbitan

1. Buka [Settings → Pages](https://github.com/fauzan6222-glitch/DeteksiPadi/settings/pages) dengan akun pengelola.
2. Di **Build and deployment**, pilih **Deploy from a branch**.
3. Pilih **main** dan **/docs**, lalu **Save**. Folder ini sudah memuat index.html, model.js, antarmuka, contoh dan .nojekyll.
4. Pantau [Actions](https://github.com/fauzan6222-glitch/DeteksiPadi/actions) hingga penerbitan selesai. Buka **Visit site** di Pages.
5. Coba alamat proyek di jendela privat tanpa login. Uji satu contoh, unggah JPG, unduh JSON dan buka menu Evaluasi. Pastikan tidak ada berkas yang gagal dimuat.

Jika masih 404, periksa status penerbitan, pilihan folder dan huruf besar pada nama proyek. Jangan mengirim alamat localhost kepada penilai.

## Menandai versi pengumpulan

Setelah demo publik, laporan dan video selesai, sertakan tautan ketiganya di README dan periksa akses tanpa login. Gunakan [Releases](https://github.com/fauzan6222-glitch/DeteksiPadi/releases) untuk menandai commit final yang sama dengan versi dalam laporan. Hindari menandai versi sementara sebagai rilis akhir.

[Dokumentasi GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
