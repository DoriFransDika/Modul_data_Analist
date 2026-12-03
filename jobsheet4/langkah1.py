penjualan = 1750000 # mengisi variabel penjualan dengan nilai 1750000

if penjualan >= 2000000: # mengecek apakah penjualan lebih dari atau sama dengan 2000000
    kategori = "Tinggi" # jika kondisi di atas benar, isi kategori dengan "Tinggi"
elif penjualan >= 1000000: # jika tidak, cek apakah penjualan lebih dari atau sama dengan 1000000
    kategori = "Sedang" # jika kondisi elif benar, isi kategori dengan "Sedang"
else: # jika semua kondisi di atas tidak terpenuhi
    kategori = "Rendah" # isi kategori dengan "Rendah"

print(f"Penjualan Rp{penjualan:,} termasuk kategori {kategori}") # mencetak nilai penjualan berformat ribuan beserta kategorinya
