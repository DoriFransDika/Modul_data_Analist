def baca_krs(nama_file): # mendefinisikan fungsi baca_krs untuk membaca dan mengurai isi file teks
    hasil = [] # menyiapkan list kosong untuk menampung pasangan (nama, jam)
    with open(nama_file, encoding="utf-8") as f: # membuka file dalam mode baca menggunakan with agar otomatis tertutup
        for line in f: # membaca file baris demi baris
            nama, jam = line.strip().split(";") # menghapus spasi/newline di ujung baris lalu memisahkan teks berdasarkan ";"
            hasil.append((nama, int(jam))) # menambahkan tuple (nama, jam sebagai int) ke dalam list hasil
    return hasil # mengembalikan list hasil yang sudah terisi semua data

krs = baca_krs("krs.txt") # memanggil fungsi baca_krs untuk membaca file krs.txt
for i, (nama, jam) in enumerate(krs, start=1): # perulangan dengan nomor urut mulai dari 1 untuk setiap item di krs
    print(f"{i}. {nama:<24}{jam:>3} jam") # mencetak nomor urut, nama mata pelatihan rata kiri, dan jam rata kanan
print("-" * 32) # mencetak garis pemisah sebanyak 32 karakter strip
print(f"Total jam pelatihan: {sum(j for _, j in krs)} jam") # menjumlahkan seluruh jam pelatihan dan mencetak totalnya
