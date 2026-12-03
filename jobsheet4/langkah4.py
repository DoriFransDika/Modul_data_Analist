target = 1000000 # menetapkan target tabungan sebesar 1000000
tabungan = 0 # inisialisasi jumlah tabungan awal sebesar 0
hari_ke = 0 # inisialisasi penghitung hari dari 0
while tabungan < target: # perulangan terus berjalan selama tabungan masih kurang dari target
    hari_ke += 1 # menambah hitungan hari sebanyak 1 setiap putaran
    tabungan += 150000 # menambah saldo tabungan sebesar 150000 per hari
    print(f"Hari {hari_ke}: Rp{tabungan:,}") # mencetak perkembangan tabungan pada hari ke-n
print("Target tercapai pada hari ke-", hari_ke) # mencetak hari keberapa target tabungan tercapai setelah loop berhenti
