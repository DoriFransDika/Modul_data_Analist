import pandas as pd # mengimpor library pandas untuk membaca dan memeriksa data pelanggan

pel = pd.read_csv("pelanggan.csv") # membaca file CSV pelanggan.csv ke dalam DataFrame pel
print(pel.head()) # mencetak 5 baris pertama data pelanggan untuk mengenali kolom sensitif
print(pel.columns.tolist()) # mencetak daftar seluruh nama kolom dalam DataFrame pel
