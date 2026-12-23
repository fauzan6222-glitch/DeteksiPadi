import sys

import numpy
import sklearn
import PIL
import pyarrow
import scipy

from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier


print("=" * 45)
print("DETEKSIPADI - ENVIRONMENT CHECK")
print("=" * 45)

print("Python       :", sys.version.split()[0])
print("Interpreter  :", sys.executable)
print("NumPy        :", numpy.__version__)
print("Scikit-learn :", sklearn.__version__)
print("Pillow       :", PIL.__version__)
print("PyArrow      :", pyarrow.__version__)
print("SciPy        :", scipy.__version__)

print("=" * 45)

# Data sederhana untuk pengujian library
X = [[1], [2], [8], [9]]
y = [0, 0, 1, 1]

# Pengujian Naive Bayes
nb = GaussianNB()
nb.fit(X, y)

# Pengujian KNN
knn = KNeighborsClassifier(n_neighbors=1)
knn.fit(X, y)

assert nb.predict([[2]])[0] == 0
assert knn.predict([[8]])[0] == 1

print("Naive Bayes : OK")
print("KNN         : OK")

print("=" * 45)
print("KONFIGURASI BERHASIL")
print("=" * 45)