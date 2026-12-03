perintah = [ # daftar perintah terminal untuk membuat struktur folder proyek analisis-minangmart
    "mkdir analisis-minangmart", # membuat folder utama proyek bernama analisis-minangmart
    "cd analisis-minangmart", # masuk ke dalam direktori analisis-minangmart
    "mkdir data notebooks output", # membuat tiga subfolder standar: data, notebooks, dan output
    'echo "# Analisis Penjualan Minang Mart 2025" > README.md', # membuat file README.md berisi judul proyek
] # penutup daftar perintah

print("Perintah terminal Langkah 2 (Buat struktur folder proyek):") # mencetak judul langkah
for cmd in perintah: # perulangan untuk menampilkan setiap perintah terminal secara berurutan
    print(cmd) # mencetak satu baris perintah terminal
