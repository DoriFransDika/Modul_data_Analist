minggu = [1250000, 1100000, 2300000, 980000, 1900000, 2750000, 2980000] # daftar angka penjualan selama 7 hari dalam seminggu
hari = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"] # daftar nama hari yang bersesuaian dengan data penjualan

for h, p in zip(hari, minggu): # perulangan memasangkan setiap nama hari (h) dan penjualan (p)
    if p >= 2000000: # mengecek apakah penjualan hari tersebut >= 2000000
        k = "Tinggi" # menetapkan kategori "Tinggi" jika penjualan >= 2000000
    elif p >= 1000000: # mengecek apakah penjualan hari tersebut >= 1000000
        k = "Sedang" # menetapkan kategori "Sedang" jika penjualan >= 1000000
    else: # kondisi jika penjualan di bawah 1000000
        k = "Rendah" # menetapkan kategori "Rendah"
    print(f"{h}: Rp{p:>9,} -> {k}") # mencetak nama hari, nilai penjualan rata kanan, dan kategorinya
