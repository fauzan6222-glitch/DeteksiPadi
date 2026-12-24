"use strict";
// Urutan kelas tetap mengikuti parameter hasil pelatihan.
const panduan = {
  "Bacterial Blight": ["Hawar daun bakteri", "Bakteri", "Perhatikan garis berair dari ujung atau tepi daun yang melebar dan berubah kekuningan. Tepi bercak dapat bergelombang."],
  "Blast": ["Blas", "Jamur", "Cari bercak seperti belah ketupat dengan ujung meruncing. Bagian tengah sering kelabu dan tepinya cokelat."],
  "Brown Spot": ["Bercak cokelat", "Jamur", "Cari bercak bulat atau lonjong berwarna cokelat. Bercak yang membesar dapat memiliki bagian tengah keabu-abuan."],
  "Tungro": ["Tungro", "Virus", "Periksa perubahan warna dari ujung daun menjadi kuning hingga jingga. Bandingkan tinggi tanaman dan jumlah anakan dengan rumpun sekitar."],
  "Sehat": ["Daun tampak sehat", "Kelas sehat", "Foto menyerupai contoh sehat. Periksa juga sisi bawah daun dan daun lain. Gejala awal bisa belum terlihat pada foto."]
};
function rincianKelas(nama) {
  const [judul,jenis,ciri] = panduan[nama];
  return '<div class="ciri"><small>'+jenis+'</small><h3>'+judul+'</h3><p>'+ciri+'</p></div>';
}
function simpulan(a,b) {
  if (a === b) return a === "Sehat" ? "Kedua model menilai daun tampak sehat." : "Kedua model memilih kelas yang sama.";
  if ([a,b].includes("Sehat")) return "Kondisi belum pasti. Satu model memilih Sehat dan satu model mendeteksi kemungkinan penyakit. Coba foto daun lain dengan cahaya alami.";
  return "Prediksi berbeda. Bandingkan ciri kedua penyakit dan coba foto yang lebih dekat.";
}
