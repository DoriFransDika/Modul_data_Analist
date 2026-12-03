import matplotlib.pyplot as plt
import pandas as pd

# Contoh data df (ganti dengan data asli atau pd.read_csv milik Anda)
data = {
    "hari": ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"],
    "penjualan_ribu": [1250, 1100, 1320, 1180, 1900, 2750, 2980],
}

df = pd.DataFrame(data)

# Membuat grafik batang
plt.figure(figsize=(7, 3.5))
plt.bar(df["hari"], df["penjualan_ribu"], color="#2E75B6")
plt.title("Penjualan akhir pekan jauh lebih tinggi")
plt.ylabel("Penjualan (ribu Rp)")
plt.tight_layout()

# Menampilkan jendela grafik
plt.show()