"""Ciri yang sama dipakai saat pelatihan, prediksi Python dan prediksi di browser."""
import numpy as np
from PIL import Image, ImageOps

KANAL = ["R", "G", "B", "saturasi", "kecerahan", "hijau_rel", "merah_rel", "tekstur"]
NAMA = [k+"_"+s for k in KANAL for s in ("mean", "std")] + [
    f"rona_{i}" for i in range(12)] + ["netral"]

def ekstrak(file):
    with Image.open(file) as foto:
        im = ImageOps.exif_transpose(foto).convert("RGB")
        w,h = im.size
        # Posisi tengah tiap sel kisi. Semua gambar menggunakan 160 x 160 piksel sampel.
        p = (np.arange(160)+0.5)/160
        rgb = np.asarray(im)[np.ix_((p*h).astype(int), (p*w).astype(int))].astype(float)
    r,g,b = rgb.transpose(2,0,1)
    v = rgb.max(axis=2)
    selisih = v-rgb.min(axis=2)
    s = selisih/np.maximum(v,1)
    d = np.maximum(selisih,1)
    h = np.where(v==r,(g-b)/d, np.where(v==g,2+(b-r)/d,4+(r-g)/d)) % 6
    bin_h = np.where((s<0.12)|(v<25),12,np.floor(h*2)).astype(int)
    histogram = np.bincount(bin_h.ravel(),minlength=13)/bin_h.size
    jumlah = np.maximum(1,r+g+b)
    abu = (299*r+587*g+114*b)/1000
    tekstur = np.r_[np.abs(np.diff(abu,axis=0)).ravel(),np.abs(np.diff(abu,axis=1)).ravel()]
    x = [a for ch in (r,g,b,s,v,g/jumlah,r/jumlah,tekstur) for a in (ch.mean(),ch.std())]
    return np.r_[x,histogram]
