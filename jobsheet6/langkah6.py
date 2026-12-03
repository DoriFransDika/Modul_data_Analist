import pandas as pd # mengimpor library pandas untuk membaca data CSV
import matplotlib.pyplot as plt # mengimpor modul pyplot untuk membuat dan menyimpan grafik

sem1 = pd.read_csv("penjualan_semester1.csv") # memuat data penjualan semester 1 dari langkah 1

fig, ax = plt.subplots(figsize=(7, 3.6)) # membuat objek figure (fig) dan axes (ax) berukuran 7 x 3.6 inci
ax.plot(sem1["bulan"], sem1["penjualan"], marker="o") # menggambar grafik garis pada objek axes dengan penanda titik bulat
ax.set_title("Tren Penjualan Semester 1") # mengatur judul grafik pada objek axes
fig.savefig("tren_penjualan.png", dpi=150, bbox_inches="tight") # menyimpan grafik ke file gambar PNG dengan resolusi 150 dpi dan margin rapat
plt.close(fig) # menutup objek figure agar memori dibebaskan dan tidak menumpuk
import os # mengimpor modul os untuk memeriksa keberadaan file di sistem
print("Tersimpan:", os.path.exists("tren_penjualan.png")) # mengecek apakah file tren_penjualan.png berhasil disimpan (True/False)
