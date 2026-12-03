import pandas as pd
data = {
 "hari": ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"],
 "pengunjung": [42, 38, 45, 40, 60, 85, 90],
 "penjualan_ribu": [1250, 1100, 1320, 1180, 1900, 2750, 2980],
}
df = pd.DataFrame(data)
print(df.describe().round(1))