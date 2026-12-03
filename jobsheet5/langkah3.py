lokasi_toko = ("Padang", -0.9471, 100.4172)  # kota, lintang, bujur (tuple berisi data koordinat tetap yang tidak berubah)
print("Kota:", lokasi_toko[0]) # mencetak elemen pertama tuple yaitu nama kota

kota_pelanggan = ["Padang", "Bukittinggi", "Padang", "Payakumbuh", "Bukittinggi"] # list daftar kota pelanggan yang masih memiliki duplikat
unik = set(kota_pelanggan) # mengonversi list menjadi set untuk menghilangkan nilai kota yang duplikat
print("Kota unik:", sorted(unik)) # mengurutkan elemen set secara alfabetis dan mencetaknya
print("Jumlah kota unik:", len(unik)) # menghitung dan mencetak jumlah kota unik
