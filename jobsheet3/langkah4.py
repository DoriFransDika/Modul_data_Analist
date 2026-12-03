total = 135000 # perhitungan total dengan mengalikan qty dan harga, jika total maka akan keluar hasilnya 135000.0
diskon = total * 10 / 100 # perhitungan diskon dengan mengalikan total dan 10% (10/100), jika diskon maka akan keluar hasilnya 13500.0
setelah_diskon = total - diskon # perhitungan setelah diskon dengan mengurangi total dan diskon, jika setelah_diskon maka akan keluar hasilnya 121500.0
pajak = setelah_diskon * 0.11 # perhitungan pajak dengan mengalikan setelah_diskon dan 11% (0.11), jika pajak maka akan keluar hasilnya 13365.0
bayar = 200000 # pengisian varial bayar dengan angka 200000, jika bayar maka akan keluar hasilnya 200000
kembalian = bayar - (setelah_diskon + pajak) # perhitungan kembalian dengan mengurangi bayar dan (setelah_diskon + pajak), jika kembalian maka akan keluar hasilnya 6485.0
print("Aplikasi cek diskon dan kembalian :") # perintah print untuk menampilkan teks "Aplikasi cek diskon dan kembalian :"
print("Diskon :", diskon) # perintah print untuk menampilkan diskon, jika diskon maka akan keluar hasilnya 13500.0
print("Setelah diskon:", setelah_diskon) # perintah print untuk menampilkan setelah_diskon, jika setelah_diskon maka akan keluar hasilnya 121500.0
print("PPN 11% :", round(pajak, 2)) # perintah print untuk menampilkan pajak, jika pajak maka akan keluar hasilnya 13365.0
print("Kembalian :", round(kembalian, 2)) # perintah print untuk menampilkan kembalian, jika kembalian maka akan keluar hasilnya 6485.0
print("17 // 5 =", 17 // 5, "| 17 % 5 =", 17 % 5, "| 2 ** 3 =", 2 ** 3) # perintah print untuk menampilkan hasil dari operasi aritmatika