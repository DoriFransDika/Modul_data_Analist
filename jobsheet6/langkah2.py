import pandas as pd # mengimpor library pandas untuk membaca data CSV
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk membuat grafik garis

sem1 = pd.read_csv("penjualan_semester1.csv") # memuat data penjualan semester 1 dari langkah 1

plt.figure(figsize=(7, 3.6)) # membuat kanvas grafik baru berukuran lebar 7 inci dan tinggi 3.6 inci
plt.plot(sem1["bulan"], sem1["penjualan"], marker="o", color="#1F4E79", linewidth=2) # menggambar grafik garis dengan penanda bulat, warna biru tua, dan ketebalan garis 2
plt.title("Penjualan naik 42% dari Januari ke Mei") # memberi judul grafik yang langsung menyampaikan temuan utama
plt.xlabel("Bulan") # memberi label "Bulan" pada sumbu horizontal (X)
plt.ylabel("Penjualan (juta Rp)") # memberi label "Penjualan (juta Rp)" pada sumbu vertikal (Y)
plt.grid(alpha=0.3) # menambahkan garis kisi tipis dengan transparansi 0.3 agar nilai lebih mudah dibaca
plt.tight_layout() # merapikan tata letak elemen grafik agar tidak saling terpotong
plt.show() # menampilkan jendela grafik ke layar
