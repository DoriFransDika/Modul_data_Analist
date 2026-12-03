import pandas as pd # mengimpor library pandas untuk membaca file CSV

sem1 = pd.read_csv("penjualan_semester1.csv") # memuat data penjualan semester 1 dari langkah 1

naik = (sem1.loc[4, "penjualan"] - sem1.loc[0, "penjualan"]) / sem1.loc[0, "penjualan"] * 100 # menghitung persentase kenaikan penjualan dari Januari (indeks 0) ke Mei (indeks 4)
print(f"Kenaikan Jan -> Mei: {naik:.1f}%") # mencetak persentase kenaikan dengan format satu angka di belakang koma
