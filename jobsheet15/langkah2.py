klasifikasi = [ # daftar tuple berisi nama kolom, status data pribadi, dan tindakan sebelum dibagikan
    ("id_pelanggan", "Pengenal internal", "Boleh dipakai jika tidak bisa ditelusuri ke orangnya"), # klasifikasi kolom id_pelanggan
    ("no_hp", "Ya, langsung mengidentifikasi", "Wajib dihapus atau disamarkan"), # klasifikasi kolom nomor HP sebagai data pribadi langsung
    ("kota", "Tidak langsung", "Boleh, karena tingkatnya umum"), # klasifikasi kolom kota yang bersifat umum
    ("tahun_daftar, jenis_member", "Tidak", "Boleh"), # klasifikasi kolom tahun daftar dan jenis member
] # penutup daftar klasifikasi

print("Klasifikasi Kolom Data Pribadi Langkah 2:") # mencetak judul tabel klasifikasi
for kolom, status, tindakan in klasifikasi: # perulangan untuk menampilkan setiap baris klasifikasi kolom
    print(f"- {kolom:<26} | {status:<28} | {tindakan}") # mencetak nama kolom, status data pribadi, dan tindakan yang harus dilakukan
