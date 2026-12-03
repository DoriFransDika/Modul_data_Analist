perintah = [ # daftar perintah terminal untuk menambah file skrip dan membuat commit kedua
    'echo "import pandas as pd" > notebooks/pembersihan.py', # membuat file pembersihan.py di dalam folder notebooks
    "git add notebooks/pembersihan.py", # memasukkan file pembersihan.py ke staging area Git
    'git commit -m "Tambah skrip pembersihan data"', # merekam commit kedua dengan pesan perubahan
    "git log --oneline", # menampilkan riwayat commit secara ringkas satu baris per commit
] # penutup daftar perintah

print("Perintah terminal Langkah 5 (Tambah pekerjaan dan commit kedua):") # mencetak judul langkah
for cmd in perintah: # perulangan untuk menampilkan setiap perintah terminal
    print(cmd) # mencetak perintah terminal ke layar
