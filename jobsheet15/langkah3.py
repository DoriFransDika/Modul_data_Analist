import pandas as pd # mengimpor library pandas untuk membaca dan memproses data pelanggan

pel = pd.read_csv("pelanggan.csv") # memuat data pelanggan dari langkah 1

def samarkan_hp(no): # mendefinisikan fungsi untuk menyamarkan nomor HP kecuali 4 digit terakhir
    angka = no.replace("-", "") # menghapus tanda hubung "-" dari string nomor HP
    return "*" * (len(angka) - 4) + angka[-4:] # mengganti digit awal dengan "*" dan menyisakan 4 digit terakhir

pel["no_hp_samaran"] = pel["no_hp"].apply(samarkan_hp) # menerapkan fungsi samarkan_hp ke seluruh baris kolom no_hp
print(pel[["no_hp", "no_hp_samaran"]].head(3)) # mencetak 3 baris pertama perbandingan nomor HP asli dan hasil samaran
