import pandas as pd # mengimpor library pandas untuk membaca dataset
from sklearn.model_selection import train_test_split # mengimpor train_test_split untuk membagi data
from sklearn.tree import DecisionTreeClassifier # mengimpor algoritma klasifikasi Decision Tree
from sklearn.metrics import accuracy_score # mengimpor fungsi accuracy_score untuk mengukur akurasi model

df = pd.read_csv("peserta_pelatihan.csv") # memuat dataset peserta pelatihan dari langkah 1
X = df[["nilai_pretest", "kehadiran_pct", "nilai_tugas", "jam_latihan"]] # menyiapkan kolom fitur dari langkah 2
y = df["lulus"] # menyiapkan kolom target dari langkah 2
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y) # membagi data latih dan uji dari langkah 2

tree = DecisionTreeClassifier(max_depth=3, random_state=42) # membuat model Decision Tree dengan kedalaman maksimal 3
tree.fit(X_train, y_train) # melatih model Decision Tree menggunakan data latih
print("Akurasi Decision Tree:", round(accuracy_score(y_test, tree.predict(X_test)), 3)) # menghitung dan mencetak akurasi prediksi pada data uji
