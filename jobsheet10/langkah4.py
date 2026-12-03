perintah = [ # daftar perintah terminal untuk melakukan commit pertama
    "git add README.md", # menambahkan file README.md ke area staging Git
    'git commit -m "Inisialisasi proyek analisis Minang Mart"', # menyimpan snapshot commit pertama beserta pesan deskriptif
] # penutup daftar perintah

print("Perintah terminal Langkah 4 (Commit pertama):") # mencetak judul langkah
for cmd in perintah: # perulangan untuk menampilkan setiap perintah terminal
    print(cmd) # mencetak perintah terminal ke layar
