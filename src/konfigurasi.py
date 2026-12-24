from pathlib import Path
import csv
ROOT = Path(__file__).resolve().parents[1]
DATA, WEB, HASIL = ROOT/"data",ROOT/"docs",ROOT/"hasil"
URL="https://huggingface.co/datasets/Project-AgML/rice_leaf_disease_classification_india/resolve/main/data/train-00000-of-00001.parquet?download=true"
SHA="115a480f48f385f36911168ee149cd4c1aa68fa7ab5c7dc7a36e5c104f88fc84"
KELAS=["Bacterial Blight","Blast","Brown Spot","Tungro","Sehat"]
SEED=42

def simpan_csv(nama, kolom, baris):
    with (HASIL/nama).open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f)
        w.writerow(kolom)
        w.writerows(baris)

