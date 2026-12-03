qty_teks = "3" # pengisian varial qty_teks dengan string "3", jika qty_teks maka akan keluar hasilnya "3"
harga_teks = "45000" # pengisian varial harga_teks dengan string "45000", jika harga_teks maka akan keluar hasilnya "45000"
qty = int(qty_teks) # konversi string qty_teks menjadi integer, jika qty maka akan keluar hasilnya 3
harga = float(harga_teks) # konversi string harga_teks menjadi float, jika harga maka akan keluar hasilnya 45000.0
total = qty * harga # perhitungan total dengan mengalikan qty dan harga, jika total maka akan keluar hasilnya 135000.0
print("Total:", total) # perintah print untuk menampilkan total, jika total maka akan keluar hasilnya 135000.0
print("Total (bulat):", int(total)) # perintah print untuk menampilkan total dalam bentuk bulat, jika total maka akan keluar hasilnya 135000
print("Sebagai teks:", "Rp" + str(int(total))) # perintah print untuk menampilkan total dalam bentuk teks dengan menambahkan "Rp" di depan, jika total maka akan keluar hasilnya "Rp135000"