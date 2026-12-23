"""Tes integritas dan reproduksi prediksi Python, tanpa akses jaringan."""
import csv,json
from pathlib import Path
from .prediksi import model,prediksi
from .fitur import ekstrak
base=Path(__file__).resolve().parents[1]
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
for algo in ["GaussianNB","KNN"]:
    assert sum(r['aktual']==r[algo] for r in out)==info["hasil"][algo]["benar"]
for i,nama in enumerate(info['contoh']):
    foto=base/"docs"/"contoh"/f"{i}.jpg"
    label=next(r for r in out if r["file"]==nama)
    nb,knn=prediksi(m,ekstrak(foto))
    assert (info["kelas"][nb],info["kelas"][knn])==(label["GaussianNB"],label["KNN"])
    print(nama,info["kelas"][nb],info["kelas"][knn])
print("Semua tes lulus.")
