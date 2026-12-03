import pandas as pd # mengimpor library pandas untuk membaca dataset
from sklearn.model_selection import train_test_split # mengimpor train_test_split untuk membagi data
from sklearn.ensemble import RandomForestClassifier # mengimpor RandomForestClassifier dari langkah 4
from sklearn.metrics import confusion_matrix, classification_report # mengimpor metrik evaluasi confusion matrix dan classification report

df = pd.read_csv("peserta_pelatihan.csv") # memuat dataset peserta pelatihan dari langkah 1
X = df[["nilai_pretest", "kehadiran_pct", "nilai_tugas", "jam_latihan"]] # menyiapkan kolom fitur dari langkah 2
y = df["lulus"] # menyiapkan kolom target dari langkah 2
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y) # membagi data latih dan uji dari langkah 2
rf = RandomForestClassifier(n_estimators=200, random_state=42) # menginisialisasi model Random Forest dari langkah 4
rf.fit(X_train, y_train) # melatih model Random Forest dari langkah 4
pred_rf = rf.predict(X_test) # menghasilkan prediksi pada data uji dari langkah 4

print("Confusion matrix (baris = aktual, kolom = prediksi):") # mencetak judul keterangan format confusion matrix
print(confusion_matrix(y_test, pred_rf)) # menghitung dan mencetak matriks kebingungan antara label aktual dan prediksi
print() # mencetak baris kosong sebagai pemisah tampilan
print(classification_report(y_test, pred_rf, target_names=["Tidak lulus", "Lulus"])) # mencetak laporan metrik precision, recall, f1-score, dan support
