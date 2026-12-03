produk = [ # membuat list berisi dictionary data setiap produk
    {"nama": "Rendang Kemasan", "harga": 45000, "stok": 20}, # dictionary data produk pertama
    {"nama": "Keripik Balado", "harga": 18000, "stok": 55}, # dictionary data produk kedua
    {"nama": "Kopi Kawa Daun", "harga": 32000, "stok": 12}, # dictionary data produk ketiga
] # penutup list produk
for p in produk: # perulangan untuk memproses setiap dictionary produk p dalam list produk
    nilai = p["harga"] * p["stok"] # menghitung nilai total stok produk dengan mengalikan harga dan stok
    print(f"{p['nama']:<16} stok {p['stok']:>3} nilai Rp{nilai:,}") # mencetak nama produk, jumlah stok, dan nilai stok secara rapi

print("Total nilai stok:", f"Rp{sum(p['harga'] * p['stok'] for p in produk):,}") # menghitung dan mencetak jumlah total nilai seluruh stok produk
