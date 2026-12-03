data = [120, None, 135, 140, None, -1, 160] # daftar data yang berisi angka valid, nilai kosong (None), dan nilai negatif (-1)
for nilai in data: # perulangan untuk memeriksa setiap elemen nilai dalam list data
    if nilai is None: # mengecek apakah elemen saat ini bernilai None (kosong)
        print("Data kosong dilewati") # mencetak informasi bahwa data kosong dilewati
        continue # melompati sisa kode di putaran ini dan lanjut ke elemen berikutnya
    if nilai < 0: # mengecek apakah elemen saat ini bernilai negatif (data rusak)
        print("Ditemukan data rusak, proses dihentikan") # mencetak pesan bahwa ditemukan data rusak
        break # menghentikan seluruh proses perulangan for seketika
    print("Memproses", nilai) # mencetak nilai yang sedang diproses jika data valid
