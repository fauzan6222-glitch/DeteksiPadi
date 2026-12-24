"""Tes integritas dan reproduksi prediksi Python, tanpa akses jaringan."""
import csv,json
from pathlib import Path
from .prediksi import model,prediksi
from .fitur import ekstrak
base=Path(__file__).resolve().parents[1]
# Memeriksa ketersediaan berkas sebelum pengujian
wajib = (
    "hasil/manifest.csv",
    "hasil/prediksi.csv",
    "hasil/evaluasi.json",
    "docs/model.js",
)

kurang = [
    nama for nama in wajib
    if not (base / nama).is_file()
]

if kurang:
    print(
        "Berkas pengujian belum tersedia:",
        ", ".join(kurang)
    )

    awal = (
        "audit.json",
        "manifest.csv",
        "fitur.csv",
    )

    if any(
        not (base / "hasil" / nama).is_file()
        for nama in awal
    ):
        print("Selesaikan tahap 02 terlebih dahulu.")

    raise SystemExit(
        "Jalankan python -m src.latih hingga berhasil, "
        "lalu python -m src.uji."
    )
def tabel(nama):
    with (base/"hasil"/nama).open(encoding="utf8") as f: return list(csv.DictReader(f))
semua=tabel("manifest.csv")
out=tabel("prediksi.csv")
m=model()
info=m["info"]
assert info==json.loads((base/"hasil"/"evaluasi.json").read_text())
assert len(semua)==len(set(r["sha256"] for r in semua))==sum(info["unik"])
a,b=[{r["grup"] for r in semua if r["bagian"]==bag} for bag in ("latih","uji")]
assert not a&b
assert len(m["x"])==len(m["y"])==info["latih"]
assert len(out)==info["uji"]
assert info["kelas"][-1] == "Sehat" and len(info["kelas"]) == 5
assert all(info["kelasLatih"]) and all(info["kelasUji"])
assert len(info["contoh"]) == len(info["kelas"])
for nama, metrik in info["hasil"].items():
    for i, kelas in enumerate(info["kelas"]):
        baris = [r for r in out if r["aktual"] == kelas]
        assert len(baris) == info["kelasUji"][i]
        assert [sum(r[nama] == k for r in baris) for k in info["kelas"]] == metrik["matriks"][i]
for algo in ["GaussianNB","KNN"]:
    assert sum(r['aktual']==r[algo] for r in out)==info["hasil"][algo]["benar"]
for i,nama in enumerate(info['contoh']):
    foto=base/"docs"/"contoh"/f"{i}.jpg"
    label=next(r for r in out if r["file"]==nama)
    assert label["aktual"] == info["kelas"][i]
    nb,knn=prediksi(m,ekstrak(foto))
    assert (info["kelas"][nb],info["kelas"][knn])==(label["GaussianNB"],label["KNN"])
    print(nama,info["kelas"][nb],info["kelas"][knn])
print("Semua tes lulus.")
