def baca_krs(nama_file): # mendefinisikan fungsi baca_krs dari langkah sebelumnya agar file dapat dijalankan mandiri
    hasil = [] # menyiapkan list kosong untuk menampung hasil pembacaan
    with open(nama_file, encoding="utf-8") as f: # membuka file dengan encoding utf-8
        for line in f: # iterasi setiap baris dalam file
            nama, jam = line.strip().split(";") # memisahkan nama mata pelatihan dan jumlah jam
            hasil.append((nama, int(jam))) # menyimpan pasangan nama dan jam (int) ke list hasil
    return hasil # mengembalikan list hasil

krs = baca_krs("krs.txt") # membaca data dari file krs.txt ke variabel krs
total = sum(j for _, j in krs) # menghitung jumlah total seluruh jam pelatihan
rata = total / len(krs) # menghitung rata-rata jam pelatihan per mata pelatihan
print(rata) # mencetak hasil nilai rata-rata jam pelatihan
