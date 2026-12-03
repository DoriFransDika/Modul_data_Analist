import pandas as pd
data = {
 "hari": ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"],
 "pengunjung": [42, 38, 45, 40, 60, 85, 90],
 "penjualan_ribu": [1250, 1100, 1320, 1180, 1900, 2750, 2980],
}
df = pd.DataFrame(data)
df["belanja_per_orang"] = (df["penjualan_ribu"] / df["pengunjung"]).round(1)
print("\033[1;31mLangkah 5 · Temukan pola\033[0m")
print(df[["hari", "pengunjung", "belanja_per_orang"]])
terlaris = df.loc[df["penjualan_ribu"].idxmax(), "hari"]
print("Hari dengan penjualan tertinggi:", terlaris)
