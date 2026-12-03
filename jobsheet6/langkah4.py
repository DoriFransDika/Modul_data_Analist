import pandas as pd # mengimpor library pandas untuk mengolah data penjualan
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk membuat grafik batang horizontal

dp = pd.read_csv("data_penjualan.csv") # membaca data produk dan penjualan dari file data_penjualan.csv
dp["Pendapatan"] = dp["Harga"] * dp["Terjual"] # membuat kolom baru Pendapatan hasil perkalian Harga dan jumlah Terjual
kat = dp.groupby("Kategori")["Pendapatan"].sum().sort_values() # mengelompokkan total pendapatan per kategori dan mengurutkannya dari kecil ke besar
print((kat / 1e6).round(2)) # mencetak total pendapatan per kategori dalam satuan juta rupiah (2 desimal)

plt.figure(figsize=(7, 3.6)) # membuat kanvas grafik berukuran 7 x 3.6 inci
plt.barh(kat.index, kat / 1e6, color="#2E75B6") # menggambar grafik batang horizontal dengan nilai pendapatan dalam juta Rp
plt.title("Komputer menyumbang pendapatan terbesar") # memberi judul grafik yang menyatakan temuan utama
plt.xlabel("Pendapatan (juta Rp)") # memberi label sumbu X
plt.tight_layout() # menyesuaikan tata letak grafik agar rapi dan tidak terpotong
plt.show() # menampilkan grafik batang ke layar
