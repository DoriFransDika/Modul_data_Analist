minggu = [1250000, 1100000, 2300000, 980000, 1900000, 2750000, 2980000] # daftar penjualan dari langkah sebelumnya sebagai data input

total = 0 # inisialisasi variabel penampung total penjualan dengan nilai awal 0
jumlah_tinggi = 0 # inisialisasi penghitung jumlah hari kategori Tinggi dengan nilai awal 0
for p in minggu: # perulangan untuk membaca setiap nilai penjualan p di dalam list minggu
    total += p # menambahkan nilai p ke dalam variabel total
    if p >= 2000000: # mengecek apakah penjualan hari tersebut termasuk kategori Tinggi (>= 2000000)
        jumlah_tinggi += 1 # menambah penghitung hari kategori Tinggi sebanyak 1 jika kondisi terpenuhi

print("Total seminggu :", f"Rp{total:,}") # mencetak total penjualan seminggu dengan pemisah ribuan
print("Rata-rata/hari :", f"Rp{total / len(minggu):,.0f}") # menghitung dan mencetak rata-rata penjualan per hari dibulatkan
print("Hari kategori Tinggi:", jumlah_tinggi) # mencetak jumlah hari yang memiliki penjualan kategori Tinggi
