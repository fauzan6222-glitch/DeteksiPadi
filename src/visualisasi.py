"""Bangun grafik dari berkas hasil model. Jalankan python -m src.visualisasi."""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dokumentasi" / "visualisasi"
DATA = ROOT / "hasil"
G, B, DARK = "#087659", "#3163a3", "#123e38"


def panel(title, note, rows=1, cols=1, height=4.5):
    fig, ax = plt.subplots(rows, cols, figsize=(11, height))
    fig.subplots_adjust(left=.09, right=.96, top=1-.95/height, bottom=.63/height, wspace=.34)
    fig.text(.045, 1-.41/height, title, size=17, color=DARK, weight="bold")
    fig.text(.045, 1-.71/height, note, size=10, color="#425955")
    return fig, ax


def save(fig, name):
    fig.savefig(OUT / (name+".png"), dpi=145, bbox_inches="tight", pad_inches=.24)
    plt.close(fig)


def bars(ax, labels, series, percent=False):
    x = np.arange(len(labels))
    for i, (name, values, color) in enumerate(series):
        rect = ax.bar(x+(i-.5)*.37, values, .35, color=color, label=name)
        text = [f"{v:.1f}%".replace(".", ",") if percent else str(v) for v in values]
        ax.bar_label(rect, text, padding=4, fontsize=9)
    ax.set_xticks(x, labels)
    ax.set_ylim(0, max(max(v) for _, v, _ in series)*1.33)
    ax.legend(ncol=2, frameon=False, loc="upper right")
    ax.set_yticks([])
    ax.spines[:].set_visible(False)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    data = json.loads((DATA/"evaluasi.json").read_text(encoding="utf8"))
    results = list(data["hasil"].values())
    classes = ["Hawar bakteri", "Blas", "Bercak cokelat", "Tungro", "Sehat"]
    models = ["Gaussian NB", f"KNN (K = {data['k']})"]
    for name, title, keys, labels in [
        ("seleksi", "Dari gambar terpilih ke gambar unik", ["asal", "unik"], ["Sebelum deduplikasi", "Sesudah deduplikasi"]),
        ("pembagian", "Pembagian data per kelas", ["kelasLatih", "kelasUji"], ["Latih", "Uji"])
    ]:
        fig, ax = panel(title, "Kelas sehat dihitung setelah penyaringan latar. Satuan dalam gambar.")
        bars(ax, classes, [(labels[i], data[k], [B,G][i]) for i,k in enumerate(keys)])
        save(fig, name)

    for name in ["performa", "recall"]:
        rec = name == "recall"
        fig, ax = panel("Recall per kelas" if rec else "Perbandingan dua model",
                        f"{data['uji']:,} foto uji  /  Lima kelas  /  Metrik selain akurasi pada grafik perbandingan dirata-ratakan per kelas".replace("1,103","1.103"))
        series = []
        for i,m in enumerate(results):
            r = m["rincian"]
            vals = ([r[k]["recall"] for k in data["kelas"]] if rec else
                    [m["akurasi"], r["macro avg"]["precision"], r["macro avg"]["recall"], m["f1"]])
            series.append((models[i], 100*np.array(vals), [B,G][i]))
        bars(ax, classes if rec else ["Akurasi","Presisi","Recall","F1"], series, True)
        save(fig, name)

    fig, axes = panel("Matriks kebingungan", "Baris = kondisi sebenarnya   /   Kolom = prediksi   /   Angka = jumlah foto", 1, 2, 5.9)
    for ax, m, title in zip(axes, results, models):
        mat = np.array(m["matriks"])
        ax.imshow(mat, cmap="BuGn", vmin=0, vmax=max(data["kelasUji"]))
        for (y,x), v in np.ndenumerate(mat):
            ax.text(x,y,str(v),ha="center",va="center",weight="bold" if x==y else "normal",
                    color="white" if v>160 else DARK)
        ax.set_xticks(range(5), ["Hawar","Blas","Bercak","Tungro","Sehat"])
        ax.set_yticks(range(5), ["Hawar","Blas","Bercak","Tungro","Sehat"])
        ax.set_title(title, weight="bold", color=DARK)
        ax.spines[:].set_visible(False)
    save(fig, "matriks")

    with (DATA/"validasi.csv").open(encoding="utf8") as f:
        rows = [r for r in csv.DictReader(f) if r["model"].startswith("KNN")]
    fig, ax = panel("Pemilihan K pada data latih","F1 makro rata-rata dari lima lipatan. Sumbu vertikal diperbesar untuk menampilkan selisih kecil.")
    x = [int(r["model"].split()[-1]) for r in rows]
    y = [100*float(r["rerata_f1"]) for r in rows]
    ax.plot(x,y,"o-",color=G,lw=2)
    ax.set_xticks(x, [f"K = {k}" for k in x])
    ax.set_ylim(min(y)-.2,max(y)+.2)
    for k,v in zip(x,y):
        ax.text(k,v+.05,f"{v:.2f}%".replace(".",","),ha="center",weight="bold" if k==data["k"] else "normal")
    ax.set_ylabel("F1 makro (%)")
    ax.spines[["top","right"]].set_visible(False)
    save(fig,"validasi")

    with Image.open(ROOT/"docs"/"contoh"/"4.jpg") as foto:
        im = np.asarray(ImageOps.exif_transpose(foto).convert("RGB"))
    p = (np.arange(160)+.5)/160
    rgb = im[np.ix_((p*im.shape[0]).astype(int),(p*im.shape[1]).astype(int))]
    fig,ax = panel("Sebaran warna pada contoh Sehat","Kisi 160 × 160 pada sehat-0002.jpg. Grafik RGB membantu membaca intensitas, berbeda dari histogram rona dalam model.")
    for j,(warna,c) in enumerate(zip(["Merah","Hijau","Biru"],["#bc543e",G,B])):
        ax.plot(np.bincount(rgb[:,:,j].ravel(),minlength=256),color=c,label=warna)
    ax.set(xlabel="Intensitas kanal",ylabel="Jumlah piksel",xlim=(0,255))
    ax.legend(frameon=False)
    save(fig,"warna")


if __name__ == "__main__":
    main()
