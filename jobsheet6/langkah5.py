import pandas as pd # mengimpor library pandas untuk membaca file CSV
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk membuat histogram

dp = pd.read_csv("data_penjualan.csv") # memuat data_penjualan.csv dari langkah sebelumnya

plt.figure(figsize=(7, 3.4)) # membuat kanvas grafik baru berukuran 7 x 3.4 inci
plt.hist(dp["Harga"] / 1000, bins=6, color="#70AD47", edgecolor="white") # menggambar histogram sebaran harga (dalam ribu Rp) dengan 6 kelas dan garis tepi putih
plt.title("Sebagian besar produk berharga di bawah Rp1 juta") # memberi judul histogram yang merangkum temuan sebaran harga
plt.xlabel("Harga (ribu Rp)") # memberi label sumbu X untuk rentang harga dalam ribu rupiah
plt.ylabel("Jumlah produk") # memberi label sumbu Y untuk frekuensi jumlah produk
plt.tight_layout() # merapikan jarak dan margin tata letak grafik
plt.show() # menampilkan grafik histogram ke layar
