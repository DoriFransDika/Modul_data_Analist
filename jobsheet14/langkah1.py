import pandas as pd # mengimpor library pandas untuk membaca dan memeriksa dataset pelatihan

df = pd.read_csv("peserta_pelatihan.csv") # membaca file CSV peserta_pelatihan.csv ke DataFrame df
print(df.head()) # menampilkan 5 baris pertama dataset untuk melihat kolom fitur dan label
print("\nProporsi lulus (1) dan tidak lulus (0):") # mencetak judul keterangan proporsi kelas target
print(df["lulus"].value_counts()) # menghitung dan mencetak jumlah peserta yang lulus (1) dan tidak lulus (0)
