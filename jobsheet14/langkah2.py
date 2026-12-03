import pandas as pd # mengimpor library pandas untuk membaca dataset
from sklearn.model_selection import train_test_split # mengimpor fungsi train_test_split untuk membagi data latih dan uji

df = pd.read_csv("peserta_pelatihan.csv") # memuat dataset peserta pelatihan dari langkah 1

X = df[["nilai_pretest", "kehadiran_pct", "nilai_tugas", "jam_latihan"]] # memilih empat kolom fitur masukan (X)
y = df["lulus"] # memilih kolom target/label kelulusan (y)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y) # membagi data 80% latih dan 20% uji dengan proporsi label seimbang
print("Data latih:", X_train.shape, "| Data uji:", X_test.shape) # mencetak dimensi data latih dan data uji
