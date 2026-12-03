perintah = [ # daftar perintah terminal untuk menginisialisasi repositori Git
    "git init", # menginisialisasi folder aktif menjadi repositori Git baru
    "git status", # memeriksa status file yang belum dilacak atau siap di-commit
] # penutup daftar perintah

print("Perintah terminal Langkah 3 (Inisialisasi repositori):") # mencetak judul langkah
for cmd in perintah: # perulangan untuk mencetak setiap perintah terminal
    print(cmd) # menampilkan perintah terminal ke layar
