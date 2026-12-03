def hitung_total(harga, qty, diskon_pct=0): # mendefinisikan fungsi hitung_total dengan parameter harga, qty, dan diskon_pct opsional (default 0)
    """Mengembalikan total setelah diskon.""" # docstring yang menjelaskan tujuan fungsi
    total = harga * qty # menghitung total harga kotor dengan mengalikan harga dan jumlah barang
    return total - total * diskon_pct / 100 # mengembalikan total bersih setelah dikurangi potongan diskon

print(hitung_total(45000, 3)) # memanggil fungsi tanpa diskon (menggunakan nilai default 0) dan mencetak hasilnya
print(hitung_total(45000, 3, diskon_pct=10)) # memanggil fungsi dengan diskon 10% dan mencetak hasilnya
