"""Ambil dua sumber gambar dan periksa integritas sebelum membacanya."""
import hashlib, io
import numpy as np
from PIL import Image
from urllib.request import urlretrieve

import pyarrow.parquet as pq
from .konfigurasi import DATA, URL, SHA, KELAS

URL_SEHAT = ("https://huggingface.co/datasets/minhhungg/rice-disease-dataset/"
             "resolve/main/data/healthy-00000-of-00001.parquet?download=true")
SHA_SEHAT = "784e28e8746cc76bc60924f02a8bcbdab071362a7926883a2bb04c74b4e8a7f4"


def ambil(nama, url, sha):
    DATA.mkdir(exist_ok=True)
    tujuan = DATA / nama
    sumber = tujuan
    if not tujuan.exists():
        print("Mengunduh", nama, flush=True)
        sumber = tujuan.with_suffix(".part")
        urlretrieve(url, sumber)
    with sumber.open("rb") as berkas:
        if hashlib.file_digest(berkas, "sha256").hexdigest() != sha:
            raise ValueError(f"Periksa versi atau unduhan {sumber}. Lihat data/README.md.")
    if sumber != tujuan:
        sumber.replace(tujuan)
    return tujuan


def baca_data():
    rows = pq.read_table(ambil("rice.parquet", URL, SHA)).to_pylist()
    sehat = pq.ParquetFile(ambil("sehat.parquet", URL_SEHAT, SHA_SEHAT))
    nomor = 0
    for batch in sehat.iter_batches(batch_size=32):
        for row in batch.to_pylist():
            if row["label"] != "Healthy":
                raise ValueError("Label selain Healthy ditemukan dalam sumber sehat.")
            gambar = row["image"]
            gambar["path"] = f"sehat-{nomor:04d}.jpg"
            nomor += 1
            # Hindari dominasi foto daun di atas kertas terang pada kelas sehat.
            with Image.open(io.BytesIO(gambar["bytes"])) as im:
                im.draft("RGB", (128, 128))
                rgb = np.array(im.convert("RGB").resize((64, 64)))
            terang = (rgb.min(axis=2) > 140) & (np.ptp(rgb, axis=2) < 48)
            if terang.mean() >= 0.30:
                continue
            rows.append({"image": gambar, "label": KELAS.index("Sehat")})
    return rows


if __name__ == "__main__":
    print("Berkas valid:", len(baca_data()), "gambar")
