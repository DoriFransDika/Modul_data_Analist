import pandas as pd
import matplotlib.pyplot as plt

data = {
 "hari": ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"],
 "pengunjung": [42, 38, 45, 40, 60, 85, 90],
 "penjualan_ribu": [1250, 1100, 1320, 1180, 1900, 2750, 2980],
}
df = pd.DataFrame(data)
df["belanja_per_orang"] = (df["penjualan_ribu"] / df["pengunjung"]).round(1)

plt.figure(figsize=(7, 3.5))
plt.bar(df["hari"], df["penjualan_ribu"], color="#2E75B6")
plt.title("Penjualan akhir pekan jauh lebih tinggi")
plt.ylabel("Penjualan (ribu Rp)")
plt.tight_layout()
plt.show()
