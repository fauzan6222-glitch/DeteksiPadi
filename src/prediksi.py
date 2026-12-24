"""Prediksi satu foto dengan model yang sama seperti website. Contoh: python -m src.prediksi docs/contoh/0.jpg"""
import argparse, json
from pathlib import Path
import numpy as np
from .fitur import ekstrak

def model():
    teks=(Path(__file__).resolve().parents[1]/"docs"/"model.js").read_text(encoding="utf8")
    return json.loads(teks.removeprefix("const MODEL=").strip().removesuffix(";"))

def prediksi(m, f):
    z=(np.array(f)-m["mean"])/m["scale"]
    skor=np.log(m["prior"])-.5*(np.log(2*np.pi*np.asarray(m["var"]))+(z-m["mu"])**2/m["var"]).sum(axis=1)
    jarak=np.linalg.norm(np.asarray(m["x"])-z,axis=1)
    ix=np.argsort(jarak,kind="stable")[:m["info"]["k"]]
    suara=np.bincount(np.asarray(m["y"])[ix],minlength=len(m["info"]["kelas"]))
    return int(skor.argmax()),int(suara.argmax())

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("foto")
    m=model()
    nb,knn=prediksi(m,ekstrak(ap.parse_args().foto))
    print("Gaussian Naive Bayes:",m["info"]["kelas"][nb])
    print("KNN:",m["info"]["kelas"][knn])
    print("Prediksi Sehat tidak menjamin tanaman bebas penyakit.")
