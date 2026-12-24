"""Pemeriksaan citra, deduplikasi, grup, pembagian dan ekstraksi tanpa melatih model."""
import hashlib,io,json
from pathlib import Path
import numpy as np
from sklearn.model_selection import train_test_split
from .konfigurasi import HASIL,WEB,KELAS,SEED,simpan_csv
from .download_dataset import baca_data
from .fitur import ekstrak,NAMA
from PIL import Image
from scipy.spatial import cKDTree
def cari(foto):
    teks=[]
    for im in foto:
        with Image.open(io.BytesIO(im['bytes'])) as img:
            teks.append(np.asarray(img.convert('RGB').resize((12,12),Image.Resampling.BOX)).astype(float)/255)
    color=np.stack(teks)
    thumb=color.mean(axis=3)
    # Saring kandidat pada kisi 4x4, lalu bandingkan RGB pada kisi 12x12.
    def mini(a):
        return a.reshape(len(a),4,3,4,3).mean(axis=(2,4)).reshape(len(a),16)
    tree=cKDTree(mini(thumb))
    pairs={}
    for a in (color,color[:,:,::-1,:]):
        for i in range(4):
            rotated=np.rot90(a,i,axes=(1,2))
            edge=tree.sparse_distance_matrix(cKDTree(mini(rotated.mean(axis=3))),0.035*4,output_type="ndarray")
            ix=edge["i"]<edge["j"]
            x,z=edge['i'][ix],edge['j'][ix]
            for j in range(0,len(x),1024):
                u,v=x[j:j+1024],z[j:j+1024]
                d=np.sqrt(((color[u]-rotated[v])**2).mean(axis=(1,2,3)))
                for k in np.where(d<=0.035)[0]:
                    key=(int(u[k]),int(v[k]))
                    pairs[key]=min(pairs.get(key,1),float(d[k]))
    return pairs

def audit(rows):
    # Buang file identik dan pastikan tidak ada label yang bertentangan.
    unik={}
    for row in rows:
        img=row["image"]
        kelas=row["label"]
        kode=hashlib.sha256(img["bytes"]).hexdigest()
        if kode in unik:
            assert unik[kode][1]==kelas, "Duplikat lintas label."
        else:
            unik[kode]=(img,kelas)
    foto=[a for a,c in unik.values()]
    y=np.array([c for a,c in unik.values()])
    # Komponen terhubung berdasarkan kemiripan 12x12 untuk 8 orientasi.
    # Nama file tidak dapat menjadi ID daun yang andal.
    grup=np.arange(len(y))
    for i,j in cari(foto):
        assert y[i]==y[j], "Foto mirip lintas label, tinjau secara manual."
        if grup[i]!=grup[j]:
            grup[grup==grup[i]]=grup[j]
    print("Grup visual per kelas:",[len(np.unique(grup[y==j])) for j in range(len(KELAS))],flush=True)
    return foto,list(unik),grup,y

def main():
    for folder in (HASIL,WEB/"contoh"):
        folder.mkdir(parents=True,exist_ok=True)
    rows=baca_data()
    foto,hashes,grup,y=audit(rows)
    # Nomor komponen dari pohon jarak dapat berubah saat gambar ditambahkan.
    # Beri ID berdasarkan indeks terkecil dan pertahankan 970 foto uji awal.
    _, pertama, posisi = np.unique(grup, return_index=True, return_inverse=True)
    grup = pertama[posisi]
    u, idx = np.unique(grup, return_index=True)
    sehat = y[idx] == KELAS.index("Sehat")
    awal = set(Path(__file__).with_name("uji_awal.txt").read_text(encoding="utf8").splitlines())
    lama = np.array([im["path"] in awal for im in foto])
    assert lama.sum() == len(awal) == 970
    uji_lama = np.unique(grup[lama])
    assert np.array_equal(np.isin(grup, uji_lama), lama), "Grup lama terpisah"
    _, uji_baru = train_test_split(u[sehat], test_size=0.2, random_state=SEED)
    test_id = np.r_[uji_lama, uji_baru]
    train_id = np.setdiff1d(u, test_id)
    train=np.where(np.isin(grup,train_id))[0]
    test=np.where(np.isin(grup,test_id))[0]
    assert not set(grup[train]) & set(grup[test])
    print("Mentah, unik, grup, latih, uji:",len(rows),len(y),len(u),len(train),len(test),flush=True)
    split=np.where(np.isin(grup,test_id),"uji","latih")
    simpan_csv("manifest.csv",["file","kelas","sha256","grup","bagian"],
        [(im["path"],KELAS[y[i]],hashes[i],grup[i],split[i]) for i,im in enumerate(foto)])
    ciri=[]
    for i,im in enumerate(foto):
        ciri.append(ekstrak(io.BytesIO(im["bytes"])))
        if (i+1)%1000==0: print("Ekstraksi fitur",i+1,flush=True)
    X=np.array(ciri)
    assert X.shape==(len(y),len(NAMA)) and np.isfinite(X).all()

    # Angka disimpan dengan presisi cukup untuk dibaca ulang.
    simpan_csv("fitur.csv",["sha256",*NAMA],([h,*x] for h,x in zip(hashes,X)))
    mentah=np.bincount([r["label"] for r in rows]).tolist()
    unik=np.bincount(y).tolist()
    contoh=[]
    for c in range(len(KELAS)):
        kandidat=test[y[test]==c]
        # Pilih contoh Blast dengan bercak yang terlihat jelas dari data uji.
        if KELAS[c] == "Blast":
            i = next(j for j in kandidat if foto[j]["path"] == "BLAST9_082.jpg")
        else:
            i = min(kandidat, key=lambda j: foto[j]["path"])
        (WEB/"contoh"/f"{c}.jpg").write_bytes(foto[i]["bytes"])
        contoh.append(foto[i]["path"])
    info=dict(kelas=KELAS,seed=SEED,asal=mentah,unik=unik,grup=len(u),latih=len(train),uji=len(test),
              kelasLatih=np.bincount(y[train]).tolist(),kelasUji=np.bincount(y[test]).tolist(),
              fitur=NAMA,contoh=contoh)
    (HASIL/"audit.json").write_text(json.dumps(info,indent=2),encoding="utf8")
    grafik=["# Distribusi gambar", "", "|Kelas|Terpilih|Unik|Latih|Uji|","|---|---:|---:|---:|---:|"]
    for j,n in enumerate(KELAS):
        grafik.append(f"|{n}|{mentah[j]}|{unik[j]}|{info['kelasLatih'][j]}|{info['kelasUji'][j]}|")
    grafik+=["",f"Total {sum(mentah)} berkas setelah seleksi latar, {sum(unik)} unik, {len(u)} kelompok visual.",
             "", "Grafik jumlah gambar unik setelah deduplikasi.", "", "```mermaid", "xychart-beta",
             '    x-axis ["Bacterial Blight", "Blast", "Brown Spot", "Tungro", "Sehat"]',
             '    y-axis "Gambar unik" 0 --> '+str(max(unik)+100),'    bar '+str(unik),'```']
    (HASIL/"distribusi.md").write_text(chr(10).join(grafik)+chr(10),encoding="utf8")
    print("Fitur:",X.shape,"| Hasil ada di hasil/ dan docs/contoh/")
if __name__=="__main__":
    main()
