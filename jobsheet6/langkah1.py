import pandas as pd # mengimpor library pandas dengan alias pd untuk mengolah data tabel
import matplotlib.pyplot as plt # mengimpor modul pyplot dari matplotlib dengan alias plt untuk membuat grafik

sem1 = pd.read_csv("penjualan_semester1.csv") # membaca file CSV penjualan_semester1.csv menjadi DataFrame sem1
print(sem1) # menampilkan isi DataFrame sem1 ke layar
