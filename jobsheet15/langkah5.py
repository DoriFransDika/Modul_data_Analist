import pandas as pd # mengimpor library pandas untuk memproses dan menyimpan data anonim
import hashlib # mengimpor modul hashlib dari langkah 4

pel = pd.read_csv("pelanggan.csv") # memuat data pelanggan dari langkah 1

def samarkan_hp(no): # mendefinisikan fungsi masking nomor HP dari langkah 3
    angka = no.replace("-", "") # menghapus tanda hubung "-" dari nomor HP
    return "*" * (len(angka) - 4) + angka[-4:] # menyamarkan digit awal dan menyisakan 4 digit akhir

pel["no_hp_samaran"] = pel["no_hp"].apply(samarkan_hp) # membuat kolom no_hp_samaran dari langkah 3

SALT = "rahasia-bpvp-2026" # kata rahasia salt dari langkah 4
def pseudonim(x): # mendefinisikan fungsi hash pseudonim dari langkah 4
    return hashlib.sha256((SALT + x).encode()).hexdigest()[:10] # menghasilkan 10 karakter hash SHA-256

pel["kode_pelanggan"] = pel["id_pelanggan"].apply(pseudonim) # membuat kolom kode_pelanggan dari langkah 4

aman = pel.drop(columns=["id_pelanggan", "no_hp", "no_hp_samaran"]) # membuang kolom ID asli, nomor HP asli, dan nomor HP samaran
aman.to_csv("pelanggan_anonim.csv", index=False) # menyimpan tabel versi aman yang telah dianonimkan ke pelanggan_anonim.csv
print(aman.head(3)) # mencetak 3 baris pertama data yang sudah aman dibagikan
print("Kolom yang dibagikan:", aman.columns.tolist()) # mencetak daftar kolom yang tersisa pada file portofolio
