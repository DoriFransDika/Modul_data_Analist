perintah = [ # daftar perintah terminal untuk menghubungkan repositori lokal dan mengunggah ke GitHub
    "git remote add origin https://github.com/USERNAME/analisis-minangmart.git", # mendaftarkan alamat repositori remote GitHub dengan nama origin
    "git branch -M main", # memastikan nama branch utama adalah main
    "git push -u origin main", # mengunggah commit dari branch main lokal ke remote origin di GitHub
] # penutup daftar perintah

print("Perintah terminal Langkah 6 (Unggah ke GitHub):") # mencetak judul langkah
for cmd in perintah: # perulangan untuk menampilkan setiap perintah terminal
    print(cmd) # mencetak perintah terminal ke layar
