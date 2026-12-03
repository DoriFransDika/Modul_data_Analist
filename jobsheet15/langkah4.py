import pandas as pd # mengimpor library pandas untuk membaca data pelanggan
import hashlib # mengimpor modul hashlib bawaan Python untuk menghasilkan hash SHA-256

pel = pd.read_csv("pelanggan.csv") # memuat data pelanggan dari langkah 1

SALT = "rahasia-bpvp-2026"  # simpan terpisah, jangan diunggah (kata rahasia pengaman hash)
def pseudonim(x): # mendefinisikan fungsi pseudonim untuk mengubah ID asli menjadi kode hash
    return hashlib.sha256((SALT + x).encode()).hexdigest()[:10] # menggabungkan SALT dan ID, hash SHA-256, lalu ambil 10 karakter pertama

pel["kode_pelanggan"] = pel["id_pelanggan"].apply(pseudonim) # membuat kolom kode_pelanggan hasil hashing id_pelanggan
print(pel[["id_pelanggan", "kode_pelanggan"]].head(3)) # mencetak 3 baris pertama perbandingan ID asli dan kode hash-nya
