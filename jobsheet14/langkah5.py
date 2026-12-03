import pandas as pd # mengimpor library pandas untuk membaca dataset
from sklearn.model_selection import train_test_split # mengimpor train_test_split untuk membagi data
from sklearn.metrics import accuracy_score # mengimpor accuracy_score untuk evaluasi akurasi
from sklearn.pipeline import make_pipeline # mengimpor make_pipeline untuk menggabungkan penskalaan dan model secara berurutan
from sklearn.preprocessing import StandardScaler # mengimpor StandardScaler untuk menstandarkan skala fitur numerik
from sklearn.neighbors import KNeighborsClassifier # mengimpor algoritma klasifikasi K-Nearest Neighbors (KNN)

df = pd.read_csv("peserta_pelatihan.csv") # memuat dataset peserta pelatihan dari langkah 1
X = df[["nilai_pretest", "kehadiran_pct", "nilai_tugas", "jam_latihan"]] # menyiapkan kolom fitur dari langkah 2
y = df["lulus"] # menyiapkan kolom target dari langkah 2
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y) # membagi data latih dan uji dari langkah 2

knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=7)) # menyusun pipeline penskalaan StandardScaler diikuti model KNN dengan k=7
knn.fit(X_train, y_train) # melatih pipeline KNN pada data latih
print("Akurasi KNN (k=7):", round(accuracy_score(y_test, knn.predict(X_test)), 3)) # menghitung dan mencetak akurasi KNN pada data uji
