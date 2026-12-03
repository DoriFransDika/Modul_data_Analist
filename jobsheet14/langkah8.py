import pandas as pd # mengimpor library pandas untuk membuat DataFrame data peserta baru
from sklearn.model_selection import train_test_split # mengimpor train_test_split untuk membagi data
from sklearn.ensemble import RandomForestClassifier # mengimpor RandomForestClassifier dari langkah 4

df = pd.read_csv("peserta_pelatihan.csv") # memuat dataset peserta pelatihan dari langkah 1
X = df[["nilai_pretest", "kehadiran_pct", "nilai_tugas", "jam_latihan"]] # menyiapkan kolom fitur dari langkah 2
y = df["lulus"] # menyiapkan kolom target dari langkah 2
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y) # membagi data latih dan uji dari langkah 2
rf = RandomForestClassifier(n_estimators=200, random_state=42) # menginisialisasi model Random Forest dari langkah 4
rf.fit(X_train, y_train) # melatih model Random Forest dari langkah 4

baru = pd.DataFrame({"nilai_pretest": [55, 75], "kehadiran_pct": [70, 95], "nilai_tugas": [58, 82], "jam_latihan": [3.0, 9.5]}) # membuat DataFrame berisi data 2 peserta baru yang akan diprediksi
baru["prediksi"] = rf.predict(baru) # memprediksi status kelulusan (0 atau 1) untuk masing-masing peserta baru
baru["peluang_lulus"] = rf.predict_proba(baru[X.columns])[:, 1].round(2) # menghitung probabilitas kelulusan (kelas 1) dibulatkan 2 desimal
print(baru) # mencetak tabel data peserta baru beserta hasil prediksi dan peluang lulusnya
