produk = "Rendang Kemasan"  #pengisian varial produk dengan string "Rendang Kemasan", jika produk maka akan keluar hasilnya "Rendang Kemasan"
harga = 45000 #pengisian varial harga dengan angka 45000, jika harga maka akan keluar hasilnya 45000
berat_kg = 0.25 #pengisian varial berat_kg dengan angka 0.25, jika berat_kg maka akan keluar hasilnya 0.25
tersedia = True #pengisian varial tersedia dengan boolean True, jika tersedia maka akan keluar hasilnya True
kategori = ["Makanan", "Oleh-oleh"] #pengisian varial kategori dengan list ["Makanan", "Oleh-oleh"], jika kategori maka akan keluar hasilnya ["Makanan", "Oleh-oleh"]
for nilai in [produk, harga, berat_kg, tersedia, kategori]: #perulangan for untuk menampilkan nilai dari variabel produk, harga, berat_kg, tersedia, dan kategori
    print(repr(nilai), "->", type(nilai).__name__) #perintah print untuk menampilkan nilai dari variabel produk, harga, berat_kg, tersedia, dan kategori beserta tipe datanya


