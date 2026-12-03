readme = """# Analisis Penjualan Minang Mart 2025

## Ringkasan
Analisis 5.000+ transaksi tiga toko untuk menemukan hari tersibuk,
kategori paling menguntungkan, dan pengaruh diskon.

## Alat
Python (pandas, matplotlib, seaborn), SQL (SQLite), Excel

## Temuan utama
1. ...
2. ...
3. ...

## Etika data
Data bersifat sintetis. Nomor HP dihapus dan ID pelanggan diganti kode hash.
""" # mendefinisikan isi teks dokumen README.md untuk repositori portofolio GitHub
with open("README.md", "w", encoding="utf-8") as f: # membuka/membuat file README.md dalam mode tulis UTF-8
    f.write(readme) # menuliskan teks variabel readme ke dalam file README.md
print(open("README.md", encoding="utf-8").read()) # membaca kembali isi README.md dan menampilkannya ke layar
