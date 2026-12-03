baris = [ # membuat list berisi baris teks mata pelatihan dan jumlah jam dipisahkan titik koma
    "Python Dasar;24", # baris data pertama
    "Statistik Deskriptif;16", # baris data kedua
    "SQL untuk Analisis;20", # baris data ketiga
    "Visualisasi Data;16", # baris data keempat
    "Machine Learning Dasar;24", # baris data kelima
] # penutup list baris
with open("krs.txt", "w", encoding="utf-8") as f: # membuka/membuat file krs.txt dalam mode tulis dengan encoding utf-8
    for b in baris: # perulangan untuk setiap item string b dalam list baris
        f.write(b + "\n") # menulis string b diikuti karakter baris baru ke dalam file
print("File krs.txt berhasil ditulis") # mencetak konfirmasi bahwa file krs.txt berhasil dibuat
