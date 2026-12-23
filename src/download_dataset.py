"""Unduh distribusi AgML. File mentah tetap di laptop."""
import hashlib
from urllib.request import urlretrieve
import pyarrow.parquet as pq
from .konfigurasi import DATA,URL,SHA

def baca_data():
    DATA.mkdir(exist_ok=True)
    f=DATA/"rice.parquet"
    if not f.exists():
        print("Mengunduh sekitar 208 MB. Jika gagal, lihat README.")
        tmp=f.with_suffix(".part")
        urlretrieve(URL,tmp)
        if hashlib.sha256(tmp.read_bytes()).hexdigest()!=SHA:
            raise ValueError("Unduhan tidak lengkap atau versinya berubah. Cek data/README.md.")
        tmp.replace(f)
    if hashlib.sha256(f.read_bytes()).hexdigest()!=SHA:
        raise ValueError("Versi atau isi data berbeda. Periksa unduhan di data/rice.parquet.")
    return pq.read_table(f).to_pylist()



if __name__=="__main__":
    rows=baca_data()
    assert len(rows)==5932
    print("File valid:",len(rows),"gambar")
