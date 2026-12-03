import pandas as pd # mengimpor library pandas untuk membaca dataset
from sklearn.model_selection import train_test_split # mengimpor train_test_split untuk membagi data
from sklearn.ensemble import RandomForestClassifier # mengimpor algoritma klasifikasi Random Forest
from sklearn.metrics import accuracy_score # mengimpor accuracy_score untuk menghitung akurasi

df = pd.read_csv("peserta_pelatihan.csv") # memuat dataset peserta pelatihan dari langkah 1
X = df[["nilai_pretest", "kehadiran_pct", "nilai_tugas", "jam_latihan"]] # menyiapkan kolom fitur dari langkah 2
y = df["lulus"] # menyiapkan kolom target dari langkah 2
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y) # membagi data latih dan uji dari langkah 2

rf = RandomForestClassifier(n_estimators=200, random_state=42) # membuat model Random Forest berisi 200 pohon keputusan
rf.fit(X_train, y_train) # melatih model Random Forest menggunakan data latih
pred_rf = rf.predict(X_test) # memprediksi kelas kelulusan untuk seluruh data uji
print("Akurasi Random Forest:", round(accuracy_score(y_test, pred_rf), 3)) # mencetak akurasi model Random Forest dibulatkan 3 desimal
