import pandas as pd # mengimpor library pandas untuk membaca dataset dan menyusun Series
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk membuat grafik batang horizontal
from sklearn.model_selection import train_test_split # mengimpor train_test_split untuk membagi data
from sklearn.ensemble import RandomForestClassifier # mengimpor RandomForestClassifier dari langkah 4

df = pd.read_csv("peserta_pelatihan.csv") # memuat dataset peserta pelatihan dari langkah 1
X = df[["nilai_pretest", "kehadiran_pct", "nilai_tugas", "jam_latihan"]] # menyiapkan kolom fitur dari langkah 2
y = df["lulus"] # menyiapkan kolom target dari langkah 2
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y) # membagi data latih dan uji dari langkah 2
rf = RandomForestClassifier(n_estimators=200, random_state=42) # menginisialisasi model Random Forest dari langkah 4
rf.fit(X_train, y_train) # melatih model Random Forest dari langkah 4

imp = pd.Series(rf.feature_importances_, index=X.columns).sort_values() # mengambil skor kepentingan fitur model Random Forest dan mengurutkannya
print(imp.round(3)) # mencetak skor kepentingan tiap fitur dibulatkan 3 desimal
plt.figure(figsize=(7, 3)) # membuat kanvas grafik berukuran 7 x 3 inci
plt.barh(imp.index, imp.values, color="#7030A0") # menggambar grafik batang horizontal berwarna ungu untuk tiap fitur
plt.title("Fitur yang paling memengaruhi prediksi kelulusan") # memberi judul grafik feature importance
plt.xlabel("Importance") # memberi label sumbu X
plt.tight_layout() # merapikan tata letak grafik agar tidak terpotong
plt.show() # menampilkan grafik ke layar
