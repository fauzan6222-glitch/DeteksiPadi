"""Validasi dengan grup, pengujian dan ekspor parameter website."""
import csv, json,sys
from importlib.metadata import version
import numpy as np
from sklearn.model_selection import StratifiedGroupKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score,confusion_matrix,classification_report,f1_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from .konfigurasi import HASIL,KELAS,SEED,WEB,simpan_csv
from .fitur import NAMA

def main():
    info=json.loads((HASIL/"audit.json").read_text(encoding="utf8"))
    with (HASIL/"manifest.csv").open(encoding="utf8",newline="") as f:
        foto=list(csv.DictReader(f))
    with (HASIL/"fitur.csv").open(encoding="utf8",newline="") as f:
        tabel=csv.reader(f)
        assert next(tabel)==["sha256",*NAMA]
        data=list(tabel)
    assert [r["sha256"] for r in foto]==[r[0] for r in data]
    X=np.array([r[1:] for r in data],dtype=float)
    assert np.isfinite(X).all()
    y=np.array([KELAS.index(r["kelas"]) for r in foto])
    grup=np.array([int(r["grup"]) for r in foto])
    train,test=[np.array([i for i,r in enumerate(foto) if r["bagian"]==b]) for b in ("latih","uji")]
    assert not set(grup[train]) & set(grup[test])
    assert len(train)==info["latih"] and len(test)==info["uji"]
    assert info["kelas"]==KELAS and info["seed"]==SEED
    skf=StratifiedGroupKFold(n_splits=5,shuffle=True,random_state=SEED)
    folds=list(skf.split(X[train],y[train],grup[train]))
    for a,b in folds:
        assert not set(grup[train[a]]) & set(grup[train[b]])
    def knn(k):
        return make_pipeline(StandardScaler(),KNeighborsClassifier(n_neighbors=k,algorithm="brute",metric="euclidean"))
    nb=make_pipeline(StandardScaler(),GaussianNB())
    def validasi(model):
        return cross_val_score(model,X[train],y[train],cv=folds,scoring="f1_macro",error_score="raise")
    scores={k:validasi(knn(k)) for k in [3,5,7,9,11]}
    k=max(scores,key=lambda k:scores[k].mean())
    hasil_cv={"GaussianNB":validasi(nb),**{f"KNN {j}":s for j,s in scores.items()}}
    simpan_csv("validasi.csv",["model","rerata_f1","sd_f1",*["fold_"+str(j+1) for j in range(5)]],
               [(m,s.mean(),s.std(ddof=1),*s) for m,s in hasil_cv.items()])
    model_knn=knn(k)
    stats={}
    pred=[]
    for nama,model in [("GaussianNB",nb),("KNN",model_knn)]:
        model.fit(X[train],y[train])
        p=model.predict(X[test])
        pred.append(p)
        stats[nama]=dict(akurasi=accuracy_score(y[test],p), f1=f1_score(y[test],p,average="macro"),
                          benar=int(sum(p==y[test])),matriks=confusion_matrix(y[test],p).tolist(),
                          rincian=classification_report(y[test],p,target_names=KELAS,output_dict=True,zero_division=0))
        print(nama,"K" if nama=="KNN" else "",k if nama=="KNN" else "",stats[nama]["akurasi"],stats[nama]["f1"])
    simpan_csv("prediksi.csv",["file","aktual","GaussianNB","KNN"],
               [[foto[i]["file"],KELAS[y[i]],KELAS[a],KELAS[b]] for i,a,b in zip(test,*pred)])
    info.update(k=k,hasil=stats,cv={m:s.mean() for m,s in hasil_cv.items()})
    (HASIL/"evaluasi.json").write_text(json.dumps(info,indent=2),encoding="utf8")
    (HASIL/"versi.txt").write_text("Python "+sys.version+"\n"+"\n".join(p+"=="+version(p)
             for p in ["numpy","scikit-learn","pillow","pyarrow","scipy"]),encoding="utf8")
    scaler,gnb=nb[0],nb[1]
    # Parameter numerik portabel untuk Python dan JavaScript. Tanpa pickle atau API eksternal.
    export=dict(info=info,mean=scaler.mean_.tolist(),scale=scaler.scale_.tolist(),mu=gnb.theta_.tolist(),
                var=gnb.var_.tolist(),prior=gnb.class_prior_.tolist(),x=scaler.transform(X[train]).round(10).tolist(),y=y[train].tolist())
    (WEB/"model.js").write_text("const MODEL="+json.dumps(export,separators=(",",":"),allow_nan=False)+";\n",encoding="utf8")
if __name__=="__main__":
    main()
