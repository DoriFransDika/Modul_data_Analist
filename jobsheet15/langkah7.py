daftar_periksa = [ # daftar tuple berisi butir kesiapan kerja dan bukti yang harus dimiliki
    ("Repositori GitHub dengan minimal 1 proyek lengkap", "Tautan repositori"), # butir pertama kesiapan portofolio GitHub
    ("README berisi ringkasan, alat, temuan, dan etika data", "File README.md"), # butir kedua dokumentasi README
    ("Dashboard Excel/Power BI", "File atau tangkapan layar"), # butir ketiga bukti dashboard BI
    ("Slide cerita data 3 temuan", "File presentasi"), # butir keempat slide presentasi data storytelling
    ("CV satu halaman dengan bagian Proyek", "File CV"), # butir kelima dokumen CV
    ("Profil LinkedIn dengan tautan portofolio", "Tautan profil"), # butir keenam profil profesional LinkedIn
] # penutup daftar periksa

print("Daftar Periksa Kesiapan Kerja Langkah 7:") # mencetak judul daftar periksa
for butir, bukti in daftar_periksa: # perulangan untuk mencetak setiap butir dan bukti pendukungnya
    print(f"[ ] {butir:<54} | Bukti: {bukti}") # mencetak item checklist beserta jenis buktinya
